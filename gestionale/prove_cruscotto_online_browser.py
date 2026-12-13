# -*- coding: utf-8 -*-
"""Prove nel browser del cruscotto online, vista «Oggi», su un gestionale gia' avviato con i dati di prova
(strumenti/demo.py, con TZ=Europe/Rome):
    python prove_cruscotto_online_browser.py http://127.0.0.1:5811
- oggi_come_i_dati: aperta /cruscotto-online/, ogni struttura di dati/oggi.json (come l'ha letto la pagina) ha il suo
  riquadro con il nome, l'ora dei dati e gli stessi numeri, e la fascia «Gruppo» le somme; la pagina legge solo
  oggi.json e lo storico del suo pubblico (Direzione, o Reparto con ?pubblico=reparto); con un pacchetto inventato le
  somme, «da confermare» nella fascia solo con lo stesso giorno, i filtri, «Aggiorna» e la rilettura ogni 120 secondi;
- nome_con_html: un nome con dentro HTML si legge come testo: nessuna immagine, nessun dialogo;
- pacchetto_cattivo: una struttura con gli stati che non sommano ha il riquadro rosso «dati non validi» e la fascia
  «Gruppo (senza Centro Sud: dati non validi)»; un pacchetto rovinato non mostra nessun numero; poi «nessun dato di
  oggi» e l'errore di rete;
- vettori_js: CruscottoOnline.controlla da' lo stesso verdetto di controlla_pacchetto su ogni vettore;
- stili: i quattro pulsanti cambiano data-stile su <html>, e ricaricando resta l'ultimo; lo scuro del dispositivo;
- telefono: a 390 px niente scorrimento laterale, i riquadri uno sotto l'altro;
- nessun errore JavaScript e nessuna violazione della CSP (il browser le scrive nella console).
Il browser ha l'ora di un fuso lontano: la pagina deve ragionare in ora italiana lo stesso. Non cambia i dati di prova."""
import json
import os
import sys
from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo

from playwright.sync_api import sync_playwright

B = (sys.argv[1] if len(sys.argv) > 1 else 'http://127.0.0.1:5000').rstrip('/')
PAGINA = B + '/cruscotto-online/'
VETTORI = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'strumenti', 'cruscotto_vettori.json')
GIORNI = ['lunedì', 'martedì', 'mercoledì', 'giovedì', 'venerdì', 'sabato', 'domenica']
STATI = ('totale', 'fatti', 'non_presentati', 'disdetti', 'da_segnare', 'da_fare')
try:
    OGGI = datetime.now(ZoneInfo('Europe/Rome')).date()
except Exception:   # su Windows senza il pacchetto tzdata il fuso di Roma manca: vale la data del PC, in ora italiana
    OGGI = date.today()
esiti = []

# i riquadri (o la fascia) come li legge una persona: titolo, ora dei dati, numeri per stato, da confermare, mezze
LEGGI = """sel => [...document.querySelectorAll(sel)].map(r => {
    const testo = q => { const x = r.querySelector(q); return x ? x.textContent : null; };
    return {titolo: testo('h2'), classi: r.className, testo: r.textContent, ora: testo('.ora'),
            confermare: testo('.da-confermare'), mezze: testo('.mezze'),
            numeri: Object.fromEntries([...r.querySelectorAll('[data-stato]')].map(
                x => [x.dataset.stato, x.querySelector('.numero').textContent]))};
})"""


def ok(n, c, d=''):
    esiti.append(bool(c))
    print(('OK ' if c else 'KO ') + n, '' if c else d)


def giorno(testo):
    """«venerdì 11/12» da «2026-12-11»."""
    d = datetime.strptime(testo, '%Y-%m-%d')
    return '%s %d/%d' % (GIORNI[d.weekday()], d.day, d.month)


def da_confermare(data, numero):
    return 'da confermare %s: %d' % (giorno(data), numero) if data else 'da confermare: nessun appuntamento nei prossimi giorni'


def struttura(nome, stati, confermare, mezze, quando=OGGI):
    """Una struttura inventata del pacchetto «oggi». stati: fatti, non presentati, disdetti, da segnare, da fare;
    confermare: (giorno, numero); mezze: (senza medico, tutte)."""
    return {'nome': nome, 'giorno': quando.isoformat(),
            'appuntamenti': dict(zip(STATI, (sum(stati),) + tuple(stati))),
            'da_confermare': {'giorno': confermare[0] and confermare[0].isoformat(), 'numero': confermare[1]},
            'mezze_prossime': {'totale': mezze[1], 'libere': mezze[0]}}


def pacchetto(*strutture):
    return {'formato': 1, 'tipo': 'oggi', 'creato': OGGI.isoformat() + 'T10:30', 'strutture': list(strutture)}


def numeri(st):
    return {k: str(st['appuntamenti'][k]) for k in STATI}


def servi(pg, dati):
    """Da qui in avanti la pagina legge questo pacchetto «oggi» (o questo testo) al posto di quello del programma."""
    pg.unroute('**/dati/oggi.json')
    corpo = dati if isinstance(dati, str) else json.dumps(dati)
    pg.route('**/dati/oggi.json', lambda r: r.fulfill(status=200, content_type='application/json', body=corpo))


def apri(pg, indirizzo=PAGINA):
    pg.goto(indirizzo)
    pg.wait_for_selector('#vista[aria-busy="false"]')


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
    pg.wait_for_selector('#vista[aria-busy="false"]')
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
    pg.wait_for_selector('#vista[aria-busy="false"]')
    ok('«Aggiorna» rilegge oggi e lo storico e rifà la vista, senza riquadri in più',
       sorted(letti[prima:]) == ['oggi.json', 'storico-direzione.json']
       and pg.locator('#vista .riquadro').count() == len(strutture) and pg.locator('#vista .fascia').count() == 1,
       (letti[prima:], pg.locator('#vista .riquadro').count()))
    letti.clear()
    apri(pg, PAGINA + '?pubblico=reparto')
    ok('con ?pubblico=reparto: «Cruscotto del gruppo · Reparto» e lo storico del Reparto',
       pg.text_content('#titolo') == 'Cruscotto del gruppo · Reparto'
       and sorted(set(letti)) == ['oggi.json', 'storico-reparto.json'], (pg.text_content('#titolo'), letti))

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
    pg.wait_for_selector('#vista[aria-busy="false"]')
    fascia = (pg.evaluate(LEGGI, '#vista .fascia') or [{'numeri': {}}])[0]
    ok('errore di rete a pagina aperta: l\'avviso, e restano i numeri dell\'ultima lettura',
       fascia['numeri'].get('totale') == '32', pg.text_content('#vista'))
    err[prima:] = [e for e in err[prima:] if 'Failed to load resource' not in e]     # le richieste fallite: volute
    pg.unroute('**/dati/oggi.json')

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
    pg.set_viewport_size({'width': 1366, 'height': 820})
    pg.unroute('**/dati/oggi.json')

    # ---------------------------------------------- ogni 120 secondi si rilegge oggi.json, lo storico no
    # con il fuso opposto (UTC-11): fra i due, a ogni ora del giorno uno ha la data diversa da quella italiana
    ctx2 = br.new_context(viewport={'width': 1366, 'height': 820}, locale='it-IT', timezone_id='Pacific/Pago_Pago')
    pg2 = ctx2.new_page()
    letti2 = []
    segui(pg2, err, letti2)
    pg2.clock.install()             # l'orologio della pagina lo manda avanti la prova
    apri(pg2)
    ok('in un fuso indietro di 12 ore i dati di oggi sono ancora di oggi',
       pg2.locator('#vista .riquadro').count() == len(strutture) and pg2.locator('#vista .senza-dati').count() == 0,
       pg2.text_content('#vista'))
    prima = len(letti2)
    with pg2.expect_request('**/dati/oggi.json'):
        pg2.clock.run_for(121000)
    pg2.wait_for_selector('#vista[aria-busy="false"]')
    ok('ogni 120 secondi la pagina rilegge oggi.json (lo storico no) e rifà la vista senza crescere',
       letti2[prima:] == ['oggi.json'] and pg2.locator('#vista .riquadro').count() == len(strutture),
       (letti2[prima:], pg2.locator('#vista .riquadro').count()))
    ok('nessun errore JavaScript e nessuna violazione della CSP', not err, err[:3])
    br.close()

print('%d prove nel browser, %d superate' % (len(esiti), sum(esiti)))
sys.exit(0 if all(esiti) else 1)
