# -*- coding: utf-8 -*-
"""Il cruscotto online del gruppo, passo 1: i numeri che il programma prepara
per la pagina del cruscotto, presi solo da una lista chiusa. I pacchetti JSON
sono tre: «oggi», uguale per tutti, e «storico» per la Direzione (con gli
incassi) e per il Reparto (senza). Dentro mai nomi o dati di pazienti, nomi di
medici, nomi veri delle stanze, testi liberi, orari di singole visite,
incassi di oggi: solo i numeri dello schema fisso scritto qui sotto.

I conti sono quelli che il programma fa gia' (ambulatori.riepilogo_periodo,
live.riepilogo, gli incassi della cassa): qui si sceglie soltanto che cosa
esce. controlla_pacchetto confronta un pacchetto con lo schema e con le
regole dei numeri; la pagina ripete gli stessi controlli, e le prove li fanno
tutti e due sugli stessi esempi (strumenti/cruscotto_vettori.json).

Gli indirizzi sono in fondo: /cruscotto-online/ e' la pagina (i file di
static/cruscotto_online/), /cruscotto-online/dati/ i tre pacchetti, mandati
solo se passano il controllo."""
import logging
import os
import re
from datetime import date, datetime, timedelta

from flask import Blueprint, abort, current_app, send_from_directory
from sqlalchemy import select

import ambulatori
import calendario
import cassa
import live
import servizi
from comune import json_sicuro
from modelli import METODI_PAGAMENTO, STATI_ATTIVI, Struttura

bp = Blueprint('cruscotto_online', __name__)
_fornitore = None

# la lista chiusa: i cinque stati degli appuntamenti (i gruppi di ambulatori.GRUPPI_PERIODO, che sommano al totale),
# i quattro periodi dello storico e i modi di pagamento degli incassi
STATI = ('fatti', 'non_presentati', 'disdetti', 'da_segnare', 'da_fare')
PERIODI = ('settimana', 'settimana_scorsa', 'mese', 'mese_scorso')
METODI = ('contanti', 'pos', 'bonifico', 'assegno', 'altro')


def collega(app, fornitore_sessione, lucchetto=None):
    global _fornitore
    _fornitore = fornitore_sessione
    app.register_blueprint(bp)


def ses():
    return _fornitore()


def stati_da(d):
    """Il totale e i cinque stati, interi, da una riga o dal totale di ambulatori.riepilogo_periodo."""
    return {k: int(d[k]) for k in ('totale',) + STATI}


def occupazione_da(d):
    """Minuti di turno e occupati, mezze giornate e quante senza medico, interi, da una riga o dal totale di
    ambulatori.riepilogo_periodo."""
    return {k: int(d[k]) for k in _OCCUPAZIONE}


def strutture_del_pacchetto(s):
    """Le strutture attive in ordine di id, ognuna con il suo nome nei pacchetti: [(struttura, nome)]. Il nome del
    programma senza caratteri di controllo (Configura salva anche un tab) e di al massimo 80 caratteri, come vuole il
    controllo; fatto solo di quelli diventa «Struttura N». Due nomi uguali la pagina non li distingue: se la pulizia
    ne fa due uguali, quello rimasto com'era nel programma resta e all'altro si aggiunge l'id, «Centro Nord (3)»."""
    strutture = s.scalars(select(Struttura).where(Struttura.attiva == True).order_by(Struttura.id)).all()
    pulito = {st.id: ' '.join(_CONTROLLO.sub(' ', st.nome)[:80].split()) or 'Struttura %d' % st.id for st in strutture}
    nomi = {}
    # prima i nomi rimasti come nel programma, che li' sono gia' unici: cosi' un nome giusto non cambia mai
    for st in sorted(strutture, key=lambda st: (pulito[st.id] != st.nome, st.id)):
        nome, n = pulito[st.id], 1
        while nome in nomi.values():
            coda = ' (%d)' % st.id if n == 1 else ' (%d, %d)' % (st.id, n)
            nome, n = pulito[st.id][:80 - len(coda)].rstrip() + coda, n + 1
        nomi[st.id] = nome
    return [(st, nomi[st.id]) for st in strutture]


def nomi_stanze(st):
    """I nomi delle stanze nei pacchetti, {id: 'Stanza N'}: tutte le stanze della struttura tranne le sale operatorie,
    attive o no, numerate da 1 in ordine di id. Mai il nome vero, che puo' dire chi ci lavora."""
    # shortcut: i nomi si ricalcolano a ogni pacchetto; al passo 2 si salvano e si cambiano in Configura.
    # Fino ad allora, togliendo una stanza o facendola sala, quelle dopo cambiano numero
    ids = sorted(r.id for r in st.risorse if r.tipo != ambulatori.TIPO_SALA)
    return {i: 'Stanza %d' % n for n, i in enumerate(ids, 1)}


def periodi(oggi):
    """I periodi dello storico di oggi, {nome: (da, a)} nell'ordine di PERIODI, tutti fino a ieri: la settimana da
    lunedi, la settimana scorsa, il mese dal primo e il mese scorso. Il lunedi la settimana non c'e', il primo del
    mese non c'e' il mese: comincerebbero oggi, e oggi non e' finito."""
    ieri, lunedi, primo = oggi - timedelta(days=1), calendario.lunedi_di(oggi), oggi.replace(day=1)
    fine_mese_scorso = primo - timedelta(days=1)
    tutti = {'settimana': (lunedi, ieri), 'settimana_scorsa': (lunedi - timedelta(days=7), lunedi - timedelta(days=1)),
             'mese': (primo, ieri), 'mese_scorso': (fine_mese_scorso.replace(day=1), fine_mese_scorso)}
    return {k: (da, a) for k, (da, a) in tutti.items() if da <= a}


# i modi di pagamento del programma con le chiavi del pacchetto ('CONTANTI' -> 'contanti'); un modo vuoto o che il
# pacchetto non conosce va in «altro»
_METODO = {k: k.lower() for k, _ in METODI_PAGAMENTO if k.lower() in METODI}


def pacchetto_storico(s, adesso, pubblico):
    """Il pacchetto «storico» per pubblico, 'direzione' o 'reparto'. Per ogni struttura attiva, in ordine di id: i
    giorni dal primo del mese scorso a ieri, con gli appuntamenti nei cinque stati; i periodi di periodi(), ognuno con
    gli appuntamenti, i minuti e le mezze giornate, le stesse cose per stanza (con i nomi di nomi_stanze, in ordine di
    numero) e gli interventi delle sale operatorie. Per la Direzione anche gli incassi, per giorno di pagamento: in
    ogni giorno quanti pagamenti e quanti centesimi, in ogni periodo per modo di pagamento. Oggi mai: non e' finito."""
    if pubblico not in ('direzione', 'reparto'):
        raise ValueError('pubblico deve essere «direzione» o «reparto», non %r' % (pubblico,))
    oggi = adesso.date()
    ieri = oggi - timedelta(days=1)
    quali = periodi(oggi)
    primo = quali['mese_scorso'][0]
    # al massimo 61 giorni, il 31 del mese dopo un mese di 31: di piu' vorrebbe dire un errore nei periodi
    if (ieri - primo).days + 1 > 61:
        raise ValueError('lo storico andrebbe dal %s al %s: più di 61 giorni' % (primo, ieri))
    strutture = []
    for st, nome in strutture_del_pacchetto(s):
        stanze = nomi_stanze(st)
        pagati = {c['data'].isoformat(): {'numero': c['n'], 'cent': c['totale']}
                  for c in cassa.riepilogo_mese(s, primo, ieri, st.id)['giorni']}
        giorni = [{'data': g['data'], 'appuntamenti': stati_da(g), 'incassi': pagati[g['data']]}
                  for g in ambulatori.riepilogo_periodo(s, st, primo, ieri, adesso)['giorni']]
        per_periodo = {}
        for k, (da, a) in quali.items():
            r = ambulatori.riepilogo_periodo(s, st, da, a, adesso)
            metodi = {m: {'numero': 0, 'cent': 0} for m in METODI}
            for x in cassa.incassi(s, da, a, st.id):
                m = metodi[_METODO.get(x.pagamento, 'altro')]
                m['numero'] += 1
                m['cent'] += x.pagato_cent or 0
            per_periodo[k] = dict(
                da=da.isoformat(), a=a.isoformat(), appuntamenti=stati_da(r['totale']), **occupazione_da(r['totale']),
                stanze=[dict(nome=stanze[y['id']], appuntamenti=stati_da(y), **occupazione_da(y))
                        for y in sorted(r['stanze'], key=lambda y: y['id'])],
                interventi=stati_da(ambulatori.riepilogo_periodo(s, st, da, a, adesso, parte='sala')['totale']),
                incassi_metodo=metodi)
        strutture.append({'nome': nome, 'giorni': giorni, 'periodi': per_periodo})
    if pubblico == 'reparto':           # il Reparto non vede gli incassi, da nessuna parte
        for x in strutture:
            for g in x['giorni']:
                del g['incassi']
            for v in x['periodi'].values():
                del v['incassi_metodo']
    return {'formato': 1, 'tipo': 'storico', 'pubblico': pubblico, 'creato': adesso.strftime('%Y-%m-%dT%H:%M'),
            'strutture': strutture}


def pacchetto_oggi(s, adesso):
    """Il pacchetto «oggi», uguale per tutti: per ogni struttura attiva, in ordine di id, gli appuntamenti di oggi
    nei cinque stati, quanti prenotati da confermare nel prossimo giorno con appuntamenti e le mezze giornate da qui a
    live.GIORNI_AVANTI giorni: quante in tutto (senza quelle passate e chiuse) e quante senza medico."""
    oggi = adesso.date()
    strutture = []
    for st, nome in strutture_del_pacchetto(s):
        r = live.riepilogo(s, st, adesso)
        celle = [c for g in r['libere_tabella']['giorni'] for riga in g['celle'] for c in riga]
        giorno = r['oggi']['prossimo_giorno']
        # senza appuntamenti nei prossimi 14 giorni live ripiega su domani: nel pacchetto allora il giorno e' null e il
        # numero 0 (live direbbe 0 lo stesso, tranne con una disdetta fra la sua lettura e questa)
        if giorno and not servizi.elenco_giorno(s, date.fromisoformat(giorno), st.id, STATI_ATTIVI):
            giorno = None
        strutture.append({
            'nome': nome,
            'giorno': oggi.isoformat(),
            'appuntamenti': stati_da(ambulatori.riepilogo_periodo(s, st, oggi, oggi, adesso)['totale']),
            'da_confermare': {'giorno': giorno, 'numero': r['oggi']['da_confermare'] if giorno else 0},
            'mezze_prossime': {'totale': celle.count('libera') + celle.count('occupata'),
                               'libere': celle.count('libera')},
        })
    return {'formato': 1, 'tipo': 'oggi', 'creato': adesso.strftime('%Y-%m-%dT%H:%M'), 'strutture': strutture}


# ===================================================================== lo schema fisso
# Le chiavi permesse a ogni livello e che cosa ci va: un gruppo {...}, un elenco [x] (tanti x) o una foglia (i nomi di
# _FOGLIE). Ogni chiave e' obbligatoria, tranne due periodi dello storico: il lunedi manca la settimana, il primo del
# mese manca il mese (la settimana scorsa e il mese scorso ci sono sempre).
_POSSONO_MANCARE = ('settimana', 'mese')
_NUMERI = dict.fromkeys(('totale',) + STATI, 'numero')
_INCASSO = {'numero': 'numero', 'cent': 'numero'}
_OCCUPAZIONE = dict.fromkeys(('minuti_turno', 'minuti_occupati', 'mezze', 'libere'), 'numero')
SCHEMA_OGGI = {'formato': 'visto', 'tipo': 'visto', 'creato': 'creato', 'strutture': [{
    'nome': 'struttura', 'giorno': 'data', 'appuntamenti': _NUMERI,
    'da_confermare': {'giorno': 'data o null', 'numero': 'numero'},
    'mezze_prossime': {'totale': 'numero', 'libere': 'numero'}}]}


def _schema_storico(incassi):
    """Lo schema dello storico: per la Direzione con gli incassi, per il Reparto senza (le chiavi non ci devono essere)."""
    giorno = {'data': 'data', 'appuntamenti': _NUMERI}
    periodo = dict(da='data', a='data', appuntamenti=_NUMERI, **_OCCUPAZIONE,
                   stanze=[dict(nome='stanza', appuntamenti=_NUMERI, **_OCCUPAZIONE)], interventi=_NUMERI)
    if incassi:
        giorno['incassi'] = _INCASSO
        periodo['incassi_metodo'] = dict.fromkeys(METODI, _INCASSO)
    return {'formato': 'visto', 'tipo': 'visto', 'pubblico': 'visto', 'creato': 'creato', 'strutture': [{
        'nome': 'struttura', 'giorni': [giorno], 'periodi': dict.fromkeys(PERIODI, periodo)}]}


SCHEMA_STORICO = {'direzione': _schema_storico(True), 'reparto': _schema_storico(False)}


def _chiavi(schema):
    """Le chiavi di uno schema, a ogni livello (di un elenco, quelle del suo elemento)."""
    if isinstance(schema, list):
        schema = schema[0]
    return set(schema).union(*map(_chiavi, schema.values())) if isinstance(schema, dict) else set()


# le chiavi della lista chiusa: nei messaggi si scrivono con gli spazi, anche dove non sono permesse
_CHIAVI = _chiavi(SCHEMA_OGGI) | _chiavi(SCHEMA_STORICO['direzione']) | _chiavi(SCHEMA_STORICO['reparto'])
_CONTROLLO = re.compile(r'[\x00-\x1f\x7f-\x9f]')
_DATA = '[0-9]{4}-[0-9]{2}-[0-9]{2}'
# il numero piu' grande che JavaScript tiene esatto (Number.MAX_SAFE_INTEGER): la pagina vede gli stessi numeri, e le
# somme restano corte (Python non scrive un intero di piu' di 4300 cifre: il messaggio d'errore si fermerebbe)
_MASSIMO = 2 ** 53 - 1


def _vera(v, forma, formato):
    """v e' un testo scritto proprio cosi' (solo cifre, due per mese, giorno, ore e minuti) ed e' una data vera."""
    try:
        return bool(re.fullmatch(forma, v)) and bool(datetime.strptime(v, formato))
    except (TypeError, ValueError):
        return False


# che cosa va bene in ogni foglia dello schema, e come si dice quando non va
_FOGLIE = {
    'visto': (lambda v: True, ''),                  # formato, tipo e pubblico: guardati prima di scegliere lo schema
    'numero': (lambda v: type(v) is int and 0 <= v <= _MASSIMO,                                   # True non lo e'
               'deve essere un numero intero da 0 a %d' % _MASSIMO),
    'data': (lambda v: _vera(v, _DATA, '%Y-%m-%d'), 'deve essere una data vera, come 2026-12-11'),
    'data o null': (lambda v: v is None or _vera(v, _DATA, '%Y-%m-%d'),
                    'deve essere una data vera, come 2026-12-11, o null'),
    'creato': (lambda v: _vera(v, _DATA + 'T[0-9]{2}:[0-9]{2}', '%Y-%m-%dT%H:%M'),
               'deve essere giorno e ora, come 2026-12-11T10:30'),
    'struttura': (lambda v: isinstance(v, str) and 1 <= len(v) <= 80 and not _CONTROLLO.search(v),
                  'deve avere da 1 a 80 caratteri, senza caratteri di controllo'),
    'stanza': (lambda v: isinstance(v, str) and bool(re.fullmatch('Stanza [0-9]{1,3}', v)),
               'deve essere «Stanza» e un numero, come «Stanza 1»'),
}


# ===================================================================== il controllo
def controlla_pacchetto(p):
    """Gli errori del pacchetto in italiano semplice, ognuno con il posto dove sta («Centro Nord, settimana: i cinque
    stati fanno 9, il totale è 10»); una lista vuota vuol dire buono. Prima la forma, con lo schema fisso (chiavi
    permesse e obbligatorie, numeri, date e nomi), poi le regole dei numeri. Qualunque cosa arrivi (None, un elenco,
    tipi sbagliati, chiavi che mancano) non si ferma con un'eccezione: da' una lista di errori."""
    if not isinstance(p, dict):
        return ['Pacchetto: non è nel formato giusto']
    if type(p.get('formato')) is not int or p['formato'] != 1:          # True varrebbe 1
        return ['Pacchetto: «formato» deve essere 1']
    if p.get('tipo') == 'oggi':
        schema = SCHEMA_OGGI            # senza «pubblico»: se c'e', e' una chiave in piu'
    elif p.get('tipo') != 'storico':
        return ['Pacchetto: «tipo» deve essere «oggi» o «storico»']
    elif p.get('pubblico') not in ('direzione', 'reparto'):    # non «in SCHEMA_STORICO»: con un elenco cadrebbe
        return ['Pacchetto: «pubblico» deve essere «direzione» o «reparto»']
    else:
        schema = SCHEMA_STORICO[p['pubblico']]
    errori = []
    _forma(p, schema, '', errori)
    if not errori:                      # le regole dei numeri solo su un pacchetto con la forma giusta
        for nome in _ripetuti(st['nome'] for st in p['strutture']):     # la pagina non le distinguerebbe
            errori.append('%s: c\'è più di una struttura con questo nome' % nome)
        for st in p['strutture']:
            if p['tipo'] == 'oggi':
                _regole_oggi(st, errori)
            else:
                _regole_storico(st, p['creato'][:10], errori)
    return errori


def _ripetuti(valori):
    """I valori che ci sono piu' di una volta, ognuno una volta sola."""
    visti, doppi = set(), []
    for v in valori:
        if v in visti and v not in doppi:
            doppi.append(v)
        visti.add(v)
    return doppi


def _dove(prima, pezzo):
    return '%s, %s' % (prima, pezzo) if prima else pezzo


def _nome(x, schema, ripiego):
    """Come chiamare nei messaggi un elemento di un elenco: il suo nome o la sua data, se vanno bene."""
    campo = 'nome' if 'nome' in schema else 'data'
    return x[campo] if isinstance(x, dict) and _FOGLIE[schema[campo]][0](x.get(campo)) else ripiego


def _forma(v, schema, dove, errori):
    """Confronta il gruppo v con lo schema: chiavi in piu', chiavi che mancano, foglie sbagliate. Nei messaggi le
    chiavi della lista chiusa con gli spazi, come le legge la segreteria («mezze prossime»), anche dove non sono
    permesse («incassi metodo» nel Reparto); una che non e' in nessuno schema com'e' («__proto__»)."""
    luogo = dove or 'Pacchetto'
    for k in v:
        if k in schema:
            continue
        if not isinstance(k, str):      # non si scrive: con 5000 cifre str() si fermerebbe
            errori.append('%s: c\'è una chiave che non è un testo' % luogo)
        else:
            errori.append('%s: «%s» non è fra i dati permessi'
                          % (luogo, k.replace('_', ' ') if k in _CHIAVI else k[:40]))
    for k, sotto in schema.items():
        x, chiave = v.get(k), k.replace('_', ' ')
        if k not in v:
            if k not in _POSSONO_MANCARE:
                errori.append('%s: manca «%s»' % (luogo, chiave))
        elif isinstance(sotto, str):
            if not _FOGLIE[sotto][0](x):
                errori.append('%s: «%s» %s' % (luogo, chiave, _FOGLIE[sotto][1]))
        elif not isinstance(x, type(sotto)):        # un gruppo dove va un gruppo, un elenco dove va un elenco
            errori.append('%s: «%s» non è nel formato giusto' % (luogo, chiave))
        elif isinstance(sotto, dict):
            # gli appuntamenti sono il numero principale e i periodi si nominano da soli: non allungano il posto
            _forma(x, sotto, dove if k in ('appuntamenti', 'periodi') else _dove(dove, chiave), errori)
        else:
            for i, y in enumerate(x):
                qui = _dove(dove, _nome(y, sotto[0], '%s n. %d' % (chiave, i + 1)))
                if isinstance(y, dict):
                    _forma(y, sotto[0], qui, errori)
                else:
                    errori.append('%s: non è nel formato giusto' % qui)


def _cinque(n, dove, errori):
    fanno = sum(n[k] for k in STATI)
    if fanno != n['totale']:
        errori.append('%s: i cinque stati fanno %d, il totale è %d' % (dove, fanno, n['totale']))


def _somma(tutto, parti, dove, chi, errori):
    """Le parti (le stanze o i giorni) sommano agli appuntamenti del periodo, stato per stato."""
    for k in ('totale',) + STATI:
        fanno = sum(x[k] for x in parti)
        if fanno != tutto[k]:
            errori.append('%s: sommando %s, «%s» fa %d invece di %d' % (dove, chi, k.replace('_', ' '), fanno, tutto[k]))


def _regole_oggi(st, errori):
    _cinque(st['appuntamenti'], st['nome'], errori)
    if st['da_confermare']['giorno'] is None and st['da_confermare']['numero']:
        errori.append('%s: da confermare senza un giorno, il numero deve essere 0' % st['nome'])
    m = st['mezze_prossime']
    if m['libere'] > m['totale']:
        errori.append('%s: nei prossimi giorni le mezze giornate senza medico sono %d, più di tutte (%d)'
                      % (st['nome'], m['libere'], m['totale']))


def _regole_storico(st, oggi, errori):
    """oggi: il giorno di «creato». Le date AAAA-MM-GG si confrontano anche come testo."""
    if len(st['giorni']) > 61:      # dal primo del mese scorso a ieri sono al massimo 61: il 31, dopo un mese di 31
        errori.append('%s: i giorni sono %d, più dei 61 che lo storico può avere (dal primo del mese scorso a ieri)'
                      % (st['nome'], len(st['giorni'])))
    for g in st['giorni']:
        _cinque(g['appuntamenti'], _dove(st['nome'], g['data']), errori)
        if g['data'] >= oggi:
            errori.append('%s: nello storico ci sono solo i giorni fino a ieri (il pacchetto è del %s)'
                          % (_dove(st['nome'], g['data']), oggi))
    for data in _ripetuti(g['data'] for g in st['giorni']):
        errori.append('%s: il giorno c\'è più di una volta' % _dove(st['nome'], data))
    for chiave, x in st['periodi'].items():
        dove = _dove(st['nome'], chiave.replace('_', ' '))
        if x['da'] > x['a']:            # un difetto, un messaggio: gli altri conti del periodo non avrebbero senso
            errori.append('%s: comincia il %s, dopo la fine (il %s)' % (dove, x['da'], x['a']))
            continue
        for nome in _ripetuti(r['nome'] for r in x['stanze']):
            errori.append('%s: c\'è più di una stanza con questo nome' % _dove(dove, nome))
        for qui, d in [(dove, x)] + [(_dove(dove, r['nome']), r) for r in x['stanze']]:
            _cinque(d['appuntamenti'], qui, errori)
            if d['libere'] > d['mezze']:
                errori.append('%s: le mezze giornate senza medico sono %d, più di tutte (%d)' % (qui, d['libere'], d['mezze']))
            if d['minuti_occupati'] > d['minuti_turno']:
                errori.append('%s: i minuti occupati sono %d, più dei minuti di turno (%d)'
                              % (qui, d['minuti_occupati'], d['minuti_turno']))
        _cinque(x['interventi'], _dove(dove, 'interventi'), errori)
        _somma(x['appuntamenti'], [r['appuntamenti'] for r in x['stanze']], dove, 'le stanze', errori)
        # ogni giorno fra da e a deve esserci
        nel_periodo = [g for g in st['giorni'] if x['da'] <= g['data'] <= x['a']]
        if len({g['data'] for g in nel_periodo}) < (date.fromisoformat(x['a']) - date.fromisoformat(x['da'])).days + 1:
            errori.append('%s: mancano dei giorni fra il %s e il %s' % (dove, x['da'], x['a']))
            continue
        _somma(x['appuntamenti'], [g['appuntamenti'] for g in nel_periodo], dove, 'i giorni', errori)
        if 'incassi_metodo' in x:       # la Direzione: gli stessi pagamenti, per giorno e per modo di pagamento
            for k, chi in (('numero', 'i pagamenti'), ('cent', 'i centesimi incassati')):
                giorni = sum(g['incassi'][k] for g in nel_periodo)
                metodi = sum(m[k] for m in x['incassi_metodo'].values())
                if giorni != metodi:
                    errori.append('%s: %s sono %d sommando i giorni e %d sommando i modi di pagamento'
                                  % (dove, chi, giorni, metodi))


# ===================================================================== gli indirizzi
# Solo i nomi di queste liste: nessun altro file delle cartelle della pagina e dei caratteri si legge da qui
_FILE_PAGINA = ('cruscotto.css', 'cruscotto.js')
_CARATTERI = ('inter-latin.woff2', 'inter-latin-ext.woff2', 'manrope-latin.woff2', 'manrope-latin-ext.woff2')
_PACCHETTI = {'oggi.json': None, 'storico-direzione.json': 'direzione', 'storico-reparto.json': 'reparto'}


@bp.route('/cruscotto-online/')
def pagina():
    return send_from_directory(os.path.join(current_app.static_folder, 'cruscotto_online'), 'index.html')


@bp.route('/cruscotto-online/<nome>')
def file_pagina(nome):
    if nome not in _FILE_PAGINA:
        abort(404)
    return send_from_directory(os.path.join(current_app.static_folder, 'cruscotto_online'), nome)


@bp.route('/cruscotto-online/fonts/<nome>')
def carattere(nome):
    if nome not in _CARATTERI:
        abort(404)
    return send_from_directory(os.path.join(current_app.static_folder, 'fonts'), nome)


@bp.route('/cruscotto-online/dati/<nome>')
def dati(nome):
    """Il pacchetto, solo se passa il suo controllo. Un salvataggio fatto mentre si costruisce (un pagamento annullato
    fra due letture) puo' far tornare male i numeri di un pacchetto giusto: allora si rifa' una volta, rileggendo
    tutto, e solo se non torna di nuovo si risponde 500, con una riga nel registro."""
    if nome not in _PACCHETTI:
        abort(404)
    s, pubblico = ses(), _PACCHETTI[nome]
    for _ in range(2):
        adesso = datetime.now()
        p = pacchetto_storico(s, adesso, pubblico) if pubblico else pacchetto_oggi(s, adesso)
        errori = controlla_pacchetto(p)
        if not errori:
            return json_sicuro(p)
        s.expire_all()          # il secondo giro rilegge dal database anche quello che il primo aveva gia' letto
    logging.error('cruscotto online, %s: numeri che non tornano (%d in tutto): %s', nome, len(errori),
                  '; '.join(errori[:5]))
    return json_sicuro({'errore': 'numeri che non tornano', 'dettagli': errori}), 500
