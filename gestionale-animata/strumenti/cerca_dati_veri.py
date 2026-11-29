# -*- coding: utf-8 -*-
"""Prima di consegnare: niente dei file veri della clinica (Excel o CSV con
pazienti, agende, interventi) deve essere finito nei sorgenti, nelle prove o
nella documentazione. Si passano i file veri, che restano dove sono (mai
copiarli nel progetto):

    python strumenti/cerca_dati_veri.py FILE_VERI... [--cartella DIR]... [--ammessi parola,parola]

Senza --cartella si guarda questa cartella del programma (--cartella puo'
essere anche un file solo, per esempio il PDF della guida). Si leggono i file
di testo (.py .html .md .js .css .iss .bat .txt .spec .json .csv), tranne
dati/luoghi_nascita.json, l'elenco pubblico dei comuni, e i PDF (.pdf), con
pdftotext -enc UTF-8: quello di Poppler o quello di xpdf, che arriva con Git
per Windows e senza -enc scrive in Latin-1 (prove su Windows del 29/11/2026).
I file veri possono essere anche .txt e .pdf.

Un file che non si legge bene non diventa mai «niente trovato»: un PDF senza
pdftotext, con un errore, con un testo che non e' UTF-8 o senza parole (per
esempio fatto di immagini), un file vero di un tipo che non si sa leggere, una
cartella che non c'e'. Sono elencati come NON controllati e la riga finale
dice «CONTROLLO INCOMPLETO» (uscita 2). Un file di testo che non e' UTF-8 (per
esempio fatto con un pdftotext senza -enc UTF-8) si legge come Windows-1252 e
si segnala: prima le lettere accentate si buttavano via in silenzio
(«Fintinò» diventava «Fintin» e non si trovava piu').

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

I nomi dei medici, nei dati di prova di proposito, e i numeri d'esempio si
passano con --ammessi. Esce con 1 se trova numeri, email, codici fiscali o
coppie con un nome di battesimo, con 2 se qualche file non si e' letto bene."""
import argparse
import csv
import io
import os
import re
import shutil
import subprocess
import sys
import unicodedata

QUI = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ESTENSIONI = ('.py', '.html', '.md', '.js', '.css', '.iss', '.bat', '.txt', '.spec', '.json', '.csv')
SALTATI = {'luoghi_nascita.json'}
CARTELLE_SALTATE = {'__pycache__', '.venv', 'build', 'dist', 'Output', '.git', 'node_modules'}
PAROLA = re.compile(r"[A-Za-zÀ-ÖØ-öø-ÿ]+")
CF = re.compile(r'[A-Z]{6}[0-9LMNPQRSTUV]{2}[ABCDEHLMPRST][0-9LMNPQRSTUV]{2}[A-Z][0-9LMNPQRSTUV]{3}[A-Z]')
EMAIL = re.compile(r'[\w.+-]+@[\w-]+(?:\.[\w-]+)+')
NUMERO = re.compile(r'\d[\d .\-/]{6,}\d')
VERI_LETTI = ('.xlsx', '.xlsm', '.csv', '.txt', '.pdf')
PDFTOTEXT = [shutil.which('pdftotext')] if shutil.which('pdftotext') else None


def testo_pdf(percorso):
    """(testo, None) o (None, perche'): il testo di un PDF con pdftotext, sempre -enc UTF-8 (il pdftotext di xpdf,
    che arriva con Git per Windows, senza scrive in Latin-1, e le lettere accentate non si leggerebbero)."""
    if not PDFTOTEXT:
        return None, 'manca pdftotext (Poppler, o xpdf di Git per Windows): il PDF non si legge'
    try:
        r = subprocess.run(PDFTOTEXT + ['-enc', 'UTF-8', percorso, '-'], capture_output=True, timeout=600)
    except (OSError, subprocess.SubprocessError) as e:
        return None, 'pdftotext non parte: %s' % e
    if r.returncode != 0:
        errore = ' '.join(r.stderr.decode('utf-8', 'replace').split())[:200]
        return None, 'pdftotext esce con %d: %s' % (r.returncode, errore or 'nessun messaggio')
    try:
        testo = r.stdout.decode('utf-8')
    except UnicodeDecodeError:
        return None, 'il testo di pdftotext non e\' UTF-8 (ha ignorato -enc UTF-8?)'
    if not PAROLA.search(testo):
        return None, 'nessuna parola nel testo (forse il PDF e\' fatto di immagini)'
    return testo, None


def testo_file(percorso):
    """(testo, avviso, perche'): un file di testo in UTF-8 (anche UTF-16 con il segno iniziale); se non e' UTF-8, letto
    come Windows-1252 con un avviso. Mai lettere buttate via in silenzio. perche' se non si legge affatto."""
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
            testo = dati.decode('cp1252', 'replace')
            avviso = 'non e\' UTF-8: letto come Windows-1252 (un testo fatto con pdftotext senza -enc UTF-8?)'
    if '\x00' in testo:
        return None, None, 'ha caratteri nulli (forse UTF-16 senza il segno iniziale): non si legge'
    return testo, avviso, None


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


def celle(percorso):
    """Le celle di un file vero (le righe, per un PDF). Un file che non si legge solleva ValueError con il perche'."""
    if not percorso.lower().endswith(VERI_LETTI):
        raise ValueError('non so leggere questo tipo di file (vanno bene %s): salvalo come .xlsx o .csv'
                         % ' '.join(VERI_LETTI))
    if percorso.lower().endswith('.pdf'):
        testo, perche = testo_pdf(percorso)
        if perche:
            raise ValueError(perche)
        for riga in testo.splitlines():
            if riga.strip():
                yield riga
        return
    if percorso.lower().endswith(('.xlsx', '.xlsm')):
        import openpyxl
        libro = openpyxl.load_workbook(percorso, data_only=True, read_only=True)
        for foglio in libro.worksheets:
            for riga in foglio.iter_rows(values_only=True):
                for v in riga:
                    if v is not None:
                        yield str(v)
        return
    testo, _, perche = testo_file(percorso)          # gli Excel salvati come CSV sono spesso in Windows-1252
    if perche:
        raise ValueError(perche)
    testo = testo.lstrip('\ufeff')
    prima = testo.split('\n', 1)[0]
    for riga in csv.reader(io.StringIO(testo), delimiter=';' if prima.count(';') > prima.count(',') else ','):
        for v in riga:
            if v.strip():
                yield v


def file_del_progetto(cartelle, non_letti):
    """I file da guardare (testo e PDF). Una cartella che non c'e' finisce in non_letti; un file dato come cartella si
    guarda lui."""
    for cartella in cartelle:
        if os.path.isfile(cartella):
            yield cartella
            continue
        if not os.path.isdir(cartella):
            non_letti[cartella] = 'la cartella non c\'e\''
            continue
        for radice, sotto, nomi in os.walk(cartella):
            sotto[:] = [s for s in sotto if s not in CARTELLE_SALTATE and not s.endswith('_tmp')]
            for n in nomi:
                if n.endswith(ESTENSIONI + ('.pdf',)) and n not in SALTATI:
                    yield os.path.join(radice, n)


def main(argomenti=None):
    p = argparse.ArgumentParser(description='Cerca nel progetto i dati dei file veri della clinica.')
    p.add_argument('veri', nargs='+', help='file veri (.xlsx, .csv, .txt o .pdf), letti e basta')
    p.add_argument('--cartella', action='append', help='cartella da guardare (anche piu\' volte)')
    p.add_argument('--ammessi', default='', help='parole, numeri o email da non segnalare, separati da virgole (i medici)')
    a = p.parse_args(argomenti)
    ammessi = {norma(x.strip()) for x in a.ammessi.split(',') if x.strip()}
    cartelle = a.cartella or [QUI]

    numeri, email, codici, parole, coppie = set(), set(), set(), set(), set()
    non_letti, avvisi, pdf_letti = {}, {}, 0
    for f in a.veri:
        try:
            tutte = list(celle(f))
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
    for f in file_del_progetto(cartelle, non_letti):
        breve = os.path.relpath(f, cartelle[0]) if f.startswith(cartelle[0]) and f != cartelle[0] else f
        if f.lower().endswith('.pdf'):
            testo, perche = testo_pdf(f)
            pdf_letti += perche is None
        else:
            testo, avviso, perche = testo_file(f)
            if avviso:
                avvisi[breve] = avviso
        if perche:
            non_letti[breve] = perche
            continue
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
    print('\n%d file veri letti: %d numeri, %d email, %d codici fiscali, %d parole; %d PDF del progetto letti. %s' % (
        len(a.veri) - sum(1 for k in non_letti if k.endswith('(file vero)')), len(numeri), len(email), len(codici),
        len(parole), pdf_letti, esito))
    return 1 if gravi else (2 if non_letti else 0)


if __name__ == '__main__':
    sys.exit(main())
