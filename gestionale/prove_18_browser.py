"""Prove nel browser della 1.8 (turni del personale), su un gestionale gia'
avviato con i dati di prova (strumenti/demo.py):
    python prove_18_browser.py http://127.0.0.1:5001
- griglia del mese: clic e scelta del turno, codice scritto da tastiera (anche
  quelli che potrebbero continuare, M e MA, e due di seguito senza aspettare,
  M e P: dalla 1.12.1), frecce, Canc, Ctrl+Z e Ctrl+Y,
  piu' celle con Maiusc+frecce e trascinando, orario scritto a mano, errori e
  avvisi (sovrapposizioni, riposi brevi), totali e copertura ridisegnati;
- dalla 1.13: a 1366×657 il mese intero senza scorrere di lato, e le righe
  dei giorni e delle ore ferme in alto;
- la scelta del turno: dove si apre (dentro lo schermo, mai sopra la cella,
  mai coperta), solo tastiera, Esc, clic fuori;
- settimana: copia della settimana prima; schema a rotazione con anteprima;
- giorno a ore: scelta sulla riga, «Turno a...», Annulla dopo il ricaricare;
- tipi di turno e scheda di una persona; Oggi; schermo stretto; movimento
  ridotto; nessun errore JavaScript;
- dal 21/11/2026: una persona con l'apostrofo nel nome (D'Esempio Anna),
  «Elimina» fa la domanda, «Annulla» la lascia, «OK» la toglie;
- dalla 1.11: Ctrl+Z mentre si scrive un codice lo lascia perdere, e mentre
  una modifica si sta ancora salvando (programma lento) annulla quella, nella
  griglia e nella vista del giorno; con il filtro per area il codice scritto
  compare e il turno nascosto di un'altra area resta.
La cornice (la tendina «Strumenti», i messaggi, le domande del browser) si
cerca per ruolo e nome con gli aiuti di aiuti_browser.py, come un lettore di
schermo (tappa 1 della base); ogni domanda passa da rispondi(), e una domanda
che nessuno aspettava fa cadere la prova.
Cambia i turni di un mese lontano scelto a caso (si puo' rifare sullo stesso
gestionale): usarla su un gestionale di prova, mai su quello vero."""
import os
import random
import re
import sys
from datetime import date, datetime, time, timedelta

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import calendario  # noqa: E402
from aiuti_browser import (TESTO_DEL_MESSAGGIO, apri_comandi, azione_del_messaggio, messaggi, messaggi_scritti,  # noqa: E402
                           nome_voce, prepara_domande, rispondi, togli_i_messaggi, zona_messaggi)
from playwright.sync_api import Error as ErrorePlaywright, sync_playwright

from aiuti_browser import indirizzo_di_prova  # noqa: E402
B = indirizzo_di_prova(sys.argv)   # mai la porta 5000, quella del programma vero
esiti = []
OGGI = date.today()
# un mese lontano, ogni volta diverso: le celle partono vuote (PROVE_MESE=AAAA-MM per sceglierlo)
MESE = OGGI.replace(day=1)
for _ in range(random.Random().randint(3, 30)):
    MESE = (MESE + timedelta(days=32)).replace(day=1)
if os.environ.get('PROVE_MESE'):
    MESE = date.fromisoformat(os.environ['PROVE_MESE'] + '-01')
AAAAMM = MESE.strftime('%Y-%m')
# il riposo fra il pomeriggio del 24 (fino alle 21) e la mattina del 25 (dalle 7): 10 ore, ma nella
# notte del cambio dell'ora sono 9 (marzo) o 11 (ottobre), e con 11 non c'e' nessun avviso (1.12.1)
ORE_RIPOSO = calendario.minuti_veri(datetime.combine(MESE.replace(day=24), time(21)),
                                    datetime.combine(MESE.replace(day=25), time(7))) // 60


def ok(n, c, d=''):
    esiti.append(bool(c))
    print(('OK ' if c else 'KO ') + n, '' if c else d)


def lunedi_dopo(g):
    return g + timedelta(days=(7 - g.weekday()) % 7)


with sync_playwright() as p:
    br = p.chromium.launch(executable_path=os.environ.get('CHROMIUM') or None)
    ctx = br.new_context(viewport={'width': 1366, 'height': 768}, locale='it-IT')
    ctx.add_init_script("try { localStorage.setItem('guida-benvenuto','2'); localStorage.setItem('guida-viste', '{\"*\":1}'); } catch (e) {}")
    pg = ctx.new_page()
    domande = prepara_domande(pg)            # subito: ogni domanda del browser passa da qui
    err = []
    pg.on('pageerror', lambda e: err.append(str(e)))
    pg.on('console', lambda m: err.append(m.text) if m.type == 'error' else None)

    def quieta():
        pg.wait_for_function("() => !document.querySelector('.in-attesa')", timeout=8000)

    def riga(cognome):
        return pg.locator('#griglia-turni tr.riga-persona', has=pg.locator('th.nome-col a', has_text=cognome)).first

    def cella(cognome, giorno):
        return riga(cognome).locator('td.cella').nth(giorno - 1)

    def codici(c):
        return [x.strip().replace('\n', ' ') for x in c.locator('.turno b').all_inner_texts()]

    # gli avvisi in basso: dalla tappa 3 i messaggi in basso di tutto il programma (aiuti_browser, avvisa di
    # static/avvisi.js), con il loro livello; «Annulla» e «Rifai» sono il bottone dell'azione del messaggio
    def avviso(livello='ok'):
        loc = messaggi_scritti(pg, livello)
        if not loc.count():
            return ''
        m = loc.last                     # il testo e il suo bottone («Annulla», «Rifai»), come prima
        return ' '.join([m.evaluate(TESTO_DEL_MESSAGGIO)] + [b for b in m.get_by_role('button').all_inner_texts() if b.strip()])

    def chiudi_avvisi():
        togli_i_messaggi(pg)

    pop = pg.locator('#scelta-turno')

    # ------------------------------------------------ il mese: clic e scelta
    pg.goto(B + '/personale/turni/mese/' + AAAAMM)
    ok('la griglia del mese si apre (%s)' % AAAAMM, pg.locator('#griglia-turni td.cella').count() > 100)
    nomi = pg.locator('#griglia-turni tbody[data-ruolo="INFERMIERE"] tr.riga-persona th.nome-col a').all_inner_texts()
    A1 = nomi[0].split()[0]
    A2 = nomi[1].split()[0]
    c = cella(A1, 5)
    c.click()
    ok('un clic apre la scelta del turno', pop.is_visible())
    rp, rc = pop.bounding_box(), c.bounding_box()
    dentro = rp['x'] >= 0 and rp['y'] >= 0 and rp['x'] + rp['width'] <= 1366 and rp['y'] + rp['height'] <= 768
    sopra = not (rp['x'] < rc['x'] + rc['width'] and rc['x'] < rp['x'] + rp['width'] and
                 rp['y'] < rc['y'] + rc['height'] and rc['y'] < rp['y'] + rp['height'])
    ok('la scelta sta nello schermo e non copre la cella', dentro and sopra, (rp, rc))
    coperta = pg.evaluate("""() => { const r = document.getElementById('scelta-turno').getBoundingClientRect();
      const punti = [[r.left + 20, r.top + 20], [r.left + r.width / 2, r.top + r.height / 2], [r.right - 20, r.bottom - 20]];
      return punti.filter(([x, y]) => !document.getElementById('scelta-turno').contains(document.elementFromPoint(x, y))).length; }""")
    ok('la scelta non e\' coperta da niente (barra, notifiche)', coperta == 0, coperta)
    ok('titolo della scelta: persona e giorno', A1 in pg.inner_text('#scelta-titolo') and
       str(5) in pg.inner_text('#scelta-sotto'), pg.inner_text('#scelta-sotto'))
    ok('«Togli» spento su una cella vuota', pg.locator('#scelta-togli').is_disabled())
    ore_prima = riga(A1).locator('td.tot[data-tot="ore"] b').inner_text()
    pop.locator('.scelta-tipo[data-codice="M"]').click()
    quieta()
    ok('scelto M: nella cella c\'e\' M e la scelta si chiude', codici(c) == ['M'] and not pop.is_visible(), codici(c))
    ok('avviso con «Annulla»', 'Mattina a ' + A1 in avviso() and azione_del_messaggio(pg, 'Annulla').count() > 0,
       avviso())
    ok('totali della riga ridisegnati', riga(A1).locator('td.tot[data-tot="ore"] b').inner_text() == '7', ore_prima)
    cop = pg.locator('#griglia-turni tbody[data-ruolo="INFERMIERE"] tr.copertura td.cop').nth(4)
    ok('copertura del giorno ridisegnata', 'M1' in cop.inner_text(), cop.inner_text())

    # ------------------------------------------------ tastiera
    url = pg.url
    c.focus()
    pg.keyboard.press('ArrowRight')
    pg.keyboard.press('n')
    quieta()
    ok('frecce e codice: N il 6, e il fuoco passa al 7', codici(cella(A1, 6)) == ['N'] and
       pg.evaluate("document.activeElement.getAttribute('data-k')") == cella(A1, 7).get_attribute('data-k'))
    ok('le frecce nella griglia non cambiano mese', pg.url == url)
    pg.keyboard.press('m')
    pg.wait_for_timeout(250)
    scritto = pg.evaluate("(document.querySelector('[data-scrivendo]') || {getAttribute: () => ''}).getAttribute('data-scrivendo')")
    pg.keyboard.press('Enter')
    quieta()
    ok('M (che potrebbe diventare MA) aspetta e si vede; Invio lo conferma', scritto == 'M' and codici(cella(A1, 7)) == ['M'],
       (scritto, codici(cella(A1, 7))))
    pg.keyboard.type('ma', delay=50)
    pg.wait_for_timeout(200)
    quieta()
    ok('MA scritto di seguito', codici(cella(A1, 8)) == ['MA'], codici(cella(A1, 8)))
    # 1.12.1: due codici scritti di seguito senza aspettare («M» e subito «P»): M sul 9, P sul 10
    pg.keyboard.type('mp', delay=50)
    pg.keyboard.press('Enter')
    quieta()
    ok('M e subito P: due codici, un giorno ciascuno', (codici(cella(A1, 9)), codici(cella(A1, 10))) == (['M'], ['P']),
       (codici(cella(A1, 9)), codici(cella(A1, 10))))
    pg.keyboard.press('ArrowLeft')
    pg.keyboard.press('ArrowLeft')
    chiudi_avvisi()
    pg.keyboard.press('x')
    pg.wait_for_timeout(150)
    ok('un codice che non c\'e\' si dice', 'Nessun turno ha il codice «X»' in avviso('errore'), avviso('errore'))
    pg.keyboard.press('ArrowLeft')
    pg.keyboard.press('Delete')
    quieta()
    tolto = codici(cella(A1, 8))
    pg.keyboard.press('Control+z')
    pg.wait_for_timeout(200)
    quieta()
    rimesso = codici(cella(A1, 8))
    pg.keyboard.press('Control+y')
    pg.wait_for_timeout(200)
    quieta()
    ok('Canc toglie, Ctrl+Z rimette, Ctrl+Y rifa\'', (tolto, rimesso, codici(cella(A1, 8))) == ([], ['MA'], []),
       (tolto, rimesso, codici(cella(A1, 8))))
    pg.keyboard.press('Control+z')
    pg.wait_for_timeout(200)
    quieta()

    # ------------------------------------------------ il codice sbagliato non copre la cella che si sta scrivendo
    # (revisione della tappa 3) a 1366×657, come in clinica: il messaggio rosso resta finché si chiude, uno solo anche
    # dopo due tasti sbagliati; il riquadro che scorre finisce sopra i messaggi in basso (veste.css, --v-spazio-messaggi)
    # e, andando giù con le frecce, la cella con il fuoco non ci finisce sotto (lo tengono il riquadro più corto e lo
    # scroll-padding della pagina, ognuno da solo). Gemelli: con il riquadro alto come prima il suo fondo sta sotto i
    # messaggi; e senza nessuna delle due la cella con il fuoco finisce sotto
    COPERTA = """() => { const c = document.activeElement; if (!c || !c.matches('td.cella')) { return 'niente fuoco su una cella'; }
      const r = c.getBoundingClientRect(); const t = document.elementFromPoint(r.left + r.width / 2, r.top + r.height / 2);
      return t && c.contains(t) ? null : c.getAttribute('data-k') + ' sotto ' + (t ? (t.closest('[data-cornice]') || t).getAttribute('data-cornice') || t.tagName : 'niente'); }"""
    IN_FONDO = """() => { const box = document.querySelector('.scorri-turni').getBoundingClientRect();
      const celle = [...document.querySelectorAll('#griglia-turni tr.riga-persona td.cella:nth-of-type(11)')]
        .filter(c => c.getBoundingClientRect().bottom <= box.bottom - 2);
      return celle.length ? celle[celle.length - 1].getAttribute('data-k') : null; }"""
    FONDO_SOPRA = """() => { const box = document.querySelector('.scorri-turni').getBoundingClientRect();
      const m = [...document.querySelectorAll('[data-cornice="messaggi"] > [data-livello]')].filter(x => x.getBoundingClientRect().width > 4);
      return m.length ? box.bottom <= Math.min(...m.map(x => x.getBoundingClientRect().top)) + 1 : null; }"""
    RIQUADRO_DI_PRIMA = '.v-cornice .scorri-turni { max-height: calc(100vh - 320px) !important; }'

    def giu_con_le_frecce(stile=None):
        pg.goto(B + '/personale/turni/mese/' + AAAAMM)
        if stile:
            pg.add_style_tag(content=stile)
        pg.wait_for_timeout(700)         # la pagina ha finito di entrare: su una cella che si muove il clic riprova e la pagina scorre
        k = pg.evaluate(IN_FONDO)
        pg.locator('#griglia-turni td.cella[data-k="%s"]' % k).click()
        pg.keyboard.press('Escape')
        pg.keyboard.press('x')
        pg.wait_for_timeout(150)
        pg.keyboard.press('q')
        pg.wait_for_timeout(250)
        uno = [t for t in [x.evaluate(TESTO_DEL_MESSAGGIO) for x in messaggi_scritti(pg, 'errore').all()] if t.startswith('Nessun turno')]
        sopra = pg.evaluate(FONDO_SOPRA)
        coperte = []
        for _ in range(4):
            pg.keyboard.press('ArrowDown')
            pg.wait_for_timeout(120)
            coperte.append(pg.evaluate(COPERTA))
        return uno, sopra, [c for c in coperte if c]
    pg.set_viewport_size({'width': 1366, 'height': 657})
    uno, sopra, coperte = giu_con_le_frecce()
    ok('due tasti sbagliati: un messaggio rosso solo, l\'ultimo («Q»)', uno == ['Nessun turno ha il codice «Q»: i codici sono '
       'nella legenda sopra la griglia.'], uno)
    ok('con il messaggio rosso sullo schermo il riquadro dei Turni finisce sopra di lui', sopra is True, sopra)
    ok('… e andando giù con le frecce la cella con il fuoco non è mai sotto i messaggi', not coperte, coperte)
    _, sopra, _ = giu_con_le_frecce(RIQUADRO_DI_PRIMA)
    ok('gemello: con il riquadro alto come prima il suo fondo sta sotto i messaggi', sopra is False, sopra)
    _, _, coperte = giu_con_le_frecce(RIQUADRO_DI_PRIMA + ' html { scroll-padding-bottom: 0 !important; }')
    ok('gemello: con il riquadro di prima e senza lo scroll-padding la cella con il fuoco finisce sotto i messaggi',
       coperte, coperte)

    # ------------------------------------------------ la scelta con «Altro» aperto, a 1366×657 (verifica finale della
    # tappa 3) Con «Altro» aperto la scelta è più alta della finestra e scorre dentro di sé. Prima restava dov'era, con il
    # fondo («Metti l'orario») sotto il bordo della finestra; e quando scorreva dentro di sé si rimetteva a posto, anche
    # di lato: il bottone premuto in fondo prende il fuoco, la scelta scorre per mostrarlo, salta, e il clic finiva sulla
    # pagina (questa raccolta cadeva una volta ogni tanto su «orario a metà»). Ora si rimette dentro la finestra quando
    # cambia altezza e resta ferma quando scorre lei. Gemello: la griglia che scorre di lato la sposta ancora con la sua
    # cella. Non salva niente (l'orario è a metà)
    POSTO = """() => { const r = document.getElementById('scelta-turno').getBoundingClientRect();
      return [Math.round(r.left), Math.round(r.top), Math.round(r.bottom)]; }"""
    pg.goto(B + '/personale/turni/mese/' + AAAAMM)
    pg.locator('#griglia-turni td.cella[data-k="%s"]' % pg.evaluate(IN_FONDO)).click()
    pop.wait_for(state='visible', timeout=3000)
    pg.locator('#scelta-altro summary').click()
    pg.wait_for_timeout(300)
    aperta = pg.evaluate(POSTO)
    scorre = pg.evaluate("() => { const p = document.getElementById('scelta-turno'); return p.scrollHeight > p.clientHeight; }")
    ok('«Altro» aperto a 1366×657: la scelta scorre dentro di sé e sta tutta nella finestra',
       scorre and aperta[1] >= 0 and aperta[2] <= 657, (scorre, aperta))
    pg.evaluate("() => { const p = document.getElementById('scelta-turno'); p.scrollTop = p.scrollHeight; }")
    pg.wait_for_timeout(300)
    giu = pg.evaluate(POSTO)
    pg.fill('#scelta-inizio', '07:00')
    pg.click('#scelta-metti-orario')
    dopo = pg.evaluate(POSTO)
    ok('… scorrendo dentro di sé resta ferma, e «Metti l\'orario» in fondo si preme (l\'orario a metà: lo dice)',
       giu == aperta and dopo == aperta and pop.is_visible() and 'Scrivere sia' in pg.inner_text('#scelta-errore'),
       (aperta, giu, dopo, pg.inner_text('#scelta-errore')))
    # a 1366 il mese intero sta nella finestra (1.13): per farla scorrere di lato ci vuole una finestra più stretta
    pg.keyboard.press('Escape')
    pg.set_viewport_size({'width': 1200, 'height': 657})
    pg.goto(B + '/personale/turni/mese/' + AAAAMM)
    pg.wait_for_timeout(700)
    pg.locator('#griglia-turni td.cella[data-k="%s"]' % pg.evaluate(IN_FONDO)).click()
    pop.wait_for(state='visible', timeout=3000)
    pg.locator('#scelta-altro summary').click()
    pg.wait_for_timeout(300)
    aperta = pg.evaluate(POSTO)
    pg.evaluate("""() => { const b = document.querySelector('.scorri-turni');
      b.scrollLeft += (b.scrollLeft + b.clientWidth < b.scrollWidth - 60) ? 60 : -60; }""")
    pg.wait_for_timeout(300)
    di_lato = pg.evaluate(POSTO)
    ok('gemello: la griglia che scorre di lato sposta la scelta con la sua cella', di_lato[0] != aperta[0], (aperta, di_lato))
    pg.keyboard.press('Escape')
    pg.set_viewport_size({'width': 1366, 'height': 768})
    pg.goto(B + '/personale/turni/mese/' + AAAAMM)

    # ------------------------------------------------ dalla 1.13 a 1366×657: il mese intero, le righe ferme in alto
    # un mese di 31 giorni si vede tutto, con i totali, senza scorrere di lato (prima dal 30 in poi restava fuori);
    # scorrendo la pagina restano in alto la riga dei giorni e, nella vista del giorno, la scala delle ore (prima se ne
    # andava). Gemelli: con i giorni da 32 px la griglia scorre; con il telaio che scorre lui le due righe se ne vanno
    pg.set_viewport_size({'width': 1366, 'height': 657})
    DI_LATO = "() => { const b = document.querySelector('.scorri-turni'); return b.scrollWidth - b.clientWidth; }"
    IN_ALTO = """sel => { window.scrollTo(0, 700); const y = Math.round(document.querySelector(sel).getBoundingClientRect().top);
      return window.scrollY > 100 ? y : 'la pagina non scorre'; }"""
    for indirizzo, sel, telaio, che in (('mese/%d-01' % MESE.year, '#griglia-turni thead th', '.telaio-turni', 'la riga dei giorni'),
                                        ('giorno/%s' % OGGI, '.scala-ore', '.telaio-giorno', 'la scala delle ore')):
        pg.goto(B + '/personale/turni/' + indirizzo)
        pg.wait_for_timeout(700)
        if sel.startswith('#'):
            ok('un mese di 31 giorni ci sta tutto, con i totali', pg.evaluate(DI_LATO) == 0, pg.evaluate(DI_LATO))
        y = pg.evaluate(IN_ALTO, sel)
        ok('scorrendo la pagina %s resta ferma in alto' % che, y == 0, y)
        pg.add_style_tag(content=telaio + ' { overflow-x: auto !important; }')
        y = pg.evaluate(IN_ALTO, sel)
        ok('gemello: con il telaio che scorre %s se ne va' % che, isinstance(y, int) and y < -100, y)
        if sel.startswith('#'):
            pg.add_style_tag(content='table.turni-mese col.col-giorno { width: 32px !important; }')
            largo = pg.evaluate("""() => Math.round(document.querySelector('#griglia-turni').getBoundingClientRect().right -
              document.querySelector('.scorri-turni').getBoundingClientRect().right)""")
            ok('gemello: con i giorni da 32 px la griglia esce dal riquadro', largo > 50, largo)
    pg.set_viewport_size({'width': 1366, 'height': 768})
    pg.goto(B + '/personale/turni/mese/' + AAAAMM)

    # ------------------------------------------------ piu' celle
    cella(A1, 12).click()
    pg.keyboard.press('Escape')
    ok('Esc chiude la scelta', not pop.is_visible())
    pg.keyboard.press('Shift+ArrowRight')
    pg.keyboard.press('Shift+ArrowRight')
    pg.keyboard.press('Shift+ArrowDown')
    scelte = pg.locator('#griglia-turni td.cella.scelta').count()
    pg.keyboard.press('r')
    pg.keyboard.press('Enter')
    quieta()
    tutte = [codici(cella(x, d)) for x in (A1, A2) for d in (12, 13, 14)]
    ok('Maiusc+frecce: sei celle, R in tutte', scelte == 6 and all(t == ['R'] for t in tutte), (scelte, tutte))
    a, z = cella(A1, 16).bounding_box(), cella(A2, 18).bounding_box()
    pg.mouse.move(a['x'] + 6, a['y'] + 6)
    pg.mouse.down()
    pg.mouse.move(z['x'] + 8, z['y'] + 8, steps=8)
    pg.mouse.up()
    ok('trascinando: sei celle e la scelta per tutte', pg.locator('#griglia-turni td.cella.scelta').count() == 6 and
       pop.is_visible() and pg.inner_text('#scelta-titolo') == '6 celle', pg.inner_text('#scelta-titolo'))
    pg.locator('#scelta-altro summary').click()
    pg.fill('#scelta-inizio', '08:00')
    pg.fill('#scelta-fine', '12:30')
    pg.click('#scelta-metti-orario')
    quieta()
    ok('orario scritto a mano, su due righe nella cella stretta', codici(cella(A1, 16)) == ['8 12:30'] and
       'Orario scritto a mano 8–12:30' in (cella(A2, 18).get_attribute('title') or ''), codici(cella(A1, 16)))
    cella(A1, 20).click()
    pg.locator('#scelta-altro summary').click()
    pg.fill('#scelta-inizio', '07:00')
    pg.fill('#scelta-fine', '')
    pg.click('#scelta-metti-orario')
    ok('orario a meta\': la scelta lo dice e resta aperta', pop.is_visible() and
       'Scrivere sia' in pg.inner_text('#scelta-errore'), pg.inner_text('#scelta-errore'))
    pg.fill('#scelta-inizio', '')
    pop.locator('.scelta-tipo[data-codice="N"]').click()
    quieta()
    chiudi_avvisi()
    cella(A1, 21).click()
    pg.locator('#scelta-altro summary').click()
    pg.fill('#scelta-inizio', '06:00')
    pg.fill('#scelta-fine', '13:00')
    pg.click('#scelta-metti-orario')
    quieta()
    pg.wait_for_timeout(150)
    ok('turno sopra la notte di ieri: rifiutato, con il motivo', codici(cella(A1, 21)) == [] and
       '«Notte»' in avviso('errore'), avviso('errore'))
    cella(A1, 24).click()
    pop.locator('.scelta-tipo[data-codice="P"]').click()
    quieta()
    pg.keyboard.press('ArrowRight')
    pg.keyboard.press('m')
    pg.keyboard.press('Enter')
    quieta()
    pg.wait_for_timeout(150)
    if ORE_RIPOSO < 11:
        ok('poco riposo (pomeriggio e poi mattina, %d ore): avviso e segno nella cella' % ORE_RIPOSO,
           'solo %d ore di riposo' % ORE_RIPOSO in avviso('avviso') and cella(A1, 25).locator('.segno-riposo').count() == 1,
           avviso('avviso'))
    else:
        ok("la notte del cambio dell'ora di ottobre: 11 ore vere di riposo, nessun avviso",
           'ore di riposo' not in avviso('avviso') and cella(A1, 25).locator('.segno-riposo').count() == 0, avviso('avviso'))
        # gemello nello stesso giro (il ramo di sopra non gira in questo mese): una notte normale dello stesso mese,
        # pomeriggio il 29 e mattina il 30 (10 ore), con la terza persona dell'elenco, che nessun'altra prova tocca
        A3 = nomi[2].split()[0]
        chiudi_avvisi()
        cella(A3, 29).click()
        pop.locator('.scelta-tipo[data-codice="P"]').click()
        quieta()
        pg.keyboard.press('ArrowRight')
        pg.keyboard.press('m')
        pg.keyboard.press('Enter')
        quieta()
        pg.wait_for_timeout(150)
        ok('(gemello) una notte normale con poco riposo: avviso e segno nella cella',
           'ore di riposo' in avviso('avviso') and cella(A3, 30).locator('.segno-riposo').count() == 1,
           (avviso('avviso'), codici(cella(A3, 29)), codici(cella(A3, 30))))

    # ------------------------------------------------ solo tastiera nella scelta
    cella(A1, 27).focus()
    pg.keyboard.press('Enter')
    dentro = pg.evaluate("document.getElementById('scelta-turno').contains(document.activeElement)")
    pg.keyboard.press('ArrowRight')
    pg.keyboard.press('Enter')
    quieta()
    ok('solo tastiera: Invio apre, frecce, Invio sceglie, il fuoco torna alla cella', dentro and codici(cella(A1, 27)) == ['P']
       and pg.evaluate("document.activeElement.getAttribute('data-k')") == cella(A1, 27).get_attribute('data-k'))
    cella(A1, 28).click()
    pg.mouse.click(5, 300)
    ok('un clic fuori chiude la scelta', not pop.is_visible())
    ok('celle con ruolo e descrizione per i lettori di schermo',
       cella(A1, 5).get_attribute('role') == 'gridcell' and A1 in (cella(A1, 5).get_attribute('aria-label') or '') and
       pg.get_attribute('#griglia-turni', 'aria-multiselectable') == 'true' and
       zona_messaggi(pg).count() == 1)

    # ------------------------------------------------ 1.11: Ctrl+Z mentre si scrive un codice o si salva
    A5, A6, A7 = nomi[4].split()[0], nomi[5].split()[0], nomi[6].split()[0]
    pid5 = riga(A5).get_attribute('data-persona')
    chiudi_avvisi()
    cella(A5, 2).click()
    pg.keyboard.press('Escape')
    pg.keyboard.press('g')
    quieta()
    pg.keyboard.press('m')
    pg.wait_for_timeout(120)
    scritto = pg.evaluate("(document.querySelector('[data-scrivendo]') || {getAttribute: () => ''}).getAttribute('data-scrivendo')")
    pg.keyboard.press('Control+z')
    pg.wait_for_timeout(1200)            # piu' dell'attesa di M (che potrebbe diventare MA)
    quieta()
    ok('Ctrl+Z mentre si scrive M: il codice si lascia perdere, la G di prima resta',
       scritto == 'M' and codici(cella(A5, 2)) == ['G'] and codici(cella(A5, 3)) == [],
       (scritto, codici(cella(A5, 2)), codici(cella(A5, 3)), avviso()))
    pg.keyboard.press('Control+z')
    pg.wait_for_timeout(200)
    quieta()
    ok('... e il Ctrl+Z dopo annulla la G', codici(cella(A5, 2)) == [] and 'Annullato: Giornata' in avviso(), avviso())
    cella(A6, 2).click()
    pg.keyboard.press('Escape')
    pg.keyboard.press('n')
    quieta()
    chiudi_avvisi()
    # un programma lento: la risposta a «metti» arriva dopo un secondo e mezzo
    pg.evaluate("""() => { window.__fetchVero = window.__fetchVero || window.fetch;
      window.fetch = function (url, o) {
        var p = window.__fetchVero.apply(this, arguments);
        if (!o || !o.body || o.body.indexOf('"azione":"metti"') < 0) { return p; }
        return p.then(function (r) { return new Promise(function (fatto) { setTimeout(function () { fatto(r); }, 1500); }); });
      }; }""")
    pg.keyboard.press('g')
    pg.wait_for_timeout(150)
    in_volo = pg.locator('#griglia-turni td.cella.in-attesa').count()
    pg.keyboard.press('Control+z')
    pg.wait_for_timeout(1800)
    quieta()
    pg.evaluate("() => { window.fetch = window.__fetchVero; }")
    ok('Ctrl+Z mentre la G si sta ancora salvando: annulla la G, non la N di prima',
       in_volo == 1 and codici(cella(A6, 2)) == ['N'] and codici(cella(A6, 3)) == [] and 'Annullato: Giornata' in avviso(),
       (in_volo, codici(cella(A6, 2)), codici(cella(A6, 3)), avviso()))
    pg.goto(B + '/personale/turni/mese/' + AAAAMM)
    salvati = [codici(cella(A5, 2)), codici(cella(A5, 3)), codici(cella(A6, 2)), codici(cella(A6, 3))]
    ok('... anche nel database: la M lasciata perdere non c\'e\', la N si', salvati == [[], [], ['N'], []], salvati)

    # ------------------------------------------------ 1.11: con il filtro per area
    cella(A7, 3).click()
    pg.locator('#scelta-altro summary').click()
    pg.fill('#scelta-area', 'Ambulatori')
    pg.fill('#scelta-nota', 'cambio con collega')
    pop.locator('.scelta-tipo[data-codice="P"]').click()
    quieta()
    pg.goto(B + '/personale/turni/mese/' + AAAAMM + '?area=Degenza')
    vuota = codici(cella(A7, 3))
    cella(A7, 3).click()
    pg.keyboard.press('Escape')
    pg.keyboard.press('n')
    quieta()
    ok('filtro Degenza: in una cella che sembra vuota il codice scritto compare', vuota == [] and
       codici(cella(A7, 3)) == ['N'], (vuota, codici(cella(A7, 3))))
    pg.goto(B + '/personale/turni/mese/' + AAAAMM)
    titolo = cella(A7, 3).get_attribute('title') or ''
    ok('... e il turno nascosto dell\'altra area resta, con la sua nota; il nuovo e\' della Degenza',
       codici(cella(A7, 3)) == ['P', 'N'] and 'Pomeriggio 14–21, Ambulatori (cambio con collega)' in titolo and
       'Notte 21–7, Degenza' in titolo, (codici(cella(A7, 3)), titolo))
    pg.goto(B + '/personale/turni/mese/' + AAAAMM + '?area=Degenza')
    cella(A7, 3).click()
    pg.keyboard.press('Escape')
    pg.keyboard.press('Delete')
    quieta()
    tolta = codici(cella(A7, 3))
    pg.goto(B + '/personale/turni/mese/' + AAAAMM)
    ok('Canc con il filtro toglie solo il turno che si vede', tolta == [] and codici(cella(A7, 3)) == ['P'],
       (tolta, codici(cella(A7, 3))))

    # ------------------------------------------------ 1.11: la vista del giorno, Ctrl+Z mentre si scrive o si salva
    cella(A5, 20).click()
    pg.keyboard.press('Escape')
    pg.keyboard.press('g')
    quieta()
    # gemello del «'Mattina' non c'è» qui sotto: nella stessa vista del giorno, la riga di A1 il 7 (la M messa con la
    # tastiera all'inizio) ha «Mattina» nella stessa etichetta
    pid1 = riga(A1).get_attribute('data-persona')
    g7 = (MESE + timedelta(days=6)).isoformat()
    pg.goto(B + '/personale/turni/giorno/' + g7)
    pista7 = pg.locator('.pista[data-k="%s_%s"]' % (pid1, g7))
    etichetta = (pista7.get_attribute('aria-label') or '') if pista7.count() else ''
    ok('giorno (gemello): dove c\'è la M l\'etichetta della riga dice «Mattina»', 'Mattina' in etichetta, etichetta)
    g20 = (MESE + timedelta(days=19)).isoformat()
    pg.goto(B + '/personale/turni/giorno/' + g20)
    pista = pg.locator('.pista[data-k="%s_%s"]' % (pid5, g20))
    pista.focus()
    pg.keyboard.press('m')
    pg.wait_for_timeout(120)
    pg.keyboard.press('Control+z')
    pg.wait_for_timeout(1300)
    pg.goto(B + '/personale/turni/giorno/' + g20)
    etichetta = pista.get_attribute('aria-label') or ''
    ok('giorno: Ctrl+Z mentre si scrive M lascia perdere il codice', 'Giornata' in etichetta and 'Mattina' not in etichetta,
       etichetta)
    pista.focus()
    with pg.expect_navigation():
        pg.keyboard.press('f')
    pg.evaluate("""() => { var vero = window.fetch;
      window.fetch = function (url, o) {
        var p = vero.apply(this, arguments);
        if (!o || !o.body || o.body.indexOf('"azione":"metti"') < 0) { return p; }
        return p.then(function (r) { return new Promise(function (fatto) { setTimeout(function () { fatto(r); }, 1500); }); });
      }; }""")
    pista.focus()
    with pg.expect_navigation(timeout=10000):
        pg.keyboard.press('n')
        pg.wait_for_timeout(150)
        pg.keyboard.press('Control+z')
        aspetta = avviso('avviso')
    pg.wait_for_timeout(1000)
    pg.goto(B + '/personale/turni/giorno/' + g20)
    etichetta = pista.get_attribute('aria-label') or ''
    ok('giorno: Ctrl+Z mentre la N si salva non annulla la modifica di prima (la N resta)',
       'Un momento' in aspetta and 'Notte' in etichetta, (aspetta, etichetta))

    # ------------------------------------------------ la settimana: copia e schema
    lun = lunedi_dopo(MESE + timedelta(days=1))
    # la settimana con il giorno 5, dove sopra si è messa la Mattina: le celle piene scrivono anche l'orario
    pg.goto(B + '/personale/turni/settimana/' + (MESE + timedelta(days=4) - timedelta(days=(MESE + timedelta(days=4)).weekday())).isoformat())
    piene = [c.split() for c in pg.locator('#griglia-turni td.cella.piena').all_inner_texts()]
    mattine = [c for c in piene if c and c[0] == 'M']           # le assenze (MA, FE…) non hanno orario
    ok('settimana: il turno con l\'orario', mattine and all(c[1:] == ['7–14'] for c in mattine), piene[:6])
    pg.goto(B + '/personale/turni/settimana/' + (lun + timedelta(days=7)).isoformat())
    prima_n = pg.locator('#griglia-turni td.cella.piena').count()
    copia = apri_comandi(pg, 'Strumenti').get_by_role('menuitem', name=nome_voce('Copia la settimana prima'))
    with pg.expect_navigation():
        with rispondi(pg) as d:
            copia.click()
    t = messaggi(pg)
    ok('copia della settimana prima (dopo la conferma)', (d.testo or '').startswith('Copiare qui i turni della settimana prima?')
       and 'Copiati' in t and pg.locator('#griglia-turni td.cella.piena').count() > prima_n, (t, d.testo))
    pg.goto(B + '/personale/turni/settimana/' + (lun + timedelta(days=14)).isoformat())
    riga(A1).locator('td.cella').nth(0).click()
    pg.keyboard.press('Escape')
    riga(A2).locator('td.cella').nth(6).click(modifiers=['Shift'])
    pg.keyboard.press('Escape')
    apri_comandi(pg, 'Strumenti').get_by_role('menuitem', name=nome_voce('Schema a rotazione…')).click()
    fin = pg.locator('#finestra-schema')
    spuntate = pg.locator('#finestra-schema input[name=persone]:checked').count()
    ok('schema a rotazione: si apre con le persone e i giorni scelti nella griglia', fin.is_visible() and spuntate == 2 and
       pg.input_value('#finestra-schema input[name=dal]') == (lun + timedelta(days=14)).isoformat(), spuntate)
    pg.fill('#schema-sequenza', 'M M Q')
    pg.click('#finestra-schema button[type=submit]')
    ok('codice sconosciuto: lo schema non parte e dice perche\'', fin.is_visible() and
       'Q' in pg.inner_text('#schema-errore'), pg.inner_text('#schema-errore'))
    pg.fill('#schema-sequenza', 'M P N SN R')
    pg.locator('[data-aggiungi-codice="R"]').click()
    ok('anteprima: la sequenza e come verranno i primi giorni', pg.input_value('#schema-sequenza') == 'M P N SN R R' and
       pg.locator('#schema-prova table tr').count() == 3, pg.input_value('#schema-sequenza'))
    url = pg.url
    pg.locator('[data-aggiungi-codice="M"]').focus()
    pg.keyboard.press('ArrowLeft')
    pg.wait_for_timeout(200)
    ok('le frecce nella finestra non cambiano settimana', pg.url == url)
    # lo schema si applica con Ctrl+Invio dalla sequenza, come prima: con una finestra aperta i tasti rapidi di
    # gestionale.js non valgono (tappa 3), tranne Ctrl+Invio in un modulo dentro la finestra (il clic su «Applica lo
    # schema» è provato qui sopra, con il codice sconosciuto)
    mandato = []
    pg.on('request', lambda q: mandato.append(q.method) if q.url.endswith('/personale/turni/schema') else None)
    pg.locator('#schema-sequenza').focus()
    try:
        with pg.expect_navigation(timeout=8000):
            pg.keyboard.press('Control+Enter')
    except ErrorePlaywright:
        pass                               # niente pagina dopo: la prova qui sotto cade e lo dice
    t = messaggi(pg)
    m = re.search(r'Schema applicato: (\d+) turni messi(?:, (\d+) celle saltate)?', t)
    ok('schema applicato con Ctrl+Invio (una richiesta a /personale/turni/schema): messe le celle vuote, saltate quelle '
       'gia\' piene', mandato == ['POST'] and m and int(m.group(1)) + int(m.group(2) or 0) == 14 and int(m.group(1)) > 0,
       (mandato, t))

    # ------------------------------------------------ il giorno a ore
    g = MESE + timedelta(days=9)
    pg.goto(B + '/personale/turni/giorno/' + g.isoformat())
    sel = pg.locator('#aggiungi-persona')
    v = sel.locator('option').nth(1).get_attribute('value')
    nome = sel.locator('option').nth(1).inner_text().strip()
    sel.select_option(v)
    ok('«Turno a...»: si apre la scelta per quella persona', pop.is_visible() and pg.inner_text('#scelta-titolo') == nome)
    with pg.expect_navigation():
        pop.locator('.scelta-tipo[data-codice="G"]').click()
    pista = pg.locator('.pista[data-k="%s_%s"]' % (v, g.isoformat()))
    ok('la riga compare con la giornata, e l\'avviso con «Annulla»', pista.count() == 1 and
       'Giornata' in (pista.get_attribute('aria-label') or '') and 'Annulla' in avviso(), avviso())
    pista.click()
    ok('clic sulla riga: la scelta con il turno attuale', pop.is_visible() and 'Giornata' in pg.inner_text('#scelta-attuali'))
    with pg.expect_navigation():
        pop.locator('.scelta-tipo[data-codice="R"]').click()
    pista = pg.locator('.pista[data-k="%s_%s"]' % (v, g.isoformat()))
    riposo = pg.locator('.riga-giorno[data-persona="%s"] .giorno-intero' % v)
    ok('riposo: accanto al nome, non sopra le ore', riposo.count() == 1 and 'Riposo' in riposo.inner_text())
    with pg.expect_navigation():
        azione_del_messaggio(pg, 'Annulla').first.click()
    ok('Annulla dopo il ricaricare: torna la giornata', 'Giornata' in (pista.get_attribute('aria-label') or '') and
       'Annullato' in avviso(), avviso())
    pista.focus()
    pg.keyboard.press('Delete')
    pg.wait_for_load_state()
    pg.wait_for_timeout(300)
    ok('Canc sulla riga toglie il turno del giorno', pg.locator('.pista[data-k="%s_%s"]' % (v, g.isoformat())).count() == 0)

    # ------------------------------------------------ tipi di turno, persona, Oggi
    pg.goto(B + '/personale/tipi')
    pg.select_option('#categoria', 'ASSENZA')
    nascosti = pg.locator('.orario-tipo').first.is_hidden()
    pg.select_option('#categoria', 'LAVORO')
    pg.evaluate("var c = document.getElementById('colore'); c.value = '#1f3a93'; c.dispatchEvent(new Event('input'))")
    ok('tipi di turno: orari solo per lavoro e reperibilita\', anteprima leggibile', nascosti and
       pg.locator('.orario-tipo').first.is_visible() and
       pg.evaluate("getComputedStyle(document.getElementById('anteprima-tipo')).color") == 'rgb(255, 255, 255)')
    pg.goto(B + '/personale/persone/nuova?ruolo=OSS')
    nascosto = pg.locator('.campo-medico').is_hidden()
    pg.locator('.ruolo-opzione', has_text='Medico').click()
    ok('scheda persona: il medico dell\'agenda solo per i medici', nascosto and pg.locator('.campo-medico').is_visible())
    # 21/11/2026: con l'apostrofo nel nome la domanda «Eliminare…?» non compariva e la persona spariva subito
    pg.goto(B + '/personale/persone/nuova?ruolo=OSS')
    pg.fill('#cognome', "D'Esempio")
    pg.fill('#nome', 'Anna')
    with pg.expect_navigation():
        pg.click('.modulo-persona button.primario')
    with pg.expect_navigation():
        pg.locator('table.elenco-persone tr', has_text="D'Esempio Anna").last.locator('a', has_text='Modifica').click()
    scheda = pg.url
    elimina = pg.get_by_role('button', name='Elimina', exact=True)       # exact: non «Elimina il …»
    with rispondi(pg, si=False) as d:
        elimina.click()
    ok("D'Esempio Anna: «Elimina» fa la domanda con il nome intero", d.testo == "Eliminare D'Esempio Anna?", d.testo)
    r = pg.goto(scheda)
    resta = r.status == 200 and pg.input_value('#cognome') == "D'Esempio"
    ok('... e con «Annulla» la persona resta', resta, r.status)
    eliminata = ''
    if resta:
        with pg.expect_navigation():
            with rispondi(pg) as d:
                elimina.click()
        eliminata = messaggi(pg)
    ok('... con «OK» si elimina (i dati di prova restano come prima)', 'Persona eliminata' in eliminata and
       pg.request.get(scheda).status == 404, eliminata)
    pg.goto(B + '/oggi')
    ok('Oggi: la scheda «In servizio oggi»', pg.locator('.in-servizio').count() == 1)

    # ------------------------------------------------ schermo stretto e movimento ridotto
    piccolo = br.new_context(viewport={'width': 390, 'height': 844}, locale='it-IT', reduced_motion='reduce')
    piccolo.add_init_script("try { localStorage.setItem('guida-benvenuto','2'); localStorage.setItem('guida-viste', '{\"*\":1}'); } catch (e) {}")
    q = piccolo.new_page()
    domande_q = prepara_domande(q)           # anche qui: una domanda inattesa non passa in silenzio
    q.on('pageerror', lambda e: err.append(str(e)))
    q.goto(B + '/personale/turni/mese/' + AAAAMM)
    q.locator('#griglia-turni td.cella').nth(40).click()
    r = q.locator('#scelta-turno').bounding_box()
    ok('schermo stretto: la scelta entra nella larghezza', r and r['x'] >= 0 and r['x'] + r['width'] <= 390, r)
    ok('movimento ridotto: la scelta si apre senza animazione',
       q.evaluate("getComputedStyle(document.getElementById('scelta-turno')).animationName") == 'none')
    larga = q.evaluate("document.documentElement.scrollWidth <= window.innerWidth + 1")
    ok('schermo stretto: la pagina non scorre di lato (scorre solo la griglia)', larga)
    piccolo.close()

    for u in ('/personale/turni/mese/', '/personale/turni/settimana/', '/personale/turni/giorno/', '/personale/persone',
              '/personale/tipi', '/oggi'):
        pg.goto(B + u)
        pg.wait_for_timeout(300)
    ok('nessun errore JavaScript', not err, err[:3])
    ok('nessuna domanda del browser inattesa', not domande.inattese and not domande_q.inattese,
       domande.inattese + domande_q.inattese)
    br.close()
print('\n%d prove nel browser, %d superate' % (len(esiti), sum(esiti)))
sys.exit(0 if all(esiti) else 1)
