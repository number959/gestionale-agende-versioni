# -*- coding: utf-8 -*-
"""Il cruscotto online con l'eseguibile vero: si lancia con il Python di
Windows (nel Windows finto di strumenti/wine, o su un PC di prova). Il
programma parte con dati suoi, vuoti, in una cartella provvisoria, sulla porta
5871 (o PORTA) e con un proxy che non esiste: niente esce su internet, e il
programma installato con i suoi dati non si tocca.

    python strumenti/prova_cruscotto_installato.py "C:\\...\\Gestionale.exe"

1. spento; poi si salva, si accende e si chiede un invio, che senza internet
   non riesce, e la pagina lo dice;
2. nel database il permesso e le chiavi sono protetti da Windows (DPAPI), nel
   registro non c'e' niente di segreto;
3. il collegamento con la chiave e il suo QR (il primo invio riuscito, che qui
   non si puo' fare, si scrive a mano nel database);
4. le chiavi e il permesso di un altro PC (un byte cambiato): la pagina lo
   dice, e con «Cambia la chiave» e un permesso nuovo si riparte."""
import base64
import http.cookiejar
import os
import re
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import time
import urllib.parse
import urllib.request
from html import unescape

ESEGUIBILE = sys.argv[1]
PORTA = os.environ.get('PORTA', '5871')
B = 'http://127.0.0.1:' + PORTA
PAGINA = B + '/configura/cruscotto-online'
PERMESSO = 'permesso_finto_123'
SEGRETI = ('cruscotto_permesso', 'cruscotto_chiave_direzione', 'cruscotto_chiave_reparto')
base = tempfile.mkdtemp(prefix='cruscotto-')
DATI = os.path.join(base, 'GestionaleAgende')
apri = urllib.request.build_opener(urllib.request.ProxyHandler({}),
                                   urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))
esiti = []


def controlla(nome, ok, dettaglio=''):
    esiti.append(bool(ok))
    print(('OK ' if ok else 'KO ') + nome + ('' if ok else '  ' + str(dettaglio)[:600]), flush=True)


def risponde():
    try:
        return apri.open(B + '/salute', timeout=3).status == 200
    except OSError:
        return False


def aspetta(condizione, secondi=180):
    fine = time.monotonic() + secondi
    while time.monotonic() < fine:
        if condizione():
            return True
        time.sleep(1)
    return False


def avvia():
    finto = 'http://127.0.0.1:1'
    p = subprocess.Popen([ESEGUIBILE, '--avvio-automatico'], close_fds=True, env=dict(
        os.environ, LOCALAPPDATA=base, GESTIONALE_PORTA=PORTA, HTTP_PROXY=finto, HTTPS_PROXY=finto, NO_PROXY=''))
    controlla('il programma risponde', aspetta(risponde))
    return p


def chiudi(p):
    subprocess.run(['taskkill', '/F', '/T', '/PID', str(p.pid)], capture_output=True)
    controlla('il programma si chiude', aspetta(lambda: not risponde(), 60))


def pagina(**campi):
    """L'HTML della pagina di Configura, dopo il bottone premuto (azione=...) se c'e'."""
    dati = urllib.parse.urlencode(campi).encode() if campi else None
    with apri.open(urllib.request.Request(PAGINA, dati, {'Origin': B, 'Referer': PAGINA}), timeout=90) as r:
        return r.read().decode('utf-8')


def testo(h):
    return ' '.join(unescape(re.sub(r'<[^>]+>', ' ', h)).split())


def dice(nome, parole, **campi):
    t = testo(pagina(**campi))
    controlla(nome, parole in t, t[t.find('Cruscotto online'):])


def qr(h):
    """Il QR del collegamento nella pagina (gli altri <svg> sono le icone della cornice)."""
    return re.search(r'aria-label="Il QR del collegamento"[^>]*>\s*<svg', h)


def nel_database(cambia=None):
    """Le impostazioni del cruscotto, a programma chiuso; cambia(valori) da' quelle da riscrivere."""
    c = sqlite3.connect(os.path.join(DATI, 'agende.db'))
    valori = dict(c.execute("SELECT chiave, valore FROM impostazioni WHERE chiave LIKE 'cruscotto_%'"))
    if cambia:
        c.executemany('INSERT OR REPLACE INTO impostazioni (chiave, valore) VALUES (?, ?)', cambia(valori).items())
        c.commit()
    c.close()
    return valori


def di_un_altro_pc(valori):
    rotti = {}
    for k in SEGRETI:
        b = bytearray(base64.b64decode(valori[k].split(':', 1)[1]))
        b[len(b) // 2] ^= 1
        rotti[k] = 'dpapi:' + base64.b64encode(b).decode('ascii')
    return rotti


def collegamento(h):
    return re.search(r'https://organizzazione-finta\.github\.io/cruscotto/#p=direzione\.\d+&k=([\w-]{43})(?![\w-])',
                     unescape(h))


programma = avvia()
try:
    dice('di partenza è spento', 'Spento: non manda niente.')
    dice('senza permesso non si accende', 'Per accendere servono', azione='accendi')
    dice('si salva', 'Salvato.', azione='salva', org='organizzazione-finta', permesso=PERMESSO)
    dice('si accende', 'Cruscotto acceso', azione='accendi')
    h = pagina(azione='mostra', pubblico='direzione')
    controlla('il collegamento solo dopo il primo invio', 'solo dopo il primo invio riuscito' in testo(h) and not qr(h),
              testo(h)[-600:])
    dice('si chiede un invio', 'Invio chiesto', azione='manda')
    controlla('senza internet la pagina lo dice',
              aspetta(lambda: 'internet non raggiungibile: riprovo più tardi' in testo(pagina())), testo(pagina())[-600:])
    chiudi(programma)

    valori = nel_database(lambda v: {'cruscotto_ultimo_ok': '2026-12-18 10:30'})
    controlla('permesso e chiavi protetti da Windows', all(valori.get(k, '').startswith('dpapi:') for k in SEGRETI),
              {k: valori.get(k, '')[:12] for k in SEGRETI})
    programma = avvia()
    h = pagina(azione='mostra', pubblico='direzione')
    chiave = collegamento(h)
    controlla('il collegamento della Direzione, con il suo QR', chiave and qr(h), testo(h)[-600:])
    chiudi(programma)
    registro = b''.join(open(os.path.join(DATI, f), 'rb').read() for f in os.listdir(DATI) if '.log' in f)
    controlla('niente di segreto nel registro', registro and not any(
        x.encode() in registro for x in (PERMESSO, '#p=', chiave.group(1) if chiave else PERMESSO)), len(registro))

    nel_database(di_un_altro_pc)
    programma = avvia()
    dice('la pagina si apre anche con le chiavi di un altro PC', 'Acceso')
    dice('le chiavi di un altro PC non si leggono', 'Le chiavi del cruscotto non si leggono su questo PC',
         azione='mostra', pubblico='direzione')
    dice('nemmeno il permesso', 'Il permesso del cruscotto non si legge su questo PC', azione='accendi')
    for pubblico in ('direzione', 'reparto'):       # risposta: il sì alla domanda della pagina
        dice('«Cambia la chiave», ' + pubblico, 'Chiave nuova per', azione='cambia', pubblico=pubblico, risposta='si')
    dice('il permesso nuovo', 'Salvato.', azione='salva', org='organizzazione-finta', permesso=PERMESSO)
    dice('si riaccende', 'Cruscotto acceso', azione='accendi')
    nuova = collegamento(pagina(azione='mostra', pubblico='direzione'))
    controlla('il collegamento ha la chiave nuova', chiave and nuova and nuova.group(1) != chiave.group(1))
finally:
    chiudi(programma)
    shutil.rmtree(base, ignore_errors=True)
print('%d controlli, %d a posto' % (len(esiti), sum(esiti)))
sys.exit(0 if all(esiti) else 1)
