# -*- coding: utf-8 -*-
"""Leggere i PDF nelle prove con pdftotext e pdfinfo: quelli di Poppler (Linux) o quelli di xpdf (su Windows
arriva con Git per Windows, ed è quello delle «Prove su Windows»).

Le «Prove su Windows» del 29/11/2026 (prove_report_sale.py, 7 prove cadute in tutte e due le cartelle) hanno fatto
vedere due differenze, e ce ne sono altre due da non lasciare al caso:
- senza «-enc» xpdf scrive in Latin-1: «·» diventa il byte 0xb7, che in UTF-8 non si legge. Qui sempre
  «-enc UTF-8», che Poppler e xpdf capiscono tutti e due (UTF8);
- xpdf non ha -bbox-layout (la posizione delle parole): esce con l'uso su stderr e niente su stdout. Chi ne ha
  bisogno guarda scopri(), fatta una volta sola all'inizio, che lo prova su un PDF piccolo fatto qui (non dal nome
  del programma); se manca, quelle prove dicono «saltata:» con il nome e la versione del pdftotext trovato;
- xpdf non legge il PDF da stdin («-»): sempre un file;
- il pdfinfo di xpdf forse non scrive il nome del foglio («(A3)»): le misure si leggono dai numeri;
- Poppler e xpdf non mettono righe e spazi allo stesso modo (e non li mettono uguali -layout, -raw e senza opzioni):
  nell'esecuzione 79 delle Prove su Windows (29/11) il 14/01/2027 del PDF pieno, con data, giorno e ora cercati di
  seguito, non sembrava diviso. I controlli cercano parole intere o pezzi scritti in una riga sola e li contano.

testo() e info() fanno cadere la prova con il perché se il programma esce con un errore o scrive qualcosa che non
è UTF-8: mai un testo vuoto o con le lettere buttate via, che farebbe passare da soli i controlli «non c'è».

finto_xpdf() scrive un pdftotext e un pdfinfo che fanno come xpdf sopra quelli veri che ci sono: lo usano i gemelli
(prove_report_sale.py, prove_cerca_dati_veri.py) per provare, anche dove c'è Poppler, che la lettura va con xpdf e
che scopri() dice no quando -bbox-layout non c'è. Non imita come xpdf mette le righe: sotto c'è Poppler.
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile
from html import unescape
from io import BytesIO


def _comando(nome):
    percorso = shutil.which(nome)
    return [percorso] if percorso else None


PDFTOTEXT = _comando('pdftotext')
PDFINFO = _comando('pdfinfo')
UTF8 = ['-enc', 'UTF-8']
PROVA = 'Città Perché · Nicolò'                     # il testo del PDF piccolo di scopri(): accenti e «·»
# una parola di pdftotext -bbox-layout, come la legge celle_dal_pdf di prove_report_sale.py
PAROLA_BBOX = re.compile(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>')


def versione(comando):
    """La prima riga di «-v» (Poppler e xpdf la scrivono su stderr) e il programma: per i messaggi «saltata:»."""
    if not comando:
        return 'nessuno'
    return '«%s» (%s)' % (_righe_v(comando)[0], ' '.join(comando))


def prima_riga_v(comando):
    return _righe_v(comando)[0]


def _righe_v(comando):
    try:
        r = subprocess.run(comando + ['-v'], capture_output=True, timeout=60)
        righe = [x.strip() for x in (r.stdout + r.stderr).decode('utf-8', 'replace').splitlines() if x.strip()]
    except (OSError, subprocess.SubprocessError) as e:
        righe = ['versione sconosciuta: %s' % e]
    return righe or ['versione sconosciuta']


def e_poppler(comando):
    """Solo per i gemelli, mai per decidere cosa provare né su come pdftotext mette le righe: con Poppler -bbox-layout
    c'è sempre (scopri, prove_report_sale) e un PDF con una pagina rovinata esce con 0 e «Syntax Error»
    (prove_cerca_dati_veri.l_gemello_xpdf)."""
    return bool(comando) and 'poppler' in ' '.join(_righe_v(comando)).lower()


def _su_file(dati, fai, cartella=None):
    """fai(percorso) su un file: i byte del PDF si scrivono in un file provvisorio (xpdf non legge da stdin)."""
    if isinstance(dati, str):
        return fai(dati)
    with tempfile.NamedTemporaryFile(suffix='.pdf', dir=cartella, delete=False) as f:
        f.write(dati)
    try:
        return fai(f.name)
    finally:
        os.remove(f.name)


def _lancia(comando, opzioni, dati, cartella=None, su_stdout=True):
    """pdftotext (su_stdout: il testo su stdout, «-») o pdfinfo con «-enc UTF-8» (l'unico posto dove si mette, per tutti
    e due) e le opzioni, sul PDF (i byte o il percorso). Il risultato di subprocess.run."""
    fine = ['-'] if su_stdout else []

    def fai(f):
        return subprocess.run(comando + UTF8 + list(opzioni) + [f] + fine, capture_output=True, timeout=300)
    return _su_file(dati, fai, cartella)


def _in_utf8(r, comando, chi):
    errore = ' '.join(r.stderr.decode('utf-8', 'replace').split())[:300]
    assert r.returncode == 0, '%s esce con %d (%s): %s' % (chi, r.returncode, versione(comando), errore or 'niente su stderr')
    try:
        return r.stdout.decode('utf-8')
    except UnicodeDecodeError as e:
        raise AssertionError('%s non scrive in UTF-8 (%s): %s' % (chi, versione(comando), e))


def testo(dati, *opzioni, comando=None, cartella=None):
    """Il testo di un PDF (i byte o il percorso) con pdftotext -enc UTF-8 e le opzioni date («-layout», «-f», «3»…)."""
    comando = comando or PDFTOTEXT
    assert comando, 'manca pdftotext'
    return _in_utf8(_lancia(comando, opzioni, dati, cartella), comando, 'pdftotext')


def info(dati, *opzioni, comando=None, cartella=None):
    """Quello che dice pdfinfo -enc UTF-8 di un PDF (i byte o il percorso)."""
    comando = comando or PDFINFO
    assert comando, 'manca pdfinfo'
    return _in_utf8(_lancia(comando, opzioni, dati, cartella, su_stdout=False), comando, 'pdfinfo')


def pagine_di(info_pdf):
    m = re.search(r'^Pages:\s+(\d+)', info_pdf, re.M)
    return int(m.group(1)) if m else None


def misure_di(info_pdf):
    """Le misure di ogni pagina, arrotondate, da «Page    1 size: 1190.55 x 841.89 pts…» (con -f e -l)."""
    return [(round(float(w)), round(float(h))) for w, h in
            re.findall(r'^Page\s+\d+\s+size:\s+([\d.]+) x ([\d.]+)', info_pdf, re.M)]


def titolo_di(info_pdf):
    m = re.search(r'^Title:[ \t]*(.*?)\s*$', info_pdf, re.M)
    return m.group(1) if m else None


def pdf_piccolo(righe=(PROVA,), titolo=PROVA):
    """Un PDF di una pagina con le righe date (Helvetica, dall'alto), fatto con reportlab."""
    from reportlab.pdfgen import canvas
    uscita = BytesIO()
    c = canvas.Canvas(uscita, pagesize=(595.28, 841.89))
    c.setTitle(titolo)
    c.setFont('Helvetica', 14)
    for k, riga in enumerate(righe):
        c.drawString(72, 760 - 24 * k, riga)
    c.save()
    return uscita.getvalue()


class Scoperta:
    """Cosa sa fare un pdftotext. testo e bbox: None se va, altrimenti il perché."""

    def __init__(self, nome, testo, bbox):
        self.nome, self.testo, self.bbox = nome, testo, bbox

    def __repr__(self):
        return 'Scoperta(%s, testo: %s, -bbox-layout: %s)' % (self.nome, self.testo or 'sì', self.bbox or 'sì')


def scopri(comando=None):
    """Una volta sola, all'inizio delle prove: il pdftotext trovato legge il testo in UTF-8 e sa dire la posizione
    delle parole (-bbox-layout)? Provato su pdf_piccolo(), non dal nome del programma."""
    comando = comando or PDFTOTEXT
    if not comando:
        return Scoperta('nessun pdftotext', 'manca pdftotext', 'manca pdftotext')
    dati = pdf_piccolo()
    try:
        letto = ' '.join(testo(dati, '-layout', comando=comando).split())
        perche_testo = None if letto == PROVA else 'un PDF con «%s» si legge «%s»' % (PROVA, letto[:80])
    except AssertionError as e:
        perche_testo = str(e)
    r = _lancia(comando, ['-bbox-layout'], dati)
    parole = [unescape(p[4]) for p in PAROLA_BBOX.findall(r.stdout.decode('utf-8', 'replace'))]
    if r.returncode != 0 or not r.stdout:
        perche_bbox = 'non sa dire la posizione delle parole (-bbox-layout: esce con %d e scrive %d byte)' % (
            r.returncode, len(r.stdout))
    elif ' '.join(parole) != PROVA:
        perche_bbox = 'con -bbox-layout le parole di un PDF con «%s» sono %r' % (PROVA, parole[:6])
    else:
        perche_bbox = None
    return Scoperta(versione(comando), perche_testo, perche_bbox)


# ------------------------------------------------------------------ il finto xpdf dei gemelli
FINTO_XPDF = r'''# -*- coding: utf-8 -*-
# Un pdftotext o un pdfinfo come quelli di xpdf, sopra quello vero (scritto da prove_pdf.finto_xpdf, solo per le prove):
# senza -enc in Latin-1, fine riga \r\n come su Windows, le opzioni di Poppler (-bbox-layout…) non le conosce
# (l'uso su stderr, uscita 99), il PDF non da stdin, pdfinfo senza il nome del foglio dopo le misure.
import re
import subprocess
import sys

programma, vero, argomenti = sys.argv[1], sys.argv[2], sys.argv[3:]
testa = '%s version 4.06 [www.xpdfreader.com]\nCopyright 1996-2024 Glyph & Cog, LLC\n' % programma
if '-v' in argomenti:
    sys.stderr.write(testa)
    sys.exit(0)
SOLO_POPPLER = {'-bbox', '-bbox-layout', '-htmlmeta', '-tsv', '-cropbox', '-r', '-x', '-y', '-W', '-H', '-colspacing',
                '-listenc', '-custom', '-js', '-struct', '-struct-text', '-isodates', '-dests', '-url'}
if SOLO_POPPLER & set(argomenti):
    sys.stderr.write(testa + 'Usage: %s [options] <PDF-file>\n' % programma)
    sys.exit(99)
CON_VALORE = {'-f', '-l', '-enc', '-eol', '-fixed', '-opw', '-upw'}
posizionali, i = [], 0
while i < len(argomenti):
    if argomenti[i] in CON_VALORE:
        i += 2
        continue
    if argomenti[i] == '-' or not argomenti[i].startswith('-'):
        posizionali.append(argomenti[i])
    i += 1
if not posizionali or posizionali[0] == '-':
    sys.stderr.write("Error: Couldn't open file '%s'\n" % (posizionali[0] if posizionali else ''))
    sys.exit(1)
if '-enc' not in argomenti:
    argomenti = ['-enc', 'Latin1'] + argomenti
if programma == 'pdftotext' and '-eol' not in argomenti:
    argomenti = ['-eol', 'dos'] + argomenti
r = subprocess.run([vero] + argomenti, capture_output=True)
uscita = r.stdout
if programma == 'pdfinfo':
    uscita = re.sub(rb' \((?:A\d|letter)\)', b'', uscita).replace(b'\r\n', b'\n').replace(b'\n', b'\r\n')
sys.stdout.buffer.write(uscita)
sys.stderr.buffer.write(r.stderr)
sys.exit(r.returncode)
'''


def finto_xpdf(cartella):
    """{'pdftotext': comando, 'pdfinfo': comando} come quelli di xpdf, sopra i veri che ci sono (None se manca il vero)."""
    os.makedirs(cartella, exist_ok=True)
    script = os.path.join(cartella, 'finto_xpdf.py')
    with open(script, 'w', encoding='utf-8') as f:
        f.write(FINTO_XPDF)
    return {nome: ([sys.executable, script, nome, vero[0]] if vero else None)
            for nome, vero in (('pdftotext', PDFTOTEXT), ('pdfinfo', PDFINFO))}
