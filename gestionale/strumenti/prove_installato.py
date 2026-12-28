# -*- coding: utf-8 -*-
"""Prove sul programma INSTALLATO (l'eseguibile vero, per esempio nel Windows
finto di strumenti/wine), che risponde su http://127.0.0.1:5000. Non scrive
niente nel programma.

    python strumenti/prove_installato.py [versione attesa] [normale|animata]

Senza argomenti: la versione di comune.py e la variante di questa cartella.
Controlla: versione in Aiuto e nelle Novità, ogni guida con il suo video
servito come video/webm (anche a pezzi, Range), pagina Aggiornamenti con la
sua variante e l'indirizzo degli aggiornamenti, stato.json, i tipi dei file
statici, il codice fiscale (controllo, calcolo e luoghi: il file dei luoghi
deve essere dentro l'eseguibile), la pagina Controllo dei codici fiscali, i turni
del personale (pagine, i dieci tipi di turno di partenza, Excel, turni.js, icone e
loro licenze), la registrazione del numero WhatsApp, Dove si fa (pagine, dove.js, il
menu, la ricerca rapida con le prestazioni) e la pagina dell'email della 1.9.1 (tipo di
casella, gestionale.js, la guida vecchia che porta a quella nuova), le fasce dei turni della 1.10
(giorno, settimana e mese con il database aggiornato, la durata delle fasce nel modulo del turno,
lo stile, la guida), l'autoriparazione della 1.11 (/salute, la pagina Controllo del programma con i
quattro lavori in sottofondo attivi; con CARTELLA_DATI anche gestionale.pid e il diario), dalla 1.12.8 la pianificazione mensile delle sale
operatorie (Excel, modello e PDF: reportlab e i caratteri di dati/caratteri dentro l'eseguibile; dalla 1.12.9 anche del
giorno e della settimana), e dalla 1.12.10 la pagina «Aree e accessi» e il Modo schermo dietro un portiere, dopo i quali le
pagine di sempre devono rispondere (nell'eseguibile app.py gira come «__main__»: revisione del 22/11), e dalla 1.12.11 il
cruscotto online: la pagina con i suoi file, i tre pacchetti di numeri, e «Spento» in Configura. L'invio delle
email sul programma installato si prova con strumenti/prova_email_installato.py."""
import json
from datetime import date
import os
import re
import sys
import urllib.error
import urllib.request
from html import unescape

QUI = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, QUI)
import comune  # noqa: E402
import guida  # noqa: E402
import aggiornamenti  # noqa: E402

B = os.environ.get('INDIRIZZO', 'http://127.0.0.1:5000')
ATTESA = sys.argv[1] if len(sys.argv) > 1 else comune.VERSIONE
VARIANTE = sys.argv[2] if len(sys.argv) > 2 else aggiornamenti.VARIANTE
esiti = []


def controlla(nome, ok, dettaglio=''):
    esiti.append((bool(ok), nome, dettaglio))


def get(p, intestazioni=None):
    req = urllib.request.Request(B + p, headers=intestazioni or {})
    try:
        r = urllib.request.urlopen(req, timeout=90)
        return r.status, r.read(), r.headers
    except urllib.error.HTTPError as e:
        return e.code, e.read(), e.headers


def testo(b):
    return ' '.join(unescape(re.sub(r'<[^>]+>', ' ', b.decode('utf-8', 'replace'))).split())


s, b, _ = get('/aiuto')
controlla('Aiuto: versione %s' % ATTESA, 'Gestionale Agende, versione %s' % ATTESA in testo(b), testo(b)[-200:])
n_video = b.decode().count('class="con-video"')
controlla('Aiuto: ogni guida ha il suo video (%d)' % len(guida.ARTICOLI), n_video == len(guida.ARTICOLI), n_video)
s, b, _ = get('/aiuto/novita')
controlla('Novità della versione installata', s == 200 and 'Novità della versione %s' % ATTESA in testo(b), testo(b)[:300])
s, b, _ = get('/aggiornamenti')
t = testo(b)
controlla('Aggiornamenti: versione e variante', 'Versione installata: %s' % ATTESA in t and
          ('(con animazioni)' in t) == (VARIANTE == 'animata') and aggiornamenti.MANIFESTO in t, t[:300])
campo = re.search(r'id="indirizzo-aggiornamenti"[^>]*value="([^"]*)"', b.decode())
predefinito = aggiornamenti.INDIRIZZO_PREDEFINITO
controlla('Aggiornamenti: indirizzo predefinito in uso, oppure «Rimetti l\'indirizzo predefinito»',
          (campo and unescape(campo.group(1)) == predefinito and 'È l\'indirizzo predefinito' in t) or
          (not predefinito) or 'rimetti-predefinito' in b.decode(), campo.group(1) if campo else None)
controlla('Aggiornamenti: l\'elenco Mozilla dei certificati (certifi) è dentro l\'eseguibile',
          'l\'elenco Mozilla del 20' in t, re.findall(r'si fida sono[^.]*', t)[:1])
# il collegamento alla pagina delle versioni c'e' quando l'indirizzo e' un sito (non una cartella di prova)
controlla('Aggiornamenti: il collegamento alla pagina delle versioni per il Setup a mano',
          (not predefinito) or 'rimetti-predefinito' in b.decode() or 'href="%s/releases/latest"' % predefinito in b.decode(),
          re.findall(r'href="https://github[^"]*"', b.decode())[:3])
s, b, _ = get('/aggiornamenti/stato.json')
d = json.loads(b)
controlla('stato.json', s == 200 and d['versione'] == ATTESA, d)
s, b, _ = get('/riepilogo-live?struttura=1')
controlla('Riepilogo live (1.12): la pagina', s == 200 and 'id="riepilogo-live"' in b.decode('utf-8', 'replace'), s)
s, b, _ = get('/riepilogo-live.json?struttura=1')
d = json.loads(b) if s == 200 else {}
controlla('Riepilogo live (1.12): il JSON con stanze e numeri di oggi', s == 200 and 'stanze' in d and 'oggi' in d, (s, list(d)[:6]))
s, b, _ = get('/ambulatori/riepilogo?struttura=1&periodo=mese')
controlla('Riepilogo del periodo (1.12.2): la pagina', s == 200 and ('Le stanze' in testo(b) or 'La stanza' in testo(b)) and 'class="frase-live' in b.decode('utf-8', 'replace'), s)
s, b, h = get('/ambulatori/riepilogo.xlsx?struttura=1&periodo=mese')
controlla('Riepilogo del periodo (1.12.2): l\'Excel', s == 200 and b[:2] == b'PK' and 'spreadsheet' in h.get('Content-Type', ''), (s, h.get('Content-Type')))
s, b, _ = get('/ambulatori/riepilogo?struttura=1&periodo=mese&parte=sala')
controlla('Riepilogo del periodo della sala (1.12.6): la pagina',
          s == 200 and ('Le sale' in testo(b) or 'La sala' in testo(b)) and 'I chirurghi' in testo(b), s)  # una sola sala: al singolare
s, b, _ = get('/riepilogo-live/statistiche?struttura=1&periodo=settimana&schermo=1')
pagina_st = b.decode('utf-8', 'replace')
controlla('Riepilogo del periodo nella dashboard (1.12.6): la pagina senza menu e senza Excel',
          s == 200 and 'class="frase-live' in pagina_st and not re.search(r'<nav class="menu[ "]', pagina_st) and 'riepilogo.xlsx' not in pagina_st
          and '<h1 class="giorno">Riepilogo del periodo' in pagina_st, s)
# gemello: lo stesso indirizzo senza ?schermo=1 ha il menu e il collegamento all'Excel (solo lettura)
s, b, _ = get('/riepilogo-live/statistiche?struttura=1&periodo=settimana')
pagina_st = b.decode('utf-8', 'replace')
controlla('Riepilogo del periodo nella dashboard (gemello): senza il modo schermo il menu e l\'Excel ci sono',
          s == 200 and re.search(r'<nav class="menu[ "]', pagina_st) is not None and 'riepilogo.xlsx' in pagina_st,
          (s, re.search(r'<nav class="menu[ "]', pagina_st) is not None, 'riepilogo.xlsx' in pagina_st))
s, b, _ = get('/cassa/tariffari')
controlla('Tariffari dei medici (1.12.6): la pagina con il controllo dei medici e «Carica tariffario»',
          s == 200 and 'Controllo dei medici' in testo(b) and 'Carica tariffario' in testo(b), s)
s, b, _ = get('/aggiornamenti')
controlla('Aggiornamenti (1.12.6): il controllo automatico risulta acceso', s == 200 and
          'Controllo automatico degli aggiornamenti: acceso' in testo(b), s)
s, b, _ = get('/oggi')
# il gemello qui non si può (il popup vuole un aggiornamento pronto, e qui non si scrive niente): c'è in prove_16.py,
# a_popup(), con lo stesso pezzo cercato nell'HTML della stessa /oggi ('data-popup="aggiornamento"' in t)
controlla('Aggiornamenti (1.12.6): senza una versione nuova pronta nessun popup', s == 200 and
          'data-popup="aggiornamento"' not in b.decode('utf-8', 'replace'), s)
t = b.decode('utf-8', 'replace')
posti = [t.find(x) for x in ('@import url("/static/stile.css") layer(vecchio);', '@layer vecchio { :root { --primario:',
                             'href="/static/gettoni.css"', 'href="/static/veste.css"', 'href="/static/veste-pagine.css"')]
controlla('veste nuova (1.13): i fogli di oggi nello strato «vecchio», gettoni.css, veste.css e veste-pagine.css fuori',
          s == 200 and -1 not in posti and posti == sorted(posti), (s, posti))
s, b, _ = get('/ambulatori/riepilogo.json?struttura=1&periodo=settimana')
d = json.loads(b) if s == 200 else {}
controlla('Riepilogo del periodo (1.12.2): il JSON con stanze, medici e giorni', s == 200 and all(k in d for k in ('stanze', 'medici', 'giorni', 'totale')), (s, list(d)[:8]))
s, b, _ = get('/esportazioni?struttura=1')
nove = len(re.findall(r'href="/esportazioni/(?:giorno|settimana|mese)/', b.decode('utf-8', 'replace')))
# senza sale operatorie (un programma appena installato) la colonna della sala dice perché e i pulsanti sono sei
senza_sale = b.decode('utf-8', 'replace').count('Nessuna sala operatoria in questa struttura')
controlla('Esportazioni (1.12.3): la pagina con i nove pulsanti (sei e il perché, senza sale)',
          s == 200 and (nove == 9 and not senza_sale or nove == 6 and senza_sale == 3), (nove, senza_sale))
# 1.12.8: la pianificazione mensile delle sale operatorie, Excel compilato, PDF e modello vuoto (report_sale.py)
mese = date.today().strftime('%Y-%m')
tre = re.findall(r'href="/esportazioni/pianificazione-sale/%s/(compilata\.xlsx|compilata\.pdf|modello\.xlsx)' % mese,
                 b.decode('utf-8', 'replace'))
controlla('Pianificazione delle sale (1.12.8): i tre file del mese nella pagina delle esportazioni',
          s == 200 and tre == ['compilata.xlsx', 'compilata.pdf', 'modello.xlsx'], tre)
for cosa, tipo, inizio in (('compilata.xlsx', 'spreadsheet', b'PK'), ('modello.xlsx', 'spreadsheet', b'PK'),
                           ('compilata.pdf', 'application/pdf', b'%PDF-')):
    s, b2, h = get('/esportazioni/pianificazione-sale/%s/%s?struttura=1' % (mese, cosa))
    ok = s == 200 and b2[:len(inizio)] == inizio and tipo in h.get('Content-Type', '')
    if cosa.endswith('.pdf'):
        # reportlab e i caratteri del programma (dati/caratteri) devono essere dentro l'eseguibile: con un carattere
        # mancante il PDF uscirebbe con l'Helvetica; le pagine in A3 orizzontale
        ok = ok and b'+Inter-Regular' in b2 and b'+Manrope-Bold' in b2 and b'/MediaBox [ 0 0 1190.551 841.8898 ]' in b2
    controlla('Pianificazione delle sale (1.12.8): %s' % cosa, ok, (s, h.get('Content-Type'), b2[:8], len(b2)))
# 1.12.9: la stessa pianificazione del giorno (A4 orizzontale fino a quattro sale) e della settimana (A3 orizzontale)
oggi = date.today()
for periodo, cosa, tipo, inizio in (('giorno', 'compilata.xlsx', 'spreadsheet', b'PK'), ('giorno', 'compilata.pdf', 'application/pdf', b'%PDF-'),
                                    ('settimana', 'compilata.xlsx', 'spreadsheet', b'PK'),
                                    ('settimana', 'compilata.pdf', 'application/pdf', b'%PDF-')):
    s, b2, h = get('/esportazioni/pianificazione-sale/%s/%s/%s?struttura=1' % (periodo, oggi.isoformat(), cosa))
    ok = s == 200 and b2[:len(inizio)] == inizio and tipo in h.get('Content-Type', '')
    if cosa.endswith('.pdf'):
        ok = ok and b'+Inter-Regular' in b2 and b'+Manrope-Bold' in b2
        if periodo == 'settimana':
            ok = ok and b'/MediaBox [ 0 0 1190.551 841.8898 ]' in b2
    controlla('Pianificazione delle sale (1.12.9, %s): %s' % (periodo, cosa), ok, (s, h.get('Content-Type'), b2[:8], len(b2)))
for periodo, parte in (('giorno', 'tutto'), ('settimana', 'sala'), ('mese', 'tutto')):
    s, b, h = get('/esportazioni/%s/%s/%s.xlsx?struttura=1' % (periodo, parte, date.today().isoformat()))
    import io as _io, zipfile as _zip
    per_medico = s == 200 and b[:2] == b'PK' and b'name="Per medico"' in _zip.ZipFile(_io.BytesIO(b)).read('xl/workbook.xml')
    controlla('Esportazioni (1.12.3, dalla 1.12.5 con il foglio Per medico): %s, %s' % (periodo, parte),
              s == 200 and b[:2] == b'PK' and 'spreadsheet' in h.get('Content-Type', '') and per_medico,
              (s, h.get('Content-Type'), per_medico))
s, b, _ = get('/ambulatori/settimana/%s?struttura=1' % date.today().isoformat())
controlla('Ambulatori (1.12): la pianificazione della settimana', s == 200 and 'id="matrice-ambulatori"' in b.decode('utf-8', 'replace'), s)
s, b, h = get('/ambulatori/settimana/%s.xlsx?struttura=1' % date.today().isoformat())
controlla('Ambulatori (1.12): la matrice in Excel', s == 200 and b[:2] == b'PK' and 'spreadsheet' in h.get('Content-Type', ''), (s, h.get('Content-Type')))
totale, rotti = 0, []
for a in guida.ARTICOLI:
    s, b, _ = get('/aiuto/' + a['slug'])
    ok = s == 200 and 'href="/static/video/%s.webm" data-video=' % a['slug'] in b.decode()
    s2, v, h = get('/static/video/%s.webm' % a['slug'])
    totale += len(v)
    if not (ok and s2 == 200 and h.get('Content-Type', '').startswith('video/webm') and v[:4] == b'\x1a\x45\xdf\xa3'):
        rotti.append(a['slug'])
controlla('i %d video si servono come video/webm (%.1f MB)' % (len(guida.ARTICOLI), totale / 1048576), not rotti, rotti)
s, b, h = get('/static/video/prenotare.webm', {'Range': 'bytes=1000-1999'})
controlla('video: scorrimento (Range → 206)', s == 206 and len(b) == 1000 and h.get('Content-Range', '').startswith('bytes 1000-1999/'),
          (s, len(b), h.get('Content-Range')))
for p, tipo in (('/static/guida.js', 'text/javascript'), ('/static/stile.css', 'text/css'),
                ('/static/gettoni.css', 'text/css'), ('/static/veste.css', 'text/css'),       # 1.13: i mattoni
                ('/static/veste-pagine.css', 'text/css'),                                     # 1.13: le pagine
                ('/static/domande.js', 'text/javascript'), ('/static/avvisi.js', 'text/javascript'),   # 1.13: tappa 3
                ('/static/fonts/inter-latin.woff2', 'font/woff2'), ('/static/guida/aggiornare.png', 'image/png')):
    s, b, h = get(p)
    controlla('tipo di %s: %s' % (p, tipo), s == 200 and h.get('Content-Type', '').startswith(tipo), h.get('Content-Type'))
s, b, _ = get('/pazienti/codice-fiscale?cf=FNTPRV80A01F839W&cognome=Fintini&nome=Prova')
d = json.loads(b) if s == 200 else {}
controlla('codice fiscale: controllo e lettura dentro l\'eseguibile', d.get('stato') == 'valido' and
          (d.get('da_cf') or {}).get('luogo_testo') == 'Napoli (NA)', (s, d))
s, b, _ = get('/pazienti/codice-fiscale?cognome=Fintini&nome=Prova&sesso=M&data_nascita=1980-01-01&luogo_testo=Napoli')
d = json.loads(b) if s == 200 else {}
controlla('codice fiscale: calcolo dai dati', d.get('calcolato') == 'FNTPRV80A01F839W', (s, d))
s, b, _ = get('/pazienti/luoghi?q=pozzuoli')
d = json.loads(b) if s == 200 else []
controlla('luoghi di nascita: il file dei luoghi è dentro l\'eseguibile', d and d[0].get('codice') == 'G964', (s, d[:1]))
s, b, _ = get('/pazienti/codici-fiscali')
controlla('pagina Controllo dei codici fiscali', s == 200 and 'Controllo dei codici fiscali' in testo(b), s)
# 1.8: turni del personale (solo lettura)
for p in ('/personale/turni/mese/', '/personale/turni/settimana/', '/personale/turni/giorno/', '/personale/persone'):
    s, b, _ = get(p)
    t = b.decode('utf-8', 'replace')
    controlla('turni: %s' % p, s == 200 and ('id="griglia-turni"' in t or 'id="vista-giorno"' in t or
                                             'Per cominciare, il personale' in t or 'Aggiungi una persona' in t), s)
s, b, _ = get('/personale/tipi')
t = testo(b)
codici = re.findall(r'<span class="turno[^"]*"[^>]*><b>([A-Z0-9]{1,4})</b></span>', b.decode('utf-8', 'replace'))
controlla('turni: i dieci tipi di turno di partenza (database aggiornato allo schema 9)',
          s == 200 and {'M', 'P', 'N', 'G', 'RE', 'SN', 'R', 'F', 'MA', 'PE'} <= set(codici), codici)
s, b, h = get('/personale/turni/mese/2026-12.xlsx')
controlla('turni: il mese in Excel', s == 200 and b[:2] == b'PK' and 'spreadsheet' in h.get('Content-Type', ''),
          (s, h.get('Content-Type')))
for p, tipo, parola in (('/static/turni.js', 'text/javascript', b'griglia-turni'),
                        ('/static/icone/LICENZE.txt', 'text/plain', b'Lucide'),
                        # dalla 1.12.8 anche le librerie dei PDF dentro l'eseguibile: ReportLab (licenza BSD, chiede
                        # l'avviso di copyright accanto al programma compilato) e charset-normalizer (MIT), che arriva
                        # con reportlab
                        ('/static/icone/LICENZE.txt', 'text/plain', b'ReportLab Inc.'),
                        ('/static/icone/LICENZE.txt', 'text/plain', b'charset-normalizer'),
                        # dalla 1.12.11 anche quelle del cruscotto online: cryptography e le sue parti in Rust
                        ('/static/icone/LICENZE.txt', 'text/plain', b'rust-asn1')):
    s, b, h = get(p)
    controlla('turni: %s' % p, s == 200 and h.get('Content-Type', '').startswith(tipo) and parola in b,
              (s, h.get('Content-Type')))
s, b, _ = get('/invii')
controlla('WhatsApp: «Registra il numero» nella pagina', s == 200 and 'Registra il numero' in testo(b), s)
# 1.9: Dove si fa (solo lettura: con o senza il database delle prestazioni caricato)
s, b, _ = get('/dove-si-fa/')
t = b.decode('utf-8', 'replace')
controlla('Dove si fa: la pagina (database aggiornato allo schema 10)',
          s == 200 and ('id="q-dove"' in t or 'Manca il database delle prestazioni' in t), s)
controlla('Dove si fa: nel menu, con il tasto D', re.search(r'<a data-tasto="d" href="/dove-si-fa/', t) is not None)
for p, parola in (('/dove-si-fa/strutture', 'Strutture del gruppo'), ('/dove-si-fa/registro', 'Pazienti indirizzati')):
    s, b, _ = get(p)
    controlla('Dove si fa: %s' % p, s == 200 and parola in testo(b), s)
s, b, h = get('/static/dove.js')
controlla('Dove si fa: dove.js', s == 200 and h.get('Content-Type', '').startswith('text/javascript') and
          b'pagina-dove' in b, (s, h.get('Content-Type')))
s, b, _ = get('/cerca-tutto.json?q=ecografia')
d = json.loads(b) if s == 200 else {}
controlla('ricerca rapida: anche le prestazioni', isinstance(d.get('prestazioni'), list), (s, list(d)))
# 1.9.1: l'email con qualsiasi casella (solo lettura)
s, b, _ = get('/invii')
h = b.decode('utf-8', 'replace')
controlla('Email: il tipo di casella, con i quattro tipi e i loro valori',
          s == 200 and all('<option value="%s"' % c in h for c in ('dominio', 'aruba', 'gmail', 'altro')) and
          'id="caselle-email"' in h and 'Server e accesso' in h, s)
s, b, _ = get('/static/gestionale.js')
controlla('Email: gestionale.js propone il server della casella', s == 200 and b'serverPerTipo' in b, s)
class _SenzaRimandi(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None


try:
    r = urllib.request.build_opener(_SenzaRimandi).open(B + '/aiuto/email-gmail', timeout=90)
    s, posto = r.status, r.headers.get('Location')
except urllib.error.HTTPError as e:
    s, posto = e.code, e.headers.get('Location')
controlla('Email: la guida vecchia porta a quella nuova', s in (301, 302) and
          (posto or '').endswith('/aiuto/email-casella'), (s, posto))
# 1.10: le fasce di ogni turno (solo lettura)
import datetime  # noqa: E402
oggi = datetime.date.today()
for p in ('/giorno/%s?struttura=1' % oggi.isoformat(), '/settimana/%s?struttura=1' % oggi.isoformat(),
          '/mese/%04d-%02d?struttura=1' % (oggi.year, oggi.month)):
    s, b, _ = get(p)
    controlla('fasce dei turni: %s (database aggiornato allo schema 11)' % p.split('?')[0].rsplit('/', 1)[0], s == 200, s)
s, b, _ = get('/anagrafiche/turni/nuovo')
h = b.decode('utf-8', 'replace')
scelta = re.search(r'<select[^>]*name="passo".*?</select>', h, re.S)
if scelta:
    valori = re.findall(r'<option value="([^"]*)"', scelta.group(0))
    controlla('fasce dei turni: «Durata delle fasce» nel modulo del turno',
              s == 200 and valori == ['0', '10', '15', '20', '30', '40', '45', '60'], (s, valori))
else:
    # senza medici in archivio (primo avvio) il modulo del turno rimanda a quello del medico
    controlla('fasce dei turni: senza medici, il modulo del turno rimanda a quello del medico',
              s == 200 and 'name="cognome"' in h, s)
s, b, h = get('/static/stile.css')
controlla('fasce dei turni: lo stile della griglia a fasce miste', s == 200 and b'fasce-miste' in b and b'con-ora' in b, s)
s, b, _ = get('/aiuto/fasce-turno')
controlla('fasce dei turni: la guida «Le fasce di ogni ambulatorio»', s == 200 and 'Le fasce di ogni ambulatorio' in testo(b), s)
# 1.11: l'autoriparazione (solo lettura: il controllo completo non si lancia, scrive nel diario)
s, b, _ = get('/salute')
try:
    salute = json.loads(b.decode('utf-8'))
except ValueError:
    salute = {}
controlla('autoriparazione: /salute risponde, senza database', s == 200 and salute.get('programma') == 'Gestionale Agende'
          and salute.get('versione') == ATTESA and salute.get('bloccato') is False, (s, salute))
s, b, _ = get('/autoriparazione')
t = testo(b)
controlla('autoriparazione: la pagina Controllo del programma', s == 200 and 'Controllo del programma' in t and
          'Cosa ha fatto da solo' in t and 'Database' in t, (s, t[:200]))
controlla('autoriparazione: i quattro lavori in sottofondo sorvegliati e attivi',
          t.count('Lavoro in sottofondo') == 4 and ' fermo' not in t, t[t.find('Lavoro in sottofondo'):][:400])
# accanto al « fermo» che non c'è, in positivo: le quattro righe dicono «attivo» (templates/autoriparazione.html). Non è
# il gemello (un lavoro fermo qui non si può creare: si scriverebbe nel programma); la pagina con un lavoro fermo va
# provata in prove_autoriparazione.py
controlla('autoriparazione: le quattro righe dei lavori in sottofondo dicono «attivo»',
          len(re.findall(r'Lavoro in sottofondo: [^<]*</td><td>attivo</td>', b.decode('utf-8', 'replace'))) == 4,
          re.findall(r'Lavoro in sottofondo: [^<]*</td><td>[^<]*', b.decode('utf-8', 'replace')))
s, b, _ = get('/impostazioni')
controlla('autoriparazione: il collegamento in Impostazioni', s == 200 and b'/autoriparazione' in b, s)
# accesso dagli altri PC (1.12.10). Revisione del 22/11 (grave): nell'eseguibile app.py gira come «__main__», e il primo
# «from app import» di accessi.py caricava una seconda copia del programma: dopo la pagina Aree e accessi, o una
# richiesta del portiere, TUTTO rispondeva 500. Qui solo letture: la pagina, il Modo schermo dietro un portiere, e dopo
# le pagine di sempre
s, b, _ = get('/configura/accessi')
controlla('Aree e accessi (1.12.10): la pagina', s == 200 and 'Accesso dagli altri PC' in testo(b), s)
s, b, _ = get('/riepilogo-live?schermo=1&struttura=1', {'X-Forwarded-For': '192.168.1.50'})
controlla('Aree e accessi (1.12.10): il Modo schermo dietro un portiere, con l\'accesso dalla rete spento', s == 200, s)
dopo = [(p, get(p)[0]) for p in ('/oggi', '/pazienti', '/cassa/listino', '/impostazioni')]
controlla('Aree e accessi (1.12.10): dopo la pagina e il portiere Oggi, Pazienti, Cassa e Impostazioni rispondono',
          all(x == 200 for _, x in dopo), dopo)
# 1.12.11: il cruscotto online (solo lettura: spento, e resta spento)
s, b, _ = get('/configura/cruscotto-online')
controlla('Cruscotto online: in Configura è spento', s == 200 and 'Spento: non manda niente.' in testo(b), s)
for p, tipo, parola in (('', 'text/html', b'Content-Security-Policy'), ('cruscotto.css', 'text/css', b'@font-face'),
                        ('cruscotto.js', 'text/javascript', b'AES-GCM'), ('fonts/inter-latin.woff2', 'font/woff2', b'wOF2')):
    s, b, h = get('/cruscotto-online/' + p)
    controlla('Cruscotto online: /cruscotto-online/%s' % p,
              s == 200 and h.get('Content-Type', '').startswith(tipo) and parola in b, (s, h.get('Content-Type')))
for nome in ('oggi', 'storico-direzione', 'storico-reparto'):
    s, b, _ = get('/cruscotto-online/dati/%s.json' % nome)
    controlla('Cruscotto online: i numeri di «%s»%s' % (nome, ', senza incassi' * (nome != 'storico-direzione')),
              s == 200 and json.loads(b).get('formato') == 1 and (b'incass' in b) == (nome == 'storico-direzione'), s)
cartella_dati = os.environ.get('CARTELLA_DATI')
if cartella_dati:
    try:
        pid = json.load(open(os.path.join(cartella_dati, 'gestionale.pid'), encoding='utf-8'))
    except (OSError, ValueError) as e:
        pid = {'errore': str(e)}
    controlla('autoriparazione: gestionale.pid in servizio, con il processo di /salute',
              pid.get('fase') == 'in servizio' and pid.get('pid') == salute.get('pid'), pid)
    try:
        diario = json.load(open(os.path.join(cartella_dati, 'autoriparazione.json'), encoding='utf-8'))
    except (OSError, ValueError) as e:
        diario = {'errore': str(e)}
    controlla('autoriparazione: il diario con l\'ultimo avvio', bool(diario.get('ultimo_avvio')), diario)

for ok, nome, dettaglio in esiti:
    print(('OK ' if ok else 'KO ') + nome + ('' if ok else '  ' + str(dettaglio)[:300]))
print('%d controlli, %d a posto' % (len(esiti), sum(1 for e in esiti if e[0])))
sys.exit(0 if all(e[0] for e in esiti) else 1)
