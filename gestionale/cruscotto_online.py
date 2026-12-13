# -*- coding: utf-8 -*-
"""Il cruscotto online del gruppo, passo 1: i numeri che il programma prepara
per la pagina del cruscotto, presi solo da una lista chiusa. I pacchetti JSON
sono tre: «oggi», uguale per tutti, e «storico» per la Direzione (con gli
incassi) e per il Reparto (senza). Dentro mai nomi o dati di pazienti, nomi di
medici, nomi veri delle stanze, testi liberi, orari di singole visite,
incassi di oggi: solo i numeri dello schema fisso scritto qui sotto.

I conti sono quelli che il programma fa gia' (ambulatori.riepilogo_periodo,
live.riepilogo): qui si sceglie soltanto che cosa esce. controlla_pacchetto
confronta un pacchetto con lo schema e con le regole dei numeri; la pagina
ripete gli stessi controlli, e le prove li fanno tutti e due sugli stessi
esempi (strumenti/cruscotto_vettori.json)."""
import re
from datetime import date, datetime

from flask import Blueprint
from sqlalchemy import select

import ambulatori
import live
import servizi
from modelli import STATI_ATTIVI, Struttura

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


def pacchetto_oggi(s, adesso):
    """Il pacchetto «oggi», uguale per tutti: per ogni struttura attiva, in ordine di id, gli appuntamenti di oggi
    nei cinque stati, quanti prenotati da confermare nel prossimo giorno con appuntamenti e le mezze giornate da qui a
    live.GIORNI_AVANTI giorni: quante in tutto (senza quelle passate e chiuse) e quante senza medico."""
    oggi = adesso.date()
    strutture = []
    for st in s.scalars(select(Struttura).where(Struttura.attiva == True).order_by(Struttura.id)).all():
        r = live.riepilogo(s, st, adesso)
        celle = [c for g in r['libere_tabella']['giorni'] for riga in g['celle'] for c in riga]
        giorno = r['oggi']['prossimo_giorno']
        # senza appuntamenti nei prossimi 14 giorni live ripiega su domani: nel pacchetto allora il giorno e' null e il
        # numero 0 (live direbbe 0 lo stesso, tranne con una disdetta fra la sua lettura e questa)
        if giorno and not servizi.elenco_giorno(s, date.fromisoformat(giorno), st.id, STATI_ATTIVI):
            giorno = None
        strutture.append({
            # il nome del programma, ma senza caratteri di controllo (Configura salva anche un tab) e al massimo di 80
            # caratteri, come vuole il controllo; fatto solo di quelli, diventa «Struttura N»
            'nome': ' '.join(_CONTROLLO.sub(' ', st.nome)[:80].split()) or 'Struttura %d' % st.id,
            'giorno': oggi.isoformat(),
            'appuntamenti': stati_da(ambulatori.riepilogo_periodo(s, st, oggi, oggi, adesso)['totale']),
            'da_confermare': {'giorno': giorno, 'numero': r['oggi']['da_confermare'] if giorno else 0},
            'mezze_prossime': {'totale': celle.count('libera') + celle.count('occupata'),
                               'libere': celle.count('libera')},
        })
    return {'formato': 1, 'tipo': 'oggi', 'creato': adesso.strftime('%Y-%m-%dT%H:%M'), 'strutture': strutture}


# ===================================================================== lo schema fisso
# Le chiavi permesse a ogni livello e che cosa ci va: un gruppo {...}, un elenco [x] (tanti x) o una foglia (i nomi di
# _FOGLIE). Ogni chiave e' obbligatoria, tranne i periodi dello storico: il lunedi' manca la settimana, il primo del
# mese manca il mese.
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
        for st in p['strutture']:
            (_regole_oggi if p['tipo'] == 'oggi' else _regole_storico)(st, errori)
    return errori


def _dove(prima, pezzo):
    return '%s, %s' % (prima, pezzo) if prima else pezzo


def _nome(x, schema, ripiego):
    """Come chiamare nei messaggi un elemento di un elenco: il suo nome o la sua data, se vanno bene."""
    campo = 'nome' if 'nome' in schema else 'data'
    return x[campo] if isinstance(x, dict) and _FOGLIE[schema[campo]][0](x.get(campo)) else ripiego


def _forma(v, schema, dove, errori):
    """Confronta il gruppo v con lo schema: chiavi in piu', chiavi che mancano, foglie sbagliate."""
    luogo = dove or 'Pacchetto'
    for k in v:
        if k not in schema:     # una chiave che non e' un testo non si scrive: con 5000 cifre str() si fermerebbe
            errori.append('%s: «%s» non è fra i dati permessi' % (luogo, k[:40]) if isinstance(k, str)
                          else '%s: c\'è una chiave che non è un testo' % luogo)
    for k, sotto in schema.items():
        x = v.get(k)
        if k not in v:
            if k not in PERIODI:
                errori.append('%s: manca «%s»' % (luogo, k))
        elif isinstance(sotto, str):
            if not _FOGLIE[sotto][0](x):
                errori.append('%s: «%s» %s' % (luogo, k, _FOGLIE[sotto][1]))
        elif not isinstance(x, type(sotto)):        # un gruppo dove va un gruppo, un elenco dove va un elenco
            errori.append('%s: «%s» non è nel formato giusto' % (luogo, k))
        elif isinstance(sotto, dict):
            # gli appuntamenti sono il numero principale e i periodi si nominano da soli: non allungano il posto
            _forma(x, sotto, dove if k in ('appuntamenti', 'periodi') else _dove(dove, k.replace('_', ' ')), errori)
        else:
            for i, y in enumerate(x):
                qui = _dove(dove, _nome(y, sotto[0], '%s n. %d' % (k, i + 1)))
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


def _regole_storico(st, errori):
    for g in st['giorni']:
        _cinque(g['appuntamenti'], _dove(st['nome'], g['data']), errori)
    for chiave, x in st['periodi'].items():
        dove = _dove(st['nome'], chiave.replace('_', ' '))
        for qui, d in [(dove, x)] + [(_dove(dove, r['nome']), r) for r in x['stanze']]:
            _cinque(d['appuntamenti'], qui, errori)
            if d['libere'] > d['mezze']:
                errori.append('%s: le mezze giornate senza medico sono %d, più di tutte (%d)' % (qui, d['libere'], d['mezze']))
            if d['minuti_occupati'] > d['minuti_turno']:
                errori.append('%s: i minuti occupati sono %d, più dei minuti di turno (%d)'
                              % (qui, d['minuti_occupati'], d['minuti_turno']))
        _cinque(x['interventi'], _dove(dove, 'interventi'), errori)
        _somma(x['appuntamenti'], [r['appuntamenti'] for r in x['stanze']], dove, 'le stanze', errori)
        # ogni giorno fra da e a deve esserci (le date AAAA-MM-GG si confrontano anche come testo)
        nel_periodo = [g for g in st['giorni'] if x['da'] <= g['data'] <= x['a']]
        if len({g['data'] for g in nel_periodo}) < (date.fromisoformat(x['a']) - date.fromisoformat(x['da'])).days + 1:
            errori.append('%s: mancano dei giorni fra il %s e il %s' % (dove, x['da'], x['a']))
        else:
            _somma(x['appuntamenti'], [g['appuntamenti'] for g in nel_periodo], dove, 'i giorni', errori)
