# -*- coding: utf-8 -*-
"""La pianificazione mensile delle sale operatorie (1.12.8, report_sale.py; dalla 1.12.9 anche del giorno e della
settimana: l'area «Giorno e settimana»), senza browser.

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

Dalla revisione del 28/11 (ogni prova con il suo gemello):
- un giorno pieno (la «Clinica Piena», otto sale: cataratte da 20 minuti in quattro sale con quattro chirurghi, interventi
  di un'ora in otto sale con otto chirurghi, dalle 08 alle 20) e una riga sola più alta di una pagina: il PDF si fa, con
  le celle uguali all'Excel (gemello: con il giorno sempre intero, come prima, reportlab si ferma); le righe dell'Excel
  non vanno oltre i 409 punti;
- MEDICO in ordine alfabetico (senza accenti): ogni gruppo di chirurghi scritto in un modo solo in tutto il mese
  (gemello: con l'ordine d'inizio l'oracolo non torna);
- la frase delle fasce in più nelle Istruzioni e nel LEGGIMI («comincia prima delle 08:00 o finisce dopo le 20:00»), con
  l'intervento dalle 18:45 alle 20:10;
- l'Excel stampato con i giorni interi: interruzioni di pagina alla fine dei giorni, scala fissa, controllate con le
  altezze delle righe e, se c'è, con LibreOffice (gemello: il modello vuoto, senza interruzioni, divide i giorni);
- la riga 3 alta quanto il suo testo, misurato con le misure di Calibri (Carlito su Linux): con una sala e senza sale;
- la testata del modello vuoto senza mese (gemello: il compilato il mese lo ha);
- le lettere che i caratteri del PDF non hanno (→, ≥, μ, ₂, ✓, Ω): un segno simile o «?», mai un buco, anche nei testi
  fissi (gemello: → non è nei caratteri);
- le licenze di ReportLab e charset-normalizer in static/icone/LICENZE.txt.

Dalla verifica finale della M1 (29/11): il lanciatore (strumenti/confronta_rami.py) confronta il PDF senza le due date e
l'identificativo che reportlab ci scrive a ogni richiesta (gemelli: i byte di due richieste sono diversi; un altro mese e
l'autore cambiato restano diversi).

Dalle prove su Windows del 29/11 (7 da sistemare: lì il pdftotext è quello di xpdf, che arriva con Git per Windows): il
PDF si legge solo da prove_pdf.py, sempre con «-enc UTF-8» (senza, xpdf scrive in Latin-1) e da un file; all'inizio
prove_pdf.scopri() prova su un PDF piccolo se il pdftotext trovato legge il testo e sa dire la posizione delle parole
(-bbox-layout, che xpdf non ha): le prove delle celle del PDF ci sono solo se sì, altrimenti dicono «saltata:» con il nome
e la versione del pdftotext (gemelli: con Poppler la scoperta deve dire sì; con un pdftotext e un pdfinfo come quelli di
xpdf, fatti sopra quelli veri, dice no, e il testo e le misure si leggono come con Poppler). Il canarino che non c'è nel
PDF ha il suo gemello nel PDF: lo stesso canarino scritto in una cella si trova, letto nello stesso modo.

Dalla revisione del 29/11: ogni prova chiede pdftotext, pdfinfo e LibreOffice solo a c_e(), che ricorda quelli che
mancano: la riga della prova dice «saltato» e conta fra le saltate anche se il suo testo non lo dice (prima, senza
LibreOffice, la stampa dell'Excel e il suo gemello si saltavano in silenzio, e il conto delle saltate era più basso del
vero). z_senza_strumenti, per ultima, rifà senza nessuno dei tre ogni prova che li guarda (gemello: dove ci sono,
nessuna prova li dà per mancanti).

Dalle Prove su Windows del 29/11 (esecuzione 79, 30 su 31): con il pdftotext di xpdf «un giorno più alto di una pagina»
non vedeva diviso il 14/01/2027, che a pagina 7 ha una riga sola, la prima dopo le intestazioni. Il controllo cercava
data, giorno e ora di seguito nel testo -layout; l'ipotesi (non provata: xpdf qui non c'è) è che xpdf scriva quella riga
in un altro modo. Ora i giorni divisi si leggono dalle date, ovunque stiano nella pagina (_giorni_divisi), tolta solo
quella della riga «compilato … il <data> alle <ora>» a pagina 1: le prove fermano l'orologio del report al 20 del mese
(orologio()), e prima quel giorno sarebbe sembrato diviso. Lo stesso con -raw e senza opzioni; se il modo di prima vede
altre pagine, la riga della prova lo dice (il giorno, la pagina e il pezzo di testo) senza cadere (_diagnosi). Gemelli
scritti a mano, senza pdftotext (r_giorni_divisi_a_mano). Anche il modello aperto con LibreOffice si conta parola per
parola (date, fasce e nomi dei giorni), non più con data, giorno e ora di seguito.

Dalla revisione del 29/11 (win-pdf2): il pezzo di testo della diagnosi ha le righe sopra e sotto la data nelle stesse
colonne (_pezzo: si vede l'ora anche se un pdftotext la mette nella riga delle intestazioni; gemello scritto a mano,
«l'ora sopra»); -layout, -raw e senza opzioni si controllano insieme e, se cadono, la riga dice cosa vede ogni modo,
pagina per pagina, con i pezzi di testo (_divisi_in_ogni_modo, _spiega); tolto il gemello «con Poppler nessuna
diagnosi», che provava solo come il Poppler di questo PC mette le righe.

    python prove_report_sale.py
"""
import ast
import inspect
import logging
import os
import random
import re
import shutil
import subprocess
import sys
import tempfile
import traceback
import unicodedata
from collections import Counter, defaultdict
from contextlib import contextmanager
from datetime import date, datetime, time, timedelta
from html import unescape
from io import BytesIO

import prove_pdf as PP
from prove_dove import dove
from prove_gemelli import manca

CARTELLA = os.path.dirname(os.path.abspath(__file__))
PROVVISORIA = tempfile.mkdtemp(prefix='prove_report_sale_')
os.environ['LOCALAPPDATA'] = os.path.join(PROVVISORIA, 'localappdata')
os.environ['NO_PROXY'] = os.environ['no_proxy'] = '127.0.0.1,localhost'
sys.path.insert(0, CARTELLA)
logging.getLogger().setLevel(logging.CRITICAL)

from openpyxl import load_workbook  # noqa: E402
from openpyxl.utils import get_column_letter  # noqa: E402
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
CATARATTA_LUNGA = 'Facoemulsificazione della cataratta con impianto di IOL'
INIEZIONE_LUNGA = 'Iniezione intravitreale di farmaco anti-VEGF con controllo della pressione oculare'
LETTERE_STRANE = 'Laser CO₂ → μ-chirurgia ≥ 2 cm ✓ Ω'
LETTERE_NEL_PDF = 'Laser CO2 › µ-chirurgia >= 2 cm v ?'        # come deve uscire nel PDF (oracolo scritto a mano)
PDFTOTEXT = PP.PDFTOTEXT                          # [percorso] o None; si leggono solo con PP.testo e PP.info
PDFINFO = PP.PDFINFO
SCOPERTA = PP.scopri()                            # una volta sola: testo in UTF-8 e -bbox-layout, provati su un PDF piccolo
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


_mancati = []                       # gli strumenti che la prova in corso ha chiesto con c_e() e su questo PC mancano
_fatte = []                         # (nome, funzione, strumenti mancati) di ogni prova fatta, per z_senza_strumenti


def c_e(*nomi):
    """True se su questo PC ci sono tutti gli strumenti nominati ('pdftotext', 'pdfinfo', 'LibreOffice'). Se no la prova
    in corso se lo ricorda: la sua riga dice «saltato» e conta fra le saltate anche se il suo testo non lo dice (revisione
    del 29/11: senza LibreOffice la stampa dell'Excel e il suo gemello si saltavano in silenzio, e il conto «N prove
    saltate» era più basso del vero). Ogni prova chiede gli strumenti solo da qui, mai con PDFTOTEXT, PDFINFO o SOFFICE."""
    ci_sono = {'pdftotext': PDFTOTEXT, 'pdfinfo': PDFINFO, 'LibreOffice': SOFFICE}
    mancano = [n for n in nomi if not ci_sono[n]]
    _mancati.extend(n for n in mancano if n not in _mancati)
    return not mancano


def _esegui(nome, f):
    """(esito, dettaglio, mancati) di una prova. Se ha chiesto uno strumento che manca e il dettaglio non dice ancora
    «saltat» (o non lo nomina), lo dice: «saltato: senza …»."""
    del _mancati[:]
    try:
        dettaglio = f() or ''
    except AssertionError as e:
        return 'ROTTO', '%s · %s' % (dove(e), str(e) or 'asserzione fallita'), list(_mancati)
    except Exception:
        return 'ERRORE', traceback.format_exc().strip().splitlines()[-1], list(_mancati)
    non_detti = [n for n in _mancati if n.lower() not in dettaglio.lower()]
    if non_detti or (_mancati and 'saltat' not in dettaglio):
        dettaglio += '%ssaltato: senza %s' % ('; ' if dettaglio else '', ' e '.join(non_detti or _mancati))
    return 'OK', dettaglio, list(_mancati)


def prova(nome, f):
    if SOLO and not any(x in nome for x in SOLO):
        return
    esito, dettaglio, mancati = _esegui(nome, f)
    esiti.append((esito, _area[0], nome, dettaglio))
    _fatte.append((nome, f, mancati))


# ===================================================================== il mondo inventato
def mondo():
    S = crea_sessione('sqlite:///' + os.path.join(PROVVISORIA, 'mondo.db'))
    s = S()
    servizi.prepara_primo_avvio(s)
    st = s.get(Struttura, 1)
    st.nome, st.societa = 'Clinica Prova', 'Prova & Soci Srl'
    altra = Struttura(nome='Villa Esempio')
    vuota = Struttura(nome='Poliambulatorio Senza Sale')
    piena = Struttura(nome='Clinica Piena')
    s.add_all([altra, vuota, piena])
    s.flush()
    s.add_all([Risorsa(nome='Sala P%d' % k, tipo='SALA_OPERATORIA', struttura_id=piena.id, ordine=k) for k in range(1, 9)])
    s.add_all([Risorsa(nome='Sala A', tipo='SALA_OPERATORIA', struttura_id=1, ordine=50),
               Risorsa(nome='Sala B', tipo='SALA_OPERATORIA', struttura_id=1, ordine=51),
               Risorsa(nome='Sala C', tipo='SALA_OPERATORIA', struttura_id=1, ordine=52, attiva=False),
               Risorsa(nome='Sala D', tipo='SALA_OPERATORIA', struttura_id=1, ordine=53, attiva=False),
               Risorsa(nome='=Sala strana', tipo='SALA_OPERATORIA', struttura_id=1, ordine=54),
               Risorsa(nome='Sala Altra', tipo='SALA_OPERATORIA', struttura_id=altra.id, ordine=1),
               Risorsa(nome='Ambulatorio Vuoto', tipo='AMBULATORIO', struttura_id=vuota.id, ordine=1)])
    s.add_all([Operatore(cognome='Galasso', nome=''), Operatore(cognome='Lippiello', nome='Anna'),
               Operatore(cognome='Fintini', nome='Ugo'), Operatore(cognome='Testabianca', nome='Carla'),
               Operatore(cognome='=Fittizi', nome='Lia'), Operatore(cognome='Èsempini', nome='Pia'),
               Operatore(cognome='Fittizioni', nome='Sara'), Operatore(cognome='Esempiucci', nome='Dario')])
    s.add_all([Prestazione(nome='Colecistectomia', durata_min=90), Prestazione(nome='Ernia inguinale', durata_min=60),
               Prestazione(nome='Cataratta', durata_min=30), Prestazione(nome='Artroscopia del ginocchio', durata_min=60),
               Prestazione(nome='=Formula strana', durata_min=30),
               Prestazione(nome=CATARATTA_LUNGA, durata_min=20), Prestazione(nome=INIEZIONE_LUNGA, durata_min=1),
               Prestazione(nome=LETTERE_STRANE, durata_min=60)])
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
    # revisione del 28/11: il 9 dicembre MEDICO in ordine alfabetico senza accenti (Fintini comincia prima, «Èsempini»
    # va prima di «Fintini»; per i codici delle lettere «È» verrebbe dopo); 18:45-20:10 aggiunge solo la fascia delle 20
    intervento('Sala A', 'Fintini', 'Cataratta', d(2026, 12, 9, 10, 0), 30)
    intervento('Sala B', 'Èsempini', 'Ernia inguinale', d(2026, 12, 9, 10, 15), 30)
    intervento('Sala A', 'Galasso', 'Colecistectomia', d(2026, 12, 9, 18, 45), 85)
    # le lettere che i caratteri del PDF non hanno, nell'altra struttura
    intervento('Sala Altra', 'Testabianca', LETTERE_STRANE, d(2026, 12, 15, 11, 0), 60)
    # la Clinica Piena, gennaio 2027: giorni più alti di una pagina. Il 13 cataratte da 20 minuti in quattro sale con
    # quattro chirurghi (una normale lista di cataratte, il caso del revisore); il 14 un intervento di un'ora per sala
    # in otto sale con otto chirurghi (MEDICO va a capo molte volte); il 21 cataratte da 10 minuti nelle altre quattro
    # sale; dalle 08 alle 20. Qualche giorno leggero intorno
    otto = ['Galasso', 'Lippiello', 'Fintini', 'Testabianca', '=Fittizi', 'Èsempini', 'Fittizioni', 'Esempiucci']
    for k in range(4):
        for minuti in range(8 * 60, 20 * 60, 20):
            intervento('Sala P%d' % (k + 1), otto[k], CATARATTA_LUNGA, d(2027, 1, 13) + timedelta(minutes=minuti), 20)
    for k in range(8):
        for ora in range(8, 20):
            intervento('Sala P%d' % (k + 1), otto[k], 'Artroscopia del ginocchio', d(2027, 1, 14, ora), 60)
    for k in range(4):                     # il 21 ogni 10 minuti: più alto di una pagina anche nell'Excel stampato
        for minuti in range(8 * 60, 20 * 60, 10):
            intervento('Sala P%d' % (k + 5), otto[k + 4], CATARATTA_LUNGA, d(2027, 1, 21) + timedelta(minutes=minuti), 10)
    for giorno in (4, 11, 20, 27):
        intervento('Sala P%d' % (giorno % 8 + 1), otto[giorno % 8], 'Cataratta', d(2027, 1, giorno, 9, 0), 30)
    # marzo 2027: una riga sola più alta di una pagina, 60 iniezioni di un minuto nella stessa ora e sala, di due chirurghi
    for minuto in range(60):
        intervento('Sala P1', 'Fintini' if minuto % 2 else 'Galasso', INIEZIONE_LUNGA, d(2027, 3, 10, 10, minuto), 1)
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
PIENA = 4


def scarica(indirizzo, tipo='spreadsheetml'):
    r = C.get(indirizzo)
    assert r.status_code == 200 and tipo in (r.headers.get('Content-Type') or ''), (indirizzo, r.status_code,
                                                                                    r.headers.get('Content-Type'))
    return r


def libro(indirizzo):
    return load_workbook(BytesIO(scarica(indirizzo).data))


def url(primo, cosa='compilata.xlsx', struttura=1):
    return '/esportazioni/pianificazione-sale/%s/%s?struttura=%d' % (primo.strftime('%Y-%m'), cosa, struttura)


@contextmanager
def orologio(quando):
    """L'orologio del report (report_sale.datetime) fermo a 'quando': la riga «compilato dal Gestionale Agende il <data>
    alle <ora>» dell'Excel e del PDF dice quella data. Le prove dei giorni divisi la mettono al 20 del mese, così la data
    di «compilato» è un giorno del mese, lontano da pagina 1 (il caso peggiore, sempre lo stesso in ogni giorno dell'anno)."""
    vero = RS.datetime

    class Fermo(vero):
        @classmethod
        def now(cls, tz=None):
            return cls(quando.year, quando.month, quando.day, quando.hour, quando.minute)
    RS.datetime = Fermo
    try:
        yield
    finally:
        RS.datetime = vero


# ===================================================================== leggere i PDF
def testo_pdf(dati, comando=None):
    """Il testo del PDF con pdftotext -layout (-enc UTF-8, da un file: prove_pdf.testo)."""
    return PP.testo(dati, '-layout', comando=comando, cartella=PROVVISORIA)


def unito(testo):
    """Il testo con gli spazi e gli a capo ridotti a uno spazio: i controlli su più parole non dipendono da come il
    pdftotext (Poppler o xpdf) mette gli spazi in -layout."""
    return ' '.join(testo.split())


# Una data dd/mm/aaaa, ovunque stia nel testo di una pagina: una parola sola, che Poppler e xpdf scrivono uguale in ogni
# modo (-layout, -raw, senza opzioni). Prove su Windows del 29/11 (esecuzione 79): il modo di prima, DI_SEGUITO (data,
# giorno e ora di seguito), dipende da come pdftotext mette le righe, e con xpdf non vedeva il 14/01/2027 a pagina 7.
UNA_DATA = re.compile(r'(?<!\d)(\d\d/\d\d/\d{4})(?!\d)')
DI_SEGUITO = re.compile(r'(\d\d/\d\d/\d{4})\s+\S+\s+\d\d:\d\d')          # solo per _diagnosi e i gemelli


def senza_bbox():
    """None se il pdftotext di questo PC sa dire la posizione delle parole; altrimenti il «saltata: …» da scrivere."""
    if not c_e('pdftotext'):
        return 'saltata: manca pdftotext'
    if SCOPERTA.bbox:
        return 'saltata: il pdftotext di questo PC, %s, %s: le celle del PDF qui non si confrontano con l\'Excel' % (
            SCOPERTA.nome, SCOPERTA.bbox)
    return None


TITOLO_DICEMBRE = 'Pianificazione mensile sale operatorie · Clinica Prova · dicembre 2026'


def _info_del_pdf(dati, n, comando=None):
    """Quello che dice pdfinfo (-enc UTF-8, da un file): le pagine, le misure lette dai numeri (il pdfinfo di xpdf forse
    non scrive «(A3)») e il titolo, con il «·» che senza -enc UTF-8 xpdf scriverebbe in Latin-1."""
    info = PP.info(dati, '-f', '1', '-l', str(n), comando=comando, cartella=PROVVISORIA)
    assert PP.pagine_di(info) == n, info[-400:]
    assert PP.misure_di(info) == [(1191, 842)] * n, PP.misure_di(info)
    assert PP.titolo_di(info) == TITOLO_DICEMBRE, PP.titolo_di(info)


def _pagine_del_pdf(dati, n, comando=None):
    """Il testo di ogni pagina (pdftotext -f k -l k -layout): intestazioni, testata e «Pagina k di n»."""
    for k in range(1, n + 1):
        t = unito(PP.testo(dati, '-f', str(k), '-l', str(k), '-layout', comando=comando, cartella=PROVVISORIA))
        assert 'Pagina %d di %d' % (k, n) in t, k
        for testa in ('DATA', 'GIORNO', 'FASCIA ORARIA', 'MEDICO', 'SALA A', 'SALA C (SPENTA)', 'TIPO DI INTERVENTO'):
            assert testa in t, (k, testa)
        assert 'Clinica Prova · pianificazione sale operatorie · dicembre 2026' in t and 'Prova & Soci Srl' in t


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
    assert senza_bbox() is None, senza_bbox()              # chi la chiama guarda prima senza_bbox()
    xml = PP.testo(dati, '-bbox-layout', cartella=PROVVISORIA)
    righe = []
    for pagina in re.finditer(r'<page width="([\d.]+)" height="([\d.]+)">(.*?)</page>', xml, re.S):
        larga, alta = float(pagina.group(1)), float(pagina.group(2))
        larghezze = RS.larghezze_pdf(n_sale, larga - 2 * RS.MARGINE_LATO)
        bordi = [RS.MARGINE_LATO]
        for x in larghezze:
            bordi.append(bordi[-1] + x)
        parole = []
        for p in PP.PAROLA_BBOX.finditer(pagina.group(3)):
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


def alfabetico(nome):
    """L'ordine dei chirurghi in MEDICO (revisione del 28/11): alfabetico, senza accenti e senza maiuscole."""
    return (''.join(c for c in unicodedata.normalize('NFD', nome) if unicodedata.category(c) != 'Mn').lower(), nome)


def oracolo(primo, struttura=1, stati=ATTIVI, altre_strutture=False, ordine_d_inizio=False, ultimo=None):
    """Le sale (intestazioni) e le righe attese del mese (dalla 1.12.9, con 'ultimo', dei giorni da primo a ultimo: il
    giorno o la settimana), contate minuto per minuto sugli interventi del database: per ogni minuto dell'orologio,
    quali interventi occupano quale sala. Non usa niente di report_sale. MEDICO in ordine alfabetico; con
    ordine_d_inizio come prima della revisione del 28/11 (il gemello)."""
    s = S()
    try:
        ultimo = ultimo or date(primo.year + primo.month // 12, primo.month % 12 + 1, 1) - timedelta(days=1)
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
                medici = [nomi[c] for c in chi if nomi[c] is not None]
                medico = ' / '.join(medici if ordine_d_inizio else sorted(medici, key=alfabetico))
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


# ===================================================================== leggere i PDF su questo PC
area('Lettura dei PDF')


def l_scoperta():
    """Il pdftotext di questo PC, provato una volta sola all'inizio su un PDF piccolo (prove_pdf.scopri): legge il testo
    in UTF-8 (con «-enc UTF-8»)? Sa dire la posizione delle parole (-bbox-layout)? Le prove delle celle del PDF ci sono
    solo se sì. Gemello: con Poppler -bbox-layout c'è sempre, e se la scoperta dice di no sbaglia lei (le prove delle
    celle si salterebbero da sole); che sia Poppler lo dice «-v», usato solo qui, per controllare la scoperta."""
    if not c_e('pdftotext'):
        return 'saltata: manca pdftotext (le prove che leggono il testo del PDF si saltano, e lo dicono)'
    assert SCOPERTA.testo is None, 'il pdftotext di questo PC, %s, non legge bene il testo: %s' % (SCOPERTA.nome,
                                                                                                  SCOPERTA.testo)
    if PP.e_poppler(PDFTOTEXT):
        assert SCOPERTA.bbox is None, 'con Poppler -bbox-layout c\'è, ma la scoperta dice: %s' % SCOPERTA.bbox
    if SCOPERTA.bbox:
        return '%s legge il testo in UTF-8, ma %s: le prove delle celle del PDF si saltano (lo dicono una per una)' % (
            SCOPERTA.nome, SCOPERTA.bbox)
    return '%s: testo in UTF-8 e posizione delle parole' % SCOPERTA.nome


def l_gemello_xpdf():
    """Il gemello della lettura: con un pdftotext e un pdfinfo come quelli di xpdf (prove_pdf.finto_xpdf, sopra quelli
    veri) la scoperta dice sì al testo e no a -bbox-layout; il testo del PDF (con «·» e «›»), le pagine una per una e le
    misure si leggono come con il programma vero. E il finto è davvero come xpdf: chiamato senza -enc scrive «·» in
    Latin-1 (il byte 0xb7 delle prove su Windows del 29/11), così una lettura senza «-enc UTF-8» qui cadrebbe."""
    if not c_e('pdftotext'):
        return 'saltata: manca pdftotext (il finto xpdf va sopra quello vero)'
    finto = PP.finto_xpdf(os.path.join(PROVVISORIA, 'finto-xpdf'))
    scoperta = PP.scopri(finto['pdftotext'])
    assert 'xpdfreader' in scoperta.nome and scoperta.testo is None and scoperta.bbox, scoperta
    dati = scarica(url(date(2026, 12, 1), 'compilata.pdf', SENZA_SALE), 'application/pdf').data
    vero, come_xpdf = unito(testo_pdf(dati)), unito(testo_pdf(dati, comando=finto['pdftotext']))
    assert come_xpdf == vero, (come_xpdf[:300], vero[:300])
    assert 'Poliambulatorio Senza Sale · pianificazione sale operatorie · dicembre 2026' in vero and '›' in vero, vero[:300]
    file_pdf = os.path.join(PROVVISORIA, 'senza-sale.pdf')
    with open(file_pdf, 'wb') as f:
        f.write(dati)
    grezzo = subprocess.run(finto['pdftotext'] + ['-layout', file_pdf, '-'], capture_output=True, timeout=120).stdout
    assert b'\xb7' in grezzo and b'\xc2\xb7' not in grezzo, 'gemello: il finto senza -enc non scrive in Latin-1: %r' % (
        grezzo[:200],)
    dicembre = scarica(url(date(2026, 12, 1), 'compilata.pdf'), 'application/pdf').data
    _pagine_del_pdf(dicembre, pagine_pdf(dicembre), comando=finto['pdftotext'])
    fatto = 'il finto «%s» legge il testo e non ha -bbox-layout; testo uguale a quello di %s, anche pagina per pagina; ' \
        'senza -enc in Latin-1' % (PP.prima_riga_v(finto['pdftotext']), SCOPERTA.nome)
    if not (c_e('pdfinfo') and finto['pdfinfo']):
        return fatto + '; saltato: il pdfinfo come xpdf (manca pdfinfo)'
    _info_del_pdf(dicembre, pagine_pdf(dicembre), comando=finto['pdfinfo'])
    return fatto + '; pdfinfo come xpdf: pagine, misure e titolo'


prova('il pdftotext di questo PC: testo in UTF-8 e posizione delle parole, provati su un PDF piccolo (gemello: con '
      'Poppler la posizione c\'è)', l_scoperta)
prova('gemello della lettura: un pdftotext e un pdfinfo come quelli di xpdf leggono lo stesso testo, -bbox-layout no',
      l_gemello_xpdf)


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
    # dalla revisione del 28/11 scala fissa (100% fino a cinque sale) e interruzioni alla fine dei giorni: con «Adatta a»
    # Excel le ignorerebbe (r_stampa_giorni_interi)
    assert not ws.sheet_properties.pageSetUpPr.fitToPage and ws.page_setup.scale == 100, ws.page_setup.scale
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
    if not c_e('pdftotext'):
        return 'Excel, PDF e modello; saltato: il testo del PDF (manca pdftotext)'
    assert 'Nessuna sala operatoria in Poliambulatorio Senza Sale' in ' '.join(testo_pdf(r.data).split())
    return 'Excel, PDF e modello'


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


def _pdf_con_il_canarino():
    """Il gemello del PDF (prove su Windows del 29/11): lo stesso report di dicembre con il canarino scritto in una cella
    (nome, telefoni, codice fiscale, nota), letto con testo_pdf come gli altri. Se la lettura del PDF non va (testo vuoto
    o lettere perse), qui il canarino non si trova e la prova cade, invece di passare da sola."""
    s = S()
    try:
        piano = RS.pianificazione(s, s.get(Struttura, 1), date(2026, 12, 1))
        piano['giorni'][0]['righe'][9]['celle'][1] = ' '.join(
            CANARINO[k] for k in ('cognome', 'nome', 'telefono', 'telefono2', 'codice_fiscale', 'note'))
        dati = RS.documento_pdf(piano).getvalue()
    finally:
        s.close()
    return testo_pdf(dati).lower()


def n_canarino():
    """Il canarino non compare nell'Excel, nel PDF e nel modello di nessun mese; il gemello: c'è nella lista operatoria
    del 1° dicembre e nella sua scheda, lette nello stesso modo (minuscole), e per il PDF in un PDF dove è scritto, letto
    con lo stesso pdftotext (_pdf_con_il_canarino)."""
    dove_ce = [lambda: C.get('/lista-operatoria/2026-12-01?struttura=1').get_data(as_text=True).lower(),
               lambda: C.get('/pazienti/%d' % PZ[0]).get_data(as_text=True).lower()]
    for c in CERCATI:
        assert any(c in f() for f in dove_ce), 'gemello: %s non c\'è nemmeno nella lista operatoria o nella scheda' % c
    letti = 0
    nel_pdf = [_pdf_con_il_canarino()] if c_e('pdftotext') else []
    for primo in MESI:
        for cosa in ('compilata.xlsx', 'modello.xlsx'):
            t = testo_libro(libro(url(primo, cosa)))
            for c in CERCATI:
                manca(t, c, dove_ce=dove_ce, perche='mai dati dei pazienti nel report (%s %s)' % (primo, cosa))
            letti += 1
        if nel_pdf:
            t = testo_pdf(scarica(url(primo, 'compilata.pdf'), 'application/pdf').data).lower()
            assert len(t) > 2000, len(t)
            for c in CERCATI:
                manca(t, c, dove_ce=nel_pdf, perche='mai dati dei pazienti nel PDF (%s)' % primo)
            letti += 1
    return '%d file, %d testi del canarino%s' % (letti, len(CERCATI), ' (gemello del PDF: il canarino scritto in un PDF si '
                                                 'trova)' if nel_pdf else '; saltato: i PDF (manca pdftotext)')


prova('nessun dato del canarino nell\'Excel, nel PDF e nel modello (gemelli: lista operatoria, scheda e un PDF con il '
      'canarino)', n_canarino)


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


def _calendario_letto(testo, primo):
    """Il modello aperto con LibreOffice, letto parola per parola e non da come pdftotext mette le righe (Poppler e xpdf
    le mettono diverse: prove su Windows del 29/11). Nelle pagine del foglio Programmazione mensile (pdftotext le divide
    con «\\f»; senza quelle delle Istruzioni) ogni giorno del mese 12 volte e nessun altro giorno; ogni fascia dalle 08:00
    alle 19:00 una volta per giorno; ogni nome di giorno, in italiano, 12 volte per ogni giorno del mese che si chiama
    così: il nome è quello della data (in dicembre 2026 martedì, mercoledì e giovedì sono cinque, gli altri quattro)."""
    foglio = '\f'.join(p for p in testo.split('\f') if 'ISTRUZIONI PER L' not in p)
    giorni = [primo + timedelta(days=k) for k in range(RS._fine_del_mese(primo).day)]
    date_lette, attese = Counter(UNA_DATA.findall(foglio)), {g.strftime('%d/%m/%Y'): 12 for g in giorni}
    assert date_lette == attese, (primo, sorted(set(date_lette.items()) ^ set(attese.items()))[:4])
    ore = Counter(re.findall(r'(?<!\d)(\d\d:\d\d)(?!\d)', foglio))
    assert ore == {'%02d:00' % h: len(giorni) for h in range(8, 20)}, (primo, sorted(ore.items()))
    for k, nome in enumerate(GIORNI_IT):
        n = len(re.findall(r'(?<!\w)%s(?!\w)' % nome, foglio))
        assert n == 12 * sum(1 for g in giorni if g.weekday() == k), (primo, nome, n)


def m_libreoffice():
    """Aperto con LibreOffice i giorni si calcolano: febbraio 2027 ha 28 giorni da 12 fasce, dicembre 31, ognuno con il
    suo nome in italiano (_calendario_letto, parola per parola); gemello: cambiando mese e anno nelle celle gialle
    (febbraio 2028) compare il 29."""
    if not c_e('LibreOffice', 'pdftotext'):
        return 'saltata: manca %s' % ' e '.join(_mancati)
    cartella = os.path.join(PROVVISORIA, 'libreoffice')
    feb = _converti(scarica(url(date(2027, 2, 1), 'modello.xlsx')).data, 'febbraio.xlsx', cartella)
    _calendario_letto(feb, date(2027, 2, 1))
    assert '29/02/2027' not in feb and '01/03/2027' not in feb
    dic = _converti(scarica(url(date(2026, 12, 1), 'modello.xlsx')).data, 'dicembre.xlsx', cartella)
    _calendario_letto(dic, date(2026, 12, 1))
    wb = libro(url(date(2027, 2, 1), 'modello.xlsx'))
    wb['Programmazione mensile']['D2'] = 2028
    dati = BytesIO()
    wb.save(dati)
    bis = _converti(dati.getvalue(), 'bisestile.xlsx', cartella)
    _calendario_letto(bis, date(2028, 2, 1))
    assert bis.count('29/02/2028') == 12 and '29/02/2027' not in bis, bis.count('29/02/2028')
    return 'febbraio 2027, dicembre 2026 e (gemello) febbraio 2028 calcolati da LibreOffice: date, fasce e nomi dei giorni'


prova('le formule, il mese e l\'anno, i formati e le istruzioni del modello di Giovanni', m_formule)
prova('il modello aperto con LibreOffice calcola i giorni (gemello: mese e anno cambiati)', m_libreoffice)


# ===================================================================== il PDF
area('PDF')


def p_pagine():
    """Le pagine: A3 orizzontale, la riga delle intestazioni e «Pagina X di Y» su ognuna, i caratteri Inter dentro.
    pdfinfo e pdftotext ognuno per conto suo (prima senza pdfinfo, come nelle prove su Windows, non si leggeva nemmeno il
    testo delle pagine), e quello che non c'è lo dice."""
    dati = scarica(url(date(2026, 12, 1), 'compilata.pdf'), 'application/pdf').data
    r = C.get(url(date(2026, 12, 1), 'compilata.pdf'))
    assert 'attachment; filename=pianificazione-sale-operatorie-2026-12.pdf' == r.headers['Content-Disposition']
    n = pagine_pdf(dati)
    assert dati[:5] == b'%PDF-' and 6 <= n <= 14, n
    assert misure_pdf(dati) == [(1191, 842)] * n, misure_pdf(dati)                     # A3 orizzontale, ogni pagina
    assert b'+Inter-Regular' in dati and b'+Inter-Bold' in dati and b'+Manrope-Bold' in dati and b'/FontFile2' in dati
    fatto, saltato = ['%d pagine A3 orizzontali (misure e caratteri nel file)' % n], []
    if c_e('pdfinfo'):
        _info_del_pdf(dati, n)
        fatto.append('pdfinfo: pagine, misure e titolo')
    else:
        saltato.append('manca pdfinfo (pagine, misure e titolo letti da pdfinfo)')
    if c_e('pdftotext'):
        _pagine_del_pdf(dati, n)
        fatto.append('pdftotext: intestazioni, testata e «Pagina X di Y» su ogni pagina')
    else:
        saltato.append('manca pdftotext (il testo delle pagine)')
    return '; '.join(fatto) + ('; saltato: ' + '; '.join(saltato) if saltato else '')


def p_celle():
    """Le celle del PDF, lette dalla posizione delle parole, sono quelle dell'Excel, riga per riga, nei quattro mesi."""
    if senza_bbox():
        return senza_bbox()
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
    if senza_bbox():
        return senza_bbox()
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


def p_confronta_rami():
    """Il lanciatore (strumenti/confronta_rami.py) confronta il PDF senza la data e l'identificativo che reportlab ci scrive
    a ogni richiesta (DATA_DEL_PDF; verifica finale della M1, 29/11/2026: prima lo stesso programma, chiesto due volte,
    dava due PDF diversi, e il confronto con il ramo principale non poteva mai dare 0). Gemelli: i byte delle due
    richieste sono davvero diversi; un altro mese, e lo stesso PDF con l'autore cambiato, restano diversi. Il PDF scrive
    anche «compilato … alle HH:MM»: se il minuto scatta fra le due richieste (una volta su 50 circa: nella verifica del
    29/11 cadeva così, a caso, in una cartella sola) le due si rifanno, letto il minuto dallo stesso orologio del report,
    come fa il lanciatore con una pagina diversa."""
    import time as orologio
    sys.path.insert(0, os.path.join(CARTELLA, 'strumenti'))
    import confronta_rami as CR

    def per_il_confronto(dati):
        return CR.riassunto(200, {'Content-Type': 'application/pdf'}, dati, True)[0]
    indirizzo = url(date(2026, 12, 1), 'compilata.pdf')
    for _ in range(3):
        minuto = RS.datetime.now().strftime('%H:%M')
        uno = scarica(indirizzo, 'application/pdf').data
        orologio.sleep(1.1)                     # un secondo dopo: cambia anche la data scritta nel file
        due = scarica(indirizzo, 'application/pdf').data
        if RS.datetime.now().strftime('%H:%M') == minuto:
            break                               # «alle HH:MM» è lo stesso nei due PDF
    assert uno != due, 'i due PDF hanno gli stessi byte: reportlab non li scrive più diversi, il gemello va rifatto'
    assert len(CR.DATA_DEL_PDF.findall(uno)) == 3, CR.DATA_DEL_PDF.findall(uno)     # le due date e l'identificativo
    assert per_il_confronto(uno) == per_il_confronto(due), 'lo stesso PDF un secondo dopo è diverso per il confronto'
    altro = scarica(url(date(2026, 11, 1), 'compilata.pdf'), 'application/pdf').data
    assert per_il_confronto(altro) != per_il_confronto(uno), 'un altro mese è uguale per il confronto'
    autore = uno.replace(b'/Author (', b'/Author (X', 1)
    assert autore != uno and per_il_confronto(autore) != per_il_confronto(uno), 'l\'autore cambiato non si vede'
    return 'lo stesso PDF un secondo dopo è uguale per il confronto (tolte le date e l\'identificativo); un altro mese ' \
        'e l\'autore cambiato no'


prova('il PDF: A3 orizzontale, intestazioni e «Pagina X di Y» su ogni pagina, i caratteri del programma dentro', p_pagine)
prova('il lanciatore confronta il PDF senza la data e l\'identificativo di reportlab (gemelli: un altro mese, l\'autore)',
      p_confronta_rami)
prova('le celle del PDF sono quelle dell\'Excel, riga per riga, nei quattro mesi', p_celle)
prova('gemello: un PDF con una cella cambiata non torna con l\'Excel', p_gemello_celle)
prova('gemello dei caratteri: senza i file il PDF si fa con l\'Helvetica e il controllo lo vede', p_senza_caratteri)
prova('le lettere italiane nei caratteri del PDF', p_lettere)


# ===================================================================== revisione del 28/11
area('Revisione del 28/11')


def _pdf_libreoffice(dati, nome):
    """L'Excel convertito in PDF da LibreOffice (profilo suo, nella cartella della prova): i byte del PDF."""
    cartella = os.path.join(PROVVISORIA, 'libreoffice-stampa')
    os.makedirs(cartella, exist_ok=True)
    percorso = os.path.join(cartella, nome)
    with open(percorso, 'wb') as f:
        f.write(dati)
    subprocess.run([SOFFICE, '-env:UserInstallation=file://' + os.path.join(PROVVISORIA, 'profilo-lo').replace('\\', '/'),
                    '--headless', '--convert-to', 'pdf', '--outdir', cartella, percorso],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=180)
    with open(percorso[:-5] + '.pdf', 'rb') as f:
        return f.read()


def _pagina_per_pagina(dati, modo='-layout'):
    """Il testo di ogni pagina di un PDF (pdftotext una pagina alla volta, con -layout, o con 'modo': '-raw', o None senza
    opzioni). Le pagine le dice pdfinfo, se c'è, altrimenti gli oggetti /Page del file; mai zero: un elenco vuoto farebbe
    passare da soli i controlli «su ogni pagina» (prima, senza pdfinfo e con un PDF compresso, poteva succedere)."""
    with tempfile.NamedTemporaryFile(suffix='.pdf', dir=PROVVISORIA, delete=False) as f:
        f.write(dati)
    try:
        n = PP.pagine_di(PP.info(f.name)) if PDFINFO else pagine_pdf(dati)
        assert n, 'non so quante pagine ha il PDF (pdfinfo: %s)' % ('c\'è' if PDFINFO else 'manca')
        opzioni = [modo] if modo else []
        return [PP.testo(f.name, '-f', str(k), '-l', str(k), *opzioni) for k in range(1, n + 1)]
    finally:
        os.remove(f.name)


def _pagine_dei_giorni(pagine, compilato=None, cerca=UNA_DATA, rigido=True):
    """{data: le pagine (da 1) dove c'è}: ogni data che 'cerca' trova nel testo di una pagina, ovunque stia, e non da
    come pdftotext mette le righe e gli spazi (Poppler e xpdf li mettono diversi: prove su Windows del 29/11). L'unica
    data che non è di una riga della tabella è quella della riga «compilato dal Gestionale Agende il <data> alle <ora>»
    (report_sale.riga_compilato, nel PDF e nell'Excel), a pagina 1: 'compilato' è quella data, e a pagina 1 si conta una
    volta di meno (così un giorno che ha davvero una riga a pagina 1 resta lì). Con 'rigido' la data deve esserci, se
    no la prova cade: una riga «compilato» che non si trova non conta mai in silenzio. Il modello vuoto la riga non ce
    l'ha, e le Istruzioni non hanno date (chi le chiama toglie lo stesso le pagine delle Istruzioni)."""
    dove = defaultdict(set)
    for k, testo in enumerate(pagine, start=1):
        quante = Counter(cerca.findall(testo))
        if k == 1 and compilato:
            assert quante[compilato] or not rigido, 'la data della riga «compilato», %s, non è a pagina 1: %r' % (
                compilato, unito(testo)[:300])
            quante[compilato] -= 1
        for g, n in quante.items():
            if n > 0:
                dove[g].add(k)
    return dove


def _giorni_divisi(pagine, alti=(), compilato=None):
    """I giorni (dd/mm/aaaa) che compaiono in più di una pagina, tolti quelli in 'alti' (più alti di una pagina) e la data
    della riga «compilato» a pagina 1 (vedi _pagine_dei_giorni)."""
    return sorted(g for g, p in _pagine_dei_giorni(pagine, compilato).items() if len(p) > 1 and g not in alti)


def _giorni_divisi_di_prima(pagine, alti=()):
    """Il _giorni_divisi fino al 29/11, tale e quale, per i gemelli: data, giorno e ora di seguito, anche la riga
    «compilato … il <data> alle <ora>» (che così, con la data di un giorno del mese, divideva quel giorno)."""
    dove = defaultdict(set)
    for k, t in enumerate(pagine):
        for g in re.findall(r'(\d\d/\d\d/\d{4})\s+\S+\s+\d\d:\d\d', t):
            dove[g].add(k)
    return sorted(g for g, p in dove.items() if len(p) > 1 and g not in alti)


def _pezzo(testo, g):
    """Le righe intorno alla prima volta che c'è la data g, come le scrive pdftotext, tutte prese nelle stesse colonne
    della pagina (da 80 prima della data a 90 dopo la data; poi gli spazi di fila ridotti a uno): le due righe prima, la
    riga della data e le righe dopo fino a 120 caratteri, ognuna al massimo 90. In tutto al massimo 400 caratteri: si
    vede dove sta l'ora della riga della data, nella stessa riga, sopra (con le intestazioni), sotto o più avanti.
    Revisione del 29/11 (win-pdf2): prima della riga di sopra c'era solo la fine, cioè le intestazioni dell'ultima sala,
    e l'ora messa lì da un pdftotext non si vedeva."""
    righe = testo.replace('\r\n', '\n').split('\n')
    k = next(i for i, x in enumerate(righe) if g in x)
    i = righe[k].find(g)
    da, a = max(0, i - 80), i + len(g) + 90

    def colonne(x):
        return re.sub(r'[ \t]+', ' ', x[da:a]).rstrip()
    pezzi = [colonne(x) for x in righe[max(0, k - 2):k + 1]]
    resto = 120
    for x in righe[k + 1:]:
        if resto <= 0:
            break
        pezzi.append(colonne(x)[:min(90, resto)])
        resto -= len(pezzi[-1]) + 1
    return '\n'.join(pezzi)[:400]


def _inizio_della_tabella(testo):
    """L'inizio della tabella di una pagina, come lo scrive pdftotext: le righe dopo l'ultima con «INTERVENTO» (la riga
    delle intestazioni), gli spazi di fila ridotti a uno, ognuna al massimo 90 caratteri e in tutto al massimo 250; senza
    intestazioni, l'inizio della pagina. Per _spiega: lì c'è la riga di un giorno che quel modo non vede."""
    righe = testo.replace('\r\n', '\n').split('\n')
    k = max((i for i, x in enumerate(righe) if 'INTERVENTO' in x), default=-1)
    return '\n'.join(re.sub(r'[ \t]+', ' ', x).rstrip()[:90] for x in righe[k + 1:])[:250]


def _per_data(g):
    return g[6:], g[3:5], g[:2]


def _con(modo):
    """«con -layout», «con -raw», «senza opzioni»: il modo di pdftotext detto in una frase."""
    return modo if modo.startswith('senza') else 'con ' + modo


def _spiega(modi, giorni, compilato=None):
    """Per il messaggio di una prova che cade sui giorni divisi: in che pagine ogni modo di pdftotext ('modi': {nome del
    modo: il testo delle pagine}, il primo è quello della prova, -layout) vede ciascuno dei 'giorni'; e per ogni pagina
    dove un modo vede un giorno e un altro no, la pagina, il giorno, il pezzo di testo di chi lo vede (_pezzo) e
    l'inizio della tabella di chi non lo vede (_inizio_della_tabella), al massimo tre. Se tutti i modi vedono le stesse
    pagine lo dice: allora è il PDF a essere diverso (o quel pdftotext lo legge così in ogni modo), non come un modo
    mette le righe. Revisione del 29/11 (win-pdf2): prima la riga diceva solo le pagine di -layout, e dal registro di
    Windows non si poteva capire quale delle due."""
    nomi = list(modi)
    dove = {m: _pagine_dei_giorni(t, compilato, rigido=False) for m, t in modi.items()}
    parti = ['%s %s' % (_con(m), _dove_sono(modi[m], giorni, compilato)) for m in nomi]
    diversi = []
    for g in giorni:
        for k in sorted(set().union(*(dove[m].get(g, set()) for m in nomi))):
            vedono = [m for m in nomi if k in dove[m].get(g, ())]
            if len(vedono) < len(nomi):
                non = [m for m in nomi if m not in vedono]
                diversi.append('a pagina %d il %s si vede %s, non %s: %s %r; %s %r' % (
                    k, g, ' e '.join(_con(m) for m in vedono), ' e '.join(_con(m) for m in non), _con(vedono[0]),
                    _pezzo(modi[vedono[0]][k - 1], g), _con(non[0]), _inizio_della_tabella(modi[non[0]][k - 1])))
    if not diversi:
        parti.append('tutti i modi vedono le stesse pagine: è il PDF (o quel pdftotext lo legge così in ogni modo)')
    return '; '.join(parti + diversi[:3]) + ('; e altre %d pagine' % (len(diversi) - 3) if len(diversi) > 3 else '')


def _divisi_in_ogni_modo(modi, attesi, compilato=None, alti=()):
    """I giorni divisi (_giorni_divisi) devono essere 'attesi' in ogni modo di pdftotext ('modi': {nome: il testo delle
    pagine}, il primo -layout). Se no la prova cade, e il messaggio dice i giorni divisi di ogni modo, _spiega (pagine e
    pezzi di testo di ogni modo) e la _diagnosi del primo. Revisione del 29/11 (win-pdf2): prima -layout si controllava
    da solo e per primo, e se cadeva -raw e senza opzioni non si guardavano più."""
    divisi = {m: _giorni_divisi(t, alti, compilato) for m, t in modi.items()}
    if any(d != attesi for d in divisi.values()):
        giorni = sorted(set(attesi).union(*divisi.values()), key=_per_data)
        diagnosi = _diagnosi(modi[next(iter(modi))], compilato)
        raise AssertionError('divisi %s invece di %s: %s%s' % (
            ', '.join('%s %s' % (_con(m), d) for m, d in divisi.items()), attesi, _spiega(modi, giorni, compilato),
            '; ' + diagnosi if diagnosi else ''))
    return divisi


def _diagnosi(pagine, compilato=None):
    """Per le prove su Windows (xpdf): dove il modo di prima (DI_SEGUITO: data, giorno e ora di seguito) e quello nuovo
    (la data ovunque) non vedono un giorno nelle stesse pagine, il giorno, la pagina e il pezzo di testo di quella riga
    come lo scrive questo pdftotext (repr). '' se vedono le stesse. La prova non cade per questo: lo scrive nella sua
    riga, e il registro dice cosa fa quel pdftotext."""
    nuovo = _pagine_dei_giorni(pagine, compilato)
    prima = _pagine_dei_giorni(pagine, compilato, DI_SEGUITO, rigido=False)
    note = []
    for g in sorted(set(nuovo) | set(prima), key=_per_data):
        for k in sorted(nuovo.get(g, set()) ^ prima.get(g, set())):
            chi = 'il modo di prima non vede' if k in nuovo.get(g, ()) else 'solo il modo di prima vede'
            note.append('%s il %s a pagina %d: %r' % (chi, g, k, _pezzo(pagine[k - 1], g)))
    if not note:
        return ''
    return 'diagnosi (il modo di prima: data, giorno e ora di seguito): %s%s' % (
        '; '.join(note[:3]), '; e altre %d' % (len(note) - 3) if len(note) > 3 else '')


def _dove_sono(pagine, giorni, compilato=None):
    """«13/01/2027 a pagina 4, 5; …»: le pagine dei giorni dati (con la data ovunque), per i messaggi."""
    dove = _pagine_dei_giorni(pagine, compilato, rigido=False)
    return '; '.join('%s a pagina %s' % (g, ', '.join(str(k) for k in sorted(dove.get(g, ()))) or 'nessuna')
                     for g in giorni)


def r_giorno_pieno():
    """Un giorno più alto di una pagina A3: prima il PDF non si faceva (LayoutError, «Qualcosa non è andato»). Ora si fa,
    il giorno si divide fra due pagine con le intestazioni ripetute, e le celle sono quelle dell'Excel, che è uguale
    all'oracolo. Gemello: con il giorno sempre intero, come prima, reportlab si ferma.
    Prove su Windows del 29/11 (esecuzione 79): con xpdf il 14 non sembrava diviso. I giorni divisi si leggono dalle
    date, ovunque stiano nella pagina (_giorni_divisi), e sono gli stessi con -layout, con -raw e senza opzioni,
    controllati tutti insieme (_divisi_in_ogni_modo: se la prova cade, la riga dice cosa vede ogni modo, pagina per
    pagina, con i pezzi di testo). Il PDF si chiede con l'orologio del report fermo al 20/01/2027: la data della riga
    «compilato» è a pagina 1 e il 20 sta in un'altra pagina sola, e non deve sembrare diviso (con il modo di prima lo
    sembrava). Se il modo di prima vede altre pagine, la riga lo dice (_diagnosi) senza cadere, con qualsiasi pdftotext:
    anche con Poppler (revisione del 29/11, win-pdf2: il gemello «con Poppler nessuna diagnosi» provava solo come il
    Poppler di questo PC mette le righe, e con un altro Poppler la prova sarebbe caduta da sola)."""
    primo, compilato = date(2027, 1, 1), '20/01/2027'
    ws = libro(url(primo, struttura=PIENA))['Programmazione mensile']
    teste, attese = oracolo(primo, struttura=PIENA)
    assert teste_excel(ws) == teste and len(teste) == 8, teste_excel(ws)
    diverse = confronta(attese, righe_excel(ws))
    assert not diverse, '%d righe diverse, la prima %r' % (len(diverse), diverse[0])
    with orologio(datetime(2027, 1, 20, 9, 5)):
        r = C.get(url(primo, 'compilata.pdf', PIENA))
    assert r.status_code == 200 and r.data[:5] == b'%PDF-', (r.status_code, r.data[:300])
    n = pagine_pdf(r.data)
    assert misure_pdf(r.data) == [(1191, 842)] * n, misure_pdf(r.data)
    fatto = '%d pagine' % n
    if c_e('pdftotext'):
        modi = {'-layout': _pagina_per_pagina(r.data), '-raw': _pagina_per_pagina(r.data, '-raw'),
                'senza opzioni': _pagina_per_pagina(r.data, None)}
        pagine = modi['-layout']
        assert all(len(t) == n for t in modi.values()), ({m: len(t) for m, t in modi.items()}, n)
        pieni = ['13/01/2027', '14/01/2027', '21/01/2027']
        _divisi_in_ogni_modo(modi, pieni, compilato)                    # solo i tre giorni pieni, in ogni modo
        diagnosi = _diagnosi(pagine, compilato)
        for modo in ('-raw', 'senza opzioni'):
            assert modi[modo] != pagine, 'gemello: %s il testo è quello di -layout, il confronto non prova niente' % modo
        venti = _pagine_dei_giorni(pagine, compilato)[compilato]
        assert len(venti) == 1 and 1 not in venti, 'gemello: il 20 non è in una pagina sola dopo la 1: %s' % sorted(venti)
        assert all('FASCIA' in t and 'SALA P8' in unito(t) for t in pagine)  # con otto sale «FASCIA ORARIA» va a capo
        fatto += ', divisi solo il 13, il 14 e il 21 (%s), anche con -raw e senza opzioni; la data di «compilato», ' \
            'il 20, non lo divide%s' % (_dove_sono(pagine, pieni, compilato), '; ' + diagnosi if diagnosi else '')
    if senza_bbox():
        fatto += '; %s' % senza_bbox()
    else:
        trovate = celle_dal_pdf(r.data, 8)
        diverse = confronta([tuple(_norm(v) for v in x) for x in righe_excel(ws)], trovate)
        assert not diverse, '%d righe del PDF diverse dall\'Excel, la prima %r' % (len(diverse), diverse[0])
        fatto += ', %d righe uguali all\'Excel' % len(trovate)
    # il gemello: lo stesso piano con il giorno sempre intero (il NOSPLIT su ogni giorno, come prima)
    from reportlab.platypus.doctemplate import LayoutError
    s = S()
    vecchia = RS.giorno_in_una_pagina
    try:
        piano = RS.pianificazione(s, s.get(Struttura, PIENA), primo)
        RS.giorno_in_una_pagina = lambda alto, posto: True
        try:
            RS.documento_pdf(piano)
            raise AssertionError('gemello: con il giorno sempre intero il PDF si fa lo stesso: il giorno non è pieno')
        except LayoutError:
            pass
    finally:
        RS.giorno_in_una_pagina = vecchia
        s.close()
    return fatto


def r_riga_piu_alta_di_una_pagina():
    """Una riga sola più alta di una pagina (60 iniezioni nella stessa ora e sala): il PDF si fa e ha tutte le 60 voci;
    nell'Excel nessuna riga va oltre i 409 punti (Excel non ne accetta di più alte)."""
    primo = date(2027, 3, 1)
    r = C.get(url(primo, 'compilata.pdf', PIENA))
    assert r.status_code == 200 and r.data[:5] == b'%PDF-', r.status_code
    ws = libro(url(primo, struttura=PIENA))['Programmazione mensile']
    alte = [ws.row_dimensions[k].height or 15 for k in range(1, ws.max_row + 1)]
    assert max(alte) == RS.RIGA_MASSIMA == 409, max(alte)
    cella = [x for x in righe_excel(ws) if x[0] == date(2027, 3, 10) and x[2] == time(10)][0][4]
    assert cella.count('(Fintini Ugo)') == 30 and cella.count('(Galasso)') == 30, cella[:200]
    if not c_e('pdftotext'):
        return 'solo il PDF fatto; saltato: il suo testo (manca pdftotext)'
    t = testo_pdf(r.data)
    parole = t.split()
    assert parole.count('(Galasso)') == 30 and parole.count('Ugo)') == 30, (parole.count('(Galasso)'), parole.count('Ugo)'))
    return '%d pagine, le 60 voci tutte nel PDF' % pagine_pdf(r.data)


def r_medico_in_ordine():
    """MEDICO in ordine alfabetico (senza accenti): in tutto il mese ogni gruppo di chirurghi è scritto in un modo solo,
    nel filtro della colonna una voce per gruppo. Prima l'ordine era quello d'inizio nella fascia: la stessa coppia
    cambiava ordine da un'ora all'altra. Gemello: l'oracolo con l'ordine d'inizio non torna con l'Excel."""
    fatti = []
    for primo, struttura in ((date(2026, 12, 1), 1), (date(2026, 10, 1), 1), (date(2027, 1, 1), PIENA)):
        ws = libro(url(primo, struttura=struttura))['Programmazione mensile']
        valori = {x[3] for x in righe_excel(ws) if x[3]}
        gruppi = defaultdict(set)
        for v in valori:
            nomi = v.strip().split(' / ')
            assert nomi == sorted(nomi, key=alfabetico), v
            gruppi[frozenset(nomi)].add(v)
        assert all(len(v) == 1 for v in gruppi.values()), [v for v in gruppi.values() if len(v) > 1][:3]
        _, con_inizio = oracolo(primo, struttura=struttura, ordine_d_inizio=True)
        diverse = confronta(con_inizio, righe_excel(ws))
        assert diverse, 'gemello: con l\'ordine d\'inizio l\'oracolo tornerebbe lo stesso (nessun caso dove l\'ordine conta)'
        fatti.append('%s: %d valori per %d gruppi (con l\'ordine d\'inizio %d righe diverse)'
                     % (primo.strftime('%m/%Y'), len(valori), len(gruppi), len(diverse)))
    ws = libro(url(date(2026, 12, 1)))['Programmazione mensile']
    per = {(x[0], x[2].hour): x for x in righe_excel(ws)}
    # Fintini comincia alle 10:00, Èsempini alle 10:15: in ordine alfabetico senza accenti Èsempini va prima
    assert per[(date(2026, 12, 9), 10)][3] == 'Èsempini Pia / Fintini Ugo', per[(date(2026, 12, 9), 10)]
    assert per[(date(2026, 12, 9), 10)][4:6] == ('Cataratta (Fintini Ugo)', 'Ernia inguinale (Èsempini Pia)')
    return '; '.join(fatti)


def r_fasce_in_piu():
    """La regola delle fasce in più, detta giusta nelle Istruzioni e nel LEGGIMI: «comincia prima delle 08:00 o finisce
    dopo le 20:00» (prima «dopo le 20:00», che fa pensare all'inizio). L'intervento dalle 18:45 alle 20:10 aggiunge la
    fascia delle 20:00 e basta."""
    frase = ('Un intervento che comincia prima delle 08:00 o finisce dopo le 20:00 aggiunge a quel giorno le fasce che '
             'servono.')
    assert RS.FASCE_IN_PIU == frase, RS.FASCE_IN_PIU
    ist = libro(url(date(2026, 12, 1)))['Istruzioni']
    assert frase in ist['B4'].value and 'prima delle 08:00 o dopo le 20:00' not in ist['B4'].value, ist['B4'].value
    with open(os.path.join(CARTELLA, 'LEGGIMI.md'), encoding='utf-8') as f:
        leggimi = ' '.join(f.read().split())
    assert frase in leggimi, 'la frase delle fasce in più non è nel LEGGIMI'
    righe = [x for x in righe_excel(libro(url(date(2026, 12, 1)))['Programmazione mensile']) if x[0] == date(2026, 12, 9)]
    assert [x[2].hour for x in righe] == list(range(8, 21)), [x[2].hour for x in righe]
    assert righe[-1][3:5] == ('Galasso', 'Colecistectomia') and righe[-2][4] == 'Colecistectomia', righe[-2:]


def _altezze_pagine(ws):
    """Le righe del foglio divise in pagine come le stampa Excel: le interruzioni scritte nel file, poi a capo dove una
    riga non ci sta più. Misure lette dal file: A3 orizzontale, margini, scala, riga 5 ripetuta."""
    alto = 841.89 - (ws.page_margins.top + ws.page_margins.bottom) * 72
    posto = alto * 100.0 / ws.page_setup.scale
    h = {r: ws.row_dimensions[r].height or 15 for r in range(1, ws.max_row + 1)}
    rotture = {b.id for b in ws.row_breaks.brk}
    pagine, usato, pagina = [], 0, []
    for r in range(1, ws.max_row + 1):
        if pagina and usato + h[r] > posto:
            pagine.append(pagina)
            pagina, usato = [], h[5]
        pagina.append(r)
        usato += h[r]
        if r in rotture:
            pagine.append(pagina)
            pagina, usato = [], h[5]
    if pagina:
        pagine.append(pagina)
    return pagine


def r_stampa_giorni_interi():
    """L'Excel compilato stampato non divide i giorni fra due pagine, come il PDF: interruzioni di pagina alla fine dei
    giorni e scala fissa (con «Adatta a» Excel le ignora). Con le altezze delle righe del file ogni pagina ha solo giorni
    interi (tranne quelli più alti di una pagina); con LibreOffice, se c'è, ogni giorno sta in una pagina e ogni pagina
    ha tutte le colonne. Gemello: il modello vuoto, senza interruzioni, divide i giorni.
    Prove su Windows del 29/11: i giorni divisi si leggono dalle date (_giorni_divisi), e l'Excel si chiede con
    l'orologio del report fermo al 20 del mese: la data della riga «compilato» (riga 2, a pagina 1) è un giorno del mese
    che sta in un'altra pagina sola, e non deve sembrare diviso (con il modo di prima lo sembrava: in dicembre 2026 la
    prova sarebbe caduta da sola). Se il modo di prima vede altre pagine, la riga lo dice (_diagnosi). Se un giorno
    sembra diviso, prima di cadere la prova legge anche -raw e senza opzioni, e la riga dice cosa vede ogni modo
    (_divisi_in_ogni_modo, revisione del 29/11, win-pdf2)."""
    fatti = []
    for primo, struttura in ((date(2026, 12, 1), 1), (date(2027, 1, 1), PIENA)):
        oggi = datetime(primo.year, primo.month, 20, 9, 5)
        compilato = oggi.strftime('%d/%m/%Y')
        with orologio(oggi):
            dati = scarica(url(primo, struttura=struttura)).data
        ws = load_workbook(BytesIO(dati))['Programmazione mensile']
        assert not ws.sheet_properties.pageSetUpPr.fitToPage, 'con «Adatta a» Excel ignora le interruzioni di pagina'
        n_sale = ws.max_column - 4
        larghezza = sum(ws.column_dimensions[c].width for c in 'ABCD') + 27 * n_sale
        # la scala: 100% con quattro sale; con otto quella che fa stare le colonne in una pagina (anche con le misure di
        # LibreOffice, un poco più larghe di quelle di Excel: lo controlla la conversione qui sotto)
        assert ws.page_setup.scale == 100 if n_sale <= 5 else 50 <= ws.page_setup.scale < 100, (n_sale, ws.page_setup.scale)
        assert larghezza * 5.25 * ws.page_setup.scale / 100 <= 1190.55 - 0.8 * 72, (n_sale, larghezza, ws.page_setup.scale)
        righe = righe_excel(ws)
        giorno_di = {RS.RIGA_TESTA + 1 + k: x[0] for k, x in enumerate(righe)}
        rotture = sorted(b.id for b in ws.row_breaks.brk)
        assert rotture, 'nessuna interruzione di pagina'
        # i giorni più alti di una pagina (righe del giorno più la riga 5 ripetuta oltre il posto della pagina): solo
        # quelli si possono dividere. Nella Clinica Piena c'è il 21 gennaio (cataratte ogni 10 minuti in quattro sale)
        posto = (841.89 - (ws.page_margins.top + ws.page_margins.bottom) * 72) * 100.0 / ws.page_setup.scale
        alto_giorno = defaultdict(float)
        for r, g in giorno_di.items():
            alto_giorno[g] += ws.row_dimensions[r].height or 15
        alti = sorted(g.strftime('%d/%m/%Y') for g, a in alto_giorno.items() if a + ws.row_dimensions[5].height > posto)
        assert bool(alti) == (struttura == PIENA), alti
        for b in rotture:                                 # ogni interruzione alla fine di un giorno
            assert giorno_di[b] != giorno_di.get(b + 1), (b, giorno_di[b])
        # un giorno è diviso se la prima riga di una pagina è dello stesso giorno della riga prima
        divisi = {giorno_di[p[0]] for p in _altezze_pagine(ws) if p[0] in giorno_di and giorno_di.get(p[0] - 1) == giorno_di[p[0]]}
        assert sorted(g.strftime('%d/%m/%Y') for g in divisi) == sorted(alti), divisi
        fatto = '%s: scala %d%%, %d interruzioni' % (primo.strftime('%m/%Y'), ws.page_setup.scale, len(rotture))
        if c_e('LibreOffice', 'pdftotext'):
            pdf = _pdf_libreoffice(dati, 'stampa-%s-%d.xlsx' % (primo.strftime('%Y%m'), struttura))
            tutte = _pagina_per_pagina(pdf)
            tenute = [k for k, t in enumerate(tutte) if 'ISTRUZIONI PER L' not in t]   # il foglio Istruzioni, in fondo
            pagine = [tutte[k] for k in tenute]
            if _giorni_divisi(pagine, alti, compilato):        # cade: prima si leggono anche -raw e senza opzioni, e la
                modi = {'-layout': pagine}                      # riga dice cosa vede ogni modo (_divisi_in_ogni_modo)
                for modo in ('-raw', None):
                    testi = _pagina_per_pagina(pdf, modo)
                    modi[modo or 'senza opzioni'] = [testi[k] for k in tenute]
                _divisi_in_ogni_modo(modi, [], compilato, alti)
            diagnosi = _diagnosi(pagine, compilato)
            venti = _pagine_dei_giorni(pagine, compilato)[compilato]
            assert len(venti) == 1 and 1 not in venti, 'gemello: il 20 non è in una pagina sola dopo la 1: %s' % sorted(venti)
            ultima = teste_excel(ws)[-1].split('\n')[0].strip()
            assert all(ultima in unito(t) and 'FASCIA' in t for t in pagine), (ultima, [t[:200] for t in pagine
                                                                                  if ultima not in unito(t)][:1])
            fatto += ', LibreOffice: %d pagine, nessun giorno diviso (la data di «compilato», il 20, non conta)%s' % (
                len(pagine), '; ' + diagnosi if diagnosi else '')
        fatti.append(fatto)
    # il gemello: il modello vuoto (con «Adatta a», senza interruzioni) stampato divide i giorni
    if c_e('LibreOffice', 'pdftotext'):
        pagine = _pagina_per_pagina(_pdf_libreoffice(scarica(url(date(2026, 12, 1), 'modello.xlsx')).data, 'modello-stampa.xlsx'))
        pagine = [t for t in pagine if 'ISTRUZIONI PER L' not in t]              # anche qui, senza le Istruzioni
        divisi = _giorni_divisi(pagine)
        assert divisi, 'gemello: anche il modello vuoto non divide nessun giorno: il controllo è cieco'
        fatti.append('gemello: il modello vuoto divide %d giorni' % len(divisi))
    else:
        fatti.append('saltato: la stampa con LibreOffice e il suo gemello, il modello vuoto (manca %s)' % ' e '.join(_mancati))
    return '; '.join(fatti)


def _font_calibri_corsivo():
    for f in (r'C:\Windows\Fonts\calibrii.ttf', '/usr/share/fonts/truetype/crosextra/Carlito-Italic.ttf'):
        if os.path.exists(f):
            from reportlab.pdfbase import pdfmetrics
            from reportlab.pdfbase.ttfonts import TTFont
            if 'CorsivoProva' not in pdfmetrics.getRegisteredFontNames():
                pdfmetrics.registerFont(TTFont('CorsivoProva', f))
            return 'CorsivoProva'
    return None


def _righe_a_capo(testo, larga, carattere):
    """Quante righe fa il testo in corsivo da 9 punti in 'larga' punti, andando a capo fra le parole."""
    from reportlab.pdfbase.pdfmetrics import stringWidth
    righe, riga = 1, ''
    for parola in testo.split():
        prova_ = (riga + ' ' + parola).strip()
        if stringWidth(prova_, carattere, 9) <= larga:
            riga = prova_
        else:
            righe, riga = righe + 1, parola
    return righe


def r_riga_3():
    """La riga 3 (la spiegazione sotto MESE e ANNO) è alta quanto il suo testo, misurato con le misure di Calibri (Carlito
    su Linux, le stesse), 11 punti per riga: con una sala sola e senza sale erano tre righe in 26 punti, tagliate sopra e
    sotto. Gemello: per la struttura con una sala i 26 punti di prima non bastano."""
    carattere = _font_calibri_corsivo()
    if carattere is None:
        return 'saltata: né Calibri né Carlito'
    fatti = []
    casi = ((url(date(2026, 12, 1)), 'compilato, 4 sale'), (url(date(2026, 12, 1), struttura=VILLA), 'compilato, 1 sala'),
            (url(date(2026, 12, 1), struttura=SENZA_SALE), 'compilato, senza sale'),
            (url(date(2026, 12, 1), 'modello.xlsx', VILLA), 'modello, 1 sala'))
    for indirizzo, nome in casi:
        ws = libro(indirizzo)['Programmazione mensile']
        unita = sum(ws.column_dimensions[get_column_letter(c)].width for c in range(1, max(ws.max_column, 5) + 1))
        larga = unita * 5.25 - 6                              # 7 pixel per unità, meno il margine della cella
        righe = _righe_a_capo(ws['A3'].value, larga, carattere)
        serve = 11 * righe + 2
        assert ws.row_dimensions[3].height >= serve, (nome, ws.row_dimensions[3].height, serve, righe)
        fatti.append('%s: %d righe, %g punti' % (nome, righe, ws.row_dimensions[3].height))
        if nome == 'compilato, 1 sala':
            assert serve > 26, 'gemello: con una sala 26 punti basterebbero: il controllo non vede il difetto'
    return '; '.join(fatti)


def r_testata_del_modello():
    """La testata di stampa del modello vuoto non dice il mese: il modello si usa per ogni mese e la testata di Excel non
    legge le celle gialle (un febbraio 2028 diceva «dicembre 2026» in cima a ogni pagina). Gemello: il compilato, che è
    di un mese solo, il mese lo ha."""
    mesi = re.compile(r'(%s)|\b20\d\d\b' % '|'.join(servizi.MESI), re.I)
    wb = libro(url(date(2027, 2, 1), 'modello.xlsx'))
    for ws in wb.worksheets:
        testa = ws.oddHeader.center.text or ''
        assert testa and not mesi.search(testa), (ws.title, testa)
    assert wb['Programmazione mensile'].oddHeader.center.text == 'Clinica Prova · pianificazione sale operatorie'
    assert wb['Istruzioni'].oddHeader.center.text == 'Clinica Prova · istruzioni'
    wb = libro(url(date(2027, 2, 1)))
    for ws in wb.worksheets:
        assert mesi.search(ws.oddHeader.center.text or '') and 'febbraio 2027' in ws.oddHeader.center.text, ws.oddHeader.center.text


def r_lettere_nel_pdf():
    """Le lettere che i caratteri del PDF non hanno (solo lettere latine: niente →, ≥, μ, ₂, ✓, Ω) non diventano un buco:
    un segno simile che c'è o «?». I testi fissi del PDF, dopo lettere_pdf, sono tutti nei caratteri e senza «?»; la
    freccia di «Configura → Anagrafiche» nel PDF è «›». Gemello: → non è nei caratteri, e i testi fissi la usano."""
    from reportlab.pdfbase import pdfmetrics
    car = RS.caratteri_pdf()
    assert car['testo'] == 'Inter', car

    def ha(c, nome):
        return ord(c) in pdfmetrics.getFont(nome).face.charToGlyph
    s = S()
    try:
        piano = RS.pianificazione(s, s.get(Struttura, SENZA_SALE), date(2026, 12, 1))
    finally:
        s.close()
    fissi = [(RS.TITOLO, car['titolo']), (RS.SOTTO_SALA, car['grassetto']), (RS.frase_senza_sale(piano), car['grassetto']),
             (RS.riga_legenda(), car['testo']), (RS.riga_compilato(piano, datetime(2026, 11, 28, 9, 5)), car['testo']),
             ('Poliambulatorio Senza Sale · pianificazione sale operatorie · dicembre 2026', car['testo'])]
    fissi += [(t, car['grassetto']) for t in RS.INTESTAZIONI] + [(g, car['testo']) for g in servizi.GIORNI]
    for testo, nome in fissi:
        scritto = RS.lettere_pdf(testo, nome)
        assert all(ha(c, nome) for c in scritto) and scritto.count('?') == testo.count('?'), (nome, testo, scritto)
    assert '→' in RS.frase_senza_sale(piano) and not ha('→', car['grassetto']), 'gemello: la freccia è nei caratteri'
    assert RS.lettere_pdf(LETTERE_STRANE, car['testo']) == LETTERE_NEL_PDF, RS.lettere_pdf(LETTERE_STRANE, car['testo'])
    assert not all(ha(c, car['testo']) for c in LETTERE_STRANE), 'gemello: i caratteri hanno già tutte le lettere'
    if not c_e('pdftotext'):
        return 'solo i testi; saltato: il testo del PDF (manca pdftotext)'
    t = unito(testo_pdf(scarica(url(date(2026, 12, 1), 'compilata.pdf', SENZA_SALE), 'application/pdf').data))
    assert 'si sceglie in Configura › Anagrafiche.' in t, t[-300:]
    dati = scarica(url(date(2026, 12, 1), 'compilata.pdf', VILLA), 'application/pdf').data
    if senza_bbox():
        return 'testi fissi, «›» al posto di «→» nel PDF; %s' % senza_bbox()
    righe = [x for x in celle_dal_pdf(dati, 1) if x[0] == '15/12/2026' and x[2] == '11:00']
    assert righe and righe[0][4] == LETTERE_NEL_PDF, righe
    return 'testi fissi, «›» al posto di «→», «%s» nel PDF' % LETTERE_NEL_PDF


def r_licenze():
    """Le librerie dei PDF dentro l'eseguibile hanno la loro licenza in static/icone/LICENZE.txt (servito da /static e
    dentro l'eseguibile): ReportLab (BSD: chiede l'avviso di copyright nella documentazione del programma compilato) e
    charset-normalizer (MIT), che arriva con reportlab. Gemello: reportlab chiede davvero charset-normalizer."""
    with open(os.path.join(CARTELLA, 'static', 'icone', 'LICENZE.txt'), encoding='utf-8') as f:
        lic = ' '.join(f.read().split())
    for pezzo in ('3. ReportLab', 'ReportLab Inc. All rights reserved.', 'Redistributions in binary form must reproduce '
                  'the above copyright notice', '4. charset-normalizer', 'Licenza MIT', 'TAHRI Ahmed R.',
                  'Permission is hereby granted, free of charge'):
        assert pezzo in lic, pezzo
    from importlib import metadata
    try:
        chiede = ' '.join(metadata.requires('reportlab') or []).lower()
    except metadata.PackageNotFoundError:
        return 'reportlab non installato come pacchetto: solo il file'
    assert 'charset-normalizer' in chiede or 'charset_normalizer' in chiede, chiede


# ===================================================================== i giorni divisi, senza pdftotext
# Quattro pagine scritte a mano come le scrive pdftotext -layout (gennaio 2027 della Clinica Piena, tre sale, piena solo
# la prima: la riga delle intestazioni è lunga, come nel PDF vero, e la sua fine è lontana dalla colonna dell'ora): il 13
# alle pagine 1 e 2, il 14 alle pagine 2 e 3 (a pagina 3 solo la riga delle 19:00, la prima dopo le intestazioni, come
# nel PDF vero a pagina 7), il 15 solo alla 3, il 20 solo alla 4; a pagina 1 la riga «compilato». La riga delle 19:00
# del 14 in sei modi: com'è con Poppler, e come potrebbe scriverla un altro pdftotext (l'ipotesi delle prove su
# Windows del 29/11, non provata: xpdf qui non c'è; «le colonne una dopo l'altra» è come fa Poppler senza -layout;
# «l'ora sopra», dalla revisione del 29/11 (win-pdf2), con l'ora nella riga delle intestazioni, quella con «ORARIA»,
# scritta in TESTE_A_MANO). ORA_DOVE: in che riga del _pezzo sta l'ora, contata dalla riga della data.
TESTA_A_MANO = ('                         FASCIA                              SALA P1                     SALA P2'
                '                     SALA P3\n'
                '   DATA       GIORNO                  MEDICO\n'
                '                         ORARIA                        TIPO DI INTERVENTO          TIPO DI INTERVENTO'
                '          TIPO DI INTERVENTO\n')
PRIMA_RIGA = {
    'di seguito': ('14/01/2027    giovedì    19:00   =Fittizi Lia / Èsempini    Artroscopia del ginocchio\n'
                   '                                 Pia / Esempiucci Dario     (Galasso)\n'),
    'l\'ora sotto': ('14/01/2027    giovedì            =Fittizi Lia / Èsempini    Artroscopia del ginocchio\n'
                     '                         19:00   Pia / Esempiucci Dario     (Galasso)\n'),
    'la data da sola': ('14/01/2027\n'
                        '              giovedì            =Fittizi Lia / Èsempini    Artroscopia del ginocchio\n'
                        '                         19:00   Pia / Esempiucci Dario     (Galasso)\n'),
    'la data in fondo alla riga': ('              giovedì    19:00   =Fittizi Lia / Èsempini    Artroscopia del '
                                   'ginocchio    14/01/2027\n'
                                   '                                 Pia / Esempiucci Dario     (Galasso)\n'),
    'le colonne una dopo l\'altra': ('14/01/2027\n\ngiovedì\n\nMEDICO\n\n=Fittizi Lia / Èsempini\nPia / Esempiucci Dario\n\n'
                                     'FASCIA\nORARIA\n\n19:00\n\nArtroscopia del ginocchio\n(Galasso)\n\n'),
    'l\'ora sopra': ('14/01/2027    giovedì            =Fittizi Lia / Èsempini    Artroscopia del ginocchio\n'
                     '                                 Pia / Esempiucci Dario     (Galasso)\n'),
}
TESTE_A_MANO = {'l\'ora sopra': TESTA_A_MANO.replace('ORARIA      ', 'ORARIA 19:00')}
ORA_DOVE = {'di seguito': 0, 'l\'ora sotto': 1, 'la data da sola': 2, 'la data in fondo alla riga': 0,
            'le colonne una dopo l\'altra': 12, 'l\'ora sopra': -1}


def _pagine_a_mano(prima_riga, compilato='29/11/2026', prime_del_13=5):
    """Le quattro pagine scritte a mano, con la riga delle 19:00 del 14 scritta come PRIMA_RIGA[prima_riga] (e le
    intestazioni di pagina 3 come TESTE_A_MANO[prima_riga], se c'è), la data 'compilato' nella riga «compilato» e
    'prime_del_13' righe del 13 a pagina 1 (le altre a pagina 2)."""
    def righe(g, ore, dentro=''):
        nome = GIORNI_IT[datetime.strptime(g, '%d/%m/%Y').weekday()]
        return ''.join('%s    %-9s  %02d:00   %s\n' % (g, nome, h, dentro) for h in ore)
    testata = '                         Clinica Piena · pianificazione sale operatorie · gennaio 2027\n\n\n'

    def piede(k):
        return '\n  Clinica Piena                                                          Pagina %d di 4\n' % k
    cataratta, artroscopia = 'Galasso                    Cataratta', '=Fittizi Lia / Èsempini    Artroscopia del ginocchio'
    return [
        testata + '                    PIANIFICAZIONE MENSILE SALE OPERATORIE\n'
        '   MESE 1    ANNO 2027          Struttura: Clinica Piena · compilato dal Gestionale Agende il %s alle 09:05\n'
        '\n' % compilato + TESTA_A_MANO + righe('13/01/2027', range(8, 8 + prime_del_13), cataratta) + piede(1),
        testata + TESTA_A_MANO + righe('13/01/2027', range(8 + prime_del_13, 20), cataratta)
        + righe('14/01/2027', range(8, 19), artroscopia) + piede(2),
        testata + TESTE_A_MANO.get(prima_riga, TESTA_A_MANO) + PRIMA_RIGA[prima_riga] + righe('15/01/2027', range(8, 20))
        + piede(3),
        testata + TESTA_A_MANO + righe('20/01/2027', range(8, 20)) + piede(4)]


def r_giorni_divisi_a_mano():
    """Prove su Windows del 29/11 (esecuzione 79): con il pdftotext di xpdf il 14/01/2027 del PDF pieno non sembrava
    diviso. Senza pdftotext, sulle pagine scritte a mano: il modo di prima (data, giorno e ora di seguito) vede il 14
    diviso solo con la riga delle 19:00 «di seguito», com'è con Poppler; _giorni_divisi (la data ovunque) in tutti e
    sei i modi, e _diagnosi dice il giorno, la pagina e il pezzo di testo negli altri cinque (con «di seguito» niente),
    con l'ora dentro il pezzo, nella sua riga: sopra, sotto o in quella della data (ORA_DOVE; revisione del 29/11,
    win-pdf2: con «l'ora sopra» prima il pezzo non l'aveva). Gemelli che il nuovo non è cieco: una pagina senza la data
    del 14 → il 14 non è diviso; la data della riga «compilato» non divide il 20, e senza dirla sì (la data c'è; il modo
    di prima ci cascava); il 13 con una riga sola a pagina 1 e la data di «compilato» uguale resta diviso; una data di
    «compilato» che a pagina 1 non c'è fa cadere; i giorni alti si tolgono.
    _divisi_in_ogni_modo (revisione del 29/11, win-pdf2): se -layout non vede il 14 a pagina 3 e gli altri modi sì, cade
    e dice i giorni divisi e le pagine di ogni modo, il pezzo di chi lo vede e l'inizio della tabella di chi no, e la
    diagnosi; gemelli: con tutti i modi d'accordo e sbagliati lo dice («tutti i modi vedono le stesse pagine»), con
    tutti giusti non cade."""
    attesi = ['13/01/2027', '14/01/2027']
    for modo in PRIMA_RIGA:
        pagine = _pagine_a_mano(modo)
        divisi, prima, diagnosi = (_giorni_divisi(pagine, compilato='29/11/2026'), _giorni_divisi_di_prima(pagine),
                                   _diagnosi(pagine, '29/11/2026'))
        assert divisi == attesi, (modo, divisi)
        if modo == 'di seguito':        # gemello: le pagine scritte a mano vanno bene anche per il modo di prima
            assert prima == attesi and not diagnosi, (modo, prima, diagnosi)
        else:
            assert prima == ['13/01/2027'], 'gemello: il modo di prima vede il 14 diviso anche con «%s»: %s' % (modo, prima)
            assert ('non vede il 14/01/2027 a pagina 3: ' in diagnosi and diagnosi.count(' a pagina ') == 1
                    and '19:00' in diagnosi and len(diagnosi) < 600), (modo, diagnosi)
        pezzo = _pezzo(pagine[2], '14/01/2027').split('\n')    # l'ora nella sua riga, contata da quella della data
        data, ora = [k for k, x in enumerate(pezzo) if '14/01/2027' in x], [k for k, x in enumerate(pezzo) if '19:00' in x]
        assert len(data) == 1 and ora and ora[0] - data[0] == ORA_DOVE[modo], (modo, ORA_DOVE[modo], pezzo)
    pagine = _pagine_a_mano('l\'ora sotto')
    pagine[2] = pagine[2].replace(PRIMA_RIGA['l\'ora sotto'], '')
    assert _giorni_divisi(pagine, compilato='29/11/2026') == ['13/01/2027'], 'una pagina senza il 14 lo divide lo stesso'
    pagine = _pagine_a_mano('l\'ora sotto', compilato='20/01/2027')
    assert _giorni_divisi(pagine, compilato='20/01/2027') == attesi, _giorni_divisi(pagine, compilato='20/01/2027')
    assert _giorni_divisi(pagine) == attesi + ['20/01/2027'], 'gemello: la data di «compilato» non c\'è nemmeno'
    assert _giorni_divisi_di_prima(pagine) == ['13/01/2027', '20/01/2027'], _giorni_divisi_di_prima(pagine)
    pagine = _pagine_a_mano('di seguito', compilato='13/01/2027', prime_del_13=1)
    assert _giorni_divisi(pagine, compilato='13/01/2027') == attesi, 'il 13 con una riga sola a pagina 1 non è diviso'
    assert _giorni_divisi(_pagine_a_mano('di seguito'), ['13/01/2027'], '29/11/2026') == ['14/01/2027']
    try:
        _giorni_divisi(_pagine_a_mano('di seguito'), compilato='21/01/2027')
        cade = ''
    except AssertionError as e:
        cade = str(e)
    assert 'non è a pagina 1' in cade, 'una data di «compilato» che a pagina 1 non c\'è passa: %r' % cade

    def cade_con(modi, giusti=attesi):
        try:
            _divisi_in_ogni_modo(modi, giusti, '29/11/2026')
            return ''
        except AssertionError as e:
            return str(e)
    senza_14 = _pagine_a_mano('di seguito')
    senza_14[2] = senza_14[2].replace('14/01/2027', ' ' * 10)       # -layout non vede il 14 a pagina 3, gli altri sì
    cade = cade_con({'-layout': senza_14, '-raw': _pagine_a_mano('le colonne una dopo l\'altra'),
                     'senza opzioni': _pagine_a_mano('l\'ora sotto')})
    assert ("divisi con -layout ['13/01/2027'], con -raw ['13/01/2027', '14/01/2027'], senza opzioni" in cade
            and 'con -layout 13/01/2027 a pagina 1, 2; 14/01/2027 a pagina 2; ' in cade
            and 'con -raw 13/01/2027 a pagina 1, 2; 14/01/2027 a pagina 2, 3; ' in cade
            and 'a pagina 3 il 14/01/2027 si vede con -raw e senza opzioni, non con -layout: con -raw ' in cade
            and "14/01/2027\\n\\ngiovedì" in cade and "; con -layout ' giovedì 19:00 =Fittizi Lia" in cade
            and cade.count(' si vede ') == 1 and 'tutti i modi vedono' not in cade and 'diagnosi' not in cade), cade
    cade = cade_con({'-layout': _pagine_a_mano('di seguito'), '-raw': senza_14})     # -layout giusto, -raw no: cade
    assert ("divisi con -layout ['13/01/2027', '14/01/2027'], con -raw ['13/01/2027'] invece di" in cade
            and 'a pagina 3 il 14/01/2027 si vede con -layout, non con -raw: con -layout ' in cade), cade
    cade = cade_con({'-layout': senza_14, '-raw': senza_14})         # gemello: tutti d'accordo, e sbagliati
    assert 'tutti i modi vedono le stesse pagine' in cade and ' si vede ' not in cade, cade
    cade = cade_con({'-layout': _pagine_a_mano('l\'ora sotto')}, ['13/01/2027'])      # con la diagnosi di -layout
    assert "divisi con -layout ['13/01/2027', '14/01/2027'] invece di ['13/01/2027']" in cade and (
        '; diagnosi (il modo di prima' in cade and 'non vede il 14/01/2027 a pagina 3' in cade), cade
    assert not cade_con({'-layout': _pagine_a_mano('di seguito'), '-raw': _pagine_a_mano('l\'ora sopra')})  # tutti giusti
    return '%d modi di scrivere la prima riga dopo le intestazioni: il nuovo vede sempre il 14 diviso, il modo di prima ' \
        'solo «di seguito», e la diagnosi ha l\'ora nella sua riga; la data di «compilato» non divide il 20; una pagina ' \
        'senza il 14 non lo divide; se un modo non vede il 14, la riga dice cosa vede ogni modo' % len(PRIMA_RIGA)


prova('un giorno più alto di una pagina: il PDF si fa, celle uguali all\'Excel (gemello: con il giorno sempre intero cade)',
      r_giorno_pieno)
prova('una riga sola più alta di una pagina: il PDF ha tutte le voci, l\'Excel non va oltre i 409 punti',
      r_riga_piu_alta_di_una_pagina)
prova('MEDICO in ordine alfabetico, ogni gruppo scritto in un modo solo (gemello: l\'ordine d\'inizio)', r_medico_in_ordine)
prova('la frase delle fasce in più nelle Istruzioni e nel LEGGIMI, l\'intervento dalle 18:45 alle 20:10', r_fasce_in_piu)
prova('l\'Excel stampato non divide i giorni (gemello: il modello vuoto sì)', r_stampa_giorni_interi)
prova('la riga 3 alta quanto il suo testo, con una sala e senza sale (gemello: 26 punti non bastano)', r_riga_3)
prova('la testata del modello vuoto senza mese (gemello: il compilato lo ha)', r_testata_del_modello)
prova('le lettere che i caratteri del PDF non hanno: un segno simile o «?», mai un buco (gemello: → non c\'è)',
      r_lettere_nel_pdf)
prova('le licenze di ReportLab e charset-normalizer (gemello: reportlab chiede charset-normalizer)', r_licenze)
area('Prove su Windows del 29/11')
prova('i giorni divisi letti dalle date, non da come pdftotext mette le righe (gemelli scritti a mano: l\'ora sotto e '
      'sopra, la data da sola, in fondo alla riga, le colonne una dopo l\'altra; la data di «compilato»; cosa vede ogni '
      'modo)', r_giorni_divisi_a_mano)


# ===================================================================== pagine e indirizzi
area('Pagine')


def g_pagina_esportazioni():
    t = C.get('/esportazioni?struttura=1&data=2026-12-09').get_data(as_text=True)
    for cosa in ('compilata.xlsx', 'compilata.pdf', 'modello.xlsx'):
        assert 'href="/esportazioni/pianificazione-sale/2026-12/%s?struttura=1"' % cosa in t, cosa
    assert 'id="pianificazione-sale"' in t and 'data-guida="esportazioni-pianificazione-sale"' in t
    assert 'download="pianificazione-sale-operatorie-2026-12.pdf"' in t and 'Questa struttura non ha sale' not in t
    # dalla 1.12.9 anche il giorno e la settimana della data scelta (il file della settimana ha la data del lunedì)
    for periodo, primo in (('giorno', '2026-12-09'), ('settimana', '2026-12-07')):
        for cosa in ('xlsx', 'pdf'):
            assert ('href="/esportazioni/pianificazione-sale/%s/2026-12-09/compilata.%s?struttura=1" download="'
                    'pianificazione-sale-operatorie-%s-%s.%s"' % (periodo, cosa, periodo, primo, cosa)) in t, (periodo, cosa)
    assert t.count('solo per il mese') == 2 and 'Pianificazione delle sale operatorie' in t
    assert 'mercoledì 9 dicembre 2026' in t and 'dal 7 al 13 dicembre 2026' in t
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
        tendina = t[i:t.find('</div>', t.find('class="tendina', i))]
        for cosa in ('compilata.xlsx', 'compilata.pdf', 'modello.xlsx'):
            assert 'href="/esportazioni/pianificazione-sale/%s/%s?struttura=1"' % (mese, cosa) in tendina, (indirizzo, cosa)
        # dalla 1.12.9 il giorno e la settimana del giorno della pagina (nei posti letto il primo giorno)
        giorno = re.search(r'(\d{4}-\d{2}-\d{2})', indirizzo).group(1)
        for periodo in ('giorno', 'settimana'):
            for cosa in ('xlsx', 'pdf'):
                assert ('href="/esportazioni/pianificazione-sale/%s/%s/compilata.%s?struttura=1"' % (periodo, giorno, cosa)
                        in tendina), (indirizzo, periodo, cosa)
        assert tendina.count('<a href=') == 7, tendina.count('<a href=')
        assert 'Stampa e scarica' in tendina and 'role="menu"' in tendina


def g_nomi_dei_file():
    attesi = {'compilata.xlsx': 'pianificazione-sale-operatorie-2027-02.xlsx',
              'compilata.pdf': 'pianificazione-sale-operatorie-2027-02.pdf',
              'modello.xlsx': 'pianificazione-sale-operatorie-modello-2027-02.xlsx'}
    for cosa, nome in attesi.items():
        r = C.get(url(date(2027, 2, 1), cosa))
        assert r.status_code == 200 and r.headers['Content-Disposition'] == 'attachment; filename=' + nome, (cosa, r.headers)
    assert C.get('/esportazioni/pianificazione-sale/2026-12/altro.xlsx').status_code == 404


prova('la pagina Esportazioni: la parte della pianificazione con il giorno, la settimana e il mese, anche senza sale',
      g_pagina_esportazioni)
prova('le pagine della Sala (giorno, 7 giorni, posti letto): «Stampa e scarica» con il giorno, la settimana e il mese',
      g_pagine_sala)
prova('i nomi dei file e un indirizzo che non c\'è', g_nomi_dei_file)


# ===================================================================== giorno e settimana (1.12.9)
area('Giorno e settimana')


def url_periodo(periodo, g, cosa='compilata.xlsx', struttura=1):
    return '/esportazioni/pianificazione-sale/%s/%s/%s?struttura=%d' % (periodo, g.isoformat(), cosa, struttura)


def lunedi(g):
    return g - timedelta(days=g.weekday())


def periodi_da_provare():
    """Le settimane (dal lunedì) che toccano i quattro mesi del mondo, anche a cavallo di due mesi, e i giorni: tutto
    dicembre 2026, il cambio dell'ora (25/10/2026), il 30 novembre (l'intervento che passa la mezzanotte) e il 28
    febbraio 2027."""
    settimane = []
    for primo in MESI:
        g = lunedi(primo)
        while g <= RS._fine_del_mese(primo):
            if g not in settimane:
                settimane.append(g)
            g += timedelta(days=7)
    giorni = [date(2026, 12, 1) + timedelta(days=k) for k in range(31)]
    return settimane, giorni + [date(2026, 10, 25), date(2026, 11, 30), date(2027, 2, 28)]


def d_contro_oracolo():
    """Ogni settimana che tocca i quattro mesi e ogni giorno di dicembre, più il cambio dell'ora e i giorni con la
    mezzanotte: le sale e le righe uguali all'oracolo, che conta minuto per minuto solo i giorni del periodo (le sale
    spente entrano se nel periodo hanno interventi). La settimana si chiede con il giovedì: il programma trova il
    lunedì."""
    settimane, giorni = periodi_da_provare()
    righe = piene = 0
    for periodo, inizi in (('settimana', settimane), ('giorno', giorni)):
        for g in inizi:
            al = g + timedelta(days=6) if periodo == 'settimana' else g
            chiesto = g + timedelta(days=3) if periodo == 'settimana' else g
            ws = libro(url_periodo(periodo, chiesto))[RS.FOGLI[periodo]]
            teste, attese = oracolo(g, ultimo=al)
            assert teste_excel(ws) == teste, (periodo, g, teste_excel(ws), teste)
            diverse = confronta(attese, righe_excel(ws))
            assert not diverse, '%s %s: %d righe diverse, la prima %r' % (periodo, g, len(diverse), diverse[0])
            assert len({r[0] for r in attese}) == (7 if periodo == 'settimana' else 1), (periodo, g)
            righe += len(attese)
            piene += sum(1 for r in attese for x in r[3:] if x)
    assert piene > 300, piene
    return '%d settimane e %d giorni: %d righe, %d celle piene' % (len(settimane), len(giorni), righe, piene)


def _per_nome(ws):
    """Le righe del foglio per giorno, con le celle delle sale per nome (solo le piene): così si confrontano periodi
    con sale diverse (una sala spenta c'è solo nei periodi in cui ha interventi)."""
    teste = teste_excel(ws)
    per = defaultdict(list)
    for r in righe_excel(ws):
        per[r[0]].append((r[1], r[2], r[3], tuple(sorted((t, v) for t, v in zip(teste, r[4:]) if v is not None))))
    return per


def d_come_nel_mese():
    """Le righe di ogni giorno di dicembre sono le stesse nel file del giorno, in quello della settimana e in quello del
    mese. Gemello: la Sala C, spenta, c'è nei giorni e nelle settimane in cui ha interventi, e non negli altri."""
    sala_c = 'SALA C (SPENTA)\nTIPO DI INTERVENTO'
    mese = _per_nome(libro(url(date(2026, 12, 1)))['Programmazione mensile'])
    settimane = {}
    con_c, senza_c = [], []
    for k in range(31):
        g = date(2026, 12, 1) + timedelta(days=k)
        ws = libro(url_periodo('giorno', g))['Programmazione giornaliera']
        giorno = _per_nome(ws)
        assert list(giorno) == [g] and giorno[g] == mese[g], (g, giorno.get(g), mese[g])
        if lunedi(g) not in settimane:
            settimane[lunedi(g)] = libro(url_periodo('settimana', g))['Programmazione settimanale']
        assert _per_nome(settimane[lunedi(g)])[g] == mese[g], g
        usa_c = any(sala_c in dict(r[3]) for r in mese[g])
        assert (sala_c in teste_excel(ws)) == usa_c, (g, teste_excel(ws))
        (con_c if usa_c else senza_c).append(g)
    assert con_c and senza_c, (con_c, senza_c)
    for l, ws in settimane.items():
        usa_c = any(l <= g <= l + timedelta(days=6) for g in con_c)
        assert (sala_c in teste_excel(ws)) == usa_c, (l, teste_excel(ws))
    return '31 giorni e %d settimane uguali al mese; la Sala C (spenta) solo dove opera: %s' % (
        len(settimane), ', '.join(g.strftime('%d/%m') for g in con_c))


def d_testata():
    """Il giorno e la settimana: il titolo, la riga 2 (DATA e GIORNO, o DAL e AL, con le date scritte come date), il
    foglio, la carta (il giorno A4, la settimana A3, orizzontali), la testata della stampa, le istruzioni, i nomi dei
    file; la settimana a cavallo di due mesi e di due anni, e gli articoli («dall'11», «all'8»). Un periodo che non c'è
    (anche il mese, che ha i suoi indirizzi) è «non trovato»; una data che non si legge è oggi."""
    casi = (('giorno', date(2026, 12, 9), 'PIANIFICAZIONE GIORNALIERA SALE OPERATORIE', 'Programmazione giornaliera',
             ('DATA', date(2026, 12, 9), 'GIORNO', 'mercoledì'), 9, 'mercoledì 9 dicembre 2026',
             'pianificazione-sale-operatorie-giorno-2026-12-09.xlsx'),
            ('settimana', date(2026, 12, 3), 'PIANIFICAZIONE SETTIMANALE SALE OPERATORIE', 'Programmazione settimanale',
             ('DAL', date(2026, 11, 30), 'AL', date(2026, 12, 6)), 8, 'dal 30 novembre al 6 dicembre 2026',
             'pianificazione-sale-operatorie-settimana-2026-11-30.xlsx'),
            ('settimana', date(2026, 12, 31), 'PIANIFICAZIONE SETTIMANALE SALE OPERATORIE', 'Programmazione settimanale',
             ('DAL', date(2026, 12, 28), 'AL', date(2027, 1, 3)), 8, 'dal 28 dicembre 2026 al 3 gennaio 2027',
             'pianificazione-sale-operatorie-settimana-2026-12-28.xlsx'))
    for periodo, g, titolo, foglio, riga2, carta, quando, nome in casi:
        r = scarica(url_periodo(periodo, g))
        assert r.headers['Content-Disposition'] == 'attachment; filename=' + nome, r.headers['Content-Disposition']
        wb = load_workbook(BytesIO(r.data))
        assert wb.sheetnames == [foglio, 'Istruzioni'], wb.sheetnames
        ws = wb[foglio]
        assert ws['A1'].value == titolo, ws['A1'].value
        valori = tuple(v.date() if isinstance(v, datetime) else v for v in (ws['A2'].value, ws['B2'].value,
                                                                            ws['C2'].value, ws['D2'].value))
        assert valori == riga2, (valori, riga2)
        assert ws['B2'].number_format == 'dd/mm/yyyy' and (periodo == 'giorno' or ws['D2'].number_format == 'dd/mm/yyyy')
        assert int(ws.page_setup.paperSize) == carta and ws.page_setup.orientation == 'landscape', ws.page_setup.paperSize
        assert ws.print_title_rows in ('$5:$5', '5:5') and ws.freeze_panes == 'A6', ws.print_title_rows
        assert 'Clinica Prova · pianificazione sale operatorie · ' + quando in ws.oddHeader.center.text, ws.oddHeader.center.text
        assert 'Pagina &P di &N' in ws.oddFooter.right.text
        ist = wb['Istruzioni']
        assert quando in ist['B3'].value and 'non serve compilarlo' in ist['B3'].value, ist['B3'].value
        assert ('%s orizzontale' % ('A4' if periodo == 'giorno' else 'A3')) in ist['B8'].value, ist['B8'].value
        assert "c'è solo per il mese" in ist['B8'].value and RS.FASCE_IN_PIU in ist['B4'].value
        assert not any(c.data_type == 'f' for x in wb.worksheets for riga in x.iter_rows() for c in riga)
    assert RS.nome_del_periodo('settimana', date(2027, 1, 11), date(2027, 1, 17)) == "dall'11 al 17 gennaio 2027"
    assert RS.nome_del_periodo('settimana', date(2026, 11, 2), date(2026, 11, 8)) == "dal 2 all'8 novembre 2026"
    assert RS.nome_del_periodo('giorno', date(2027, 2, 1), date(2027, 2, 1)) == 'lunedì 1 febbraio 2027'
    for indirizzo in (url_periodo('mese', date(2026, 12, 9)), url_periodo('anno', date(2026, 12, 9)),
                      '/esportazioni/pianificazione-sale/giorno/2026-12-09/altro.xlsx?struttura=1',
                      '/esportazioni/pianificazione-sale/giorno/2026-12-09/modello.xlsx?struttura=1'):
        assert C.get(indirizzo).status_code == 404, indirizzo
    oggi = date.today()
    r = scarica('/esportazioni/pianificazione-sale/giorno/non-una-data/compilata.xlsx?struttura=1')
    assert 'giorno-%s.xlsx' % oggi.isoformat() in r.headers['Content-Disposition'], r.headers['Content-Disposition']
    r = scarica('/esportazioni/pianificazione-sale/settimana/non-una-data/compilata.pdf?struttura=1', 'application/pdf')
    assert 'settimana-%s.pdf' % lunedi(oggi).isoformat() in r.headers['Content-Disposition']
    return 'giorno, settimana a cavallo di due mesi e di due anni, articoli, indirizzi sbagliati'


def d_pdf():
    """I PDF del giorno e della settimana: il giorno in A4 orizzontale (una pagina), la settimana in A3, i caratteri del
    programma dentro; con pdfinfo il titolo, con pdftotext la testata e «Pagina X di Y» su ogni pagina; con la posizione
    delle parole le celle uguali all'Excel. Anche il giorno del cambio dell'ora e la settimana a cavallo di due mesi."""
    fatto, saltato = [], []
    casi = (('giorno', date(2026, 12, 1)), ('giorno', date(2026, 10, 25)), ('settimana', date(2026, 12, 2)),
            ('settimana', date(2026, 10, 22)))
    for periodo, g in casi:
        dati = scarica(url_periodo(periodo, g, 'compilata.pdf'), 'application/pdf').data
        n = pagine_pdf(dati)
        misura = (842, 595) if periodo == 'giorno' else (1191, 842)
        assert misure_pdf(dati) == [misura] * n, (periodo, g, misure_pdf(dati))
        assert (n == 1) if periodo == 'giorno' else (2 <= n <= 4), (periodo, g, n)
        assert b'+Inter-Regular' in dati and b'+Inter-Bold' in dati and b'+Manrope-Bold' in dati
        quando = RS.quando_sale(periodo, g)
        titolo = RS.TITOLI[periodo].capitalize()
        if c_e('pdfinfo'):
            info = PP.info(dati, '-f', '1', '-l', str(n), cartella=PROVVISORIA)
            assert PP.titolo_di(info) == '%s · Clinica Prova · %s' % (titolo, quando), PP.titolo_di(info)
            assert PP.misure_di(info) == [misura] * n, PP.misure_di(info)
        if c_e('pdftotext'):
            for k in range(1, n + 1):
                testo = unito(PP.testo(dati, '-f', str(k), '-l', str(k), '-layout', cartella=PROVVISORIA))
                assert 'Pagina %d di %d' % (k, n) in testo and 'FASCIA ORARIA' in testo, (periodo, g, k)
                assert 'Clinica Prova · pianificazione sale operatorie · ' + quando in testo, (periodo, g, k)
            assert RS.TITOLI[periodo] in unito(PP.testo(dati, '-f', '1', '-l', '1', '-layout', cartella=PROVVISORIA))
        if senza_bbox() is None:
            ws = libro(url_periodo(periodo, g))[RS.FOGLI[periodo]]
            attese = [tuple(_norm(v) for v in r) for r in righe_excel(ws)]
            diverse = confronta(attese, celle_dal_pdf(dati, ws.max_column - 4))
            assert not diverse, '%s %s: %d righe diverse, la prima %r' % (periodo, g, len(diverse), diverse[0])
        fatto.append('%s %s: %d pagin%s %s' % (periodo, g.strftime('%d/%m/%Y'), n, 'a' if n == 1 else 'e',
                                               'A4' if periodo == 'giorno' else 'A3'))
    for nome, manca_lo in (('pdfinfo', not c_e('pdfinfo')), ('pdftotext', not c_e('pdftotext'))):
        if manca_lo:
            saltato.append('manca %s' % nome)
    if senza_bbox():
        saltato.append(senza_bbox())
    else:
        fatto.append('celle uguali all\'Excel')
    return '; '.join(fatto) + ('; saltato: ' + '; '.join(saltato) if saltato else '')


def d_canarino():
    """Il canarino (il paziente operato il 1° dicembre) non c'è nell'Excel e nel PDF del giorno e della settimana; il
    gemello: c'è nella lista operatoria dello stesso giorno o nella sua scheda, lette nello stesso modo, e in un PDF dove
    è scritto."""
    dove_ce = [lambda: C.get('/lista-operatoria/2026-12-01?struttura=1').get_data(as_text=True).lower(),
               lambda: C.get('/pazienti/%d' % PZ[0]).get_data(as_text=True).lower()]
    nel_pdf = [_pdf_con_il_canarino()] if c_e('pdftotext') else []
    letti = 0
    for periodo in ('giorno', 'settimana'):
        t = testo_libro(libro(url_periodo(periodo, date(2026, 12, 1))))
        for c in CERCATI:
            manca(t, c, dove_ce=dove_ce, perche='mai dati dei pazienti nel report del %s' % periodo)
        letti += 1
        if nel_pdf:
            t = testo_pdf(scarica(url_periodo(periodo, date(2026, 12, 1), 'compilata.pdf'), 'application/pdf').data).lower()
            assert len(t) > 500, len(t)
            for c in CERCATI:
                manca(t, c, dove_ce=nel_pdf, perche='mai dati dei pazienti nel PDF del %s' % periodo)
            letti += 1
    return '%d file del 1° dicembre%s' % (letti, '' if nel_pdf else '; saltato: i PDF (manca pdftotext)')


def d_senza_sale():
    """Una struttura senza sale: il giorno e la settimana si aprono e lo dicono con le parole del periodo («quel
    giorno», «nella settimana»; il mese «nel mese»); il PDF è una pagina."""
    for periodo, parole in (('giorno', 'quel giorno non ci sono interventi'),
                            ('settimana', 'nella settimana non ci sono interventi')):
        ws = libro(url_periodo(periodo, date(2026, 12, 9), struttura=SENZA_SALE))[RS.FOGLI[periodo]]
        assert 'Nessuna sala operatoria in Poliambulatorio Senza Sale' in ws['A5'].value and parole in ws['A5'].value
        assert ws.max_row == 5 and ws.auto_filter.ref is None, (ws.max_row, ws.auto_filter.ref)
        r = scarica(url_periodo(periodo, date(2026, 12, 9), 'compilata.pdf', SENZA_SALE), 'application/pdf')
        assert pagine_pdf(r.data) == 1, pagine_pdf(r.data)
    ws = libro(url(date(2026, 12, 1), struttura=SENZA_SALE))['Programmazione mensile']
    assert 'nel mese non ci sono interventi' in ws['A5'].value, ws['A5'].value
    return 'giorno e settimana, Excel e PDF'


def d_giorno_pieno():
    """Il giorno più alto di una pagina (il 14/01/2027 di Clinica Piena, otto sale): con più di quattro sale il giorno va
    in A3 (in_a3), nell'Excel e nel PDF; il PDF si fa, si divide fra le pagine con le intestazioni ripetute, e le celle
    sono quelle dell'Excel del giorno, uguale all'oracolo. Gemello: con il giorno sempre intero reportlab si ferma."""
    g = date(2027, 1, 14)
    wb = libro(url_periodo('giorno', g, struttura=PIENA))
    ws = wb['Programmazione giornaliera']
    teste, attese = oracolo(g, struttura=PIENA, ultimo=g)
    assert teste_excel(ws) == teste and len(teste) == 8, teste_excel(ws)
    diverse = confronta(attese, righe_excel(ws))
    assert not diverse, '%d righe diverse, la prima %r' % (len(diverse), diverse[0])
    assert int(ws.page_setup.paperSize) == 8 and 'A3 orizzontale' in wb['Istruzioni']['B8'].value, ws.page_setup.paperSize
    dati = scarica(url_periodo('giorno', g, 'compilata.pdf', PIENA), 'application/pdf').data
    n = pagine_pdf(dati)
    assert n >= 2 and misure_pdf(dati) == [(1191, 842)] * n, (n, misure_pdf(dati))
    fatto = '%d pagine A3 (otto sale)' % n
    if senza_bbox():
        fatto += '; ' + senza_bbox()
    else:
        trovate = celle_dal_pdf(dati, 8)
        diverse = confronta([tuple(_norm(v) for v in x) for x in righe_excel(ws)], trovate)
        assert not diverse, '%d righe del PDF diverse dall\'Excel, la prima %r' % (len(diverse), diverse[0])
        fatto += ', %d righe uguali all\'Excel' % len(trovate)
    from reportlab.platypus.doctemplate import LayoutError
    s = S()
    vecchia = RS.giorno_in_una_pagina
    try:
        piano = RS.pianificazione(s, s.get(Struttura, PIENA), g, 'giorno')
        RS.giorno_in_una_pagina = lambda alto, posto: True
        try:
            RS.documento_pdf(piano)
            raise AssertionError('gemello: con il giorno sempre intero il PDF si fa lo stesso: il giorno non è pieno')
        except LayoutError:
            pass
    finally:
        RS.giorno_in_una_pagina = vecchia
        s.close()
    return fatto


def d_larghezze():
    """Le colonne del PDF: DATA, GIORNO e FASCIA ORARIA mai più strette del loro testo più lungo (misurato con Inter e
    con l'Helvetica di riserva, più i 6 punti dei margini), da una a dodici sale, in A4 e in A3; le colonne riempiono la
    pagina; dove le proporzioni dell'Excel bastano (fino a sette sale in A3, a quattro in A4) le larghezze sono quelle di
    prima. Il giorno in A4 fino a quattro sale, in A3 con cinque. Gemello: con le proporzioni sole la data non ci stava,
    con otto sale in A3 (la 1.12.8) e con cinque in A4."""
    from reportlab.pdfbase.pdfmetrics import stringWidth
    car = RS.caratteri_pdf()
    date_ = [date(2026, 1, 1) + timedelta(days=k) for k in range(0, 1500, 7)] + [date(2028, 8, 28)]
    testi = ([g.strftime('%d/%m/%Y') for g in date_], list(GIORNI_IT), ['%02d:00' % h for h in range(24)])
    for carattere in (car['testo'], 'Helvetica'):
        for k, gruppo in enumerate(testi):
            largo = max(stringWidth(x, carattere, RS.CORPO_PDF) for x in gruppo) + 6
            assert largo <= RS.MINIMI_PDF[k], (carattere, k, largo, RS.MINIMI_PDF[k])
    scarse = []
    for carta, largo in (('A4', RS.A4_LARGO), ('A3', RS.A3_LARGO)):
        utile = largo - 2 * RS.MARGINE_LATO
        for n in range(1, 13):
            l = RS.larghezze_pdf(n, utile)
            prima = [u * utile / float(sum(RS.LARGHEZZE) + RS.LARGHEZZA_SALA * n)
                     for u in list(RS.LARGHEZZE) + [RS.LARGHEZZA_SALA] * n]
            assert len(l) == 4 + n and abs(sum(l) - utile) < 0.01, (carta, n, sum(l), utile)
            assert all(l[k] >= RS.MINIMI_PDF[k] for k in range(3)), (carta, n, l[:3])
            if all(prima[k] >= RS.MINIMI_PDF[k] for k in range(3)):
                assert all(abs(a - b) < 1e-9 for a, b in zip(l, prima)), (carta, n)
            else:
                scarse.append('%s %d' % (carta, n))
    assert 'A3 7' not in scarse and 'A3 8' in scarse and 'A4 4' not in scarse and 'A4 5' in scarse, scarse
    assert not RS.in_a3('giorno', 4) and RS.in_a3('giorno', 5) and RS.in_a3('settimana', 1) and RS.in_a3('mese', 1)
    return 'minimi giusti con Inter e Helvetica; le proporzioni di prima fino a sette sale in A3 e quattro in A4'


def d_prima_pagina():
    """Revisione della 1.12.9: un giorno che non sta nella prima pagina sotto il titolo non deve lasciarla vuota. Prima,
    per la regola «un giorno non si divide fra due pagine», il giorno (nel file del giorno l'unico, nel mese il primo)
    andava tutto nella pagina 2: nell'Excel un'interruzione subito dopo la riga 5, nel PDF il NOSPLIT. Ora il primo
    giorno comincia sempre nella prima pagina. Prova: i tre giorni pieni di Clinica Piena (Excel del giorno, della
    settimana e del mese: nessuna interruzione dopo la riga 5), e un giorno di Clinica Prova reso via via più alto (testi
    sempre più lunghi nelle celle), in A4: per ogni altezza la prima pagina del PDF ha delle righe (con pdftotext) e
    l'Excel non va a capo dopo la riga 5. Gemello: un giorno leggero sta in una pagina, intero."""
    def interruzioni(ws):
        return [b.id for b in ws.row_breaks.brk]
    for g in (date(2027, 1, 13), date(2027, 1, 14), date(2027, 1, 21)):
        for periodo, foglio in (('giorno', 'Programmazione giornaliera'), ('settimana', 'Programmazione settimanale')):
            ws = libro(url_periodo(periodo, g, struttura=PIENA))[foglio]
            assert RS.RIGA_TESTA not in interruzioni(ws), (periodo, g, interruzioni(ws))
    ws = libro(url(date(2027, 1, 1), struttura=PIENA))['Programmazione mensile']
    assert RS.RIGA_TESTA not in interruzioni(ws), interruzioni(ws)
    s = S()
    try:
        base = RS.pianificazione(s, s.get(Struttura, 1), date(2026, 12, 9), 'giorno')
    finally:
        s.close()
    assert not RS.in_a3('giorno', len(base['sale'])), len(base['sale'])
    # il giorno cresce di una riga di testo alla volta (circa 10 punti: un pezzo di testo in più in una fascia per volta),
    # così passa di sicuro per le altezze fra il posto sotto il titolo e quello di una pagina intera (circa 90 punti in A4)
    pagine_viste = set()
    righe = base['giorni'][0]['righe']
    for passo in range(0, 72):
        nuove = [dict(r, celle=['Cataratta con impianto ' * ((passo + 11 - i) // 12)] * len(r['celle']))
                 for i, r in enumerate(righe)]
        piano = dict(base, giorni=[dict(base['giorni'][0], righe=nuove)])
        ws = RS.libro_compilato(piano)['Programmazione giornaliera']
        assert RS.RIGA_TESTA not in interruzioni(ws), (passo, interruzioni(ws))
        dati = RS.documento_pdf(piano).getvalue()
        n = pagine_pdf(dati)
        pagine_viste.add(n)
        if c_e('pdftotext'):
            # la data c'è una volta anche senza righe, nella riga 2 («DATA 09/12/2026»): una riga del giorno è la seconda
            prima = PP.testo(dati, '-f', '1', '-l', '1', '-layout', cartella=PROVVISORIA)
            assert prima.count('09/12/2026') >= 2, 'passo %d: %d pagine, la prima senza righe' % (passo, n)
    assert 1 in pagine_viste and max(pagine_viste) >= 2, pagine_viste
    fatto = 'tre giorni pieni senza la pagina vuota; un giorno via via più alto, da 1 a %d pagine A4' % max(pagine_viste)
    if not c_e('pdftotext'):
        fatto += '; saltato: la prima pagina del PDF letta (manca pdftotext)'
    return fatto


prova('ogni settimana dei quattro mesi e ogni giorno di dicembre contro l\'oracolo minuto per minuto', d_contro_oracolo)
prova('un giorno che non sta sotto il titolo comincia nella prima pagina, nell\'Excel e nel PDF (revisione della 1.12.9)',
      d_prima_pagina)
prova('le righe di ogni giorno di dicembre uguali nel giorno, nella settimana e nel mese (gemello: la sala spenta solo '
      'dove opera)', d_come_nel_mese)
prova('titolo, riga 2, foglio, carta, testata, istruzioni e nomi del giorno e della settimana; indirizzi sbagliati',
      d_testata)
prova('i PDF del giorno (A4) e della settimana (A3): pagine, caratteri, titolo, testata e celle uguali all\'Excel', d_pdf)
prova('nessun dato del canarino nel giorno e nella settimana (gemelli: lista operatoria e un PDF con il canarino)',
      d_canarino)
prova('struttura senza sale: il giorno e la settimana lo dicono con le parole del periodo', d_senza_sale)
prova('il giorno con otto sale va in A3, e più alto di una pagina il PDF si fa, celle uguali all\'Excel (gemello: con '
      'il giorno sempre intero cade)', d_giorno_pieno)
prova('le colonne del PDF mai più strette della data, del giorno e dell\'ora; il giorno in A4 fino a quattro sale',
      d_larghezze)


# ===================================================================== senza strumenti
area('Senza strumenti')
STRUMENTO = re.compile(r'\b(PDFTOTEXT|PDFINFO|SOFFICE|c_e|senza_bbox)\b')


def z_senza_strumenti():
    """Ogni prova che guarda pdftotext, pdfinfo o LibreOffice (nel suo sorgente), rifatta senza nessuno dei tre (come
    su un PC con meno di quelli delle Prove su Windows), non cade e conta fra le saltate: la sua riga dice «saltat…».
    Revisione del 29/11: senza LibreOffice «l'Excel stampato non divide i giorni» saltava la stampa e il suo gemello senza
    dirlo, e senza pdftotext tre prove scrivevano «senza pdftotext» invece di «saltata»: il conto «N prove saltate» era più
    basso del vero. Con loro anche una prova finta che chiede LibreOffice a c_e() e lo salta senza dirlo: la rete di
    _esegui() la segna lo stesso. Gemello: dove gli strumenti ci sono, nessuna prova li dà per mancanti (il conto non è
    sempre pieno)."""
    g = globals()
    veri = {'pdftotext': PDFTOTEXT, 'pdfinfo': PDFINFO, 'LibreOffice': SOFFICE}
    for nome, _, mancati in _fatte:
        assert all(not veri[m] for m in mancati), 'gemello: %s dice che manca %s, che c\'è' % (nome, mancati)
    scelte = [(n, f) for n, f, _ in _fatte if f is not z_senza_strumenti and STRUMENTO.search(inspect.getsource(f))]
    assert len(scelte) >= 10 or SOLO, [n for n, _ in scelte]

    def finta():                                # salta un pezzo in silenzio, ma chiede lo strumento a c_e()
        if c_e('LibreOffice'):
            pass
        return 'fatto'
    scelte.append(('una prova finta che salta un pezzo senza dirlo', finta))
    prima = {k: g[k] for k in ('PDFTOTEXT', 'PDFINFO', 'SOFFICE')}
    g.update(PDFTOTEXT=None, PDFINFO=None, SOFFICE=None)
    try:
        rifatte = [(n,) + _esegui(n, f) for n, f in scelte]
    finally:
        g.update(prima)
        del _mancati[:]                         # quelli delle prove rifatte non sono di questa prova
    cadute = [(n, e, d[:200]) for n, e, d, _ in rifatte if e != 'OK']
    assert not cadute, 'senza gli strumenti cadono: %r' % cadute
    zitte = [(n, d[:200]) for n, e, d, _ in rifatte if 'saltat' not in d]
    assert not zitte, 'senza gli strumenti non dicono «saltat…»: %r' % zitte
    return '%d prove (una finta) rifatte senza pdftotext, pdfinfo e LibreOffice: ognuna lo dice nella sua riga, nessuna caduta' % len(
        rifatte)


prova('senza pdftotext, pdfinfo e LibreOffice ogni prova che li guarda non cade e lo dice nella sua riga (gemello: con, '
      'nessuna li dà per mancanti)', z_senza_strumenti)


shutil.rmtree(PROVVISORIA, ignore_errors=True)
for esito, ar, nome, dettaglio in esiti:
    print('%-6s [%s] %s %s' % (esito, ar, nome, dettaglio))
rotte = [e for e in esiti if e[0] != 'OK']
saltate = [e for e in esiti if e[0] == 'OK' and 'saltat' in str(e[3])]
if saltate:
    print('%d prove saltate, in tutto o in parte, su questo PC: il perché è nella loro riga' % len(saltate))
print('%d prove totali, %d superate, %d da sistemare' % (len(esiti), len(esiti) - len(rotte), len(rotte)))
sys.exit(1 if rotte else 0)
