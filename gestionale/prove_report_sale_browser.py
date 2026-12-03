# -*- coding: utf-8 -*-
"""La pianificazione mensile delle sale operatorie (1.12.8, report_sale.py) nel browser, su un gestionale già avviato con i
dati di prova (strumenti/demo.py; la Clinica Posillipo ha la Sala A e la Sala B, con interventi di oggi e di domani):

    python prove_report_sale_browser.py http://127.0.0.1:5001

- la pagina Esportazioni in Excel: la parte «Sala operatoria · pianificazione del mese» con i tre pulsanti del mese della
  data scelta; i tre file scaricati con il loro nome (l'Excel con le sale della struttura e i giorni del mese, il PDF in
  A3, il modello con le formule); cambiando la data cambia il mese; sul telefono niente scorrimento di lato;
- la pagina Sala e i Posti letto: «Stampa e scarica» si apre (cercata per ruolo e nome, come un lettore di schermo), ha
  le tre voci del mese, resta dentro lo schermo e scarica il PDF;
- nessun errore JavaScript e nessuna domanda del browser. Non salva niente."""
import calendar
import os
import re
import sys
from datetime import date
from io import BytesIO

from playwright.sync_api import sync_playwright
from openpyxl import load_workbook

from aiuti_browser import apri_comandi, prepara_domande
from aiuti_browser import indirizzo_di_prova  # noqa: E402

B = indirizzo_di_prova(sys.argv)   # mai la porta 5000, quella del programma vero
esiti = []
OGGI = date.today()
MESE = OGGI.strftime('%Y-%m')


def ok(n, c, d=''):
    esiti.append(bool(c))
    print(('OK ' if c else 'KO ') + n, '' if c else d)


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

    ok('nessun errore JavaScript', not err, err[:3])
    ok('nessuna domanda del browser inattesa', not domande.inattese, domande.inattese)
    br.close()

print('%d prove nel browser, %d superate' % (len(esiti), sum(esiti)))
sys.exit(0 if all(esiti) else 1)
