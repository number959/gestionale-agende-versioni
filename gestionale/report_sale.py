# -*- coding: utf-8 -*-
"""Pianificazione mensile sale operatorie (dalla 1.13, richiesta di Giovanni del 28/11/2026: «inserisci anche questo
altro report da poter scaricare»).

Il report è il modello Excel di Giovanni, «Pianificazione mensile sale operatorie»: un foglio per il mese, con tutti i
giorni (domeniche comprese), per ogni giorno le fasce di un'ora dalle 08:00 alle 19:00, la colonna MEDICO e una
colonna per ogni sala operatoria con il TIPO DI INTERVENTO. Qui si scarica in tre modi, per struttura e mese:

1. l'Excel COMPILATO dal programma, con lo stesso aspetto del modello: in ogni fascia e sala il tipo di intervento (la
   prestazione) degli interventi attivi che occupano quell'ora anche solo in parte (mai i disdetti e i non presentati,
   come ambulatori.interventi_attivi); MEDICO = i chirurghi che operano in quella fascia, separati da « / »; più
   interventi nella stessa sala e fascia, i tipi separati da « / »; con più chirurghi nella fascia, nella cella della
   sala anche il chirurgo fra parentesi, così si capisce chi opera dove. Un intervento prima delle 08:00 o dopo le 20:00
   aggiunge a quel giorno le fasce che servono (dalla prima ora occupata alla 19:00, o dalla 08:00 all'ultima), così
   nessun intervento si perde; i minuti dopo la mezzanotte stanno nelle fasce del giorno dopo. Le fasce sono ore
   dell'orologio: la notte del cambio dell'ora di ottobre la fascia 02:00 vale per tutte e due le ore 02:00-03:00.
   Le sale sono quelle attive della struttura più quelle spente che nel mese hanno interventi (con «(spenta)»).
   Mai nomi o dati dei pazienti: per quelli c'è la lista operatoria del giorno.
2. Il MODELLO VUOTO, come quello di Giovanni: mese e anno nelle celle gialle, le date, i giorni e le fasce calcolati
   dalle formule, da compilare a mano. I nomi dei giorni non usano TEXT(…;"dddd") come nel modello (il codice «dddd» lo
   capisce solo un Excel in inglese: in italiano sarebbe «gggg») ma il formato della cella, «[$-410]dddd», che scrive il
   giorno in italiano in ogni Excel e in LibreOffice.
3. Il PDF dello stesso report (A3 orizzontale, intestazioni ripetute su ogni pagina, «Pagina X di Y»), con reportlab e i
   caratteri del programma (Inter e Manrope, in dati/caratteri, scritti da strumenti/genera_caratteri_pdf.py).

Perché reportlab: è Python puro (dalla 4.0), funziona senza rete e dentro l'eseguibile, e ha i grafici
(reportlab.graphics.charts: barre, linee, torte, con le legende) disegnati direttamente nel PDF, senza matplotlib: è
quello che servirà a «Statistiche e report» (M5, i PDF con i grafici). fpdf2 i grafici non li ha.

Gli indirizzi stanno sotto /esportazioni/pianificazione-sale/<aaaa-mm>/ (compilata.xlsx, compilata.pdf, modello.xlsx),
con ?struttura=; dagli altri PC sono di «Statistiche e report» (accessi.CENSIMENTO), come le altre esportazioni. Si
scaricano dalla pagina Esportazioni in Excel (la parte «Sala operatoria · pianificazione del mese») e da «Stampa e
scarica» delle pagine della Sala (_pianificazione_sale.html)."""
import logging
import os
import threading
from datetime import date, datetime, time, timedelta
from io import BytesIO
from xml.sax.saxutils import escape

from flask import Blueprint, render_template, send_file
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.workbook.properties import CalcProperties
from sqlalchemy import select

import servizi
from comune import (EXCEL_BLU, EXCEL_GRIGIO, FORMATO_DATA, FORMATO_ORA, carattere_excel, imposta_stampa_excel, mese_da,
                    scarica_excel, stile_intestazione_excel, struttura_scelta, testo_excel, testo_pulito,
                    una_pagina_se_manca_poco)
from modelli import STATI_ATTIVI, Appuntamento, cartella_risorse

bp = Blueprint('report_sale', __name__)
_fornitore = None
_lucchetto = threading.Lock()

TIPO_SALA = 'SALA_OPERATORIA'
TITOLO = 'PIANIFICAZIONE MENSILE SALE OPERATORIE'
PRIMA_FASCIA, ULTIMA_FASCIA = 8, 19            # le fasce di ogni giorno: dalle 08:00 alle 19:00 (l'ultima fino alle 20)
INTESTAZIONI = ('DATA', 'GIORNO', 'FASCIA ORARIA', 'MEDICO')
SOTTO_SALA = 'TIPO DI INTERVENTO'
SALE_DEL_MODELLO = ('SALA OPERATORIA 1', 'SALA OPERATORIA 2', 'SALA OPERATORIA 3', 'SALA OPERATORIA 4')
LARGHEZZE = (12, 13, 15, 24)                   # A-D, come nel modello di Giovanni
LARGHEZZA_SALA = 27
RIGA_TESTA = 5                                 # la riga delle intestazioni; i giorni cominciano dalla 6
SEPARA = ' / '
TIPO_MANCANTE = 'tipo non indicato'
SENZA_CHIRURGO = 'senza chirurgo'
SPENTA = ' (spenta)'
RIGHE_MODELLO = 31 * 12                        # il modello vuoto: 31 giorni di 12 fasce (righe 6-377)
# i colori del modello: blu scuro per titolo e prime intestazioni, blu più chiaro per le sale, giorni a fondo alterno
BLU_SALE = '4472C4'
AZZURRO_GIORNO = 'EEF3FA'
GIALLO = 'FFF2CC'
_righina = Side(style='hair', color='9AA5AD')
_verticale = Side(style='thin', color='BFC9D4')
_spesso = Side(style='medium', color=EXCEL_BLU)
# il PDF: A3 orizzontale, margini in punti
MARGINE_LATO, MARGINE_SOPRA, MARGINE_SOTTO = 34, 44, 40
CORPO_PDF = 8


def collega(app, fornitore_sessione, lucchetto=None):
    global _fornitore, _lucchetto
    _fornitore = fornitore_sessione
    if lucchetto is not None:
        _lucchetto = lucchetto
    app.register_blueprint(bp)

    @app.context_processor
    def funzioni_report_sale():
        return {'nome_del_mese': nome_del_mese}


def ses():
    return _fornitore()


def nome_del_mese(g):
    """«dicembre 2026»."""
    return '%s %d' % (servizi.MESI[g.month - 1], g.year)


def nome_file(primo, cosa='compilata'):
    quando = primo.strftime('%Y-%m')
    if cosa == 'modello':
        return 'pianificazione-sale-operatorie-modello-%s.xlsx' % quando
    return 'pianificazione-sale-operatorie-%s.%s' % (quando, 'pdf' if cosa == 'pdf' else 'xlsx')


# ================================================================ i dati
def _fine_del_mese(primo):
    return (primo.replace(day=28) + timedelta(days=4)).replace(day=1) - timedelta(days=1)


def _ore_occupate(x, dal, al):
    """Gli inizi delle fasce (datetime all'ora piena) che l'intervento occupa anche solo in parte, fra dal e al
    (datetime). Un intervento senza durata (fine uguale all'inizio) occupa la fascia in cui comincia."""
    fine = max(x.fine, x.inizio + timedelta(minutes=1))
    t = max(x.inizio.replace(minute=0, second=0, microsecond=0), dal)
    fine = min(fine, al)
    while t < fine:
        yield t
        t += timedelta(hours=1)


def _tipo(x):
    return testo_pulito(x.prestazione.nome) if x.prestazione is not None and x.prestazione.nome else TIPO_MANCANTE


def _chirurgo(x):
    return testo_pulito(x.operatore.etichetta) if x.operatore is not None else SENZA_CHIRURGO


def pianificazione(ses, st, primo):
    """Il report del mese che contiene 'primo': le sale (colonne) e, giorno per giorno, le righe delle fasce con il
    medico e il testo di ogni sala. Solo testi: niente pazienti."""
    primo = primo.replace(day=1)
    ultimo = _fine_del_mese(primo)
    dal = datetime.combine(primo, time(0))
    al = datetime.combine(ultimo + timedelta(days=1), time(0))
    tutte = sorted((r for r in st.risorse if r.tipo == TIPO_SALA), key=lambda r: (r.ordine or 0, r.id))
    ids = [r.id for r in tutte]
    interventi = ses.scalars(select(Appuntamento).where(
        Appuntamento.risorsa_id.in_(ids), Appuntamento.stato.in_(STATI_ATTIVI), Appuntamento.inizio < al,
        (Appuntamento.fine > dal) | (Appuntamento.inizio >= dal))
        .order_by(Appuntamento.inizio, Appuntamento.id)).all() if ids else []
    fasce = {}                                     # (giorno, ora) -> interventi che occupano quella fascia
    for x in interventi:
        for t in _ore_occupate(x, dal, al):
            fasce.setdefault((t.date(), t.hour), []).append(x)
    con_interventi = {x.risorsa_id for v in fasce.values() for x in v}
    sale = [r for r in tutte if r.attiva or r.id in con_interventi]
    colonna = {r.id: k for k, r in enumerate(sale)}
    ore_del_giorno = {}
    for g, h in fasce:
        ore_del_giorno.setdefault(g, set()).add(h)
    giorni = []
    g = primo
    while g <= ultimo:
        ore = ore_del_giorno.get(g, set())
        righe = []
        for h in range(min([PRIMA_FASCIA] + list(ore)), max([ULTIMA_FASCIA] + list(ore)) + 1):
            voci = sorted(fasce.get((g, h), []), key=lambda x: (x.inizio, colonna[x.risorsa_id], x.id))
            chirurghi = []
            for x in voci:
                chi = x.operatore_id if x.operatore is not None else None
                if chi not in chirurghi:
                    chirurghi.append(chi)
            con_chirurgo = len(chirurghi) > 1
            nomi = {(x.operatore_id if x.operatore is not None else None): _chirurgo(x) for x in voci}
            medici = [nomi[chi] for chi in chirurghi if chi is not None]
            celle = []
            for r in sale:
                qui = sorted((x for x in voci if x.risorsa_id == r.id), key=lambda x: (x.inizio, x.id))
                celle.append(SEPARA.join(_tipo(x) + (' (%s)' % _chirurgo(x) if con_chirurgo else '') for x in qui))
            righe.append({'ora': time(h), 'medico': SEPARA.join(medici), 'celle': celle})
        giorni.append({'data': g, 'giorno': servizi.GIORNI[g.weekday()], 'righe': righe})
        g += timedelta(days=1)
    return {'primo': primo, 'ultimo': ultimo, 'struttura': st,
            'sale': [{'nome': testo_pulito(r.nome) + ('' if r.attiva else SPENTA), 'attiva': r.attiva} for r in sale],
            'giorni': giorni, 'interventi': len(interventi)}


def frase_senza_sale(piano):
    return ('Nessuna sala operatoria in %s: la struttura non ha stanze di tipo «Sala operatoria» attive e nel mese '
            'non ci sono interventi. Il tipo della stanza si sceglie in Configura → Anagrafiche.'
            % testo_pulito(piano['struttura'].nome))


def riga_legenda():
    return ('Compilato dal programma con gli interventi dell\'agenda della sala operatoria (prenotati, confermati o '
            'arrivati; i disdetti e i non presentati no). MEDICO: i chirurghi che operano in quella fascia. Nelle colonne '
            'delle sale il TIPO DI INTERVENTO; con più chirurghi nella fascia, il chirurgo fra parentesi.')


def riga_compilato(piano, adesso):
    return 'Struttura: %s · compilato dal Gestionale Agende il %s alle %s' % (
        testo_pulito(piano['struttura'].nome), adesso.strftime('%d/%m/%Y'), adesso.strftime('%H:%M'))


# ================================================================ Excel
def _testata(ws, nomi_sale, mese, anno, nota_riga2, nota_riga3, gialle):
    """Righe 1-5 come nel modello: il titolo sulla fascia blu, MESE e ANNO, la riga d'istruzioni e le intestazioni
    (senza sale nessuna intestazione: il foglio dice solo perché è vuoto). Il titolo prende tutte le colonne della
    tabella, almeno cinque (A-E: la riga 2 ha MESE, ANNO e la nota in E)."""
    colonne = max(4 + len(nomi_sale), 5)
    ultima = get_column_letter(colonne)
    c = ws.cell(1, 1, TITOLO)
    c.font = carattere_excel(size=16, bold=True, color='FFFFFF')
    c.fill = PatternFill('solid', fgColor=EXCEL_BLU)
    c.alignment = Alignment(horizontal='center', vertical='center')
    ws.merge_cells('A1:%s1' % ultima)
    ws.row_dimensions[1].height = 30
    for col, etichetta, valore in ((1, 'MESE', mese), (3, 'ANNO', anno)):
        e = ws.cell(2, col, etichetta)
        e.font = carattere_excel(size=11, bold=True, color=EXCEL_BLU)
        e.alignment = Alignment(horizontal='right', vertical='center')
        v = ws.cell(2, col + 1, valore)
        v.font = carattere_excel(size=11, bold=True)
        v.alignment = Alignment(horizontal='center', vertical='center')
        v.fill = PatternFill('solid', fgColor=GIALLO if gialle else AZZURRO_GIORNO)
        v.border = Border(bottom=_spesso)
    n = ws.cell(2, 5, testo_excel(nota_riga2))
    n.font = carattere_excel(size=9, italic=True, color=EXCEL_GRIGIO)
    n.alignment = Alignment(horizontal='center', vertical='center', wrap_text=True)
    if colonne > 5:
        ws.merge_cells('E2:%s2' % ultima)
    # la nota va a capo se le colonne delle sale sono poche (una sala: 27 caratteri, circa 32 a 9 punti)
    ws.row_dimensions[2].height = max(20, 12 * -(-len(nota_riga2) // (32 * (colonne - 4))) + 4)
    n = ws.cell(3, 1, testo_excel(nota_riga3))
    n.font = carattere_excel(size=9, italic=True, color=EXCEL_GRIGIO)
    n.alignment = Alignment(vertical='center', wrap_text=True)
    ws.merge_cells('A3:%s3' % ultima)
    ws.row_dimensions[3].height = 26
    for k, largo in enumerate(list(LARGHEZZE) + [LARGHEZZA_SALA] * (colonne - 4), start=1):
        ws.column_dimensions[get_column_letter(k)].width = largo
    if not nomi_sale:
        return colonne
    for k, testo in enumerate(INTESTAZIONI, start=1):
        stile_intestazione_excel(ws.cell(RIGA_TESTA, k), testo)
    for k, nome in enumerate(nomi_sale, start=5):
        c = stile_intestazione_excel(ws.cell(RIGA_TESTA, k), '%s\n%s' % (nome.upper(), SOTTO_SALA))
        c.fill = PatternFill('solid', fgColor=BLU_SALE)
    ws.row_dimensions[RIGA_TESTA].height = 32
    return colonne


def _bordo(col, colonne, ultima_del_giorno):
    return Border(left=_spesso if col == 1 else _verticale, right=_spesso if col == colonne else _verticale,
                  top=_righina, bottom=_spesso if ultima_del_giorno else _righina)


def _stile_riga(ws, riga, colonne, giorno_pari, ultima_del_giorno):
    fondo = PatternFill('solid', fgColor=AZZURRO_GIORNO) if not giorno_pari else None
    for col in range(1, colonne + 1):
        c = ws.cell(riga, col)
        c.border = _bordo(col, colonne, ultima_del_giorno)
        c.font = carattere_excel(size=9)
        if fondo is not None:
            c.fill = fondo
        c.alignment = Alignment(horizontal='center' if col <= 3 else 'left', vertical='center', wrap_text=col > 3)
    ws.cell(riga, 1).number_format = FORMATO_DATA
    ws.cell(riga, 3).number_format = FORMATO_ORA


def _altezza(testi):
    """Una riga di testo ogni 34 caratteri circa (una colonna larga 27 con caratteri da 9 punti; il medico, larga 24, 30),
    12 punti a riga: con LibreOffice e con Excel il testo va a capo più o meno lì."""
    righe = 1
    for k, t in enumerate(testi):
        per_riga = 30 if k == 0 else 34            # il medico ha la colonna più stretta
        righe = max(righe, sum(max(1, -(-len(pezzo) // per_riga)) for pezzo in str(t or '').split('\n')))
    return max(15, 12 * righe + 3)


def _stampa(ws, st, primo, righe_titolo):
    imposta_stampa_excel(ws, True, righe_titolo, None, st, 'pianificazione sale operatorie · ' + nome_del_mese(primo))
    ws.page_setup.paperSize = ws.PAPERSIZE_A3      # come nel modello: A3 orizzontale


def libro_compilato(piano, adesso=None):
    """L'Excel compilato: il foglio «Programmazione mensile» con il mese del piano, e le «Istruzioni»."""
    adesso = adesso or datetime.now()
    st, primo = piano['struttura'], piano['primo']
    wb = Workbook()
    ws = wb.active
    ws.title = 'Programmazione mensile'
    nomi = [s['nome'] for s in piano['sale']]
    colonne = _testata(ws, nomi, primo.month, primo.year, riga_compilato(piano, adesso), riga_legenda(), False)
    if not nomi:
        c = ws.cell(RIGA_TESTA, 1, testo_excel(frase_senza_sale(piano)))
        c.font = carattere_excel(size=11, bold=True, color=EXCEL_BLU)
        c.alignment = Alignment(wrap_text=True, vertical='top')
        ws.merge_cells('A%d:%s%d' % (RIGA_TESTA, get_column_letter(colonne), RIGA_TESTA))
        ws.row_dimensions[RIGA_TESTA].height = 48
        _stampa(ws, st, primo, None)
    else:
        riga = RIGA_TESTA + 1
        for n, giorno in enumerate(piano['giorni']):
            for k, r in enumerate(giorno['righe']):
                valori = [giorno['data'], giorno['giorno'], r['ora'], r['medico']] + r['celle']
                for col, v in enumerate(valori, start=1):
                    ws.cell(riga, col, testo_excel(v) if v != '' else None)
                _stile_riga(ws, riga, colonne, n % 2 == 0, k == len(giorno['righe']) - 1)
                ws.row_dimensions[riga].height = _altezza(valori[3:])
                riga += 1
        ws.auto_filter.ref = 'A%d:%s%d' % (RIGA_TESTA, get_column_letter(colonne), riga - 1)
        ws.freeze_panes = 'A%d' % (RIGA_TESTA + 1)
        _stampa(ws, st, primo, '%d:%d' % (RIGA_TESTA, RIGA_TESTA))
    _istruzioni(wb, st, primo, istruzioni_compilato(piano))
    wb.active = 0
    return wb


def libro_modello(st, primo, nomi_sale=None):
    """Il modello vuoto di Giovanni: mese e anno nelle celle gialle, date, giorni e fasce calcolati dalle formule per
    31 giorni (i giorni che il mese non ha restano vuoti), le colonne delle sale da compilare a mano. Le sale sono quelle
    attive della struttura, o le quattro del modello se non ce ne sono."""
    primo = primo.replace(day=1)
    nomi = [testo_pulito(x) for x in (nomi_sale or [])] or list(SALE_DEL_MODELLO)
    wb = Workbook()
    wb.calculation = CalcProperties(fullCalcOnLoad=True)      # Excel ricalcola le formule appena apre il file
    ws = wb.active
    ws.title = 'Programmazione mensile'
    colonne = _testata(ws, nomi, primo.month, primo.year, 'Modificare mese e anno nelle celle gialle.',
                       'Inserire il medico nella colonna MEDICO. Nelle colonne delle sale indicare il TIPO DI INTERVENTO '
                       'previsto per ciascuna fascia oraria.', True)
    prima = RIGA_TESTA + 1
    for k in range(RIGHE_MODELLO):
        riga = prima + k
        ws.cell(riga, 1, '=IF(INT((ROW()-%d)/12)+1<=DAY(EOMONTH(DATE($D$2,$B$2,1),0)),DATE($D$2,$B$2,1)'
                         '+INT((ROW()-%d)/12),"")' % (prima, prima))
        ws.cell(riga, 2, '=IF(A%d="","",A%d)' % (riga, riga))
        ws.cell(riga, 3, '=IF(A%d="","",TIME(%d+MOD(ROW()-%d,12),0,0))' % (riga, PRIMA_FASCIA, prima))
        _stile_riga(ws, riga, colonne, (k // 12) % 2 == 0, k % 12 == 11)
        ws.cell(riga, 2).number_format = '[$-410]dddd'
        ws.row_dimensions[riga].height = 18
    ultima = prima + RIGHE_MODELLO - 1
    ws.auto_filter.ref = 'A%d:%s%d' % (RIGA_TESTA, get_column_letter(colonne), ultima)
    ws.freeze_panes = 'A%d' % prima
    _stampa(ws, st, primo, '%d:%d' % (RIGA_TESTA, RIGA_TESTA))
    _istruzioni(wb, st, primo, ISTRUZIONI_MODELLO)
    wb.active = 0
    return wb


ISTRUZIONI_MODELLO = (
    'Modificare MESE e ANNO nelle celle gialle del foglio Programmazione mensile.',
    'Il calendario si aggiorna automaticamente per tutti i giorni del mese, domeniche comprese.',
    'Ogni giorno comprende le fasce orarie dalle 08:00 alle 19:00, una fascia per riga.',
    'Inserire il nome del medico nella colonna MEDICO.',
    'Inserire il tipo di intervento nella colonna della sala operatoria in cui è programmato.',
    'La stampa è impostata in formato A3 orizzontale, con intestazioni ripetute su ogni pagina.',
)


def istruzioni_compilato(piano):
    return (
        'Questo file lo fa il Gestionale Agende dagli interventi dell\'agenda della sala operatoria di %s, per %s: non '
        'serve compilarlo. Per un altro mese si scarica di nuovo dal programma (mese e anno qui non si cambiano).'
        % (testo_pulito(piano['struttura'].nome), nome_del_mese(piano['primo'])),
        'Ci sono tutti i giorni del mese, domeniche comprese; ogni giorno ha le fasce orarie dalle 08:00 alle 19:00, una '
        'fascia per riga. Un intervento prima delle 08:00 o dopo le 20:00 aggiunge a quel giorno le fasce che servono.',
        'Nelle colonne delle sale c\'è il TIPO DI INTERVENTO di ogni intervento che occupa quella fascia, anche solo in '
        'parte; più interventi nella stessa sala e fascia sono separati da « / ».',
        'MEDICO: i chirurghi che operano in quella fascia, separati da « / »; quando sono più d\'uno, nella cella della '
        'sala c\'è anche il chirurgo fra parentesi.',
        'Contano gli interventi prenotati, confermati o arrivati; i disdetti e i non presentati no. Non ci sono i dati dei '
        'pazienti: per quelli c\'è la lista operatoria del giorno, nella pagina Sala.',
        'La stampa è impostata in formato A3 orizzontale, con intestazioni ripetute su ogni pagina. Il modello vuoto, da '
        'compilare a mano, si scarica dalla stessa voce.',
    )


def _istruzioni(wb, st, primo, punti):
    ws = wb.create_sheet('Istruzioni')
    c = ws.cell(1, 1, 'ISTRUZIONI PER L\'UTILIZZO')
    c.font = carattere_excel(size=13, bold=True, color='FFFFFF')
    c.fill = PatternFill('solid', fgColor=EXCEL_BLU)
    c.alignment = Alignment(vertical='center')
    ws.merge_cells('A1:B1')
    ws.row_dimensions[1].height = 24
    ws.column_dimensions['A'].width = 5
    ws.column_dimensions['B'].width = 110
    for k, testo in enumerate(punti, start=1):
        riga = k + 2
        n = ws.cell(riga, 1, '%d.' % k)
        n.font = carattere_excel(size=11, bold=True, color=EXCEL_BLU)
        n.alignment = Alignment(horizontal='right', vertical='top')
        t = ws.cell(riga, 2, testo_excel(testo))
        t.font = carattere_excel(size=11)
        t.alignment = Alignment(wrap_text=True, vertical='top')
        ws.row_dimensions[riga].height = 16 * max(1, -(-len(testo) // 120)) + 6
    imposta_stampa_excel(ws, False, None, None, st, 'istruzioni · ' + nome_del_mese(primo))
    una_pagina_se_manca_poco(ws, len(punti) + 2, True)
    return ws


# ================================================================ PDF
_caratteri = {}
_lucchetto_caratteri = threading.Lock()
CARATTERI_PDF = {'testo': ('Inter', 'Inter-Regular.ttf'), 'grassetto': ('Inter-Bold', 'Inter-Bold.ttf'),
                 'titolo': ('Manrope-Bold', 'Manrope-Bold.ttf')}
DI_RISERVA = {'testo': 'Helvetica', 'grassetto': 'Helvetica-Bold', 'titolo': 'Helvetica-Bold'}


def cartella_caratteri():
    return os.path.join(cartella_risorse(), 'dati', 'caratteri')


def caratteri_pdf():
    """I nomi dei caratteri registrati in reportlab, una volta sola: Inter e Manrope da dati/caratteri. Se un file
    mancasse (non deve: l'eseguibile li porta dentro, prove_installato.py lo controlla) il PDF si fa lo stesso, con
    l'Helvetica del PDF, e il programma lo scrive nel registro."""
    with _lucchetto_caratteri:
        if _caratteri:
            return dict(_caratteri)
        from reportlab.pdfbase import pdfmetrics
        from reportlab.pdfbase.ttfonts import TTFont
        for ruolo, (nome, file) in CARATTERI_PDF.items():
            try:
                pdfmetrics.registerFont(TTFont(nome, os.path.join(cartella_caratteri(), file)))
                _caratteri[ruolo] = nome
            except Exception:                                      # noqa: BLE001 - mai un PDF mancato per un carattere
                logging.getLogger(__name__).exception('carattere del PDF non caricato: %s', file)
                _caratteri[ruolo] = DI_RISERVA[ruolo]
        return dict(_caratteri)


def larghezze_pdf(n_sale, larghezza_utile):
    """Le larghezze delle colonne nel PDF, in punti: le stesse proporzioni dell'Excel, su tutta la pagina."""
    unita = list(LARGHEZZE) + [LARGHEZZA_SALA] * n_sale
    passo = larghezza_utile / float(sum(unita))
    return [u * passo for u in unita]


def _colore(esadecimale):
    from reportlab.lib import colors
    return colors.HexColor('#' + esadecimale)


def documento_pdf(piano, adesso=None):
    """Il PDF del report: i byte. A3 orizzontale; la riga delle intestazioni si ripete in ogni pagina; un giorno non si
    divide fra due pagine; in testa struttura e mese, in fondo la società (o la struttura) e «Pagina X di Y»."""
    from reportlab.lib.enums import TA_CENTER
    from reportlab.lib.pagesizes import A3, landscape
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.pdfgen import canvas
    from reportlab.platypus import LongTable, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

    adesso = adesso or datetime.now()
    car = caratteri_pdf()
    st, primo = piano['struttura'], piano['primo']
    pagina = landscape(A3)
    utile = pagina[0] - 2 * MARGINE_LATO
    blu, grigio = _colore(EXCEL_BLU), _colore(EXCEL_GRIGIO)
    normale = ParagraphStyle('cella', fontName=car['testo'], fontSize=CORPO_PDF, leading=CORPO_PDF + 2)
    testa = ParagraphStyle('testa', fontName=car['grassetto'], fontSize=CORPO_PDF, leading=CORPO_PDF + 2,
                           alignment=TA_CENTER, textColor=_colore('FFFFFF'))
    nota = ParagraphStyle('nota', fontName=car['testo'], fontSize=9, leading=12, textColor=grigio)
    titolo = ParagraphStyle('titolo', fontName=car['titolo'], fontSize=17, leading=21, alignment=TA_CENTER,
                            textColor=_colore('FFFFFF'))
    nome_st = testo_pulito(st.nome)
    societa = testo_pulito(getattr(st, 'societa', '') or '') or nome_st

    storia = []
    fascia = Table([[Paragraph(escape(TITOLO), titolo)]], colWidths=[utile])
    fascia.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, -1), blu), ('TOPPADDING', (0, 0), (-1, -1), 6),
                                ('BOTTOMPADDING', (0, 0), (-1, -1), 8)]))
    storia.append(fascia)
    storia.append(Spacer(1, 6))
    mese_anno = Table([[Paragraph('<font name="%s" color="#%s">MESE</font> %d &#160;&#160; <font name="%s" color="#%s">'
                                  'ANNO</font> %d' % (car['grassetto'], EXCEL_BLU, primo.month, car['grassetto'],
                                                       EXCEL_BLU, primo.year), ParagraphStyle(
                                      'mese', fontName=car['grassetto'], fontSize=11, leading=14)),
                        Paragraph(escape(riga_compilato(piano, adesso)), nota)]], colWidths=[utile * 0.25, utile * 0.75])
    mese_anno.setStyle(TableStyle([('VALIGN', (0, 0), (-1, -1), 'MIDDLE'), ('LEFTPADDING', (0, 0), (-1, -1), 0)]))
    storia.append(mese_anno)
    storia.append(Paragraph(escape(riga_legenda()), nota))
    storia.append(Spacer(1, 8))
    nomi = [s['nome'] for s in piano['sale']]
    if not nomi:
        storia.append(Paragraph(escape(frase_senza_sale(piano)), ParagraphStyle(
            'vuoto', fontName=car['grassetto'], fontSize=12, leading=16, textColor=blu)))
    else:
        dati = [[Paragraph(escape(t), testa) for t in INTESTAZIONI] +
                [Paragraph('%s<br/>%s' % (escape(n.upper()), SOTTO_SALA), testa) for n in nomi]]
        comandi = [('FONT', (0, 0), (-1, -1), car['testo'], CORPO_PDF),
                   ('VALIGN', (0, 0), (-1, -1), 'TOP'), ('ALIGN', (0, 1), (2, -1), 'CENTER'),
                   ('LEFTPADDING', (0, 0), (-1, -1), 3), ('RIGHTPADDING', (0, 0), (-1, -1), 3),
                   ('TOPPADDING', (0, 0), (-1, -1), 2), ('BOTTOMPADDING', (0, 0), (-1, -1), 2),
                   ('BACKGROUND', (0, 0), (3, 0), blu), ('BACKGROUND', (4, 0), (-1, 0), _colore(BLU_SALE)),
                   ('VALIGN', (0, 0), (-1, 0), 'MIDDLE'),
                   ('INNERGRID', (0, 0), (-1, -1), 0.25, _colore('BFC9D4')),
                   ('BOX', (0, 0), (-1, -1), 1.2, blu)]
        riga = 1
        for n, giorno in enumerate(piano['giorni']):
            da = riga
            for r in giorno['righe']:
                dati.append([giorno['data'].strftime('%d/%m/%Y'), giorno['giorno'], r['ora'].strftime('%H:%M'),
                             Paragraph(escape(r['medico']), normale)] +
                            [Paragraph(escape(c), normale) for c in r['celle']])
                riga += 1
            a = riga - 1
            if n % 2:
                comandi.append(('BACKGROUND', (0, da), (-1, a), _colore(AZZURRO_GIORNO)))
            comandi.append(('LINEBELOW', (0, a), (-1, a), 1.2, blu))
            comandi.append(('NOSPLIT', (0, da), (-1, a)))      # un giorno non si divide fra due pagine
        tabella = LongTable(dati, colWidths=larghezze_pdf(len(nomi), utile), repeatRows=1)
        tabella.setStyle(TableStyle(comandi))
        storia.append(tabella)

    testata = '%s · pianificazione sale operatorie · %s' % (nome_st, nome_del_mese(primo))

    class Tela(canvas.Canvas):
        """Il «Pagina X di Y»: le pagine si tengono da parte e testata e piede si scrivono alla fine, quando si sa quante
        sono (come il pie' di pagina degli Excel)."""

        def __init__(self, *a, **k):
            canvas.Canvas.__init__(self, *a, **k)
            self._pagine = []

        def showPage(self):
            self._pagine.append(dict(self.__dict__))
            self._startPage()

        def save(self):
            totale = len(self._pagine)
            for stato in self._pagine:
                self.__dict__.update(stato)
                self.setFont(car['testo'], 8)
                self.setFillColor(grigio)
                self.drawCentredString(pagina[0] / 2.0, pagina[1] - 24, testata)
                self.drawString(MARGINE_LATO, 20, societa)
                self.drawRightString(pagina[0] - MARGINE_LATO, 20, 'Pagina %d di %d' % (self._pageNumber, totale))
                canvas.Canvas.showPage(self)
            canvas.Canvas.save(self)

    uscita = BytesIO()
    documento = SimpleDocTemplate(uscita, pagesize=pagina, leftMargin=MARGINE_LATO, rightMargin=MARGINE_LATO,
                                  topMargin=MARGINE_SOPRA, bottomMargin=MARGINE_SOTTO,
                                  title='Pianificazione mensile sale operatorie · %s · %s' % (nome_st, nome_del_mese(primo)),
                                  author='Gestionale Agende', creator='Gestionale Agende', subject=nome_st)
    documento.build(storia, canvasmaker=Tela)
    uscita.seek(0)
    return uscita


# ============================================================== pagine
def _mese_e_struttura(aaaamm):
    s = ses()
    st, _ = struttura_scelta(s)
    primo, _ = mese_da(aaaamm)
    return s, st, primo


@bp.route('/esportazioni/pianificazione-sale/<aaaamm>/compilata.xlsx')
def compilata_excel(aaaamm):
    s, st, primo = _mese_e_struttura(aaaamm)
    if st is None:
        return render_template('da_configurare.html'), 200
    return scarica_excel(libro_compilato(pianificazione(s, st, primo)), nome_file(primo))


@bp.route('/esportazioni/pianificazione-sale/<aaaamm>/compilata.pdf')
def compilata_pdf(aaaamm):
    s, st, primo = _mese_e_struttura(aaaamm)
    if st is None:
        return render_template('da_configurare.html'), 200
    return send_file(documento_pdf(pianificazione(s, st, primo)), mimetype='application/pdf', as_attachment=True,
                     download_name=nome_file(primo, 'pdf'))


@bp.route('/esportazioni/pianificazione-sale/<aaaamm>/modello.xlsx')
def modello_excel(aaaamm):
    s, st, primo = _mese_e_struttura(aaaamm)
    if st is None:
        return render_template('da_configurare.html'), 200
    return scarica_excel(libro_modello(st, primo, nomi_del_modello(st)), nome_file(primo, 'modello'))


def nomi_del_modello(st):
    """Le sale del modello vuoto: quelle attive della struttura, nel loro ordine."""
    return [r.nome for r in sorted((r for r in st.risorse if r.tipo == TIPO_SALA and r.attiva),
                                   key=lambda r: (r.ordine or 0, r.id))]
