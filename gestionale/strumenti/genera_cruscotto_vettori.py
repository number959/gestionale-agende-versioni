# -*- coding: utf-8 -*-
"""Scrive i vettori del cruscotto online, strumenti/cruscotto_vettori.json: esempi di pacchetti, i buoni e, per ogni
cattivo, uno dei buoni con un difetto solo. Con gli stessi vettori si provano il controllo del programma
(cruscotto_online.controlla_pacchetto, in prove_cruscotto_online.py) e quello della pagina, che devono dire la stessa
cosa. Il file non si cambia a mano: si cambia qui e si rilancia, dentro gestionale/,

    python strumenti/genera_cruscotto_vettori.py strumenti/cruscotto_vettori.json

e poi le prove (prove_cruscotto_online.py controlla anche che il file sia proprio quello scritto da qui). Mai numeri
come 1.0 o 1e2 (in JavaScript diventerebbero interi): l'unico con la virgola e' 1.5."""
import calendar
import copy
import json
import sys
from datetime import date, timedelta


def stati(totale, fatti, non_presentati, disdetti, da_segnare, da_fare):
    return {'totale': totale, 'fatti': fatti, 'non_presentati': non_presentati, 'disdetti': disdetti,
            'da_segnare': da_segnare, 'da_fare': da_fare}


ZERO = stati(0, 0, 0, 0, 0, 0)
METODI = ('contanti', 'pos', 'bonifico', 'assegno', 'altro')

OGGI = {'formato': 1, 'tipo': 'oggi', 'creato': '2026-12-11T10:30', 'prossimo': '2026-12-11T11:00', 'strutture': [
    {'nome': 'Centro Nord', 'fine_giornata': '2026-12-11T20:30', 'giorno': '2026-12-11',
     'appuntamenti': stati(14, 8, 1, 1, 0, 4), 'da_confermare': {'giorno': '2026-12-14', 'numero': 9},
     'mezze_prossime': {'totale': 24, 'libere': 5}},
    {'nome': 'Centro Sud', 'fine_giornata': None, 'giorno': '2026-12-11', 'appuntamenti': stati(0, 0, 0, 0, 0, 0),
     'da_confermare': {'giorno': None, 'numero': 0}, 'mezze_prossime': {'totale': 0, 'libere': 0}}]}


def giorni(dal, al, pieni):
    """Ogni giorno da dal ad al compresi, a zero tranne quelli di pieni: {data: (appuntamenti, numero, cent)}."""
    out, g = [], date.fromisoformat(dal)
    while g <= date.fromisoformat(al):
        app, n, cent = pieni.get(g.isoformat(), (ZERO, 0, 0))
        out.append({'data': g.isoformat(), 'appuntamenti': copy.deepcopy(app), 'incassi': {'numero': n, 'cent': cent}})
        g += timedelta(days=1)
    return out


def stanza(n, app, turno, occupati, mezze, libere):
    return {'nome': 'Stanza %d' % n, 'appuntamenti': copy.deepcopy(app), 'minuti_turno': turno,
            'minuti_occupati': occupati, 'mezze': mezze, 'libere': libere}


def aperti(da, a):
    """I giorni aperti da da ad a compresi: le strutture degli esempi aprono dal lunedi al sabato."""
    primo = date.fromisoformat(da)
    return sum((primo + timedelta(days=n)).weekday() < 6 for n in range((date.fromisoformat(a) - primo).days + 1))


def periodo(da, a, app, turno, occupati, mezze, libere, stanze, interventi, **pagati):
    """pagati: {metodo: (numero, cent)}; gli altri metodi a zero."""
    return {'da': da, 'a': a, 'giorni_aperti': aperti(da, a), 'appuntamenti': copy.deepcopy(app), 'minuti_turno': turno,
            'minuti_occupati': occupati, 'mezze': mezze, 'libere': libere, 'stanze': stanze,
            'interventi': copy.deepcopy(interventi),
            'incassi_metodo': {k: dict(zip(('numero', 'cent'), pagati.get(k, (0, 0)))) for k in METODI}}


def totali(da, a, app, turno, occupati, *incassato):
    """Un mese o una settimana. incassato: (numero, cent), solo dove i pagamenti coprono."""
    x = {'da': da, 'a': a, 'giorni_aperti': aperti(da, a), 'appuntamenti': copy.deepcopy(app), 'minuti_turno': turno,
         'minuti_occupati': occupati}
    return dict(x, incassato=dict(zip(('numero', 'cent'), incassato))) if incassato else x


def confronto(da, a, app, turno, occupati, mezze, libere, stanze, interventi, *incassato):
    """Un periodo di confronto: come un periodo, ma degli incassi solo il totale (vedi totali)."""
    return dict(totali(da, a, app, turno, occupati, *incassato), mezze=mezze, libere=libere, stanze=stanze,
                interventi=copy.deepcopy(interventi))


def storico(creato, strutture, prossimo=None):
    """Senza mesi e settimane, come una struttura che non ha ancora cominciato, se la struttura non li ha."""
    return {'formato': 1, 'tipo': 'storico', 'pubblico': 'direzione', 'creato': creato, 'prossimo': prossimo,
            'strutture': [dict(st, mesi=st.get('mesi', []), settimane=st.get('settimane', [])) for st in strutture]}


def senza_incassi(p):
    """Lo stesso pacchetto per il Reparto: senza nessun incasso."""
    p = copy.deepcopy(p)
    p['pubblico'] = 'reparto'
    for st in p['strutture']:
        for g in st['giorni']:
            del g['incassi']
        for x in st['periodi'].values():
            del x['incassi_metodo']
            for base in ('prima', 'anno'):
                x.get(base, {}).pop('incassato', None)
        for x in st['mesi'] + st['settimane']:
            x.pop('incassato', None)
    return p


# lo storico di mercoledi 16/12/2026: la settimana dal lunedi 14, la settimana scorsa dal 7 al 13, il mese dal 1 al 15,
# il mese scorso novembre; i giorni dal 1/11 al 15/12. Lavoro solo il 6/11, il 14/12 e il 15/12; la settimana scorsa
# turni senza appuntamenti. Il prossimo storico arriva giovedi 17/12 alle 7:30 (gli altri storici non lo sanno: null)
SETTIMANA = stati(10, 6, 1, 2, 1, 0)
S1, S2 = stati(7, 4, 1, 1, 1, 0), stati(3, 2, 0, 1, 0, 0)
NOVEMBRE = stati(3, 2, 0, 1, 0, 0)
DIREZIONE = storico('2026-12-16T10:30', [{
    'nome': 'Centro Nord',
    'giorni': giorni('2026-11-01', '2026-12-15', {
        '2026-11-06': (NOVEMBRE, 2, 9000),
        '2026-12-14': (stati(6, 4, 1, 1, 0, 0), 3, 12000),
        '2026-12-15': (stati(4, 2, 0, 1, 1, 0), 2, 7500)}),
    'periodi': {
        'settimana': periodo('2026-12-14', '2026-12-15', SETTIMANA, 1440, 300, 8, 3,
                             [stanza(1, S1, 720, 210, 4, 1), stanza(2, S2, 720, 90, 4, 2)], stati(2, 1, 0, 1, 0, 0),
                             contanti=(2, 7000), pos=(3, 12500)),
        'settimana_scorsa': periodo('2026-12-07', '2026-12-13', ZERO, 1440, 0, 8, 4,
                                    [stanza(1, ZERO, 720, 0, 4, 2), stanza(2, ZERO, 720, 0, 4, 2)], ZERO),
        'mese': periodo('2026-12-01', '2026-12-15', SETTIMANA, 4320, 300, 24, 11,
                        [stanza(1, S1, 2160, 210, 12, 5), stanza(2, S2, 2160, 90, 12, 6)], stati(2, 1, 0, 1, 0, 0),
                        contanti=(2, 7000), pos=(3, 12500)),
        'mese_scorso': periodo('2026-11-01', '2026-11-30', NOVEMBRE, 5760, 60, 32, 16,
                               [stanza(1, NOVEMBRE, 2880, 60, 16, 7), stanza(2, ZERO, 2880, 0, 16, 9)],
                               stati(1, 1, 0, 0, 0, 0), contanti=(1, 4000), bonifico=(1, 5000))}}],
    prossimo='2026-12-17T07:30')
REPARTO = senza_incassi(DIREZIONE)

# lunedi 1/3/2027: la settimana e il mese non ci sono (comincerebbero oggi); il mese scorso e' febbraio, di 28 giorni.
# Due stanze; lavoro solo il 15/2, cosi' la settimana scorsa e' vuota. La base piccola dei cattivi del Reparto
FEB15, F1, F2 = stati(3, 1, 1, 1, 0, 0), stati(2, 1, 0, 1, 0, 0), stati(1, 0, 1, 0, 0, 0)
LUNEDI_PRIMO = senza_incassi(storico('2027-03-01T10:30', [{
    'nome': 'Centro Nord',
    'giorni': giorni('2027-02-01', '2027-02-28', {'2027-02-15': (FEB15, 0, 0)}),
    'periodi': {
        'settimana_scorsa': periodo('2027-02-22', '2027-02-28', ZERO, 720, 0, 4, 4,
                                    [stanza(1, ZERO, 360, 0, 2, 2), stanza(2, ZERO, 360, 0, 2, 2)], ZERO),
        'mese_scorso': periodo('2027-02-01', '2027-02-28', FEB15, 2880, 60, 16, 7,
                               [stanza(1, F1, 1440, 30, 8, 3), stanza(2, F2, 1440, 30, 8, 4)],
                               stati(1, 1, 0, 0, 0, 0))}}]))

# martedi 2/3/2027: la settimana e il mese sono di un giorno solo, lunedi 1/3 (da uguale ad a)
MARZO, FEB22 = stati(3, 2, 1, 0, 0, 0), stati(1, 1, 0, 0, 0, 0)
MARTEDI_DUE = storico('2027-03-02T10:30', [{
    'nome': 'Centro Nord',
    'giorni': giorni('2027-02-01', '2027-03-01', {'2027-02-22': (FEB22, 1, 3000), '2027-03-01': (MARZO, 2, 6000)}),
    'periodi': {
        'settimana': periodo('2027-03-01', '2027-03-01', MARZO, 360, 90, 2, 0, [stanza(1, MARZO, 360, 90, 2, 0)], ZERO,
                             pos=(2, 6000)),
        'settimana_scorsa': periodo('2027-02-22', '2027-02-28', FEB22, 720, 30, 4, 1,
                                    [stanza(1, FEB22, 720, 30, 4, 1)], ZERO, contanti=(1, 3000)),
        'mese': periodo('2027-03-01', '2027-03-01', MARZO, 360, 90, 2, 0, [stanza(1, MARZO, 360, 90, 2, 0)], ZERO,
                        pos=(2, 6000)),
        'mese_scorso': periodo('2027-02-01', '2027-02-28', FEB22, 2880, 30, 16, 7,
                               [stanza(1, FEB22, 2880, 30, 16, 7)], ZERO, contanti=(1, 3000))}}])


# martedi 3/11/2026: il mese scorso e' ottobre, con il cambio dell'ora del 25/10 (in Italia un giorno di 25 ore: la
# pagina che contasse i giorni con le ore sbaglierebbe)
OTT26, NOV2 = stati(2, 2, 0, 0, 0, 0), stati(1, 0, 1, 0, 0, 0)
OTTOBRE = senza_incassi(storico('2026-11-03T10:30', [{
    'nome': 'Centro Nord',
    'giorni': giorni('2026-10-01', '2026-11-02', {'2026-10-26': (OTT26, 0, 0), '2026-11-02': (NOV2, 0, 0)}),
    'periodi': {
        'settimana': periodo('2026-11-02', '2026-11-02', NOV2, 360, 30, 2, 1, [stanza(1, NOV2, 360, 30, 2, 1)], ZERO),
        'settimana_scorsa': periodo('2026-10-26', '2026-11-01', OTT26, 720, 60, 4, 1,
                                    [stanza(1, OTT26, 720, 60, 4, 1)], ZERO),
        'mese': periodo('2026-11-01', '2026-11-02', NOV2, 360, 30, 2, 1, [stanza(1, NOV2, 360, 30, 2, 1)], ZERO),
        'mese_scorso': periodo('2026-10-01', '2026-10-31', OTT26, 3240, 60, 18, 9,
                               [stanza(1, OTT26, 3240, 60, 18, 9)], ZERO)}}]))

# domenica 31/1/2027: i giorni piu' lunghi che ci possono essere, 61, dal 1/12/2026 al 30/1/2027 (dicembre e gennaio
# hanno 31 giorni). Una stanza con il turno il venerdi; lavoro solo venerdi 29/1
GEN29 = stati(2, 1, 0, 1, 0, 0)
SESSANTUNO = senza_incassi(storico('2027-01-31T10:30', [{
    'nome': 'Centro Nord',
    'giorni': giorni('2026-12-01', '2027-01-30', {'2027-01-29': (GEN29, 0, 0)}),
    'periodi': {
        'settimana': periodo('2027-01-25', '2027-01-30', GEN29, 360, 30, 2, 1, [stanza(1, GEN29, 360, 30, 2, 1)], ZERO),
        'settimana_scorsa': periodo('2027-01-18', '2027-01-24', ZERO, 360, 0, 2, 2, [stanza(1, ZERO, 360, 0, 2, 2)],
                                    ZERO),
        'mese': periodo('2027-01-01', '2027-01-30', GEN29, 1800, 30, 10, 9, [stanza(1, GEN29, 1800, 30, 10, 9)], ZERO),
        'mese_scorso': periodo('2026-12-01', '2026-12-31', ZERO, 1440, 0, 8, 8, [stanza(1, ZERO, 1440, 0, 8, 8)],
                               ZERO)}}]))


def cambia(base, f):
    p = copy.deepcopy(base)
    f(p)
    return p


def nord(p):
    return p['strutture'][0]


def settimana(p):
    return p['strutture'][0]['periodi']['settimana']


def mese_scorso(p):
    return p['strutture'][0]['periodi']['mese_scorso']


def giorno(p, data):
    return next(g for g in p['strutture'][0]['giorni'] if g['data'] == data)


def prima(p):
    return settimana(p)['prima']


def anno(p):
    return settimana(p)['anno']


def mesi(p):
    return nord(p)['mesi']


def settimane(p):
    return nord(p)['settimane']


def togli_giorno(p, data):
    nord(p)['giorni'].remove(giorno(p, data))


def doppio(p, data):
    """Il giorno data due volte, uno dopo l'altro."""
    gg = nord(p)['giorni']
    gg.insert(gg.index(giorno(p, data)) + 1, copy.deepcopy(giorno(p, data)))


# lo stesso martedi 2/3/2027 con la crescita. La settimana ha i suoi due confronti: lunedi 22/2, con l'incassato, e
# lunedi 2/3/2026, con due stanze e senza (allora i pagamenti non si segnavano). Tre mesi: gennaio, cominciato il 18 e
# senza incassato, febbraio e marzo, in corso fino a ieri. Tre settimane, l'ultima in corso. Nella realta' un anno prima
# e solo tre mesi non stanno insieme, ma le regole guardano ogni pezzo da solo
MAR26, M1, M2 = stati(3, 2, 0, 1, 0, 0), stati(2, 1, 0, 1, 0, 0), stati(1, 1, 0, 0, 0, 0)
CRESCITA = copy.deepcopy(MARTEDI_DUE)
settimana(CRESCITA).update(
    prima=confronto('2027-02-22', '2027-02-22', FEB22, 360, 30, 2, 1, [stanza(1, FEB22, 360, 30, 2, 1)], ZERO, 1, 3000),
    anno=confronto('2026-03-02', '2026-03-02', MAR26, 720, 90, 4, 1,
                   [stanza(1, M1, 360, 60, 2, 1), stanza(2, M2, 360, 30, 2, 0)], stati(1, 1, 0, 0, 0, 0)))
nord(CRESCITA).update(
    mesi=[totali('2027-01-18', '2027-01-31', stati(4, 3, 1, 0, 0, 0), 1440, 120),
          totali('2027-02-01', '2027-02-28', FEB22, 2880, 30, 1, 3000),
          totali('2027-03-01', '2027-03-01', MARZO, 360, 90, 2, 6000)],
    settimane=[totali('2027-02-15', '2027-02-21', ZERO, 720, 0),
               totali('2027-02-22', '2027-02-28', FEB22, 720, 30, 1, 3000),
               totali('2027-03-01', '2027-03-01', MARZO, 360, 90, 2, 6000)])
CRESCITA_REPARTO = senza_incassi(CRESCITA)


def vuoti(primo, quanti, fine):
    """Mesi o settimane a zero, quanti, uno dopo l'altro dal giorno primo. fine(g): dove finisce quello che comincia il
    giorno g."""
    out, g = [], date.fromisoformat(primo)
    for _ in range(quanti):
        out.append(totali(g.isoformat(), fine(g).isoformat(), ZERO, 0, 0))
        g = fine(g) + timedelta(days=1)
    return out


def fine_mese(g):
    return g.replace(day=calendar.monthrange(g.year, g.month)[1])


def domenica(g):
    return g + timedelta(days=6)


# lunedi 1/3/2027 con quanti mesi e settimane ci possono essere: 26, da gennaio 2025, e 13, dal 30/11/2026
PIENO = cambia(LUNEDI_PRIMO, lambda p: nord(p).update(mesi=vuoti('2025-01-01', 26, fine_mese),
                                                      settimane=vuoti('2026-11-30', 13, domenica)))


vettori = [
    ('oggi buono: Centro Nord, e Centro Sud senza un prossimo giorno né la fine della giornata (null)', True, OGGI),
    ('storico Direzione buono: una struttura, i quattro periodi del 16/12 e ogni giorno dal 1/11 al 15/12', True,
     DIREZIONE),
    ('storico Reparto buono: come la Direzione, senza incassi', True, REPARTO),
    # i cattivi chiesti dal piano
    ('chiave sconosciuta: Centro Nord con "paziente"', False,
     cambia(OGGI, lambda p: nord(p).update(paziente='x'))),
    ('stati che non sommano al totale: Centro Nord con totale 15 invece di 14', False,
     cambia(OGGI, lambda p: nord(p)['appuntamenti'].update(totale=15))),
    ('numero negativo: mezze giornate libere -5', False,
     cambia(OGGI, lambda p: nord(p)['mezze_prossime'].update(libere=-5))),
    ('numero con la virgola: da confermare 1.5', False,
     cambia(OGGI, lambda p: nord(p)['da_confermare'].update(numero=1.5))),
    ('true al posto di un numero: disdetti true (con 1 i conti tornerebbero)', False,
     cambia(OGGI, lambda p: nord(p)['appuntamenti'].update(disdetti=True))),
    ('"3" al posto di un numero: incassi del 1/3 con numero "3"', False,
     cambia(MARTEDI_DUE, lambda p: giorno(p, '2027-03-01')['incassi'].update(numero='3'))),
    ('stanza con il suo nome vero: "Sala endoscopia" al posto di "Stanza 1"', False,
     cambia(LUNEDI_PRIMO, lambda p: mese_scorso(p)['stanze'][0].update(nome='Sala endoscopia'))),
    ('stanza «Stanza 1» con un a capo in fondo', False,
     cambia(LUNEDI_PRIMO, lambda p: mese_scorso(p)['stanze'][0].update(nome='Stanza 1\n'))),
    ('Reparto con gli incassi di un giorno', False,
     cambia(LUNEDI_PRIMO, lambda p: nord(p)['giorni'][0].update(incassi={'numero': 3, 'cent': 12000}))),
    ('formato 2', False, cambia(OGGI, lambda p: p.update(formato=2))),
    ('data che non esiste: "2026-13-01"', False, cambia(OGGI, lambda p: nord(p).update(giorno='2026-13-01'))),
    ('libere più di mezze: 17 mezze giornate libere su 16', False,
     cambia(LUNEDI_PRIMO, lambda p: mese_scorso(p).update(libere=17))),
    ('minuti occupati più dei minuti di turno: Stanza 2 con 1500 su 1440', False,
     cambia(LUNEDI_PRIMO, lambda p: mese_scorso(p)['stanze'][1].update(minuti_occupati=1500))),
    # le altre regole: ogni chiave obbligatoria, i giorni del periodo, pubblico e nomi
    ('manca una chiave: mezze giornate senza "libere"', False,
     cambia(OGGI, lambda p: nord(p)['mezze_prossime'].pop('libere'))),
    ('pubblico nel pacchetto oggi', False, cambia(OGGI, lambda p: p.update(pubblico='direzione'))),
    ('pubblico sconosciuto: "tutti"', False, cambia(LUNEDI_PRIMO, lambda p: p.update(pubblico='tutti'))),
    ('da confermare senza giorno ma con il numero 2: Centro Sud', False,
     cambia(OGGI, lambda p: p['strutture'][1]['da_confermare'].update(numero=2))),
    ('Direzione senza gli incassi di un giorno', False,
     cambia(MARTEDI_DUE, lambda p: nord(p)['giorni'][1].pop('incassi'))),
    ('le stanze non sommano al periodo: Stanza 2 con 2 appuntamenti invece di 1', False,
     cambia(LUNEDI_PRIMO, lambda p: mese_scorso(p)['stanze'][1].update(appuntamenti=stati(2, 1, 1, 0, 0, 0)))),
    ('manca un giorno dei periodi: senza il 24/2, a zero', False,
     cambia(LUNEDI_PRIMO, lambda p: togli_giorno(p, '2027-02-24'))),
    ('i giorni non sommano al periodo: il 15/2 con 4 appuntamenti invece di 3', False,
     cambia(LUNEDI_PRIMO, lambda p: giorno(p, '2027-02-15').update(appuntamenti=stati(4, 2, 1, 1, 0, 0)))),
    ('nome della struttura con un a capo', False, cambia(OGGI, lambda p: nord(p).update(nome='Centro\nNord'))),
    ('creato senza l\'ora', False, cambia(OGGI, lambda p: p.update(creato='2026-12-11'))),
    # una voce per ogni regola che le altre non provano da sola, perche' la pagina le ripeta tutte
    ('tipo sconosciuto: "settimana"', False, cambia(OGGI, lambda p: p.update(tipo='settimana'))),
    ('mezze giornate dei prossimi giorni: 25 libere su 24', False,
     cambia(OGGI, lambda p: nord(p)['mezze_prossime'].update(libere=25))),
    ('nome della struttura vuoto', False, cambia(OGGI, lambda p: nord(p).update(nome=''))),
    ('oggi buono con un nome di struttura di 80 caratteri, il massimo', True,
     cambia(OGGI, lambda p: nord(p).update(nome='x' * 80))),
    ('nome della struttura di 81 caratteri', False, cambia(OGGI, lambda p: nord(p).update(nome='x' * 81))),
    # il numero piu' grande e' quello che JavaScript tiene esatto (Number.MAX_SAFE_INTEGER): la pagina vede gli stessi
    ('oggi buono con un numero di 9007199254740991, il più grande che la pagina tiene esatto', True,
     cambia(OGGI, lambda p: nord(p)['mezze_prossime'].update(totale=2 ** 53 - 1))),
    ('numero troppo grande: mezze giornate 9007199254740992, uno più del massimo', False,
     cambia(OGGI, lambda p: nord(p)['mezze_prossime'].update(totale=2 ** 53))),
    ('un giorno fuori dai periodi con stati che non sommano: il 31/1', False,
     cambia(LUNEDI_PRIMO, lambda p: nord(p)['giorni'].insert(0, {'data': '2027-01-31',
                                                                  'appuntamenti': stati(2, 1, 0, 0, 0, 0)}))),
    ('stanze con stati che non sommano, una in più e una in meno: il periodo torna', False,
     cambia(LUNEDI_PRIMO, lambda p: (mese_scorso(p)['stanze'][0]['appuntamenti'].update(totale=3),
                                     mese_scorso(p)['stanze'][1]['appuntamenti'].update(totale=0)))),
    ('interventi che non sommano: totale 2, nei cinque stati 1', False,
     cambia(LUNEDI_PRIMO, lambda p: mese_scorso(p)['interventi'].update(totale=2))),
    ('Reparto con gli incassi per metodo', False,
     cambia(LUNEDI_PRIMO, lambda p: mese_scorso(p).update(
         incassi_metodo=copy.deepcopy(mese_scorso(MARTEDI_DUE)['incassi_metodo'])))),
    ('Direzione senza gli incassi per metodo', False,
     cambia(MARTEDI_DUE, lambda p: settimana(p).pop('incassi_metodo'))),
    # mai un'eccezione, qualunque cosa arrivi
    ('pacchetto null', False, None),
    ('pacchetto che è un elenco', False, [OGGI]),
    ('pubblico che è un elenco', False, cambia(LUNEDI_PRIMO, lambda p: p.update(pubblico=['reparto']))),
    ('appuntamenti che sono un numero', False, cambia(OGGI, lambda p: nord(p).update(appuntamenti=14))),
    ('una struttura che è un testo', False, cambia(OGGI, lambda p: p['strutture'].append('Centro Sud'))),
    ('numero di 4300 cifre: i fatti di Centro Nord (Python non sa scrivere la somma degli stati, di 4301 cifre)', False,
     cambia(OGGI, lambda p: nord(p)['appuntamenti'].update(fatti=10 ** 4300 - 1))),
    # le regole del Compito 2: settimana scorsa e mese scorso sempre, i giorni solo fino a ieri e una volta sola, ogni
    # periodo da prima di a, nomi unici, in Direzione gli incassi per metodo uguali a quelli dei giorni
    ('storico Reparto buono di lunedì 1/3/2027: senza la settimana e senza il mese, che quel giorno non ci sono', True,
     LUNEDI_PRIMO),
    ('storico Direzione buono di martedì 2/3/2027: la settimana e il mese di un giorno solo, il 1/3', True, MARTEDI_DUE),
    ('storico Reparto buono di martedì 3/11/2026: il mese scorso è ottobre, con il cambio dell\'ora del 25/10', True,
     OTTOBRE),
    ('manca la settimana scorsa', False, cambia(LUNEDI_PRIMO, lambda p: nord(p)['periodi'].pop('settimana_scorsa'))),
    ('manca il mese scorso', False, cambia(LUNEDI_PRIMO, lambda p: nord(p)['periodi'].pop('mese_scorso'))),
    ('un giorno di oggi: il 1/3, il giorno di «creato» (nello storico i giorni arrivano a ieri)', False,
     cambia(LUNEDI_PRIMO, lambda p: nord(p)['giorni'].append({'data': '2027-03-01', 'appuntamenti': ZERO}))),
    ('un giorno due volte: il 10/2, a zero', False, cambia(LUNEDI_PRIMO, lambda p: doppio(p, '2027-02-10'))),
    ('periodo che comincia dopo la fine: la settimana scorsa dal 28/2 al 22/2, senza appuntamenti', False,
     cambia(LUNEDI_PRIMO, lambda p: nord(p)['periodi']['settimana_scorsa'].update(da='2027-02-28', a='2027-02-22'))),
    ('due stanze con lo stesso nome: nel mese scorso la Stanza 2 si chiama «Stanza 1»', False,
     cambia(LUNEDI_PRIMO, lambda p: mese_scorso(p)['stanze'][1].update(nome='Stanza 1'))),
    ('incassi per metodo diversi da quelli dei giorni: un bonifico in più, da 0 centesimi', False,
     cambia(MARTEDI_DUE, lambda p: settimana(p)['incassi_metodo'].update(bonifico={'numero': 1, 'cent': 0}))),
    ('incassi per metodo diversi da quelli dei giorni: 100 centesimi in più col POS', False,
     cambia(MARTEDI_DUE, lambda p: settimana(p)['incassi_metodo'].update(pos={'numero': 2, 'cent': 6100}))),
    ('due strutture con lo stesso nome nel pacchetto oggi: Centro Sud si chiama «Centro Nord»', False,
     cambia(OGGI, lambda p: p['strutture'][1].update(nome='Centro Nord'))),
    ('due strutture con lo stesso nome nello storico: Centro Nord due volte', False,
     cambia(LUNEDI_PRIMO, lambda p: p['strutture'].append(copy.deepcopy(nord(p))))),
    ('chiave «constructor» negli appuntamenti (in JavaScript ogni oggetto ce l\'ha già)', False,
     cambia(OGGI, lambda p: nord(p)['appuntamenti'].update(constructor={}))),
    ('chiave «__proto__» in una struttura (in JavaScript ogni oggetto ce l\'ha già)', False,
     cambia(OGGI, lambda p: nord(p).update(__proto__={}))),
    ('oggi buono con un nome di 80 caratteri: 79 «x» e un\'emoji (in JavaScript sono 81 unità: si contano i caratteri)',
     True, cambia(OGGI, lambda p: nord(p).update(nome='x' * 79 + '\U0001F3E5'))),
    # le regole del Compito 3: un periodo che comincia dopo la fine da' quel messaggio e basta; al massimo 61 giorni
    ('periodo che comincia dopo la fine, con appuntamenti: il mese scorso dal 28/2 al 1/2 (un messaggio solo)', False,
     cambia(LUNEDI_PRIMO, lambda p: mese_scorso(p).update(da='2027-02-28', a='2027-02-01'))),
    ('storico Reparto buono di domenica 31/1/2027: 61 giorni, il massimo (dal 1/12/2026 al 30/1/2027)', True,
     SESSANTUNO),
    ('62 giorni, uno più del massimo: il 30/11/2026 in più, a zero, prima del primo del mese scorso', False,
     cambia(SESSANTUNO, lambda p: nord(p)['giorni'].insert(0, {'data': '2026-11-30', 'appuntamenti': ZERO}))),
    # passo 2: «prossimo» e «fine giornata» sono giorno e ora, o null, e ci devono essere
    ('prossimo con lo spazio al posto della «T»: "2026-12-11 10:30"', False,
     cambia(OGGI, lambda p: p.update(prossimo='2026-12-11 10:30'))),
    ('prossimo con un\'ora che non esiste: "2026-12-11T25:00"', False,
     cambia(OGGI, lambda p: p.update(prossimo='2026-12-11T25:00'))),
    ('fine giornata che non è giorno e ora: "domani"', False,
     cambia(OGGI, lambda p: nord(p).update(fine_giornata='domani'))),
    ('oggi senza prossimo', False, cambia(OGGI, lambda p: p.pop('prossimo'))),
    # la crescita: i giorni aperti, i due confronti di un periodo, i totali dei mesi e delle settimane. Prima le chiavi
    ('storico Direzione buono con la crescita: due confronti della settimana, tre mesi, il primo a metà, tre settimane',
     True, CRESCITA),
    ('storico Reparto buono con la crescita: come la Direzione, senza incassi', True, CRESCITA_REPARTO),
    ('manca l\'elenco dei mesi', False, cambia(CRESCITA_REPARTO, lambda p: nord(p).pop('mesi'))),
    ('manca l\'elenco delle settimane', False, cambia(CRESCITA_REPARTO, lambda p: nord(p).pop('settimane'))),
    ('un periodo senza i giorni aperti: la settimana', False,
     cambia(CRESCITA_REPARTO, lambda p: settimana(p).pop('giorni_aperti'))),
    ('un confronto senza i giorni aperti: il 22/2', False,
     cambia(CRESCITA_REPARTO, lambda p: prima(p).pop('giorni_aperti'))),
    ('un mese senza i giorni aperti: febbraio', False,
     cambia(CRESCITA_REPARTO, lambda p: mesi(p)[1].pop('giorni_aperti'))),
    ('una settimana senza i giorni aperti: quella del 15/2', False,
     cambia(CRESCITA_REPARTO, lambda p: settimane(p)[0].pop('giorni_aperti'))),
    ('Reparto con l\'incassato di un confronto', False,
     cambia(CRESCITA_REPARTO, lambda p: prima(p).update(incassato={'numero': 1, 'cent': 3000}))),
    ('Reparto con l\'incassato di un mese', False,
     cambia(CRESCITA_REPARTO, lambda p: mesi(p)[1].update(incassato={'numero': 1, 'cent': 3000}))),
    ('Reparto con l\'incassato di una settimana', False,
     cambia(CRESCITA_REPARTO, lambda p: settimane(p)[1].update(incassato={'numero': 1, 'cent': 3000}))),
    ('Direzione con l\'incassato in un periodo, che ha già gli incassi per metodo', False,
     cambia(CRESCITA, lambda p: settimana(p).update(incassato={'numero': 2, 'cent': 6000}))),
    ('chiave «dopo» accanto ai due confronti', False,
     cambia(CRESCITA_REPARTO, lambda p: settimana(p).update(dopo=copy.deepcopy(prima(p))))),
    ('un mese che non comincia con una data: "febbraio"', False,
     cambia(CRESCITA_REPARTO, lambda p: mesi(p)[1].update(da='febbraio'))),
    # i giorni aperti non sono piu' dei giorni
    ('giorni aperti più dei giorni: 2 nella settimana, che ne ha uno', False,
     cambia(CRESCITA_REPARTO, lambda p: settimana(p).update(giorni_aperti=2))),
    ('giorni aperti più dei giorni: 2 in un confronto di un giorno', False,
     cambia(CRESCITA_REPARTO, lambda p: prima(p).update(giorni_aperti=2))),
    ('giorni aperti più dei giorni: 29 a febbraio', False,
     cambia(CRESCITA_REPARTO, lambda p: mesi(p)[1].update(giorni_aperti=29))),
    ('giorni aperti più dei giorni: 8 nella settimana del 15/2', False,
     cambia(CRESCITA_REPARTO, lambda p: settimane(p)[0].update(giorni_aperti=8))),
    # i confronti: prima del periodo, poi le regole dei periodi
    ('confronto che comincia dopo la fine: dal 22/2 al 21/2', False,
     cambia(CRESCITA_REPARTO, lambda p: prima(p).update(a='2027-02-21'))),
    ('confronto che finisce a periodo già cominciato: gli stessi giorni della settimana', False,
     cambia(CRESCITA_REPARTO, lambda p: prima(p).update(da='2027-03-01', a='2027-03-01'))),
    ('confronto con stati che non sommano, nella struttura e nella sua stanza', False,
     cambia(CRESCITA_REPARTO, lambda p: (prima(p)['appuntamenti'].update(totale=2),
                                         prima(p)['stanze'][0]['appuntamenti'].update(totale=2)))),
    ('confronto con 3 mezze giornate libere su 2', False,
     cambia(CRESCITA_REPARTO, lambda p: prima(p).update(libere=3))),
    ('confronto con i minuti occupati più dei minuti di turno', False,
     cambia(CRESCITA_REPARTO, lambda p: prima(p).update(minuti_occupati=361))),
    ('confronto con due stanze con lo stesso nome', False,
     cambia(CRESCITA_REPARTO, lambda p: anno(p)['stanze'][1].update(nome='Stanza 1'))),
    ('confronto con le stanze che non sommano: Stanza 2 senza la sua visita', False,
     cambia(CRESCITA_REPARTO, lambda p: anno(p)['stanze'][1].update(appuntamenti=copy.deepcopy(ZERO)))),
    ('confronto con gli interventi che non sommano: totale 1, nei cinque stati 0', False,
     cambia(CRESCITA_REPARTO, lambda p: prima(p)['interventi'].update(totale=1))),
    # i mesi: al massimo 26, uno dopo l'altro, ognuno fino alla sua fine; solo l'ultimo si ferma a ieri
    ('storico Reparto buono con 26 mesi e 13 settimane, il massimo', True, PIENO),
    ('27 mesi, uno più del massimo: dicembre 2024 in più', False,
     cambia(PIENO, lambda p: mesi(p).insert(0, vuoti('2024-12-01', 1, fine_mese)[0]))),
    ('mese che comincia dopo la fine: marzo dal 15/3 al 1/3, che è ieri', False,
     cambia(CRESCITA_REPARTO, lambda p: nord(p).update(mesi=[dict(mesi(p)[2], da='2027-03-15')]))),
    ('mese che finisce in un altro mese: gennaio fino al 28/2', False,
     cambia(CRESCITA_REPARTO, lambda p: mesi(p)[0].update(a='2027-02-28'))),
    ('mese chiuso che non arriva alla sua fine: febbraio fino al 27/2', False,
     cambia(CRESCITA_REPARTO, lambda p: mesi(p)[1].update(a='2027-02-27'))),
    ('ultimo mese che non arriva né alla sua fine né a ieri: febbraio fino al 27/2, senza marzo', False,
     cambia(CRESCITA_REPARTO, lambda p: (mesi(p).pop(), mesi(p)[1].update(a='2027-02-27')))),
    ('mese fino a oggi, che è il suo ultimo giorno: gennaio fino al 31/1', False,
     cambia(SESSANTUNO, lambda p: nord(p).update(mesi=[totali('2027-01-01', '2027-01-31', GEN29, 1800, 30)]))),
    ('salta un mese: gennaio e marzo, senza febbraio', False, cambia(CRESCITA_REPARTO, lambda p: mesi(p).pop(1))),
    ('lo stesso mese due volte: febbraio', False,
     cambia(LUNEDI_PRIMO, lambda p: nord(p).update(mesi=2 * vuoti('2027-02-01', 1, fine_mese)))),
    ('mese con stati che non sommano: febbraio', False,
     cambia(CRESCITA_REPARTO, lambda p: mesi(p)[1]['appuntamenti'].update(totale=2))),
    ('mese con i minuti occupati più dei minuti di turno: febbraio', False,
     cambia(CRESCITA_REPARTO, lambda p: mesi(p)[1].update(minuti_occupati=2881))),
    # le settimane: al massimo 13, una dopo l'altra, dal lunedi alla domenica; solo l'ultima si ferma a ieri
    ('14 settimane, una più del massimo: quella del 23/11/2026 in più', False,
     cambia(PIENO, lambda p: settimane(p).insert(0, vuoti('2026-11-23', 1, domenica)[0]))),
    ('settimana che comincia dopo la fine: da lunedì 8/3 al 1/3, che è ieri', False,
     cambia(CRESCITA_REPARTO, lambda p: nord(p).update(settimane=[dict(settimane(p)[2], da='2027-03-08')]))),
    ('settimana che non comincia di lunedì: da martedì 23/2 a domenica 28/2', False,
     cambia(CRESCITA_REPARTO, lambda p: nord(p).update(settimane=[dict(settimane(p)[1], da='2027-02-23')]))),
    ('tre settimane di sette giorni, ma dal martedì al lunedì: dal 9/2 al 1/3', False,
     cambia(CRESCITA_REPARTO, lambda p: nord(p).update(settimane=vuoti('2027-02-09', 3, domenica)))),
    ('settimana in corso che finisce oggi, non ieri: dal 1/3 al 2/3', False,
     cambia(CRESCITA_REPARTO, lambda p: settimane(p)[2].update(a='2027-03-02'))),
    ('settimana chiusa che non arriva alla domenica: quella del 15/2 fino al 20/2', False,
     cambia(CRESCITA_REPARTO, lambda p: settimane(p)[0].update(a='2027-02-20'))),
    ('ultima settimana che non arriva né alla domenica né a ieri: quella del 22/2 fino al 27/2', False,
     cambia(CRESCITA_REPARTO, lambda p: (settimane(p).pop(), settimane(p)[1].update(a='2027-02-27')))),
    ('ultima settimana che arriva a ieri passando la domenica: dal 22/2 al 1/3', False,
     cambia(CRESCITA_REPARTO, lambda p: (settimane(p).pop(), settimane(p)[1].update(a='2027-03-01')))),
    ('settimana fino a oggi, che è la sua domenica: dal 25/1 al 31/1', False,
     cambia(SESSANTUNO, lambda p: nord(p).update(settimane=[totali('2027-01-25', '2027-01-31', GEN29, 360, 30)]))),
    ('salta una settimana: senza quella del 22/2', False, cambia(CRESCITA_REPARTO, lambda p: settimane(p).pop(1))),
    ('la stessa settimana due volte: quella del 22/2', False,
     cambia(LUNEDI_PRIMO, lambda p: nord(p).update(settimane=2 * vuoti('2027-02-22', 1, domenica)))),
    ('settimana con stati che non sommano: quella del 22/2', False,
     cambia(CRESCITA_REPARTO, lambda p: settimane(p)[1]['appuntamenti'].update(totale=2))),
    ('settimana con i minuti occupati più dei minuti di turno: quella del 22/2', False,
     cambia(CRESCITA_REPARTO, lambda p: settimane(p)[1].update(minuti_occupati=721))),
]

righe = [json.dumps({'nome': n, 'valido': v, 'pacchetto': p}, ensure_ascii=False) for n, v, p in vettori]
testo = '[\n' + ',\n'.join(righe) + '\n]\n'
assert '1.0' not in testo.replace('1.5', '') and 'e+' not in testo and '1e' not in testo     # niente 1.0 o 1e2
with open(sys.argv[1], 'w', encoding='utf-8', newline='\n') as f:
    f.write(testo)
assert [x['nome'] for x in json.load(open(sys.argv[1], encoding='utf-8'))] == [n for n, _, _ in vettori]
assert len({n for n, _, _ in vettori}) == len(vettori)
print(len(vettori), 'vettori,', sum(1 for _, v, _ in vettori if v), 'buoni,', len(testo.encode('utf-8')), 'byte')
