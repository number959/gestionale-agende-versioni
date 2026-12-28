# -*- coding: utf-8 -*-
"""Prove del cruscotto online, passo 2: le buste chiuse a chiave, le chiavi e
i segreti (cruscotto_busta.py).

- la busta: solo «intestazione» e «sigillo»; l'intestazione esatta e legata
  al sigillo (con un'altra intestazione o un'altra chiave non si apre); il
  testo allungato con spazi fino al blocco di 4096 byte («oggi») o di 65536
  («storico»); un IV nuovo a ogni busta; i limiti (2.097.152 byte, la
  generazione, il pubblico, il tipo, lo storico di un altro pubblico);
- la chiave in base64url e il collegamento, con la chiave nel frammento;
- cambia_chiave e chiave(): la generazione che cresce, la chiave salvata
  protetta, mai leggibile nel database;
- i segreti che su questo PC non si leggono (database copiato su un altro PC
  o con un altro utente di Windows): un testo chiaro, nessun crollo; su
  Windows mai il ripiego in chiaro;
- senza cryptography il modulo si carica lo stesso e dice NON_PARTE; fra i
  file del programma la nomina solo cruscotto_busta.py, e solo dentro le
  funzioni;
- il caricamento su GitHub (cruscotto_invio.carica): le cinque chiamate della
  Git Data API in ordine, con il permesso solo nell'intestazione
  Authorization; ogni risposta sbagliata con il suo testo e il suo «si
  riprova più tardi» (temporaneo) o no; l'orologio del PC confrontato con
  quello di GitHub; la scadenza del permesso; solo https; il permesso mai nel
  registro né nei testi degli errori;
- il lavoro in sottofondo (cruscotto_invio.passo, con adesso dato a mano):
  il primo invio al primo orario fisso, lo storico una volta al giorno, gli
  orari persi saltati, l'orologio che torna indietro, le riprove a 2 e 10
  minuti solo per gli errori che passano da soli, «Manda adesso», le buste
  giuste per ogni pubblico, il lucchetto del programma mai tenuto mentre si
  costruisce o si carica, una chiave cambiata durante il caricamento, i
  controlli che fermano tutto, un guasto, la libreria che manca, i segreti
  che non si leggono, i dati tolti da internet, il registro degli invii, lo
  stato con i suoi dodici testi e l'avviso della scadenza, niente segreti
  nel registro; il filo 'cruscotto' (per ultima: resta acceso);
- Configura → Cruscotto online (cruscotto_configura.py), con il client di
  prova di Flask: la pagina e la sua voce nel menu, senza segreti dentro;
  l'organizzazione e il permesso puliti e controllati; «Accendi» solo se si
  legge tutto; i salvataggi sotto il lucchetto; il collegamento e il suo QR
  solo dopo un invio riuscito, e nel registro senza la chiave; le chiavi
  cambiate; le richieste di invio che non si perdono; l'esito di un invio che
  vale solo per l'organizzazione e il permesso usati; i nomi sul cruscotto;
  le richieste rifiutate; le notifiche;
- lo strumento che prova l'eseguibile di Windows
  (strumenti/prova_cruscotto_installato.py), lanciato qui sui sorgenti.

Il GitHub e' finto: HTTPS su 127.0.0.1, con un certificato fatto con openssl
alla prima prova che lo usa (come in prove_16.py). Prima di ogni prova
cruscotto_invio.API punta a una porta chiusa: nessuna prova va sul GitHub
vero, neanche per sbaglio.

Le buste si aprono qui con AESGCM, senza passare da cruscotto_busta. Solo
chiavi e permesso finti fatti qui (bytes(range(32)), bytes(range(32, 64)) e
'permesso_finto_123', piu' «_nuovo» quando serve un permesso nuovo); nomi
inventati; le date sono fisse (venerdi 11 dicembre 2026), tranne la scadenza
del permesso, che si conta da oggi."""
import ast
import base64
import contextlib
import email.utils
import hashlib
import html
import importlib
import json
import logging
import os
import re
import shutil
import socket
import ssl
import subprocess
import sys
import tempfile
import threading
import time
import traceback
import unittest
from datetime import date, datetime, timedelta
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

CARTELLA = os.path.dirname(os.path.abspath(__file__))
PROVVISORIA = tempfile.mkdtemp(prefix='prove_cruscotto_invio_')
os.environ['LOCALAPPDATA'] = os.path.join(PROVVISORIA, 'localappdata')
os.environ['NO_PROXY'] = os.environ['no_proxy'] = '127.0.0.1,localhost'
sys.path.insert(0, CARTELLA)
logging.getLogger().setLevel(logging.CRITICAL)
# un gestore c'e' sempre: se no logging.warning(...) ne aggiunge uno che scrive sullo schermo (basicConfig)
logging.getLogger().addHandler(logging.NullHandler())

import aggiornamenti  # noqa: E402
import app as A  # noqa: E402
import autoripara  # noqa: E402
import backup  # noqa: E402
import comune  # noqa: E402
import cruscotto_busta  # noqa: E402
import cruscotto_configura as CF  # noqa: E402
import cruscotto_invio as CI  # noqa: E402
import cruscotto_online as CO  # noqa: E402
import invii  # noqa: E402
import modelli  # noqa: E402
import prove_cornice  # noqa: E402
import segreteria  # noqa: E402
import viste  # noqa: E402
from sqlalchemy import delete, select, text  # noqa: E402
from sqlalchemy.exc import OperationalError  # noqa: E402

A.app.config['TESTING'] = True
esiti, _n = [], [0]
SOLO = [x for x in os.environ.get('PROVE_SOLO', '').split(',') if x]
CONTESTO_VERO, ATTESA_VERA = CI.contesto_tls, CI.ATTESA_RETE
CHIAVE, ALTRA = bytes(range(32)), bytes(range(32, 64))          # chiavi finte, fatte qui
CINQUE = {'totale': 14, 'fatti': 8, 'non_presentati': 1, 'disdetti': 1, 'da_segnare': 0, 'da_fare': 4}
# i pacchetti del passo 1, piccoli: chiudi non li controlla (lo fa chi lo chiama)
P_OGGI = {'formato': 1, 'tipo': 'oggi', 'creato': '2026-12-11T10:30', 'strutture': [{
    'nome': 'Centro Nord', 'giorno': '2026-12-11', 'appuntamenti': CINQUE,
    'da_confermare': {'giorno': '2026-12-14', 'numero': 9}, 'mezze_prossime': {'totale': 24, 'libere': 5}}]}
P_STORICO = {'formato': 1, 'tipo': 'storico', 'pubblico': 'reparto', 'creato': '2026-12-11T10:30', 'strutture': [{
    'nome': 'Centro Sud', 'giorni': [{'data': '2026-12-10', 'appuntamenti': CINQUE}], 'periodi': {}}]}


def prova(f):
    if SOLO and not any(x in f.__name__ for x in SOLO):
        return
    CI.API = 'https://127.0.0.1:1'                  # nessuno ascolta: nessuna prova va sul GitHub vero
    CI.contesto_tls, CI.ATTESA_RETE = CONTESTO_VERO, ATTESA_VERA
    logging.getLogger().removeHandler(CATTURA)      # il registro si cattura solo nelle prove del caricamento
    logging.getLogger().setLevel(logging.CRITICAL)
    try:
        esiti.append(('OK', f.__name__, f() or ''))
    except AssertionError as e:
        riga = traceback.extract_tb(sys.exc_info()[2])[-1].lineno
        esiti.append(('ROTTO', f.__name__, '%s (riga %d)' % (str(e) or 'asserzione fallita', riga)))
    except Exception:
        esiti.append(('ERRORE', f.__name__, traceback.format_exc().strip().splitlines()[-1]))


def b64u(dati):
    return base64.urlsafe_b64encode(dati).rstrip(b'=').decode('ascii')


def da_b64u(testo):
    return base64.urlsafe_b64decode(testo + '=' * (-len(testo) % 4))


def apri_busta(testo, chiave):
    """(i byte dell'intestazione, il testo in chiaro) di una busta, aperta qui con AESGCM: il sigillo e' IV di 12
    byte, cifrato ed etichetta; i dati aggiunti sono i byte dell'intestazione."""
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM
    busta = json.loads(testo)
    intestazione, sigillo = da_b64u(busta['intestazione']), da_b64u(busta['sigillo'])
    return intestazione, AESGCM(chiave).decrypt(sigillo[:12], sigillo[12:], intestazione)


def errore(tipo, f, *argomenti):
    """Il testo dell'eccezione tipo che f(*argomenti) da'; None se non la da'."""
    try:
        f(*argomenti)
    except tipo as e:
        return str(e)
    return None


def sessione():
    """Una sessione su un database nuovo."""
    _n[0] += 1
    return modelli.crea_sessione('sqlite:///' + os.path.join(PROVVISORIA, 'db_%d.db' % _n[0]))()


# ===================================================================== la busta
def prova_busta_si_apre():
    busta = cruscotto_busta.chiudi(P_OGGI, CHIAVE, 'direzione', 1)
    letta = json.loads(busta)
    assert list(letta) == ['intestazione', 'sigillo'], list(letta)
    assert busta == json.dumps(letta, separators=(',', ':')), 'la busta non è in JSON compatto'
    assert all(re.fullmatch('[A-Za-z0-9_-]+', v) for v in letta.values()), 'non è base64url senza ='
    intestazione, chiaro = apri_busta(busta, CHIAVE)
    assert intestazione == (b'{"formato":"cruscotto-busta-aes/1","pubblico":"direzione","generazione":1,'
                            b'"file":"oggi"}'), intestazione
    # il pacchetto in JSON compatto, in UTF-8, e spazi fino al multiplo successivo di 4096
    assert len(chiaro) == 4096 and json.loads(chiaro.rstrip(b' ')) == P_OGGI, len(chiaro)
    assert chiaro.rstrip(b' ') == json.dumps(P_OGGI, separators=(',', ':'), ensure_ascii=False).encode('utf-8')
    assert len(da_b64u(letta['sigillo'])) == 12 + 4096 + 16, 'il sigillo non è IV + cifrato + etichetta'
    intestazione, chiaro = apri_busta(cruscotto_busta.chiudi(P_STORICO, CHIAVE, 'reparto', 7), CHIAVE)
    assert intestazione == (b'{"formato":"cruscotto-busta-aes/1","pubblico":"reparto","generazione":7,'
                            b'"file":"storico"}'), intestazione
    assert len(chiaro) == 65536 and json.loads(chiaro.rstrip(b' ')) == P_STORICO, len(chiaro)


def prova_intestazione_legata():
    from cryptography.exceptions import InvalidTag
    busta = cruscotto_busta.chiudi(P_OGGI, CHIAVE, 'direzione', 1)
    seconda = b'{"formato":"cruscotto-busta-aes/1","pubblico":"direzione","generazione":2,"file":"oggi"}'
    cambiata = json.dumps({'intestazione': b64u(seconda), 'sigillo': json.loads(busta)['sigillo']})
    assert errore(InvalidTag, apri_busta, cambiata, CHIAVE) is not None, 'si apre con l\'intestazione cambiata'
    assert errore(InvalidTag, apri_busta, busta, ALTRA) is not None, 'si apre con un\'altra chiave'
    apri_busta(busta, CHIAVE)                       # e con la sua intestazione e la sua chiave si apre


def prova_iv_nuovo():
    uno, due = (da_b64u(json.loads(cruscotto_busta.chiudi(P_OGGI, CHIAVE, 'direzione', 1))['sigillo'])
                for _ in range(2))
    assert uno != due and uno[:12] != due[:12], 'due buste con lo stesso IV'


def prova_busta_limiti():
    # il pacchetto si conta in byte di UTF-8, prima degli spazi: «è» sono due byte (scritta è sarebbero sei)
    pieno = {'tipo': 'oggi', 'x': 'è' * 1048565}
    compatto = json.dumps(pieno, separators=(',', ':'), ensure_ascii=False).encode('utf-8')
    assert len(compatto) == cruscotto_busta.MASSIMO == 2097152, len(compatto)
    _, chiaro = apri_busta(cruscotto_busta.chiudi(pieno, CHIAVE, 'direzione', 1), CHIAVE)
    assert chiaro == compatto, 'un testo già multiplo di 4096 resta com\'è'
    pieno['x'] += 'a'
    testo = errore(cruscotto_busta.ErroreBusta, cruscotto_busta.chiudi, pieno, CHIAVE, 'direzione', 1)
    assert testo and 'byte' in testo, testo
    for pacchetto, pubblico, generazione, dice in (
            (P_OGGI, 'direzione', 0, 'generazione'), (P_OGGI, 'direzione', 1000000, 'generazione'),
            (P_OGGI, 'direzione', True, 'generazione'), (P_OGGI, 'prova', 1, 'pubblico'),
            (dict(P_OGGI, tipo='altro'), 'direzione', 1, 'tipo'), (P_STORICO, 'direzione', 1, 'storico')):
        testo = errore(cruscotto_busta.ErroreBusta, cruscotto_busta.chiudi, pacchetto, CHIAVE, pubblico, generazione)
        assert testo and dice in testo, (pacchetto['tipo'], pubblico, generazione, testo)
    # la chiave: solo bytes, e solo 32 (con 16 o 24 AES chiuderebbe lo stesso, piu' debole); il testo non dice quanti
    for n, chiave in enumerate((bytes(16), bytes(24), bytes(31), bytes(33), b'', bytearray(CHIAVE), 'x' * 32, None)):
        testo = errore(cruscotto_busta.ErroreBusta, cruscotto_busta.chiudi, P_OGGI, chiave, 'direzione', 1)
        assert testo == 'La busta non si chiude: la chiave deve essere di 32 byte. Avvisa Giovanni.', (n, testo)
    for generazione in (1, 999999):                 # ai bordi passa
        apri_busta(cruscotto_busta.chiudi(P_OGGI, CHIAVE, 'direzione', generazione), CHIAVE)


# ===================================================================== chiavi e segreti
def prova_chiave_e_collegamento():
    uno, due = cruscotto_busta.nuova_chiave(), cruscotto_busta.nuova_chiave()
    assert type(uno) is bytes and len(uno) == len(due) == 32 and uno != due
    testo = cruscotto_busta.testo_chiave(CHIAVE)
    assert re.fullmatch('[A-Za-z0-9_-]{43}', testo) and da_b64u(testo) == CHIAVE, testo
    assert cruscotto_busta.collegamento('organizzazione-finta', 'reparto', CHIAVE, 3) == (
        'https://organizzazione-finta.github.io/cruscotto/#p=reparto.3&k=' + testo)


def prova_cambia_chiave():
    s = sessione()
    assert cruscotto_busta.chiave(s, 'direzione') is None
    assert cruscotto_busta.cambia_chiave(s, 'direzione') == 1
    prima, generazione = cruscotto_busta.chiave(s, 'direzione')
    assert len(prima) == 32 and generazione == 1, generazione
    assert cruscotto_busta.cambia_chiave(s, 'direzione') == 2
    dopo, generazione = cruscotto_busta.chiave(s, 'direzione')
    assert len(dopo) == 32 and dopo != prima and generazione == 2, generazione
    assert modelli.leggi_impostazione(s, 'cruscotto_generazione_direzione') == '2'
    salvata = modelli.leggi_impostazione(s, 'cruscotto_chiave_direzione')
    assert salvata.startswith('dpapi:' if sys.platform == 'win32' else 'chiaro:'), salvata.partition(':')[0]
    assert cruscotto_busta.testo_chiave(dopo) not in salvata, 'la chiave è leggibile nel database'
    assert cruscotto_busta.chiave(s, 'reparto') is None
    s.rollback()                                    # cambia_chiave non fa commit: non resta niente
    assert cruscotto_busta.chiave(s, 'direzione') is None
    s.close()


def prova_segreti_illeggibili():
    s = sessione()
    buona = cruscotto_busta.proteggi(cruscotto_busta.testo_chiave(CHIAVE))
    corta = cruscotto_busta.proteggi(cruscotto_busta.testo_chiave(bytes(31)))
    for nome, chiave, generazione in (('generazione che manca', buona, None),
                                      ('DPAPI di un altro PC', 'dpapi:AAAA', '1'), ('31 byte', corta, '1'),
                                      ('generazione 0', buona, '0'), ('generazione abc', buona, 'abc')):
        modelli.scrivi_impostazione(s, 'cruscotto_chiave_direzione', chiave)
        if generazione is not None:                 # la prima volta non c'e' ancora
            modelli.scrivi_impostazione(s, 'cruscotto_generazione_direzione', generazione)
        assert errore(ValueError, cruscotto_busta.chiave, s, 'direzione') == cruscotto_busta.CHIAVI_ILLEGGIBILI, nome
    modelli.scrivi_impostazione(s, 'cruscotto_chiave_direzione', buona)
    modelli.scrivi_impostazione(s, 'cruscotto_generazione_direzione', '1')
    assert cruscotto_busta.chiave(s, 'direzione') == (CHIAVE, 1), 'la chiave buona non si legge'
    for valore in ('boh:abc', 'chiaro:%%%', 'chiaro'):
        assert errore(ValueError, cruscotto_busta.svela, valore) is not None, valore
    piattaforma = sys.platform
    try:
        sys.platform = 'win32'                      # su Windows il ripiego in chiaro non si legge
        assert errore(ValueError, cruscotto_busta.svela, 'chiaro:eA==') is not None, 'chiaro: letto su Windows'
        in_chiaro = 'chiaro:' + base64.b64encode(cruscotto_busta.testo_chiave(CHIAVE).encode('ascii')).decode('ascii')
        modelli.scrivi_impostazione(s, 'cruscotto_chiave_direzione', in_chiaro)
        assert errore(ValueError, cruscotto_busta.chiave, s, 'direzione') == cruscotto_busta.CHIAVI_ILLEGGIBILI
    finally:
        sys.platform = piattaforma
    s.close()


def prova_proteggi_rigido():
    assert cruscotto_busta.svela(cruscotto_busta.proteggi('permesso_finto_123')) == 'permesso_finto_123'
    piattaforma, dpapi = sys.platform, invii._dpapi

    def rotta(dati, cifra):
        raise OSError('protezione dati di Windows non riuscita')

    def finta(dati, cifra):                         # come quella vera, apre solo quello che ha chiuso lei
        if cifra:
            return b'chiuso' + dati[::-1]
        return dati[6:][::-1] if dati.startswith(b'chiuso') else rotta(dati, cifra)

    try:
        sys.platform = 'win32'
        invii._dpapi = finta                        # una DPAPI che va: su Windows sempre «dpapi:»
        protetto = cruscotto_busta.proteggi('permesso_finto_123')
        assert protetto.startswith('dpapi:') and cruscotto_busta.svela(protetto) == 'permesso_finto_123', protetto[:6]
        invii._dpapi = rotta
        assert errore(ValueError, cruscotto_busta.proteggi, 'x') == cruscotto_busta.NON_PROTEGGE
        assert errore(ValueError, cruscotto_busta.svela, protetto) is not None, 'svela senza DPAPI'
    finally:
        sys.platform, invii._dpapi = piattaforma, dpapi


def prova_errori_del_database():
    """Un errore del database finisce in gestionale.log con la sua istruzione, mai con i valori: ci sono i dati dei
    pazienti, e il permesso protetto."""
    s = sessione()
    testo = errore(OperationalError, s.execute, text('SELECT :x FROM tabella_inventata'), {'x': 'Trappola Fittizia'})
    s.close()
    assert testo and 'SELECT ? FROM tabella_inventata' in testo and 'Trappola' not in testo, testo


# ===================================================================== senza la libreria
def prova_senza_cryptography():
    salvati = {k: v for k, v in sys.modules.items() if k == 'cryptography' or k.startswith('cryptography.')}
    try:
        for k in salvati:
            del sys.modules[k]
        sys.modules['cryptography'] = None          # «import cryptography» non riesce, come se mancasse
        importlib.reload(cruscotto_busta)
        assert not cruscotto_busta.disponibile()
        assert errore(cruscotto_busta.ErroreBusta, cruscotto_busta.chiudi, P_OGGI, CHIAVE, 'direzione',
                      1) == cruscotto_busta.NON_PARTE
    finally:
        sys.modules.pop('cryptography', None)
        sys.modules.update(salvati)                 # gli stessi moduli: la parte compilata non si ricarica
        importlib.reload(cruscotto_busta)
    assert cruscotto_busta.disponibile()
    apri_busta(cruscotto_busta.chiudi(P_OGGI, CHIAVE, 'direzione', 1), CHIAVE)


def prova_un_solo_import():
    nominano = {}
    for cartella in ('', 'strumenti'):
        for nome in sorted(os.listdir(os.path.join(CARTELLA, cartella))):
            percorso = os.path.join(CARTELLA, cartella, nome)
            if nome.endswith('.py') and not nome.startswith('prove') and os.path.isfile(percorso):
                with open(percorso, encoding='utf-8') as f:
                    testo = f.read()
                if 'cryptography' in testo:
                    nominano[os.path.join(cartella, nome)] = testo
    assert list(nominano) == ['cruscotto_busta.py'], list(nominano)

    def importa(nodo):                              # le righe che la importano, dentro nodo
        return {n.lineno for n in ast.walk(nodo) if isinstance(n, (ast.Import, ast.ImportFrom))
                and 'cryptography' in ast.dump(n)}
    albero = ast.parse(nominano['cruscotto_busta.py'])
    funzioni = [n for n in ast.walk(albero) if isinstance(n, ast.FunctionDef)]
    assert importa(albero) and importa(albero) == set().union(*map(importa, funzioni)), importa(albero)


# ===================================================================== il caricamento su GitHub
PERMESSO = 'permesso_finto_123'                 # il permesso finto, fatto qui
FILE = {'reparto-oggi.json': 'B', 'README.md': 'R', 'direzione-oggi.json': 'A'}
GIT = '/repos/organizzazione-finta/dati-1/git/'
REF, ALBERO, ALBERO_NUOVO, COMMIT = (str(n) * 40 for n in range(1, 5))
# le cinque chiamate, in ordine: (metodo, percorso) -> il nome e la risposta giusta (stato e corpo) del GitHub finto
CHIAMATE = {
    ('GET', GIT + 'ref/heads/main'): ('GET ref', 200, {'ref': 'refs/heads/main', 'object': {'sha': REF}}),
    ('GET', GIT + 'commits/' + REF): ('GET commit', 200, {'sha': REF, 'tree': {'sha': ALBERO}}),
    ('POST', GIT + 'trees'): ('POST albero', 201, {'sha': ALBERO_NUOVO}),
    ('POST', GIT + 'commits'): ('POST commit', 201, {'sha': COMMIT}),
    ('PATCH', GIT + 'refs/heads/main'): ('PATCH ref', 200, {'ref': 'refs/heads/main', 'object': {'sha': COMMIT}}),
}
NOMI = [nome for nome, _, _ in CHIAMATE.values()]
TESTI = []                                      # i testi degli ErroreCaricamento delle prove


class Cattura(logging.Handler):
    """Il registro (logging) delle prove del caricamento, a livello DEBUG: prova_permesso_mai_fuori lo legge."""

    def __init__(self):
        super().__init__(logging.DEBUG)
        self.righe = []

    def emit(self, record):
        self.righe.append(self.format(record))


CATTURA = Cattura()


def certificato():
    """Il certificato del GitHub finto, per 127.0.0.1, fatto con openssl come in prove_16.py."""
    cert, chiave = os.path.join(PROVVISORIA, 'cert.pem'), os.path.join(PROVVISORIA, 'chiave.pem')
    subprocess.run(['openssl', 'req', '-x509', '-newkey', 'rsa:2048', '-nodes', '-days', '2', '-subj', '/CN=127.0.0.1',
                    '-addext', 'subjectAltName=IP:127.0.0.1', '-keyout', chiave, '-out', cert],
                   check=True, capture_output=True)
    return cert, chiave


class GestoreGitHub(BaseHTTPRequestHandler):
    """Risponde alle cinque chiamate come GitHub e registra ogni richiesta (nome della chiamata, metodo, percorso,
    intestazioni, corpo). Una chiamata programmata in server.programma cambia lo stato, aggiunge delle intestazioni,
    cambia il corpo, o aspetta prima della risposta («pausa») o a metà del corpo («pausa_corpo»), o lì si ferma
    («interrotta»); «prima» e' una funzione che il finto chiama prima di rispondere, mentre chi ha fatto la chiamata
    aspetta."""

    def log_message(self, *a):
        pass

    def send_response(self, stato, messaggio=None):
        self.send_response_only(stato, messaggio)
        data = self.server.date_time_string()
        if data is not None:                        # None: la risposta senza Date
            self.send_header('Date', data)

    def do_GET(self):
        ricevuto = self.rfile.read(int(self.headers.get('Content-Length') or 0))
        nome, stato, giusta = CHIAMATE.get((self.command, self.path), ('altro', 404, {'message': 'Not Found'}))
        self.server.richieste.append((nome, self.command, self.path, self.headers, ricevuto))
        voluta = self.server.programma.get(nome, {})
        voluta.get('prima', lambda: None)()
        time.sleep(voluta.get('pausa', 0))
        risposta = voluta.get('corpo', json.dumps(giusta).encode('utf-8'))
        self.send_response(voluta.get('stato', stato))
        for k, v in voluta.get('intestazioni', {}).items():
            self.send_header(k, v)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Content-Length', str(len(risposta)))
        self.end_headers()
        self.wfile.write(risposta[:len(risposta) // 2])
        if voluta.get('interrotta'):
            return
        time.sleep(voluta.get('pausa_corpo', 0))
        self.wfile.write(risposta[len(risposta) // 2:])

    do_POST = do_PATCH = do_GET


class GitHubFinto(ThreadingHTTPServer):
    """Il GitHub finto: HTTPS su 127.0.0.1, sulla porta che il sistema da', in un filo a parte."""
    daemon_threads = True

    def __init__(self):
        cert, chiave = certificato()
        super().__init__(('127.0.0.1', 0), GestoreGitHub)
        contesto = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
        contesto.load_cert_chain(cert, chiave)
        self.socket = contesto.wrap_socket(self.socket, server_side=True)
        self.radice = 'https://127.0.0.1:%d' % self.server_address[1]
        self.fidato = ssl.create_default_context(cafile=cert)       # si fida solo del certificato finto
        self.azzera()
        threading.Thread(target=self.serve_forever, daemon=True).start()

    def azzera(self):
        self.richieste, self.programma = [], {}
        self.__dict__.pop('date_time_string', None)     # la Date torna quella dell'orologio

    def date_time_string(self):
        """La Date delle risposte: le prove la sostituiscono (None: nessuna Date)."""
        return email.utils.formatdate(usegmt=True)

    def handle_error(self, richiesta, indirizzo):
        pass                                        # chi ha smesso di aspettare (le pause) non e' un errore

    def chiamate(self):
        return [r[0] for r in self.richieste]


_FINTO = []


def github():
    """Il GitHub finto, pulito, e carica puntato su di lui (si fida solo del suo certificato, fatto alla prima
    prova che lo usa); da qui alla fine della prova il registro si cattura a livello DEBUG."""
    if not _FINTO:
        _FINTO.append(GitHubFinto())
    finto = _FINTO[0]
    finto.azzera()
    CI.API, CI.contesto_tls = finto.radice, lambda: finto.fidato
    logging.getLogger().addHandler(CATTURA)
    logging.getLogger().setLevel(logging.DEBUG)
    return finto


def errore_caricamento(permesso=PERMESSO, **opzioni):
    """(temporaneo, testo) dell'ErroreCaricamento che carica da' con i tre file; i suoi testi vanno fra quelli che
    prova_permesso_mai_fuori guarda."""
    try:
        CI.carica('organizzazione-finta', permesso, FILE, **opzioni)
    except CI.ErroreCaricamento as e:
        TESTI.extend((e.testo, str(e), repr(e)))
        return e.temporaneo, e.testo
    raise AssertionError('il caricamento doveva fallire')


def prova_cinque_chiamate():
    finto = github()
    assert CI.carica('organizzazione-finta', PERMESSO, FILE) is None, 'senza scadenza nelle risposte: None'
    assert [(metodo, percorso) for _, metodo, percorso, _, _ in finto.richieste] == list(CHIAMATE), finto.chiamate()
    corpi = [json.loads(corpo) if corpo else None for *_, corpo in finto.richieste]
    assert corpi[:2] == [None, None], corpi[:2]
    assert corpi[2] == {'base_tree': ALBERO, 'tree': [            # i file in ordine di nome
        {'path': 'README.md', 'mode': '100644', 'type': 'blob', 'content': 'R'},
        {'path': 'direzione-oggi.json', 'mode': '100644', 'type': 'blob', 'content': 'A'},
        {'path': 'reparto-oggi.json', 'mode': '100644', 'type': 'blob', 'content': 'B'}]}, corpi[2]
    # senza un autore GitHub ci scrive il nome e l'email di chi ha il permesso, e il progetto e' pubblico
    assert corpi[3] == {'message': 'Dati del cruscotto', 'tree': ALBERO_NUOVO, 'parents': [],
                        'author': {'name': 'Cruscotto', 'email': 'cruscotto@example.invalid'}}, corpi[3]
    assert corpi[4] == {'sha': COMMIT, 'force': True}, corpi[4]
    agente = 'GestionaleAgende/%s (%s)' % (comune.VERSIONE, aggiornamenti.VARIANTE)
    for nome, _, _, intestazioni, corpo in finto.richieste:
        assert intestazioni.get('Authorization') == 'Bearer ' + PERMESSO, nome
        assert intestazioni.get('Accept') == 'application/vnd.github+json', nome
        assert intestazioni.get('User-Agent') == agente and agente.startswith('GestionaleAgende/'), nome
        assert 'X-GitHub-Api-Version' not in intestazioni, nome
        assert not corpo or intestazioni.get('Content-Type') == 'application/json', nome


def prova_da_zero():
    finto = github()
    assert CI.carica('organizzazione-finta', PERMESSO, {'README.md': 'R'}, da_zero=True) is None
    assert finto.chiamate() == NOMI, finto.chiamate()             # i due GET restano
    albero = json.loads(finto.richieste[2][4])
    assert albero == {'tree': [{'path': 'README.md', 'mode': '100644', 'type': 'blob', 'content': 'R'}]}, albero


def prova_errori():
    finto = github()
    for chiamata, risposta, temporaneo, testo in (
            ('GET ref', {'stato': 500}, True, CI.NON_RISPONDE_ERRORE % 500),
            ('PATCH ref', {'stato': 502}, True, CI.NON_RISPONDE_ERRORE % 502),
            ('GET ref', {'stato': 429}, True, CI.ASPETTARE),
            ('GET ref', {'stato': 403, 'intestazioni': {'retry-after': '60'}}, True, CI.ASPETTARE),
            ('GET ref', {'stato': 403, 'intestazioni': {'x-ratelimit-remaining': '0'}}, True, CI.ASPETTARE),
            ('GET ref', {'stato': 401}, False, CI.PERMESSO_RIFIUTATO),
            ('GET ref', {'stato': 403}, False, CI.PERMESSO_RIFIUTATO),
            # GitHub manda x-ratelimit-remaining con ogni risposta: con richieste rimaste e' il permesso
            ('GET ref', {'stato': 403, 'intestazioni': {'x-ratelimit-remaining': '4999'}}, False,
             CI.PERMESSO_RIFIUTATO),
            ('GET ref', {'stato': 404}, False, CI.PERMESSO_RIFIUTATO),
            # il rinvio non si segue: /altrove sarebbe registrato fra le chiamate come «altro»
            ('GET ref', {'stato': 302, 'intestazioni': {'Location': finto.radice + '/altrove'}}, False,
             CI.PERMESSO_RIFIUTATO),
            # e non si guarda nemmeno: una Location che non si legge non fa uscire niente
            *(('GET ref', {'stato': stato, 'intestazioni': {'Location': 'http://[storto'}}, False,
               CI.PERMESSO_RIFIUTATO) for stato in (301, 302, 303, 307, 308)),
            ('GET ref', {'stato': 409}, False, CI.SPAZIO_VUOTO),
            ('POST commit', {'stato': 409}, False, CI.RIFIUTA),
            ('POST albero', {'stato': 422}, False, CI.RIFIUTA),
            ('GET ref', {'stato': 418}, False, CI.RIFIUTA),
            ('GET ref', {'interrotta': True}, True, CI.NON_RISPONDE),         # finita a meta' (IncompleteRead)
            ('GET ref', {'corpo': b'{"object": {"sha": "1111'}, True, CI.NON_RISPONDE),       # JSON rotto
            ('GET ref', {'corpo': b'{"object": {}}'}, True, CI.NON_RISPONDE),                 # senza object.sha
            ('POST commit', {'corpo': b'{"message": "fatto"}'}, True, CI.NON_RISPONDE)):      # senza sha, piu' avanti
        finto.azzera()
        finto.programma[chiamata] = risposta
        esito = errore_caricamento()
        assert esito == (temporaneo, testo), (chiamata, risposta, esito)
        # nessuna chiamata dopo quella andata male, e nessuna rifatta
        assert finto.chiamate() == NOMI[:NOMI.index(chiamata) + 1], (chiamata, risposta, finto.chiamate())
    CI.ATTESA_RETE = 1                              # le pause del finto durano 2 secondi
    for risposta in ({'pausa': 2}, {'pausa_corpo': 2}):
        finto.azzera()
        finto.programma['GET ref'] = risposta
        assert errore_caricamento() == (True, CI.NON_RISPONDE), risposta
        assert finto.chiamate() == ['GET ref'], (risposta, finto.chiamate())
    with socket.create_server(('127.0.0.1', 0)) as muto:          # accetta e tace: il tempo finisce nell'handshake
        CI.API = 'https://127.0.0.1:%d' % muto.getsockname()[1]
        assert errore_caricamento() == (True, CI.NON_RISPONDE)
    CI.ATTESA_RETE = ATTESA_VERA                    # su Windows una porta chiusa si dice tale dopo un paio di secondi
    CI.API = 'https://127.0.0.1:1'                  # nessuno ascolta
    assert errore_caricamento() == (True, CI.NON_RAGGIUNGIBILE)
    finto.azzera()
    CI.API, CI.contesto_tls = finto.radice, CONTESTO_VERO      # con i certificati veri quello finto non vale
    temporaneo, testo = errore_caricamento()
    assert not temporaneo and testo.startswith('il certificato di GitHub non è valido:'), testo
    assert finto.richieste == [], 'senza un certificato valido non parte niente'


def prova_orologio():
    finto = github()
    for minuti in (11, -11):
        finto.azzera()
        finto.date_time_string = lambda m=minuti: email.utils.formatdate(time.time() + m * 60, usegmt=True)
        assert errore_caricamento() == (False, CI.OROLOGIO % 11), minuti
        assert finto.chiamate() == ['GET ref'], (minuti, finto.chiamate())         # nessuna POST
    for data in (lambda: email.utils.formatdate(time.time() + 9 * 60, usegmt=True), lambda: None,
                 lambda: 'ieri sera'):
        finto.azzera()
        finto.date_time_string = data
        assert CI.carica('organizzazione-finta', PERMESSO, FILE) is None, data()
        assert finto.chiamate() == NOMI, (data(), finto.chiamate())


def prova_date_senza_fuso():
    """Una Date senza il fuso e' in UTC: letta come ora del PC, in Italia sarebbe sbagliata di 60 o 120 minuti."""
    finto, fuso = github(), os.environ.get('TZ')
    try:
        if hasattr(time, 'tzset'):                  # su Windows non c'e': li' vale il fuso del PC
            os.environ['TZ'] = 'Europe/Rome'
            time.tzset()
        for data in (lambda: time.asctime(time.gmtime()), email.utils.formatdate):      # senza niente, o con -0000
            finto.date_time_string = data
            assert CI.carica('organizzazione-finta', PERMESSO, FILE) is None, data()
        finto.date_time_string = lambda: email.utils.formatdate(time.time() - 11 * 60)
        assert errore_caricamento() == (False, CI.OROLOGIO % 11)
    finally:
        os.environ.pop('TZ', None)
        if fuso is not None:
            os.environ['TZ'] = fuso
        if hasattr(time, 'tzset'):
            time.tzset()


def prova_scadenza():
    finto = github()
    oggi = date.today()
    d = oggi + timedelta(days=80)
    for valore, attesa in (('%s 10:00:00 +0100' % d, d), ('%s 09:00:00 UTC' % d, d),
                           ('%s 23:30:00 -0500' % d, d),                   # il giorno scritto, senza conti di fuso
                           ('%s 10:00:00 +0100' % (oggi - timedelta(days=1)), None),
                           ('%s 10:00:00 +0100' % (oggi + timedelta(days=368)), None),
                           ('fra tre mesi', None), ('%d-02-30 10:00:00 UTC' % d.year, None), (None, None)):
        finto.azzera()
        if valore is not None:
            finto.programma['GET ref'] = {'intestazioni': {'GitHub-Authentication-Token-Expiration': valore}}
        scadenza = CI.carica('organizzazione-finta', PERMESSO, FILE)
        assert scadenza == attesa and type(scadenza) is type(attesa), (valore, scadenza)
    finto.azzera()                                  # la scadenza si legge dalla prima risposta, non dalle altre
    finto.programma['PATCH ref'] = {'intestazioni': {'GitHub-Authentication-Token-Expiration': '%s 10:00:00 UTC' % d}}
    assert CI.carica('organizzazione-finta', PERMESSO, FILE) is None


def prova_solo_https():
    github()                                        # per il registro catturato
    CI.API = 'http://127.0.0.1:1'
    vera, connessioni = socket.create_connection, []
    socket.create_connection = lambda *a, **k: connessioni.append(a) or vera(*a, **k)
    try:
        testo = errore(ValueError, CI.carica, 'organizzazione-finta', PERMESSO, FILE)
    finally:
        socket.create_connection = vera
    assert testo is not None and PERMESSO not in testo, testo
    assert connessioni == [], 'una connessione prima del controllo'


def prova_permesso_mai_fuori():
    finto = github()
    logging.getLogger('gestionale').debug('riga di prova')         # il registro si cattura davvero
    rinvio = {'stato': 302, 'intestazioni': {'Location': finto.radice + '/altrove'}}
    for chiamata, risposta in (('GET ref', {'stato': 401}), ('PATCH ref', {'stato': 500}),
                               ('GET ref', {'corpo': b'{'}), ('GET ref', rinvio)):
        finto.azzera()
        finto.programma[chiamata] = risposta
        errore_caricamento()
    # un permesso con un a capo: http.client lo scriverebbe nel suo errore; non parte, con il testo di sempre
    finto.azzera()
    assert errore_caricamento(PERMESSO + '\n') == (False, CI.PERMESSO_RIFIUTATO)
    assert finto.richieste == [], finto.chiamate()
    CI.contesto_tls = CONTESTO_VERO
    errore_caricamento()                            # il certificato non fidato
    CI.API = 'https://127.0.0.1:1'
    errore_caricamento()                            # la porta chiusa
    assert 'riga di prova' in '\n'.join(CATTURA.righe), 'il registro non si cattura'
    fuori = [t for t in CATTURA.righe + TESTI if PERMESSO in t]
    assert not fuori, fuori


# ===================================================================== il lavoro in sottofondo
SOLO_OGGI = ['README.md', 'direzione-oggi.json', 'reparto-oggi.json']
CON_STORICO = ['README.md', 'direzione-oggi.json', 'direzione-storico.json', 'reparto-oggi.json',
               'reparto-storico.json']
NUOVO = PERMESSO + '_nuovo'                     # un permesso nuovo, finto anche lui


def ora(h, m=0, giorno=11):
    """Un'ora di dicembre 2026: di venerdi 11, se non si dice il giorno."""
    return datetime(2026, 12, giorno, h, m)


def voce(quando, esito='inviati oggi', riuscito=True):
    """Una voce del registro degli invii."""
    return {'ora': quando.strftime('%Y-%m-%dT%H:%M'), 'esito': esito, 'riuscito': riuscito}


def mondo():
    """Un database nuovo con il cruscotto acceso; la sua fabbrica di sessioni, come quella del programma. Centro Nord
    e Centro Sud aperte da lunedi a sabato dalle 8 alle 20: mandano dalle 7:30 alle 20:30, ogni mezz'ora. In Centro
    Nord l'Ambulatorio 1, con una visita di oggi alle 9 della paziente Trappola Fittizia. L'organizzazione, il
    permesso e le due chiavi sono quelli finti: la Direzione alla generazione 1, il Reparto alla 2."""
    _n[0] += 1
    fabbrica = modelli.crea_sessione('sqlite:///' + os.path.join(PROVVISORIA, 'db_%d.db' % _n[0]))
    s = fabbrica()
    nord = modelli.Struttura(nome='Centro Nord')
    s.add_all([nord, modelli.Struttura(nome='Centro Sud')])
    s.flush()
    stanza, medico = modelli.Risorsa(nome='Ambulatorio 1', struttura_id=nord.id), modelli.Operatore(cognome='Fintini')
    paziente = modelli.Paziente(cognome='Trappola', nome='Fittizia')
    s.add_all([stanza, medico, paziente])
    s.flush()
    s.add(modelli.Appuntamento(risorsa_id=stanza.id, operatore_id=medico.id, paziente_id=paziente.id, inizio=ora(9),
                               fine=ora(9, 30), stato='ARRIVATO', note='Trappola Fittizia'))
    for chiave, valore in (('acceso', '1'), ('org', 'organizzazione-finta'),
                           ('permesso', cruscotto_busta.proteggi(PERMESSO)),
                           ('chiave_direzione', cruscotto_busta.proteggi(cruscotto_busta.testo_chiave(CHIAVE))),
                           ('generazione_direzione', '1'),
                           ('chiave_reparto', cruscotto_busta.proteggi(cruscotto_busta.testo_chiave(ALTRA))),
                           ('generazione_reparto', '2')):
        modelli.scrivi_impostazione(s, 'cruscotto_' + chiave, valore)
    s.commit()
    s.close()
    return fabbrica


def con_sessione(fabbrica, f, *argomenti):
    """f(sessione, *argomenti) in una sessione nuova, chiusa dopo."""
    s = fabbrica()
    try:
        return f(s, *argomenti)
    finally:
        s.close()


def impostazione(fabbrica, chiave):
    """L'impostazione cruscotto_<chiave>, com'e' nel database."""
    return con_sessione(fabbrica, modelli.leggi_impostazione, 'cruscotto_' + chiave)


def imposta(fabbrica, **valori):
    """Scrive le impostazioni cruscotto_<chiave>, con un commit."""
    s = fabbrica()
    try:
        for chiave, valore in valori.items():
            modelli.scrivi_impostazione(s, 'cruscotto_' + chiave, valore)
        s.commit()
    finally:
        s.close()


def caricati(finto):
    """I nomi dei file di ogni caricamento arrivato fino all'albero, in ordine."""
    return [[f['path'] for f in json.loads(corpo)['tree']] for nome, _, _, _, corpo in finto.richieste
            if nome == 'POST albero']


def giri(finto):
    """Quanti caricamenti sono cominciati: ognuno comincia leggendo dove sta main."""
    return finto.chiamate().count('GET ref')


def prova_aspetta_il_primo_orario():
    fabbrica, finto = mondo(), github()
    CI._azzera()
    dopo = CI.passo(fabbrica, ora(10, 10))
    assert ora(10, 10) < dopo <= ora(10, 30) and finto.richieste == [], (dopo, finto.chiamate())
    assert CI.passo(fabbrica, ora(10, 30)) == ora(11) and caricati(finto) == [CON_STORICO], caricati(finto)
    CI.passo(fabbrica, ora(10, 31))
    assert caricati(finto) == [CON_STORICO], caricati(finto)
    CI.passo(fabbrica, ora(11))
    assert caricati(finto) == [CON_STORICO, SOLO_OGGI], caricati(finto)
    assert con_sessione(fabbrica, CI.registro) == [voce(ora(11)), voce(ora(10, 30), 'inviati oggi e storico')]
    assert (impostazione(fabbrica, 'ultimo_ok'), impostazione(fabbrica, 'storico_del'), impostazione(
        fabbrica, 'errore')) == ('2026-12-11T11:00', '2026-12-11', '')


def prova_orari_persi():
    fabbrica, finto = mondo(), github()
    CI._azzera()
    CI.passo(fabbrica, ora(10, 10))
    CI.passo(fabbrica, ora(10, 30))
    # il PC spento dalle 10:31 alle 12:05: gli orari delle 11, delle 11:30 e delle 12 non si recuperano
    assert CI.passo(fabbrica, ora(12, 5)) == ora(12, 30) and giri(finto) == 1, finto.chiamate()
    CI.passo(fabbrica, ora(12, 30))
    assert giri(finto) == 2, finto.chiamate()
    # un orario si fa ancora con 2 minuti di ritardo, non con 3
    CI.passo(fabbrica, ora(13, 2))
    assert giri(finto) == 3, finto.chiamate()
    CI.passo(fabbrica, ora(13, 33))
    assert giri(finto) == 3, finto.chiamate()


def prova_orologio_indietro():
    fabbrica, finto = mondo(), github()
    CI._azzera()
    CI.passo(fabbrica, ora(10, 10))
    CI.passo(fabbrica, ora(10, 30))
    # l'orologio torna indietro alle 9: si riparte dal primo orario dopo adesso, senza rifare quelli gia' passati
    assert CI.passo(fabbrica, ora(9)) == ora(9, 30) and giri(finto) == 1, finto.chiamate()
    CI.passo(fabbrica, ora(9, 30))
    CI.passo(fabbrica, ora(9, 31))
    assert giri(finto) == 2, finto.chiamate()


def prova_riprova():
    fabbrica, finto = mondo(), github()
    CI._azzera()
    finto.programma['GET ref'] = {'stato': 500}             # GitHub non risponde fino alle 11
    CI.passo(fabbrica, ora(10, 10))
    assert CI.passo(fabbrica, ora(10, 30)) == ora(10, 32) and giri(finto) == 1, finto.chiamate()
    for minuto, attesi in ((31, 1), (32, 2), (33, 2), (39, 2), (40, 3), (41, 3), (50, 3), (59, 3)):
        CI.passo(fabbrica, ora(10, minuto))
        assert giri(finto) == attesi, (minuto, finto.chiamate())
    assert impostazione(fabbrica, 'errore') == '', 'un errore che passa da solo non blocca'
    finto.programma.clear()
    CI.passo(fabbrica, ora(11))
    assert giri(finto) == 4 and caricati(finto) == [CON_STORICO], caricati(finto)
    # una riprova riuscita toglie quella dopo
    finto.programma['GET ref'] = {'stato': 500}
    CI.passo(fabbrica, ora(11, 30))
    finto.programma.clear()
    CI.passo(fabbrica, ora(11, 32))
    CI.passo(fabbrica, ora(11, 40))
    assert giri(finto) == 6, finto.chiamate()
    # 401: niente riprove, si riprova all'orario dopo; un giro riuscito toglie l'errore
    fabbrica, finto = mondo(), github()
    CI._azzera()
    finto.programma['GET ref'] = {'stato': 401}
    CI.passo(fabbrica, ora(10, 10))
    assert CI.passo(fabbrica, ora(10, 30)) == ora(11) and giri(finto) == 1, finto.chiamate()
    assert impostazione(fabbrica, 'errore') == CI.PERMESSO_RIFIUTATO, impostazione(fabbrica, 'errore')
    CI.passo(fabbrica, ora(10, 32))
    CI.passo(fabbrica, ora(10, 40))
    assert giri(finto) == 1, finto.chiamate()
    finto.programma.clear()
    CI.passo(fabbrica, ora(11))
    assert giri(finto) == 2 and caricati(finto) == [CON_STORICO], caricati(finto)
    assert impostazione(fabbrica, 'errore') == '', impostazione(fabbrica, 'errore')
    # una riprova che trova un errore che blocca toglie quella dopo
    finto.programma['GET ref'] = {'stato': 500}
    CI.passo(fabbrica, ora(11, 30))
    finto.programma['GET ref'] = {'stato': 401}
    assert CI.passo(fabbrica, ora(11, 32)) == ora(12) and giri(finto) == 4, finto.chiamate()
    CI.passo(fabbrica, ora(11, 40))
    assert giri(finto) == 4, finto.chiamate()


def prova_riprove_a_mano():
    """Un invio chiesto a mano si comporta come uno a orario: se l'errore passa da solo le riprove, se no nessuna."""
    fabbrica, finto = mondo(), github()
    CI._azzera()
    finto.programma['GET ref'] = {'stato': 500}
    assert CI.chiedi_invio(ora(10, 5)) is True
    assert CI.passo(fabbrica, ora(10, 5)) == ora(10, 7) and giri(finto) == 1, finto.chiamate()
    for minuto, attesi in ((6, 1), (7, 2), (8, 2), (15, 3), (16, 3), (29, 3)):
        CI.passo(fabbrica, ora(10, minuto))
        assert giri(finto) == attesi, (minuto, finto.chiamate())
    # riuscito, o con un errore che blocca: le riprove dell'orario di prima non mandano una volta in piu'
    for ore, programma_ in ((10, {}), (11, {'GET ref': {'stato': 401}})):
        finto.programma = {'GET ref': {'stato': 500}}
        assert CI.passo(fabbrica, ora(ore, 30)) == ora(ore, 32), finto.chiamate()
        finto.programma = programma_
        assert CI.chiedi_invio(ora(ore, 31)) is True
        prima = giri(finto)
        assert CI.passo(fabbrica, ora(ore, 31)) == ora(ore + 1) and giri(finto) == prima + 1, finto.chiamate()
        for minuto in (32, 40):
            CI.passo(fabbrica, ora(ore, minuto))
        assert giri(finto) == prima + 1, (ore, finto.chiamate())
    # il passo arriva quando le riprove sono scadute tutte e due (il PC dormiva): vale l'ultima, di un minuto fa
    finto.programma = {'GET ref': {'stato': 500}}
    CI.passo(fabbrica, ora(12))
    prima = giri(finto)
    CI.passo(fabbrica, ora(12, 11))
    assert giri(finto) == prima + 1, finto.chiamate()
    # chiesto proprio all'ora di uno a orario parte una volta; chiesto di nuovo, le riprove sono solo le sue
    prima = giri(finto)
    assert CI.chiedi_invio(ora(14)) is True
    assert CI.passo(fabbrica, ora(14)) == ora(14, 2) and giri(finto) == prima + 1, finto.chiamate()
    CI.passo(fabbrica, ora(14, 2))
    assert CI.chiedi_invio(ora(14, 5)) is True
    assert CI.passo(fabbrica, ora(14, 5)) == ora(14, 7) and giri(finto) == prima + 3, finto.chiamate()
    for minuto in range(6, 30):
        CI.passo(fabbrica, ora(14, minuto))
    assert giri(finto) == prima + 5, finto.chiamate()


def prova_storico():
    fabbrica, finto = mondo(), github()
    CI._azzera()
    CI.passo(fabbrica, ora(10, 10))
    CI.passo(fabbrica, ora(10, 30))
    CI.passo(fabbrica, ora(7, giorno=12))
    CI.passo(fabbrica, ora(7, 30, giorno=12))                # il primo giro di sabato rimanda lo storico
    CI.passo(fabbrica, ora(8, giorno=12))
    assert caricati(finto) == [CON_STORICO, CON_STORICO, SOLO_OGGI], caricati(finto)
    # «Manda adesso»: il passo dopo manda subito «oggi» e lo storico, anche fuori dagli orari
    assert CI.chiedi_invio(ora(8, 10, giorno=12)) is True
    CI.passo(fabbrica, ora(8, 10, giorno=12))
    assert caricati(finto)[3:] == [CON_STORICO], caricati(finto)
    assert CI.chiedi_invio(ora(8, 11, giorno=12)) is False, 'due richieste in due minuti'
    CI.passo(fabbrica, ora(8, 11, giorno=12))
    assert giri(finto) == 4, finto.chiamate()
    # da spento la richiesta si butta: acceso dopo, nessun giro fino al primo orario
    imposta(fabbrica, acceso='0')
    assert CI.chiedi_invio(ora(8, 12, giorno=12)) is True
    CI.passo(fabbrica, ora(8, 12, giorno=12))
    imposta(fabbrica, acceso='1')
    for minuto in (13, 20, 29):
        CI.passo(fabbrica, ora(8, minuto, giorno=12))
    assert giri(finto) == 4, finto.chiamate()
    CI.passo(fabbrica, ora(8, 30, giorno=12))
    assert caricati(finto)[4:] == [SOLO_OGGI], caricati(finto)
    # «Manda adesso» non riuscito: la riprova rimanda anche lo storico, che oggi era gia' partito
    finto.programma['GET ref'] = {'stato': 500}
    assert CI.chiedi_invio(ora(8, 40, giorno=12)) is True
    CI.passo(fabbrica, ora(8, 40, giorno=12))
    finto.programma.clear()
    CI.passo(fabbrica, ora(8, 42, giorno=12))
    assert caricati(finto)[5:] == [CON_STORICO], caricati(finto)


def prova_buste_giuste():
    from cryptography.exceptions import InvalidTag
    fabbrica, finto = mondo(), github()
    CI._azzera()
    CI.passo(fabbrica, ora(10, 10))
    CI.passo(fabbrica, ora(10, 30))
    caricato = {f['path']: f['content'] for f in json.loads(finto.richieste[2][4])['tree']}
    assert sorted(caricato) == CON_STORICO and caricato['README.md'] == CI.README, sorted(caricato)
    pacchetti = {}
    for nome in CON_STORICO[1:]:
        pubblico, tipo = nome[:-len('.json')].split('-')
        chiave, altra, generazione = (CHIAVE, ALTRA, 1) if pubblico == 'direzione' else (ALTRA, CHIAVE, 2)
        intestazione, chiaro = apri_busta(caricato[nome], chiave)
        assert intestazione == ('{"formato":"cruscotto-busta-aes/1","pubblico":"%s","generazione":%d,"file":"%s"}'
                                % (pubblico, generazione, tipo)).encode('ascii'), (nome, intestazione)
        assert errore(InvalidTag, apri_busta, caricato[nome], altra) is not None, nome + ': si apre con l\'altra chiave'
        pacchetti[nome] = json.loads(chiaro)
        assert pacchetti[nome]['creato'] == '2026-12-11T10:30' and CO.controlla_pacchetto(pacchetti[nome]) == [], nome
    assert pacchetti['direzione-oggi.json'] == pacchetti['reparto-oggi.json'], 'due pacchetti «oggi» diversi'
    assert pacchetti['direzione-storico.json']['pubblico'] == 'direzione'
    assert pacchetti['reparto-storico.json']['pubblico'] == 'reparto'
    reparto, direzione = (json.dumps(pacchetti[x + '-storico.json']) for x in ('reparto', 'direzione'))
    assert '"incassi"' not in reparto and '"incassi_metodo"' not in reparto, 'incassi nello storico del Reparto'
    assert '"incassi"' in direzione and '"incassi_metodo"' in direzione, 'la prova è a vuoto'


def prova_storico_una_volta():
    """Un giro fa lo storico una volta sola, per la Direzione: quello del Reparto e' lo stesso senza gli incassi."""
    fabbrica, finto = mondo(), github()
    fatti, vero = [], CO.pacchetto_storico

    def conta(s, adesso, pubblico):
        fatti.append(pubblico)
        return vero(s, adesso, pubblico)
    CO.pacchetto_storico = conta
    CI._azzera()
    try:
        CI.passo(fabbrica, ora(10, 10))
        CI.passo(fabbrica, ora(10, 30))
    finally:
        CO.pacchetto_storico = vero
    assert caricati(finto) == [CON_STORICO] and fatti == ['direzione'], (caricati(finto), fatti)
    caricato = {f['path']: f['content'] for f in json.loads(finto.richieste[2][4])['tree']}
    direzione, reparto = (json.loads(apri_busta(caricato[pubblico + '-storico.json'], chiave)[1])
                          for pubblico, chiave in (('direzione', CHIAVE), ('reparto', ALTRA)))
    assert reparto['pubblico'] == 'reparto' and 'incass' not in json.dumps(reparto), 'incassi nello storico del Reparto'
    assert 'incass' in json.dumps(direzione) and reparto == CO.per_reparto(direzione), 'due storici diversi'


def prova_lucchetto():
    fabbrica, finto = mondo(), github()
    CI._azzera()
    s = fabbrica()
    nord = s.scalars(select(modelli.Struttura).where(modelli.Struttura.nome == 'Centro Nord')).one()
    studio = modelli.Risorsa(nome='Studio', struttura_id=nord.id)    # una stanza nuova: il giro scrive il suo numero
    s.add(studio)
    s.commit()
    studio_id = studio.id
    s.close()
    libero = []

    def prova_il_lucchetto():                   # nel filo del GitHub finto, mentre il giro aspetta la risposta
        preso = A.LUCCHETTO.acquire(blocking=False)
        if preso:
            A.LUCCHETTO.release()
        libero.append(preso)
    finto.programma['POST albero'] = {'prima': prova_il_lucchetto}
    chiuso = {}                                 # {impostazione scritta dal giro: il lucchetto era chiuso}

    def scrivi(s, chiave, valore):
        chiuso[chiave] = A.LUCCHETTO.locked()
        scrivi_vera(s, chiave, valore)
    vero, scrivi_vera = CI._lucchetto, modelli.scrivi_impostazione
    CI._lucchetto, modelli.scrivi_impostazione = A.LUCCHETTO, scrivi
    try:
        CI.passo(fabbrica, ora(10, 10))
        filo = threading.Thread(target=CI.passo, args=(fabbrica, ora(10, 30)), daemon=True)
        filo.start()
        filo.join(20)
        assert not filo.is_alive(), 'passo non finisce in 20 secondi: il lucchetto chiuso due volte'
    finally:
        CI._lucchetto, modelli.scrivi_impostazione = vero, scrivi_vera
    assert libero == [True], 'il lucchetto del programma è chiuso mentre si carica'
    assert {'cruscotto_stanze', 'cruscotto_ultimo_ok', 'cruscotto_invii'} <= set(chiuso), chiuso
    assert all(chiuso.values()), chiuso
    assert caricati(finto) == [CON_STORICO], caricati(finto)
    assert str(studio_id) in json.loads(impostazione(fabbrica, 'stanze')), impostazione(fabbrica, 'stanze')


def prova_chiave_cambiata():
    fabbrica, finto = mondo(), github()
    CI._azzera()
    cambiata = []

    def configura():                            # «Cambia la chiave» della Direzione, mentre il giro carica
        s = fabbrica()
        try:
            with A.LUCCHETTO:
                cambiata.append(cruscotto_busta.cambia_chiave(s, 'direzione'))
                modelli.scrivi_impostazione(s, 'cruscotto_storico_del', '')
                s.commit()
        finally:
            s.close()
    finto.programma['PATCH ref'] = {'prima': configura}
    CI.passo(fabbrica, ora(10, 10))
    CI.passo(fabbrica, ora(10, 30))
    assert cambiata == [2] and caricati(finto) == [CON_STORICO], (cambiata, caricati(finto))
    assert con_sessione(fabbrica, CI.registro) == [voce(ora(10, 30), 'inviati oggi e storico')]
    assert impostazione(fabbrica, 'storico_del') == '', 'lo storico con la chiave vecchia conta come mandato'
    # il giro dopo rimanda lo storico, con la chiave nuova
    finto.programma.clear()
    CI.passo(fabbrica, ora(11))
    assert caricati(finto)[1:] == [CON_STORICO], caricati(finto)
    ultimo = {f['path']: f['content'] for f in json.loads([r for r in finto.richieste if r[0] == 'POST albero'][-1][4])
              ['tree']}
    assert json.loads(da_b64u(json.loads(ultimo['direzione-storico.json'])['intestazione']))['generazione'] == 2


def prova_controlli_niente_parte():
    fabbrica, finto = mondo(), github()
    CI._azzera()
    prima, vero = len(CATTURA.righe), CO.controlla_pacchetto
    # piu' di cinque messaggi: nel registro ci vanno tutti, e' l'unico posto dove si leggono
    sbagliati = ['Centro Nord, giorno %d: numeri di prova che non tornano' % n for n in range(1, 8)]
    CO.controlla_pacchetto = lambda p: sbagliati if p.get('pubblico') == 'reparto' else vero(p)
    try:
        CI.passo(fabbrica, ora(10, 10))
        CI.passo(fabbrica, ora(10, 30))
    finally:
        CO.controlla_pacchetto = vero
    assert finto.richieste == [], finto.chiamate()
    assert con_sessione(fabbrica, CI.stato, ora(10, 30)) == ('errore', CI.BLOCCATO % CI.CONTROLLI)
    assert con_sessione(fabbrica, CI.registro) == [voce(ora(10, 30), CI.CONTROLLI, False)]
    righe = '\n'.join(CATTURA.righe[prima:])
    assert [m for m in sbagliati if m not in righe] == [], CATTURA.righe[prima:]
    assert 'cruscotto online, storico reparto: numeri che non tornano (7 in tutto): ' in righe, CATTURA.righe[prima:]


def prova_guasto():
    fabbrica, finto = mondo(), github()
    CI._azzera()
    prima, vero = len(CATTURA.righe), CO.pacchetto_controllato

    def rotto(*argomenti):
        raise RuntimeError('guasto di prova')
    CO.pacchetto_controllato = rotto
    try:
        CI.passo(fabbrica, ora(10, 10))
        assert CI.passo(fabbrica, ora(10, 30)) == ora(11)
    finally:
        CO.pacchetto_controllato = vero
    assert finto.richieste == [], finto.chiamate()
    assert impostazione(fabbrica, 'errore') == CI.GUASTO, impostazione(fabbrica, 'errore')
    assert con_sessione(fabbrica, CI.registro) == [voce(ora(10, 30), CI.GUASTO, False)]
    assert any('cruscotto online: giro non riuscito' in r for r in CATTURA.righe[prima:]), CATTURA.righe[prima:]
    # un giro che si rompe del tutto (non si scrive nemmeno l'errore): passo finisce, e l'orario non si rifa'
    rotti, giro = [], CI._giro

    def rotto_del_tutto(fabbrica, adesso, storico):
        rotti.append(adesso.strftime('%H:%M'))
        raise RuntimeError('guasto di prova anche nello scrivere')
    CI._giro = rotto_del_tutto
    try:
        assert CI.passo(fabbrica, ora(11)) == ora(11, 1)
        CI.passo(fabbrica, ora(11, 1))
    finally:
        CI._giro = giro
    assert len(rotti) == 1, rotti


def prova_errore_dopo_spegni():
    """«Spegni» arriva mentre il giro lavora: il suo errore resta nel registro degli invii, non sulla pagina. Quello che
    spegne il cruscotto da solo ci resta: prova_giro_senza_cryptography."""
    vero = CO.pacchetto_controllato

    def non_torna(*argomenti):
        return vero(*argomenti)[0], ['numeri di prova che non tornano']

    def rotto(*argomenti):
        raise RuntimeError('guasto di prova')
    for testo, pacchetto in ((CI.PERMESSO_RIFIUTATO, vero), (CI.CONTROLLI, non_torna), (CI.GUASTO, rotto)):
        fabbrica, finto = mondo(), github()
        CI._azzera()
        C = programma(fabbrica)
        finto.programma['GET ref'] = {'stato': 401}

        def mentre(*argomenti):
            dice(C, 'spegni')
            return pacchetto(*argomenti)
        CO.pacchetto_controllato = mentre
        try:
            CI.passo(fabbrica, ora(10, 10))
            CI.passo(fabbrica, ora(10, 30))
        finally:
            CO.pacchetto_controllato = vero
        assert con_sessione(fabbrica, CI.registro) == [voce(ora(10, 30), testo, False)], testo
        assert con_sessione(fabbrica, CI.stato, ora(10, 31)) == ('spento', CI.SPENTO), testo


# nel piano e' prova_senza_cryptography, come quella della busta piu' sopra: con lo stesso nome la sostituirebbe
def prova_giro_senza_cryptography():
    fabbrica, finto = mondo(), github()
    CI._azzera()
    vero = cruscotto_busta.disponibile
    cruscotto_busta.disponibile = lambda: False
    try:
        CI.passo(fabbrica, ora(10, 10))
        CI.passo(fabbrica, ora(10, 30))
    finally:
        cruscotto_busta.disponibile = vero
    assert finto.richieste == [], finto.chiamate()
    assert impostazione(fabbrica, 'acceso') == '0'
    assert con_sessione(fabbrica, CI.stato, ora(10, 30)) == ('errore', CI.SPENTO_ERRORE % cruscotto_busta.NON_PARTE)


# nel piano e' prova_segreti_illeggibili, come quella della busta piu' sopra: con lo stesso nome la sostituirebbe
def prova_giro_segreti_illeggibili():
    fabbrica, finto = mondo(), github()
    CI._azzera()
    chiave = impostazione(fabbrica, 'chiave_direzione')
    CI.passo(fabbrica, ora(10, 10))
    for adesso, valori, testo in (
            (ora(10, 30), {'chiave_direzione': 'dpapi:AAAA'}, cruscotto_busta.CHIAVI_ILLEGGIBILI),
            (ora(11), {'chiave_direzione': chiave, 'chiave_reparto': ''}, cruscotto_busta.CHIAVI_ILLEGGIBILI),
            (ora(11, 30), {'chiave_reparto': cruscotto_busta.proteggi(cruscotto_busta.testo_chiave(ALTRA)),
                           'permesso': 'dpapi:AAAA'}, cruscotto_busta.PERMESSO_ILLEGGIBILE)):
        imposta(fabbrica, **valori)
        assert CI.passo(fabbrica, adesso) > adesso      # nessuna eccezione esce da passo
        assert con_sessione(fabbrica, CI.registro)[0] == voce(adesso, testo, False), valori
        assert impostazione(fabbrica, 'errore') == testo, valori
    # su Windows un permesso «chiaro:» (di un database fatto fuori da Windows) non si legge
    imposta(fabbrica, permesso='chiaro:' + base64.b64encode(PERMESSO.encode('ascii')).decode('ascii'))
    piattaforma = sys.platform
    try:
        sys.platform = 'win32'
        assert CI.passo(fabbrica, ora(12)) > ora(12)
    finally:
        sys.platform = piattaforma
    assert con_sessione(fabbrica, CI.registro)[0] == voce(ora(12), cruscotto_busta.PERMESSO_ILLEGGIBILE, False)
    assert finto.richieste == [], finto.chiamate()


def prova_togli():
    fabbrica, finto = mondo(), github()
    CI._azzera()
    stato = lambda adesso: con_sessione(fabbrica, CI.stato, adesso)       # noqa: E731
    # spento, con il segno: una carica da zero con il solo README
    imposta(fabbrica, acceso='0', togli='1', storico_del='2026-12-11', ultimo_ok='2026-12-11T10:00')
    assert CI.passo(fabbrica, ora(10, 10)) == ora(10, 11)
    assert finto.chiamate() == NOMI and json.loads(finto.richieste[2][4]) == {'tree': [
        {'path': 'README.md', 'mode': '100644', 'type': 'blob', 'content': CI.README}]}, finto.chiamate()
    assert (impostazione(fabbrica, 'togli'), impostazione(fabbrica, 'storico_del')) == ('', '')
    assert con_sessione(fabbrica, CI.registro)[0] == voce(ora(10, 10), 'dati tolti da internet')
    # l'ultimo invio riuscito non vale piu': riacceso, lo stato dice quando parte il primo
    assert impostazione(fabbrica, 'ultimo_ok') == '', impostazione(fabbrica, 'ultimo_ok')
    imposta(fabbrica, acceso='1')
    assert stato(ora(10, 11)) == ('bene', CI.PRIMO_INVIO % ('11/12', '10:30')), stato(ora(10, 11))
    imposta(fabbrica, acceso='0')
    CI.passo(fabbrica, ora(10, 11))
    assert giri(finto) == 1, 'tolti due volte'
    # lo spazio dei dati vuoto (409 al primo GET): non c'e' niente da togliere, va bene lo stesso
    finto.azzera()
    finto.programma['GET ref'] = {'stato': 409}
    imposta(fabbrica, togli='1', storico_del='2026-12-11')
    CI.passo(fabbrica, ora(10, 20))
    assert finto.chiamate() == ['GET ref'], finto.chiamate()
    assert (impostazione(fabbrica, 'togli'), impostazione(fabbrica, 'storico_del')) == ('', '')
    assert con_sessione(fabbrica, CI.registro)[0] == voce(ora(10, 20), 'dati tolti da internet')
    # 500: il segno resta, si riprova dopo 10 minuti e non prima
    finto.azzera()
    finto.programma['GET ref'] = {'stato': 500}
    imposta(fabbrica, togli='1')
    CI.passo(fabbrica, ora(11))
    assert stato(ora(11)) == ('errore', CI.NON_TOLTI % (CI.NON_RISPONDE_ERRORE % 500)), stato(ora(11))
    CI.passo(fabbrica, ora(11, 9))
    assert giri(finto) == 1 and impostazione(fabbrica, 'togli') == '1', finto.chiamate()
    CI.passo(fabbrica, ora(11, 10))
    assert giri(finto) == 2, finto.chiamate()
    # 401: il segno resta, nessuna richiesta per un'ora; una subito dopo un permesso nuovo salvato
    finto.programma['GET ref'] = {'stato': 401}
    CI.passo(fabbrica, ora(11, 20))
    assert giri(finto) == 3 and impostazione(fabbrica, 'togli') == '1', finto.chiamate()
    assert stato(ora(11, 20)) == ('errore', CI.NON_TOLTI % CI.PERMESSO_RIFIUTATO), stato(ora(11, 20))
    CI.passo(fabbrica, ora(12, 19))
    assert giri(finto) == 3, finto.chiamate()
    finto.programma.clear()
    imposta(fabbrica, permesso=cruscotto_busta.proteggi(NUOVO))
    CI.passo(fabbrica, ora(12, 19))
    assert giri(finto) == 4 and finto.richieste[-1][3].get('Authorization') == 'Bearer ' + NUOVO, finto.chiamate()
    assert impostazione(fabbrica, 'togli') == '' and stato(ora(12, 19)) == ('spento', CI.SPENTO), stato(ora(12, 19))
    # un permesso che non si legge: l'errore, il segno resta, nessuna richiesta
    imposta(fabbrica, togli='1', permesso='dpapi:AAAA')
    CI.passo(fabbrica, ora(12, 30))
    assert giri(finto) == 4 and impostazione(fabbrica, 'togli') == '1', finto.chiamate()
    assert stato(ora(12, 30)) == ('errore', CI.NON_TOLTI % cruscotto_busta.PERMESSO_ILLEGGIBILE), stato(ora(12, 30))
    # senza organizzazione, o senza permesso, non e' mai partito niente: il segno si toglie, nessuna richiesta
    for minuto, senza in ((31, {'org': ''}), (32, {'org': 'organizzazione-finta', 'permesso': ''})):
        imposta(fabbrica, togli='1', **senza)
        CI.passo(fabbrica, ora(12, minuto))
        assert giri(finto) == 4 and impostazione(fabbrica, 'togli') == '', (senza, finto.chiamate())
        assert con_sessione(fabbrica, CI.registro)[0] == voce(ora(12, minuto), 'niente da togliere'), senza


def prova_togli_guasto():
    """Un errore inatteso mentre si tolgono i dati si dice, come in un giro; si riprova dopo un'ora."""
    fabbrica, finto = mondo(), github()
    CI._azzera()
    imposta(fabbrica, acceso='0', togli='1')
    prima, vero = len(CATTURA.righe), CI.carica

    def rotto(*argomenti, **opzioni):
        raise RuntimeError('guasto di prova')
    CI.carica = rotto
    try:
        CI.passo(fabbrica, ora(10, 10))
    finally:
        CI.carica = vero
    assert leggi(fabbrica, 'togli', 'errore') == ['1', CI.GUASTO], leggi(fabbrica, 'togli', 'errore')
    assert con_sessione(fabbrica, CI.registro) == [voce(ora(10, 10), CI.GUASTO, False)]
    assert con_sessione(fabbrica, CI.stato, ora(10, 11)) == ('errore', CI.NON_TOLTI % CI.GUASTO)
    assert any('RuntimeError: guasto di prova' in r for r in CATTURA.righe[prima:]), CATTURA.righe[prima:]
    CI.passo(fabbrica, ora(11, 9))
    assert finto.richieste == [], finto.chiamate()
    CI.passo(fabbrica, ora(11, 10))
    assert giri(finto) == 1 and leggi(fabbrica, 'togli', 'errore') == ['', ''], finto.chiamate()


def prova_togli_esito_di_prima():
    """Mentre si tolgono i dati da Configura cambia qualcosa: l'errore di prima non vale piu', la voce c'e'."""
    nuovo = cruscotto_busta.proteggi(NUOVO)
    for cambia, errore_ in (({}, CI.PERMESSO_RIFIUTATO), ({'org': 'organizzazione-finta-2'}, ''),
                            ({'permesso': nuovo}, ''), ({'togli': '', 'acceso': '1'}, '')):
        fabbrica, finto = mondo(), github()
        CI._azzera()
        imposta(fabbrica, acceso='0', togli='1')
        finto.programma['GET ref'] = {'stato': 401, 'prima': lambda: imposta(fabbrica, **cambia)}
        CI.passo(fabbrica, ora(10, 10))
        assert giri(finto) == 1 and impostazione(fabbrica, 'errore') == errore_, (list(cambia), finto.chiamate())
        assert con_sessione(fabbrica, CI.registro) == [voce(ora(10, 10), CI.PERMESSO_RIFIUTATO, False)], list(cambia)


def prova_registro():
    fabbrica, finto = mondo(), github()
    CI._azzera()
    orari = con_sessione(fabbrica, CO.orari, date(2026, 12, 11))
    CI.passo(fabbrica, ora(7))
    for t in orari[:25]:
        CI.passo(fabbrica, t)
    assert giri(finto) == 25, finto.chiamate()
    assert con_sessione(fabbrica, CI.registro) == [voce(t) for t in reversed(orari[5:25])], \
        con_sessione(fabbrica, CI.registro)
    # un registro rovinato vale come vuoto, con una riga senza il valore; la voce dopo lo riscrive
    for rotto in ('non è JSON', '{"ora": "2026-12-11T10:30"}', '[{"ora": "2026-12-11T10:30", "esito": "x"}]',
                  '[{"ora": "ieri", "esito": "x", "riuscito": true}]',
                  '[{"ora": "2026-12-11T10:30", "esito": "x", "riuscito": 1}]'):
        imposta(fabbrica, invii=rotto)
        with unittest.TestCase().assertLogs(level='WARNING') as registro:
            assert con_sessione(fabbrica, CI.registro) == [], rotto
        assert not any(rotto in r for r in registro.output), registro.output
    CI.passo(fabbrica, orari[25])
    assert con_sessione(fabbrica, CI.registro) == [voce(orari[25])], con_sessione(fabbrica, CI.registro)


def prova_stato():
    fabbrica = mondo()
    adesso = ora(15)
    stato = lambda: con_sessione(fabbrica, CI.stato, adesso)         # noqa: E731
    registro = lambda *voci: imposta(fabbrica, invii=json.dumps(list(voci)))      # noqa: E731
    fallita = voce(ora(14, 30), CI.NON_RISPONDE, False)
    # dal fondo della tabella
    assert stato() == ('bene', CI.PRIMO_INVIO % ('11/12', '15:30')), stato()
    # «tutto bene» solo se l'ultima voce e' un invio: riacceso con un guasto in corso, ancora non si sa
    acceso = voce(ora(14, 50), 'cruscotto acceso')
    for quando, come in (('2026-12-11T10:30', '10:30'), ('2026-12-10T09:05', '9:05 del 10/12')):
        imposta(fabbrica, ultimo_ok=quando)
        registro(acceso, fallita, voce(ora(10, 30)))
        assert stato() == ('bene', 'Acceso: ultimo invio riuscito alle %s; il prossimo parte il 11/12 alle 15:30.'
                           % come), stato()
        for esito in ('inviati oggi', 'inviati oggi e storico'):
            registro(voce(ora(14, 55), esito), acceso)
            assert stato() == ('bene', CI.TUTTO_BENE % come), stato()
    registro(fallita, voce(ora(14)))
    assert stato() == ('attenzione', CI.RIPROVO % '9:05 del 10/12'), stato()
    imposta(fabbrica, ultimo_ok='')
    assert stato() == ('attenzione', CI.PRIMO_FALLITO), stato()
    # le ultime voci fallite: conta la piu' vecchia di loro, e un'ora esatta non e' «piu' di un'ora»
    registro(fallita, voce(ora(14), CI.NON_RISPONDE, False), voce(ora(13)), voce(ora(12), CI.NON_RISPONDE, False))
    assert stato() == ('attenzione', CI.PRIMO_FALLITO), stato()
    registro(fallita, voce(ora(13, 59), CI.NON_RISPONDE, False), voce(ora(13)))
    assert stato() == ('errore', CI.DA_UN_ORA), stato()
    imposta(fabbrica, errore=CI.PERMESSO_RIFIUTATO)
    assert stato() == ('errore', CI.BLOCCATO % CI.PERMESSO_RIFIUTATO), stato()
    imposta(fabbrica, acceso='0')
    assert stato() == ('errore', CI.SPENTO_ERRORE % CI.PERMESSO_RIFIUTATO), stato()
    imposta(fabbrica, errore='')
    assert stato() == ('spento', CI.SPENTO), stato()
    imposta(fabbrica, togli='1', errore=CI.PERMESSO_RIFIUTATO)
    registro(voce(ora(14)))
    assert stato() == ('attenzione', CI.TOGLIERE), stato()
    registro(voce(ora(14, 50), CI.RIFIUTA, False), voce(ora(14)))
    assert stato() == ('errore', CI.NON_TOLTI % CI.RIFIUTA), stato()
    # acceso, ma nei prossimi due mesi nessun giorno di invio
    imposta(fabbrica, togli='', errore='', acceso='1', invii='')
    s = fabbrica()
    for st in s.scalars(select(modelli.Struttura)):
        st.giorni_apertura = '0000000'
    s.execute(delete(modelli.Appuntamento))
    s.commit()
    s.close()
    assert stato() == ('attenzione', CI.NESSUN_GIORNO), stato()
    imposta(fabbrica, ultimo_ok='2026-12-11T10:30', invii=json.dumps([acceso]))
    assert stato() == ('attenzione', CI.NESSUN_GIORNO), stato()
    # l'avviso della scadenza del permesso: a 30 giorni si', a 31 no
    for scade, avviso in (('2027-01-10', CI.SCADE % '10/01/2027'), ('2027-01-11', ''), ('2026-12-11',
                                                                                        CI.SCADE % '11/12/2026'),
                          ('2026-12-10', ''), ('', ''), ('il 10 gennaio', '')):
        imposta(fabbrica, permesso_scade=scade)
        assert con_sessione(fabbrica, CI.avviso_scadenza, adesso) == avviso, (scade, avviso)


def prova_niente_segreti():
    fabbrica, finto = mondo(), github()
    CI._azzera()
    logging.getLogger('gestionale').debug('riga di prova')         # il registro si cattura davvero
    veri = CO.controlla_pacchetto, CO.pacchetto_controllato
    CI.passo(fabbrica, ora(10, 10))
    CI.passo(fabbrica, ora(10, 30))                                  # riuscito, con lo storico
    finto.programma['PATCH ref'] = {'stato': 500}
    CI.passo(fabbrica, ora(11))                                      # un errore che passa da solo
    CI.passo(fabbrica, ora(11, 2))                                   # e la sua riprova
    finto.programma = {'GET ref': {'stato': 401}}
    CI.passo(fabbrica, ora(11, 30))                                  # un errore che blocca
    finto.programma = {}
    try:
        CO.controlla_pacchetto = lambda p: ['numeri di prova che non tornano']
        CI.passo(fabbrica, ora(12))                                  # i controlli
        CO.pacchetto_controllato = lambda *argomenti: 1 / 0
        CI.passo(fabbrica, ora(12, 30))                              # un guasto
    finally:
        CO.controlla_pacchetto, CO.pacchetto_controllato = veri
    CI.passo(fabbrica, ora(13))                                      # di nuovo riuscito
    imposta(fabbrica, acceso='0', togli='1')
    finto.programma = {'GET ref': {'stato': 401}}
    CI.passo(fabbrica, ora(13, 10))                                  # i dati non si tolgono
    finto.programma = {}
    CI.passo(fabbrica, ora(14, 10))                                  # e dopo un'ora si'
    esiti = [v['riuscito'] for v in con_sessione(fabbrica, CI.registro)]
    assert esiti == [True, False, True, False, False, False, False, False, True], esiti
    segreti = [PERMESSO, cruscotto_busta.testo_chiave(CHIAVE), cruscotto_busta.testo_chiave(ALTRA), '"sigillo"']
    segreti += [impostazione(fabbrica, k).partition(':')[2] for k in ('permesso', 'chiave_direzione', 'chiave_reparto')]
    testi = CATTURA.righe + [impostazione(fabbrica, 'invii'), impostazione(fabbrica, 'errore')]
    assert 'riga di prova' in '\n'.join(CATTURA.righe), 'il registro non si cattura'
    fuori = [(segreto[:12], t[:200]) for t in testi for segreto in segreti if segreto in t]
    assert not fuori, fuori


# ===================================================================== Configura e le notifiche
PAGINA = '/configura/cruscotto-online'


def programma(fabbrica):
    """Il client di prova del programma, che da qui lavora sul database di fabbrica."""
    A.Sessione, A._registro = fabbrica, None
    return A.app.test_client()


def pagina(C):
    """Il testo della pagina di Configura, con le lettere al posto delle entita' (&amp;, &#39;)."""
    r = C.get(PAGINA)
    assert r.status_code == 200, r.status_code
    return html.unescape(r.get_data(as_text=True))


def dice(C, azione, **campi):
    """I messaggi, [(categoria, testo)], di un POST a Configura che finisce con il rinvio alla pagina. «Cambia la
    chiave» e «Togli i dati» partono con il si' della domanda (senza, prove_domande.py)."""
    if azione in ('cambia', 'togli'):
        campi['risposta'] = 'si'
    r = C.post(PAGINA, data=dict(campi, azione=azione))
    assert (r.status_code, r.headers.get('Location')) == (302, PAGINA), (azione, r.status_code)
    with C.session_transaction() as biscotto:
        return [tuple(m) for m in biscotto.pop('_flashes', [])]


def mostra(C, pubblico):
    """«Mostra il collegamento» che riesce: (la risposta, il suo testo, il collegamento nel campo da cui si copia)."""
    r = C.post(PAGINA, data={'azione': 'mostra', 'pubblico': pubblico})
    t = r.get_data(as_text=True)
    campo = re.search(r'<textarea\b[^>]*\breadonly\b[^>]*>([^<]*)</textarea>', t)
    assert r.status_code == 200 and campo, (r.status_code, 'manca il campo readonly con il collegamento')
    return r, t, html.unescape(campo.group(1))


def corpo(t):
    """La pagina senza la cornice, che ha i suoi disegni (le icone del menu sono <svg>)."""
    return t.split('<main', 1)[1].split('</main>')[0]


def leggi(fabbrica, *chiavi):
    """I valori di queste impostazioni del cruscotto, in ordine."""
    return [impostazione(fabbrica, k) for k in chiavi]


def impostazioni(fabbrica):
    """Tutte le impostazioni salvate, {chiave: valore}."""
    return con_sessione(fabbrica, lambda s: {r.chiave: r.valore for r in s.scalars(select(modelli.Impostazione))})


def generazioni(finto):
    """{file: generazione della chiave} delle buste dell'ultimo caricamento."""
    ultimo = [json.loads(corpo)['tree'] for nome, _, _, _, corpo in finto.richieste if nome == 'POST albero'][-1]
    return {f['path']: json.loads(da_b64u(json.loads(f['content'])['intestazione']))['generazione'] for f in ultimo
            if f['path'] != 'README.md'}


@contextlib.contextmanager
def windows_non_protegge():
    def proteggi(testo):
        raise ValueError(cruscotto_busta.NON_PROTEGGE)
    vero, cruscotto_busta.proteggi = cruscotto_busta.proteggi, proteggi
    try:
        yield
    finally:
        cruscotto_busta.proteggi = vero


@contextlib.contextmanager
def conta_richieste():
    """L'elenco dei «subito» con cui si chiede un invio, al posto di chiederlo davvero."""
    chieste, vero = [], CI.chiedi_invio
    CI.chiedi_invio = lambda adesso, subito=False: chieste.append(subito) or True
    try:
        yield chieste
    finally:
        CI.chiedi_invio = vero


def prova_configura_si_apre():
    fabbrica = mondo()
    C = programma(fabbrica)
    r = C.get(PAGINA)
    t = r.get_data(as_text=True)
    assert r.status_code == 200, r.status_code
    voci = prove_cornice.linguette(t)
    nomi = [nome for nome, _, _ in voci]
    assert nomi[nomi.index('Email e WhatsApp') + 1] == 'Cruscotto online', nomi
    assert [(indirizzo, nome) for nome, indirizzo, accesa in voci if accesa] == [(PAGINA, 'Cruscotto online')], voci
    assert prove_cornice.voce_accesa(t, 'menu-configura'), 'la voce Configura non è accesa'
    # i segreti: il campo del permesso resta vuoto, e nella pagina non ci sono, nemmeno come sono salvati
    campo = re.search(r'<input\b[^>]*name="permesso"[^>]*>', t).group(0)
    assert 'type="password"' in campo and 'autocomplete="new-password"' in campo and 'value=' not in campo, campo
    segreti = [PERMESSO, cruscotto_busta.testo_chiave(CHIAVE), cruscotto_busta.testo_chiave(ALTRA)]
    segreti += [impostazione(fabbrica, k).partition(':')[2] for k in ('permesso', 'chiave_direzione', 'chiave_reparto')]
    assert not [x[:12] for x in segreti if x in t], 'un segreto nella pagina'
    # quello che la pagina dice: lo stato, le chiavi per numero, le date del permesso che sa, le domande prima di fare
    t = pagina(C)
    adesso = datetime.now()
    assert con_sessione(fabbrica, CI.stato, adesso)[1] in t and 'chiave n. 1' in t and 'chiave n. 2' in t
    assert CF.AVVISO_COLLEGAMENTO in t and 'salvato il' not in t and 'scade il' not in t
    una_riga = ' '.join(t.split())                           # nel modello gli attributi stanno su più righe
    for di in ('della Direzione', 'del Reparto'):
        assert ('data-conferma="Cambiare la chiave %s? Il collegamento di adesso non aprirà più i dati nuovi: quello '
                'nuovo va dato di persona." data-conferma-si="Cambia la chiave"' % di) in una_riga, di
    assert re.search(r'value="togli"[^>]* data-conferma="Togliere i dati da internet\? Il cruscotto si spegne, e i '
                     r'collegamenti non mostrano più niente finché non lo riaccendi\." data-conferma-si="Togli i dati"',
                     una_riga), 'togli non chiede conferma'
    fra_20 = adesso + timedelta(days=20)
    imposta(fabbrica, permesso_del='2026-12-01', permesso_scade=fra_20.strftime('%Y-%m-%d'),
            invii=json.dumps([voce(ora(10, 30), 'inviati oggi'), voce(ora(10), CI.NON_RISPONDE, False)]))
    t = pagina(C)
    scade = fra_20.strftime('%d/%m/%Y')
    assert 'salvato il 01/12/2026, scade il ' + scade in t and CI.SCADE % scade in t
    invii_ = t.split('Ultimi invii')[1]
    assert re.search(r'11/12/2026 10:30.*inviati oggi.*11/12/2026 10:00.*' + re.escape(CI.NON_RISPONDE), invii_, re.S)
    # un programma nuovo, senza niente di salvato
    _n[0] += 1
    t = pagina(programma(modelli.crea_sessione('sqlite:///' + os.path.join(PROVVISORIA, 'db_%d.db' % _n[0]))))
    assert CI.SPENTO in t and t.count(CF.SENZA_CHIAVI) == 2 and 'chiave n.' not in t


def prova_salva():
    fabbrica = mondo()
    CI._azzera()
    C = programma(fabbrica)
    imposta(fabbrica, acceso='0', org='', permesso='', permesso_scade='2026-12-20', errore=CI.PERMESSO_RIFIUTATO)
    assert dice(C, 'salva', org='  ORGANIZZAZIONE-FINTA ', permesso=' permesso_finto_123\n') == [
        ('ok', CF.SALVATO), ('ok', CF.APPUNTI)]
    salvato = impostazione(fabbrica, 'permesso')
    assert impostazione(fabbrica, 'org') == 'organizzazione-finta', impostazione(fabbrica, 'org')
    assert cruscotto_busta.svela(salvato) == PERMESSO and PERMESSO not in salvato, salvato.partition(':')[0]
    assert leggi(fabbrica, 'permesso_del', 'permesso_scade', 'errore') == [date.today().isoformat(), '', '']
    # quello che non va bene non salva niente, nemmeno la meta' giusta
    prima, altra = impostazioni(fabbrica), 'organizzazione-finta-2'
    for campi, testi in (({'org': 'org_finta', 'permesso': NUOVO}, [CF.ORG_NON_VALIDA]),
                         ({'org': '-finta'}, [CF.ORG_NON_VALIDA]), ({'org': 'a' * 40}, [CF.ORG_NON_VALIDA]),
                         ({'org': 'organizzazione finta'}, [CF.ORG_NON_VALIDA]), ({}, [CF.ORG_NON_VALIDA]),
                         ({'org': altra, 'permesso': 'permesso-finto'}, [CF.PERMESSO_NON_VALIDO]),
                         ({'org': altra, 'permesso': 'a' * 256}, [CF.PERMESSO_NON_VALIDO]),
                         ({'org': '-', 'permesso': '-'}, [CF.ORG_NON_VALIDA, CF.PERMESSO_NON_VALIDO])):
        assert dice(C, 'salva', **campi) == [('errore', testo) for testo in testi], campi
        assert impostazioni(fabbrica) == prima, campi
    with windows_non_protegge():
        assert dice(C, 'salva', org=altra, permesso=NUOVO) == [('errore', cruscotto_busta.NON_PROTEGGE)]
    assert impostazioni(fabbrica) == prima and prima['cruscotto_acceso'] == '0'
    # ai bordi va bene: 39 caratteri, e 255 con gli a capo in mezzo
    assert dice(C, 'salva', org='a' * 39, permesso='\r\n'.join(['a' * 85] * 3)) == [
        ('ok', CF.SALVATO), ('ok', CF.APPUNTI)]
    assert cruscotto_busta.svela(impostazione(fabbrica, 'permesso')) == 'a' * 255
    # il permesso vuoto non cambia; un'organizzazione diversa vuol dire: niente mandato ancora
    del_permesso = {'permesso_del': '2026-12-01', 'permesso_scade': '2027-02-01'}
    esito = {'errore': CI.RIFIUTA, 'ultimo_ok': '2026-12-11T10:30', 'storico_del': '2026-12-11'}
    imposta(fabbrica, org='organizzazione-finta', **del_permesso, **esito)
    assert dice(C, 'salva', org='organizzazione-finta', permesso=' ') == [('ok', CF.SALVATO)]
    assert leggi(fabbrica, *del_permesso, *esito) == [*del_permesso.values(), *esito.values()]
    assert dice(C, 'salva', org=altra, permesso='') == [('ok', CF.SALVATO)]
    assert leggi(fabbrica, *del_permesso, *esito) == [*del_permesso.values(), '', '', '']
    assert cruscotto_busta.svela(impostazione(fabbrica, 'permesso')) == 'a' * 255
    # da acceso un permesso nuovo o un'organizzazione diversa si provano subito
    with conta_richieste() as chieste:
        for acceso, org, permesso, testi in (
                ('0', 'organizzazione-finta', NUOVO, [CF.SALVATO, CF.APPUNTI]),
                ('1', 'organizzazione-finta', '', [CF.SALVATO]),
                ('1', 'organizzazione-finta', NUOVO, [CF.SALVATO, CF.APPUNTI, CF.CHIESTO]),
                ('1', altra, '', [CF.SALVATO, CF.CHIESTO])):
            imposta(fabbrica, acceso=acceso)
            chieste.clear()
            CI._sveglia.clear()
            assert dice(C, 'salva', org=org, permesso=permesso) == [('ok', testo) for testo in testi], (acceso, org)
            assert chieste == [True] * (CF.CHIESTO in testi), (acceso, org, chieste)
            assert chieste or CI._sveglia.is_set(), 'il filo non si sveglia'


def prova_accendi():
    fabbrica = mondo()
    CI._azzera()
    C = programma(fabbrica)
    permesso, chiavi = impostazione(fabbrica, 'permesso'), ('chiave_direzione', 'chiave_reparto')
    imposta(fabbrica, acceso='0', togli='1', permesso='', chiave_direzione='', generazione_direzione='',
            chiave_reparto='', generazione_reparto='')
    assert dice(C, 'accendi') == [('errore', CF.SERVE_TUTTO)] and leggi(fabbrica, 'acceso', 'togli') == ['0', '1']
    imposta(fabbrica, permesso=permesso, org='')
    assert dice(C, 'accendi') == [('errore', CF.SERVE_TUTTO)] and leggi(fabbrica, 'acceso', 'togli') == ['0', '1']
    imposta(fabbrica, org='organizzazione-finta')
    vero, cruscotto_busta.disponibile = cruscotto_busta.disponibile, lambda: False
    try:
        assert dice(C, 'accendi') == [('errore', cruscotto_busta.NON_PARTE)]
    finally:
        cruscotto_busta.disponibile = vero
    with windows_non_protegge():
        assert dice(C, 'accendi') == [('errore', cruscotto_busta.NON_PROTEGGE)]
    assert leggi(fabbrica, 'acceso', *chiavi) == ['0', '', '']
    CI._sveglia.clear()
    assert dice(C, 'accendi') == [('ok', CF.ACCESO)] and CI._sveglia.is_set()
    assert leggi(fabbrica, 'acceso', 'togli', 'generazione_direzione', 'generazione_reparto') == ['1', '', '1', '1']
    prime = [con_sessione(fabbrica, cruscotto_busta.chiave, p) for p in cruscotto_busta.PUBBLICI]
    assert prime[0][0] != prime[1][0] and leggi(fabbrica, *chiavi) != ['', ''], 'la stessa chiave per i due pubblici'
    salvate = leggi(fabbrica, *chiavi)
    assert dice(C, 'accendi') == [('ok', CF.ACCESO)] and leggi(fabbrica, *chiavi) == salvate, 'le chiavi sono cambiate'
    # spegni toglie anche l'errore
    imposta(fabbrica, errore=CI.RIFIUTA)
    CI._sveglia.clear()
    assert dice(C, 'spegni') == [('ok', CF.SPENTO_ORA)] and leggi(fabbrica, 'acceso', 'errore') == ['0', '']
    assert CI._sveglia.is_set()
    # un segreto che non si legge: resta spento, e quello che manca non si crea
    imposta(fabbrica, permesso='dpapi:AAAA')
    assert dice(C, 'accendi') == [('errore', cruscotto_busta.PERMESSO_ILLEGGIBILE)]
    assert leggi(fabbrica, 'acceso') == ['0']
    imposta(fabbrica, permesso=permesso, chiave_direzione='dpapi:AAAA', chiave_reparto='', generazione_reparto='')
    prima = impostazioni(fabbrica)
    assert dice(C, 'accendi') == [('errore', cruscotto_busta.CHIAVI_ILLEGGIBILI)]
    assert impostazioni(fabbrica) == prima and leggi(fabbrica, 'acceso', 'chiave_reparto') == ['0', '']


def prova_configura_lucchetto():
    """Ogni bottone che salva prende una volta sola il lucchetto del programma, e quando lo lascia ha gia' salvato."""
    fabbrica, viste = mondo(), []
    CI._azzera()
    C = programma(fabbrica)
    assert CF._lucchetto is A.LUCCHETTO

    class Spia:
        def __enter__(self):
            A.LUCCHETTO.acquire()
            viste.append(impostazioni(fabbrica))

        def __exit__(self, *errore):
            viste.append(impostazioni(fabbrica))
            A.LUCCHETTO.release()
    CF._lucchetto = Spia()
    try:
        for azione, campi in (('salva', {'org': 'organizzazione-finta-2'}), ('spegni', {}), ('accendi', {}),
                              ('cambia', {'pubblico': 'reparto'}), ('togli', {})):
            prima = impostazioni(fabbrica)
            viste.clear()
            dice(C, azione, **campi)
            dopo = impostazioni(fabbrica)
            assert dopo != prima and viste == [prima, dopo], azione
    finally:
        CF._lucchetto = A.LUCCHETTO


def prova_configura_illeggibili():
    fabbrica = mondo()
    CI._azzera()
    C = programma(fabbrica)
    imposta(fabbrica, chiave_direzione='dpapi:AAAA', ultimo_ok='2026-12-11T10:30')
    assert 'chiave n. 1' in pagina(C)               # la pagina non legge le chiavi: si apre, e da qui si ripara
    assert dice(C, 'mostra', pubblico='direzione') == [('errore', cruscotto_busta.CHIAVI_ILLEGGIBILI)]
    assert dice(C, 'cambia', pubblico='direzione') == [('ok', CF.CHIAVE_NUOVA % 'la Direzione')]
    assert impostazione(fabbrica, 'generazione_direzione') == '2', impostazione(fabbrica, 'generazione_direzione')
    chiave, _ = con_sessione(fabbrica, cruscotto_busta.chiave, 'direzione')
    assert mostra(C, 'direzione')[2] == cruscotto_busta.collegamento('organizzazione-finta', 'direzione', chiave, 2)


def prova_mostra():
    fabbrica = mondo()
    C = programma(fabbrica)
    chiave = impostazione(fabbrica, 'chiave_direzione')
    imposta(fabbrica, chiave_direzione='')
    assert dice(C, 'mostra', pubblico='direzione') == [('errore', CF.SENZA_CHIAVI)]
    # senza un invio riuscito con questa organizzazione niente collegamento: potrebbe portare la chiave a un altro
    imposta(fabbrica, chiave_direzione=chiave)
    assert dice(C, 'mostra', pubblico='direzione') == [('errore', CF.PRIMA_UN_INVIO)]
    r = C.post(PAGINA, data={'azione': 'mostra', 'pubblico': 'direzione'}, follow_redirects=True)
    t = r.get_data(as_text=True)
    assert CF.PRIMA_UN_INVIO in html.unescape(t) and b64u(CHIAVE) not in t, 'mostrato lo stesso'
    assert '<svg' not in corpo(t), 'mostrato lo stesso'
    # dopo il primo invio riuscito
    imposta(fabbrica, ultimo_ok='2026-12-11T10:30')
    with unittest.TestCase().assertLogs(level='DEBUG') as registro:
        r, t, collegamento = mostra(C, 'direzione')
    assert collegamento == ('https://organizzazione-finta.github.io/cruscotto/#p=direzione.1&k=' + b64u(CHIAVE))
    assert r.headers['Cache-Control'] == 'no-store', r.headers['Cache-Control']
    assert CF.APPUNTI in html.unescape(t), 'manca il consiglio degli appunti'
    assert corpo(t).count('<svg') == 1 and '<?xml' not in t and '<!DOCTYPE' not in t, 'il QR non è solo il suo <svg'
    assert CF._qr(collegamento) in t and CF._qr(collegamento + 'x') not in t, 'il QR non è quello del collegamento'
    assert [x for x in registro.output if 'mostrato' in x] == [
        'INFO:root:cruscotto online: mostrato il collegamento, direzione, chiave n. 1'], registro.output
    assert not [x for x in registro.output if b64u(CHIAVE) in x], 'la chiave nel registro'
    t = pagina(C)
    assert b64u(CHIAVE) not in t and '<svg' not in corpo(t), 'il collegamento resta nella pagina'
    assert mostra(C, 'reparto')[2] == ('https://organizzazione-finta.github.io/cruscotto/#p=reparto.2&k=' + b64u(ALTRA))
    # senza questi pezzi di reportlab il QR non si farebbe, ma solo nel programma installato
    spec = open(os.path.join(CARTELLA, 'gestionale.spec'), encoding='utf-8').read()
    assert "+ collect_submodules('reportlab.graphics.barcode')" in spec, 'il QR non finisce nell\'eseguibile'


def prova_cambia():
    fabbrica = mondo()
    C = programma(fabbrica)
    imposta(fabbrica, ultimo_ok='2026-12-11T10:30', storico_del='2026-12-11')
    collegamento, reparto = mostra(C, 'direzione')[2], impostazione(fabbrica, 'chiave_reparto')
    with conta_richieste() as chieste:
        with windows_non_protegge():
            assert dice(C, 'cambia', pubblico='direzione') == [('errore', cruscotto_busta.NON_PROTEGGE)]
        assert mostra(C, 'direzione')[2] == collegamento and impostazione(fabbrica, 'storico_del') and not chieste
        assert dice(C, 'cambia', pubblico='direzione') == [('ok', CF.CHIAVE_NUOVA % 'la Direzione')]
        assert (impostazione(fabbrica, 'generazione_direzione'), impostazione(fabbrica, 'storico_del')) == ('2', '')
        assert chieste == [True], chieste
        nuovo = mostra(C, 'direzione')[2]
        assert '#p=direzione.2&k=' in nuovo and nuovo.partition('&k=')[2] != collegamento.partition('&k=')[2], nuovo
        assert impostazione(fabbrica, 'chiave_reparto') == reparto, 'cambiata anche la chiave del Reparto'
        imposta(fabbrica, acceso='0')               # da spento niente invio
        assert dice(C, 'cambia', pubblico='reparto') == [('ok', CF.CHIAVE_NUOVA % 'il Reparto')]
        assert impostazione(fabbrica, 'generazione_reparto') == '3' and chieste == [True], chieste


def prova_due_chiavi_di_fila():
    fabbrica, finto = mondo(), github()
    CI._azzera()
    C = programma(fabbrica)
    imposta(fabbrica, generazione_reparto='1')      # le due chiavi alla prima generazione
    dice(C, 'cambia', pubblico='direzione')
    CI.passo(fabbrica, ora(10, 10))
    assert caricati(finto) == [CON_STORICO] and generazioni(finto) == {
        'direzione-oggi.json': 2, 'direzione-storico.json': 2, 'reparto-oggi.json': 1, 'reparto-storico.json': 1}
    dice(C, 'cambia', pubblico='reparto')           # subito dopo: i 2 minuti fra due richieste non contano
    CI.passo(fabbrica, ora(10, 11))
    assert caricati(finto) == [CON_STORICO, CON_STORICO], caricati(finto)
    assert generazioni(finto) == dict.fromkeys(CON_STORICO[1:], 2), generazioni(finto)


def prova_richiesta_non_persa():
    fabbrica, finto = mondo(), github()
    CI._azzera()

    class Memoria(dict):
        """La memoria del lavoro: appena il passo ha letto che nessuno ha chiesto un invio, arriva la richiesta."""
        arrivata = False

        def __getitem__(self, chiave):
            valore = super().__getitem__(chiave)
            if chiave == 'chiesto' and not valore and not self.arrivata:
                self.arrivata = True
                assert CI.chiedi_invio(ora(10, 10)) is True
            return valore
    vera, CI._stato = CI._stato, Memoria(CI._stato)
    try:
        CI.passo(fabbrica, ora(10, 10))
        assert CI._stato.arrivata and finto.richieste == [], finto.chiamate()
        CI.passo(fabbrica, ora(10, 11))
        assert caricati(finto) == [CON_STORICO], 'la richiesta si è persa'
    finally:
        CI._stato = vera
    # mentre il passo toglie i dati, da Configura arrivano «Accendi» e «Manda adesso»: finito di togliere, manda
    finto.azzera()
    CI._azzera()
    C, detto = programma(fabbrica), []
    imposta(fabbrica, acceso='0', togli='1')

    def riaccende():                                # nel filo del GitHub finto, mentre il passo aspetta la risposta
        finto.programma.clear()                     # una volta sola
        detto.extend(dice(C, 'accendi') + dice(C, 'manda'))
    finto.programma['PATCH ref'] = {'prima': riaccende}
    CI.passo(fabbrica, ora(11, 10))
    assert detto == [('ok', CF.ACCESO), ('ok', CF.CHIESTO)], detto
    assert caricati(finto) == [['README.md'], CON_STORICO], caricati(finto)
    assert (impostazione(fabbrica, 'acceso'), impostazione(fabbrica, 'ultimo_ok')) == ('1', '2026-12-11T11:10')


def prova_esito_di_prima():
    scade = date.today() + timedelta(days=80)
    prima = {'ultimo_ok': '', 'storico_del': '', 'permesso_scade': '2027-01-15', 'errore': CI.RIFIUTA}
    nuovo = {'ultimo_ok': '2026-12-11T10:30', 'storico_del': '2026-12-11', 'permesso_scade': scade.isoformat(),
             'errore': ''}
    for cambia, attese in (({}, nuovo), ({'org': 'organizzazione-finta-2'}, prima),
                           ({'permesso': cruscotto_busta.proteggi(NUOVO)}, prima)):
        fabbrica, finto = mondo(), github()
        CI._azzera()
        imposta(fabbrica, **prima)
        finto.programma['GET ref'] = {'intestazioni': {
            'GitHub-Authentication-Token-Expiration': '%s 10:00:00 UTC' % scade}}
        finto.programma['PATCH ref'] = {'prima': lambda: imposta(fabbrica, **cambia)}      # mentre il giro carica
        CI.passo(fabbrica, ora(10, 10))
        CI.passo(fabbrica, ora(10, 30))
        assert caricati(finto) == [CON_STORICO], (list(cambia), caricati(finto))
        esito = leggi(fabbrica, *attese)
        assert esito == list(attese.values()), (list(cambia), esito)
        assert con_sessione(fabbrica, CI.registro) == [voce(ora(10, 30), 'inviati oggi e storico')], list(cambia)


def prova_errori_di_prima():
    """Con «Accendi» e con un permesso, una chiave o un'organizzazione nuova si riparte: gli errori di prima non contano
    piu'."""
    fabbrica = mondo()
    CI._azzera()
    C = programma(fabbrica)
    stato = lambda quando: con_sessione(fabbrica, CI.stato, quando)         # noqa: E731
    fallite = [voce(ora(11, 30), CI.NON_RISPONDE, False), voce(ora(10), CI.NON_RISPONDE, False)]
    permesso, altra = {'org': 'organizzazione-finta', 'permesso': NUOVO}, {'org': 'organizzazione-finta-2'}
    for acceso, errore, bottoni, nuove in (
            ('1', '', [('spegni', {}), ('accendi', {})], ['cruscotto acceso']),
            ('1', CI.PERMESSO_RIFIUTATO, [('spegni', {}), ('salva', permesso), ('accendi', {})],
             ['cruscotto acceso', 'permesso nuovo']),
            ('0', cruscotto_busta.NON_PARTE, [('accendi', {})], ['cruscotto acceso']),      # si era spento da solo
            ('1', CI.PERMESSO_RIFIUTATO, [('salva', permesso)], ['permesso nuovo']),
            ('1', CI.CONTROLLI, [('cambia', {'pubblico': 'direzione'})], ['chiave nuova per la Direzione']),
            ('1', CI.CONTROLLI, [('cambia', {'pubblico': 'reparto'})], ['chiave nuova per il Reparto']),
            ('1', CI.PERMESSO_RIFIUTATO, [('salva', altra)], ['organizzazione nuova'])):
        imposta(fabbrica, acceso=acceso, errore=errore, org='organizzazione-finta', invii=json.dumps(fallite))
        assert stato(ora(11, 45))[0] == 'errore', stato(ora(11, 45))
        for azione, campi in bottoni:
            dice(C, azione, **campi)
        dopo = stato(ora(21, giorno=12))            # sabato sera: niente e' ancora partito
        assert dopo == ('bene', CI.PRIMO_INVIO % ('14/12', '7:30')), (bottoni[0][0], nuove, dopo)
        registro = con_sessione(fabbrica, CI.registro)
        assert [(v['esito'], v['riuscito']) for v in registro] == [(esito, True) for esito in nuove] + [
            (v['esito'], False) for v in fallite], registro
    # quelli di dopo contano: il primo subito, e passata un'ora si dice
    imposta(fabbrica, invii=json.dumps([voce(ora(7, 30, 14), CI.NON_RISPONDE, False)] + registro))
    assert stato(ora(8, 30, 14)) == ('attenzione', CI.PRIMO_FALLITO), stato(ora(8, 30, 14))
    assert stato(ora(8, 31, 14)) == ('errore', CI.DA_UN_ORA), stato(ora(8, 31, 14))
    # «Salva» senza niente di nuovo non li nasconde
    prima = impostazioni(fabbrica)
    assert dice(C, 'salva', **altra) == [('ok', CF.SALVATO)] and impostazioni(fabbrica) == prima


def prova_copia_rimessa():
    """Una copia di sicurezza rimessa non riporta indietro il cruscotto: la chiave cambiata dopo la copia resta quella
    nuova, i dati tolti restano tolti, il permesso nuovo resta. I dati della clinica tornano indietro, e lo storico
    riparte. Anche se poi l'aggiornamento della copia non riesce. Dopo una riparazione, o su un PC nuovo, non si sa
    com'era il cruscotto: si spegne, se ha gia' le chiavi lo dice, e si riaccende."""
    def rotta(motore):
        raise RuntimeError('aggiornamento non riuscito')

    vera = viste.aggiorna_database
    for azione, campi, aggiorna in (
            ('cambia', {'pubblico': 'direzione'}, vera), ('togli', {}, vera), ('spegni', {}, vera),
            ('salva', {'org': 'organizzazione-finta', 'permesso': NUOVO}, vera), ('PC nuovo', {}, vera),
            ('cambia', {'pubblico': 'direzione'}, rotta), ('PC nuovo', {}, rotta)):
        fabbrica = mondo()
        CI._azzera()
        C = programma(fabbrica)
        imposta(fabbrica, storico_del='2026-12-11')
        percorso = fabbrica.motore.url.database
        copia = backup.esegui(percorso, backup.cartella_predefinita(percorso))
        s = fabbrica()
        if azione == 'PC nuovo':
            s.execute(delete(modelli.Impostazione).where(modelli.Impostazione.chiave.startswith('cruscotto_')))
        else:
            dice(C, azione, **campi)
        s.add(modelli.Struttura(nome='Clinica Collina'))
        s.commit()
        s.close()
        prima = {k: v for k, v in impostazioni(fabbrica).items() if k.startswith('cruscotto_')}
        viste.aggiorna_database = aggiorna
        try:
            C.post('/impostazioni/ripristina', data={'nome': os.path.basename(copia), 'conferma': '1',
                                                     'risposta': 'si'})
        finally:
            viste.aggiorna_database = vera
        with C.session_transaction() as biscotto:
            detto = biscotto.pop('_flashes')[0][1]
        assert detto.startswith('Ripristino non riuscito: ') == (aggiorna is rotta), (azione, detto)
        s = A.Sessione()
        assert s.scalar(select(modelli.Struttura).where(modelli.Struttura.nome == 'Clinica Collina')) is None, azione
        s.close()
        dopo = impostazioni(A.Sessione)
        if azione == 'PC nuovo':
            assert (dopo['cruscotto_acceso'], dopo['cruscotto_errore']) == ('0', CI.DA_UNA_COPIA), dopo
            continue
        diverse = {k for k in {*prima, *dopo} if k.startswith('cruscotto_') and prima.get(k, '') != dopo.get(k, '')}
        assert diverse <= {'cruscotto_storico_del'} and not dopo['cruscotto_storico_del'], (azione, diverse)
    for valori, voluto in (({'acceso': '1'}, ['0', CI.DA_UNA_COPIA]), ({'acceso': '0'}, ['0', CI.DA_UNA_COPIA]),
                           ({'acceso': '0', 'chiave_direzione': '', 'chiave_reparto': ''}, ['0', ''])):
        for aggiorna in (vera, rotta):
            fabbrica = mondo()
            C = programma(fabbrica)
            imposta(fabbrica, **valori)
            A.aggiorna_database = aggiorna
            try:
                A.dopo_riparazione()
            except RuntimeError:
                assert aggiorna is rotta
            finally:
                A.aggiorna_database = vera
            assert leggi(fabbrica, 'acceso', 'errore') == voluto, (valori, leggi(fabbrica, 'acceso', 'errore'))
    imposta(fabbrica, errore=CI.DA_UNA_COPIA)
    assert dice(C, 'accendi') == [('ok', CF.ACCESO)] and leggi(fabbrica, 'acceso', 'errore') == ['1', '']


def prova_manda_adesso():
    fabbrica = mondo()
    CI._azzera()
    C = programma(fabbrica)
    imposta(fabbrica, acceso='0')
    assert dice(C, 'manda') == [('errore', CF.PRIMA_ACCENDI)] and CI._stato['chiesto'] is False
    imposta(fabbrica, acceso='1')
    assert dice(C, 'manda') == [('ok', CF.CHIESTO)] and CI._stato['chiesto'] is True
    assert dice(C, 'manda') == [('errore', CF.TROPPO_PRESTO)]


def prova_configura_togli():
    fabbrica, finto = mondo(), github()
    CI._azzera()
    C = programma(fabbrica)
    fallita = voce(ora(10, 30), CI.PERMESSO_RIFIUTATO, False)
    imposta(fabbrica, errore=CI.PERMESSO_RIFIUTATO, invii=json.dumps([fallita]))
    CI._sveglia.clear()
    assert dice(C, 'togli') == [('ok', CF.TOLTI)] and CI._sveglia.is_set()
    assert leggi(fabbrica, 'togli', 'acceso', 'errore') == ['1', '0', ''], leggi(fabbrica, 'togli', 'acceso', 'errore')
    una, *altre = con_sessione(fabbrica, CI.registro)
    assert (una['esito'], una['riuscito'], altre) == ('chiesto di togliere i dati', True, [fallita]), una
    assert CI.TOGLIERE in pagina(C)
    # rifiutato, si riprova fra un'ora; ma chi toglie il rosso («Togli» di nuovo, una chiave nuova) fa riprovare subito:
    # se no la pagina direbbe per un'ora che i dati si stanno togliendo
    finto.programma['GET ref'] = {'stato': 401}
    for n, (azione, campi) in enumerate((('togli', {}), ('togli', {}), ('cambia', {'pubblico': 'reparto'})), 1):
        dice(C, azione, **campi)
        for minuto in (2 * n, 2 * n + 1):
            CI.passo(fabbrica, ora(11, minuto))
            assert giri(finto) == n, (azione, minuto, finto.chiamate())
            assert CI.NON_TOLTI % CI.PERMESSO_RIFIUTATO in pagina(C), (azione, minuto)


def prova_salva_mentre_toglie():
    """Finche' ci sono dati da togliere il nome dell'organizzazione non cambia: si toglierebbero da quella nuova. Il
    permesso da solo si salva: serve a riparare un «Togli» bloccato."""
    fabbrica = mondo()
    CI._azzera()
    C = programma(fabbrica)
    dice(C, 'togli')
    prima, altra = impostazioni(fabbrica), 'organizzazione-finta-2'
    for permesso in ('', NUOVO):
        detto = dice(C, 'salva', org=altra, permesso=permesso)
        assert detto == [('errore', 'Sto ancora togliendo i dati da «organizzazione-finta»: cambia il nome quando ho '
                                    'finito, o premi «Accendi» per lasciarli lì.')], detto
        assert impostazioni(fabbrica) == prima, 'salvato lo stesso'
    assert dice(C, 'salva', org='organizzazione-finta', permesso=NUOVO) == [('ok', CF.SALVATO), ('ok', CF.APPUNTI)]
    assert cruscotto_busta.svela(impostazione(fabbrica, 'permesso')) == NUOVO and impostazione(fabbrica, 'togli') == '1'
    # finito di togliere, o senza un nome salvato (non c'e' niente da togliere), il nome si salva
    for valori in ({'togli': ''}, {'togli': '1', 'org': ''}):
        imposta(fabbrica, **dict({'org': 'organizzazione-finta'}, **valori))
        assert dice(C, 'salva', org=altra) == [('ok', CF.SALVATO)] and impostazione(fabbrica, 'org') == altra, valori


def prova_vedi_e_nomi():
    fabbrica = mondo()
    s = fabbrica()
    nord = s.scalars(select(modelli.Struttura).where(modelli.Struttura.nome == 'Centro Nord')).one()
    s.add(modelli.Risorsa(nome='Studio <b>', struttura_id=nord.id))
    s.scalars(select(modelli.Struttura).where(modelli.Struttura.nome == 'Centro Sud')).one().nome = 'Centro\tSud'
    s.commit()
    s.close()
    C = programma(fabbrica)
    t = C.get(PAGINA).get_data(as_text=True)
    vedi = t.split('Vedi cosa viene mandato')[1].split('<h2')[0]
    assert CF.VEDI in html.unescape(vedi), vedi
    link = [(html.unescape(indirizzo), ' download' in resto) for indirizzo, resto in
            re.findall(r'<a href="([^"]*)"([^>]*)>', vedi)]
    assert link == [('/cruscotto-online/', False), ('/cruscotto-online/?pubblico=reparto', False),
                    ('/cruscotto-online/dati/oggi.json', True), ('/cruscotto-online/dati/storico-direzione.json', True),
                    ('/cruscotto-online/dati/storico-reparto.json', True)], link
    for indirizzo, _ in link:
        r = C.get(indirizzo)
        assert r.status_code == 200, (indirizzo, r.status_code)
        r.close()
    righe = re.findall(r'<tr\b[^>]*>(.*?)</tr>', t.split('Nomi sul cruscotto')[1].split('</table>')[0], re.S)
    nomi = [[html.unescape(re.sub(r'<[^>]*>', '', cella)).strip(' \n') for cella in
             re.findall(r'<td\b[^>]*>(.*?)</td>', riga, re.S)] for riga in righe]
    assert [n for n in nomi if n] == [['Centro Nord', 'Centro Nord'], ['Ambulatorio 1', 'Stanza 1'],
                                      ['Studio <b>', 'Stanza 2'], ['Centro\tSud', 'Centro Sud']], nomi


def prova_altra_origine():
    fabbrica = mondo()
    CI._azzera()
    C = programma(fabbrica)
    prima = impostazioni(fabbrica)
    r = C.post(PAGINA, data={'azione': 'togli', 'risposta': 'si'}, headers={'Origin': 'https://esempio.invalid'})
    assert r.status_code == 403, r.status_code
    # un'azione o un pubblico che non ci sono
    for campi in ({}, {'azione': 'cancella'}, {'azione': 'mostra'}, {'azione': 'mostra', 'pubblico': 'prova'},
                  {'azione': 'cambia'}, {'azione': 'cambia', 'pubblico': 'prova'}):
        r = C.post(PAGINA, data=dict(campi, risposta='si'))
        assert r.status_code == 400, (campi, r.status_code)
    assert impostazioni(fabbrica) == prima, 'una richiesta rifiutata ha salvato qualcosa'


def prova_notifiche():
    fabbrica, finto = mondo(), github()
    CI._azzera()

    def notifiche(adesso, f=CI.notifiche):
        with A.app.test_request_context():
            return con_sessione(fabbrica, f, adesso)

    def attesa(livello, testo, chiave):
        return [{'chiave': chiave, 'titolo': 'Cruscotto online', 'testo': testo, 'link': PAGINA, 'azioni': [],
                 'livello': livello}]
    chiave = 'cruscotto-errore-' + hashlib.sha256(CI.PERMESSO_RIFIUTATO.encode('utf-8')).hexdigest()[:8]
    finto.programma['GET ref'] = {'stato': 401}
    CI.passo(fabbrica, ora(10, 10))
    assert notifiche(ora(10, 11)) == [], notifiche(ora(10, 11))
    CI.passo(fabbrica, ora(10, 30))
    una = notifiche(ora(10, 31))
    assert una == attesa('errore', CI.BLOCCATO % CI.PERMESSO_RIFIUTATO, chiave), una
    CI.passo(fabbrica, ora(11))                     # lo stesso errore all'orario dopo: chiusa una volta, non torna
    assert giri(finto) == 2 and notifiche(ora(11, 1)) == una, notifiche(ora(11, 1))
    imposta(fabbrica, acceso='0')
    assert notifiche(ora(11, 1)) == attesa('errore', CI.SPENTO_ERRORE % CI.PERMESSO_RIFIUTATO, chiave)
    # un errore che passa da solo non da' notifiche, nemmeno se dura da piu' di un'ora
    imposta(fabbrica, acceso='1', errore='', invii=json.dumps([voce(ora(11, 30), CI.NON_RISPONDE, False),
                                                              voce(ora(10), CI.NON_RISPONDE, False)]))
    assert con_sessione(fabbrica, CI.stato, ora(11, 31))[1] == CI.DA_UN_ORA
    assert notifiche(ora(11, 31)) == [], notifiche(ora(11, 31))
    imposta(fabbrica, permesso_scade='2026-12-31')  # fra 20 giorni
    scade = attesa('normale', CI.SCADE % '31/12/2026', 'cruscotto-scade-2026-12-31')
    assert notifiche(ora(11, 31)) == scade, notifiche(ora(11, 31))
    # le notifiche del programma, con quelle delle altre parti
    imposta(fabbrica, errore=CI.PERMESSO_RIFIUTATO)
    tutte = notifiche(ora(11, 31), lambda s, adesso: segreteria.notifiche_di(s, None, adesso))
    assert [n for n in tutte if n['titolo'] == 'Cruscotto online'] == una + scade, tutte
    imposta(fabbrica, acceso='0', errore='')        # spento senza errori: niente, nemmeno la scadenza
    assert notifiche(ora(11, 31)) == [], notifiche(ora(11, 31))


def prova_strumento_installato():
    """strumenti/prova_cruscotto_installato.py si lancia sull'eseguibile di Windows: qui, sui sorgenti, si vede se la
    pagina gli e' cambiata sotto. Deve cadere solo il controllo di DPAPI, che c'e' solo su Windows (e' il gemello)."""
    if sys.platform == 'win32':
        return 'saltata: su Windows si lancia sull\'eseguibile vero'
    finti = tempfile.mkdtemp(dir=PROVVISORIA)
    for nome, riga in (('Gestionale.exe', 'exec "%s" "%s" "$@"' % (sys.executable, os.path.join(CARTELLA, 'app.py'))),
                       ('taskkill', 'kill -9 "$4"')):                       # taskkill /F /T /PID numero
        with open(os.path.join(finti, nome), 'w', encoding='utf-8') as f:
            f.write('#!/bin/sh\n%s\n' % riga)
        os.chmod(os.path.join(finti, nome), 0o755)
    with socket.socket() as s:
        s.bind(('127.0.0.1', 0))
        porta = s.getsockname()[1]
    # senza i proxy di questo PC, anche minuscoli: lo strumento da' al programma il suo, che non esiste
    ambiente = {k: v for k, v in os.environ.items() if not k.lower().endswith('_proxy')}
    ambiente.update(PATH=finti + os.pathsep + ambiente['PATH'], PORTA=str(porta), PYTHONIOENCODING='utf-8')
    r = subprocess.run([sys.executable, os.path.join(CARTELLA, 'strumenti', 'prova_cruscotto_installato.py'),
                        os.path.join(finti, 'Gestionale.exe')], env=ambiente, capture_output=True, encoding='utf-8')
    cadute = [x[:80] for x in r.stdout.splitlines() if x.startswith('KO')]
    assert len(cadute) == 1 and cadute[0].startswith('KO permesso e chiavi protetti da Windows'), \
        (cadute, r.stdout[-300:], r.stderr[-600:])
    assert r.stdout.endswith('\n24 controlli, 23 a posto\n'), r.stdout[-300:]


def prova_lavoro():
    """L'ultima della raccolta: il filo resta acceso fino alla fine."""
    assert autoripara.NOMI_LAVORI['cruscotto'] == 'l\'invio dei numeri al cruscotto online'
    chiamate, vero = [], CI.passo

    def finto(fabbrica, adesso):                # conta, solleva la prima volta, non tocca il database
        chiamate.append(adesso)
        if len(chiamate) == 1:
            raise RuntimeError('guasto di prova')
        return adesso + timedelta(seconds=60)

    def aspetta(n):
        fine = time.monotonic() + 10
        while len(chiamate) < n and time.monotonic() < fine:
            time.sleep(0.02)
        return len(chiamate) >= n
    CI.passo = finto
    CI._sveglia.clear()                         # le prove di prima la lasciano accesa: il filo non aspetterebbe
    try:
        filo = CI.avvia(lambda: None, A.LUCCHETTO)
        assert filo is CI._thread and filo.name == 'cruscotto' and filo.daemon, filo
        assert CI._lucchetto is A.LUCCHETTO, 'il lucchetto di avvia non sostituisce quello del modulo'
        assert aspetta(1), 'il filo non chiama passo'
        time.sleep(0.3)
        assert len(chiamate) == 1, 'il filo non aspetta'
        CI.sveglia()
        assert aspetta(2) and filo.is_alive(), 'il filo si ferma dopo un errore'
        time.sleep(0.3)
        assert len(chiamate) == 2, 'sveglia() resta accesa'
        assert CI.avvia(lambda: None) is filo, 'un secondo filo'
    finally:
        CI.passo = vero


if __name__ == '__main__':
    for f in (prova_busta_si_apre, prova_intestazione_legata, prova_iv_nuovo, prova_busta_limiti,
              prova_chiave_e_collegamento, prova_cambia_chiave, prova_segreti_illeggibili, prova_proteggi_rigido,
              prova_errori_del_database, prova_senza_cryptography, prova_un_solo_import, prova_cinque_chiamate,
              prova_da_zero, prova_errori, prova_orologio, prova_date_senza_fuso, prova_scadenza, prova_solo_https,
              prova_permesso_mai_fuori, prova_aspetta_il_primo_orario, prova_orari_persi, prova_orologio_indietro,
              prova_riprova, prova_riprove_a_mano, prova_storico, prova_buste_giuste, prova_storico_una_volta,
              prova_lucchetto, prova_chiave_cambiata, prova_controlli_niente_parte, prova_guasto,
              prova_errore_dopo_spegni, prova_giro_senza_cryptography, prova_giro_segreti_illeggibili, prova_togli,
              prova_togli_guasto, prova_togli_esito_di_prima, prova_registro,
              prova_stato, prova_niente_segreti, prova_configura_si_apre, prova_salva, prova_accendi,
              prova_configura_lucchetto, prova_configura_illeggibili, prova_mostra, prova_cambia,
              prova_due_chiavi_di_fila, prova_richiesta_non_persa, prova_esito_di_prima, prova_errori_di_prima,
              prova_copia_rimessa, prova_manda_adesso, prova_configura_togli, prova_salva_mentre_toglie, prova_vedi_e_nomi,
              prova_altra_origine, prova_notifiche, prova_strumento_installato,
              prova_lavoro):                 # prova_lavoro per ultima
        prova(f)
    for e in esiti:
        print('%-6s %s %s' % e)
    rotte = [e for e in esiti if e[0] != 'OK']
    print('\n%d prove totali, %d superate, %d da sistemare' % (len(esiti), len(esiti) - len(rotte), len(rotte)))
    shutil.rmtree(PROVVISORIA, ignore_errors=True)
    sys.exit(1 if rotte else 0)
