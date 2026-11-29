# -*- coding: utf-8 -*-
"""Prima di consegnare: niente dei file veri della clinica (Excel o CSV con
pazienti, agende, interventi) deve essere finito nei sorgenti, nelle prove o
nella documentazione. Si passano i file veri, che restano dove sono (mai
copiarli nel progetto):

    python strumenti/cerca_dati_veri.py FILE_VERI... [--cartella DIR]... [--ammessi parola,parola]

Senza --cartella si guarda questa cartella del programma (--cartella puo'
essere anche un file solo, per esempio il PDF della guida). Si guardano tutti
i file, con l'estensione scritta in maiuscolo o in minuscolo (GUIDA.PDF e
Note.TXT come guida.pdf e note.txt), tranne dati/luoghi_nascita.json, l'elenco
pubblico dei comuni:
- i file di testo, qualunque sia l'estensione (.py .md .tsv .sh .yml .diff
  ...): in UTF-8 (anche UTF-16 con il segno iniziale); i pezzi che non sono
  UTF-8 (per esempio una riga incollata da un testo fatto con un pdftotext
  senza -enc UTF-8) si leggono come Windows-1252, con un avviso, e il resto
  del file resta UTF-8: mai lettere buttate via o rovinate;
- i PDF, con pdftotext -enc UTF-8: quello di Poppler o quello di xpdf, che
  arriva con Git per Windows e senza -enc scrive in Latin-1 (prove su Windows
  del 29/11/2026). Ogni PDF si legge tre volte: senza opzioni, con -layout e
  con -raw, perche' una tabella (Cognome | Nome) un pdftotext la puo' scrivere
  colonna per colonna, e allora il cognome e il nome non sono vicini; in uno
  degli altri modi la riga resta intera. Un PDF con immagini si legge (il
  testo) e si segnala: le immagini il controllo non le legge, si guardano a
  occhio;
- gli Excel (.xlsx .xlsm) e i database (SQLite, come agende.db): una copia
  del file vero lasciata in una cartella del progetto si trova;
- immagini, video e caratteri non si leggono: si contano nella riga finale
  (immagini e video vanno guardati a occhio).
I file veri possono essere .xlsx, .xlsm, .csv, .txt e .pdf.

Un file che non si legge bene non diventa mai «niente trovato»: un PDF senza
pdftotext, con un errore (anche solo su una pagina: pdftotext lo scrive e
continua), con un testo che non e' UTF-8 o senza parole (per esempio fatto di
immagini), un file che non e' testo e che il controllo non sa leggere (.xls,
.docx, .zip ...), un file vero di un tipo che non si sa leggere, una
cartella che non c'e' o in cui non si e' letto nessun file. Sono elencati
come NON controllati e la riga finale dice «CONTROLLO INCOMPLETO» (uscita 2).

Cerca:
- numeri di 8 cifre o piu' (telefoni, codici; non le date) che ci sono nei
  file veri;
- email e codici fiscali che ci sono nei file veri;
- coppie di parole dei file veri (cognome e nome, in un ordine o nell'altro)
  scritte nel progetto con le iniziali maiuscole: gravi se una delle due e'
  un nome di battesimo, altrimenti da guardare (spesso intestazioni);
- parole dei file veri che nel progetto compaiono solo con l'iniziale
  maiuscola (possibili cognomi): queste si guardano a occhio, molte sono
  parole normali, nomi stranieri o nomi di prestazioni.
Le parole hanno tutte le lettere, anche quelle che non sono in Latin-1
(«Fintinăscu», «Provołi»): prima la ă spezzava la parola e il cognome non si
trovava.

I nomi dei medici, nei dati di prova di proposito, e i numeri d'esempio si
passano con --ammessi. Esce con 1 se trova numeri, email, codici fiscali o
coppie con un nome di battesimo, con 2 se qualche file non si e' letto bene."""
import argparse
import codecs
import csv
import io
import os
import pathlib
import re
import shutil
import subprocess
import sys
import unicodedata

QUI = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ESTENSIONI = ('.py', '.html', '.md', '.js', '.css', '.iss', '.bat', '.txt', '.spec', '.json', '.csv')   # testo di certo
IMMAGINI_E_VIDEO = ('.png', '.jpg', '.jpeg', '.gif', '.bmp', '.ico', '.webp', '.tif', '.tiff', '.heic', '.webm', '.mp4',
                    '.mov', '.avi', '.mkv', '.m4v', '.wmv')
CARATTERI = ('.ttf', '.otf', '.woff', '.woff2', '.eot')            # i file dei caratteri: niente dati da cercare
SALTATI = {'luoghi_nascita.json'}
CARTELLE_SALTATE = {'__pycache__', '.venv', 'build', 'dist', 'Output', '.git', 'node_modules'}
# una parola: lettere di ogni lingua (anche ă ș ł č ő, che non sono in Latin-1), con i segni staccati (ă scritta come
# a + ˘) dentro la parola
PAROLA = re.compile(r"[^\W\d_](?:[^\W\d_]|[\u0300-\u036f])*")
CF = re.compile(r'[A-Z]{6}[0-9LMNPQRSTUV]{2}[ABCDEHLMPRST][0-9LMNPQRSTUV]{2}[A-Z][0-9LMNPQRSTUV]{3}[A-Z]')
EMAIL = re.compile(r'[\w.+-]+@[\w-]+(?:\.[\w-]+)+')
NUMERO = re.compile(r'\d[\d .\-/]{6,}\d')
VERI_LETTI = ('.xlsx', '.xlsm', '.csv', '.txt', '.pdf')
PDFTOTEXT = [shutil.which('pdftotext')] if shutil.which('pdftotext') else None
# le righe di pdftotext (Poppler e xpdf) che dicono che una parte del PDF non si e' letta: «Syntax Error», «I/O Error»,
# «Internal Error», «Permission Error», «Unimplemented Feature»; «Config Error» (le impostazioni di xpdf sul PC) e
# «Syntax Warning» sono solo avvisi
ERRORE_PDF = re.compile(r'(?<!Config )\bError\b|Unimplemented')
IMMAGINE_PDF = re.compile(rb'/Subtype\s*/Image\b')
# i modi in cui si legge ogni PDF (revisione del 29/11, win-pdf2). Senza opzioni pdftotext mette il testo nell'ordine in
# cui si legge, e una tabella Cognome | Nome con le righe fitte Poppler la scrive colonna per colonna (prima tutti i
# cognomi, poi tutti i nomi): la coppia non si formava e il controllo diceva «Niente di grave trovato» con un paziente
# vero nel PDF. Con -layout la riga resta intera, come e' nella pagina; con -raw le parole sono nell'ordine in cui il PDF
# le scrive. Il pdftotext di xpdf mette in ordine il testo in un altro modo: per questo tutti e tre, e le coppie si
# cercano in ognuno.
MODI_PDF = ((), ('-layout',), ('-raw',))


def _pezzi_1252(errore):
    """I byte che non sono UTF-8, letti uno per uno come Windows-1252 (i cinque che Windows-1252 non ha, come Latin-1)."""
    pezzo = errore.object[errore.start:errore.end]
    return ''.join(bytes([b]).decode('cp1252') if b not in (0x81, 0x8d, 0x8f, 0x90, 0x9d) else chr(b)
                   for b in pezzo), errore.end


codecs.register_error('cerca_dati_veri_1252', _pezzi_1252)


def testo_pdf(percorso):
    """(testo, avviso, perche'): il testo di un PDF con pdftotext, sempre -enc UTF-8 (il pdftotext di xpdf, che arriva
    con Git per Windows, senza scrive in Latin-1, e le lettere accentate non si leggerebbero), letto in ognuno dei
    MODI_PDF e messo insieme, un modo dopo l'altro (una tabella scritta colonna per colonna in un modo ha le sue righe
    intere in un altro). perche' se non si e' letto bene, in uno qualsiasi dei modi: anche quando pdftotext esce con 0
    ma scrive un errore (una pagina rovinata: il testo e' solo delle altre). avviso se il PDF ha immagini (quello che
    c'e' dentro non si legge) o se pdftotext scrive altro."""
    if not PDFTOTEXT:
        return None, None, 'manca pdftotext (Poppler, o xpdf di Git per Windows): il PDF non si legge'
    testi, scritto = [], []
    for modo in MODI_PDF:
        chi = ' '.join(('pdftotext',) + tuple(modo))          # «pdftotext», «pdftotext -layout», «pdftotext -raw»
        try:
            r = subprocess.run(PDFTOTEXT + ['-enc', 'UTF-8'] + list(modo) + [percorso, '-'], capture_output=True,
                               timeout=600)
        except (OSError, subprocess.SubprocessError) as e:
            return None, None, '%s non parte: %s' % (chi, e)
        righe = [' '.join(x.split()) for x in r.stderr.decode('utf-8', 'replace').splitlines() if x.strip()]
        scritto += [x for x in righe if x not in scritto]
        if r.returncode != 0:
            return None, None, '%s esce con %d: %s' % (chi, r.returncode, '; '.join(righe)[:200] or 'nessun messaggio')
        errori = [x for x in righe if ERRORE_PDF.search(x)]
        if errori:
            return None, None, '%s ha trovato %d errori nel PDF (una parte puo\' non essersi letta): %s' % (
                chi, len(errori), '; '.join(errori)[:200])
        try:
            testi.append(r.stdout.decode('utf-8'))
        except UnicodeDecodeError:
            return None, None, 'il testo di %s non e\' UTF-8 (ha ignorato -enc UTF-8?)' % chi
    testo = '\n'.join(testi)
    if not PAROLA.search(testo):
        return None, None, 'nessuna parola nel testo (forse il PDF e\' fatto di immagini)'
    avvisi = []
    try:
        with open(percorso, 'rb') as f:
            immagini = len(IMMAGINE_PDF.findall(f.read()))
    except OSError:
        immagini = 0
    if immagini:
        avvisi.append('ha %d immagini: il controllo legge solo il testo, le immagini guardale a occhio' % immagini)
    if scritto:
        avvisi.append('pdftotext ha scritto: %s' % '; '.join(scritto)[:200])
    return testo, '; '.join(avvisi) or None, None


def testo_file(percorso):
    """(testo, avviso, perche'): un file di testo in UTF-8 (anche UTF-16 con il segno iniziale). I pezzi che non sono
    UTF-8 si leggono come Windows-1252, con un avviso, e il resto resta UTF-8 (prima tutto il file come Windows-1252:
    una sola riga in Latin-1 rovinava le lettere accentate scritte in UTF-8, «Fintinò» diventava «FintinÃ²»). Mai
    lettere buttate via o rovinate. perche' se non si legge affatto."""
    try:
        with open(percorso, 'rb') as f:
            dati = f.read()
    except OSError as e:
        return None, None, 'non si apre: %s' % e
    avviso = None
    if dati.startswith((b'\xff\xfe', b'\xfe\xff')):
        testo = dati.decode('utf-16', 'replace')
    else:
        try:
            testo = dati.decode('utf-8')
        except UnicodeDecodeError:
            testo = dati.decode('utf-8', 'cerca_dati_veri_1252')
            avviso = 'non e\' tutto UTF-8: i pezzi che non lo sono letti come Windows-1252 (un testo fatto con ' \
                'pdftotext senza -enc UTF-8?)'
    if '\x00' in testo:
        return None, None, 'ha caratteri nulli (forse UTF-16 senza il segno iniziale): non si legge'
    return testo, avviso, None


def testo_database(percorso):
    """(testo, avviso, perche'): i valori di tutte le tabelle di un database SQLite (come agende.db), letto e basta."""
    import sqlite3
    modo = 'ro' if os.path.exists(percorso + '-wal') else 'ro&immutable=1'     # con il -wal: anche le ultime scritture
    pezzi = []
    try:
        con = sqlite3.connect('%s?mode=%s' % (pathlib.Path(os.path.abspath(percorso)).as_uri(), modo), uri=True)
        try:
            for (tabella,) in con.execute("SELECT name FROM sqlite_master WHERE type = 'table'").fetchall():
                for riga in con.execute('SELECT * FROM "%s"' % tabella.replace('"', '""')):
                    pezzi.append('\n'.join(str(v) for v in riga if v is not None and not isinstance(v, bytes)))
        finally:
            con.close()
    except sqlite3.Error as e:
        return None, None, 'il database non si legge: %s' % e
    return '\n'.join(pezzi), None, None


def leggi_del_progetto(percorso):
    """(tipo, testo, avviso, perche') di un file del progetto: tipo e' 'pdf', 'excel', 'database' o 'testo'."""
    nome = percorso.lower()
    if nome.endswith('.pdf'):
        return ('pdf',) + testo_pdf(percorso)
    if nome.endswith(('.xlsx', '.xlsm')):
        try:
            return 'excel', '\n'.join(celle(percorso)), None, None
        except Exception as e:
            return 'excel', None, None, 'il file Excel non si legge: %s: %s' % (type(e).__name__, e)
    try:
        with open(percorso, 'rb') as f:
            inizio = f.read(16)
    except OSError as e:
        return 'testo', None, None, 'non si apre: %s' % e
    if inizio == b'SQLite format 3\x00':
        return ('database',) + testo_database(percorso)
    testo, avviso, perche = testo_file(percorso)
    if perche and 'nulli' in perche and not nome.endswith(ESTENSIONI):
        perche = 'non e\' un file di testo e il controllo non sa leggere questo tipo di file (%s): toglilo dal ' \
            'progetto o guardalo tu' % (os.path.splitext(nome)[1] or 'senza estensione')
    return 'testo', testo, avviso, perche


def norma(parola):
    p = unicodedata.normalize('NFKD', parola)
    return ''.join(c for c in p if not unicodedata.combining(c)).lower()


def data(n):
    """Una data (con l'ora), non un telefono: 20260915, 2026091508, 25092026."""
    def valida(a, m, g):
        return 1900 <= a <= 2100 and 1 <= m <= 12 and 1 <= g <= 31
    return valida(int(n[:4]), int(n[4:6]), int(n[6:8])) or (len(n) == 8 and valida(int(n[4:]), int(n[2:4]), int(n[:2])))


def numeri_in(testo):
    return {n for n in (re.sub(r'\D', '', x) for x in NUMERO.findall(testo)) if len(n) >= 8 and not data(n)}


def celle(percorso, avvisi=None):
    """Le celle di un file vero (le righe, per un PDF). Un file che non si legge solleva ValueError con il perche'. Gli
    avvisi di un PDF (le immagini) vanno in avvisi, se c'e'."""
    if not percorso.lower().endswith(VERI_LETTI):
        raise ValueError('non so leggere questo tipo di file (vanno bene %s): salvalo come .xlsx o .csv'
                         % ' '.join(VERI_LETTI))
    if percorso.lower().endswith('.pdf'):
        testo, avviso, perche = testo_pdf(percorso)
        if perche:
            raise ValueError(perche)
        if avviso and avvisi is not None:
            avvisi['%s (file vero)' % percorso] = avviso
        for riga in testo.splitlines():
            if riga.strip():
                yield riga
        return
    if percorso.lower().endswith(('.xlsx', '.xlsm')):
        import openpyxl
        libro = openpyxl.load_workbook(percorso, data_only=True, read_only=True)
        try:
            for foglio in libro.worksheets:
                for riga in foglio.iter_rows(values_only=True):
                    for v in riga:
                        if v is not None:
                            yield str(v)
        finally:
            libro.close()
        return
    testo, _, perche = testo_file(percorso)          # gli Excel salvati come CSV sono spesso in Windows-1252
    if perche:
        raise ValueError(perche)
    testo = testo.lstrip('﻿')
    prima = testo.split('\n', 1)[0]
    for riga in csv.reader(io.StringIO(testo), delimiter=';' if prima.count(';') > prima.count(',') else ','):
        for v in riga:
            if v.strip():
                yield v


def _parte_di_un_database(percorso):
    """Il -wal, il -shm o il -journal di un database che c'e' accanto: si legge con il database."""
    for coda in ('-wal', '-shm', '-journal'):
        if percorso.lower().endswith(coda) and os.path.isfile(percorso[:-len(coda)]):
            return True
    return False


def file_del_progetto(cartella, non_letti, non_testo):
    """I file da leggere di una cartella (o il file stesso, se e' un file). Una cartella che non c'e' finisce in
    non_letti; immagini, video e caratteri non si leggono e si contano in non_testo ({estensione: quanti})."""
    if os.path.isfile(cartella):
        tutti = [cartella]
    elif not os.path.isdir(cartella):
        non_letti[cartella] = 'la cartella non c\'e\''
        return
    else:
        tutti = []
        for radice, sotto, nomi in os.walk(cartella):
            sotto[:] = [s for s in sotto if s not in CARTELLE_SALTATE and not s.endswith('_tmp')]
            tutti += [os.path.join(radice, n) for n in sorted(nomi) if n.lower() not in SALTATI]
    for f in tutti:
        estensione = os.path.splitext(f)[1].lower()
        if os.path.basename(f).lower() == 'thumbs.db':        # le miniature delle immagini fatte da Windows
            estensione = 'thumbs.db'
        if estensione in IMMAGINI_E_VIDEO + CARATTERI + ('thumbs.db',):
            non_testo[estensione] = non_testo.get(estensione, 0) + 1
        elif not _parte_di_un_database(f):
            yield f


def main(argomenti=None):
    p = argparse.ArgumentParser(description='Cerca nel progetto i dati dei file veri della clinica.')
    p.add_argument('veri', nargs='+', help='file veri (.xlsx, .csv, .txt o .pdf), letti e basta')
    p.add_argument('--cartella', action='append', help='cartella da guardare (anche piu\' volte)')
    p.add_argument('--ammessi', default='', help='parole, numeri o email da non segnalare, separati da virgole (i medici)')
    a = p.parse_args(argomenti)
    ammessi = {norma(x.strip()) for x in a.ammessi.split(',') if x.strip()}
    cartelle = a.cartella or [QUI]

    numeri, email, codici, parole, coppie = set(), set(), set(), set(), set()
    non_letti, avvisi = {}, {}
    for f in a.veri:
        try:
            tutte = list(celle(f, avvisi))
        except Exception as e:                       # mai un file vero saltato in silenzio
            non_letti['%s (file vero)' % f] = str(e) if isinstance(e, ValueError) else '%s: %s' % (type(e).__name__, e)
            continue
        for testo in tutte:
            numeri |= {n for n in numeri_in(testo) | set(re.findall(r'\d{8,}', testo))
                       if not data(n) and n not in ammessi}
            email |= {m.lower() for m in EMAIL.findall(testo)} - ammessi
            codici |= set(CF.findall(testo.upper())) - {x.upper() for x in ammessi}
            w = [norma(x) for x in PAROLA.findall(testo)]
            parole |= {x for x in w if len(x) >= 4 and x not in ammessi}
            coppie |= {(x, y) for x, y in zip(w, w[1:]) if len(x) >= 3 and len(y) >= 3}

    trovati = {'numeri': {}, 'email': {}, 'codici fiscali': {}, 'coppie di nomi': {}}
    maiuscole, minuscole, dove = set(), set(), {}
    letti = {'testo': 0, 'pdf': 0, 'excel': 0, 'database': 0}
    non_testo = {}
    for cartella in cartelle:
        da_leggere, non_testo_prima = 0, sum(non_testo.values())
        for f in file_del_progetto(cartella, non_letti, non_testo):
            da_leggere += 1
            breve = os.path.relpath(f, cartelle[0]) if f.startswith(cartelle[0]) and f != cartelle[0] else f
            tipo, testo, avviso, perche = leggi_del_progetto(f)
            if avviso:
                avvisi[breve] = avviso
            if perche:
                non_letti[breve] = perche
                continue
            letti[tipo] += 1
            for n in numeri_in(testo):
                for v in numeri:
                    if n == v or (len(n) >= 8 and n in v) or (len(v) >= 8 and v in n):
                        trovati['numeri'].setdefault(v, set()).add(breve)
            basso = testo.lower()
            for m in email:
                if m in basso:
                    trovati['email'].setdefault(m, set()).add(breve)
            alto = testo.upper()
            for c in codici:
                if c in alto:
                    trovati['codici fiscali'].setdefault(c, set()).add(breve)
            gettoni = PAROLA.findall(testo)
            for g in gettoni:
                n = norma(g)
                (maiuscole if g[0].isupper() else minuscole).add(n)
                if g[0].isupper() and n in parole:
                    dove.setdefault(n, set()).add(breve)
            for x, y in zip(gettoni, gettoni[1:]):
                if x[0].isupper() and y[0].isupper():
                    cx, cy = norma(x), norma(y)
                    if ((cx, cy) in coppie or (cy, cx) in coppie) and not (cx in ammessi or cy in ammessi):
                        trovati['coppie di nomi'].setdefault('%s %s' % (x, y), set()).add(breve)
        if not da_leggere and os.path.exists(cartella):
            # nessun file da leggere: una cartella vuota, o con sole immagini (qui non si e' guardato niente)
            non_letti[cartella] = 'nessun file letto%s: qui non si e\' controllato niente' % (
                ' (solo immagini, video o caratteri, che il controllo non legge)'
                if sum(non_testo.values()) > non_testo_prima else ' (la cartella e\' vuota)')
    # una coppia di parole che nel progetto si usano anche minuscole e' testo normale ("Visita Ginecologica");
    # e' grave se una delle due e' un nome di battesimo, altrimenti si guarda a occhio ("Totale Slot")
    sys.path.insert(0, QUI)
    from importa import NOMI_PROPRI
    coppie_dubbie = {}
    for k, v in list(trovati['coppie di nomi'].items()):
        parole_k = [norma(w) for w in k.split()]
        if all(w in minuscole for w in parole_k):
            del trovati['coppie di nomi'][k]
        elif not any(w in NOMI_PROPRI for w in parole_k):
            coppie_dubbie[k] = trovati['coppie di nomi'].pop(k)
    da_guardare = sorted(w for w in dove if w not in minuscole)

    gravi = 0
    for tipo, cose in trovati.items():
        if cose:
            gravi += len(cose)
            print('%s dei file veri trovati nel progetto:' % tipo.capitalize())
            for cosa, files in sorted(cose.items()):
                print('  %s  ->  %s' % (cosa, ', '.join(sorted(files)[:4])))
    if coppie_dubbie:
        print('Coppie di parole dei file veri, senza nomi di battesimo (da guardare a occhio):')
        for cosa, files in sorted(coppie_dubbie.items()):
            print('  %s  ->  %s' % (cosa, ', '.join(sorted(files)[:3])))
    if da_guardare:
        print('Parole dei file veri che nel progetto compaiono solo con la maiuscola (da guardare a occhio):')
        for w in da_guardare:
            print('  %-20s %s' % (w, ', '.join(sorted(dove[w])[:3])))
    immagini = {k: v for k, v in non_testo.items() if k not in CARATTERI}
    if non_testo:
        print('Non letti perche\' non sono testo: %s%s' % (
            ', '.join('%d %s' % (v, k) for k, v in sorted(non_testo.items(), key=lambda x: (-x[1], x[0]))),
            ' (le immagini e i video guardali a occhio: mai dati veri dentro)' if immagini else ''))
    if avvisi:
        print('File letti con un avviso (da guardare):')
        for f, perche in sorted(avvisi.items()):
            print('  %s: %s' % (f, perche))
    if non_letti:
        print('FILE NON LETTI BENE: per questi il controllo NON c\'e\' stato:')
        for f, perche in sorted(non_letti.items()):
            print('  %s: %s' % (f, perche))
    if gravi:
        esito = 'DA SISTEMARE: %d cose trovate.' % gravi
    elif non_letti:
        esito = 'CONTROLLO INCOMPLETO: %d file non letti bene (sopra il perche\'): per loro non si puo\' dire niente.' % (
            len(non_letti))
    else:
        esito = 'Niente di grave trovato.'
    if gravi and non_letti:
        esito += ' E %d file non letti bene (sopra il perche\').' % len(non_letti)
    guardare = []
    if immagini:
        guardare.append('%d immagini e video' % sum(immagini.values()))
    if avvisi:
        guardare.append('%d file con un avviso' % len(avvisi))
    print('\n%d file veri letti: %d numeri, %d email, %d codici fiscali, %d parole; %d file del progetto letti (%d PDF, '
          '%d Excel, %d database)%s. %s' % (
              len(a.veri) - sum(1 for k in non_letti if k.endswith('(file vero)')), len(numeri), len(email), len(codici),
              len(parole), sum(letti.values()), letti['pdf'], letti['excel'], letti['database'],
              '; da guardare a occhio: %s' % ' e '.join(guardare) if guardare else '', esito))
    return 1 if gravi else (2 if non_letti else 0)


if __name__ == '__main__':
    sys.exit(main())
