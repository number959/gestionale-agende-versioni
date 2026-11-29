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

    python prove_cerca_dati_veri.py
"""
import contextlib
import io
import os
import shutil
import sys
import tempfile
import traceback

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
        assert '1 PDF del progetto letti' in testo, (lettore, testo)
        uscita, testo = controlla([senza], lettore)
        pulito(uscita, testo)
        assert '1 PDF del progetto letti' in testo, (lettore, testo)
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
        assert ("Guida.txt: non e' UTF-8" in testo) == avviso, (codifica, testo)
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


prova('un PDF nella cartella si legge e il nome accentato si trova, anche con un pdftotext come xpdf (gemello: senza '
      'il paziente niente)', c_pdf_nella_cartella)
prova('un PDF che non si legge bene: «CONTROLLO INCOMPLETO», mai «Niente di grave» (gemello: senza di lui sì)',
      c_pdf_non_letti)
prova('testi in Latin-1 e UTF-16 letti giusti, il primo con un avviso (gemello: in UTF-8 senza avviso)', c_testi_non_utf8)
prova('cartella che non c\'è, il PDF della guida da solo, file veri in PDF e di tipi che non si leggono',
      c_cartelle_e_file_veri)

shutil.rmtree(PROVVISORIA, ignore_errors=True)
for esito, nome, dettaglio in esiti:
    print('%-6s %s %s' % (esito, nome, dettaglio))
rotte = [e for e in esiti if e[0] != 'OK']
saltate = [e for e in esiti if e[0] == 'OK' and 'saltat' in str(e[2])]
if saltate:
    print('%d prove saltate, in tutto o in parte, su questo PC: il perché è nella loro riga' % len(saltate))
print('%d prove totali, %d superate, %d da sistemare' % (len(esiti), len(esiti) - len(rotte), len(rotte)))
sys.exit(1 if rotte else 0)
