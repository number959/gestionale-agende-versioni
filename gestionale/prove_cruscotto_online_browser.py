# -*- coding: utf-8 -*-
"""Prove nel browser del cruscotto online, la scheda «Oggi» e le schede dei quattro periodi, su un gestionale gia'
avviato con i dati di prova (strumenti/demo.py):
    python prove_cruscotto_online_browser.py http://127.0.0.1:5811
Su Linux il programma di prova si avvia con TZ=Europe/Rome; su Windows senza TZ: l'orologio del PC e' gia' in ora
italiana, e Windows non capisce Europe/Rome scritto in TZ.
- oggi_come_i_dati: aperta /cruscotto-online/, ogni struttura di dati/oggi.json (come l'ha letto la pagina) ha il suo
  riquadro con il nome, l'ora dei dati e gli stessi numeri, e la fascia «Gruppo» le somme; la pagina legge solo
  oggi.json e lo storico del suo pubblico (Direzione, o Reparto con ?pubblico=reparto); il pubblico e' chiuso: la
  Direzione solo con l'indirizzo nudo o con proprio «?pubblico=direzione», ogni altro indirizzo, anche scritto male
  («Reparto», «reparto », ?pubblico=tutti, ?publico=reparto, #pubblico=reparto, il parametro due volte…), il Reparto,
  che chiede solo storico-reparto.json e in nessuna scheda ha «incass» o «€»; con un pacchetto inventato le somme,
  «da confermare» nella fascia solo con lo stesso giorno, i filtri, «Aggiorna» e la rilettura ogni 120 secondi;
- i nomi: una struttura senza un nome valido si chiama «struttura n. 2», con le stesse parole nel titolo e nel
  motivo; un nome valido uguale a quello di ripiego di un'altra da' «dati non validi»; un nome che comincia con un
  carattere di direzione (U+202E) sta dentro <bdi>; «1 appuntamento» al singolare; «da confermare» senza giorno nel
  riquadro e nella fascia;
- nome_con_html: un nome con dentro HTML si legge come testo: nessuna immagine, nessun dialogo;
- pacchetto_cattivo: una struttura con gli stati che non sommano ha il riquadro rosso «dati non validi» e la fascia
  «Gruppo (senza Centro Sud: dati non validi)»; un pacchetto rovinato non mostra nessun numero; poi «nessun dato di
  oggi» e l'errore di rete;
- Oggi non aspetta lo storico: i riquadri ci sono mentre lo storico e' ancora in viaggio, e la scheda di un periodo
  dice «carico i dati…» finche' non arriva; la vista e' occupata (aria-busy) solo mentre e' in viaggio il pacchetto
  della scheda scelta;
- periodi_come_i_dati: in ogni scheda (Settimana, Sett. scorsa, Mese, Mese scorso), per ogni struttura, i numeri sono
  quelli di dati/storico-direzione.json (come l'ha letto la pagina): il titolo con le date, gli appuntamenti nei
  cinque stati, i non presentati in percentuale, l'occupazione, le mezze giornate, le visite per giorno, le stanze,
  gli interventi di sala e gli incassi; la fascia «Gruppo» le somme, con le percentuali calcolate dalle somme; con
  uno storico inventato anche i numeri scritti qui (6,2%, 50%, 18,2%, «120,00 €», «1 intervento», «1 visita») e
  CruscottoOnline.sommaPeriodo; gli euro: 123456789 centesimi sono «1.234.567,89 €», oltre 2^46 · 100 centesimi «—»;
- occupazione_zero: una struttura e una stanza con 0 minuti di turno hanno l'occupazione «—», mai NaN o 0%;
- periodo_mancante: uno storico senza settimana e mese: «La settimana è appena cominciata: …» e «Il mese è appena
  cominciato: …», senza errori JavaScript;
- reparto_senza_incassi: con ?pubblico=reparto la pagina chiede storico-reparto.json e ne mostra i numeri, e in
  nessuna scheda, nemmeno nel codice della pagina, nel titolo o nei <details> aperti, ci sono «incass» o «€»; con una
  chiave «incassi» in una struttura il suo riquadro rosso dice solo «dati non validi», senza il motivo; uno storico
  della Direzione dato al Reparto, e uno del Reparto dato alla Direzione: «dati non validi»;
- come_si_contano: in fondo alla pagina una nota per numero;
- vettori_js: CruscottoOnline.controlla da' lo stesso verdetto di controlla_pacchetto su ogni vettore e, per
  «prossimo» e «fine giornata» sbagliati (passo 2), le stesse parole;
- stili: i quattro pulsanti cambiano data-stile su <html>, e ricaricando resta l'ultimo; lo scuro del dispositivo;
- telefono: a 390 px niente scorrimento laterale, i riquadri uno sotto l'altro, anche in una scheda di periodo;
- ogni 120 secondi si rilegge oggi.json, e lo storico solo se manca, se non si può mostrare o se è di un altro giorno
  (passata la mezzanotte italiana); una lettura che non risponde si lascia dopo 30 secondi («non riesco a leggere i
  dati: riprovo tra poco») e quella dopo legge di nuovo; una data che non e' un testo ({"toString": 0}) in una
  struttura: lei in rosso, nessun errore JavaScript, e il giro dei 120 secondi rilegge lo stesso oggi.json; se
  decidere se rileggere lo storico si rompe, il giro non si ferma e li rilegge tutti e due;
- pages_*: la pagina come sta su GitHub Pages (passo 2), con le buste chiuse dal programma (cruscotto_busta.chiudi) e
  tutto finto: nessuna richiesta esce dal PC. pages_direzione: nomi e numeri come la pagina locale, gli incassi, la
  chiave mai in CruscottoOnline o in window; pages_reparto: si leggono solo i file reparto-* e non c'e' «incass», anche
  con «?pubblico=direzione» nell'indirizzo. Fermano tutto, con il loro testo da solo nella pagina: un collegamento
  senza chiave o copiato male, un'altra pagina intorno, un service worker (che si toglie), niente https, un browser
  troppo vecchio, la chiave sbagliata e quella sostituita, anche a pagina aperta; il testo «troppo vecchio» di
  index.html, invece, in un browser che va non si vede nemmeno per un attimo. Restano al posto dei numeri di quel
  file, e la pagina rilegge ogni 120 secondi: la chiave nuova non ancora usata, un formato piu' nuovo, nessun dato, la
  rete che manca; una busta rotta da' «dati non validi» e l'altro file si vede lo stesso. Un collegamento nuovo
  incollato nella stessa scheda ricarica la pagina, anche ferma. Ogni prova finisce guardando gli indirizzi chiesti (la
  chiave non c'e' mai, e la pagina non dice il suo nel Referer), gli errori JavaScript e della CSP;
- pages_service_worker: si chiede di toglierlo e non si aspetta, anche se si blocca o non riesce; se il browser non dice
  se c'e', la pagina si apre lo stesso. Ferma senza collegamento, la pagina non chiede mai i file della Direzione;
- nessun errore JavaScript e nessuna violazione della CSP (il browser le scrive nella console).
Il browser ha l'ora di un fuso lontano: la pagina deve ragionare in ora italiana lo stesso. Non cambia i dati di prova."""
import base64
import functools
import json
import os
import re
import sys
import urllib.request
from datetime import date, datetime, time, timedelta
from types import SimpleNamespace
from unittest import mock
from urllib.parse import urlsplit
from zoneinfo import ZoneInfo

from playwright.sync_api import TimeoutError as Scaduto, sync_playwright

import cruscotto_busta      # solo per chiudere le buste: il database del programma non si apre

B = (sys.argv[1] if len(sys.argv) > 1 else 'http://127.0.0.1:5000').rstrip('/')
PAGINA = B + '/cruscotto-online/'
VETTORI = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'strumenti', 'cruscotto_vettori.json')
GIORNI = ['lunedì', 'martedì', 'mercoledì', 'giovedì', 'venerdì', 'sabato', 'domenica']
STATI = ('totale', 'fatti', 'non_presentati', 'disdetti', 'da_segnare', 'da_fare')
ORDINE = ('fatti', 'da_fare', 'da_segnare', 'non_presentati', 'disdetti')       # l'ordine della pagina
PERIODI = ('settimana', 'settimana_scorsa', 'mese', 'mese_scorso')              # le schede dopo «Oggi»
NOMI_PERIODO = {'settimana': 'Settimana', 'settimana_scorsa': 'Settimana scorsa', 'mese': 'Mese',
                'mese_scorso': 'Mese scorso'}
APPENA = {'settimana': 'La settimana è appena cominciata: i primi numeri arrivano domani',
          'mese': 'Il mese è appena cominciato: i primi numeri arrivano domani'}
METODI = {'contanti': 'contanti', 'pos': 'POS / carta', 'bonifico': 'bonifico', 'assegno': 'assegno', 'altro': 'altro'}
RETE = 'non riesco a leggere i dati: riprovo tra poco'
NON_VALIDI = 'dati non validi: non li mostro'
# il cruscotto su GitHub Pages: gli indirizzi (tutti finti, li serve pages()), le chiavi e i testi a pagina intera
ORG = 'organizzazione-finta'
CRUSCOTTO = 'https://%s.github.io/cruscotto/' % ORG
RAW = 'https://raw.githubusercontent.com/%s/dati-1/main/' % ORG
CHIAVI = {'direzione': bytes(range(32)), 'reparto': bytes(range(32, 64))}
IFRAME = "Il cruscotto non si apre dentro un'altra pagina."
ESTRANEO = ("In questo browser c'è un programma estraneo legato al cruscotto: ho chiesto di toglierlo. Avvisa Giovanni e non "
            "usare questo collegamento finché non te ne dà uno nuovo.")
SOLO_HTTPS = 'Il cruscotto si apre solo dal suo collegamento https.'
TROPPO_VECCHIO = ('Questo browser è troppo vecchio per aprire il cruscotto in modo sicuro. Usa Chrome, Edge, Firefox o '
                  'Safari aggiornati.')
SENZA_CHIAVE = 'Per vedere il cruscotto serve il collegamento completo, con la chiave. Chiedilo a Giovanni, di persona.'
NON_APRE = 'Questo collegamento non apre i dati: forse è incompleto o copiato male. Chiedi a Giovanni quello giusto.'
SOSTITUITO = 'Questo collegamento è stato sostituito. Chiedi quello nuovo.'
try:
    ROMA = ZoneInfo('Europe/Rome')
except Exception:   # su Windows senza il pacchetto tzdata il fuso di Roma manca: vale l'ora del PC, che è italiana
    ROMA = None
OGGI = datetime.now(ROMA).date()
esiti = []
EURO = {}

# i riquadri (o la fascia) come li legge una persona: titolo, ora dei dati, numeri per stato, da confermare, mezze
LEGGI = """sel => [...document.querySelectorAll(sel)].map(r => {
    const testo = q => { const x = r.querySelector(q); return x ? x.textContent : null; };
    return {titolo: testo('h2'), classi: r.className, testo: r.textContent, ora: testo('.ora'),
            confermare: testo('.da-confermare'), mezze: testo('.mezze'),
            numeri: Object.fromEntries([...r.querySelectorAll('[data-stato]')].map(
                x => [x.dataset.stato, x.querySelector('.numero').textContent]))};
})"""
# la fascia o i riquadri di una scheda di periodo: i numeri di ogni blocco, le righe delle tabelle, i titoli delle colonne
LEGGI_PERIODO = """sel => [...document.querySelectorAll(sel)].map(r => {
    const testo = q => { const x = r.querySelector(q); return x ? x.textContent : null; };
    const stati = b => Object.fromEntries([...r.querySelectorAll('[data-blocco="' + b + '"] [data-stato]')].map(
        x => [x.dataset.stato, x.querySelector('.numero').textContent]));
    const righe = q => [...r.querySelectorAll(q)].map(t => [...t.children].map(c => c.textContent));
    return {titolo: testo('h2'), testo: r.textContent, ora: testo('.ora'), appuntamenti: stati('appuntamenti'),
            interventi: stati('interventi'), totali: [...r.querySelectorAll('.totale')].map(x => x.textContent),
            quota: testo('.quota .numero'), occupazione: testo('.occupazione .numero'), libere: testo('.libere .numero'),
            visite: righe('[data-serie="visite"] tbody tr'), stanze: righe('.stanze tbody tr'),
            incassato: testo('.incassato'), incassi: righe('[data-serie="incassi"] tbody tr'),
            metodi: Object.fromEntries([...r.querySelectorAll('.metodi [data-metodo]')].map(
                x => [x.dataset.metodo, x.textContent])),
            colonne: [...r.querySelectorAll('[data-serie="visite"] [title]')].map(x => x.title)};
})"""
# il Reparto non vede gli incassi da nessuna parte: con ogni <details> aperto, nel codice della pagina e nel titolo
SENZA_INCASSI = """() => {
    document.querySelectorAll('details').forEach(d => { d.open = true; });
    const tutto = document.documentElement.outerHTML + document.title;
    return !/incass/i.test(tutto) && !tutto.includes('€');
}"""


def ok(n, c, d=''):
    esiti.append(bool(c))
    print(('OK ' if c else 'KO ') + n, '' if c else d)


def giorno(testo):
    """«venerdì 11/12» da «2026-12-11»."""
    d = datetime.strptime(testo, '%Y-%m-%d')
    return '%s %d/%d' % (GIORNI[d.weekday()], d.day, d.month)


def da_confermare(data, numero):
    return 'da confermare %s: %d' % (giorno(data), numero) if data else 'da confermare: nessun appuntamento nei prossimi giorni'


def struttura(nome, stati, confermare, mezze, quando=OGGI, fine_giornata=None):
    """Una struttura inventata del pacchetto «oggi». stati: fatti, non presentati, disdetti, da segnare, da fare;
    confermare: (giorno, numero); mezze: (senza medico, tutte); fine_giornata: 'AAAA-MM-GGTHH:MM' o None."""
    return {'nome': nome, 'fine_giornata': fine_giornata, 'giorno': quando.isoformat(),
            'appuntamenti': dict(zip(STATI, (sum(stati),) + tuple(stati))),
            'da_confermare': {'giorno': confermare[0] and confermare[0].isoformat(), 'numero': confermare[1]},
            'mezze_prossime': {'totale': mezze[1], 'libere': mezze[0]}}


def pacchetto(*strutture, creato='2026-12-11T10:30', prossimo=None):
    return {'formato': 1, 'tipo': 'oggi', 'creato': creato, 'prossimo': prossimo, 'strutture': list(strutture)}


def numeri(st):
    return {k: str(st['appuntamenti'][k]) for k in STATI}


def servi(pg, dati, nome='oggi.json'):
    """Da qui in avanti la pagina legge questo pacchetto (o questo testo) al posto di quello del programma."""
    pg.unroute('**/dati/' + nome)
    corpo = dati if isinstance(dati, str) else json.dumps(dati)
    pg.route('**/dati/' + nome, lambda r: r.fulfill(status=200, content_type='application/json', body=corpo))


def finito(pg):
    """Aspetta la fine della lettura: «Aggiorna» torna cliccabile quando sono arrivati tutti e due i pacchetti
    (aria-busy dice solo di quello della scheda scelta)."""
    pg.wait_for_selector('#aggiorna:enabled')


def apri(pg, indirizzo=PAGINA):
    pg.goto(indirizzo)
    finito(pg)


def testo_di(pg, sel):
    """Il testo del primo elemento che corrisponde a sel, '' se non c'e' (senza aspettarlo)."""
    return pg.evaluate("s => (document.querySelector(s) || {}).textContent || ''", sel)


def scheda(pg, i):
    """Sceglie la scheda n. i: 0 Oggi, poi i quattro periodi."""
    pg.locator('#schede button').nth(i).click(timeout=5000)


def percento(parte, tutto):
    """Come il Riepilogo del periodo: round(100 * parte / tutto, 1), con la virgola; «—» se non si puo' dividere."""
    return ('%g' % round(100.0 * parte / tutto, 1)).replace('.', ',') + '%' if tutto else '—'


def pagamenti(n):
    return '%d %s' % (n, 'pagamento' if n == 1 else 'pagamenti')


def euro(pg, cent):
    """I centesimi in euro come li scrive il browser (Intl, it-IT, come la pagina), non un testo scritto qui."""
    if cent not in EURO:
        EURO[cent] = pg.evaluate("c => new Intl.NumberFormat('it-IT', {style: 'currency', currency: 'EUR'})"
                                 ".format(c / 100)", cent)
    return EURO[cent]


def titolo_periodo(k, x):
    """«Mese: da martedì 1/12 a domenica 13/12, fino a ieri»: le date del periodo, e per quelli in corso fino a ieri."""
    quando = giorno(x['da']) if x['da'] == x['a'] else 'da %s a %s' % (giorno(x['da']), giorno(x['a']))
    return '%s: %s%s' % (NOMI_PERIODO[k], quando, ', fino a ieri' if k in APPENA else '')


def nel_periodo(st, x):
    return [g for g in st['giorni'] if x['da'] <= g['data'] <= x['a']]


def gruppo(strutture, k):
    """Le somme del gruppo nel periodo k, come CruscottoOnline.sommaPeriodo: fra le strutture che lo hanno conteggi,
    minuti e centesimi; i giorni sommati per data; incassi_metodo None senza incassi (il Reparto)."""
    con = [st for st in strutture if k in st['periodi']]
    xs = [st['periodi'][k] for st in con]
    g = {c: {s: sum(x[c][s] for x in xs) for s in STATI} for c in ('appuntamenti', 'interventi')}
    g.update({c: sum(x[c] for x in xs) for c in ('minuti_turno', 'minuti_occupati', 'mezze', 'libere')})
    g['incassi_metodo'] = ({m: {c: sum(x['incassi_metodo'][m][c] for x in xs) for c in ('numero', 'cent')}
                            for m in METODI} if any('incassi_metodo' in x for x in xs) else None)
    giorni = {}
    for st in con:
        for d in nel_periodo(st, st['periodi'][k]):
            t = giorni.setdefault(d['data'], dict({'data': d['data'], 'appuntamenti': dict.fromkeys(STATI, 0)},
                                                  **({'incassi': {'numero': 0, 'cent': 0}} if 'incassi' in d else {})))
            for s in STATI:
                t['appuntamenti'][s] += d['appuntamenti'][s]
            for c in t.get('incassi', ()):
                t['incassi'][c] += d['incassi'][c]
    g['giorni'] = [giorni[d] for d in sorted(giorni)]
    return g


def atteso(pg, x, giorni):
    """Come la pagina deve mostrare il periodo x (di una struttura, con le sue stanze, o le somme del gruppo): le
    percentuali dai conteggi di x, i giorni del periodo, gli euro con lo stesso Intl della pagina."""
    a, incassi = x['appuntamenti'], x.get('incassi_metodo')
    v = {'appuntamenti': {s: str(a[s]) for s in STATI}, 'interventi': {s: str(x['interventi'][s]) for s in STATI},
         'quota': percento(a['non_presentati'], a['fatti'] + a['non_presentati']),
         'occupazione': percento(x['minuti_occupati'], x['minuti_turno']),
         'libere': '%d su %d' % (x['libere'], x['mezze']),
         'visite': [[giorno(g['data']), str(g['appuntamenti']['fatti'])] for g in giorni],
         'stanze': [[r['nome'], str(r['appuntamenti']['totale'])] + [str(r['appuntamenti'][s]) for s in ORDINE]
                    + [percento(r['minuti_occupati'], r['minuti_turno']), '%d su %d' % (r['libere'], r['mezze'])]
                    for r in x.get('stanze', [])],
         'incassato': None, 'incassi': [], 'metodi': {}}
    if incassi:
        v['incassato'] = '%s in %s' % (euro(pg, sum(m['cent'] for m in incassi.values())),
                                       pagamenti(sum(m['numero'] for m in incassi.values())))
        v['incassi'] = [[giorno(g['data']), str(g['incassi']['numero']), euro(pg, g['incassi']['cent'])] for g in giorni]
        v['metodi'] = {m: '%s: %s (%s)' % (METODI[m], euro(pg, incassi[m]['cent']), pagamenti(incassi[m]['numero']))
                       for m in incassi}
    return v


def controlla_periodo(pg, storico, k, prova):
    """Nella scheda del periodo k (gia' scelta) la fascia «Gruppo» con le date e le somme, e un riquadro per struttura
    con i numeri di storico (o, senza il periodo, «… appena cominciata»). Da' quello che la pagina mostra."""
    detto = '%s, %s' % (prova, NOMI_PERIODO[k])
    strutture = storico['strutture']
    fascia = (pg.evaluate(LEGGI_PERIODO, '#vista .fascia') or [{}])[0]
    riquadri = pg.evaluate(LEGGI_PERIODO, '#vista .riquadro')
    testi = [fascia.get('testo', '')] + [r['testo'] for r in riquadri]
    ok(detto + ': un riquadro per struttura, nell\'ordine dei dati, con il suo nome; da nessuna parte NaN o undefined',
       [r['titolo'] for r in riquadri] == [s['nome'] for s in strutture]
       and not any('NaN' in t or 'undefined' in t for t in testi), [r['titolo'] for r in riquadri])
    con = [st for st in strutture if k in st['periodi']]
    if not con:
        ok(detto + ': senza il periodo la fascia e i riquadri dicono «%s»' % APPENA[k],
           fascia.get('titolo') == 'Gruppo · ' + NOMI_PERIODO[k] and APPENA[k] in fascia.get('testo', '')
           and all(APPENA[k] in r['testo'] and not r['appuntamenti'] for r in riquadri), (fascia, riquadri))
        return fascia, riquadri
    g = gruppo(strutture, k)
    attesi = dict(atteso(pg, g, g['giorni']), titolo='Gruppo · ' + titolo_periodo(k, con[0]['periodi'][k]))
    diversi = {c: (fascia.get(c), v) for c, v in attesi.items() if fascia.get(c) != v}
    ok(detto + ': la fascia «Gruppo» con le date e le somme, le percentuali calcolate dalle somme', not diversi, diversi)
    for i, (r, st) in enumerate(zip(riquadri, strutture)):
        x = st['periodi'][k]
        attesi = dict(atteso(pg, x, nel_periodo(st, x)), ora=titolo_periodo(k, x))
        diversi = {c: (r.get(c), v) for c, v in attesi.items() if r.get(c) != v}
        ok(detto + ', struttura n. %d: le date e gli stessi numeri dei dati' % (i + 1), not diversi, diversi)
    return fascia, riquadri


def segui(pg, err, letti):
    """Errori JavaScript e della CSP, e i pacchetti che la pagina chiede."""
    pg.on('pageerror', lambda e: err.append(str(e)))
    pg.on('console', lambda m: err.append(m.text) if m.type == 'error' else None)
    pg.on('request', lambda r: letti.append(r.url.split('?')[0].rsplit('/', 1)[1])
          if '/cruscotto-online/dati/' in r.url else None)


DOMANI, DOPODOMANI, IERI = OGGI + timedelta(days=1), OGGI + timedelta(days=2), OGGI - timedelta(days=1)
# i numeri dello schizzo del progetto (6.7): il gruppo fa 32 appuntamenti e 12 mezze giornate senza medico su 60
NORD = struttura('Centro Nord', (8, 1, 1, 0, 4), (DOMANI, 9), (5, 24))
SUD = struttura('Centro Sud', (6, 0, 2, 1, 9), (DOMANI, 5), (7, 36))
MARE = struttura('Poliambulatorio Mare', (2, 0, 0, 0, 1), (None, 0), (1, 8))     # nessun giorno da confermare

# Lo storico inventato e' di giovedi' 10/12/2026: ci sono tutti e quattro i periodi, e le date non cambiano con il
# giorno della prova. Ogni struttura: il nome; i giorni con qualcosa, {data: ((fatti, non presentati, disdetti, da
# segnare, da fare), (pagamenti, centesimi, modo di pagamento))}; i minuti e le mezze giornate dei periodi (e della
# sua unica stanza); gli interventi di sala nei cinque stati.
QUANDO = {'settimana': ('2026-12-07', '2026-12-09'), 'settimana_scorsa': ('2026-11-30', '2026-12-06'),
          'mese': ('2026-12-01', '2026-12-09'), 'mese_scorso': ('2026-11-01', '2026-11-30')}
NORD_STORICO = ('Centro Nord', {'2026-11-20': ((3, 0, 1, 2, 0), (1, 2500, 'bonifico')),
                                '2026-12-02': ((1, 0, 0, 0, 0), (2, 8077, 'pos')),
                                '2026-12-08': ((15, 1, 0, 0, 0), (1, 12000, 'contanti'))},
                {'minuti_turno': 1200, 'minuti_occupati': 455, 'mezze': 10, 'libere': 3}, (1, 0, 0, 0, 0))
# occupazione_zero: Centro Sud ha 0 minuti di turno, nella struttura e nella stanza
SUD_STORICO = ('Centro Sud', {'2026-12-09': ((3, 3, 0, 0, 0), (0, 0, 'contanti'))},
               {'minuti_turno': 0, 'minuti_occupati': 0, 'mezze': 4, 'libere': 4}, (1, 0, 1, 0, 0))


def inventato(pubblico, *strutture, creato='2026-12-10T06:00', prossimo=None):
    """Lo storico inventato per pubblico: i giorni dal 1/11 a ieri (il 9/12), i periodi di QUANDO sommando i giorni."""
    tutti = [(date(2026, 11, 1) + timedelta(days=n)).isoformat() for n in range(39)]
    uscita = []
    for nome, qualcosa, occupazione, interventi in strutture:
        giorni, modo = [], {}
        for d in tutti:
            stati, (numero, cent, metodo) = qualcosa.get(d, ((0,) * 5, (0, 0, 'contanti')))
            giorni.append({'data': d, 'appuntamenti': dict(zip(STATI, (sum(stati),) + stati)),
                           'incassi': {'numero': numero, 'cent': cent}})
            modo[d] = metodo
        periodi = {}
        for k, (da, a) in QUANDO.items():
            nel = [g for g in giorni if da <= g['data'] <= a]
            app = {s: sum(g['appuntamenti'][s] for g in nel) for s in STATI}
            metodi = {m: {'numero': 0, 'cent': 0} for m in METODI}
            for g in nel:
                for c in ('numero', 'cent'):
                    metodi[modo[g['data']]][c] += g['incassi'][c]
            periodi[k] = dict(da=da, a=a, giorni_aperti=len(nel), appuntamenti=app,
                              stanze=[dict(nome='Stanza 1', appuntamenti=app, **occupazione)],
                              interventi=dict(zip(STATI, (sum(interventi),) + interventi)), incassi_metodo=metodi,
                              **occupazione)
        uscita.append({'nome': nome, 'giorni': giorni, 'periodi': periodi, 'mesi': [], 'settimane': []})
    if pubblico == 'reparto':
        for st in uscita:
            for g in st['giorni']:
                del g['incassi']
            for x in st['periodi'].values():
                del x['incassi_metodo']
    # una copia vera: le stanze non dividono i numeri col periodo
    return json.loads(json.dumps({'formato': 1, 'tipo': 'storico', 'pubblico': pubblico, 'creato': creato,
                                  'prossimo': prossimo, 'strutture': uscita}))


# ------------------------------------------------------------------------------------------ il cruscotto su GitHub Pages
def chiuse(dati, pubblico, generazione=1, chiave=None):
    """I due file del pubblico come il programma li manda su GitHub: {nome: busta}. dati: i pacchetti in chiaro, 'oggi' e
    lo storico di ogni pubblico."""
    return {'%s-%s.json' % (pubblico, x['tipo']): cruscotto_busta.chiudi(x, chiave or CHIAVI[pubblico], pubblico,
                                                                       generazione)
            for x in (dati['oggi'], dati[pubblico])}


def chiusa(byte, tipo='oggi'):
    """Una busta della Direzione chiusa bene, ma con questi byte al posto del pacchetto."""
    vera, finto = json.dumps, {'tipo': tipo, 'pubblico': 'direzione'}

    def dumps(x, **altro):
        return SimpleNamespace(encode=lambda _: byte) if x is finto else vera(x, **altro)

    with mock.patch.object(json, 'dumps', dumps), mock.patch.object(cruscotto_busta, 'MASSIMO', len(byte)):
        return cruscotto_busta.chiudi(finto, CHIAVI['direzione'], 'direzione', 1)


def frammento(pubblico, generazione=1):
    """La fine del collegamento che il programma da' al pubblico: «#p=direzione.1&k=…»."""
    return '#' + cruscotto_busta.collegamento(ORG, pubblico, CHIAVI[pubblico], generazione).split('#')[1]


@functools.lru_cache(maxsize=None)
def file_della_pagina(nome):
    """Un file della pagina dal programma di prova ('' e' index.html): il corpo e il Content-Type."""
    with urllib.request.urlopen(PAGINA + nome) as r:
        return r.read(), r.headers['Content-Type']


def pages(pg, buste, dopo, dentro=None):
    """Apre la pagina come sta su GitHub Pages: CRUSCOTTO + dopo (il frammento del collegamento) o, con dentro, un'altra
    pagina che la tiene in un iframe. E' tutto finto: i file sono quelli del programma di prova, con solo il corpo e il
    Content-Type, senza le intestazioni del programma; buste ({nome: testo}, None: la rete manca) e' quello che c'e' in
    dati-1, e si puo' cambiare a pagina aperta. Ogni altra richiesta si interrompe e si conta. Da' quello che ha visto."""
    visto = SimpleNamespace(richieste=[], raw=[], interrotte=[], errori=[], k=re.findall('k=([^&]+)', dopo))

    def richiesta(r):
        visto.richieste.append((r.url, r.headers.get('referer', '')))
        if r.url.startswith(RAW):
            visto.raw.append(r.url[len(RAW):])

    def console(m):     # una busta che non c'e' o che non arriva non e' un errore della pagina, ma il browser lo scrive
        if m.type == 'error' and not (m.text.startswith('Failed to load resource') and m.location['url'].startswith(RAW)):
            visto.errori.append(m.text)

    def interrompi(r):
        visto.interrotte.append(r.request.url)
        r.abort()

    def un_file(r):
        nome = r.request.url.split('?')[0][len(CRUSCOTTO):]
        if nome not in ('', 'cruscotto.css', 'cruscotto.js') and not nome.startswith('fonts/'):
            return interrompi(r)
        corpo, tipo = file_della_pagina(nome)
        r.fulfill(status=200, content_type=tipo, body=corpo)

    def una_busta(r):
        testo = buste.get(r.request.url[len(RAW):], '')
        if testo is None:
            return r.abort()
        r.fulfill(status=200 if testo else 404, content_type='application/json',
                  headers={'Access-Control-Allow-Origin': '*'}, body=testo)

    pg.on('request', richiesta)
    pg.on('pageerror', lambda e: visto.errori.append(str(e)))
    pg.on('console', console)
    pg.route('**/*', interrompi)        # la rotta scritta dopo vale prima: qui arriva solo quello che le altre lasciano
    pg.route('**/favicon.ico', lambda r: r.fulfill(status=404))
    pg.route(CRUSCOTTO + '**', un_file)
    pg.route(RAW + '*', una_busta)
    if dentro:
        pg.route(dentro, lambda r: r.fulfill(status=200, content_type='text/html',
                                             body='<iframe src="%s"></iframe>' % (CRUSCOTTO + dopo).replace('&', '&amp;')))
    pg.goto(dentro or CRUSCOTTO + dopo)
    return visto


def aspetta(pg, sel):
    """Aspetta un elemento al massimo 10 secondi: se non arriva, la prova dice che cosa c'e' al suo posto e le altre
    vanno avanti."""
    try:
        pg.wait_for_selector(sel, timeout=10000)
    except Scaduto:
        pass


def aperta(pg):
    """Aspetta i numeri su Pages: prima i controlli d'avvio (aria-busy c'e' da quando la pagina parte), poi la lettura."""
    aspetta(pg, '#vista[aria-busy]')
    aspetta(pg, '#aggiorna:enabled')


def messaggio(pg):
    """Quello che si legge nella pagina quando c'e' il testo a pagina intera, un elemento solo."""
    aspetta(pg, 'body > .messaggio:only-child')
    return pg.evaluate('document.body.textContent')


def pulita(pg, visto, prova, host=(urlsplit(CRUSCOTTO).hostname, urlsplit(RAW).hostname)):
    """La fine di ogni prova pages_*, poi chiude la pagina: chiesti solo gli host attesi; la chiave del collegamento mai
    in un indirizzo, in un Referer o nella pagina; la pagina non dice il suo indirizzo a nessuno (i caratteri li chiede
    il foglio di stile, allo stesso sito, e il browser ci mette il suo); nessun errore."""
    altrove = [u for u, _ in visto.richieste if urlsplit(u).hostname not in host]
    detta = [r for r in visto.richieste if any(k in ' '.join(r) for k in visto.k)
             or ('github.io' in r[1] and r[1] != CRUSCOTTO + 'cruscotto.css')]
    scritta = any(k in f.content() for f in pg.frames if f.url.startswith(CRUSCOTTO) for k in visto.k)
    ok(prova + ': solo gli indirizzi del cruscotto e dei dati, e la pagina non dice il suo; la chiave mai in un '
       'indirizzo o nella pagina; nessun errore JavaScript o della CSP, nessuna richiesta interrotta',
       visto.richieste and not (altrove or detta or scritta or visto.errori or visto.interrotte),
       (altrove[:3], detta[:3], scritta, visto.errori[:3], visto.interrotte[:3]))
    pg.close()


with sync_playwright() as p:
    br = p.chromium.launch(executable_path=os.environ.get('CHROMIUM') or None)
    # un fuso lontano (UTC+14): con l'ora del dispositivo invece di quella italiana i giorni non tornerebbero
    ctx = br.new_context(viewport={'width': 1366, 'height': 820}, locale='it-IT', timezone_id='Pacific/Kiritimati')
    pg = ctx.new_page()
    err, letti, dialoghi = [], [], []
    segui(pg, err, letti)
    pg.on('dialog', lambda d: (dialoghi.append(d.message), d.dismiss()))

    # ---------------------------------------------------------------- oggi_come_i_dati: i dati del programma di prova
    with pg.expect_response(lambda r: r.url.endswith('/cruscotto-online/dati/oggi.json')) as risposta:
        pg.goto(PAGINA)
    finito(pg)
    dati = risposta.value.json()
    strutture = dati['strutture']
    ok('in cima «Cruscotto del gruppo · Direzione»; la pagina legge solo oggi.json e lo storico della Direzione',
       pg.text_content('#titolo') == 'Cruscotto del gruppo · Direzione'
       and sorted(set(letti)) == ['oggi.json', 'storico-direzione.json'], (pg.text_content('#titolo'), letti))
    riquadri = pg.evaluate(LEGGI, '#vista .riquadro')
    ok('oggi_come_i_dati: un riquadro per struttura, nell\'ordine dei dati, con il suo nome',
       len(strutture) >= 2 and [r['titolo'] for r in riquadri] == [s['nome'] for s in strutture],
       (len(riquadri), len(strutture)))
    ora = 'dati delle %d:%s' % (int(dati['creato'][11:13]), dati['creato'][14:16])
    for i, (r, s) in enumerate(zip(riquadri, strutture)):
        attesi = (ora, numeri(s), da_confermare(s['da_confermare']['giorno'], s['da_confermare']['numero']),
                  'mezze giornate senza medico, 8 giorni: %(libere)d su %(totale)d' % s['mezze_prossime'])
        ok('oggi_come_i_dati, struttura n. %d: ora dei dati, appuntamenti nei cinque stati, da confermare e mezze '
           'giornate come nei dati' % (i + 1), (r['ora'], r['numeri'], r['confermare'], r['mezze']) == attesi,
           ((r['ora'], r['numeri'], r['confermare'], r['mezze']), attesi))
    fascia = (pg.evaluate(LEGGI, '#vista .fascia') or [{}])[0]
    confermare = {s['da_confermare']['giorno'] for s in strutture}
    attesi = ('Gruppo · oggi ' + giorno(strutture[0]['giorno']),
              {k: str(sum(s['appuntamenti'][k] for s in strutture)) for k in STATI},
              'mezze giornate senza medico nei prossimi 8 giorni: %d su %d'
              % tuple(sum(s['mezze_prossime'][k] for s in strutture) for k in ('libere', 'totale')),
              da_confermare(min(confermare), sum(s['da_confermare']['numero'] for s in strutture))
              if len(confermare) == 1 else None)
    ok('oggi_come_i_dati: la fascia «Gruppo · oggi …» con le somme (da confermare solo con lo stesso giorno)',
       tuple(fascia.get(k) for k in ('titolo', 'numeri', 'mezze', 'confermare')) == attesi, (fascia, attesi))
    ok('le schede Oggi, Settimana, Sett. scorsa, Mese, Mese scorso, con Oggi scelta',
       pg.locator('#schede button').all_text_contents() == ['Oggi', 'Settimana', 'Sett. scorsa', 'Mese', 'Mese scorso']
       and pg.locator('#schede button').first.get_attribute('aria-pressed') == 'true',
       pg.locator('#schede button').all_text_contents())
    ok('i filtri: «Tutte» e uno per struttura',
       pg.locator('#filtri button').all_text_contents() == ['Tutte'] + [s['nome'] for s in strutture],
       pg.locator('#filtri button').count())
    # «Aggiorna»: la vista si rifa' da capo (il segno messo sulla fascia vecchia sparisce), senza crescere
    pg.evaluate("document.querySelector('#vista .fascia').dataset.vecchia = '1'")
    prima = len(letti)
    pg.click('#aggiorna')
    pg.wait_for_selector('#vista .fascia:not([data-vecchia])')
    finito(pg)
    ok('«Aggiorna» rilegge oggi e lo storico e rifà la vista, senza riquadri in più',
       sorted(letti[prima:]) == ['oggi.json', 'storico-direzione.json']
       and pg.locator('#vista .riquadro').count() == len(strutture) and pg.locator('#vista .fascia').count() == 1,
       (letti[prima:], pg.locator('#vista .riquadro').count()))
    letti.clear()
    apri(pg, PAGINA + '?pubblico=reparto')
    ok('con ?pubblico=reparto: «Cruscotto del gruppo · Reparto» e lo storico del Reparto',
       pg.text_content('#titolo') == 'Cruscotto del gruppo · Reparto'
       and sorted(set(letti)) == ['oggi.json', 'storico-reparto.json'], (pg.text_content('#titolo'), letti))
    # il pubblico e' chiuso: un ?pubblico= scritto male da' il Reparto, che non vede gli incassi, mai la Direzione
    for scritto, chi in (('direzione', 'direzione'), ('Reparto', 'reparto'), ('reparto%20', 'reparto')):
        letti.clear()
        apri(pg, PAGINA + '?pubblico=' + scritto)
        ok('con ?pubblico=%s: «Cruscotto del gruppo · %s» e storico-%s.json' % (scritto, chi.capitalize(), chi),
           pg.text_content('#titolo') == 'Cruscotto del gruppo · ' + chi.capitalize()
           and sorted(set(letti)) == ['oggi.json', 'storico-%s.json' % chi], (pg.text_content('#titolo'), letti))
    # la regola vale per tutto quello che segue l'indirizzo: la Direzione solo con l'indirizzo nudo o con proprio
    # «?pubblico=direzione»; ogni altra cosa, anche scritta male, il Reparto, senza incassi in nessuna scheda
    for dopo in ('?pubblico=tutti', '?pubblico=', '?pubblico=direzione&pubblico=reparto', '?publico=reparto',
                 '?Pubblico=reparto', '?reparto', '#pubblico=reparto'):
        letti.clear()
        apri(pg, PAGINA + dopo)
        pulito = [pg.evaluate(SENZA_INCASSI)]
        for i in range(1, 5):
            scheda(pg, i)
            pulito.append(pg.evaluate(SENZA_INCASSI))
        ok('con %s: «Cruscotto del gruppo · Reparto», storico-reparto.json e mai quello della Direzione; in nessuna '
           'scheda, con ogni <details> aperto, «incass» o «€»' % dopo,
           pg.text_content('#titolo') == 'Cruscotto del gruppo · Reparto'
           and sorted(set(letti)) == ['oggi.json', 'storico-reparto.json'] and all(pulito),
           (pg.text_content('#titolo'), letti, pulito))

    # ------------------------------------------------------- le somme e i filtri, con un pacchetto inventato
    servi(pg, pacchetto(NORD, SUD))
    apri(pg)
    fascia = pg.evaluate(LEGGI, '#vista .fascia')[0]
    ok('somme: appuntamenti 32 · fatti 14 · da fare 13 · da segnare 1 · non presentati 1 · disdetti 3',
       fascia['numeri'] == {'totale': '32', 'fatti': '14', 'non_presentati': '1', 'disdetti': '3', 'da_segnare': '1',
                            'da_fare': '13'}, fascia['numeri'])
    ok('somme: mezze giornate senza medico 12 su 60; da confermare con lo stesso giorno 9 + 5',
       fascia['mezze'] == 'mezze giornate senza medico nei prossimi 8 giorni: 12 su 60'
       and fascia['confermare'] == 'da confermare %s: 14' % giorno(DOMANI.isoformat()), fascia)
    servi(pg, pacchetto(NORD, struttura('Centro Sud', (6, 0, 2, 1, 9), (DOPODOMANI, 5), (7, 36))))
    apri(pg)
    fascia, riquadri = pg.evaluate(LEGGI, '#vista .fascia')[0], pg.evaluate(LEGGI, '#vista .riquadro')
    ok('somme: con due giorni diversi «da confermare» resta solo nei riquadri',
       fascia['confermare'] is None and [r['confermare'] for r in riquadri]
       == [da_confermare(DOMANI.isoformat(), 9), da_confermare(DOPODOMANI.isoformat(), 5)], (fascia, riquadri))
    pg.locator('#filtri button', has_text='Centro Sud').click()
    ok('filtri: «Centro Sud» mostra solo il suo riquadro, senza la fascia del gruppo',
       [r['titolo'] for r in pg.evaluate(LEGGI, '#vista .riquadro')] == ['Centro Sud']
       and pg.locator('#vista .fascia').count() == 0
       and pg.locator('#filtri button', has_text='Centro Sud').get_attribute('aria-pressed') == 'true')
    pg.locator('#filtri button', has_text='Tutte').click()
    ok('filtri: «Tutte» rimette i due riquadri e la fascia',
       pg.locator('#vista .riquadro').count() == 2 and pg.locator('#vista .fascia').count() == 1)
    servi(pg, pacchetto())
    apri(pg)
    ok('un pacchetto senza strutture: la fascia dice «nessuna struttura da sommare», nessun numero',
       'nessuna struttura da sommare' in pg.text_content('#vista .fascia')
       and pg.locator('#vista [data-stato]').count() == 0, pg.text_content('#vista'))

    # ---------------------------------------------------------- i nomi, il singolare, da confermare senza giorno
    servi(pg, pacchetto(NORD, dict(SUD, nome='')))
    apri(pg)
    riquadri, motivo = pg.evaluate(LEGGI, '#vista .riquadro'), testo_di(pg, '#vista .non-valida .motivo')
    ok('una struttura senza un nome valido è «struttura n. 2»: nel titolo, nel motivo e nella fascia',
       riquadri[1]['titolo'] == 'struttura n. 2' and motivo.startswith('struttura n. 2: ')
       and testo_di(pg, '#vista .fascia h2').startswith('Gruppo (senza struttura n. 2: dati non validi) · '),
       (riquadri[1]['titolo'], motivo, testo_di(pg, '#vista .fascia h2')))
    servi(pg, pacchetto(NORD, dict(SUD, nome=''), dict(SUD, nome='struttura n. 2')))
    apri(pg)
    ok('un nome valido uguale a quello di ripiego di un\'altra («struttura n. 2»): «dati non validi», nessun numero',
       'dati non validi: non li mostro' in testo_di(pg, '#vista .avviso.grave')
       and pg.locator('#vista [data-stato]').count() == 0, testo_di(pg, '#vista'))
    rovescio = '\u202eCentro Nord'         # un carattere che gira a sinistra tutto quello che viene dopo
    servi(pg, pacchetto(dict(NORD, nome=rovescio), SUD))
    apri(pg)
    ok('un nome che comincia con U+202E sta dentro <bdi>, nel riquadro e nel filtro',
       pg.evaluate("n => [...document.querySelectorAll('#vista .riquadro h2 bdi, #filtri button bdi')]"
                   ".filter(b => b.textContent === n).length", rovescio) == 2)
    servi(pg, pacchetto(struttura('Clinica Collina', (1, 0, 0, 0, 0), (DOMANI, 1), (0, 2)), SUD))
    apri(pg)
    ok('singolare: «1 appuntamento»', testo_di(pg, '#vista .riquadro .totale') == '1 appuntamento',
       testo_di(pg, '#vista .riquadro .totale'))
    servi(pg, pacchetto(NORD, MARE))
    apri(pg)
    riquadri, fascia = pg.evaluate(LEGGI, '#vista .riquadro'), pg.evaluate(LEGGI, '#vista .fascia')[0]
    ok('da confermare senza giorno: nel riquadro «da confermare: nessun appuntamento nei prossimi giorni»; la fascia, '
       'con un giorno e un null, non lo somma', riquadri[1]['confermare'] == da_confermare(None, 0)
       and fascia['confermare'] is None, (riquadri[1], fascia))
    servi(pg, pacchetto(MARE, dict(MARE, nome='Clinica Collina')))
    apri(pg)
    fascia = pg.evaluate(LEGGI, '#vista .fascia')[0]
    ok('da confermare senza giorno in tutte: la fascia dice «da confermare: nessun appuntamento nei prossimi giorni»',
       fascia['confermare'] == da_confermare(None, 0), fascia)

    # ------------------------------------------------------------------------------------------------ nome_con_html
    trappola = '<img src=x onerror=alert(1)>'
    servi(pg, pacchetto(dict(NORD, nome=trappola), SUD))
    apri(pg)
    pg.wait_for_timeout(300)        # un'immagine rotta chiamerebbe onerror dopo un momento
    riquadri = pg.evaluate(LEGGI, '#vista .riquadro')
    ok('nome_con_html: il nome si legge come testo, nel riquadro e nel filtro',
       riquadri[0]['titolo'] == trappola and trappola in pg.locator('#filtri button').all_text_contents(), riquadri[0])
    ok('nome_con_html: nella pagina nessuna immagine e nessun dialogo',
       pg.locator('img').count() == 0 and not dialoghi, (pg.locator('img').count(), dialoghi))

    # -------------------------------------------------------------------------------------------- pacchetto_cattivo
    sud_cattivo = dict(SUD, appuntamenti=dict(SUD['appuntamenti'], totale=19))       # i cinque stati fanno 18
    servi(pg, pacchetto(sud_cattivo, NORD))
    apri(pg)
    riquadri, fascia = pg.evaluate(LEGGI, '#vista .riquadro'), pg.evaluate(LEGGI, '#vista .fascia')[0]
    ok('pacchetto_cattivo: il riquadro di Centro Sud in rosso con «dati non validi: non li mostro», senza numeri',
       riquadri[0]['titolo'] == 'Centro Sud' and 'non-valida' in riquadri[0]['classi'].split()
       and 'dati non validi: non li mostro' in riquadri[0]['testo'] and not riquadri[0]['numeri'], riquadri[0])
    ok('pacchetto_cattivo: la fascia «Gruppo (senza Centro Sud: dati non validi)» con i numeri di Centro Nord',
       fascia['titolo'].startswith('Gruppo (senza Centro Sud: dati non validi) · oggi ')
       and fascia['numeri'] == numeri(NORD) and riquadri[1]['numeri'] == numeri(NORD), fascia)
    s = pg.evaluate('strutture => CruscottoOnline.somma(strutture)', [sud_cattivo, NORD])
    ok('CruscottoOnline.somma: Centro Sud fra le escluse con il motivo, i numeri di Centro Nord',
       s['escluse'] == [{'nome': 'Centro Sud', 'motivo': 'Centro Sud: i cinque stati fanno 18, il totale è 19'}]
       and s['stati'] == NORD['appuntamenti'] and s['mezze'] == NORD['mezze_prossime']
       and s['da_confermare'] == NORD['da_confermare'], s)
    for caso, cattivo in (('formato 2', dict(pacchetto(NORD, SUD), formato=2)),
                          ('due strutture con lo stesso nome', pacchetto(NORD, dict(SUD, nome='Centro Nord'))),
                          ('un testo che non è JSON', 'questo non è un pacchetto')):
        servi(pg, cattivo)
        apri(pg)
        grave = pg.evaluate("(document.querySelector('#vista .avviso.grave') || {}).textContent || ''")
        ok('pacchetto_cattivo, %s: in rosso «dati non validi: non li mostro», nessun numero' % caso,
           'dati non validi: non li mostro' in grave and pg.locator('#vista [data-stato]').count() == 0,
           pg.text_content('#vista'))
    servi(pg, pacchetto(struttura('Centro Nord', (8, 1, 1, 0, 4), (DOMANI, 9), (5, 24), IERI), SUD))
    apri(pg)
    riquadri, fascia = pg.evaluate(LEGGI, '#vista .riquadro'), pg.evaluate(LEGGI, '#vista .fascia')[0]
    ok('un pacchetto di ieri: «nessun dato di oggi» nel riquadro, e la fascia lo lascia fuori',
       'nessun dato di oggi' in riquadri[0]['testo'] and not riquadri[0]['numeri']
       and fascia['titolo'].startswith('Gruppo (senza Centro Nord: nessun dato di oggi) · oggi ')
       and fascia['numeri'] == numeri(SUD), (riquadri[0], fascia))
    pg.unroute('**/dati/oggi.json')
    pg.route('**/dati/oggi.json', lambda r: r.abort())
    prima = len(err)
    apri(pg)
    ok('errore di rete: «non riesco a leggere i dati: riprovo tra poco»',
       'non riesco a leggere i dati: riprovo tra poco' in pg.text_content('#vista'), pg.text_content('#vista'))
    pg.unroute('**/dati/oggi.json')
    pg.route('**/dati/oggi.json', lambda r: r.fulfill(status=404))
    apri(pg)
    ok('un 404 del programma è un errore di rete come gli altri («nessun dato ancora» si dice solo su GitHub Pages)',
       testo_di(pg, '#vista') == RETE, testo_di(pg, '#vista'))
    # con la pagina gia' aperta, una lettura che non va lascia i numeri dell'ultima che e' andata
    servi(pg, pacchetto(NORD, SUD))
    apri(pg)
    pg.unroute('**/dati/oggi.json')
    pg.route('**/dati/oggi.json', lambda r: r.abort())
    pg.click('#aggiorna')
    pg.wait_for_selector('#vista .avviso.rete')
    finito(pg)
    fascia = (pg.evaluate(LEGGI, '#vista .fascia') or [{'numeri': {}}])[0]
    ok('errore di rete a pagina aperta: l\'avviso, e restano i numeri dell\'ultima lettura',
       fascia['numeri'].get('totale') == '32', pg.text_content('#vista'))
    err[prima:] = [e for e in err[prima:] if 'Failed to load resource' not in e]     # le richieste fallite: volute
    pg.unroute('**/dati/oggi.json')

    # ---------------------------------------------------------------- Oggi non aspetta lo storico (che e' piu' grande)
    fermi = []
    pg.route('**/dati/storico-direzione.json', lambda r: fermi.append(r))
    pg.goto(PAGINA)
    pg.wait_for_selector('#vista .riquadro')
    ok('Oggi non aspetta lo storico: i riquadri ci sono mentre lo storico è ancora in viaggio, e la vista di Oggi non è '
       'più occupata (aria-busy false, «Aggiorna» ancora spento)',
       pg.get_attribute('#vista', 'aria-busy') == 'false' and pg.locator('#aggiorna').is_disabled()
       and pg.locator('#vista .riquadro').count() == len(strutture), pg.get_attribute('#vista', 'aria-busy'))
    scheda(pg, 1)
    ok('la scheda di un periodo, con lo storico in viaggio: «carico i dati…», e la vista è occupata (aria-busy true)',
       testo_di(pg, '#vista') == 'carico i dati…' and pg.get_attribute('#vista', 'aria-busy') == 'true',
       (testo_di(pg, '#vista'), pg.get_attribute('#vista', 'aria-busy')))
    for _ in range(100):
        if fermi:
            break
        pg.wait_for_timeout(50)
    for r in fermi:
        r.continue_()
    pg.wait_for_selector('#vista[aria-busy="false"]')
    ok('arrivato lo storico, la scheda Settimana si disegna da sola',
       pg.locator('#vista .fascia').count() == 1 and 'carico i dati' not in testo_di(pg, '#vista')
       and pg.locator('#schede button').nth(1).get_attribute('aria-pressed') == 'true', testo_di(pg, '#vista'))
    pg.unroute('**/dati/storico-direzione.json')

    # ---------------------------------------------------------- periodi_come_i_dati: lo storico del programma di prova
    with pg.expect_response(lambda r: r.url.endswith('/cruscotto-online/dati/storico-direzione.json')) as risposta:
        apri(pg)
    storico = risposta.value.json()
    ok('le schede dei periodi si possono scegliere; all\'apertura è scelta Oggi',
       pg.locator('#schede button:disabled').count() == 0
       and pg.locator('#schede button').first.get_attribute('aria-pressed') == 'true')
    for i, k in enumerate(PERIODI):
        scheda(pg, i + 1)
        controlla_periodo(pg, storico, k, 'periodi_come_i_dati')

    # ---------------------------------- lo storico inventato: i numeri scritti qui, occupazione_zero, sommaPeriodo
    inv = inventato('direzione', NORD_STORICO, SUD_STORICO)
    ok('lo storico inventato passa il controllo della pagina', pg.evaluate('p => CruscottoOnline.controlla(p)', inv) == [],
       pg.evaluate('p => CruscottoOnline.controlla(p)', inv))
    servi(pg, inv, 'storico-direzione.json')
    apri(pg)
    visti = {}
    for i, k in enumerate(PERIODI):
        scheda(pg, i + 1)
        visti[k] = controlla_periodo(pg, inv, k, 'storico inventato')
        if k == 'settimana':
            vuoto = 'NaN' not in testo_di(pg, '#vista')
    (fascia, (nord, sud)), sett_scorsa = visti['settimana'], visti['settimana_scorsa'][1][0]
    ok('Settimana: non presentati 6,2% a Centro Nord (1 su 16, arrotondato come il Riepilogo), 50% a Centro Sud, '
       '18,2% nella fascia (4 su 22, dalle somme); «—» dove nessuno doveva venire',
       (nord['quota'], sud['quota'], fascia['quota'], visti['settimana_scorsa'][1][1]['quota'])
       == ('6,2%', '50%', '18,2%', '—'), (nord['quota'], sud['quota'], fascia['quota']))
    ok('occupazione_zero: con 0 minuti di turno l\'occupazione è «—», nel riquadro e nella stanza, mai NaN o 0%; '
       'la fascia 455 su 1200 minuti, 37,9%',
       sud['occupazione'] == '—' and sud['stanze'][0][7] == '—' and fascia['occupazione'] == '37,9%' and vuoto,
       (sud['occupazione'], sud['stanze'], fascia['occupazione']))
    ok('in euro con Intl: 12000 centesimi sono «120,00 €», «1 pagamento»; «80,77 € in 2 pagamenti»',
       re.fullmatch(r'120,00\s€', euro(pg, 12000)) is not None and nord['incassato'] == euro(pg, 12000) + ' in 1 pagamento'
       and sett_scorsa['incassato'] == euro(pg, 8077) + ' in 2 pagamenti', (euro(pg, 12000), nord['incassato']))
    ok('singolare e plurale: «16 appuntamenti», «1 intervento»; «2 interventi»',
       nord['totali'] == ['16 appuntamenti', '1 intervento'] and sud['totali'] == ['6 appuntamenti', '2 interventi'],
       (nord['totali'], sud['totali']))
    ok('le colonne delle visite dicono giorno e numero: «martedì 8/12: 15 visite», «mercoledì 2/12: 1 visita»',
       'martedì 8/12: 15 visite' in nord['colonne'] and 'mercoledì 2/12: 1 visita' in sett_scorsa['colonne'],
       (nord['colonne'][:3], sett_scorsa['colonne'][:3]))
    rotto = json.loads(json.dumps(inv['strutture'][1]))
    rotto['periodi']['settimana']['appuntamenti']['totale'] += 1
    s = pg.evaluate('([s, k]) => CruscottoOnline.sommaPeriodo(s, k)', [[inv['strutture'][0], rotto], 'settimana'])
    g = gruppo(inv['strutture'][:1], 'settimana')
    ok('CruscottoOnline.sommaPeriodo: le somme fra le strutture valide, quella con errori fra le escluse con il motivo',
       {c: s.get(c) for c in g} == g and [e['nome'] for e in s['escluse']] == ['Centro Sud']
       and 'Centro Sud, settimana: i cinque stati fanno 6, il totale è 7' in s['escluse'][0]['motivo'], s)
    s = pg.evaluate('([s, k]) => CruscottoOnline.sommaPeriodo(s, k)', [inv['strutture'], 'mese'])
    g = gruppo(inv['strutture'], 'mese')
    ok('CruscottoOnline.sommaPeriodo: due strutture, il mese: conteggi, minuti, centesimi e giorni per data',
       {c: s.get(c) for c in g} == g and s['escluse'] == [], {c: (s.get(c), g[c]) for c in g if s.get(c) != g[c]})
    # gli euro: oltre 2^46 · 100 centesimi cent / 100 puo' sbagliare l'ultimo centesimo, e la pagina scrive «—»
    grandi = inventato('direzione', ('Centro Nord', {'2026-11-20': ((1, 0, 0, 0, 0), (1, 7036874417766401, 'pos')),
                                                     '2026-11-23': ((1, 0, 0, 0, 0), (1, 123456789, 'contanti'))},
                                     {'minuti_turno': 60, 'minuti_occupati': 30, 'mezze': 2, 'libere': 0}, (0,) * 5))
    servi(pg, grandi, 'storico-direzione.json')
    apri(pg)
    scheda(pg, 4)
    nord = pg.evaluate(LEGGI_PERIODO, '#vista .riquadro')[0]
    incassati = {r[0]: r[2] for r in nord['incassi']}
    ok('euro: 7036874417766401 centesimi (più di 2^46 · 100) sono «—», anche nel modo di pagamento e nel totale; '
       '123456789 centesimi «1.234.567,89 €»',
       incassati.get('venerdì 20/11') == '—' and nord['metodi'].get('pos') == 'POS / carta: — (1 pagamento)'
       and nord['incassato'] == '— in 2 pagamenti'
       and re.fullmatch(r'1\.234\.567,89\s€', incassati.get('lunedì 23/11', '')) is not None,
       (incassati.get('venerdì 20/11'), incassati.get('lunedì 23/11'), nord['metodi'].get('pos'), nord['incassato']))

    # ------------------------------------------------------------------- periodo_mancante: senza settimana e mese
    senza = inventato('direzione', NORD_STORICO, SUD_STORICO)
    for st in senza['strutture']:
        del st['periodi']['settimana'], st['periodi']['mese']
    servi(pg, senza, 'storico-direzione.json')
    prima = len(err)
    apri(pg)
    for i in (1, 2, 3, 4):
        scheda(pg, i)
        controlla_periodo(pg, senza, PERIODI[i - 1], 'periodo_mancante')
    ok('periodo_mancante: nessun errore JavaScript', len(err) == prima, err[prima:])
    pg.unroute('**/dati/storico-direzione.json')

    # ---------------------------------------------------------------------------------------- reparto_senza_incassi
    letti.clear()
    with pg.expect_response(lambda r: r.url.endswith('/cruscotto-online/dati/storico-reparto.json')) as risposta:
        apri(pg, PAGINA + '?pubblico=reparto')
    reparto = risposta.value.json()
    ok('reparto_senza_incassi: la pagina chiede solo oggi.json e storico-reparto.json',
       sorted(set(letti)) == ['oggi.json', 'storico-reparto.json'], letti)
    pulito = pg.evaluate(SENZA_INCASSI)
    for i, k in enumerate(PERIODI):
        scheda(pg, i + 1)
        controlla_periodo(pg, reparto, k, 'reparto_senza_incassi')
        pulito = pulito and pg.evaluate(SENZA_INCASSI)
    ok('reparto_senza_incassi: in nessuna scheda, nemmeno nel codice della pagina, nel titolo o nei <details> aperti '
       '(«Come si contano», i numeri giorno per giorno), «incass» o «€»', pulito)
    ok('reparto_senza_incassi: CruscottoOnline.sommaPeriodo dà incassi_metodo null',
       pg.evaluate('([s, k]) => CruscottoOnline.sommaPeriodo(s, k).incassi_metodo',
                   [reparto['strutture'], 'mese_scorso']) is None)
    servi(pg, inv, 'storico-reparto.json')          # lo storico della Direzione, con gli incassi
    apri(pg, PAGINA + '?pubblico=reparto')
    scheda(pg, 1)
    ok('uno storico della Direzione al Reparto: «dati non validi: non li mostro», nessun numero e nessun «€»',
       'dati non validi: non li mostro' in testo_di(pg, '#vista .avviso.grave') and '€' not in pg.text_content('body')
       and pg.locator('#vista [data-stato]').count() == 0, testo_di(pg, '#vista'))
    # una chiave «incassi» in un giorno di Centro Sud: il suo riquadro rosso dice solo «dati non validi», mai il motivo,
    # che nominerebbe gli incassi
    con_incassi = inventato('reparto', NORD_STORICO, SUD_STORICO)
    con_incassi['strutture'][1]['giorni'][0]['incassi'] = {'numero': 1, 'cent': 2500}
    servi(pg, con_incassi, 'storico-reparto.json')
    apri(pg, PAGINA + '?pubblico=reparto')
    pulito, rossi = pg.evaluate(SENZA_INCASSI), []
    for i in range(1, 5):
        scheda(pg, i)
        rossi.append([(r['titolo'], r['testo']) for r in pg.evaluate(LEGGI, '#vista .riquadro.non-valida')])
        pulito = pulito and pg.evaluate(SENZA_INCASSI)
    ok('reparto_senza_incassi: con una chiave «incassi» in Centro Sud, in ogni scheda il suo riquadro rosso dice solo '
       '«dati non validi», senza il motivo; nella pagina né «incass» né «€»',
       pulito and rossi == [[('Centro Sud', 'Centro Sud' + 'dati non validi: non li mostro')]] * 4, rossi)
    pg.unroute('**/dati/storico-reparto.json')
    servi(pg, inventato('reparto', NORD_STORICO, SUD_STORICO), 'storico-direzione.json')
    apri(pg)
    scheda(pg, 1)
    ok('uno storico del Reparto alla Direzione: «dati non validi: non li mostro», nessun numero',
       'dati non validi: non li mostro' in testo_di(pg, '#vista .avviso.grave')
       and pg.locator('#vista [data-stato]').count() == 0, testo_di(pg, '#vista'))
    pg.unroute('**/dati/storico-direzione.json')

    # ---------------------------------------------------------------------------------------------- come_si_contano
    apri(pg)
    nota = testo_di(pg, '.come-si-contano')
    ok('come_si_contano: in fondo una nota per numero (fatti, da segnare, da confermare, incassi…) e il Riepilogo',
       all(t in nota for t in ('Come si contano', 'arrivo segnato, anche con la visita ancora in corso',
                               'orario finito senza esito', 'anche gli interventi delle sale operatorie', 'incassi',
                               'il Riepilogo del periodo, non come la pagina Statistiche, che lascia fuori i non '
                               'presentati')), nota)

    # ---------------------------------------------------------------------------------------------------- vettori_js
    # i vettori passano come testo e si leggono con JSON.parse nella pagina: con un dict Playwright farebbe di
    # «__proto__» il prototipo invece di una chiave, e di un numero di 4300 cifre un oggetto invece di Infinity
    with open(VETTORI, encoding='utf-8') as f:
        testo = f.read()
    vettori = json.loads(testo)
    verdetti = pg.evaluate("""t => JSON.parse(t).map(v => {
        try { return CruscottoOnline.controlla(v.pacchetto).length === 0; } catch (e) { return 'eccezione: ' + e; }
    })""", testo)
    diversi = [(v['nome'], j) for v, j in zip(vettori, verdetti) if j is not v['valido']]
    ok('vettori_js: CruscottoOnline.controlla dà lo stesso verdetto di controlla_pacchetto su %d vettori' % len(vettori),
       len(verdetti) == len(vettori) and not diversi, diversi[:5])
    # «prossimo» e «fine giornata» (passo 2): giorno e ora, o null, con le stesse parole del programma
    attesi = {'prossimo con lo spazio al posto della «T»: "2026-12-11 10:30"':
              ['Pacchetto: «prossimo» deve essere giorno e ora, come 2026-12-11T10:30, o null'],
              'prossimo con un\'ora che non esiste: "2026-12-11T25:00"':
              ['Pacchetto: «prossimo» deve essere giorno e ora, come 2026-12-11T10:30, o null'],
              'fine giornata che non è giorno e ora: "domani"':
              ['Centro Nord: «fine giornata» deve essere giorno e ora, come 2026-12-11T10:30, o null'],
              'oggi senza prossimo': ['Pacchetto: manca «prossimo»']}
    detti = pg.evaluate("""([t, nomi]) => Object.fromEntries(JSON.parse(t).filter(v => nomi.includes(v.nome))
        .map(v => [v.nome, CruscottoOnline.controlla(v.pacchetto)]))""", [testo, list(attesi)])
    ok('vettori_js: «prossimo» e «fine giornata» sbagliati, con le stesse parole di controlla_pacchetto', detti == attesi,
       detti)

    # ---------------------------------------------------------------------------------------------------------- stili
    servi(pg, pacchetto(NORD, SUD))
    apri(pg)
    sfondi = []
    for i, stile in enumerate(('clinica', 'notturno', 'carta', 'contrasto')):
        pg.locator('#stili button').nth(i).click()
        sfondi.append(pg.evaluate('getComputedStyle(document.body).backgroundColor'))
        ok('stili: «%s» mette data-stile="%s" su <html>' % (pg.locator('#stili button').nth(i).text_content(), stile),
           pg.evaluate('document.documentElement.dataset.stile') == stile
           and pg.locator('#stili button').nth(i).get_attribute('aria-pressed') == 'true',
           pg.evaluate('document.documentElement.dataset.stile'))
    ok('stili: quattro sfondi diversi', len(set(sfondi)) == 4, sfondi)
    apri(pg)
    ok('stili: ricaricando resta l\'ultimo scelto', pg.evaluate('document.documentElement.dataset.stile') == 'contrasto')
    pg.locator('#stili button').first.click()
    chiaro = pg.evaluate('getComputedStyle(document.body).backgroundColor')
    pg.emulate_media(color_scheme='dark')
    ok('stili: con il dispositivo in scuro, «Clinica» è scura',
       pg.evaluate('getComputedStyle(document.body).backgroundColor') != chiaro, chiaro)
    pg.emulate_media(color_scheme='light')

    # ------------------------------------------------------------------------------------------------------- telefono
    pg.set_viewport_size({'width': 390, 'height': 844})
    servi(pg, pacchetto(dict(NORD, nome='x' * 80), SUD))     # il nome più lungo che i dati possono avere
    apri(pg)
    larghezze = pg.evaluate('[document.documentElement.scrollWidth, document.documentElement.clientWidth]')
    ok('telefono: a 390 px niente scorrimento laterale, anche con un nome di 80 caratteri',
       larghezze[0] <= larghezze[1], larghezze)
    sinistre = pg.evaluate("[...document.querySelectorAll('#vista .riquadro')].map(r => r.getBoundingClientRect().left)")
    ok('telefono: i riquadri uno sotto l\'altro', len(sinistre) == 2 and sinistre[0] == sinistre[1], sinistre)
    scheda(pg, 4)       # il mese scorso c'e' sempre: un mese di colonne e la tabella delle stanze
    larghezze = pg.evaluate('[document.documentElement.scrollWidth, document.documentElement.clientWidth]')
    ok('telefono: nella scheda Mese scorso, con i grafici e la tabella delle stanze, niente scorrimento laterale',
       larghezze[0] <= larghezze[1] and pg.locator('#vista .riquadro').count() >= 2, larghezze)
    scheda(pg, 0)
    pg.set_viewport_size({'width': 1366, 'height': 820})
    pg.unroute('**/dati/oggi.json')

    # ----- ogni 120 secondi si rilegge oggi.json, lo storico se manca, non va o è di ieri; una lettura che non risponde
    # con il fuso opposto (UTC-11): fra i due, a ogni ora del giorno uno ha la data diversa da quella italiana
    ctx2 = br.new_context(viewport={'width': 1366, 'height': 820}, locale='it-IT', timezone_id='Pacific/Pago_Pago')
    pg2 = ctx2.new_page()
    letti2 = []
    segui(pg2, err, letti2)
    prima = len(err)
    pg2.route('**/dati/storico-direzione.json', lambda r: r.abort())         # all'apertura lo storico non arriva
    pg2.clock.install()             # l'orologio della pagina lo manda avanti la prova
    apri(pg2)
    ok('in un fuso indietro di 12 ore i dati di oggi sono ancora di oggi',
       pg2.locator('#vista .riquadro').count() == len(strutture) and pg2.locator('#vista .senza-dati').count() == 0,
       pg2.text_content('#vista'))
    scheda(pg2, 2)
    ok('lo storico non letto: la scheda Sett. scorsa dice «%s»' % RETE,
       RETE in testo_di(pg2, '#vista') and pg2.locator('#vista .fascia').count() == 0, testo_di(pg2, '#vista'))
    pg2.unroute('**/dati/storico-direzione.json')
    n = len(letti2)
    with pg2.expect_request('**/dati/storico-direzione.json'):
        pg2.clock.run_for(121000)
    finito(pg2)
    ok('dopo 120 secondi la pagina rilegge anche lo storico che manca, e la scheda mostra il periodo',
       sorted(letti2[n:]) == ['oggi.json', 'storico-direzione.json'] and pg2.locator('#vista .fascia').count() == 1
       and RETE not in testo_di(pg2, '#vista'), (letti2[n:], testo_di(pg2, '#vista')[:200]))
    # uno storico che arriva ma non si può mostrare (qui un testo che non è JSON) si rilegge anche lui dopo 120 secondi
    servi(pg2, 'questo non è un pacchetto', 'storico-direzione.json')
    pg2.click('#aggiorna')
    pg2.wait_for_selector('#vista .avviso.grave')
    finito(pg2)
    pg2.unroute('**/dati/storico-direzione.json')
    n = len(letti2)
    with pg2.expect_request('**/dati/oggi.json'):
        pg2.clock.run_for(121000)
    finito(pg2)
    ok('uno storico che non si può mostrare: dopo 120 secondi la pagina lo rilegge, e la scheda mostra il periodo',
       sorted(letti2[n:]) == ['oggi.json', 'storico-direzione.json'] and pg2.locator('#vista .fascia').count() == 1,
       (letti2[n:], testo_di(pg2, '#vista')[:200]))
    scheda(pg2, 0)
    prima_letti = len(letti2)
    with pg2.expect_request('**/dati/oggi.json'):
        pg2.clock.run_for(121000)
    finito(pg2)
    ok('ogni 120 secondi la pagina rilegge oggi.json (lo storico, che ora c\'è, no) e rifà la vista senza crescere',
       letti2[prima_letti:] == ['oggi.json'] and pg2.locator('#vista .riquadro').count() == len(strutture),
       (letti2[prima_letti:], pg2.locator('#vista .riquadro').count()))
    # una lettura che non risponde si lascia dopo 30 secondi; quella dopo legge di nuovo
    fermi = []
    pg2.route('**/dati/oggi.json', lambda r: fermi.append(r))
    pg2.click('#aggiorna')
    for _ in range(100):
        if fermi:
            break
        pg2.wait_for_timeout(50)
    pg2.clock.run_for(30001)
    finito(pg2)
    ok('una lettura che non risponde: dopo 30 secondi «%s», con i numeri di prima' % RETE,
       len(fermi) == 1 and RETE in testo_di(pg2, '#vista') and pg2.locator('#vista .riquadro').count() == len(strutture),
       (len(fermi), testo_di(pg2, '#vista')[:200]))
    for r in fermi:
        r.abort()               # la pagina l'ha gia' lasciata: cosi' non resta appesa alla chiusura
    pg2.unroute('**/dati/oggi.json')
    pg2.click('#aggiorna')
    pg2.wait_for_selector('#vista .avviso.rete', state='detached')
    finito(pg2)
    ok('dopo, «Aggiorna» legge di nuovo: niente avviso, i riquadri di oggi',
       RETE not in testo_di(pg2, '#vista') and pg2.locator('#vista .riquadro').count() == len(strutture),
       testo_di(pg2, '#vista')[:200])
    # passata la mezzanotte italiana lo storico, che è del giorno prima, si rilegge: se no le schede dei periodi
    # resterebbero a ieri. Alle 23:55 e alle 0:01 italiane a Pago Pago (e in UTC) è lo stesso giorno: conta l'italiano
    for quando, attese, detto in (
            (datetime.combine(OGGI, time(23, 55), ROMA), ['oggi.json'], 'alle 23:55 italiane lo storico di oggi resta'),
            (datetime.combine(DOMANI, time(0, 1), ROMA), ['oggi.json', 'storico-direzione.json'],
             'passata la mezzanotte italiana, ogni 120 secondi si rilegge anche lo storico, che è del giorno prima')):
        n = len(letti2)
        pg2.clock.set_system_time(quando)       # l'ora del muro; i 120 secondi li conta run_for
        with pg2.expect_request('**/dati/oggi.json'):
            pg2.clock.run_for(121000)
        finito(pg2)
        ok(detto, sorted(letti2[n:]) == attese, letti2[n:])
    # una data che non e' un testo ({"toString": 0}, che non si puo' nemmeno scrivere come testo) in Centro Sud: solo
    # lei in rosso, nessun errore JavaScript, e il giro dei 120 secondi va avanti
    strana = inventato('direzione', NORD_STORICO, SUD_STORICO)
    strana['strutture'][1]['periodi']['settimana']['da'] = {'toString': 0}
    servi(pg2, strana, 'storico-direzione.json')
    errori_prima = len(err)
    pg2.click('#aggiorna')
    finito(pg2)
    scheda(pg2, 1)
    rossi = [r['titolo'] for r in pg2.evaluate(LEGGI, '#vista .riquadro.non-valida')]
    n = len(letti2)
    with pg2.expect_request('**/dati/oggi.json'):
        pg2.clock.run_for(121000)
    finito(pg2)
    ok('una data {"toString": 0} in Centro Sud: nella scheda Settimana solo Centro Sud in rosso, nessun errore '
       'JavaScript, e dopo 120 secondi la pagina rilegge oggi.json',
       rossi == ['Centro Sud'] and 'oggi.json' in letti2[n:] and len(err) == errori_prima,
       (rossi, letti2[n:], err[errori_prima:]))
    pg2.unroute('**/dati/storico-direzione.json')
    # se decidere se rileggere lo storico si rompe (qui l'ora italiana: Object.fromEntries rotto apposta), il giro
    # rilegge tutti e due; le letture restano ferme finche' Object.fromEntries non e' rimesso, che serve al disegno.
    # Prima una lettura che va: con la rete giu' il giro deciderebbe senza guardare l'ora. fast_forward e non run_for:
    # il giro scatta una volta alla fine, e i 30 secondi delle letture ferme non passano
    pg2.click('#aggiorna')
    finito(pg2)
    fermi = []
    pg2.route('**/dati/*.json', lambda r: fermi.append(r))
    pg2.evaluate("""() => { window.veroFromEntries = Object.fromEntries;
        Object.fromEntries = () => { throw new Error('rotto apposta'); }; }""")
    pg2.clock.fast_forward(121000)
    pg2.evaluate('() => { Object.fromEntries = window.veroFromEntries; }')
    for _ in range(100):
        if len(fermi) >= 2:
            break
        pg2.wait_for_timeout(50)
    for r in fermi:
        r.continue_()
    pg2.unroute('**/dati/*.json')
    finito(pg2)
    ok('con l\'ora italiana rotta il giro dei 120 secondi non si ferma: rilegge oggi.json e lo storico',
       sorted(r.request.url.rsplit('/', 1)[1] for r in fermi) == ['oggi.json', 'storico-direzione.json']
       and len(err) == errori_prima, ([r.request.url for r in fermi], err[errori_prima:]))
    err[prima:] = [e for e in err[prima:] if 'Failed to load resource' not in e]     # le richieste fallite: volute

    # ------------------------------------------------------------------------------------- pages_direzione, pages_reparto
    # i pacchetti del programma di prova; in «oggi» anche due strutture inventate: di festa le sue sono tutte a zero
    dati = {n: pg.request.get(PAGINA + 'dati/%s.json' % f).json()
            for n, f in (('oggi', 'oggi'), ('direzione', 'storico-direzione'), ('reparto', 'storico-reparto'))}
    dati['oggi']['strutture'] += [NORD, SUD]
    servi(pg, dati['oggi'])
    apri(pg)
    locale = pg.evaluate(LEGGI, '#vista .fascia, #vista .riquadro')
    p1 = ctx.new_page()
    p1.add_init_script("""const vera = SubtleCrypto.prototype.importKey;
        SubtleCrypto.prototype.importKey = function (...a) { window.importata = a; return vera.apply(this, a); };""")
    visto = pages(p1, chiuse(dati, 'direzione'), frammento('direzione'))
    aperta(p1)
    online = p1.evaluate(LEGGI, '#vista .fascia, #vista .riquadro')
    ok('pages_direzione: «Cruscotto del gruppo · Direzione», e in Oggi gli stessi nomi e numeri della pagina locale',
       testo_di(p1, '#titolo') == 'Cruscotto del gruppo · Direzione' and len(locale) == 1 + len(dati['oggi']['strutture'])
       and online == locale, (testo_di(p1, '#titolo'), online[:1], locale[:1]))
    for i, k in enumerate(PERIODI):
        scheda(p1, i + 1)
        fascia, _ = controlla_periodo(p1, dati['direzione'], k, 'pages_direzione')
    incassato = fascia.get('incassato') or ''
    ok('pages_direzione: gli incassi del mese scorso ci sono', '€' in incassato, incassato)
    ok('pages_direzione: window.CruscottoOnline ha solo le quattro funzioni del passo 1; la chiave non è lì né in window',
       p1.evaluate("""() => [Object.keys(CruscottoOnline).sort(), Object.values(CruscottoOnline).map(v => typeof v),
           Object.getOwnPropertyNames(window).filter(n => window[n] instanceof CryptoKey)]""")
       == [['carica', 'controlla', 'somma', 'sommaPeriodo'], ['function'] * 4, []])
    chiave = p1.evaluate("() => [importata[0], ...importata.slice(2), importata[1].length, importata[1].every(b => !b)]")
    ok('pages_direzione: la chiave serve solo ad aprire e non si può rileggere; i suoi 32 byte sono azzerati',
       chiave == ['raw', 'AES-GCM', False, ['decrypt'], 32, True], chiave)
    pulita(p1, visto, 'pages_direzione')
    p1 = ctx.new_page()
    visto = pages(p1, chiuse(dati, 'reparto'), '?pubblico=direzione' + frammento('reparto'))    # conta solo il frammento
    aperta(p1)
    nomi = [r['titolo'] for r in p1.evaluate(LEGGI, '#vista .riquadro')]
    pulito = [p1.evaluate(SENZA_INCASSI)]
    for i, k in enumerate(PERIODI):
        scheda(p1, i + 1)
        controlla_periodo(p1, dati['reparto'], k, 'pages_reparto')
        pulito.append(p1.evaluate(SENZA_INCASSI))
    ok('pages_reparto: «Cruscotto del gruppo · Reparto», tutte le strutture, si leggono solo i file reparto-*; in nessuna '
       'scheda «incass» o «€»', testo_di(p1, '#titolo') == 'Cruscotto del gruppo · Reparto' and all(pulito)
       and nomi == [s['nome'] for s in dati['oggi']['strutture']]
       and sorted(visto.raw) == ['reparto-oggi.json', 'reparto-storico.json'],
       (testo_di(p1, '#titolo'), nomi, visto.raw, pulito))
    pulita(p1, visto, 'pages_reparto')

    # ------------------------------------------- i controlli d'avvio: ognuno ferma tutto prima di leggere i dati
    giusto, k, b64u = frammento('direzione'), cruscotto_busta.testo_chiave(CHIAVI['direzione']), cruscotto_busta._b64u
    for prova, dopo, finto, testo in (
            ('pages_senza_frammento', '', '', SENZA_CHIAVE),
            ('pages_frammento_storto, senza k', '#p=direzione.1', '', NON_APRE),
            ('pages_frammento_storto, k di 42 caratteri', '#p=direzione.1&k=' + b64u(bytes(range(31))), '', NON_APRE),
            ('pages_frammento_storto, k senza gli ultimi due caratteri', giusto[:-2], '', NON_APRE),
            ('pages_frammento_storto, k con «+»', giusto[:-1] + '+', '', NON_APRE),
            # l'ultimo carattere porta 4 bit e 2 zeri: «9» darebbe gli stessi byte di «8», ma non e' come si scrive
            ('pages_frammento_storto, k con l\'ultimo carattere non canonico', giusto[:-1] + '9', '', NON_APRE),
            ('pages_frammento_storto, p=prova.1', '#p=prova.1&k=' + k, '', NON_APRE),
            ('pages_frammento_storto, p=direzione.0', '#p=direzione.0&k=' + k, '', NON_APRE),
            ('pages_frammento_storto, un parametro in più', giusto + '&x=1', '', NON_APRE),
            ('pages_service_worker, una registrazione', giusto, """navigator.serviceWorker.getRegistrations = async () =>
                [{unregister: async () => { window.tolto = true; return true; }}];""", ESTRANEO),
            # si chiede di toglierlo e non si aspetta: se si blocca il testo si legge lo stesso, se non va nessun errore
            ('pages_service_worker, una registrazione che si blocca', giusto, """
                navigator.serviceWorker.getRegistrations = async () => [{unregister: () => {
                    window.tolto = true; return new Promise(() => {}); }}];""", ESTRANEO),
            ('pages_service_worker, una registrazione che non si toglie', giusto, """
                navigator.serviceWorker.getRegistrations = async () => [{unregister: async () => {
                    window.tolto = true; throw new Error('non si toglie'); }}];""", ESTRANEO),
            ('pages_service_worker, nessuna registrazione e un controller', giusto,
             "Object.defineProperty(navigator.serviceWorker, 'controller', {get: () => ({})});", ESTRANEO),
            ('pages_service_worker, getRegistrations() che rifiuta e un controller', giusto, """
                navigator.serviceWorker.getRegistrations = async () => { throw new Error('negato'); };
                Object.defineProperty(navigator.serviceWorker, 'controller', {get: () => ({})});""", ESTRANEO),
            ('pages_service_worker, una registrazione e il controller negato', giusto, """
                navigator.serviceWorker.getRegistrations = async () =>
                    [{unregister: async () => { window.tolto = true; return true; }}];
                Object.defineProperty(navigator.serviceWorker, 'controller',
                                      {get: () => { throw new Error('negato'); }});""", ESTRANEO),
            ('pages_non_https', giusto, "Object.defineProperty(window, 'isSecureContext', {get: () => false});",
             SOLO_HTTPS),
            ('pages_troppo_vecchio, senza crypto.subtle', giusto, 'delete Crypto.prototype.subtle;', TROPPO_VECCHIO),
            ('pages_troppo_vecchio, senza TextDecoder', giusto, 'delete window.TextDecoder;', TROPPO_VECCHIO),
            ('pages_troppo_vecchio, senza fetch', giusto, 'delete window.fetch;', TROPPO_VECCHIO),
            ('pages_troppo_vecchio, AES-GCM che non va', giusto,
             'SubtleCrypto.prototype.decrypt = async () => new ArrayBuffer(3);', TROPPO_VECCHIO),
            # manca una cosa che i controlli non guardano: mai una pagina bianca
            ('pages_troppo_vecchio, senza replaceChildren', giusto, 'delete Element.prototype.replaceChildren;',
             TROPPO_VECCHIO)):
        p1 = ctx.new_page()
        if finto:
            p1.add_init_script(finto)       # gira prima degli script della pagina
        visto = pages(p1, chiuse(dati, 'direzione'), dopo)
        letto = messaggio(p1)
        ok('%s: nella pagina solo «%s», e nessuna richiesta dei dati' % (prova, testo), letto == testo and not visto.raw,
           (letto[:200], visto.raw))
        if 'tolto' in finto:
            ok(prova + ': tolta (unregister)', p1.evaluate('window.tolto === true'))
        if 'replaceChildren' in finto:
            ok(prova + ': il perché resta nella console', ['replaceChildren' in e for e in visto.errori] == [True],
               visto.errori)
            visto.errori.clear()
        pulita(p1, visto, prova)
    p1 = ctx.new_page()
    visto = pages(p1, chiuse(dati, 'direzione'), giusto, dentro='https://esempio.invalid/')
    letto = messaggio(p1.frames[-1])
    ok('pages_iframe: dentro un\'altra pagina solo «%s», e nessuna richiesta dei dati' % IFRAME,
       p1.frames[-1].url.startswith(CRUSCOTTO) and letto == IFRAME and not visto.raw, (letto[:200], visto.raw))
    pulita(p1, visto, 'pages_iframe', ('esempio.invalid', urlsplit(CRUSCOTTO).hostname))

    # il pubblico su Pages lo dice solo il collegamento: finche' non l'ha letto la pagina non e' mai della Direzione
    p1 = ctx.new_page()
    visto = pages(p1, {}, '')
    messaggio(p1)
    p1.evaluate('() => CruscottoOnline.carica(true)')
    ok('pages_senza_frammento: ferma senza collegamento, la pagina non chiede i file della Direzione',
       sorted(visto.raw) == ['reparto-oggi.json', 'reparto-storico.json'], visto.raw)
    pulita(p1, visto, 'pages_senza_frammento, il pubblico')
    # un browser che non dice se c'e' un service worker (i dati dei siti bloccati): la pagina si apre lo stesso
    for prova, finto in (
            ('getRegistrations() che rifiuta',
             "navigator.serviceWorker.getRegistrations = async () => { throw new Error('negato'); };"),
            ('controller che non si legge', """Object.defineProperty(navigator.serviceWorker, 'controller',
                {get: () => { throw new Error('negato'); }});""")):
        p1 = ctx.new_page()
        p1.add_init_script(finto)
        visto = pages(p1, chiuse(dati, 'direzione'), giusto)
        aperta(p1)
        ok('pages_service_worker, %s: la pagina si apre lo stesso' % prova,
           p1.locator('#vista .riquadro').count() == len(dati['oggi']['strutture']), testo_di(p1, 'body')[:200])
        pulita(p1, visto, 'pages_service_worker, ' + prova)

    # un browser che non sa leggere cruscotto.js (qui JavaScript spento), o che si ferma a meta' (qui senza Intl), resta
    # a index.html: il testo, senza i pulsanti
    for prova, con_js in (('senza lo script', False), ('lo script si ferma a metà', True)):
        p1 = br.new_context(java_script_enabled=con_js).new_page()
        p1.add_init_script('delete window.Intl;')
        visto = pages(p1, {}, giusto)
        ok('pages_troppo_vecchio, %s: si legge «%s», e i pulsanti non si vedono' % (prova, TROPPO_VECCHIO),
           p1.locator('#troppo-vecchio').is_visible() and p1.locator('#troppo-vecchio').text_content() == TROPPO_VECCHIO
           and p1.locator('button:visible').count() == 0 and ['Intl' in e for e in visto.errori] == [True] * con_js,
           (p1.locator('button:visible').count(), visto.errori))
        visto.errori.clear()
        pulita(p1, visto, 'pages_troppo_vecchio, ' + prova)
    # un browser che va, invece, non deve vedere quel testo nemmeno per un attimo: puo' disegnare la pagina prima che
    # avvia() lo tolga, percio' conta com'e' appena nasce. La testata si vede da subito, come al passo 1
    p1 = ctx.new_page()
    p1.add_init_script("""window.nati = {};
        new MutationObserver(() => ['#troppo-vecchio', '.testata'].forEach(s => {
            const nato = document.querySelector(s);
            if (nato && !nati[s]) nati[s] = getComputedStyle(nato).display;
        })).observe(document, {childList: true, subtree: true});""")
    apri(p1)
    nati = [p1.evaluate('nati')]
    visto = pages(p1, chiuse(dati, 'direzione'), giusto)
    aperta(p1)
    nati.append(p1.evaluate('nati'))
    ok('pages_troppo_vecchio, un browser che va: nella pagina locale e su Pages quel testo nasce già nascosto, e la '
       'testata si vede da subito', nati == [{'#troppo-vecchio': 'none', '.testata': 'grid'}] * 2, nati)
    pulita(p1, visto, 'pages_troppo_vecchio, un browser che va')

    # --------------------------------------------- quello che una busta puo' dire a pagina intera, all'apertura o dopo
    p1 = ctx.new_page()
    visto = pages(p1, chiuse(dati, 'direzione', chiave=bytes(range(64, 96))), giusto)
    letto = messaggio(p1)
    ok('pages_chiave_sbagliata: buste chiuse con un\'altra chiave, nella pagina solo «%s»' % NON_APRE, letto == NON_APRE,
       letto[:200])
    pulita(p1, visto, 'pages_chiave_sbagliata')
    p1 = ctx.new_page()
    visto = pages(p1, chiuse(dati, 'direzione', 2), giusto)
    letto = messaggio(p1)
    ok('pages_sostituito: busta di generazione 2, collegamento 1: nella pagina solo «%s»' % SOSTITUITO,
       letto == SOSTITUITO, letto[:200])
    pulita(p1, visto, 'pages_sostituito')
    p1 = ctx.new_page()
    p1.clock.install()              # l'orologio della pagina lo manda avanti la prova
    mandate = chiuse(dati, 'direzione')
    visto = pages(p1, mandate, giusto)
    aperta(p1)
    prima = p1.locator('#vista .riquadro').count()
    mandate.update(chiuse(dati, 'direzione', 2))            # la chiave cambia mentre la pagina e' aperta
    p1.clock.run_for(121000)
    letto, n = messaggio(p1), len(visto.raw)
    p1.clock.run_for(241000)
    p1.wait_for_timeout(300)
    ok('pages_sostituito, a pagina aperta: alla lettura dopo solo «%s», e la pagina non legge più niente' % SOSTITUITO,
       prima == len(dati['oggi']['strutture']) and letto == SOSTITUITO and len(visto.raw) == n,
       (prima, letto[:200], visto.raw))
    pulita(p1, visto, 'pages_sostituito, a pagina aperta')

    # ------------------------------ quello che si legge al posto dei numeri di un file: la pagina resta e rilegge
    with mock.patch.object(cruscotto_busta, 'FORMATO', 'cruscotto-busta-aes/2'):
        nuove = chiuse(dati, 'direzione')
    for prova, mandate, generazione, testo in (
            ('pages_in_attesa', chiuse(dati, 'direzione'), 2, 'in attesa dei dati con la chiave nuova'),
            ('pages_formato_nuovo', nuove, 1, 'i dati sono in un formato più nuovo: aggiorna la pagina'),
            ('pages_nessun_dato', {}, 1, 'nessun dato ancora'),
            ('pages_rete', dict.fromkeys(nuove), 1, RETE)):
        p1 = ctx.new_page()
        p1.clock.install()
        visto = pages(p1, mandate, frammento('direzione', generazione))
        aperta(p1)
        letti = []
        for i in (0, 4):
            scheda(p1, i)
            letti.append(testo_di(p1, '#vista'))
        ok('%s: in Oggi e in Mese scorso, al posto dei numeri, «%s»' % (prova, testo), letti == [testo, testo]
           and testo_di(p1, '#titolo') == 'Cruscotto del gruppo · Direzione', letti)
        mandate.update(chiuse(dati, 'direzione', generazione))
        p1.clock.run_for(121000)
        aspetta(p1, '#vista .riquadro [data-stato]')
        aspetta(p1, '#aggiorna:enabled')
        visti = [p1.locator('#vista .riquadro').count()]
        scheda(p1, 0)
        visti.append(p1.locator('#vista .riquadro').count())
        ok(prova + ': arrivate le buste giuste, dopo 120 secondi i numeri, in Mese scorso e in Oggi',
           visti == [len(dati['direzione']['strutture']), len(dati['oggi']['strutture'])],
           (visti, testo_di(p1, '#vista')[:200]))
        pulita(p1, visto, prova)

    # --------------------------------------------- pages_busta_rotta: il file di Oggi rotto, lo storico buono
    buone = chiuse(dati, 'direzione')
    busta = json.loads(buone['direzione-oggi.json'])
    testa, sigillo = (base64.urlsafe_b64decode(busta[c] + '==') for c in ('intestazione', 'sigillo'))
    # dentro, un pacchetto buono: se il controllo non ci fosse, i numeri si vedrebbero
    oggi = json.dumps(dict(dati['oggi'], strutture=[dict(NORD, nome='Centro Nòrd')]), ensure_ascii=False)
    for detto, rotta in (
            ('tagliata a metà', buone['direzione-oggi.json'][:-9]),
            ('3.000.001 caratteri', json.dumps(busta).ljust(3000001)),      # gli spazi intorno in JSON sono permessi
            ('una chiave in più nella busta', dict(busta, altro=1)),
            ('sigillo con un byte in meno', dict(busta, sigillo=b64u(sigillo[:-1]))),
            ('sigillo senza testo', dict(busta, sigillo=b64u(sigillo[:28]))),
            ('intestazione con una chiave in più',
             dict(busta, intestazione=b64u(json.dumps(dict(json.loads(testa), altro=1)).encode()))),
            ('intestazione di 4097 byte', dict(busta, intestazione=b64u(testa.ljust(4097)))),
            ('intestazione non in UTF-8', dict(busta, intestazione=b64u(testa.replace(b'aes/1', b'aes/\xff')))),
            ('generazione che non è un numero', dict(busta, intestazione=b64u(testa.replace(b':1,', b':"1",')))),
            ('pubblico Reparto nel file della Direzione',
             cruscotto_busta.chiudi(dati['oggi'], CHIAVI['direzione'], 'reparto', 1)),
            ('lo storico al posto di oggi', buone['direzione-storico.json']),
            ('dice di essere lo storico, ma dentro è oggi', chiusa(oggi.encode(), 'storico')),
            # come in k: il carattere dopo l'ultimo da' gli stessi byte, ma non e' come si scrive
            ('base64url non canonico', dict(busta, sigillo=busta['sigillo'][:-1] + chr(ord(busta['sigillo'][-1]) + 1))),
            ('base64 normale, con + e /', dict(busta, sigillo=base64.b64encode(sigillo).decode().rstrip('='))),
            ('dentro non è UTF-8', chiusa(oggi.encode('latin-1'))),
            ('dentro 2.097.153 byte', chiusa(oggi.encode().rjust(2097153))),
            ('dentro non è JSON', chiusa(oggi.encode()[:-1]))):
        p1 = ctx.new_page()
        visto = pages(p1, dict(buone, **{'direzione-oggi.json': rotta if isinstance(rotta, str) else json.dumps(rotta)}),
                      giusto)
        aperta(p1)
        letto = testo_di(p1, '#vista')
        scheda(p1, 4)
        ok('pages_busta_rotta, %s: in Oggi solo «%s», e Mese scorso si vede lo stesso' % (detto, NON_VALIDI),
           letto == NON_VALIDI and p1.locator('#vista .riquadro').count() == len(dati['direzione']['strutture']),
           (letto[:200], testo_di(p1, '#vista')[:200]))
        pulita(p1, visto, 'pages_busta_rotta, ' + detto)

    # ------------------------------- pages_cambio_frammento: un altro collegamento incollato nella stessa scheda
    p1 = ctx.new_page()
    visto = pages(p1, dict(buone, **chiuse(dati, 'reparto')), giusto)
    visto.k.append(cruscotto_busta.testo_chiave(CHIAVI['reparto']))
    aperta(p1)
    titoli = [testo_di(p1, '#titolo')]
    for dopo, chi in ((frammento('reparto'), 'Reparto'), ('#p=reparto.1', None), (giusto, 'Direzione')):
        p1.evaluate('f => { location.hash = f; }', dopo)
        if chi:
            aspetta(p1, '#titolo:text("%s")' % chi)
            aperta(p1)
        titoli.append(testo_di(p1, '#titolo') if chi else messaggio(p1))
    ok('pages_cambio_frammento: da p=direzione.1 a p=reparto.1 la pagina si ricarica e mostra il Reparto; con un '
       'collegamento incompleto si ferma, e con quello giusto riparte',
       titoli == ['Cruscotto del gruppo · Direzione', 'Cruscotto del gruppo · Reparto', NON_APRE,
                  'Cruscotto del gruppo · Direzione']
       and p1.locator('#vista .riquadro').count() == len(dati['oggi']['strutture']), titoli)
    pulita(p1, visto, 'pages_cambio_frammento')

    ok('nessun errore JavaScript e nessuna violazione della CSP', not err, err[:3])
    br.close()

print('%d prove nel browser, %d superate' % (len(esiti), sum(esiti)))
sys.exit(0 if all(esiti) else 1)
