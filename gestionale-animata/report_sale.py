# -*- coding: utf-8 -*-
"""Pianificazione mensile sale operatorie (dalla 1.12.8, richiesta di Giovanni del 28/11/2026: «inserisci anche questo
altro report da poter scaricare»). Dalla 1.12.9 anche del giorno e della settimana (Giovanni, 5/12/2026: «Il report appena
aggiunto deve essere settimanale e giornaliero»): lo stesso report, con le stesse righe e lo stesso aspetto, per un giorno
o per una settimana dal lunedì alla domenica (vedi PERIODI, intervallo e la fine di questo commento).

Il report è il modello Excel di Giovanni, «Pianificazione mensile sale operatorie»: un foglio per il mese, con tutti i
giorni (domeniche comprese), per ogni giorno le fasce di un'ora dalle 08:00 alle 19:00, la colonna MEDICO e una
colonna per ogni sala operatoria con il TIPO DI INTERVENTO. Qui si scarica in tre modi, per struttura e mese:

1. l'Excel COMPILATO dal programma, con lo stesso aspetto del modello: in ogni fascia e sala il tipo di intervento (la
   prestazione) degli interventi attivi che occupano quell'ora anche solo in parte (mai i disdetti e i non presentati,
   come ambulatori.interventi_attivi); MEDICO = i chirurghi che operano in quella fascia, in ordine alfabetico (così
   nel filtro della colonna ogni gruppo di chirurghi è scritto in un modo solo: revisione del 28/11), separati da
   « / »; più interventi nella stessa sala e fascia, i tipi separati da « / », nell'ordine in cui cominciano; con più
   chirurghi nella fascia, nella cella della sala anche il chirurgo fra parentesi, così si capisce chi opera dove. Un
   intervento che comincia prima delle 08:00 o finisce dopo le 20:00 aggiunge a quel giorno le fasce che servono (dalla
   prima ora occupata alla 19:00, o dalla 08:00 all'ultima), così nessun intervento si perde; i minuti dopo la
   mezzanotte stanno nelle fasce del giorno dopo. Le fasce sono ore dell'orologio: la notte del cambio dell'ora di
   ottobre la fascia 02:00 vale per tutte e due le ore 02:00-03:00. Le sale sono quelle attive della struttura più
   quelle spente che nel mese hanno interventi (con «(spenta)»). Mai nomi o dati dei pazienti: per quelli c'è la lista
   operatoria del giorno. In stampa un giorno non si divide fra due pagine (interruzioni di pagina alla fine dei
   giorni, con la scala fissa: Excel le ignora con «Adatta a»), come nel PDF; solo un giorno più alto di una pagina
   continua nella pagina dopo.
2. Il MODELLO VUOTO, come quello di Giovanni: mese e anno nelle celle gialle, le date, i giorni e le fasce calcolati
   dalle formule, da compilare a mano. I nomi dei giorni non usano TEXT(…;"dddd") come nel modello (il codice «dddd» lo
   capisce solo un Excel in inglese: in italiano sarebbe «gggg») ma il formato della cella, «[$-410]dddd», che scrive il
   giorno in italiano in ogni Excel e in LibreOffice.
3. Il PDF dello stesso report (A3 orizzontale, intestazioni ripetute su ogni pagina, «Pagina X di Y»), con reportlab e i
   caratteri del programma (Inter e Manrope, in dati/caratteri, scritti da strumenti/genera_caratteri_pdf.py). Un
   giorno sta in una pagina sola quando ci sta; uno più alto di una pagina si divide (prima il PDF non si faceva:
   revisione del 28/11), e una riga sola più alta di una pagina si divide anche lei. Le lettere che i caratteri non
   hanno (→, ≥, μ, il greco, il cirillico…) diventano un segno simile che c'è (›, >=, µ) o «?», mai un buco
   (lettere_pdf).

Perché reportlab: è Python puro (dalla 4.0), funziona senza rete e dentro l'eseguibile, e ha i grafici
(reportlab.graphics.charts: barre, linee, torte, con le legende) disegnati direttamente nel PDF, senza matplotlib: è
quello che servirà a «Statistiche e report» (M5, i PDF con i grafici). fpdf2 i grafici non li ha.

Gli indirizzi del mese stanno sotto /esportazioni/pianificazione-sale/<aaaa-mm>/ (compilata.xlsx, compilata.pdf,
modello.xlsx), quelli del giorno e della settimana sotto /esportazioni/pianificazione-sale/<giorno|settimana>/<aaaa-mm-gg>/
(compilata.xlsx, compilata.pdf: la settimana è quella che contiene il giorno), con ?struttura=. Il giorno si stampa in A4
orizzontale (una giornata ci sta; con più di quattro sale in A3: in_a3), la settimana e il mese in A3 orizzontale, come il
modello di Giovanni; il modello vuoto
c'è solo per il mese. Si scaricano dalla pagina Esportazioni in Excel (la parte «Pianificazione delle sale operatorie», con
il giorno, la settimana e il mese della data scelta) e da «Stampa e scarica» delle pagine della Sala
(_pianificazione_sale.html)."""
import logging
import os
import threading
import unicodedata
from datetime import date, datetime, time, timedelta
from io import BytesIO
from xml.sax.saxutils import escape

from flask import Blueprint, abort, render_template, send_file
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.workbook.properties import CalcProperties
from openpyxl.worksheet.pagebreak import Break
from sqlalchemy import select

import servizi
from comune import (EXCEL_BLU, EXCEL_GRIGIO, FORMATO_DATA, FORMATO_ORA, carattere_excel, data_da, imposta_stampa_excel,
                    mese_da,
                    scarica_excel, stile_intestazione_excel, struttura_scelta, testo_excel, testo_pulito,
                    una_pagina_se_manca_poco)
from modelli import STATI_ATTIVI, Appuntamento, cartella_risorse

bp = Blueprint('report_sale', __name__)
_fornitore = None
_lucchetto = threading.Lock()

TIPO_SALA = 'SALA_OPERATORIA'
TITOLO = 'PIANIFICAZIONE MENSILE SALE OPERATORIE'
# i periodi (dalla 1.12.9): il giorno, la settimana dal lunedì alla domenica, il mese. Tutto il resto è uguale
PERIODI = ('giorno', 'settimana', 'mese')
TITOLI = {'giorno': 'PIANIFICAZIONE GIORNALIERA SALE OPERATORIE', 'settimana': 'PIANIFICAZIONE SETTIMANALE SALE OPERATORIE',
          'mese': TITOLO}
FOGLI = {'giorno': 'Programmazione giornaliera', 'settimana': 'Programmazione settimanale',
         'mese': 'Programmazione mensile'}
NEL_PERIODO = {'giorno': 'quel giorno', 'settimana': 'nella settimana', 'mese': 'nel mese'}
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
# l'Excel stampato: A3 orizzontale in punti; una colonna larga 1 in Excel sono 7 pixel (Calibri 11), cioè 5,25 punti, in
# LibreOffice circa 5,5: qui 5,6, per stare larghi con tutti e due; una riga di Excel non va oltre i 409 punti (Excel non
# ne accetta di più alte)
A3_LARGO, A3_ALTO = 1190.55, 841.89
A4_LARGO, A4_ALTO = 841.89, 595.28              # il giorno (dalla 1.12.9): A4 orizzontale
# il giorno va in A4 fino a quattro sale (come il modello di Giovanni); con più sale le colonne in un A4 sarebbero troppo
# strette (la data non ci sta più nella sua colonna del PDF, l'Excel scenderebbe sotto il 70%) e va in A3, come la
# settimana e il mese. Come il planning del giorno, che sceglie il verso dalla larghezza della tabella
SALE_IN_A4 = 4
PUNTI_PER_UNITA = 5.6
RIGA_MASSIMA = 409
# quanti caratteri in corsivo da 9 punti entrano in un'unità di larghezza di colonna: con LibreOffice e Calibri (o Carlito,
# che ha le stesse misure) circa 1,5; qui 1,35, per stare larghi (le parole vanno a capo intere)
CARATTERI_PER_UNITA = 1.35


def collega(app, fornitore_sessione, lucchetto=None):
    global _fornitore, _lucchetto
    _fornitore = fornitore_sessione
    if lucchetto is not None:
        _lucchetto = lucchetto
    app.register_blueprint(bp)

    @app.context_processor
    def funzioni_report_sale():
        return {'nome_del_mese': nome_del_mese, 'quando_sale': quando_sale, 'file_sale': file_sale}


def ses():
    return _fornitore()


def nome_del_mese(g):
    """«dicembre 2026»."""
    return '%s %d' % (servizi.MESI[g.month - 1], g.year)


def intervallo(periodo, g):
    """Il primo e l'ultimo giorno del periodo che contiene g: il giorno stesso, la settimana dal lunedì alla domenica, o
    il mese."""
    if periodo == 'giorno':
        return g, g
    if periodo == 'settimana':
        lunedi = g - timedelta(days=g.weekday())
        return lunedi, lunedi + timedelta(days=6)
    primo = g.replace(day=1)
    return primo, _fine_del_mese(primo)


def nome_del_periodo(periodo, primo, ultimo):
    """«sabato 5 dicembre 2026», «dal 30 novembre al 6 dicembre 2026» (con gli articoli di servizi: «dall'8»),
    «dicembre 2026»."""
    if periodo == 'giorno':
        return servizi.etichetta_giorno(primo)
    if periodo == 'settimana':
        mese = lambda g: servizi.MESI[g.month - 1]       # noqa: E731
        if primo.year != ultimo.year:
            return '%s %s %d %s %s %d' % (servizi.dal_giorno(primo.day), mese(primo), primo.year,
                                          servizi.al_giorno(ultimo.day), mese(ultimo), ultimo.year)
        if primo.month != ultimo.month:
            return '%s %s %s %s %d' % (servizi.dal_giorno(primo.day), mese(primo), servizi.al_giorno(ultimo.day),
                                       mese(ultimo), ultimo.year)
        return '%s %s %s %d' % (servizi.dal_giorno(primo.day), servizi.al_giorno(ultimo.day), mese(ultimo), ultimo.year)
    return nome_del_mese(primo)


def in_a3(periodo, n_sale):
    """True se il report va in A3 orizzontale: la settimana e il mese sempre, il giorno con più di SALE_IN_A4 sale."""
    return periodo != 'giorno' or n_sale > SALE_IN_A4


def quando_sale(periodo, g):
    """Il periodo che contiene g, scritto per le pagine (Esportazioni, «Stampa e scarica» della Sala)."""
    return nome_del_periodo(periodo, *intervallo(periodo, g))


def file_sale(periodo, g, cosa='compilata'):
    """Il nome del file del periodo che contiene g, per l'attributo download dei collegamenti."""
    return nome_file(intervallo(periodo, g)[0], cosa, periodo)


def nome_file(primo, cosa='compilata', periodo='mese'):
    """I nomi dei file: del mese come dalla 1.12.8 («…-2026-12.xlsx»), del giorno e della settimana con la data del
    giorno o del lunedì («…-giorno-2026-12-05.pdf», «…-settimana-2026-11-30.xlsx»)."""
    if periodo != 'mese':
        return 'pianificazione-sale-operatorie-%s-%s.%s' % (periodo, primo.isoformat(), 'pdf' if cosa == 'pdf' else 'xlsx')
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


def ordine_dei_nomi(nome):
    """La chiave dell'ordine alfabetico dei chirurghi in MEDICO: senza accenti e senza maiuscole («Èrcoli» con le E)."""
    return (''.join(c for c in unicodedata.normalize('NFKD', nome) if not unicodedata.combining(c)).casefold(), nome)


def pianificazione(ses, st, primo, periodo='mese'):
    """Il report del periodo che contiene 'primo' (il mese; dalla 1.12.9 anche il giorno o la settimana): le sale
    (colonne) e, giorno per giorno, le righe delle fasce con il medico e il testo di ogni sala. Solo testi: niente
    pazienti. Le righe di un giorno sono le stesse in ogni periodo che lo contiene; le sale spente entrano se hanno
    interventi nel periodo."""
    primo, ultimo = intervallo(periodo, primo)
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
            # in ordine alfabetico, sempre lo stesso: con l'ordine d'inizio la stessa coppia cambiava ordine da un'ora
            # all'altra, e nel filtro di MEDICO lo stesso gruppo compariva scritto in più modi (revisione del 28/11)
            medici = sorted((nomi[chi] for chi in chirurghi if chi is not None), key=ordine_dei_nomi)
            celle = []
            for r in sale:
                qui = sorted((x for x in voci if x.risorsa_id == r.id), key=lambda x: (x.inizio, x.id))
                celle.append(SEPARA.join(_tipo(x) + (' (%s)' % _chirurgo(x) if con_chirurgo else '') for x in qui))
            righe.append({'ora': time(h), 'medico': SEPARA.join(medici), 'celle': celle})
        giorni.append({'data': g, 'giorno': servizi.GIORNI[g.weekday()], 'righe': righe})
        g += timedelta(days=1)
    return {'primo': primo, 'ultimo': ultimo, 'periodo': periodo, 'struttura': st,
            'sale': [{'nome': testo_pulito(r.nome) + ('' if r.attiva else SPENTA), 'attiva': r.attiva} for r in sale],
            'giorni': giorni, 'interventi': len(interventi)}


def frase_senza_sale(piano):
    return ('Nessuna sala operatoria in %s: la struttura non ha stanze di tipo «Sala operatoria» attive e %s '
            'non ci sono interventi. Il tipo della stanza si sceglie in Configura → Anagrafiche.'
            % (testo_pulito(piano['struttura'].nome), NEL_PERIODO[piano.get('periodo', 'mese')]))


def riga_legenda():
    return ('Compilato dal programma con gli interventi dell\'agenda della sala operatoria (prenotati, confermati o '
            'arrivati; i disdetti e i non presentati no). MEDICO: i chirurghi che operano in quella fascia, in ordine '
            'alfabetico. Nelle colonne delle sale il TIPO DI INTERVENTO; con più chirurghi nella fascia, il chirurgo fra '
            'parentesi.')


def riga_compilato(piano, adesso):
    return 'Struttura: %s · compilato dal Gestionale Agende il %s alle %s' % (
        testo_pulito(piano['struttura'].nome), adesso.strftime('%d/%m/%Y'), adesso.strftime('%H:%M'))


# ================================================================ Excel
def coppie_della_testata(periodo, primo, ultimo):
    """Le due coppie etichetta-valore della riga 2: MESE e ANNO per il mese (come nel modello), DAL e AL per la
    settimana, DATA e GIORNO per il giorno."""
    if periodo == 'giorno':
        return (('DATA', primo), ('GIORNO', servizi.GIORNI[primo.weekday()]))
    if periodo == 'settimana':
        return (('DAL', primo), ('AL', ultimo))
    return (('MESE', primo.month), ('ANNO', primo.year))


def _testata(ws, nomi_sale, coppie, nota_riga2, nota_riga3, gialle, titolo=TITOLO):
    """Righe 1-5 come nel modello: il titolo sulla fascia blu, le due coppie della riga 2 (MESE e ANNO; dalla 1.12.9 per
    la settimana DAL e AL, per il giorno DATA e GIORNO), la riga d'istruzioni e le intestazioni (senza sale nessuna
    intestazione: il foglio dice solo perché è vuoto). Il titolo prende tutte le colonne della tabella, almeno cinque
    (A-E: la riga 2 ha le due coppie e la nota in E)."""
    colonne = max(4 + len(nomi_sale), 5)
    ultima = get_column_letter(colonne)
    c = ws.cell(1, 1, titolo)
    c.font = carattere_excel(size=16, bold=True, color='FFFFFF')
    c.fill = PatternFill('solid', fgColor=EXCEL_BLU)
    c.alignment = Alignment(horizontal='center', vertical='center')
    ws.merge_cells('A1:%s1' % ultima)
    ws.row_dimensions[1].height = 30
    for col, (etichetta, valore) in zip((1, 3), coppie):
        e = ws.cell(2, col, etichetta)
        e.font = carattere_excel(size=11, bold=True, color=EXCEL_BLU)
        e.alignment = Alignment(horizontal='right', vertical='center')
        v = ws.cell(2, col + 1, valore)
        v.font = carattere_excel(size=11, bold=True)
        v.alignment = Alignment(horizontal='center', vertical='center')
        v.fill = PatternFill('solid', fgColor=GIALLO if gialle else AZZURRO_GIORNO)
        v.border = Border(bottom=_spesso)
        if isinstance(valore, date):
            v.number_format = FORMATO_DATA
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
    # alta quanto il testo, che va a capo nelle colonne unite: con una sala sola (o nessuna) sono tre righe, e con
    # 26 punti fissi la prima e l'ultima uscivano tagliate (revisione del 28/11)
    ws.row_dimensions[3].height = altezza_nota(nota_riga3, sum(LARGHEZZE) + LARGHEZZA_SALA * (colonne - 4))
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


def altezza_nota(testo, unita, minimo=26):
    """L'altezza in punti di una riga di nota (corsivo da 9 punti) unita su colonne larghe in tutto 'unita': 12 punti per
    ogni riga di testo, almeno 'minimo'."""
    righe = -(-len(testo) // max(1, int(unita * CARATTERI_PER_UNITA)))
    return max(minimo, 12 * righe + 2)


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
    return min(RIGA_MASSIMA, max(15, 12 * righe + 3))


def _stampa(ws, st, righe_titolo, periodo, a3=True):
    imposta_stampa_excel(ws, True, righe_titolo, None, st, periodo)
    if a3:
        ws.page_setup.paperSize = ws.PAPERSIZE_A3  # come nel modello: A3 orizzontale (il giorno resta in A4)


def testata_compilato(primo, periodo='mese', ultimo=None):
    return 'pianificazione sale operatorie · ' + nome_del_periodo(periodo, primo, ultimo or intervallo(periodo, primo)[1])


# il modello vuoto si usa per ogni mese (si cambiano MESE e ANNO nelle celle gialle) e la testata di Excel non può leggere
# le celle: lì niente mese, che resterebbe quello scaricato su tutte le pagine (revisione del 28/11)
TESTATA_MODELLO = 'pianificazione sale operatorie'


def scala_e_interruzioni(ws, colonne, giorni, carta=(A3_LARGO, A3_ALTO)):
    """La stampa dell'Excel compilato: un giorno non si divide fra due pagine, come nel PDF (revisione del 28/11).
    'giorni': per ogni giorno la prima e l'ultima riga del foglio. Le interruzioni di pagina vanno alla fine dei giorni,
    calcolate con le altezze delle righe e l'altezza utile della carta (A3; il giorno A4; tolti i margini e la riga 5, che
    si ripete). Excel
    ignora le interruzioni con «Adatta a 1 pagina di larghezza»: qui la scala è fissa, 100% se le colonne ci stanno (fino
    a cinque sale), altrimenti quella che le fa stare, con un poco di margine. Un giorno più alto di una pagina continua
    nella pagina dopo (le interruzioni dentro le mette Excel). Il primo giorno comincia sempre nella prima pagina, sotto
    il titolo, anche se lì non ci sta intero (revisione della 1.12.9: prima andava tutto nella pagina 2, con
    un'interruzione dopo la riga 5, e la prima restava vuota; nel file del giorno è l'unico). Torna la scala e le righe
    dopo cui va a capo."""
    from openpyxl.worksheet.properties import PageSetupProperties
    m = ws.page_margins
    largo = carta[0] - (m.left + m.right) * 72
    alto = carta[1] - (m.top + m.bottom) * 72
    foglio = sum((ws.column_dimensions[get_column_letter(k)].width or 8.43) for k in range(1, colonne + 1)) * PUNTI_PER_UNITA
    scala = 100 if foglio <= largo else max(10, int(100 * largo / foglio * 0.97))
    ws.sheet_properties.pageSetUpPr = PageSetupProperties(fitToPage=False)
    ws.page_setup.scale = scala
    ws.page_setup.fitToWidth = ws.page_setup.fitToHeight = None

    def h(r):
        return ws.row_dimensions[r].height or 15
    posto = alto * 100.0 / scala - 10              # 10 punti di margine: Excel e LibreOffice arrotondano le altezze
    testa = h(RIGA_TESTA)
    usato = sum(h(r) for r in range(1, RIGA_TESTA + 1))
    dopo = []
    for k, (prima, ultima) in enumerate(giorni):
        alto_giorno = sum(h(r) for r in range(prima, ultima + 1))
        if k and usato + alto_giorno > posto and usato > testa:
            dopo.append(prima - 1)
            usato = testa
        if usato + alto_giorno <= posto:
            usato += alto_giorno
            continue
        for r in range(prima, ultima + 1):          # più alto del posto che resta: va a capo da sé dove non ci sta più
            usato = testa + h(r) if usato + h(r) > posto else usato + h(r)
    for r in dopo:
        ws.row_breaks.append(Break(id=r))
    return scala, dopo


def libro_compilato(piano, adesso=None):
    """L'Excel compilato: il foglio «Programmazione mensile» con il mese del piano (dalla 1.12.9 «Programmazione
    giornaliera» o «settimanale» con il giorno o la settimana), e le «Istruzioni»."""
    adesso = adesso or datetime.now()
    st, primo, ultimo = piano['struttura'], piano['primo'], piano['ultimo']
    periodo = piano.get('periodo', 'mese')
    testata = testata_compilato(primo, periodo, ultimo)
    a3 = in_a3(periodo, len(piano['sale']))
    wb = Workbook()
    ws = wb.active
    ws.title = FOGLI[periodo]
    nomi = [s['nome'] for s in piano['sale']]
    colonne = _testata(ws, nomi, coppie_della_testata(periodo, primo, ultimo), riga_compilato(piano, adesso),
                       riga_legenda(), False, TITOLI[periodo])
    if not nomi:
        c = ws.cell(RIGA_TESTA, 1, testo_excel(frase_senza_sale(piano)))
        c.font = carattere_excel(size=11, bold=True, color=EXCEL_BLU)
        c.alignment = Alignment(wrap_text=True, vertical='top')
        ws.merge_cells('A%d:%s%d' % (RIGA_TESTA, get_column_letter(colonne), RIGA_TESTA))
        ws.row_dimensions[RIGA_TESTA].height = 48
        _stampa(ws, st, None, testata, a3)
    else:
        riga = RIGA_TESTA + 1
        giorni = []
        for n, giorno in enumerate(piano['giorni']):
            giorni.append((riga, riga + len(giorno['righe']) - 1))
            for k, r in enumerate(giorno['righe']):
                valori = [giorno['data'], giorno['giorno'], r['ora'], r['medico']] + r['celle']
                for col, v in enumerate(valori, start=1):
                    ws.cell(riga, col, testo_excel(v) if v != '' else None)
                _stile_riga(ws, riga, colonne, n % 2 == 0, k == len(giorno['righe']) - 1)
                ws.row_dimensions[riga].height = _altezza(valori[3:])
                riga += 1
        ws.auto_filter.ref = 'A%d:%s%d' % (RIGA_TESTA, get_column_letter(colonne), riga - 1)
        ws.freeze_panes = 'A%d' % (RIGA_TESTA + 1)
        _stampa(ws, st, '%d:%d' % (RIGA_TESTA, RIGA_TESTA), testata, a3)
        scala_e_interruzioni(ws, colonne, giorni, (A3_LARGO, A3_ALTO) if a3 else (A4_LARGO, A4_ALTO))
    _istruzioni(wb, st, istruzioni_compilato(piano), 'istruzioni · ' + nome_del_periodo(periodo, primo, ultimo))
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
    colonne = _testata(ws, nomi, coppie_della_testata('mese', primo, None), 'Modificare mese e anno nelle celle gialle.',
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
    _stampa(ws, st, '%d:%d' % (RIGA_TESTA, RIGA_TESTA), TESTATA_MODELLO)
    _istruzioni(wb, st, ISTRUZIONI_MODELLO, 'istruzioni')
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


# la regola delle fasce in più, la stessa nel foglio Istruzioni e nei LEGGIMI: «dopo le 20:00» da solo faceva pensare
# all'inizio, e la fascia delle 20:00 c'è anche per un intervento che comincia alle 18:45 e finisce alle 20:10
FASCE_IN_PIU = ('Un intervento che comincia prima delle 08:00 o finisce dopo le 20:00 aggiunge a quel giorno le fasce che '
                'servono.')


def istruzioni_compilato(piano):
    periodo = piano.get('periodo', 'mese')
    nome_st = testo_pulito(piano['struttura'].nome)
    quando = nome_del_periodo(periodo, piano['primo'], piano['ultimo'])
    carta = 'A3' if in_a3(periodo, len(piano['sale'])) else 'A4'
    if periodo == 'giorno':
        primo_punto = ('Questo file lo fa il Gestionale Agende dagli interventi dell\'agenda della sala operatoria di %s, '
                       'per %s: non serve compilarlo. Per un altro giorno si scarica di nuovo dal programma.'
                       % (nome_st, quando))
        giorni = 'Il giorno ha'
    elif periodo == 'settimana':
        primo_punto = ('Questo file lo fa il Gestionale Agende dagli interventi dell\'agenda della sala operatoria di %s, '
                       'per la settimana %s: non serve compilarlo. Per un\'altra settimana si scarica di nuovo dal '
                       'programma.' % (nome_st, quando))
        giorni = 'Ci sono i sette giorni della settimana, dal lunedì alla domenica; ogni giorno ha'
    else:
        primo_punto = ('Questo file lo fa il Gestionale Agende dagli interventi dell\'agenda della sala operatoria di %s, '
                       'per %s: non serve compilarlo. Per un altro mese si scarica di nuovo dal programma (mese e anno '
                       'qui non si cambiano).' % (nome_st, quando))
        giorni = 'Ci sono tutti i giorni del mese, domeniche comprese; ogni giorno ha'
    return (
        primo_punto,
        giorni + ' le fasce orarie dalle 08:00 alle 19:00, una fascia per riga. ' + FASCE_IN_PIU,
        'Nelle colonne delle sale c\'è il TIPO DI INTERVENTO di ogni intervento che occupa quella fascia, anche solo in '
        'parte; più interventi nella stessa sala e fascia sono separati da « / ».',
        'MEDICO: i chirurghi che operano in quella fascia, in ordine alfabetico, separati da « / »; quando sono più '
        'd\'uno, nella cella della sala c\'è anche il chirurgo fra parentesi.',
        'Contano gli interventi prenotati, confermati o arrivati; i disdetti e i non presentati no. Non ci sono i dati dei '
        'pazienti: per quelli c\'è la lista operatoria del giorno, nella pagina Sala.',
        'La stampa è impostata in formato %s orizzontale, con intestazioni ripetute su ogni pagina; un giorno non si '
        'divide fra due pagine. %s' % (carta, 'Il modello vuoto, da compilare a mano, si scarica dalla stessa voce.'
                                       if periodo == 'mese' else 'Il modello vuoto, da compilare a mano, c\'è solo per il '
                                       'mese: si scarica dalla riga Mese di Esportazioni in Excel o da «Stampa e '
                                       'scarica» della pagina Sala.'),
    )


def _istruzioni(wb, st, punti, testata):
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
    imposta_stampa_excel(ws, False, None, None, st, testata)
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


# la larghezza minima delle colonne DATA, GIORNO e FASCIA ORARIA nel PDF, in punti: il testo più lungo con i caratteri del
# PDF da 8 punti più i 6 punti dei margini della cella («28/08/2028» 46,1 + 6; «mercoledì» 37,5 + 6; «00:00» 22,5 + 6;
# con l'Helvetica di riserva sono più corti). prove_report_sale.py li misura (d_larghezze)
MINIMI_PDF = (53, 44, 29)


def larghezze_pdf(n_sale, larghezza_utile):
    """Le larghezze delle colonne nel PDF, in punti: le stesse proporzioni dell'Excel, su tutta la pagina. Le prime tre
    (data, giorno, fascia) non vanno sotto MINIMI_PDF: con tante sale in una pagina stretta (otto sale in A3, nella 1.12.8)
    la data usciva dalla sua colonna; allora le prime tre hanno il loro minimo e le altre si dividono il resto, sempre
    nelle stesse proporzioni. Fino a sette sale in A3 e a quattro in A4 non cambia niente."""
    unita = list(LARGHEZZE) + [LARGHEZZA_SALA] * n_sale
    passo = larghezza_utile / float(sum(unita))
    larghe = [u * passo for u in unita]
    if all(larghe[k] >= MINIMI_PDF[k] for k in range(3)):
        return larghe
    fisse = [max(larghe[k], MINIMI_PDF[k]) for k in range(3)]
    passo = (larghezza_utile - sum(fisse)) / float(sum(unita[3:]))
    return fisse + [u * passo for u in unita[3:]]


def _colore(esadecimale):
    from reportlab.lib import colors
    return colors.HexColor('#' + esadecimale)


# le lettere che i caratteri del PDF (Inter e Manrope, solo lettere latine) non hanno: un segno simile che c'è (→ e ⇒ ›,
# ← e ⇐ ‹, ≥ >=, ≤ <=, ≠ <>, ≈ ~, μ greca µ, il meno −, ✓ ✔ v, ✕ ✗ x, il pallino •  ·). Le altre passano dalla forma
# semplice di Unicode (₂ → 2, ﬁ → fi), poi dalla lettera senza accento; se non c'è niente, «?»
SOSTITUTI_PDF = {'\u2192': '\u203a', '\u21d2': '\u203a', '\u2190': '\u2039', '\u21d0': '\u2039', '\u2265': '>=',
                 '\u2264': '<=', '\u2260': '<>', '\u2248': '~', '\u03bc': '\u00b5', '\u2212': '-', '\u2713': 'v',
                 '\u2714': 'v', '\u2715': 'x', '\u2717': 'x', '\u2022': '\u00b7'}
_segnalate = set()


def lettere_pdf(testo, carattere):
    """Il testo con le sole lettere che il carattere del PDF ha (revisione del 28/11): reportlab scriveva un buco al
    posto delle altre, senza dirlo («Laser CO -chirurgia 2 cm» per «Laser CO₂ → μ-chirurgia ≥ 2 cm»). Ogni lettera
    sostituita con «?» il programma la scrive una volta nel registro. Con i caratteri di riserva (Helvetica) il testo
    resta com'è."""
    if not testo:
        return testo
    from reportlab.pdfbase import pdfmetrics
    mappa = getattr(getattr(pdfmetrics.getFont(carattere), 'face', None), 'charToGlyph', None)
    if not mappa:
        return testo
    pezzi, perse = [], []
    for c in testo:
        if ord(c) in mappa:
            pezzi.append(c)
            continue
        if c.isspace():
            pezzi.append(' ')
            continue
        for altro in (SOSTITUTI_PDF.get(c), unicodedata.normalize('NFKC', c),
                      ''.join(x for x in unicodedata.normalize('NFKD', c) if not unicodedata.combining(x))):
            if altro and all(ord(x) in mappa for x in altro):
                pezzi.append(altro)
                break
        else:
            pezzi.append('?')
            perse.append(c)
    nuove = sorted(set(perse) - _segnalate)
    if nuove:
        _segnalate.update(nuove)
        logging.getLogger(__name__).warning('PDF della pianificazione delle sale: lettere che il carattere %s non ha, '
                                            'scritte «?»: %s', carattere, ' '.join('U+%04X' % ord(c) for c in nuove))
    return ''.join(pezzi)


def giorno_in_una_pagina(alto, posto):
    """Un giorno alto 'alto' punti sta in una pagina, dove per le righe ci sono 'posto' punti (allora non si divide)."""
    return alto <= posto


def documento_pdf(piano, adesso=None):
    """Il PDF del report: i byte. A3 orizzontale (dalla 1.12.9 il giorno in A4 orizzontale fino a quattro sale: in_a3); la
    riga delle intestazioni si ripete in ogni pagina; un giorno non si
    divide fra due pagine quando ci sta in una (un giorno più alto si divide: prima reportlab si fermava e il PDF non
    si faceva); in testa struttura e mese, in fondo la società (o la struttura) e «Pagina X di Y». Ogni testo passa da
    lettere_pdf."""
    from reportlab.lib.enums import TA_CENTER
    from reportlab.lib.pagesizes import A3, A4, landscape
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.pdfgen import canvas
    from reportlab.platypus import LongTable, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

    adesso = adesso or datetime.now()
    car = caratteri_pdf()
    st, primo, ultimo = piano['struttura'], piano['primo'], piano['ultimo']
    periodo = piano.get('periodo', 'mese')
    pagina = landscape(A3 if in_a3(periodo, len(piano['sale'])) else A4)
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

    def scritto(testo, stile):
        """Un paragrafo: il testo con le lettere del suo carattere, poi l'escape per il linguaggio di reportlab."""
        return Paragraph(escape(lettere_pdf(testo, stile.fontName)), stile)

    storia = []
    fascia = Table([[scritto(TITOLI[periodo], titolo)]], colWidths=[utile])
    fascia.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, -1), blu), ('TOPPADDING', (0, 0), (-1, -1), 6),
                                ('BOTTOMPADDING', (0, 0), (-1, -1), 8)]))
    storia.append(fascia)
    storia.append(Spacer(1, 6))
    # la riga 2 dell'Excel: MESE e ANNO (dalla 1.12.9 DAL e AL per la settimana, DATA e GIORNO per il giorno)
    def valore(v):
        return v.strftime('%d/%m/%Y') if isinstance(v, date) else str(v)
    (e1, v1), (e2, v2) = coppie_della_testata(periodo, primo, ultimo)
    quota = 0.25 if periodo == 'mese' else 0.38    # «GIORNO mercoledì» è più lungo di «ANNO 2026»
    mese_anno = Table([[Paragraph('<font name="%s" color="#%s">%s</font> %s &#160;&#160; <font name="%s" color="#%s">'
                                  '%s</font> %s' % (car['grassetto'], EXCEL_BLU, e1,
                                                    escape(lettere_pdf(valore(v1), car['grassetto'])), car['grassetto'],
                                                    EXCEL_BLU, e2, escape(lettere_pdf(valore(v2), car['grassetto']))),
                                  ParagraphStyle('mese', fontName=car['grassetto'], fontSize=11, leading=14)),
                        scritto(riga_compilato(piano, adesso), nota)]], colWidths=[utile * quota, utile * (1 - quota)])
    mese_anno.setStyle(TableStyle([('VALIGN', (0, 0), (-1, -1), 'MIDDLE'), ('LEFTPADDING', (0, 0), (-1, -1), 0)]))
    storia.append(mese_anno)
    storia.append(scritto(riga_legenda(), nota))
    storia.append(Spacer(1, 8))
    nomi = [s['nome'] for s in piano['sale']]
    if not nomi:
        storia.append(scritto(frase_senza_sale(piano), ParagraphStyle(
            'vuoto', fontName=car['grassetto'], fontSize=12, leading=16, textColor=blu)))
    else:
        larghezze = larghezze_pdf(len(nomi), utile)
        dati = [[scritto(t, testa) for t in INTESTAZIONI] +
                [Paragraph('%s<br/>%s' % (escape(lettere_pdf(n.upper(), testa.fontName)), SOTTO_SALA), testa)
                 for n in nomi]]
        # i comandi che decidono l'altezza delle righe: gli stessi per la tabella e per misurare i giorni
        misura = [('FONT', (0, 0), (-1, -1), car['testo'], CORPO_PDF),
                  ('LEFTPADDING', (0, 0), (-1, -1), 3), ('RIGHTPADDING', (0, 0), (-1, -1), 3),
                  ('TOPPADDING', (0, 0), (-1, -1), 2), ('BOTTOMPADDING', (0, 0), (-1, -1), 2)]
        comandi = misura + [('VALIGN', (0, 0), (-1, -1), 'TOP'), ('ALIGN', (0, 1), (2, -1), 'CENTER'),
                            ('BACKGROUND', (0, 0), (3, 0), blu), ('BACKGROUND', (4, 0), (-1, 0), _colore(BLU_SALE)),
                            ('VALIGN', (0, 0), (-1, 0), 'MIDDLE'),
                            ('INNERGRID', (0, 0), (-1, -1), 0.25, _colore('BFC9D4')),
                            ('BOX', (0, 0), (-1, -1), 1.2, blu)]

        def alta(righe):
            return Table(righe, colWidths=larghezze, style=TableStyle(misura)).wrap(sum(larghezze), 10 ** 7)[1]
        # il posto di un giorno in una pagina: il riquadro della pagina (SimpleDocTemplate lascia 6 punti sopra e
        # sotto) meno la riga delle intestazioni, che si ripete. Il NOSPLIT su un giorno più alto chiedeva a reportlab
        # una cosa impossibile (LayoutError: niente PDF, «Qualcosa non è andato»; revisione del 28/11): un giorno così
        # si divide fra due pagine, con le intestazioni ripetute, e una riga sola più alta del posto si divide anche lei
        posto = pagina[1] - MARGINE_SOPRA - MARGINE_SOTTO - 12 - alta(dati[:1]) - 1
        # il primo giorno ha meno posto: sopra ci sono il titolo, la riga 2 e la legenda. Resta intero solo se ci sta lì;
        # se no comincia nella prima pagina e continua nella dopo (revisione della 1.12.9: con il posto di una pagina
        # intera il NOSPLIT lo portava tutto nella pagina 2, e la prima restava vuota sotto il titolo). 12 punti di
        # margine: meglio un giorno diviso che una pagina vuota
        sopra = sum(x.wrap(utile, pagina[1])[1] + x.getSpaceBefore() + x.getSpaceAfter() for x in storia)
        posto_primo = posto - sopra - 12
        riga_troppo_alta = False
        riga = 1
        for n, giorno in enumerate(piano['giorni']):
            da = riga
            for r in giorno['righe']:
                dati.append([lettere_pdf(giorno['data'].strftime('%d/%m/%Y'), car['testo']),
                             lettere_pdf(giorno['giorno'], car['testo']), r['ora'].strftime('%H:%M'),
                             scritto(r['medico'], normale)] + [scritto(c, normale) for c in r['celle']])
                riga += 1
            a = riga - 1
            if n % 2:
                comandi.append(('BACKGROUND', (0, da), (-1, a), _colore(AZZURRO_GIORNO)))
            comandi.append(('LINEBELOW', (0, a), (-1, a), 1.2, blu))
            if giorno_in_una_pagina(alta(dati[da:a + 1]), posto_primo if n == 0 else posto):
                comandi.append(('NOSPLIT', (0, da), (-1, a)))      # un giorno non si divide fra due pagine
            elif not riga_troppo_alta:
                riga_troppo_alta = any(alta([x]) > posto for x in dati[da:a + 1])
        tabella = LongTable(dati, colWidths=larghezze, repeatRows=1, splitInRow=1 if riga_troppo_alta else 0)
        tabella.setStyle(TableStyle(comandi))
        storia.append(tabella)

    quando = nome_del_periodo(periodo, primo, ultimo)
    testata = lettere_pdf('%s · pianificazione sale operatorie · %s' % (nome_st, quando), car['testo'])
    societa = lettere_pdf(societa, car['testo'])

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
                                  title='%s · %s · %s' % (TITOLI[periodo].capitalize(), nome_st, quando),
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


def _periodo_e_struttura(periodo, iso):
    """Il giorno e la settimana (dalla 1.12.9): il periodo deve essere uno dei due (il mese ha i suoi indirizzi, sopra);
    la data che non si legge è oggi, come nelle altre esportazioni."""
    if periodo not in ('giorno', 'settimana'):
        abort(404)
    s = ses()
    st, _ = struttura_scelta(s)
    return s, st, data_da(iso, date.today())


@bp.route('/esportazioni/pianificazione-sale/<periodo>/<iso>/compilata.xlsx')
def periodo_excel(periodo, iso):
    s, st, g = _periodo_e_struttura(periodo, iso)
    if st is None:
        return render_template('da_configurare.html'), 200
    piano = pianificazione(s, st, g, periodo)
    return scarica_excel(libro_compilato(piano), nome_file(piano['primo'], 'compilata', periodo))


@bp.route('/esportazioni/pianificazione-sale/<periodo>/<iso>/compilata.pdf')
def periodo_pdf(periodo, iso):
    s, st, g = _periodo_e_struttura(periodo, iso)
    if st is None:
        return render_template('da_configurare.html'), 200
    piano = pianificazione(s, st, g, periodo)
    return send_file(documento_pdf(piano), mimetype='application/pdf', as_attachment=True,
                     download_name=nome_file(piano['primo'], 'pdf', periodo))


def nomi_del_modello(st):
    """Le sale del modello vuoto: quelle attive della struttura, nel loro ordine."""
    return [r.nome for r in sorted((r for r in st.risorse if r.tipo == TIPO_SALA and r.attiva),
                                   key=lambda r: (r.ordine or 0, r.id))]
