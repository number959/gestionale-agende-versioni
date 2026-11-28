# -*- coding: utf-8 -*-
"""La pianificazione mensile delle sale operatorie (1.13, report_sale.py), senza browser.

Una clinica inventata con quattro sale (una spenta con interventi, una spenta senza, una che si chiama «=Sala strana»),
un ambulatorio, un'altra struttura con la sua sala, una struttura senza sale, chirurghi e prestazioni inventati (anche
nomi che cominciano con «=») e il paziente «canarino» di prove_canarino.py. In quattro mesi (ottobre 2026 con il cambio
dell'ora, novembre di 30 giorni, dicembre di 31, febbraio 2027) interventi fissi per ogni caso (due nella stessa sala e
ora, due chirurghi nella stessa ora in sale diverse, a cavallo di due fasce, prima delle 08 e dopo le 19, a cavallo
della mezzanotte e del mese, senza durata, senza prestazione, disdetti e non presentati, in un ambulatorio e nell'altra
struttura) e altri a caso, in ogni stato.

- L'Excel compilato contro un ORACOLO scritto qui, minuto per minuto sugli interventi (chi opera, dove, cosa), per ogni
  riga di ogni giorno dei quattro mesi; i gemelli: lo stesso oracolo con i disdetti e i non presentati, o con le sale
  dell'altra struttura, NON torna con l'Excel (i dati ci sono e il confronto li vedrebbe), e il confronto vede una cella
  cambiata.
- L'aspetto del modello: titolo, MESE e ANNO, intestazioni, bordo spesso a fine giorno, giorni a fondo alterno, filtro,
  riquadri bloccati, A3 orizzontale con la riga delle intestazioni ripetuta, «Pagina X di Y», i caratteri con il nome,
  nessuna formula (un nome con «=» resta testo; gemello: il modello vuoto le formule le ha).
- Struttura senza sale: l'Excel e il PDF lo dicono, il modello vuoto ha le quattro sale del modello di Giovanni.
- Nessun dato dei pazienti nell'Excel, nel PDF e nel modello (gemello: il canarino c'è nella lista operatoria e nella
  sua scheda).
- Il modello vuoto: le formule giuste in ogni riga, mese e anno, i formati; aperto con LibreOffice, se c'è, i giorni si
  calcolano (febbraio 2027 con 28 giorni, dicembre con 31; gemello: cambiando mese e anno nelle celle gialle compaiono
  altri giorni, il 29 febbraio 2028).
- Il PDF: le pagine, A3 orizzontale, il «Pagina X di Y», i caratteri Inter dentro (gemello: senza i file dei caratteri
  il PDF si fa lo stesso, con l'Helvetica, e il controllo se ne accorge); con pdftotext le celle di ogni riga, lette
  dalla posizione delle parole, sono quelle dell'Excel (gemello: un PDF con una cella cambiata non torna).
- Gli indirizzi (nomi dei file, mese sbagliato, struttura), la pagina Esportazioni e la tendina delle pagine della Sala.

    python prove_report_sale.py
"""
import ast
import logging
import os
import random
import re
import shutil
import subprocess
import sys
import tempfile
import traceback
from collections import defaultdict
from datetime import date, datetime, time, timedelta
from html import unescape
from io import BytesIO

from prove_dove import dove
from prove_gemelli import manca

CARTELLA = os.path.dirname(os.path.abspath(__file__))
PROVVISORIA = tempfile.mkdtemp(prefix='prove_report_sale_')
os.environ['LOCALAPPDATA'] = os.path.join(PROVVISORIA, 'localappdata')
os.environ['NO_PROXY'] = os.environ['no_proxy'] = '127.0.0.1,localhost'
sys.path.insert(0, CARTELLA)
logging.getLogger().setLevel(logging.CRITICAL)

from openpyxl import load_workbook  # noqa: E402
from sqlalchemy import select  # noqa: E402

import app as A  # noqa: E402
import report_sale as RS  # noqa: E402
import servizi  # noqa: E402
from modelli import (crea_sessione, Struttura, Risorsa, Operatore, Appuntamento, Paziente, Prestazione)  # noqa: E402

A.app.config['TESTING'] = True
esiti, _area = [], ['']
SOLO = [x for x in os.environ.get('PROVE_SOLO', '').split(',') if x]
ATTIVI = ('PRENOTATO', 'CONFERMATO', 'ARRIVATO')
GIORNI_IT = ['lunedì', 'martedì', 'mercoledì', 'giovedì', 'venerdì', 'sabato', 'domenica']
MESI = [date(2026, 10, 1), date(2026, 11, 1), date(2026, 12, 1), date(2027, 2, 1)]
PDFTOTEXT = shutil.which('pdftotext')
PDFINFO = shutil.which('pdfinfo')
SOFFICE = shutil.which('soffice') or shutil.which('libreoffice')


def _canarino():
    """Il canarino di prove_canarino.py, letto dal suo sorgente (importarlo farebbe girare le sue prove)."""
    with open(os.path.join(CARTELLA, 'prove_canarino.py'), encoding='utf-8') as f:
        albero = ast.parse(f.read())
    valori = {}
    for nodo in albero.body:
        if isinstance(nodo, ast.Assign) and len(nodo.targets) == 1 and getattr(nodo.targets[0], 'id', '') in ('CANARINO', 'CERCATI'):
            valori[nodo.targets[0].id] = ast.literal_eval(nodo.value)
    return valori['CANARINO'], valori['CERCATI']


CANARINO, CERCATI_TUTTI = _canarino()
# i testi del canarino che questo mondo mette davvero: nome, telefoni, codice fiscale e note (gli altri di prove_canarino
# sono la lista d'attesa, gli appunti e le cose da fare, che qui non ci sono)
CERCATI = ['canarinazzi', 'zebedeo', '9876543', '9871111', 'cnrzbd80', 'nota-canarino']
assert set(CERCATI) <= set(CERCATI_TUTTI), 'il canarino di prove_canarino.py è cambiato'


def area(nome):
    _area[0] = nome


def prova(nome, f):
    if SOLO and not any(x in nome for x in SOLO):
        return
    try:
        esiti.append(('OK', _area[0], nome, f() or ''))
    except AssertionError as e:
        esiti.append(('ROTTO', _area[0], nome, '%s · %s' % (dove(e), str(e) or 'asserzione fallita')))
    except Exception:
        esiti.append(('ERRORE', _area[0], nome, traceback.format_exc().strip().splitlines()[-1]))


# ===================================================================== il mondo inventato
def mondo():
    S = crea_sessione('sqlite:///' + os.path.join(PROVVISORIA, 'mondo.db'))
    s = S()
    servizi.prepara_primo_avvio(s)
    st = s.get(Struttura, 1)
    st.nome, st.societa = 'Clinica Prova', 'Prova & Soci Srl'
    altra = Struttura(nome='Villa Esempio')
    vuota = Struttura(nome='Poliambulatorio Senza Sale')
    s.add_all([altra, vuota])
    s.flush()
    s.add_all([Risorsa(nome='Sala A', tipo='SALA_OPERATORIA', struttura_id=1, ordine=50),
               Risorsa(nome='Sala B', tipo='SALA_OPERATORIA', struttura_id=1, ordine=51),
               Risorsa(nome='Sala C', tipo='SALA_OPERATORIA', struttura_id=1, ordine=52, attiva=False),
               Risorsa(nome='Sala D', tipo='SALA_OPERATORIA', struttura_id=1, ordine=53, attiva=False),
               Risorsa(nome='=Sala strana', tipo='SALA_OPERATORIA', struttura_id=1, ordine=54),
               Risorsa(nome='Sala Altra', tipo='SALA_OPERATORIA', struttura_id=altra.id, ordine=1),
               Risorsa(nome='Ambulatorio Vuoto', tipo='AMBULATORIO', struttura_id=vuota.id, ordine=1)])
    s.add_all([Operatore(cognome='Galasso', nome=''), Operatore(cognome='Lippiello', nome='Anna'),
               Operatore(cognome='Fintini', nome='Ugo'), Operatore(cognome='Testabianca', nome='Carla'),
               Operatore(cognome='=Fittizi', nome='Lia')])
    s.add_all([Prestazione(nome='Colecistectomia', durata_min=90), Prestazione(nome='Ernia inguinale', durata_min=60),
               Prestazione(nome='Cataratta', durata_min=30), Prestazione(nome='Artroscopia del ginocchio', durata_min=60),
               Prestazione(nome='=Formula strana', durata_min=30)])
    s.add_all([Paziente(**CANARINO), Paziente(cognome='Esempietti', nome='Rita', telefono='3330000001'),
               Paziente(cognome='Provolo', nome='Ugo', telefono='3330000002')])
    s.commit()
    R = {r.nome: r.id for r in s.scalars(select(Risorsa))}
    O = {o.cognome: o.id for o in s.scalars(select(Operatore))}
    PR = {p.nome: p.id for p in s.scalars(select(Prestazione))}
    PZ = [p.id for p in s.scalars(select(Paziente).order_by(Paziente.id))]

    presi = set()                     # una sala non ha due appuntamenti che cominciano nello stesso minuto (indice unico)

    def intervento(sala, chirurgo, prestazione, inizio, minuti, stato='CONFERMATO', paziente=0):
        if (sala, inizio) in presi:
            return
        presi.add((sala, inizio))
        s.add(Appuntamento(risorsa_id=R[sala], operatore_id=O[chirurgo], paziente_id=PZ[paziente],
                           prestazione_id=PR[prestazione] if prestazione else None, inizio=inizio,
                           fine=inizio + timedelta(minutes=minuti), stato=stato, note='nota-canarino-intervento'))
    d = datetime
    # dicembre: un caso per giorno, dal 1° al 9 (gli interventi a caso stanno dal 10 in poi)
    intervento('Sala A', 'Galasso', 'Colecistectomia', d(2026, 12, 1, 8, 30), 90)                 # 08 e 09
    intervento('Sala A', 'Galasso', 'Ernia inguinale', d(2026, 12, 1, 9, 30), 30, 'ARRIVATO')        # stessa sala e ora
    intervento('Sala B', 'Lippiello', 'Cataratta', d(2026, 12, 1, 9, 0), 60, 'PRENOTATO', 1)        # altra sala, altro chirurgo
    intervento('Sala A', 'Fintini', 'Artroscopia del ginocchio', d(2026, 12, 2, 6, 15), 90)        # prima delle 08
    intervento('Sala B', 'Testabianca', 'Cataratta', d(2026, 12, 2, 10, 30), 60)                   # a cavallo di due fasce
    intervento('Sala B', 'Lippiello', 'Colecistectomia', d(2026, 12, 3, 19, 30), 100)              # dopo le 19
    intervento('Sala A', 'Galasso', 'Cataratta', d(2026, 12, 4, 5, 0), 60, 'DISDETTO')            # non contano e non
    intervento('Sala A', 'Galasso', 'Cataratta', d(2026, 12, 4, 21, 0), 60, 'NON_PRESENTATO')     # aggiungono fasce
    intervento('Sala D', 'Fintini', 'Cataratta', d(2026, 12, 4, 10, 0), 60, 'DISDETTO')            # sala spenta: solo un disdetto
    intervento('Sala A', 'Fintini', 'Ernia inguinale', d(2026, 12, 5, 12, 0), 0)                   # senza durata
    intervento('Sala C', 'Testabianca', 'Colecistectomia', d(2026, 12, 6, 9, 0), 120)              # sala spenta, domenica
    intervento('Sala A', '=Fittizi', None, d(2026, 12, 6, 9, 0), 30)                               # senza prestazione
    intervento('=Sala strana', 'Galasso', '=Formula strana', d(2026, 12, 7, 11, 0), 30)
    s.add(Appuntamento(risorsa_id=R['Ambulatorio 1'], operatore_id=O['Galasso'], paziente_id=PZ[0], inizio=d(2026, 12, 7, 15),
                       fine=d(2026, 12, 7, 16), stato='CONFERMATO'))                                 # un ambulatorio
    intervento('Sala Altra', 'Lippiello', 'Cataratta', d(2026, 12, 7, 15, 0), 60)                  # l'altra struttura
    intervento('Sala B', 'Galasso', 'Colecistectomia', d(2026, 11, 30, 23, 0), 150)                # mezzanotte e mese
    intervento('Sala B', 'Fintini', 'Cataratta', d(2026, 12, 31, 23, 30), 60)                      # fino a gennaio
    intervento('Sala A', 'Lippiello', 'Ernia inguinale', d(2026, 10, 25, 1, 30), 120)               # il cambio dell'ora
    intervento('Sala A', 'Testabianca', 'Cataratta', d(2027, 2, 28, 23, 0), 120)                    # fino a marzo
    # a caso, in ogni stato (i disdetti e i non presentati anche in Sala D, spenta)
    caso = random.Random(1128)
    chirurghi = ['Galasso', 'Lippiello', 'Fintini', 'Testabianca', '=Fittizi']
    prestazioni = ['Colecistectomia', 'Ernia inguinale', 'Cataratta', 'Artroscopia del ginocchio', '=Formula strana', None]
    stati = ['PRENOTATO'] * 4 + ['CONFERMATO'] * 3 + ['ARRIVATO'] * 2 + ['DISDETTO', 'NON_PRESENTATO']
    for primo in MESI:
        ultimo = RS._fine_del_mese(primo)
        sale = ['Sala A', 'Sala B', '=Sala strana'] + (['Sala C'] if primo.month == 12 else [])
        # dal 10 al penultimo giorno: i casi fissi dei primi giorni, dell'ultimo e del cambio dell'ora restano soli
        giorni = [g for g in range(10, ultimo.day) if not (primo.month == 10 and g in (24, 25))]
        for _ in range(110):
            giorno = date(primo.year, primo.month, caso.choice(giorni))
            minuti = caso.choice([caso.randint(5 * 60, 22 * 60)] + [caso.randint(8 * 60, 18 * 60)] * 4)
            stato = caso.choice(stati)
            sala = caso.choice(sale + (['Sala D'] if stato in ('DISDETTO', 'NON_PRESENTATO') else []))
            intervento(sala, caso.choice(chirurghi), caso.choice(prestazioni),
                       datetime.combine(giorno, time(0)) + timedelta(minutes=minuti - minuti % 5),
                       caso.choice([15, 30, 45, 60, 60, 90, 120, 180, 240]), stato, caso.randint(0, 2))
    s.commit()
    s.close()
    A.Sessione = S
    return S, R, O, PZ


S, R, O, PZ = mondo()
C = A.app.test_client()
VILLA = 2
SENZA_SALE = 3


def scarica(indirizzo, tipo='spreadsheetml'):
    r = C.get(indirizzo)
    assert r.status_code == 200 and tipo in (r.headers.get('Content-Type') or ''), (indirizzo, r.status_code,
                                                                                    r.headers.get('Content-Type'))
    return r


def libro(indirizzo):
    return load_workbook(BytesIO(scarica(indirizzo).data))


def url(primo, cosa='compilata.xlsx', struttura=1):
    return '/esportazioni/pianificazione-sale/%s/%s?struttura=%d' % (primo.strftime('%Y-%m'), cosa, struttura)


# ===================================================================== leggere i PDF
def testo_pdf(dati):
    with tempfile.NamedTemporaryFile(suffix='.pdf', dir=PROVVISORIA, delete=False) as f:
        f.write(dati)
    try:
        return subprocess.run([PDFTOTEXT, '-layout', f.name, '-'], capture_output=True, timeout=120).stdout.decode('utf-8')
    finally:
        os.remove(f.name)


def pagine_pdf(dati):
    """Le pagine del PDF e le loro misure, lette dagli oggetti /Page (reportlab non li comprime)."""
    return len(re.findall(rb'/Type /Page\b(?!s)', dati))


def misure_pdf(dati):
    return [tuple(round(float(x)) for x in m.groups()) for m in
            re.finditer(rb'/MediaBox \[\s*0 0 ([\d.]+) ([\d.]+)\s*\]', dati)]


def celle_dal_pdf(dati, n_sale):
    """Le righe della tabella lette dal PDF con pdftotext -bbox-layout: le parole al loro posto. La colonna dal centro
    della parola (le larghezze sono quelle del PDF, report_sale.larghezze_pdf); la riga dall'orario della colonna FASCIA
    ORARIA (le celle sono allineate in alto: le righe a capo di una cella stanno sotto il suo orario)."""
    with tempfile.NamedTemporaryFile(suffix='.pdf', dir=PROVVISORIA, delete=False) as f:
        f.write(dati)
    try:
        xml = subprocess.run([PDFTOTEXT, '-bbox-layout', f.name, '-'], capture_output=True, timeout=120).stdout.decode('utf-8')
    finally:
        os.remove(f.name)
    righe = []
    for pagina in re.finditer(r'<page width="([\d.]+)" height="([\d.]+)">(.*?)</page>', xml, re.S):
        larga, alta = float(pagina.group(1)), float(pagina.group(2))
        larghezze = RS.larghezze_pdf(n_sale, larga - 2 * RS.MARGINE_LATO)
        bordi = [RS.MARGINE_LATO]
        for x in larghezze:
            bordi.append(bordi[-1] + x)
        parole = []
        for p in re.finditer(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>',
                             pagina.group(3)):
            x0, y0, x1, _ = (float(v) for v in p.groups()[:4])
            if y0 > alta - RS.MARGINE_SOTTO:
                continue                                              # il piede della pagina
            centro = (x0 + x1) / 2
            col = next((k for k in range(len(larghezze)) if bordi[k] <= centro < bordi[k + 1]), None)
            if col is not None:
                parole.append((y0, x0, col, unescape(p.group(5))))
        # le righe cominciano sotto l'intestazione della tabella (sopra, nella prima pagina, c'è «alle 19:38»)
        testa = min([y for y, _, col, t in parole if col == 2 and t == 'FASCIA'] or [alta])
        cime = sorted(y for y, _, col, t in parole if col == 2 and y > testa and re.fullmatch(r'\d\d:\d\d', t))
        for k, cima in enumerate(cime):
            sotto = cime[k + 1] - 3 if k + 1 < len(cime) else alta
            qui = sorted((round(y), x, col, t) for y, x, col, t in parole if cima - 3 <= y < sotto)
            righe.append(tuple(' '.join(t for _, _, c, t in qui if c == col) for col in range(len(larghezze))))
    return righe


def _norm(v):
    if v is None:
        return ''
    if isinstance(v, date):
        return v.strftime('%d/%m/%Y')
    if isinstance(v, time):
        return v.strftime('%H:%M')
    return ' '.join(str(v).split())


# ===================================================================== l'oracolo, scritto a parte
def _come_in_excel(v):
    """Come una cella scritta da testo_excel: un testo che comincia con «=» ha uno spazio davanti; il vuoto è None."""
    if v == '' or v is None:
        return None
    return ' ' + v if isinstance(v, str) and v.startswith('=') else v


def oracolo(primo, struttura=1, stati=ATTIVI, altre_strutture=False):
    """Le sale (intestazioni) e le righe attese del mese, contate minuto per minuto sugli interventi del database: per
    ogni minuto dell'orologio, quali interventi occupano quale sala. Non usa niente di report_sale."""
    s = S()
    try:
        ultimo = date(primo.year + primo.month // 12, primo.month % 12 + 1, 1) - timedelta(days=1)
        tutte = s.scalars(select(Risorsa).where(Risorsa.tipo == 'SALA_OPERATORIA')).all()
        mie = [r for r in tutte if r.struttura_id == struttura or altre_strutture]
        ids = {r.id for r in mie}
        occupa = defaultdict(set)                     # (giorno, ora) -> id degli interventi
        info = {}
        for a in s.scalars(select(Appuntamento)).all():
            if a.risorsa_id not in ids or a.stato not in stati:
                continue
            info[a.id] = (a.inizio, a.risorsa_id, a.operatore_id, a.operatore.etichetta if a.operatore else None,
                          a.prestazione.nome if a.prestazione else None)
            fine = a.fine if a.fine > a.inizio else a.inizio + timedelta(minutes=1)
            m = a.inizio
            while m < fine:
                if primo <= m.date() <= ultimo:
                    occupa[(m.date(), m.hour)].add(a.id)
                m += timedelta(minutes=1)
        usate = {info[i][1] for v in occupa.values() for i in v}
        colonne = [r for r in sorted(mie, key=lambda r: (r.ordine, r.id)) if r.attiva or r.id in usate]
        posto = {r.id: k for k, r in enumerate(colonne)}
        teste = [_come_in_excel('%s\n%s' % ((r.nome + ('' if r.attiva else ' (spenta)')).upper(), 'TIPO DI INTERVENTO'))
                 for r in colonne]
        righe = []
        g = primo
        while g <= ultimo:
            ore = [h for (x, h) in occupa if x == g]
            for h in range(min(ore + [8]), max(ore + [19]) + 1):
                quali = sorted(occupa.get((g, h), ()), key=lambda i: (info[i][0], posto[info[i][1]], i))
                chi = []
                for i in quali:
                    if info[i][2] not in chi:
                        chi.append(info[i][2])
                nomi = {info[i][2]: info[i][3] for i in quali}
                medico = ' / '.join(nomi[c] for c in chi if nomi[c] is not None)
                celle = []
                for r in colonne:
                    pezzi = []
                    for i in sorted((i for i in quali if info[i][1] == r.id), key=lambda i: (info[i][0], i)):
                        pezzo = info[i][4] or 'tipo non indicato'
                        if len(chi) > 1:
                            pezzo += ' (%s)' % (info[i][3] or 'senza chirurgo')
                        pezzi.append(pezzo)
                    celle.append(_come_in_excel(' / '.join(pezzi)))
                righe.append((g, GIORNI_IT[g.weekday()], time(h), _come_in_excel(medico)) + tuple(celle))
            g += timedelta(days=1)
        return teste, righe
    finally:
        s.close()


def righe_excel(ws):
    """Le righe dei giorni lette dal foglio: dalla 6 fino all'ultima, ogni valore com'è (le date come giorni)."""
    righe = []
    for r in range(RS.RIGA_TESTA + 1, ws.max_row + 1):
        v = [ws.cell(r, c).value for c in range(1, ws.max_column + 1)]
        if all(x is None for x in v):
            continue
        if isinstance(v[0], datetime):
            v[0] = v[0].date()
        righe.append(tuple(v))
    return righe


def confronta(attese, trovate):
    """Le differenze fra le righe attese e quelle trovate (vuoto se uguali)."""
    diverse = []
    for k in range(max(len(attese), len(trovate))):
        a = attese[k] if k < len(attese) else '(manca)'
        b = trovate[k] if k < len(trovate) else '(manca)'
        if a != b:
            diverse.append((k, a, b))
    return diverse


def teste_excel(ws):
    return [ws.cell(RS.RIGA_TESTA, c).value for c in range(5, ws.max_column + 1)]


# ===================================================================== l'Excel compilato
area('Excel compilato')


def x_contro_oracolo():
    """Ogni riga di ogni giorno dei quattro mesi, uguale all'oracolo; le sale giuste per ogni mese."""
    fatti = []
    for primo in MESI:
        ws = libro(url(primo))['Programmazione mensile']
        teste, attese = oracolo(primo)
        assert teste_excel(ws) == teste, (primo, teste_excel(ws), teste)
        diverse = confronta(attese, righe_excel(ws))
        assert not diverse, '%s: %d righe diverse, la prima %r' % (primo, len(diverse), diverse[0])
        piene = sum(1 for r in attese for x in r[3:] if x)
        giorni = len({r[0] for r in attese})
        assert giorni == RS._fine_del_mese(primo).day and piene > 150, (primo, giorni, piene)
        fatti.append('%s: %d righe, %d celle piene, %d sale' % (primo.strftime('%m/%Y'), len(attese), piene, len(teste)))
    return '; '.join(fatti)


def x_gemelli_oracolo():
    """I gemelli: con i disdetti e i non presentati, o con le sale dell'altra struttura, l'oracolo NON torna con l'Excel
    (quei dati ci sono, e il confronto li vedrebbe); una cella cambiata si vede."""
    primo = date(2026, 12, 1)
    ws = libro(url(primo))['Programmazione mensile']
    trovate = righe_excel(ws)
    teste_tutti, con_disdetti = oracolo(primo, stati=ATTIVI + ('DISDETTO', 'NON_PRESENTATO'))
    assert confronta(con_disdetti, trovate), 'i disdetti e i non presentati non cambierebbero niente: il gemello è cieco'
    assert teste_tutti != teste_excel(ws), 'Sala D (spenta, solo disdetti) dovrebbe comparire contando i disdetti'
    teste_altre, con_altre = oracolo(primo, altre_strutture=True)
    assert confronta(con_altre, trovate) or teste_altre != teste_excel(ws), 'la sala dell\'altra struttura non cambierebbe niente'
    _, attese = oracolo(primo)
    cambiata = [list(r) for r in trovate]
    cambiata[5][4] = 'Cataratta'
    assert confronta(attese, [tuple(r) for r in cambiata]), 'il confronto non vede una cella cambiata'
    return 'disdetti, altra struttura e una cella cambiata: tutti visti'


def x_casi_fissi():
    """I casi scritti a mano, letti nel foglio di dicembre (dicono la regola con parole, oltre all'oracolo)."""
    ws = libro(url(date(2026, 12, 1)))['Programmazione mensile']
    righe = righe_excel(ws)
    per = {(r[0], r[2].hour): r for r in righe}
    teste = teste_excel(ws)
    assert teste == ['SALA A\nTIPO DI INTERVENTO', 'SALA B\nTIPO DI INTERVENTO', 'SALA C (SPENTA)\nTIPO DI INTERVENTO',
                     ' =SALA STRANA\nTIPO DI INTERVENTO'], teste
    d = date
    # l'intervento iniziato il 30 novembre alle 23: a dicembre le fasce 00 e 01, da sole sopra la giornata normale
    assert per[(d(2026, 12, 1), 0)][3:5] == ('Galasso', None) and per[(d(2026, 12, 1), 0)][5] == 'Colecistectomia'
    assert per[(d(2026, 12, 1), 1)][5] == 'Colecistectomia' and (d(2026, 12, 1), 2) in per
    assert per[(d(2026, 12, 1), 8)][3:6] == ('Galasso', 'Colecistectomia', None), per[(d(2026, 12, 1), 8)]
    assert per[(d(2026, 12, 1), 9)][3:6] == ('Galasso / Lippiello Anna',
                                             'Colecistectomia (Galasso) / Ernia inguinale (Galasso)',
                                             'Cataratta (Lippiello Anna)'), per[(d(2026, 12, 1), 9)]
    assert [h for (g, h) in per if g == d(2026, 12, 2)] == list(range(6, 20))          # prima delle 08: dalle 06
    assert per[(d(2026, 12, 2), 6)][4] == per[(d(2026, 12, 2), 7)][4] == 'Artroscopia del ginocchio'
    assert per[(d(2026, 12, 2), 10)][5] == per[(d(2026, 12, 2), 11)][5] == 'Cataratta'   # a cavallo di due fasce
    assert per[(d(2026, 12, 2), 12)][5] is None
    assert [h for (g, h) in per if g == d(2026, 12, 3)] == list(range(8, 22))          # dopo le 19: fino alle 21
    assert per[(d(2026, 12, 3), 21)][3:6] == ('Lippiello Anna', None, 'Colecistectomia')
    giorno4 = [r for r in righe if r[0] == d(2026, 12, 4)]                             # disdetti e non presentati
    assert [r[2].hour for r in giorno4] == list(range(8, 20)) and all(x is None for r in giorno4 for x in r[3:]), giorno4
    assert per[(d(2026, 12, 5), 12)][3:5] == ('Fintini Ugo', 'Ernia inguinale')         # senza durata: la sua fascia
    assert per[(d(2026, 12, 6), 9)][3:7] == (' =Fittizi Lia / Testabianca Carla', 'tipo non indicato (=Fittizi Lia)', None,
                                             'Colecistectomia (Testabianca Carla)'), per[(d(2026, 12, 6), 9)]
    assert per[(d(2026, 12, 6), 10)][3:7] == ('Testabianca Carla', None, None, 'Colecistectomia')
    assert per[(d(2026, 12, 7), 11)][7] == ' =Formula strana' and per[(d(2026, 12, 7), 11)][3] == 'Galasso'
    assert per[(d(2026, 12, 7), 15)][3:] == (None, None, None, None, None), 'un ambulatorio o l\'altra struttura'
    assert per[(d(2026, 12, 31), 23)][5] == 'Cataratta' and max(h for (g, h) in per if g == d(2026, 12, 31)) == 23
    assert d(2026, 12, 6).weekday() == 6 and len([r for r in righe if r[0] == d(2026, 12, 13)]) == 12   # le domeniche
    # ottobre: il cambio dell'ora (25/10/2026): fasce dell'orologio, la 02:00 una volta sola, dalle 01 alle 19
    ott = righe_excel(libro(url(date(2026, 10, 1)))['Programmazione mensile'])
    ore25 = [r[2].hour for r in ott if r[0] == d(2026, 10, 25)]
    assert ore25 == list(range(1, 20)), ore25
    assert [r[4] for r in ott if r[0] == d(2026, 10, 25)][:3] == ['Ernia inguinale'] * 3
    assert len({r[0] for r in ott}) == 31
    # febbraio 2027: 28 giorni, e l'intervento del 28 alle 23 resta nella fascia 23 del 28
    feb = righe_excel(libro(url(date(2027, 2, 1)))['Programmazione mensile'])
    assert len({r[0] for r in feb}) == 28 and max(r[0] for r in feb) == d(2027, 2, 28)
    assert [r[4] for r in feb if r[0] == d(2027, 2, 28) and r[2].hour == 23] == ['Cataratta']
    # novembre (30 giorni) senza la Sala C: quel mese non ha interventi nella sala spenta
    nov = libro(url(date(2026, 11, 1)))['Programmazione mensile']
    assert 'SALA C (SPENTA)\nTIPO DI INTERVENTO' not in teste_excel(nov) and len({r[0] for r in righe_excel(nov)}) == 30
    assert [r[2].hour for r in righe_excel(nov) if r[0] == d(2026, 11, 30)][-1] == 23
    return 'stessa sala e ora, due chirurghi, cavallo di fasce, prima delle 08 e dopo le 19, mezzanotte, cambio dell\'ora'


def x_aspetto():
    """L'aspetto del modello di Giovanni nel foglio compilato."""
    wb = libro(url(date(2026, 12, 1)))
    assert wb.sheetnames == ['Programmazione mensile', 'Istruzioni'], wb.sheetnames
    ws = wb['Programmazione mensile']
    ultima = ws.max_column
    assert ultima == 8 and ws['A1'].value == 'PIANIFICAZIONE MENSILE SALE OPERATORIE', (ultima, ws['A1'].value)
    assert 'A1:H1' in [str(m) for m in ws.merged_cells.ranges]
    assert ws['A1'].fill.fgColor.rgb.endswith('154381') and ws['A1'].font.color.rgb.endswith('FFFFFF') and ws['A1'].font.b
    assert (ws['A2'].value, ws['B2'].value, ws['C2'].value, ws['D2'].value) == ('MESE', 12, 'ANNO', 2026)
    assert 'Clinica Prova' in ws['E2'].value and 'compilato dal Gestionale Agende' in ws['E2'].value
    assert 'TIPO DI INTERVENTO' in ws['A3'].value
    assert [ws.cell(5, c).value for c in range(1, 5)] == ['DATA', 'GIORNO', 'FASCIA ORARIA', 'MEDICO']
    assert ws.cell(5, 1).fill.fgColor.rgb.endswith('154381') and ws.cell(5, 5).fill.fgColor.rgb.endswith('4472C4')
    righe = righe_excel(ws)
    fine = RS.RIGA_TESTA + len(righe)
    assert ws.auto_filter.ref == 'A5:H%d' % fine and ws.freeze_panes == 'A6', (ws.auto_filter.ref, ws.freeze_panes)
    assert ws.print_title_rows in ('$5:$5', '5:5'), ws.print_title_rows
    assert int(ws.page_setup.paperSize) == 8 and ws.page_setup.orientation == 'landscape'
    assert ws.page_setup.fitToWidth == 1 and ws.sheet_properties.pageSetUpPr.fitToPage
    assert 'Pagina &P di &N' in ws.oddFooter.right.text and 'Clinica Prova' in ws.oddHeader.center.text
    assert 'Prova && Soci' in ws.oddFooter.left.text, ws.oddFooter.left.text
    assert [ws.column_dimensions[x].width for x in 'ABCDE'] == [12, 13, 15, 24, 27]
    # i giorni: bordo spesso sotto l'ultima fascia, fondo alterno, date e giorni al centro
    for k, r in enumerate(righe):
        riga = RS.RIGA_TESTA + 1 + k
        ultima_del_giorno = k == len(righe) - 1 or righe[k + 1][0] != r[0]
        for c in range(1, ultima + 1):
            cella = ws.cell(riga, c)
            assert (cella.border.bottom.style == 'medium') == ultima_del_giorno, (riga, c, cella.border.bottom.style)
            assert cella.font.name == 'Calibri' and cella.font.sz == 9, (riga, c)
            azzurro = cella.fill.fill_type == 'solid' and cella.fill.fgColor.rgb.endswith('EEF3FA')
            assert azzurro == (r[0].day % 2 == 0), (riga, c, r[0])
        assert ws.cell(riga, 1).number_format == 'dd/mm/yyyy' and ws.cell(riga, 3).number_format == 'hh:mm'
        assert ws.cell(riga, 1).alignment.horizontal == ws.cell(riga, 2).alignment.horizontal == 'center'
    # ogni carattere ha il nome; nessuna formula (un nome con «=» resta testo)
    for foglio in wb.worksheets:
        for riga in foglio.iter_rows():
            for c in riga:
                assert c.data_type != 'f', (foglio.title, c.coordinate, c.value)
                if c.value is not None:
                    assert c.font.name, (foglio.title, c.coordinate)
    ist = wb['Istruzioni']
    assert ist['A1'].value == 'ISTRUZIONI PER L\'UTILIZZO' and ist['A8'].value == '6.'
    assert 'non serve compilarlo' in ist['B3'].value and 'A3 orizzontale' in ist['B8'].value
    return '%d righe con bordo e fondo controllati' % len(righe)


def x_gemello_formule():
    """Il gemello di «nessuna formula»: lo stesso controllo, sul modello vuoto, le trova."""
    ws = libro(url(date(2026, 12, 1), 'modello.xlsx'))['Programmazione mensile']
    assert sum(1 for r in ws.iter_rows() for c in r if c.data_type == 'f') == 3 * RS.RIGHE_MODELLO


def x_senza_sale():
    """Una struttura senza sale: l'Excel e il PDF si aprono e lo dicono; il modello ha le quattro sale del modello."""
    wb = libro(url(date(2026, 12, 1), struttura=SENZA_SALE))
    ws = wb['Programmazione mensile']
    assert 'Nessuna sala operatoria in Poliambulatorio Senza Sale' in ws['A5'].value, ws['A5'].value
    assert ws.max_row == 5 and ws['A6'].value is None and ws.auto_filter.ref is None, (ws.max_row, ws.auto_filter.ref)
    # gemello: la stessa cella, nella struttura con le sale, è l'intestazione
    assert libro(url(date(2026, 12, 1)))['Programmazione mensile']['A5'].value == 'DATA'
    m = libro(url(date(2026, 12, 1), 'modello.xlsx', SENZA_SALE))['Programmazione mensile']
    assert teste_excel(m) == ['SALA OPERATORIA %d\nTIPO DI INTERVENTO' % k for k in (1, 2, 3, 4)], teste_excel(m)
    r = scarica(url(date(2026, 12, 1), 'compilata.pdf', SENZA_SALE), 'application/pdf')
    assert r.data[:5] == b'%PDF-' and pagine_pdf(r.data) == 1, pagine_pdf(r.data)
    if PDFTOTEXT:
        assert 'Nessuna sala operatoria in Poliambulatorio Senza Sale' in ' '.join(testo_pdf(r.data).split())
    return 'Excel, PDF e modello' + ('' if PDFTOTEXT else ' (senza pdftotext: il testo del PDF non si legge)')


def x_altra_struttura():
    """L'altra struttura ha solo la sua sala e il suo intervento; il mese sbagliato nell'indirizzo è quello di oggi."""
    ws = libro(url(date(2026, 12, 1), struttura=VILLA))['Programmazione mensile']
    assert teste_excel(ws) == ['SALA ALTRA\nTIPO DI INTERVENTO'], teste_excel(ws)
    teste, attese = oracolo(date(2026, 12, 1), struttura=VILLA)
    assert not confronta(attese, righe_excel(ws)) and any(r[4] for r in attese)
    r = scarica('/esportazioni/pianificazione-sale/non-un-mese/compilata.xlsx?struttura=1')
    oggi = date.today()
    assert 'pianificazione-sale-operatorie-%s.xlsx' % oggi.strftime('%Y-%m') in r.headers['Content-Disposition']
    ws = load_workbook(BytesIO(r.data))['Programmazione mensile']
    assert (ws['B2'].value, ws['D2'].value) == (oggi.month, oggi.year)


prova('l\'Excel contro l\'oracolo minuto per minuto, ogni giorno di ottobre, novembre, dicembre 2026 e febbraio 2027',
      x_contro_oracolo)
prova('gemelli dell\'oracolo: disdetti e non presentati, l\'altra struttura, una cella cambiata', x_gemelli_oracolo)
prova('i casi scritti a mano: stessa sala e ora, due chirurghi, fasce aggiunte, disdetti, sale spente, cambio dell\'ora',
      x_casi_fissi)
prova('l\'aspetto del modello: titolo, MESE e ANNO, intestazioni, bordi e fondi dei giorni, filtro, A3, caratteri, '
      'nessuna formula', x_aspetto)
prova('gemello di «nessuna formula»: il modello vuoto le ha', x_gemello_formule)
prova('struttura senza sale: Excel e PDF lo dicono, il modello ha le sale del modello di Giovanni', x_senza_sale)
prova('l\'altra struttura e il mese sbagliato nell\'indirizzo', x_altra_struttura)


# ===================================================================== niente pazienti
area('Niente pazienti')


def testo_libro(wb):
    pezzi = []
    for ws in wb.worksheets:
        pezzi += [str(c.value) for r in ws.iter_rows() for c in r if c.value is not None]
        pezzi += [ws.oddHeader.center.text or '', ws.oddFooter.left.text or '', ws.oddFooter.right.text or '']
    return '\n'.join(pezzi).lower()


def n_canarino():
    """Il canarino non compare nell'Excel, nel PDF e nel modello di nessun mese; il gemello: c'è nella lista operatoria
    del 1° dicembre e nella sua scheda, lette nello stesso modo (minuscole)."""
    dove_ce = [lambda: C.get('/lista-operatoria/2026-12-01?struttura=1').get_data(as_text=True).lower(),
               lambda: C.get('/pazienti/%d' % PZ[0]).get_data(as_text=True).lower()]
    for c in CERCATI:
        assert any(c in f() for f in dove_ce), 'gemello: %s non c\'è nemmeno nella lista operatoria o nella scheda' % c
    letti = 0
    for primo in MESI:
        for cosa in ('compilata.xlsx', 'modello.xlsx'):
            t = testo_libro(libro(url(primo, cosa)))
            for c in CERCATI:
                manca(t, c, dove_ce=dove_ce, perche='mai dati dei pazienti nel report (%s %s)' % (primo, cosa))
            letti += 1
        if PDFTOTEXT:
            t = testo_pdf(scarica(url(primo, 'compilata.pdf'), 'application/pdf').data).lower()
            assert len(t) > 2000, len(t)
            for c in CERCATI:
                manca(t, c, dove_ce=dove_ce, perche='mai dati dei pazienti nel PDF (%s)' % primo)
            letti += 1
    return '%d file, %d testi del canarino' % (letti, len(CERCATI))


prova('nessun dato del canarino nell\'Excel, nel PDF e nel modello (gemello: lista operatoria e scheda)', n_canarino)


# ===================================================================== il modello vuoto
area('Modello vuoto')

FORMULA_A = ('=IF(INT((ROW()-6)/12)+1<=DAY(EOMONTH(DATE($D$2,$B$2,1),0)),DATE($D$2,$B$2,1)+INT((ROW()-6)/12),"")')


def m_formule():
    wb = libro(url(date(2027, 2, 1), 'modello.xlsx'))
    assert wb.sheetnames == ['Programmazione mensile', 'Istruzioni']
    assert wb.calculation.fullCalcOnLoad, 'Excel deve ricalcolare le formule all\'apertura'
    ws = wb['Programmazione mensile']
    assert (ws['A2'].value, ws['B2'].value, ws['C2'].value, ws['D2'].value) == ('MESE', 2, 'ANNO', 2027)
    assert ws['B2'].fill.fgColor.rgb.endswith('FFF2CC') and ws['D2'].fill.fgColor.rgb.endswith('FFF2CC')
    assert ws['E2'].value == 'Modificare mese e anno nelle celle gialle.'
    assert teste_excel(ws) == ['SALA A\nTIPO DI INTERVENTO', 'SALA B\nTIPO DI INTERVENTO', ' =SALA STRANA\nTIPO DI INTERVENTO']
    for k in range(RS.RIGHE_MODELLO):
        r = 6 + k
        assert ws.cell(r, 1).value == FORMULA_A, (r, ws.cell(r, 1).value)
        assert ws.cell(r, 2).value == '=IF(A%d="","",A%d)' % (r, r), (r, ws.cell(r, 2).value)
        assert ws.cell(r, 3).value == '=IF(A%d="","",TIME(8+MOD(ROW()-6,12),0,0))' % r, (r, ws.cell(r, 3).value)
        assert ws.cell(r, 1).number_format == 'dd/mm/yyyy' and ws.cell(r, 2).number_format == '[$-410]dddd'
        assert ws.cell(r, 3).number_format == 'hh:mm'
        assert (ws.cell(r, 7).border.bottom.style == 'medium') == (k % 12 == 11)
        assert all(ws.cell(r, c).value is None for c in range(4, 8))
    assert ws.max_row == 377 and ws.auto_filter.ref == 'A5:G377' and ws.freeze_panes == 'A6'
    assert int(ws.page_setup.paperSize) == 8 and ws.page_setup.orientation == 'landscape'
    assert ws.print_title_rows in ('$5:$5', '5:5')
    ist = wb['Istruzioni']
    assert [ist.cell(r, 2).value for r in range(3, 9)] == list(RS.ISTRUZIONI_MODELLO)
    assert ist['B3'].value == 'Modificare MESE e ANNO nelle celle gialle del foglio Programmazione mensile.'
    return '372 righe di formule'


def _converti(dati, nome, cartella):
    """L'Excel convertito in PDF da LibreOffice (con un profilo suo, nella cartella della prova), poi il testo."""
    os.makedirs(cartella, exist_ok=True)
    percorso = os.path.join(cartella, nome)
    with open(percorso, 'wb') as f:
        f.write(dati)
    subprocess.run([SOFFICE, '-env:UserInstallation=file://' + os.path.join(PROVVISORIA, 'profilo-lo').replace('\\', '/'),
                    '--headless', '--convert-to', 'pdf', '--outdir', cartella, percorso],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=180)
    with open(percorso[:-5] + '.pdf', 'rb') as f:
        return testo_pdf(f.read())


def m_libreoffice():
    """Aperto con LibreOffice i giorni si calcolano: febbraio 2027 ha 28 giorni da 12 fasce, dicembre 31; gemello:
    cambiando mese e anno nelle celle gialle (febbraio 2028) compare il 29."""
    if not (SOFFICE and PDFTOTEXT):
        return 'saltata: mancano LibreOffice o pdftotext'
    cartella = os.path.join(PROVVISORIA, 'libreoffice')
    feb = _converti(scarica(url(date(2027, 2, 1), 'modello.xlsx')).data, 'febbraio.xlsx', cartella)
    for g in range(1, 29):
        assert feb.count('%02d/02/2027' % g) == 12, (g, feb.count('%02d/02/2027' % g))
    assert '29/02/2027' not in feb and '01/03/2027' not in feb
    # ogni giorno dalle 08:00 alle 19:00, con il nome del giorno in italiano (il 28/02/2027 è una domenica)
    for ora in ('08:00', '13:00', '19:00'):
        assert len(re.findall(r'\d\d/02/2027\s+\S+\s+%s' % ora, feb)) == 28, (ora, re.findall(r'\S+\s+%s' % ora, feb)[:3])
    assert re.search(r'28/02/2027\s+domenica\s+08:00', feb) and re.search(r'01/02/2027\s+lunedì\s+19:00', feb)
    dic = _converti(scarica(url(date(2026, 12, 1), 'modello.xlsx')).data, 'dicembre.xlsx', cartella)
    assert dic.count('31/12/2026') == 12 and dic.count('01/12/2026') == 12 and 'martedì' in dic
    wb = libro(url(date(2027, 2, 1), 'modello.xlsx'))
    wb['Programmazione mensile']['D2'] = 2028
    dati = BytesIO()
    wb.save(dati)
    bis = _converti(dati.getvalue(), 'bisestile.xlsx', cartella)
    assert bis.count('29/02/2028') == 12 and '29/02/2027' not in bis, bis.count('29/02/2028')
    return 'febbraio 2027, dicembre 2026 e (gemello) febbraio 2028 calcolati da LibreOffice'


prova('le formule, il mese e l\'anno, i formati e le istruzioni del modello di Giovanni', m_formule)
prova('il modello aperto con LibreOffice calcola i giorni (gemello: mese e anno cambiati)', m_libreoffice)


# ===================================================================== il PDF
area('PDF')


def p_pagine():
    """Le pagine: A3 orizzontale, la riga delle intestazioni e «Pagina X di Y» su ognuna, i caratteri Inter dentro."""
    dati = scarica(url(date(2026, 12, 1), 'compilata.pdf'), 'application/pdf').data
    r = C.get(url(date(2026, 12, 1), 'compilata.pdf'))
    assert 'attachment; filename=pianificazione-sale-operatorie-2026-12.pdf' == r.headers['Content-Disposition']
    n = pagine_pdf(dati)
    assert dati[:5] == b'%PDF-' and 6 <= n <= 14, n
    assert misure_pdf(dati) == [(1191, 842)] * n, misure_pdf(dati)                     # A3 orizzontale, ogni pagina
    assert b'+Inter-Regular' in dati and b'+Inter-Bold' in dati and b'+Manrope-Bold' in dati and b'/FontFile2' in dati
    if not PDFINFO or not PDFTOTEXT:
        return '%d pagine (senza pdfinfo o pdftotext: solo misure e caratteri)' % n
    info = subprocess.run([PDFINFO, '-f', '1', '-l', str(n), '-'], input=dati, capture_output=True).stdout.decode()
    assert info.count('pts (A3)') == n and 'Pages:           %d' % n in info, info[-400:]
    for k in range(1, n + 1):
        with tempfile.NamedTemporaryFile(suffix='.pdf', dir=PROVVISORIA, delete=False) as f:
            f.write(dati)
        t = subprocess.run([PDFTOTEXT, '-f', str(k), '-l', str(k), '-layout', f.name, '-'],
                           capture_output=True).stdout.decode()
        os.remove(f.name)
        assert 'Pagina %d di %d' % (k, n) in t, k
        for testa in ('DATA', 'GIORNO', 'FASCIA ORARIA', 'MEDICO', 'SALA A', 'SALA C (SPENTA)', 'TIPO DI INTERVENTO'):
            assert testa in t, (k, testa)
        assert 'Clinica Prova · pianificazione sale operatorie · dicembre 2026' in t and 'Prova & Soci Srl' in t
    return '%d pagine A3 orizzontali con intestazioni, testata e «Pagina X di Y»' % n


def p_celle():
    """Le celle del PDF, lette dalla posizione delle parole, sono quelle dell'Excel, riga per riga, nei quattro mesi."""
    if not PDFTOTEXT:
        return 'saltata: manca pdftotext'
    fatti = 0
    for primo in MESI:
        ws = libro(url(primo))['Programmazione mensile']
        attese = [tuple(_norm(v) for v in r) for r in righe_excel(ws)]
        dal_pdf = celle_dal_pdf(scarica(url(primo, 'compilata.pdf'), 'application/pdf').data, ws.max_column - 4)
        diverse = confronta(attese, dal_pdf)
        assert not diverse, '%s: %d righe diverse, la prima %r' % (primo, len(diverse), diverse[0])
        fatti += len(attese)
    return '%d righe uguali' % fatti


def p_gemello_celle():
    """Il gemello: un PDF fatto da un piano con una cella cambiata non torna con l'Excel (il confronto non è cieco)."""
    if not PDFTOTEXT:
        return 'saltata: manca pdftotext'
    s = S()
    try:
        piano = RS.pianificazione(s, s.get(Struttura, 1), date(2026, 12, 1))
        piano['giorni'][0]['righe'][9]['celle'][1] = 'Cataratta cambiata'
        dati = RS.documento_pdf(piano).getvalue()
    finally:
        s.close()
    ws = libro(url(date(2026, 12, 1)))['Programmazione mensile']
    attese = [tuple(_norm(v) for v in r) for r in righe_excel(ws)]
    diverse = confronta(attese, celle_dal_pdf(dati, 4))
    assert len(diverse) == 1 and 'Cataratta cambiata' in diverse[0][2], diverse[:2]


def p_senza_caratteri():
    """Senza i file dei caratteri il PDF si fa lo stesso, con l'Helvetica, e il controllo dei caratteri se ne accorge
    (il gemello di «Inter dentro»); poi i caratteri tornano."""
    vecchia = RS.cartella_caratteri
    RS._caratteri.clear()
    RS.cartella_caratteri = lambda: os.path.join(PROVVISORIA, 'non-ci-sono')
    try:
        dati = scarica(url(date(2026, 12, 1), 'compilata.pdf'), 'application/pdf').data
        assert dati[:5] == b'%PDF-' and b'+Inter-Regular' not in dati and b'Helvetica' in dati
    finally:
        RS.cartella_caratteri = vecchia
        RS._caratteri.clear()
    assert RS.caratteri_pdf()['testo'] == 'Inter'
    nomi = [f for f in os.listdir(RS.cartella_caratteri())]
    assert {'Inter-Regular.ttf', 'Inter-Bold.ttf', 'Manrope-Bold.ttf', 'OFL-Inter.txt', 'OFL-Manrope.txt'} <= set(nomi)


def p_lettere():
    """I caratteri del PDF hanno le lettere italiane e le virgolette (e quelle dei nomi stranieri più comuni)."""
    from reportlab.pdfbase import pdfmetrics
    RS.caratteri_pdf()
    for nome in ('Inter', 'Inter-Bold', 'Manrope-Bold'):
        f = pdfmetrics.getFont(nome)
        mancano = [c for c in 'àèéìòùÀÈÉÌÒÙ«»·—–€łŁřšçñ' if ord(c) not in f.face.charToGlyph]
        assert not mancano, (nome, mancano)


prova('il PDF: A3 orizzontale, intestazioni e «Pagina X di Y» su ogni pagina, i caratteri del programma dentro', p_pagine)
prova('le celle del PDF sono quelle dell\'Excel, riga per riga, nei quattro mesi', p_celle)
prova('gemello: un PDF con una cella cambiata non torna con l\'Excel', p_gemello_celle)
prova('gemello dei caratteri: senza i file il PDF si fa con l\'Helvetica e il controllo lo vede', p_senza_caratteri)
prova('le lettere italiane nei caratteri del PDF', p_lettere)


# ===================================================================== pagine e indirizzi
area('Pagine')


def g_pagina_esportazioni():
    t = C.get('/esportazioni?struttura=1&data=2026-12-09').get_data(as_text=True)
    for cosa in ('compilata.xlsx', 'compilata.pdf', 'modello.xlsx'):
        assert 'href="/esportazioni/pianificazione-sale/2026-12/%s?struttura=1"' % cosa in t, cosa
    assert 'id="pianificazione-sale"' in t and 'data-guida="esportazioni-pianificazione-sale"' in t
    assert 'download="pianificazione-sale-operatorie-2026-12.pdf"' in t and 'Questa struttura non ha sale' not in t
    # i nove pulsanti di sempre restano nove (sei senza sale)
    assert len(re.findall(r'href="/esportazioni/(giorno|settimana|mese)/', t)) == 9
    t = C.get('/esportazioni?struttura=%d&data=2027-02-03' % SENZA_SALE).get_data(as_text=True)
    assert 'href="/esportazioni/pianificazione-sale/2027-02/compilata.pdf?struttura=%d"' % SENZA_SALE in t
    assert 'Questa struttura non ha sale operatorie attive' in t
    assert len(re.findall(r'href="/esportazioni/(giorno|settimana|mese)/', t)) == 6


def g_pagine_sala():
    for indirizzo, mese in (('/sala/2026-12-09?struttura=1', '2026-12'), ('/sala/2027-02-03?struttura=1&giorni=7', '2027-02'),
                            ('/posti-letto?struttura=1&dal=2026-10-30', '2026-10')):
        t = C.get(indirizzo).get_data(as_text=True)
        i = t.find('data-guida="sala-pianificazione"')
        assert i > 0, indirizzo
        tendina = t[i:t.find('</div>', t.find('class="tendina"', i))]
        for cosa in ('compilata.xlsx', 'compilata.pdf', 'modello.xlsx'):
            assert 'href="/esportazioni/pianificazione-sale/%s/%s?struttura=1"' % (mese, cosa) in tendina, (indirizzo, cosa)
        assert 'Stampa e scarica' in tendina and 'role="menu"' in tendina


def g_nomi_dei_file():
    attesi = {'compilata.xlsx': 'pianificazione-sale-operatorie-2027-02.xlsx',
              'compilata.pdf': 'pianificazione-sale-operatorie-2027-02.pdf',
              'modello.xlsx': 'pianificazione-sale-operatorie-modello-2027-02.xlsx'}
    for cosa, nome in attesi.items():
        r = C.get(url(date(2027, 2, 1), cosa))
        assert r.status_code == 200 and r.headers['Content-Disposition'] == 'attachment; filename=' + nome, (cosa, r.headers)
    assert C.get('/esportazioni/pianificazione-sale/2026-12/altro.xlsx').status_code == 404


prova('la pagina Esportazioni: la parte della pianificazione con i tre file del mese, anche senza sale', g_pagina_esportazioni)
prova('le pagine della Sala (giorno, 7 giorni, posti letto): «Stampa e scarica» con i tre file del mese', g_pagine_sala)
prova('i nomi dei file e un indirizzo che non c\'è', g_nomi_dei_file)


shutil.rmtree(PROVVISORIA, ignore_errors=True)
for esito, ar, nome, dettaglio in esiti:
    print('%-6s [%s] %s %s' % (esito, ar, nome, dettaglio))
rotte = [e for e in esiti if e[0] != 'OK']
print('%d prove totali, %d superate, %d da sistemare' % (len(esiti), len(esiti) - len(rotte), len(rotte)))
sys.exit(1 if rotte else 0)
