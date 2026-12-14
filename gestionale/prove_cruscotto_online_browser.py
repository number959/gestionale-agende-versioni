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
- nessun errore JavaScript e nessuna violazione della CSP (il browser le scrive nella console).
Il browser ha l'ora di un fuso lontano: la pagina deve ragionare in ora italiana lo stesso. Non cambia i dati di prova."""
import json
import os
import re
import sys
from datetime import date, datetime, time, timedelta
from zoneinfo import ZoneInfo

from playwright.sync_api import sync_playwright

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
            periodi[k] = dict(da=da, a=a, appuntamenti=app, stanze=[dict(nome='Stanza 1', appuntamenti=app, **occupazione)],
                              interventi=dict(zip(STATI, (sum(interventi),) + interventi)), incassi_metodo=metodi,
                              **occupazione)
        uscita.append({'nome': nome, 'giorni': giorni, 'periodi': periodi})
    if pubblico == 'reparto':
        for st in uscita:
            for g in st['giorni']:
                del g['incassi']
            for x in st['periodi'].values():
                del x['incassi_metodo']
    # una copia vera: le stanze non dividono i numeri col periodo
    return json.loads(json.dumps({'formato': 1, 'tipo': 'storico', 'pubblico': pubblico, 'creato': creato,
                                  'prossimo': prossimo, 'strutture': uscita}))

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
    ok('nessun errore JavaScript e nessuna violazione della CSP', not err, err[:3])
    br.close()

print('%d prove nel browser, %d superate' % (len(esiti), sum(esiti)))
sys.exit(0 if all(esiti) else 1)
