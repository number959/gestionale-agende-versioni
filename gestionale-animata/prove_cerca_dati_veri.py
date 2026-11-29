# -*- coding: utf-8 -*-
"""strumenti/cerca_dati_veri.py, il controllo prima di consegnare (prove su Windows del 29/11/2026).

Il difetto: sul PC di Giovanni il pdftotext è quello di xpdf (arriva con Git per Windows), che senza «-enc UTF-8» scrive
in Latin-1. Il testo del PDF della guida fatto come diceva il controllo («pdftotext Guida.pdf» in una cartella) era in
Latin-1, il controllo lo leggeva in UTF-8 buttando via quello che non capiva («Fintinò» diventava «Fintin») e diceva
«Niente di grave trovato» anche con un nome vero dentro. E un PDF lasciato nella cartella non si leggeva affatto.

Qui, con un file vero inventato (il paziente «Fintinò Rosalba», con l'accento, e un telefono che comincia con 000):
- un PDF nella cartella si legge, con il pdftotext vero e con uno come quello di xpdf (prove_pdf.finto_xpdf): il nome
  accentato si trova (gemello: lo stesso PDF senza il paziente dà «Niente di grave trovato»);
- un PDF che non si legge bene (manca pdftotext, PDF rotto, PDF fatto di immagini, un pdftotext che scrive in Latin-1
  anche con -enc UTF-8) è elencato fra i file non controllati, la riga finale dice «CONTROLLO INCOMPLETO» e l'uscita
  è 2, mai «Niente di grave trovato» (gemello: senza quei file, «Niente di grave trovato»);
- un testo in Latin-1 (fatto con pdftotext senza -enc) o in UTF-16 si legge giusto, il primo con un avviso;
- una cartella che non c'è non vuol dire «niente trovato»; il PDF della guida si può dare anche da solo; un file vero
  in PDF si legge, uno di un tipo che il controllo non sa leggere (.xls) lo ferma.

Dalla revisione del 29/11 (otto problemi dei revisori, ognuno con la sua prova che cadeva con il codice di prima):
- un testo quasi tutto UTF-8 con un pezzo in Latin-1: il nome accentato scritto in UTF-8 si trova ancora (prima tutto
  il file si leggeva come Windows-1252, «Fintinò» diventava «FintinÃ²» e il controllo diceva «Niente di grave»);
- le estensioni in maiuscolo (GUIDA.PDF, Note.TXT, AGENDA.CSV, Appunti.MD) si leggono come le minuscole;
- un PDF con una pagina rovinata (pdftotext scrive «Syntax Error», esce con 0 e dà solo le pagine buone): «CONTROLLO
  INCOMPLETO», con il pdftotext vero e con quello come xpdf;
- le lettere che non sono in Latin-1 (ă, ł, anche con il segno staccato) non spezzano più la parola: il cognome si trova;
- un PDF con testo e immagini: il testo si legge e il file è fra quelli «da guardare a occhio», anche nella riga finale;
- i file del progetto di ogni tipo: .tsv, .sh, .yml (testo), un Excel e un database lasciati nella cartella si leggono
  (anche le scritture ancora nel -wal); un file che non è testo e che il controllo non sa leggere (.xls), una cartella
  vuota o con sole immagini: «CONTROLLO INCOMPLETO»; le immagini si contano nella riga finale.

Dalla revisione del 29/11 delle prove su Windows (win-pdf2): una tabella Cognome | Nome in un PDF del progetto, con le
righe fitte, Poppler senza opzioni la scrive colonna per colonna (prima tutti i cognomi, poi tutti i nomi): la coppia non
si formava e il controllo diceva «Niente di grave trovato», con il paziente vero nel PDF. Ora ogni PDF si legge senza
opzioni, con -layout e con -raw (cerca_dati_veri.MODI_PDF): il paziente si trova con le righe fitte e rade, con il
pdftotext vero e con uno come xpdf (gemello: la stessa tabella senza il paziente è pulita); con un pdftotext finto che
scrive la tabella riga per riga in un modo solo, si trova in ognuno dei tre, anche in un file vero in PDF (gemello: con la
tabella colonna per colonna in tutti i modi la coppia non si forma).

    python prove_cerca_dati_veri.py
"""
import base64
import contextlib
import io
import os
import re
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import traceback
import unicodedata
import zlib

from prove_dove import dove

CARTELLA = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(CARTELLA, 'strumenti'))
sys.path.insert(0, CARTELLA)

import cerca_dati_veri as CDV  # noqa: E402
import prove_pdf as PP  # noqa: E402

PROVVISORIA = tempfile.mkdtemp(prefix='prove_cerca_dati_veri_')
esiti = []
VERO = 'Fintinò Rosalba'                                       # inventato, con l'accento
RIGA_VERA = 'Esempio di agenda della guida · paziente: %s, telefono 000 111 2223' % VERO
RIGA_FINTA = 'Esempio di agenda della guida · paziente: Esempietti Gino, telefono 333 123 4567'
SENZA_ENC = r'''# un pdftotext che scrive in Latin-1 anche con -enc UTF-8 (toglie -enc e chiama il vero con -enc Latin1)
import subprocess, sys
vero, a = sys.argv[1], sys.argv[2:]
if '-enc' in a:
    i = a.index('-enc')
    del a[i:i + 2]
sys.exit(subprocess.run([vero, '-enc', 'Latin1'] + a).returncode)
'''


COLONNE = r'''# un pdftotext finto (solo per le prove): scrive sempre la stessa tabella Cognome | Nome, riga per riga nei modi
# scritti in argv[1] («senza», «-layout», «-raw», separati da virgole), colonna per colonna negli altri, come Poppler
# senza opzioni con le righe fitte (prima tutti i cognomi, poi tutti i nomi). Il PDF deve esserci, ma non si legge.
# Con «esce» davanti a un modo («esce-layout») in quel modo esce con 3 e un errore.
import os, sys
riga_per_riga, a = sys.argv[1].split(','), sys.argv[2:]
pdf = [x for x in a if x.lower().endswith('.pdf')]
if not pdf or not os.path.isfile(pdf[0]):
    sys.stderr.write("Error: Couldn't open file\n")
    sys.exit(1)
tabella = [('Cognome', 'Nome'), ('Esempietti', 'Gino'), ('Fintinò', 'Rosalba'), ('Provolo', 'Ugo')]
modo = '-layout' if '-layout' in a else '-raw' if '-raw' in a else 'senza'
if 'esce' + modo in riga_per_riga:
    sys.stderr.write('Error: finto, il modo %s non va\n' % modo)
    sys.exit(3)
if modo in riga_per_riga:
    testo = ''.join('%-14s%s\n' % r for r in tabella)
else:
    testo = '\n'.join(c for c, _ in tabella) + '\n\n' + '\n'.join(n for _, n in tabella) + '\n'
sys.stdout.buffer.write(testo.encode('utf-8'))
'''


def prova(nome, f):
    try:
        esiti.append(('OK', nome, f() or ''))
    except AssertionError as e:
        esiti.append(('ROTTO', nome, '%s · %s' % (dove(e), str(e) or 'asserzione fallita')))
    except Exception:
        esiti.append(('ERRORE', nome, traceback.format_exc().strip().splitlines()[-1]))


# ---------------------------------------------------------------- aiuti
def cartella(nome, file):
    """Una cartella nuova con i file dati ({nome: byte})."""
    c = os.path.join(PROVVISORIA, nome)
    shutil.rmtree(c, ignore_errors=True)
    os.makedirs(c)
    for n, dati in file.items():
        with open(os.path.join(c, n), 'wb') as f:
            f.write(dati)
    return c


def pdf_del_report(righe):
    """Un PDF con i caratteri del report (Inter, dentro il file come sottoinsieme), come quelli che il programma fa."""
    import report_sale as RS
    from reportlab.pdfgen import canvas
    car = RS.caratteri_pdf()
    uscita = io.BytesIO()
    c = canvas.Canvas(uscita)
    c.setFont(car['testo'], 12)
    for k, r in enumerate(righe):
        c.drawString(60, 760 - 20 * k, r)
    c.save()
    return uscita.getvalue()


def pdf_rovinato(pagine, rovina=True):
    """Un PDF di più pagine con i caratteri del report; con rovina, il contenuto dell'ultima pagina è riempito di zeri
    (stessa lunghezza, tenuti i primi e gli ultimi 4 byte): pdftotext scrive «Syntax Error … flate stream», esce con 0 e
    dà il testo solo delle altre pagine."""
    import report_sale as RS
    from reportlab.pdfgen import canvas
    car = RS.caratteri_pdf()
    uscita = io.BytesIO()
    c = canvas.Canvas(uscita, pageCompression=1)
    for righe in pagine:
        c.setFont(car['testo'], 12)
        for k, r in enumerate(righe):
            c.drawString(60, 760 - 20 * k, r)
        c.showPage()
    c.save()
    dati = bytearray(uscita.getvalue())
    if not rovina:
        return bytes(dati)
    ultimo = None
    for m in re.finditer(rb'stream\r?\n(.*?)endstream', bytes(dati), re.S):
        corpo = m.group(1).strip()
        try:
            if corpo.endswith(b'~>'):                              # reportlab: ASCII85 e poi Flate
                corpo = base64.a85decode(corpo[2:-2] if corpo.startswith(b'<~') else corpo[:-2])
            chiaro = zlib.decompress(corpo)
        except (ValueError, zlib.error):
            continue
        if b'BT' in chiaro and b'Tj' in chiaro:
            ultimo = (m.start(1), m.end(1))
    assert ultimo, 'il contenuto delle pagine non si trova nel PDF di reportlab'
    for i in range(ultimo[0] + 4, ultimo[1] - 4):
        dati[i] = 0
    return bytes(dati)


def pdf_con_immagine(righe, immagine=True):
    """Un PDF con il testo dato e (se immagine) un'immagine dentro, come una schermata nella guida."""
    import report_sale as RS
    from PIL import Image, ImageDraw
    from reportlab.lib.utils import ImageReader
    from reportlab.pdfgen import canvas
    uscita = io.BytesIO()
    c = canvas.Canvas(uscita)
    c.setFont(RS.caratteri_pdf()['testo'], 12)
    for k, r in enumerate(righe):
        c.drawString(60, 760 - 20 * k, r)
    if immagine:
        im = Image.new('RGB', (300, 40), 'white')
        ImageDraw.Draw(im).text((5, 12), 'telefono 000 111 2223', fill='black')
        c.drawImage(ImageReader(im), 60, 500, 300, 40)
    c.save()
    return uscita.getvalue()


def database(percorso, righe, wal=False):
    """Un database SQLite con una tabella di pazienti (cognome, nome, telefono). Con wal le righe restano nel -wal: si
    rende la connessione, da chiudere dopo il controllo."""
    con = sqlite3.connect(percorso)
    if wal:
        con.execute('PRAGMA journal_mode=WAL')
        con.execute('PRAGMA wal_autocheckpoint=0')
    con.execute('CREATE TABLE pazienti (cognome TEXT, nome TEXT, telefono TEXT)')
    con.executemany('INSERT INTO pazienti VALUES (?, ?, ?)', righe)
    con.commit()
    if wal:
        return con
    con.close()


def pdf_tabella(righe, passo):
    """Un PDF con una tabella Cognome | Nome (due colonne scritte una cella alla volta, riga per riga), con le righe ogni
    'passo' punti: con 14 (fitte) Poppler senza opzioni la scrive colonna per colonna, con 22 (rade) riga per riga."""
    import report_sale as RS
    from reportlab.pdfgen import canvas
    uscita = io.BytesIO()
    c = canvas.Canvas(uscita)
    c.setFont(RS.caratteri_pdf()['testo'], 10)
    c.drawString(60, 800, 'Esempio della guida')
    for k, (cognome, nome) in enumerate([('Cognome', 'Nome')] + righe):
        c.drawString(60, 770 - passo * k, cognome)
        c.drawString(160, 770 - passo * k, nome)
    c.save()
    return uscita.getvalue()


def pdf_di_immagini():
    """Un PDF senza testo: solo un rettangolo disegnato (come una pagina scansionata)."""
    from reportlab.pdfgen import canvas
    uscita = io.BytesIO()
    c = canvas.Canvas(uscita)
    c.rect(100, 500, 300, 200, fill=1)
    c.save()
    return uscita.getvalue()


VERI = None


def file_veri():
    global VERI
    if VERI is None:
        VERI = os.path.join(cartella('veri', {'agenda.csv': ('Ora;Paziente;Telefono\r\n09:00;%s;0001112223\r\n' % VERO)
                                              .encode('cp1252')}), 'agenda.csv')
    return VERI


def controlla(cartelle, lettore='vero', veri=None):
    """(uscita, testo) di cerca_dati_veri sulle cartelle, con il pdftotext dato ('vero', 'xpdf', None o un comando)."""
    if lettore == 'vero':
        comando = PP.PDFTOTEXT
    elif lettore == 'xpdf':
        comando = PP.finto_xpdf(os.path.join(PROVVISORIA, 'finto'))['pdftotext']
    else:
        comando = lettore
    prima, CDV.PDFTOTEXT = CDV.PDFTOTEXT, comando
    argomenti = list(veri or [file_veri()])
    for c in cartelle:
        argomenti += ['--cartella', c]
    scritto = io.StringIO()
    try:
        with contextlib.redirect_stdout(scritto):
            uscita = CDV.main(argomenti)
    finally:
        CDV.PDFTOTEXT = prima
    return uscita, scritto.getvalue()


def trovato(uscita, testo, dove_):
    assert uscita == 1, (uscita, testo)
    assert '%s  ->  %s' % (VERO, dove_) in testo and 'DA SISTEMARE' in testo, testo
    assert 'Niente di grave trovato' not in testo and 'FILE NON LETTI' not in testo, testo


def pulito(uscita, testo):
    assert uscita == 0 and testo.rstrip().endswith('Niente di grave trovato.'), (uscita, testo)
    assert 'FILE NON LETTI' not in testo, testo


def incompleto(uscita, testo, perche):
    assert uscita == 2, (uscita, testo)
    assert 'FILE NON LETTI BENE' in testo and perche in testo and 'CONTROLLO INCOMPLETO' in testo, testo
    assert 'Niente di grave trovato' not in testo, testo


def lettori():
    """I pdftotext da provare: quello vero e uno come quello di xpdf sopra il vero (se c'è un pdftotext)."""
    return ['vero', 'xpdf'] if PP.PDFTOTEXT else []


# ---------------------------------------------------------------- le prove
def c_pdf_nella_cartella():
    """Un PDF nella cartella si legge (sempre -enc UTF-8) e il nome accentato del file vero si trova, con il pdftotext
    vero e con uno come quello di xpdf. Gemello: lo stesso PDF senza il paziente dà «Niente di grave trovato». Prima i
    PDF non si leggevano: «Niente di grave trovato» anche con il paziente dentro."""
    if not PP.PDFTOTEXT:
        return 'saltata: manca pdftotext'
    con = cartella('con-pdf', {'Guida.pdf': pdf_del_report(['Guida del programma', RIGA_VERA])})
    senza = cartella('senza-pdf', {'Guida.pdf': pdf_del_report(['Guida del programma', RIGA_FINTA])})
    for lettore in lettori():
        uscita, testo = controlla([con], lettore)
        trovato(uscita, testo, 'Guida.pdf')
        assert '(1 PDF,' in testo, (lettore, testo)
        uscita, testo = controlla([senza], lettore)
        pulito(uscita, testo)
        assert '(1 PDF,' in testo, (lettore, testo)
    return 'con %s: trovato «%s» nel PDF; gemello: senza il paziente niente' % (' e '.join(lettori()), VERO)


def c_pdf_non_letti():
    """Un PDF che non si legge bene non diventa «niente trovato»: manca pdftotext, PDF rotto, PDF di sole immagini, un
    pdftotext che scrive in Latin-1 anche con -enc UTF-8. Ognuno: elencato, «CONTROLLO INCOMPLETO», uscita 2. Gemello:
    la stessa cartella senza i file che non si leggono dà «Niente di grave trovato»."""
    buono = pdf_del_report(['Guida del programma', RIGA_FINTA])
    uscita, testo = controlla([cartella('manca', {'Guida.pdf': buono})], None)
    incompleto(uscita, testo, 'Guida.pdf: manca pdftotext')
    if not PP.PDFTOTEXT:
        return 'senza pdftotext: solo «manca pdftotext» (saltati: PDF rotto, di immagini, in Latin-1)'
    casi = {'rotto.pdf': (b'%PDF-1.4 questo non e un PDF', 'pdftotext esce con'),
            'immagini.pdf': (pdf_di_immagini(), 'nessuna parola')}
    for nome, (dati, perche) in casi.items():
        for lettore in lettori():
            uscita, testo = controlla([cartella('non-letti', {'Guida.pdf': buono, nome: dati})], lettore)
            incompleto(uscita, testo, '%s: %s' % (nome, perche))
    script = os.path.join(PROVVISORIA, 'senza_enc.py')
    with open(script, 'w', encoding='utf-8') as f:
        f.write(SENZA_ENC)
    latino = [sys.executable, script, PP.PDFTOTEXT[0]]
    c = cartella('latino', {'Guida.pdf': pdf_del_report(['Guida del programma', RIGA_VERA])})
    uscita, testo = controlla([c], latino)
    incompleto(uscita, testo, "Guida.pdf: il testo di pdftotext non e' UTF-8")
    trovato(*controlla([c], 'vero'), dove_='Guida.pdf')                       # gemello: con quello vero si trova
    pulito(*controlla([cartella('solo-buono', {'Guida.pdf': buono})], 'vero'))
    return 'manca pdftotext, PDF rotto, di sole immagini, testo non UTF-8: tutti «CONTROLLO INCOMPLETO»; gemelli: ' \
        'il PDF buono da solo «Niente di grave», il PDF con il paziente letto bene lo trova'


def c_testi_non_utf8():
    """Un testo in Latin-1 (fatto con pdftotext senza -enc UTF-8, come diceva il controllo prima) si legge come
    Windows-1252, con un avviso, e il nome accentato si trova; uno in UTF-16 con il segno iniziale (Blocco note,
    PowerShell) si legge. Gemello: lo stesso testo in UTF-8 lo trova senza avviso. Prima, letto in UTF-8 buttando via
    quello che non si capiva, «Fintinò» diventava «Fintin»: «Niente di grave trovato»."""
    for codifica, avviso in (('latin-1', True), ('utf-16', False), ('utf-8', False)):
        uscita, testo = controlla([cartella('testo-' + codifica, {'Guida.txt': (RIGA_VERA + '\r\n').encode(codifica)})])
        trovato(uscita, testo, 'Guida.txt')
        assert ("Guida.txt: non e' tutto UTF-8" in testo) == avviso, (codifica, testo)
    return 'Latin-1 (con avviso), UTF-16 e UTF-8: «%s» trovato' % VERO


def c_cartelle_e_file_veri():
    """Una cartella che non c'è: «CONTROLLO INCOMPLETO» (prima: niente da guardare, «Niente di grave trovato»). Il PDF
    della guida dato da solo con --cartella si legge. Un file vero in PDF si legge (gemello: il suo paziente si trova
    nel progetto); uno .xls (che il controllo non sa leggere) è un file non letto, mai saltato in silenzio."""
    uscita, testo = controlla([os.path.join(PROVVISORIA, 'non-ce')])
    incompleto(uscita, testo, "la cartella non c'e'")
    progetto = cartella('progetto', {'note.md': ('Appunti: %s\n' % VERO).encode('utf-8')})
    uscita, testo = controlla([progetto], veri=[os.path.join(cartella('veri-xls', {'agenda.xls': b'\xd0\xcf\x11\xe0'}),
                                                             'agenda.xls')])
    incompleto(uscita, testo, 'non so leggere questo tipo di file')
    if not PP.PDFTOTEXT:
        return 'senza pdftotext: cartella che non c\'è e .xls (saltati: il PDF da solo e il file vero in PDF)'
    guida = os.path.join(cartella('guida', {'Guida.pdf': pdf_del_report([RIGA_VERA])}), 'Guida.pdf')
    for lettore in lettori():
        uscita, testo = controlla([guida], lettore)
        trovato(uscita, testo, guida)
        vero_pdf = os.path.join(cartella('vero-pdf', {'agenda.pdf': pdf_del_report(['Agenda', '09:00 ' + VERO])}),
                                'agenda.pdf')
        uscita, testo = controlla([progetto], lettore, veri=[vero_pdf])
        trovato(uscita, testo, 'note.md')
    return 'cartella che non c\'è e .xls: incompleto; il PDF da solo e il file vero in PDF letti (%s)' % ' e '.join(lettori())


# ---------------------------------------------------------------- revisione del 29/11
def r_testo_misto():
    """Un testo quasi tutto UTF-8 con un pezzo in Latin-1 (una riga incollata da un testo fatto con xpdf): il nome
    accentato scritto in UTF-8 si trova ancora, e il pezzo in Latin-1 si legge giusto («Città»); c'è l'avviso e la riga
    finale lo conta. Gemello: tutto in UTF-8, trovato senza avviso. Prima (9353d34) il file si leggeva tutto come
    Windows-1252: «Fintinò» diventava «FintinÃ²» e il controllo diceva «Niente di grave trovato»."""
    misto = ('Appunti: %s alle nove.\n' % VERO).encode('utf-8') + 'Incollato da un altro file: Città\n'.encode('latin-1')
    uscita, testo = controlla([cartella('misto', {'note.txt': misto})])
    trovato(uscita, testo, 'note.txt')
    assert "note.txt: non e' tutto UTF-8" in testo and 'da guardare a occhio: 1 file con un avviso' in testo, testo
    letto, avviso, _ = CDV.testo_file(os.path.join(PROVVISORIA, 'misto', 'note.txt'))
    assert VERO in letto and 'Città' in letto and avviso, letto
    uscita, testo = controlla([cartella('tutto-utf8', {'note.txt': misto.replace(b'Citt\xe0', 'Città'.encode('utf-8'))})])
    trovato(uscita, testo, 'note.txt')
    assert 'avviso' not in testo, testo
    return 'UTF-8 con una riga in Latin-1: «%s» trovato, «Città» letto giusto, con l\'avviso' % VERO


def r_estensioni_maiuscole():
    """Le estensioni in maiuscolo (normali su Windows: scanner, alcuni programmi; Esplora risorse non le mostra) si
    leggono come le minuscole: Note.TXT, AGENDA.CSV, Appunti.MD e (con pdftotext) GUIDA.PDF. Gemello: gli stessi file con
    l'estensione minuscola. Prima si saltavano in silenzio: «0 PDF del progetto letti. Niente di grave trovato.»"""
    riga = (RIGA_VERA + '\n').encode('utf-8')
    file = {'Note.TXT': riga, 'AGENDA.CSV': riga, 'Appunti.MD': riga}
    if PP.PDFTOTEXT:
        file['GUIDA.PDF'] = pdf_del_report([RIGA_VERA])
    for nome, dati in file.items():
        for n in (nome, nome.lower()):
            uscita, testo = controlla([cartella('maiuscole', {n: dati})], 'vero' if PP.PDFTOTEXT else None)
            trovato(uscita, testo, n)
            assert '1 file del progetto letti' in testo, (n, testo)
    return '%s trovati come le minuscole%s' % (', '.join(file), '' if PP.PDFTOTEXT else ' (saltato: GUIDA.PDF, manca pdftotext)')


def r_pdf_con_una_pagina_rovinata():
    """Un PDF con l'ultima pagina rovinata: pdftotext scrive «Syntax Error … flate stream», esce con 0 e dà solo le pagine
    buone. È un PDF non letto bene: «CONTROLLO INCOMPLETO», uscita 2, con il pdftotext vero e con quello come xpdf.
    Gemello: lo stesso PDF non rovinato trova il paziente. Prima il PDF contava fra i letti: «Niente di grave trovato»."""
    if not PP.PDFTOTEXT:
        return 'saltata: manca pdftotext'
    pagine = [['Guida del programma, pagina uno'], [RIGA_VERA]]
    rovinato = os.path.join(cartella('rovinato', {'guida.pdf': pdf_rovinato(pagine)}), 'guida.pdf')
    r = subprocess.run(PP.PDFTOTEXT + ['-enc', 'UTF-8', rovinato, '-'], capture_output=True, timeout=120)
    if PP.e_poppler(PP.PDFTOTEXT):              # con Poppler è proprio il caso di prima: uscita 0 e solo la pagina buona
        assert r.returncode == 0 and b'pagina uno' in r.stdout and b'Fintin' not in r.stdout and b'Error' in r.stderr, (
            'il PDF rovinato non è quello di una pagina persa in silenzio', r.returncode, r.stdout[:200], r.stderr[:200])
    # con Poppler l'errore scritto e l'uscita 0; con un altro pdftotext (xpdf su Windows) anche un'uscita che non è 0
    perche = 'guida.pdf: pdftotext ha trovato' if PP.e_poppler(PP.PDFTOTEXT) else 'guida.pdf: pdftotext'
    for lettore in lettori():
        incompleto(*controlla([os.path.dirname(rovinato)], lettore), perche=perche)
        trovato(*controlla([cartella('non-rovinato', {'guida.pdf': pdf_rovinato(pagine, rovina=False)})], lettore),
                dove_='guida.pdf')
    return 'pagina rovinata%s: incompleto con %s; gemello: non rovinato trovato' % (
        ' (con Poppler uscita 0 e «Syntax Error»)' if PP.e_poppler(PP.PDFTOTEXT) else '', ' e '.join(lettori()))


ALTRI = ['Fintinăscu Rosalba', 'Provołi Gina']                  # inventati, con lettere che non sono in Latin-1


def r_lettere_fuori_dal_latin1():
    """Le lettere che non sono in Latin-1 (ă ș ł č ő: cognomi romeni, polacchi…) non spezzano la parola: «Fintinăscu
    Rosalba» e «Provołi Gina» del file vero si trovano nel progetto, anche scritti con il segno staccato (a + ˘). Prima
    «Fintinăscu» diventava «Fintin» e «scu» (minuscola): la coppia non si formava, «Niente di grave trovato». Gemello:
    lo stesso progetto senza quei nomi è pulito."""
    veri = os.path.join(cartella('veri-latin2', {'agenda.csv': ('Ora;Paziente\n09:00;%s\n10:00;%s\n' % tuple(ALTRI))
                                                 .encode('utf-8')}), 'agenda.csv')
    for nome in ALTRI:
        for forma in ('NFC', 'NFD'):
            note = unicodedata.normalize(forma, 'Appunti della prova: %s alle nove.\n' % nome).encode('utf-8')
            uscita, testo = controlla([cartella('latin2', {'note.md': note})], veri=[veri])
            assert uscita == 1 and 'DA SISTEMARE' in testo and '  ->  note.md' in testo, (nome, forma, testo)
            assert unicodedata.normalize('NFC', testo).count('%s  ->  note.md' % nome) == 1, (nome, forma, testo)
    pulito(*controlla([cartella('latin2-pulito', {'note.md': b'Appunti della prova: Esempietti Gino.\n'})], veri=[veri]))
    return '%s trovati, scritti interi e con il segno staccato' % ' e '.join(ALTRI)


def r_pdf_con_immagini():
    """Un PDF con testo e un'immagine (la guida con le schermate, una scansione con una riga scritta): il testo si legge,
    e il PDF è fra i «File letti con un avviso» (le immagini si guardano a occhio), anche nella riga finale, con
    pdftotext vero e come xpdf. Gemello: lo stesso PDF senza immagine non ha avvisi. Prima: nessun avviso, «Niente di
    grave trovato» con un telefono vero nell'immagine."""
    if not PP.PDFTOTEXT:
        return 'saltata: manca pdftotext'
    for lettore in lettori():
        uscita, testo = controlla([cartella('con-immagine', {'guida.pdf': pdf_con_immagine([RIGA_FINTA])})], lettore)
        pulito(uscita, testo)
        assert 'guida.pdf: ha 1 immagini' in testo and 'da guardare a occhio: 1 file con un avviso' in testo, testo
        uscita, testo = controlla([cartella('senza-immagine', {'guida.pdf': pdf_con_immagine([RIGA_FINTA], False)})],
                                  lettore)
        pulito(uscita, testo)
        assert 'avviso' not in testo and '1 PDF' in testo, testo
    return 'il PDF con un\'immagine da guardare a occhio (%s); gemello: senza immagine nessun avviso' % ' e '.join(lettori())


def r_ogni_tipo_di_file():
    """I file del progetto si guardano tutti, non solo quelli con le estensioni di un elenco: .tsv, .sh, .yml e un file
    senza estensione (testo), una copia dell'Excel vero (.xlsx) e un database (SQLite, anche con le ultime scritture
    nel -wal) lasciati nella cartella: il paziente si trova. Un file che non è testo e che il controllo non sa leggere
    (.xls), una cartella vuota, una con sole immagini: «CONTROLLO INCOMPLETO». Gemelli: una cartella con un'immagine e un
    testo pulito è pulita, con l'immagine contata nella riga finale; i database senza il paziente sono puliti. Prima
    tutto questo dava «Niente di grave trovato»."""
    import openpyxl
    riga = ('09:00\t%s\t0001112223\n' % VERO).encode('utf-8')
    for nome in ('aree.tsv', 'prepara.sh', 'prove.yml', 'LEGGIMI'):
        trovato(*controlla([cartella('tipi', {nome: riga})]), dove_=nome)
    libro = openpyxl.Workbook()
    libro.active.append(['Ora', 'Paziente', 'Telefono'])
    libro.active.append(['09:00', VERO, '0001112223'])
    dati = io.BytesIO()
    libro.save(dati)
    trovato(*controlla([cartella('excel', {'agenda_copiata.xlsx': dati.getvalue()})]), dove_='agenda_copiata.xlsx')
    cognome, nome = VERO.split()
    for wal in (False, True):
        c = cartella('database-%s' % wal, {})
        con = database(os.path.join(c, 'agende.db'), [(cognome, nome, '0001112223')], wal=wal)
        try:
            if wal:
                assert os.path.getsize(os.path.join(c, 'agende.db-wal')) > 0, 'le righe non sono nel -wal'
            uscita, testo = controlla([c])
        finally:
            if con:
                con.close()
        trovato(uscita, testo, 'agende.db')
        assert '1 database' in testo, testo
        c = cartella('database-pulito-%s' % wal, {})
        database(os.path.join(c, 'prove.db'), [('Esempietti', 'Gino', '3331234567')])
        pulito(*controlla([c]))
    incompleto(*controlla([cartella('xls', {'agenda.xls': b'\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1' + b'\x00' * 600,
                                            'note.md': b'niente\n'})]),
               perche="agenda.xls: non e' un file di testo")
    incompleto(*controlla([cartella('vuota', {})]), perche="la cartella e' vuota")
    png = base64.b64decode('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg==')
    incompleto(*controlla([cartella('solo-immagini', {'schermata.png': png})]), perche='solo immagini')
    uscita, testo = controlla([cartella('immagine-e-testo', {'schermata.PNG': png, 'note.md': b'niente\n'})])
    pulito(uscita, testo)
    assert 'Non letti perche\' non sono testo: 1 .png' in testo and '1 immagini e video' in testo, testo
    return '.tsv, .sh, .yml, senza estensione, .xlsx e database (anche nel -wal) letti; .xls, cartella vuota o di sole ' \
        'immagini: incompleto; gemelli puliti'


# ---------------------------------------------------------------- revisione del 29/11 delle prove su Windows (win-pdf2)
TABELLA = [('Esempietti', 'Gino'), ('Fintinò', 'Rosalba'), ('Provolo', 'Ugo'), ('Testabianca', 'Carla')] * 6
TABELLA_FINTA = [x if x[0] != 'Fintinò' else ('Fittizi', 'Lia') for x in TABELLA]


def w_tabella_nel_pdf():
    """Una tabella Cognome | Nome in un PDF del progetto, con il paziente del file vero in una riga: si trova (coppia di
    nomi, «DA SISTEMARE») con le righe fitte (14 punti, che Poppler senza opzioni scrive colonna per colonna) e rade (22),
    con il pdftotext vero e con uno come xpdf. Gemello: la stessa tabella senza il paziente è pulita. Prima (un modo solo,
    senza opzioni) con le righe fitte: «Niente di grave trovato», e il cognome e il nome solo fra le parole da guardare.
    La riga dice anche se con quel pdftotext il modo solo di prima l'avrebbe trovata (su Windows: cosa fa xpdf)."""
    if not PP.PDFTOTEXT:
        return 'saltata: manca pdftotext'
    prima, note = CDV.MODI_PDF, []
    for passo, quali in ((14, 'fitte'), (22, 'rade')):
        con = cartella('tabella-%d' % passo, {'guida.pdf': pdf_tabella(TABELLA, passo)})
        senza = cartella('tabella-finta-%d' % passo, {'guida.pdf': pdf_tabella(TABELLA_FINTA, passo)})
        for lettore in lettori():
            trovato(*controlla([con], lettore), dove_='guida.pdf')
            pulito(*controlla([senza], lettore))
            CDV.MODI_PDF = ((),)                     # il modo solo di prima: solo per dirlo nella riga
            try:
                uscita, _ = controlla([con], lettore)
            finally:
                CDV.MODI_PDF = prima
            note.append('%s %s: %s' % (quali, lettore, 'si trovava' if uscita == 1 else 'NON si trovava'))
    return 'righe fitte e rade, con %s: trovato; gemello: senza il paziente pulito (con il modo solo di prima, senza ' \
        'opzioni: %s)' % (' e '.join(lettori()), ', '.join(note))


def w_tabella_in_ogni_modo():
    """Con un pdftotext finto (COLONNE) che scrive la tabella riga per riga in un modo solo e colonna per colonna negli
    altri, il paziente si trova in ognuno dei tre modi (senza opzioni, -layout, -raw), in un PDF del progetto e in un file
    vero in PDF. Gemello: con la tabella colonna per colonna in tutti i modi la coppia non si forma (pulito, con il
    cognome e il nome fra le parole da guardare): la coppia viene solo da cognome e nome vicini. Un pdftotext che non va
    in uno solo dei modi (-layout o -raw) fa il PDF non letto bene: «CONTROLLO INCOMPLETO», mai un modo saltato in
    silenzio."""
    script = os.path.join(PROVVISORIA, 'colonne.py')
    with open(script, 'w', encoding='utf-8') as f:
        f.write(COLONNE)
    progetto = cartella('colonne', {'guida.pdf': b'%PDF-1.4 finto: lo legge solo il pdftotext finto\n'})
    vero_pdf = os.path.join(cartella('colonne-vero', {'agenda.pdf': b'%PDF-1.4 finto\n'}), 'agenda.pdf')
    note = cartella('colonne-note', {'note.md': ('Appunti: %s\n' % VERO).encode('utf-8')})
    for modo in ('senza', '-layout', '-raw'):
        finto = [sys.executable, script, modo]
        trovato(*controlla([progetto], finto), dove_='guida.pdf')
        trovato(*controlla([note], finto, veri=[vero_pdf]), dove_='note.md')
    finto = [sys.executable, script, 'nessuno']
    cognome, nome = (CDV.norma(x) for x in VERO.split())     # mai scritti in minuscolo qui: il controllo vero, sul
    for uscita, testo in (controlla([progetto], finto), controlla([note], finto, veri=[vero_pdf])):   # progetto, li
        pulito(uscita, testo)                                 # prenderebbe per parole normali
        assert '  %s ' % cognome in testo and '  %s ' % nome in testo, testo
    for modo in ('-layout', '-raw'):
        incompleto(*controlla([progetto], [sys.executable, script, 'senza,esce' + modo]),
                   perche='guida.pdf: pdftotext %s esce con 3: Error: finto, il modo %s non va' % (modo, modo))
    return 'riga per riga solo senza opzioni, solo con -layout, solo con -raw: trovato nel progetto e dal file vero in ' \
        'PDF; gemello: colonna per colonna in tutti i modi, pulito; un modo che non va: incompleto'


prova('un PDF nella cartella si legge e il nome accentato si trova, anche con un pdftotext come xpdf (gemello: senza '
      'il paziente niente)', c_pdf_nella_cartella)
prova('un PDF che non si legge bene: «CONTROLLO INCOMPLETO», mai «Niente di grave» (gemello: senza di lui sì)',
      c_pdf_non_letti)
prova('testi in Latin-1 e UTF-16 letti giusti, il primo con un avviso (gemello: in UTF-8 senza avviso)', c_testi_non_utf8)
prova('cartella che non c\'è, il PDF della guida da solo, file veri in PDF e di tipi che non si leggono',
      c_cartelle_e_file_veri)
prova('revisione del 29/11: un testo UTF-8 con un pezzo in Latin-1, il nome si trova (gemello: tutto UTF-8)',
      r_testo_misto)
prova('revisione del 29/11: estensioni in maiuscolo (GUIDA.PDF, Note.TXT…) lette (gemello: le minuscole)',
      r_estensioni_maiuscole)
prova('revisione del 29/11: un PDF con una pagina rovinata, «CONTROLLO INCOMPLETO» (gemello: non rovinato, trovato)',
      r_pdf_con_una_pagina_rovinata)
prova('revisione del 29/11: le lettere che non sono in Latin-1 non spezzano il cognome (gemello: senza, pulito)',
      r_lettere_fuori_dal_latin1)
prova('revisione del 29/11: un PDF con immagini, da guardare a occhio (gemello: senza immagini nessun avviso)',
      r_pdf_con_immagini)
prova('revisione del 29/11: ogni tipo di file del progetto, Excel e database compresi; cartelle vuote o di sole immagini',
      r_ogni_tipo_di_file)
prova('prove su Windows del 29/11: una tabella Cognome | Nome in un PDF, righe fitte e rade (gemello: senza il paziente '
      'pulito)', w_tabella_nel_pdf)
prova('prove su Windows del 29/11: la tabella riga per riga in un modo solo si trova in ognuno dei tre (gemello: colonna '
      'per colonna in tutti, pulito)', w_tabella_in_ogni_modo)

shutil.rmtree(PROVVISORIA, ignore_errors=True)
for esito, nome, dettaglio in esiti:
    print('%-6s %s %s' % (esito, nome, dettaglio))
rotte = [e for e in esiti if e[0] != 'OK']
saltate = [e for e in esiti if e[0] == 'OK' and 'saltat' in str(e[2])]
if saltate:
    print('%d prove saltate, in tutto o in parte, su questo PC: il perché è nella loro riga' % len(saltate))
print('%d prove totali, %d superate, %d da sistemare' % (len(esiti), len(esiti) - len(rotte), len(rotte)))
sys.exit(1 if rotte else 0)
