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
- nessun errore JavaScript e nessuna domanda del browser. Non salva niente."""
import calendar
import os
import re
import sys
from datetime import date
from io import BytesIO

from playwright.sync_api import sync_playwright
from openpyxl import load_workbook

from aiuti_browser import (apri_comandi, apri_la_campanella, campanella, messaggi_scritti, pannello_avvisi,
                           prepara_domande, principale, togli_i_messaggi, zona_messaggi)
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
