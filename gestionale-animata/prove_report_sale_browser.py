# -*- coding: utf-8 -*-
"""La pianificazione delle sale operatorie (report_sale.py: il mese dalla 1.12.8, il giorno e la settimana dalla 1.12.9)
nel browser, su un gestionale già avviato con i
dati di prova (strumenti/demo.py; la Clinica Posillipo ha la Sala A e la Sala B, con interventi di oggi e di domani):

    python prove_report_sale_browser.py http://127.0.0.1:5001

- la pagina Esportazioni in Excel: la parte «Pianificazione delle sale operatorie» con le righe del giorno, della
  settimana e del mese della data scelta; i file scaricati con il loro nome (l'Excel con le sale della struttura e i
  giorni del periodo, il PDF del giorno in A4 e quello della settimana e del mese in A3, il modello del mese con le
  formule); cambiando la data cambiano giorno, settimana e mese; sul telefono niente scorrimento di lato;
- la pagina Sala e i Posti letto: «Stampa e scarica» si apre (cercata per ruolo e nome, come un lettore di schermo), ha
  le sette voci (giorno, settimana e mese in Excel e in PDF, il modello del mese), resta dentro lo schermo e scarica il
  PDF del giorno e del mese;
- nessun errore JavaScript e nessuna domanda del browser. Non salva niente."""
import calendar
import os
import re
import sys
from datetime import date, timedelta
from io import BytesIO

from playwright.sync_api import sync_playwright
from openpyxl import load_workbook

from aiuti_browser import apri_comandi, prepara_domande
from aiuti_browser import indirizzo_di_prova  # noqa: E402

B = indirizzo_di_prova(sys.argv)   # mai la porta 5000, quella del programma vero
esiti = []
OGGI = date.today()
MESE = OGGI.strftime('%Y-%m')
LUNEDI = OGGI - timedelta(days=OGGI.weekday())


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
    titolo = pg.get_by_role('heading', name='Pianificazione delle sale operatorie')
    ok('esportazioni: la parte «Pianificazione delle sale operatorie» si vede', titolo.is_visible())
    pulsanti = parte.get_by_role('link')
    nomi = [x.strip() for x in pulsanti.all_inner_texts()]
    ok('esportazioni: giorno, settimana e mese in Excel e in PDF, e il modello del mese',
       nomi == ["Scarica l'Excel", 'Scarica il PDF'] * 3 + ['Scarica il modello'], nomi)
    riga = {p: parte.locator('tr[data-periodo="%s"]' % p) for p in ('giorno', 'settimana', 'mese')}
    for periodo, foglio, giorni_attesi, inizio, mediabox in (
            ('giorno', 'Programmazione giornaliera', 1, OGGI, b'/MediaBox [ 0 0 841.8898 595.2756 ]'),
            ('settimana', 'Programmazione settimanale', 7, LUNEDI, b'/MediaBox [ 0 0 1190.551 841.8898 ]')):
        nome, dati = scarica(pg, lambda: riga[periodo].get_by_role('link', name="Scarica l'Excel").click())
        ok('%s: l\'Excel si scarica con il suo nome' % periodo,
           nome == 'pianificazione-sale-operatorie-%s-%s.xlsx' % (periodo, inizio.isoformat()), nome)
        ws = load_workbook(BytesIO(dati))[foglio] if dati[:2] == b'PK' else None
        giorni = sorted({ws.cell(r, 1).value.date() for r in range(6, ws.max_row + 1) if ws.cell(r, 1).value}) if ws else []
        ok('%s: l\'Excel ha i giorni del periodo' % periodo, len(giorni) == giorni_attesi and giorni[0] == inizio, giorni)
        nome, dati = scarica(pg, lambda: riga[periodo].get_by_role('link', name='Scarica il PDF').click())
        ok('%s: il PDF si scarica con il suo nome, %s orizzontale' % (periodo, 'A4' if periodo == 'giorno' else 'A3'),
           nome == 'pianificazione-sale-operatorie-%s-%s.pdf' % (periodo, inizio.isoformat()) and mediabox in dati,
           (nome, re.findall(rb'/MediaBox[^\]]*\]', dati)[:1]))
    parte = riga['mese']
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
    href = riga['giorno'].get_by_role('link', name='Scarica il PDF').get_attribute('href') or ''
    ok('cambiando la data cambiano anche il giorno e la settimana',
       href.startswith('/esportazioni/pianificazione-sale/giorno/2027-02-15/compilata.pdf') and
       (riga['settimana'].get_by_role('link', name="Scarica l'Excel").get_attribute('href') or '').startswith(
           '/esportazioni/pianificazione-sale/settimana/2027-02-15/compilata.xlsx'), href)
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
        ok('%s: «Stampa e scarica» con le sette voci della pianificazione' % nome_pagina,
           voci == ['Pianificazione sale del giorno in Excel', 'Pianificazione sale del giorno in PDF',
                    'Pianificazione sale della settimana in Excel', 'Pianificazione sale della settimana in PDF',
                    'Pianificazione sale del mese in Excel', 'Pianificazione sale del mese in PDF',
                    'Modello vuoto del mese in Excel'], voci)
        box = tendina.bounding_box()
        ok('%s: la tendina resta dentro lo schermo' % nome_pagina,
           box and box['x'] >= 0 and box['x'] + box['width'] <= 1366, box)
        nome, dati = scarica(pg, lambda: tendina.get_by_role('link', name='Pianificazione sale del mese in PDF').click())
        ok('%s: il PDF del mese si scarica dalla tendina' % nome_pagina,
           nome == 'pianificazione-sale-operatorie-%s.pdf' % MESE and dati[:5] == b'%PDF-', (nome, dati[:8]))
        tendina = apri_comandi(pg, 'Stampa e scarica')
        nome, dati = scarica(pg, lambda: tendina.get_by_role('link', name='Pianificazione sale del giorno in PDF').click())
        ok('%s: il PDF del giorno si scarica dalla tendina, in A4' % nome_pagina,
           nome == 'pianificazione-sale-operatorie-giorno-%s.pdf' % OGGI.isoformat() and
           b'/MediaBox [ 0 0 841.8898 595.2756 ]' in dati, (nome, dati[:8]))

    ok('nessun errore JavaScript', not err, err[:3])
    ok('nessuna domanda del browser inattesa', not domande.inattese, domande.inattese)
    br.close()

print('%d prove nel browser, %d superate' % (len(esiti), sum(esiti)))
sys.exit(0 if all(esiti) else 1)
