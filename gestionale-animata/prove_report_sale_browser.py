# -*- coding: utf-8 -*-
"""La pianificazione mensile delle sale operatorie (1.13, report_sale.py) nel browser, su un gestionale già avviato con i
dati di prova (strumenti/demo.py; la Clinica Posillipo ha la Sala A e la Sala B, con interventi di oggi e di domani):

    python prove_report_sale_browser.py http://127.0.0.1:5001

- la pagina Esportazioni in Excel: la parte «Sala operatoria · pianificazione del mese» con i tre pulsanti del mese della
  data scelta; i tre file scaricati con il loro nome (l'Excel con le sale della struttura e i giorni del mese, il PDF in
  A3, il modello con le formule); cambiando la data cambia il mese; sul telefono niente scorrimento di lato;
- la pagina Sala e i Posti letto: «Stampa e scarica» si apre (cercata per ruolo e nome, come un lettore di schermo), ha
  le tre voci del mese, resta dentro lo schermo e scarica il PDF;
- dall'unione con la tappa 3 della base (29/11/2026), a 1366x657 come lo schermo della clinica: le tre pagine hanno la
  campanella nella barra, la finestra delle domande chiusa e la zona dei messaggi in basso, e i comandi del report non
  fanno domande (scaricano soltanto; gemello: le Cose da fare ne hanno); con un messaggio rosso in basso (avvisa) i tre
  pulsanti delle Esportazioni e la nota sotto, con la pagina scorsa fino in fondo, e le voci di «Stampa e scarica»
  restano scoperti; con il pannello degli avvisi aperto
  (che copre la parte in alto a destra della pagina, a volte anche «Stampa e scarica») un clic fuori lo chiude e la
  tendina si apre. Gemello: il messaggio messo apposta sopra un pulsante o una voce si vede;
- dalla revisione dell'unione con la tappa 3 (29/11), il pannello degli avvisi che si apre da solo (come nella prima
  pagina di una scheda, o con un avviso nuovo) e «Stampa e scarica», nella Sala e nei Posti letto a 1366x657 e nella Sala
  a 683x657: con la tendina già aperta il pannello non le si mette sopra (prima il clic sulla voce finiva sull'avviso:
  un'altra pagina, o «Domani» su una cosa da fare, con una richiesta POST), il clic sulla voce scarica il file senza
  nessuna richiesta POST, e chiusa la tendina il pannello si apre da solo con gli avvisi nuovi; gemello: senza la
  tendina, nello stesso tempo, il pannello si apre da solo e copre proprio quel punto. Aperto da solo, se si apre la
  tendina (con il tasto Tab) il pannello si richiude e le voci sono scoperte; gemello: il pannello rimesso le copre;
- dalla stessa revisione «Stampa e scarica» con la sola tastiera, nella Sala e nei Posti letto: con il tasto Tab dal primo
  comando della pagina si arriva al bottone (gemello: tolto dal giro del Tab, non ci si arriva), Invio apre, la freccia
  giù va sulla prima voce e Tab sulla seconda, Esc chiude e rimette il fuoco sul bottone, di nuovo la freccia giù riapre
  (prima la tendina restava chiusa e l'Invio dopo perdeva il fuoco), Invio sulla voce scarica il PDF;
- nessun errore JavaScript e nessuna domanda del browser. Non salva niente."""
import calendar
import os
import re
import sys
from datetime import date
from io import BytesIO

from playwright.sync_api import Error as ErrorePlaywright, sync_playwright
from openpyxl import load_workbook

from aiuti_browser import (apri_comandi, apri_la_campanella, aspetta_la_campanella, campanella, campanella_libera,
                           messaggi_scritti, pannello_avvisi, prepara_domande, principale, togli_i_messaggi,
                           zona_messaggi)
from aiuti_browser import indirizzo_di_prova  # noqa: E402

B = indirizzo_di_prova(sys.argv)   # mai la porta 5000, quella del programma vero
esiti = []
OGGI = date.today()
MESE = OGGI.strftime('%Y-%m')


def ok(n, c, d=''):
    esiti.append(bool(c))
    print(('OK ' if c else 'KO ') + n, '' if c else d)


# gli elementi coperti da qualcos'altro (in uno dei nove punti di una griglia sopra di loro, anche vicino ai bordi), o
# fuori dallo schermo: i loro testi
COPERTI = """(els) => els.filter((e) => { const r = e.getBoundingClientRect();
    if (!r.width || !r.height) { return true; }
    const punti = [];
    [0.08, 0.5, 0.92].forEach((a) => [0.1, 0.5, 0.9].forEach((b) => punti.push([r.left + a * r.width, r.top + b * r.height])));
    return punti.some(([x, y]) => { const t = document.elementFromPoint(x, y); return !t || !e.contains(t); }); })
    .map((e) => e.textContent.replace(/\\s+/g, ' ').trim().slice(0, 40))"""
# il gemello: l'ultimo messaggio spostato apposta sopra il primo elemento
SOPRA_IL_PRIMO = """(els) => { const m = [...document.querySelectorAll('[data-cornice="messaggi"] [data-livello]')].pop();
    const r = els[0].getBoundingClientRect();
    m.style.cssText += ';position:fixed;left:' + r.left + 'px;top:' + r.top + 'px;width:' + r.width + 'px;z-index:99';
    return true; }"""


def cornice_della_tappa3(pg, dove):
    """La campanella nella barra, la finestra delle domande chiusa, la zona dei messaggi: le pagine del report hanno la
    cornice della tappa 3 come le altre."""
    domanda = pg.locator('dialog#domanda')
    ok('%s: la campanella, la finestra delle domande chiusa e la zona dei messaggi' % dove,
       campanella(pg).count() == 1 and domanda.count() == 1 and not domanda.evaluate('(d) => d.open')
       and zona_messaggi(pg).count() == 1, (campanella(pg).count(), domanda.count(), zona_messaggi(pg).count()))


def scoperti_con_un_messaggio(pg, elementi, dove, quanti=3, in_fondo=False):
    """Con un messaggio rosso in basso gli elementi (quanti) restano scoperti, con in_fondo anche con la pagina scorsa
    poi fino in fondo (come in prove_tendine_browser.py: prima il messaggio, poi la pagina scorsa); gemello: il messaggio
    sopra il primo si vede."""
    togli_i_messaggi(pg)
    pg.evaluate("window.avvisa('Messaggio di prova della pianificazione delle sale', 'errore')")
    pg.wait_for_timeout(500)
    if in_fondo:
        pg.evaluate('window.scrollTo(0, document.documentElement.scrollHeight)')
        pg.wait_for_timeout(300)
    coperti = elementi.evaluate_all(COPERTI)
    ok('%s: con un messaggio rosso in basso tutti scoperti (%d)' % (dove, elementi.count()),
       messaggi_scritti(pg, 'errore').count() == 1 and elementi.count() == quanti and not coperti, coperti)
    elementi.evaluate_all(SOPRA_IL_PRIMO)
    pg.wait_for_timeout(200)
    coperti = elementi.evaluate_all(COPERTI)
    ok('%s: gemello, il messaggio messo sopra il primo si vede' % dove, len(coperti) == 1, coperti)
    togli_i_messaggi(pg)


def scarica(pg, clic):
    """Il file scaricato da un clic: (nome proposto, byte)."""
    with pg.expect_download() as d:
        clic()
    percorso = d.value.path()
    with open(percorso, 'rb') as f:
        return d.value.suggested_filename, f.read()


def scarica_o_niente(pg, clic, attesa=8000):
    """Come scarica, ma se entro attesa millisecondi non arriva nessun file (il clic è finito altrove) rende (None, b'')
    e la raccolta va avanti."""
    try:
        with pg.expect_download(timeout=attesa) as d:
            clic()
        with open(d.value.path(), 'rb') as f:
            return d.value.suggested_filename, f.read()
    except ErrorePlaywright:
        return None, b''


# l'elemento nel punto (x, y): se sta dentro la voce data (un collegamento di «Stampa e scarica»), o dentro il pannello
# degli avvisi
NEL_PUNTO = """([x, y, voce]) => { const t = document.elementFromPoint(x, y);
    const a = t && t.closest('a');
    return {voce: !!(a && a.textContent.replace(/\\s+/g, ' ').trim().startsWith(voce)), pannello: !!(t && t.closest('#notifiche')),
            cosa: t ? t.tagName.toLowerCase() + ' «' + (t.textContent || '').replace(/\\s+/g, ' ').trim().slice(0, 40) + '»' : null}; }"""
STAMPA = 'Stampa e scarica'
# in ogni pagina, ogni volta che il pannello degli avvisi si mostra: se in quel momento si vedeva una tendina dei comandi
# (anche solo per un attimo: il pannello che si apre sopra la tendina e subito si richiude non deve sfuggire)
APERTURE_DEL_PANNELLO = """document.addEventListener('DOMContentLoaded', function () {
  window.__aperture_del_pannello = [];
  var p = document.getElementById('notifiche');
  if (!p || !window.MutationObserver) { return; }
  new MutationObserver(function () {
    if (!p.hidden) {
      window.__aperture_del_pannello.push(Array.prototype.some.call(document.querySelectorAll('.gruppo-comandi .tendina'),
        function (t) { return t.getClientRects().length > 0; }));
    }
  }).observe(p, {attributes: true, attributeFilter: ['hidden']});
});"""
PDF_DEL_MESE = 'pianificazione-sale-operatorie-%s.pdf'


def pannello_e_tendina(pg, indirizzo, nome_pagina, voce, dove_nella_voce=0.5, gemelli=False):
    """Il pannello degli avvisi che si apre da solo e «Stampa e scarica» (revisione dell'unione con la tappa 3): con la
    tendina aperta prima che arrivino gli avvisi il pannello aspetta, il clic sulla voce (nel punto dove_nella_voce
    della sua larghezza) scarica il file senza richieste POST, e chiusa la tendina il pannello si apre; poi l'ordine
    inverso, con il tasto Tab. Ognuno con il suo gemello."""
    post = []
    ascolta = lambda q: post.append('%s %s' % (q.method, q.url.replace(B, ''))) if q.method == 'POST' else None
    pg.on('request', ascolta)
    try:
        campanella_libera(pg)                 # come in una scheda nuova: gli avvisi sono tutti nuovi
        pg.goto(B + indirizzo)
        tendina = apri_comandi(pg, STAMPA)    # subito: gli avvisi arrivano 0,8 secondi dopo la pagina
        r = tendina.get_by_role('link', name=voce).bounding_box()
        x, y = r['x'] + r['width'] * dove_nella_voce, r['y'] + r['height'] / 2
        pg.mouse.move(x, y)
        arrivati = aspetta_la_campanella(pg)
        pg.wait_for_timeout(1200)             # più di due volte il mezzo secondo con cui il pannello riguarda
        sopra = pg.evaluate(NEL_PUNTO, [x, y, voce])
        sopra_la_tendina = pg.evaluate('window.__aperture_del_pannello || null')
        ok('%s: con «Stampa e scarica» aperta il pannello degli avvisi non si apre da solo sopra le voci (nemmeno per un '
           'attimo)' % nome_pagina,
           arrivati and pannello_avvisi(pg).count() == 0 and sopra['voce'] and sopra_la_tendina == [],
           (arrivati, pannello_avvisi(pg).count(), sopra, sopra_la_tendina))
        nome, dati = scarica_o_niente(pg, lambda: pg.mouse.click(x, y))
        atteso = (PDF_DEL_MESE % MESE) if 'PDF' in voce else 'pianificazione-sale-operatorie-modello-%s.xlsx' % MESE
        ok('%s: il clic su «%s» scarica il file, la pagina resta e nessuna richiesta POST' % (nome_pagina, voce),
           nome == atteso and pg.url == B + indirizzo and not post, (nome, pg.url.replace(B, ''), post))
        try:
            pannello_avvisi(pg).wait_for(timeout=4000)
            da_solo = pannello_avvisi(pg).get_attribute('data-da-solo') is not None
        except ErrorePlaywright:
            da_solo = False
        ok('%s: chiusa la tendina, il pannello si apre da solo con gli avvisi nuovi' % nome_pagina, da_solo)
        if gemelli:
            # senza la tendina, nello stesso tempo, il pannello si apre da solo e copre proprio il punto della voce
            campanella_libera(pg)
            pg.goto(B + indirizzo)
            pg.mouse.move(x, y)
            try:
                pannello_avvisi(pg).wait_for(timeout=8000)
                coperto = pg.evaluate(NEL_PUNTO, [x, y, voce])['pannello']
            except ErrorePlaywright:
                coperto = False
            registrate = pg.evaluate('window.__aperture_del_pannello || null')
            ok('%s: gemello, senza la tendina il pannello si apre da solo e copre il punto di «%s» (e l\'apertura è '
               'registrata, senza tendina)' % (nome_pagina, voce), coperto and registrate == [False], (coperto, registrate))
        # l'ordine inverso: il pannello aperto da solo, poi «Stampa e scarica» con il tasto Tab (passandoci sopra non si
        # può: a queste larghezze il bottone sta sotto il pannello)
        campanella_libera(pg)
        pg.goto(B + indirizzo)
        pg.mouse.move(2, 640)
        try:
            pannello_avvisi(pg).wait_for(timeout=8000)
            aperto = True
        except ErrorePlaywright:
            aperto = False
        principale(pg).get_by_role('button', name=STAMPA, exact=True).focus()
        pg.wait_for_timeout(700)
        voci = principale(pg).get_by_role('menu').get_by_role('link')
        coperti = voci.evaluate_all(COPERTI)
        ok('%s: aperto da solo, il pannello si richiude quando si apre «Stampa e scarica», e le voci sono scoperte'
           % nome_pagina, aperto and pannello_avvisi(pg).count() == 0 and voci.count() == 3 and not coperti,
           (aperto, pannello_avvisi(pg).count(), coperti))
        if gemelli:
            pg.evaluate("document.getElementById('notifiche').hidden = false")
            pg.wait_for_timeout(200)
            coperti = voci.evaluate_all(COPERTI)
            ok('%s: gemello, il pannello rimesso sopra la tendina copre delle voci, e il controllo lo vede' % nome_pagina,
               len(coperti) >= 1, coperti)
            pg.evaluate("document.getElementById('notifiche').hidden = true")
        pg.keyboard.press('Escape')
    finally:
        campanella_libera(pg, False)
        pg.remove_listener('request', ascolta)


# il nome di quello che ha il fuoco: per una voce della tendina il suo titolo (<b>), None per la pagina
FUOCO = """() => { const f = document.activeElement;
    if (!f || f === document.body || f === document.documentElement) { return null; }
    const b = f.querySelector && f.querySelector('b');
    return (b ? b.textContent : f.textContent).replace(/\\s+/g, ' ').trim(); }"""


def con_la_tastiera(pg, indirizzo, nome_pagina, gemelli=False):
    """«Stampa e scarica» con la sola tastiera: Tab fino al bottone, Invio, freccia giù, Tab, Esc, di nuovo la freccia
    giù (prima restava chiusa: la classe «chiuso» di Esc vinceva), Tab e Invio sulla voce del PDF."""
    pg.goto(B + indirizzo)
    pg.wait_for_timeout(400)
    b = principale(pg).get_by_role('button', name=STAMPA, exact=True)
    tendina = principale(pg).get_by_role('menu')
    fuoco = lambda: pg.evaluate(FUOCO)
    aperta = lambda: tendina.count() == 1 and tendina.is_visible()

    def al_bottone():
        principale(pg).locator('[data-tasto="precedente"]').first.focus()
        for n in range(1, 26):
            pg.keyboard.press('Tab')
            if fuoco() == STAMPA:
                return n
        return None
    n = al_bottone()
    ok('%s: con il tasto Tab dal primo comando della pagina si arriva a «Stampa e scarica» (%s Tab)' % (nome_pagina, n),
       n is not None, fuoco())
    if gemelli:
        b.evaluate("(x) => x.setAttribute('tabindex', '-1')")
        ok('%s: gemello, tolto dal giro del tasto Tab non ci si arriva, e il controllo lo vede' % nome_pagina,
           al_bottone() is None)
        pg.reload()
        pg.wait_for_timeout(400)
        b.focus()
    pg.keyboard.press('Enter')
    pg.wait_for_timeout(200)
    ok('%s: Invio sul bottone apre la tendina (aria-expanded) e il fuoco resta sul bottone' % nome_pagina,
       aperta() and b.get_attribute('aria-expanded') == 'true' and fuoco() == STAMPA,
       (aperta(), b.get_attribute('aria-expanded'), fuoco()))
    pg.keyboard.press('ArrowDown')
    primo = fuoco()
    pg.keyboard.press('Tab')
    secondo = fuoco()
    ok('%s: la freccia giù va sulla prima voce, Tab sulla seconda' % nome_pagina,
       (primo, secondo) == ('Pianificazione delle sale in Excel', 'Pianificazione delle sale in PDF'), (primo, secondo))
    pg.keyboard.press('Escape')
    pg.wait_for_timeout(200)
    ok('%s: Esc chiude la tendina e rimette il fuoco sul bottone' % nome_pagina,
       not aperta() and fuoco() == STAMPA and b.get_attribute('aria-expanded') == 'false',
       (aperta(), fuoco(), b.get_attribute('aria-expanded')))
    pg.keyboard.press('ArrowDown')
    pg.wait_for_timeout(200)
    ok('%s: dopo Esc, di nuovo la freccia giù riapre la tendina e va sulla prima voce' % nome_pagina,
       aperta() and fuoco() == 'Pianificazione delle sale in Excel' and b.get_attribute('aria-expanded') == 'true',
       (aperta(), fuoco(), b.get_attribute('aria-expanded')))
    pg.keyboard.press('Tab')
    nome, dati = scarica_o_niente(pg, lambda: pg.keyboard.press('Enter'))
    pg.wait_for_timeout(200)
    ok('%s: Invio sulla voce del PDF lo scarica, e la tendina si chiude' % nome_pagina,
       nome == PDF_DEL_MESE % MESE and dati[:5] == b'%PDF-' and not aperta(), (nome, aperta()))


with sync_playwright() as p:
    br = p.chromium.launch(executable_path=os.environ.get('CHROMIUM') or None)
    ctx = br.new_context(viewport={'width': 1366, 'height': 820}, locale='it-IT', accept_downloads=True)
    ctx.add_init_script("try { localStorage.setItem('guida-benvenuto','1'); localStorage.setItem('guida-viste', '{\"*\":1}'); "
                        "localStorage.setItem('gestionale-tema', 'chiaro'); } catch (e) {}")
    pg = ctx.new_page()
    domande = prepara_domande(pg)
    err = []
    pg.on('pageerror', lambda e: err.append(str(e)))
    pg.on('console', lambda m: err.append(m.text) if m.type == 'error' else None)

    # ---------------------------------------------------------------- la pagina Esportazioni in Excel
    pg.goto(B + '/esportazioni?struttura=1&data=%s' % OGGI.isoformat())
    parte = pg.locator('[data-guida="esportazioni-pianificazione-sale"]')
    parte.wait_for(state='visible')
    titolo = pg.get_by_role('heading', name='Sala operatoria · pianificazione del mese')
    ok('esportazioni: la parte «Sala operatoria · pianificazione del mese» si vede', titolo.is_visible())
    pulsanti = parte.get_by_role('link')
    nomi = [x.strip() for x in pulsanti.all_inner_texts()]
    ok('esportazioni: tre pulsanti, Excel, PDF e modello', nomi == ["Scarica l'Excel", 'Scarica il PDF', 'Scarica il modello'], nomi)
    nome, dati = scarica(pg, lambda: parte.get_by_role('link', name="Scarica l'Excel").click())
    ok('l\'Excel compilato si scarica con il suo nome', nome == 'pianificazione-sale-operatorie-%s.xlsx' % MESE, nome)
    wb = load_workbook(BytesIO(dati)) if dati[:2] == b'PK' else None
    ws = wb['Programmazione mensile'] if wb else None
    teste = [ws.cell(5, c).value for c in range(1, ws.max_column + 1)] if ws else []
    ok('l\'Excel ha le intestazioni e le due sale della struttura',
       teste[:4] == ['DATA', 'GIORNO', 'FASCIA ORARIA', 'MEDICO'] and 'SALA A\nTIPO DI INTERVENTO' in teste
       and 'SALA B\nTIPO DI INTERVENTO' in teste, teste)
    giorni = {ws.cell(r, 1).value.date() for r in range(6, ws.max_row + 1) if ws.cell(r, 1).value} if ws else set()
    ok('l\'Excel ha tutti i giorni del mese', len(giorni) == calendar.monthrange(OGGI.year, OGGI.month)[1], len(giorni))
    pieni = [ws.cell(r, c).value for r in range(6, ws.max_row + 1) for c in range(5, ws.max_column + 1)
             if ws.cell(r, c).value] if ws else []
    ok('l\'Excel ha gli interventi di prova (Rinoplastica, Mastoplastica…)', any(('Rinoplastica' in v or 'Mastoplastica' in v) for v in pieni), pieni[:5])
    nome, dati = scarica(pg, lambda: parte.get_by_role('link', name='Scarica il PDF').click())
    ok('il PDF si scarica con il suo nome', nome == 'pianificazione-sale-operatorie-%s.pdf' % MESE and dati[:5] == b'%PDF-',
       (nome, dati[:8]))
    ok('il PDF è in A3 orizzontale', b'/MediaBox [ 0 0 1190.551 841.8898 ]' in dati, re.findall(rb'/MediaBox[^\]]*\]', dati)[:1])
    nome, dati = scarica(pg, lambda: parte.get_by_role('link', name='Scarica il modello').click())
    formule = load_workbook(BytesIO(dati))['Programmazione mensile']['A6'].value if dati[:2] == b'PK' else ''
    ok('il modello vuoto si scarica con il suo nome e le formule',
       nome == 'pianificazione-sale-operatorie-modello-%s.xlsx' % MESE and str(formule).startswith('=IF(INT((ROW()-6)/12)'),
       (nome, formule))
    pg.fill('form.scelta-data input[name="data"]', '2027-02-15')
    pg.locator('form.scelta-data button').click()
    parte.wait_for(state='visible')
    href = parte.get_by_role('link', name='Scarica il PDF').get_attribute('href') or ''
    ok('cambiando la data cambia il mese dei tre file', href.startswith('/esportazioni/pianificazione-sale/2027-02/compilata.pdf'),
       href)
    pg.set_viewport_size({'width': 390, 'height': 800})
    largo = pg.evaluate('document.documentElement.scrollWidth')
    ok('esportazioni sul telefono: niente scorrimento di lato anche con la parte nuova', largo <= 392, largo)
    pg.set_viewport_size({'width': 1366, 'height': 820})

    # ---------------------------------------------------------------- le pagine della Sala
    for indirizzo, nome_pagina in (('/sala/%s?struttura=1' % OGGI.isoformat(), 'Sala'),
                                   ('/posti-letto?struttura=1', 'Posti letto')):
        pg.goto(B + indirizzo)
        tendina = apri_comandi(pg, 'Stampa e scarica')
        voci = [x.split('\n')[0].strip() for x in tendina.get_by_role('link').all_inner_texts()]
        ok('%s: «Stampa e scarica» con le tre voci della pianificazione' % nome_pagina,
           voci == ['Pianificazione delle sale in Excel', 'Pianificazione delle sale in PDF', 'Modello vuoto in Excel'], voci)
        box = tendina.bounding_box()
        ok('%s: la tendina resta dentro lo schermo' % nome_pagina,
           box and box['x'] >= 0 and box['x'] + box['width'] <= 1366, box)
        nome, dati = scarica(pg, lambda: tendina.get_by_role('link', name='Pianificazione delle sale in PDF').click())
        ok('%s: il PDF del mese si scarica dalla tendina' % nome_pagina,
           nome == 'pianificazione-sale-operatorie-%s.pdf' % MESE and dati[:5] == b'%PDF-', (nome, dati[:8]))

    # ---------------------------------------------------------------- con la cornice della tappa 3 (unione del 29/11)
    pg.set_viewport_size({'width': 1366, 'height': 657})
    pg.goto(B + '/esportazioni?struttura=1&data=%s' % OGGI.isoformat())
    parte.wait_for(state='visible')
    cornice_della_tappa3(pg, 'esportazioni')
    ok('esportazioni: i tre pulsanti scaricano soltanto, senza domande', parte.locator('[data-conferma]').count() == 0)
    # i tre pulsanti e la nota sotto, l'ultima riga della pagina: scorsa fino in fondo, niente resta sotto il messaggio
    scoperti_con_un_messaggio(pg, pg.locator('[data-guida="esportazioni-pianificazione-sale"] a, '
                                             '[data-guida="esportazioni-pianificazione-sale"] + p.nota'),
                              'esportazioni, in fondo alla pagina: i tre pulsanti e la nota', quanti=4, in_fondo=True)
    for indirizzo, nome_pagina in (('/sala/%s?struttura=1' % OGGI.isoformat(), 'Sala'),
                                   ('/posti-letto?struttura=1', 'Posti letto')):
        pg.goto(B + indirizzo)
        pg.wait_for_timeout(400)
        cornice_della_tappa3(pg, nome_pagina)
        tendina = apri_comandi(pg, 'Stampa e scarica')
        ok('%s: le voci di «Stampa e scarica» scaricano soltanto, senza domande' % nome_pagina,
           tendina.locator('[data-conferma]').count() == 0)
        scoperti_con_un_messaggio(pg, tendina.get_by_role('link'), '%s: le voci di «Stampa e scarica»' % nome_pagina)
        pg.goto(B + indirizzo)
        pg.wait_for_timeout(400)
        apri_la_campanella(pg)
        aperto = pannello_avvisi(pg).count() == 1
        pg.locator('main h1').first.click()
        pg.wait_for_timeout(300)
        chiuso = pannello_avvisi(pg).count() == 0
        tendina = apri_comandi(pg, 'Stampa e scarica') if chiuso else None
        ok('%s: con il pannello degli avvisi aperto, un clic fuori lo chiude e «Stampa e scarica» si apre' % nome_pagina,
           aperto and chiuso and tendina is not None and tendina.get_by_role('link').count() == 3, (aperto, chiuso))
    # il pannello degli avvisi che si apre da solo e «Stampa e scarica» (revisione dell'unione con la tappa 3, 29/11)
    pg.add_init_script(APERTURE_DEL_PANNELLO)
    for indirizzo, nome_pagina in (('/sala/%s?struttura=1' % OGGI.isoformat(), 'Sala'),
                                   ('/posti-letto?struttura=1', 'Posti letto')):
        pannello_e_tendina(pg, indirizzo, '%s a 1366' % nome_pagina, 'Pianificazione delle sale in PDF',
                           gemelli=(nome_pagina == 'Sala'))
    pg.set_viewport_size({'width': 683, 'height': 657})
    # a 683 il clic vicino al bordo sinistro di «Modello vuoto in Excel» finiva su «Domani» di una cosa da fare
    pannello_e_tendina(pg, '/sala/%s?struttura=1' % OGGI.isoformat(), 'Sala a 683', 'Modello vuoto in Excel',
                       dove_nella_voce=0.05)
    pg.set_viewport_size({'width': 1366, 'height': 657})
    # «Stampa e scarica» con la sola tastiera
    for indirizzo, nome_pagina in (('/sala/%s?struttura=1' % OGGI.isoformat(), 'Sala'),
                                   ('/posti-letto?struttura=1', 'Posti letto')):
        con_la_tastiera(pg, indirizzo, '%s, con la tastiera' % nome_pagina, gemelli=(nome_pagina == 'Sala'))
    # il gemello dei «senza domande»: nelle Cose da fare gli «Elimina» la domanda ce l'hanno, e il controllo la vede
    pg.goto(B + '/cose-da-fare')
    ok('gemello: nelle Cose da fare le domande ci sono, e il controllo le vede',
       principale(pg).locator('[data-conferma]').count() > 0)
    pg.set_viewport_size({'width': 1366, 'height': 820})

    ok('nessun errore JavaScript', not err, err[:3])
    ok('nessuna domanda del browser inattesa', not domande.inattese, domande.inattese)
    br.close()

print('%d prove nel browser, %d superate' % (len(esiti), sum(esiti)))
sys.exit(0 if all(esiti) else 1)
