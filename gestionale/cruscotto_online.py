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
solo se passano il controllo (pacchetto_controllato).

Dal passo 2 i pacchetti dicono anche quando arriva il prossimo («prossimo»,
dagli orari fissi: vedi orari) e, nell'«oggi», a che ora finisce la giornata
di ogni struttura («fine_giornata»). I numeri delle stanze sono salvati
(cruscotto_stanze, vedi nomi_stanze): una stanza tiene il suo anche quando
un'altra diventa sala operatoria o cambia struttura.

Lo storico ha anche i numeri della crescita: ogni periodo con i due con cui si
confronta (confronti: quello prima e quello di un anno prima), i totali degli
ultimi 26 mesi e quelli delle ultime 13 settimane. Un confronto c'e' solo se la
struttura lavorava gia' per tutto quel periodo (_coperto)."""
import calendar
import functools
import json
import logging
import os
import re
import threading
from collections import Counter
from datetime import date, datetime, time, timedelta

from flask import Blueprint, abort, current_app, send_from_directory
from sqlalchemy import func, select

import ambulatori
import calendario
import cassa
import live
import modelli
import servizi
from comune import json_sicuro
from modelli import METODI_PAGAMENTO, STATI_ATTIVI, Appuntamento, Risorsa, Struttura

bp = Blueprint('cruscotto_online', __name__)
_fornitore = None
_lucchetto = threading.Lock()       # quello dei salvataggi del programma, da collega(); questo solo senza

# la lista chiusa: i cinque stati degli appuntamenti (i gruppi di ambulatori.GRUPPI_PERIODO, che sommano al totale),
# i quattro periodi dello storico e i modi di pagamento degli incassi
STATI = ('fatti', 'non_presentati', 'disdetti', 'da_segnare', 'da_fare')
PERIODI = ('settimana', 'settimana_scorsa', 'mese', 'mese_scorso')
METODI = ('contanti', 'pos', 'bonifico', 'assegno', 'altro')


def collega(app, fornitore_sessione, lucchetto=None):
    global _fornitore, _lucchetto
    _fornitore = fornitore_sessione
    if lucchetto is not None:
        _lucchetto = lucchetto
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


def _stanze_salvate(valore):
    """I numeri salvati delle stanze, {'<id stanza>': [id struttura, numero]}. Un valore rovinato (non JSON, non in
    questa forma, o con lo stesso numero a due stanze di una struttura) vale come vuoto, con una riga nel registro
    senza il valore: i numeri si rifanno e i pacchetti partono lo stesso."""
    try:
        d = json.loads(valore or '{}')
    except (ValueError, RecursionError):
        d = None
    # al massimo 999: lo schema vuole «Stanza» e tre cifre
    if isinstance(d, dict) and all(re.fullmatch('[1-9][0-9]*', k) and type(v) is list and len(v) == 2
                                   and all(type(x) is int for x in v) and 1 <= v[1] <= 999 for k, v in d.items()) \
            and len({tuple(v) for v in d.values()}) == len(d):
        return d
    logging.warning('cruscotto online: i numeri salvati delle stanze non si leggono, li rifaccio')
    return {}


def _numera(salvate, struttura_id, ids):
    """salvate con un numero per ogni stanza di ids: chi lo ha gia' per questa struttura lo tiene, le altre (nuove o
    arrivate da un'altra struttura), in ordine di id, prendono il piu' grande salvato per questa struttura + 1. Quelli
    di una stanza diventata sala operatoria o tolta restano salvati, e di solito non si ridanno: ma SQLite puo' ridare a
    una stanza nuova l'id di quella tolta, se era il piu' alto, e con l'id torna il numero."""
    nuove = dict(salvate)
    for i in ids:
        if nuove.get(str(i), [None])[0] != struttura_id:
            nuove[str(i)] = [struttura_id, max([n for sid, n in nuove.values() if sid == struttura_id], default=0) + 1]
    return nuove


def nomi_stanze(s, st):
    """I nomi delle stanze nei pacchetti, {id: 'Stanza N'} in ordine di numero: tutte le stanze della struttura tranne
    le sale operatorie, attive o no. Mai il nome vero, che puo' dire chi ci lavora. I numeri sono salvati in
    cruscotto_stanze (vedi _numera). Se cambia qualcosa, sotto il lucchetto del programma si rileggono dal database (un
    altro lavoro puo' averli appena scritti), si rifanno su quello letto e si salvano con un commit di s. Per questo
    non si chiama mai tenendo il lucchetto: chiuso due volte, fermerebbe il programma."""
    ids = sorted(r.id for r in st.risorse if r.tipo != ambulatori.TIPO_SALA)
    salvate = _stanze_salvate(modelli.leggi_impostazione(s, 'cruscotto_stanze'))
    nuove = _numera(salvate, st.id, ids)
    if nuove != salvate:
        with _lucchetto:
            riga = s.get(modelli.Impostazione, 'cruscotto_stanze', populate_existing=True)
            salvate = _stanze_salvate(riga.valore if riga is not None else '')
            nuove = _numera(salvate, st.id, ids)
            if nuove != salvate:
                modelli.scrivi_impostazione(s, 'cruscotto_stanze', json.dumps(nuove))
                s.commit()
    return {i: 'Stanza %d' % n for n, i in sorted((nuove[str(i)][1], i) for i in ids)}


def periodi(oggi):
    """I periodi dello storico di oggi, {nome: (da, a)} nell'ordine di PERIODI, tutti fino a ieri: la settimana da
    lunedi, la settimana scorsa, il mese dal primo e il mese scorso. Il lunedi la settimana non c'e', il primo del
    mese non c'e' il mese: comincerebbero oggi, e oggi non e' finito."""
    ieri, lunedi, primo = oggi - timedelta(days=1), calendario.lunedi_di(oggi), oggi.replace(day=1)
    fine_mese_scorso = primo - timedelta(days=1)
    tutti = {'settimana': (lunedi, ieri), 'settimana_scorsa': (lunedi - timedelta(days=7), lunedi - timedelta(days=1)),
             'mese': (primo, ieri), 'mese_scorso': (fine_mese_scorso.replace(day=1), fine_mese_scorso)}
    return {k: (da, a) for k, (da, a) in tutti.items() if da <= a}


# quanti ne ha lo storico, al massimo. I mesi: quello in corso e i 25 prima, cosi' ognuno degli ultimi 13 trova anche lo
# stesso mese di un anno prima
MESI = 26
SETTIMANE = 13


def mesi_prima(g, n):
    """Lo stesso giorno n mesi prima, o l'ultimo del mese se quel giorno non c'e'. Con n negativo, dopo."""
    anno, mese = divmod(g.year * 12 + g.month - 1 - n, 12)
    return date(anno, mese + 1, min(g.day, calendar.monthrange(anno, mese + 1)[1]))


def confronti(oggi):
    """I due periodi con cui si confronta ognuno di periodi(oggi), {nome: {'prima': (da, a), 'anno': (da, a)}}: quello
    prima e quello di un anno prima. Le settimane 7 e 364 giorni prima, dallo stesso giorno della settimana; il mese,
    gli stessi giorni di 1 e di 12 mesi prima; il mese scorso, sempre un mese intero."""
    def indietro(k, da, a, mesi, giorni):
        if k == 'mese':
            return mesi_prima(da, mesi), mesi_prima(a, mesi)
        if k == 'mese_scorso':
            return mesi_prima(da, mesi), mesi_prima(da, mesi - 1) - timedelta(days=1)
        return da - timedelta(days=giorni), a - timedelta(days=giorni)
    return {k: {'prima': indietro(k, da, a, 1, 7), 'anno': indietro(k, da, a, 12, 364)}
            for k, (da, a) in periodi(oggi).items()}


def _da_quando(quanti):
    """Il giorno in cui la struttura ha cominciato, da quanti appuntamenti ha ogni suo giorno ({AAAA-MM-GG: numero});
    None se i giorni sono meno di due. Quelli di prova, prima dell'inizio vero, non contano: finiscono con l'ultimo, fra
    i primi 24 giorni, per cui vale almeno una di queste:
    - nessun giorno fin li' supera un terzo della media dei 12 dopo. Vale anche per chi comincia piano, con le agende di
      una stanza alla volta: non e' crescita;
    - subito dopo c'e' un vuoto lungo almeno il doppio di ognuno dei sei che lo seguono. Dal settimo giorno serve anche
      che nessuno fin li' arrivi a quella media, se no il vuoto e' una chiusura."""
    # shortcut: nelle prime settimane, con pochi giorni dopo, anche un fine settimana o una chiusura sembrano la fine
    # delle prove, e l'inizio esce piu' avanti di quello vero. Piu' di sei giorni di prova, se anche uno solo ha tanti
    # appuntamenti quanti quelli veri (o piu' di un terzo, senza un vuoto lungo), non si distinguono dal lavoro, e
    # l'inizio esce piu' indietro. Se da' fastidio, farlo scrivere nei dati della struttura
    giorni, inizio, piu = sorted(quanti), 0, 0
    vuoti = [_giorni_fra(x, y) for x, y in zip(giorni, giorni[1:])]
    for n, vuoto in enumerate(vuoti[:24]):
        piu = max(piu, quanti[giorni[n]])
        dopo = [quanti[g] for g in giorni[n + 1:n + 13]]
        media = sum(dopo) / len(dopo)
        lungo = vuoti[n + 1:] and vuoto >= 2 * max(vuoti[n + 1:n + 7])
        if 3 * piu <= media or lungo and (n < 6 or piu < media):
            inizio = n + 1
    return giorni[inizio] if vuoti else None


def _coperto(aperti, inizio):
    """Vero se la struttura lavorava gia' per tutto un periodo: ha giorni aperti (qui, in ordine) e aveva cominciato al
    piu' tardi il primo. Da quando ha cominciato, lavora: una settimana senza appuntamenti non e' un altro inizio."""
    return bool(aperti) and inizio is not None and inizio <= aperti[0]


# ===================================================================== gli orari fissi
# Una struttura attiva manda in un giorno di apertura senza chiusure (e senza un festivo che la chiude), o in un giorno
# con almeno un appuntamento attivo in una sua stanza che non e' una sala operatoria. Manda da apertura - MARGINE a
# chiusura + MARGINE, ogni PASSO e alla fine: gli orari fissi di un giorno sono quelli di tutte le strutture insieme.
MARGINE = timedelta(minutes=30)
PASSO = timedelta(minutes=30)
GIORNI_AVANTI = 62          # quanti giorni si guarda avanti per il prossimo orario: piu' di due mesi


def _con_appuntamenti(s, dal, al):
    """Le coppie (id struttura, giorno) con almeno un appuntamento attivo in una stanza che non e' una sala operatoria,
    dal giorno dal al giorno al compresi, con una lettura sola."""
    righe = s.execute(select(Risorsa.struttura_id, Appuntamento.inizio)
                      .join(Risorsa, Appuntamento.risorsa_id == Risorsa.id)
                      .where(Appuntamento.stato.in_(STATI_ATTIVI), Risorsa.tipo != ambulatori.TIPO_SALA,
                             Appuntamento.inizio >= datetime.combine(dal, time(0)),
                             Appuntamento.inizio < datetime.combine(al + timedelta(days=1), time(0))))
    return {(struttura_id, inizio.date()) for struttura_id, inizio in righe}


def finestra(s, st, g, regole=None, con_appuntamenti=None):
    """La finestra di invio di st nel giorno g, (inizio, fine), o None se quel giorno st non manda: da apertura -
    MARGINE a chiusura + MARGINE, dentro il giorno (al piu' dalle 0:00 alle 23:59). regole (servizi.Regole) e
    con_appuntamenti (di _con_appuntamenti) devono comprendere g; senza, si leggono per g."""
    if not st.attiva:
        return None
    if regole is None:
        regole = servizi.Regole(s, g, g)
    if con_appuntamenti is None:
        con_appuntamenti = _con_appuntamenti(s, g, g)
    info = regole.giorno(g, st)
    if not ((info['giorno_di_apertura'] and not info['chiusura'] and not info['chiude_festivo'])
            or (st.id, g) in con_appuntamenti):
        return None
    inizio = max(datetime.combine(g, st.apertura) - MARGINE, datetime.combine(g, time(0)))
    fine = min(datetime.combine(g, st.chiusura) + MARGINE, datetime.combine(g, time(23, 59)))
    return (inizio, fine) if inizio < fine else None        # una finestra vuota: quel giorno non manda


def orari(s, g, regole=None, con_appuntamenti=None, attive=None):
    """Gli orari fissi del giorno g, in ordine: di ogni struttura attiva che manda, l'inizio della sua finestra e poi
    ogni PASSO, e la fine; tutte le strutture insieme. regole e con_appuntamenti come in finestra; attive, le strutture
    attive: senza, si leggono."""
    if regole is None:
        regole = servizi.Regole(s, g, g)
    if con_appuntamenti is None:
        con_appuntamenti = _con_appuntamenti(s, g, g)
    if attive is None:
        attive = s.scalars(select(Struttura).where(Struttura.attiva == True))
    tutti = set()
    for st in attive:
        f = finestra(s, st, g, regole, con_appuntamenti)
        if f:
            t, fine = f
            while t < fine:
                tutti.add(t)
                t += PASSO
            tutti.add(fine)
    return sorted(tutti)


def _orari_da(s, dal):
    """Gli orari fissi dei GIORNI_AVANTI giorni da dal, un giorno alla volta; regole, appuntamenti e strutture letti una
    volta."""
    al = dal + timedelta(days=GIORNI_AVANTI - 1)
    regole, con = servizi.Regole(s, dal, al), _con_appuntamenti(s, dal, al)
    attive = s.scalars(select(Struttura).where(Struttura.attiva == True)).all()
    for n in range(GIORNI_AVANTI):
        yield orari(s, dal + timedelta(days=n), regole, con, attive)


def prossimo_orario(s, dopo):
    """Il primo orario fisso piu' tardi di dopo (uguale non basta), cercando per GIORNI_AVANTI giorni da quello di
    dopo, compreso; None se non c'e'."""
    return next((t for o in _orari_da(s, dopo.date()) for t in o if t > dopo), None)


def primo_del_giorno_dopo(s, g):
    """Il primo orario del primo giorno di invio fra il giorno dopo g e GIORNI_AVANTI giorni dopo g; None se non c'e'."""
    return next((o[0] for o in _orari_da(s, g + timedelta(days=1)) if o), None)


def _ora(t):
    """Un'ora nei pacchetti, AAAA-MM-GGTHH:MM, o None."""
    return t.strftime('%Y-%m-%dT%H:%M') if t else None


# i modi di pagamento del programma con le chiavi del pacchetto ('CONTANTI' -> 'contanti'); un modo vuoto o che il
# pacchetto non conosce va in «altro»
_METODO = {k: k.lower() for k, _ in METODI_PAGAMENTO if k.lower() in METODI}


def pacchetto_storico(s, adesso, pubblico):
    """Il pacchetto «storico» per pubblico, 'direzione' o 'reparto'. Per ogni struttura attiva, in ordine di id: i
    giorni dal primo del mese scorso a ieri, con gli appuntamenti nei cinque stati; i periodi di periodi(), ognuno con
    i giorni aperti, gli appuntamenti, i minuti e le mezze giornate, le stesse cose per stanza (con i nomi di
    nomi_stanze, in ordine di numero) e gli interventi delle sale operatorie; dentro ogni periodo i suoi confronti
    («prima» e «anno»), con gli stessi numeri; i totali dei mesi e delle settimane. Per la Direzione anche gli incassi,
    per giorno di pagamento: in ogni giorno quanti pagamenti e quanti centesimi, in ogni periodo per modo di
    pagamento, nei confronti, nei mesi e nelle settimane il totale («incassato»). Oggi mai: non e' finito. Con
    «prossimo», quando arriva il prossimo: il primo orario fisso del primo giorno di invio dopo oggi."""
    if pubblico not in ('direzione', 'reparto'):
        raise ValueError('pubblico deve essere «direzione» o «reparto», non %r' % (pubblico,))
    oggi = adesso.date()
    primo, ieri = periodi(oggi)['mese_scorso'][0], oggi - timedelta(days=1)
    # al massimo 61 giorni, il 31 del mese dopo un mese di 31: di piu' vorrebbe dire un errore nei periodi
    if (ieri - primo).days + 1 > 61:
        raise ValueError('lo storico andrebbe dal %s al %s: più di 61 giorni' % (primo, ieri))
    strutture = [dict(nome=nome, **_storico_di(s, st, adesso)) for st, nome in strutture_del_pacchetto(s)]
    p = {'formato': 1, 'tipo': 'storico', 'pubblico': 'direzione', 'creato': adesso.strftime('%Y-%m-%dT%H:%M'),
         'prossimo': _ora(primo_del_giorno_dopo(s, oggi)), 'strutture': strutture}
    return per_reparto(p) if pubblico == 'reparto' else p


def per_reparto(p):
    """Lo storico della Direzione come lo vede il Reparto: una copia senza gli incassi, da nessuna parte."""
    def senza(x):
        if isinstance(x, dict):
            return {k: senza(v) for k, v in x.items() if k not in ('incassi', 'incassi_metodo', 'incassato')}
        return [senza(y) for y in x] if isinstance(x, list) else x
    return dict(senza(p), pubblico='reparto')


def _storico_di(s, st, adesso):
    """I numeri di una struttura nello storico della Direzione (vedi pacchetto_storico). Ogni numero viene da
    riepilogo_periodo con proprio quelle date, mai sommando i giorni di una lettura piu' lunga, che conta in un altro
    modo i turni di una stanza spenta. Le stesse date si leggono una volta sola, e i pagamenti una volta per tutti."""
    oggi = adesso.date()
    ieri, quali, basi = oggi - timedelta(days=1), periodi(oggi), confronti(oggi)
    stanze = nomi_stanze(s, st)
    posto = {i: n for n, i in enumerate(stanze)}        # nomi_stanze le da' in ordine di numero

    @functools.lru_cache(maxsize=None)
    def leggi(da, a, parte='ambulatori'):
        return ambulatori.riepilogo_periodo(s, st, da, a, adesso, parte)

    def aperti(da, a):
        return [g['data'] for g in leggi(da, a)['giorni'] if g['aperto'] and g['chiusa'] is None]

    # i mesi fino a ieri, dal piu' vecchio: il primo e' uno in piu', dice solo se la struttura lavorava gia'
    mesi = [(m, min(mesi_prima(m, -1) - timedelta(days=1), ieri))
            for m in (mesi_prima(oggi.replace(day=1), n) for n in range(MESI, -1, -1)) if m <= ieri]
    # quelli finiti prima del primo appuntamento, di qualunque stato e stanza, sono vuoti: non si leggono
    primo = s.scalar(select(func.min(Appuntamento.inizio)).join(Risorsa, Appuntamento.risorsa_id == Risorsa.id).where(
        Risorsa.struttura_id == st.id, Appuntamento.inizio >= datetime.combine(mesi[0][0], time(0))))
    visite = {g['data']: g['totale'] for da, a in mesi if primo and a >= primo.date()
              for g in leggi(da, a)['giorni'] if g['totale']}
    pagati = [(x.pagato_il.date().isoformat(), _METODO.get(x.pagamento, 'altro'), x.pagato_cent or 0)
              for x in cassa.incassi(s, mesi[0][0], ieri, st.id)]
    inizio, inizio_cassa = _da_quando(visite), _da_quando(Counter(g for g, _, _ in pagati))

    def incasso(da, a, metodi=METODI):
        """da e a in testo, AAAA-MM-GG."""
        cent = [c for g, m, c in pagati if da <= g <= a and m in metodi]
        return {'numero': len(cent), 'cent': sum(cent)}

    def totali(da, a):
        """Un mese o una settimana; «incassato» solo se la cassa si usava gia'."""
        r, giorni = leggi(da, a)['totale'], aperti(da, a)
        x = dict(da=da.isoformat(), a=a.isoformat(), giorni_aperti=len(giorni), appuntamenti=stati_da(r),
                 minuti_turno=int(r['minuti_turno']), minuti_occupati=int(r['minuti_occupati']))
        if _coperto(giorni, inizio_cassa):
            x['incassato'] = incasso(x['da'], x['a'])
        return x

    def confronto(da, a):
        r = leggi(da, a)
        return dict(totali(da, a), **occupazione_da(r['totale']),
                    stanze=[dict(nome=stanze[y['id']], appuntamenti=stati_da(y), **occupazione_da(y))
                            for y in sorted(r['stanze'], key=lambda y: posto[y['id']])],
                    interventi=stati_da(leggi(da, a, 'sala')['totale']))

    per_periodo = {}
    for k, date_periodo in quali.items():
        x = per_periodo[k] = confronto(*date_periodo)
        x.pop('incassato', None)                        # al suo posto gli incassi per modo di pagamento
        x['incassi_metodo'] = {m: incasso(x['da'], x['a'], (m,)) for m in METODI}
        for base, date_base in basi[k].items():
            if _coperto(aperti(*date_base), inizio):
                x[base] = confronto(*date_base)
    per_mese = []
    for da, a in mesi[1:]:
        if inizio is None or a.isoformat() < inizio:
            continue
        if aperti(da, a) and not _coperto(aperti(da, a), inizio):       # ha cominciato a meta': si conta da li'
            da = date.fromisoformat(inizio)
        per_mese.append(totali(da, a))
    lunedi = [calendario.lunedi_di(ieri) - timedelta(days=7 * n) for n in range(SETTIMANE - 1, -1, -1)]
    settimane = [(g, min(g + timedelta(days=6), ieri)) for g in lunedi]
    return {
        'giorni': [{'data': g['data'], 'appuntamenti': stati_da(g), 'incassi': incasso(g['data'], g['data'])}
                   for k in ('mese_scorso', 'mese') if k in quali for g in leggi(*quali[k])['giorni']],
        'periodi': per_periodo,
        'mesi': per_mese,
        # mai una settimana a meta': la struttura aveva gia' cominciato il primo giorno aperto
        'settimane': [totali(da, a) for da, a in settimane
                      if inizio and inizio <= (aperti(da, a) or [da.isoformat()])[0]]}


def pacchetto_oggi(s, adesso):
    """Il pacchetto «oggi», uguale per tutti: per ogni struttura attiva, in ordine di id, gli appuntamenti di oggi
    nei cinque stati, quanti prenotati da confermare nel prossimo giorno con appuntamenti e le mezze giornate da qui a
    live.GIORNI_AVANTI giorni: quante in tutto (senza quelle passate e chiuse) e quante senza medico. Con «prossimo»,
    il primo orario fisso dopo «creato» (adesso al minuto), e in ogni struttura «fine_giornata», la fine della sua
    finestra di oggi (None se oggi non manda)."""
    oggi = adesso.date()
    regole, con = servizi.Regole(s, oggi, oggi), _con_appuntamenti(s, oggi, oggi)
    strutture = []
    for st, nome in strutture_del_pacchetto(s):
        r = live.riepilogo(s, st, adesso)
        celle = [c for g in r['libere_tabella']['giorni'] for riga in g['celle'] for c in riga]
        giorno = r['oggi']['prossimo_giorno']
        # senza appuntamenti nei prossimi 14 giorni live ripiega su domani: nel pacchetto allora il giorno e' null e il
        # numero 0 (live direbbe 0 lo stesso, tranne con una disdetta fra la sua lettura e questa)
        if giorno and not servizi.elenco_giorno(s, date.fromisoformat(giorno), st.id, STATI_ATTIVI):
            giorno = None
        f = finestra(s, st, oggi, regole, con)
        strutture.append({
            'nome': nome,
            'fine_giornata': _ora(f[1]) if f else None,
            'giorno': oggi.isoformat(),
            'appuntamenti': stati_da(ambulatori.riepilogo_periodo(s, st, oggi, oggi, adesso)['totale']),
            'da_confermare': {'giorno': giorno, 'numero': r['oggi']['da_confermare'] if giorno else 0},
            'mezze_prossime': {'totale': celle.count('libera') + celle.count('occupata'),
                               'libere': celle.count('libera')},
        })
    return {'formato': 1, 'tipo': 'oggi', 'creato': adesso.strftime('%Y-%m-%dT%H:%M'),
            'prossimo': _ora(prossimo_orario(s, adesso.replace(second=0, microsecond=0))), 'strutture': strutture}


# ===================================================================== lo schema fisso
# Le chiavi permesse a ogni livello e che cosa ci va: un gruppo {...}, un elenco [x] (tanti x) o una foglia (i nomi di
# _FOGLIE). Ogni chiave e' obbligatoria, tranne, nello storico: la settimana, che manca il lunedi, e il mese, che manca
# il primo del mese (la settimana scorsa e il mese scorso ci sono sempre); i confronti di un periodo e «incassato», che
# mancano quando la struttura, o la cassa, non lavorava gia' per tutto quel tempo (_coperto).
_POSSONO_MANCARE = ('settimana', 'mese', 'prima', 'anno', 'incassato')
_NUMERI = dict.fromkeys(('totale',) + STATI, 'numero')
_INCASSO = {'numero': 'numero', 'cent': 'numero'}
_OCCUPAZIONE = dict.fromkeys(('minuti_turno', 'minuti_occupati', 'mezze', 'libere'), 'numero')
SCHEMA_OGGI = {'formato': 'visto', 'tipo': 'visto', 'creato': 'creato', 'prossimo': 'ora o null', 'strutture': [{
    'nome': 'struttura', 'fine_giornata': 'ora o null', 'giorno': 'data', 'appuntamenti': _NUMERI,
    'da_confermare': {'giorno': 'data o null', 'numero': 'numero'},
    'mezze_prossime': {'totale': 'numero', 'libere': 'numero'}}]}


def _schema_storico(incassi):
    """Lo schema dello storico: per la Direzione con gli incassi, per il Reparto senza (le chiavi non ci devono essere)."""
    giorno = {'data': 'data', 'appuntamenti': _NUMERI}
    totali = dict(da='data', a='data', giorni_aperti='numero', appuntamenti=_NUMERI, minuti_turno='numero',
                  minuti_occupati='numero')             # un mese o una settimana
    confronto = dict(totali, **_OCCUPAZIONE, stanze=[dict(nome='stanza', appuntamenti=_NUMERI, **_OCCUPAZIONE)],
                     interventi=_NUMERI)
    periodo = dict(confronto, prima=confronto, anno=confronto)
    if incassi:
        giorno['incassi'] = totali['incassato'] = confronto['incassato'] = _INCASSO
        periodo['incassi_metodo'] = dict.fromkeys(METODI, _INCASSO)     # «incassato» no: e' una copia fatta prima
    return {'formato': 'visto', 'tipo': 'visto', 'pubblico': 'visto', 'creato': 'creato', 'prossimo': 'ora o null',
            'strutture': [{'nome': 'struttura', 'giorni': [giorno], 'periodi': dict.fromkeys(PERIODI, periodo),
                           'mesi': [totali], 'settimane': [totali]}]}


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
    'ora o null': (lambda v: v is None or _vera(v, _DATA + 'T[0-9]{2}:[0-9]{2}', '%Y-%m-%dT%H:%M'),
                   'deve essere giorno e ora, come 2026-12-11T10:30, o null'),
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
    """Come chiamare nei messaggi un elemento di un elenco: il suo nome, la sua data o, un mese e una settimana, il
    giorno in cui comincia, se vanno bene."""
    campo = next(k for k in ('nome', 'data', 'da') if k in schema)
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


def _conti(d, dove, errori):
    """Quello che vale per un periodo, una stanza e un confronto e, senza le mezze giornate, per un mese e una
    settimana."""
    _cinque(d['appuntamenti'], dove, errori)
    if 'mezze' in d and d['libere'] > d['mezze']:
        errori.append('%s: le mezze giornate senza medico sono %d, più di tutte (%d)' % (dove, d['libere'], d['mezze']))
    if d['minuti_occupati'] > d['minuti_turno']:
        errori.append('%s: i minuti occupati sono %d, più dei minuti di turno (%d)'
                      % (dove, d['minuti_occupati'], d['minuti_turno']))


def _giorni_fra(da, a):
    """Quanti giorni passano fra due date AAAA-MM-GG. Il controllo fa solo differenze: una somma, nell'anno 9999, si
    fermerebbe con un'eccezione."""
    return (date.fromisoformat(a) - date.fromisoformat(da)).days


def _regole_date(x, dove, errori):
    """Falso se x comincia dopo la fine: un difetto, un messaggio, gli altri conti non avrebbero senso."""
    if x['da'] > x['a']:
        errori.append('%s: comincia il %s, dopo la fine (il %s)' % (dove, x['da'], x['a']))
        return False
    giorni = _giorni_fra(x['da'], x['a']) + 1
    if x['giorni_aperti'] > giorni:
        errori.append('%s: i giorni aperti sono %d, ma i giorni dal %s al %s sono %d'
                      % (dove, x['giorni_aperti'], x['da'], x['a'], giorni))
    return True


def _regole_periodo(x, dove, errori):
    """Un periodo o un suo confronto, senza i giorni dello storico; falso come _regole_date."""
    if not _regole_date(x, dove, errori):
        return False
    for nome in _ripetuti(r['nome'] for r in x['stanze']):
        errori.append('%s: c\'è più di una stanza con questo nome' % _dove(dove, nome))
    for qui, d in [(dove, x)] + [(_dove(dove, r['nome']), r) for r in x['stanze']]:
        _conti(d, qui, errori)
    _cinque(x['interventi'], _dove(dove, 'interventi'), errori)
    _somma(x['appuntamenti'], [r['appuntamenti'] for r in x['stanze']], dove, 'le stanze', errori)
    return True


def _regole_mesi(st, oggi, errori):
    """I mesi uno dopo l'altro, ognuno fino alla sua fine; solo l'ultimo, quello in corso, fino a ieri."""
    mesi = st['mesi']
    if len(mesi) > MESI:
        errori.append('%s: i mesi sono %d, più dei %d che lo storico può avere' % (st['nome'], len(mesi), MESI))
    for i, x in enumerate(mesi):
        dove = _dove(st['nome'], 'mese dal ' + x['da'])
        if not _regole_date(x, dove, errori):
            continue
        anno, mese, giorno = map(int, x['a'].split('-'))
        chiuso = giorno == calendar.monthrange(anno, mese)[1] and x['a'] < oggi
        in_corso = i == len(mesi) - 1 and _giorni_fra(x['a'], oggi) == 1
        if x['da'][:7] != x['a'][:7]:
            errori.append('%s: finisce in un altro mese, il %s' % (dove, x['a']))
        elif not chiuso and not in_corso:
            errori.append('%s: finisce il %s, ma deve arrivare alla fine del mese o, se è quello in corso, a ieri (il '
                          'pacchetto è del %s)' % (dove, x['a'], oggi))
        if i:
            prima = mesi[i - 1]['da']
            if int(x['da'][:4]) * 12 + int(x['da'][5:7]) != int(prima[:4]) * 12 + int(prima[5:7]) + 1:
                errori.append('%s: non viene subito dopo il mese dal %s' % (dove, prima))
        _conti(x, dove, errori)


def _regole_settimane(st, oggi, errori):
    """Le settimane una dopo l'altra, dal lunedi alla domenica; solo l'ultima, quella in corso, fino a ieri."""
    settimane = st['settimane']
    if len(settimane) > SETTIMANE:
        errori.append('%s: le settimane sono %d, più delle %d che lo storico può avere'
                      % (st['nome'], len(settimane), SETTIMANE))
    for i, x in enumerate(settimane):
        dove = _dove(st['nome'], 'settimana dal ' + x['da'])
        if not _regole_date(x, dove, errori):
            continue
        giorni = _giorni_fra(x['da'], x['a']) + 1
        chiusa = giorni == 7 and x['a'] < oggi
        in_corso = i == len(settimane) - 1 and giorni < 7 and _giorni_fra(x['a'], oggi) == 1
        if date.fromisoformat(x['da']).weekday():
            errori.append('%s: non comincia di lunedì' % dove)
        elif not chiusa and not in_corso:
            errori.append('%s: finisce il %s, ma deve arrivare alla sua domenica o, se è quella in corso, a ieri (il '
                          'pacchetto è del %s)' % (dove, x['a'], oggi))
        if i and _giorni_fra(settimane[i - 1]['da'], x['da']) != 7:
            errori.append('%s: non viene subito dopo la settimana dal %s' % (dove, settimane[i - 1]['da']))
        _conti(x, dove, errori)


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
        if not _regole_periodo(x, dove, errori):
            continue
        for base in ('prima', 'anno'):
            y, qui = x.get(base), _dove(dove, base)
            if y and _regole_periodo(y, qui, errori) and y['a'] >= x['da']:
                errori.append('%s: finisce il %s, ma deve finire prima del periodo, che comincia il %s'
                              % (qui, y['a'], x['da']))
        # ogni giorno fra da e a deve esserci (dei confronti lo storico non ha i giorni)
        nel_periodo = [g for g in st['giorni'] if x['da'] <= g['data'] <= x['a']]
        if len({g['data'] for g in nel_periodo}) < _giorni_fra(x['da'], x['a']) + 1:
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
    _regole_mesi(st, oggi, errori)
    _regole_settimane(st, oggi, errori)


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


def pacchetto_controllato(s, pubblico=None, adesso=None):
    """Il pacchetto «oggi» (pubblico None) o lo storico di pubblico ('direzione' o 'reparto'), fatto e controllato:
    (pacchetto, errori), errori vuoto se e' buono. Un salvataggio fatto mentre si costruisce (un pagamento annullato
    fra due letture) puo' far tornare male i numeri di un pacchetto giusto: allora si rifa' una volta, rileggendo
    tutto, e gli errori sono quelli del secondo giro. Senza adesso, ogni giro prende l'ora di quel momento."""
    for _ in range(2):
        quando = adesso or datetime.now()
        p = pacchetto_oggi(s, quando) if pubblico is None else pacchetto_storico(s, quando, pubblico)
        errori = controlla_pacchetto(p)
        if not errori:
            break
        s.expire_all()          # il secondo giro rilegge dal database anche quello che il primo aveva gia' letto
    return p, errori


@bp.route('/cruscotto-online/dati/<nome>')
def dati(nome):
    """Il pacchetto, solo se passa il suo controllo (vedi pacchetto_controllato): se non torna nemmeno al secondo giro
    si risponde 500, con una riga nel registro."""
    if nome not in _PACCHETTI:
        abort(404)
    p, errori = pacchetto_controllato(ses(), _PACCHETTI[nome])
    if not errori:
        return json_sicuro(p)
    logging.error('cruscotto online, %s: numeri che non tornano (%d in tutto): %s', nome, len(errori),
                  '; '.join(errori[:5]))
    return json_sicuro({'errore': 'numeri che non tornano', 'dettagli': errori}), 500
