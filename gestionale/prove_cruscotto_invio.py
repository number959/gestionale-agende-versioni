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
  stato con i suoi undici testi e l'avviso della scadenza, niente segreti
  nel registro; il filo 'cruscotto' (per ultima: resta acceso).

Il GitHub e' finto: HTTPS su 127.0.0.1, con un certificato fatto con openssl
alla prima prova che lo usa (come in prove_16.py). Prima di ogni prova
cruscotto_invio.API punta a una porta chiusa: nessuna prova va sul GitHub
vero, neanche per sbaglio.

Le buste si aprono qui con AESGCM, senza passare da cruscotto_busta. Solo
chiavi e permesso finti fatti qui (bytes(range(32)), bytes(range(32, 64)) e
'permesso_finto_123', piu' «_nuovo» quando serve un permesso nuovo); nomi
inventati; le date sono fisse (venerdi 11 dicembre 2026), tranne la scadenza
del permesso, che si conta da oggi."""
import base64
import email.utils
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
import comune  # noqa: E402
import cruscotto_busta  # noqa: E402
import cruscotto_invio as CI  # noqa: E402
import cruscotto_online as CO  # noqa: E402
import invii  # noqa: E402
import modelli  # noqa: E402
from sqlalchemy import delete, select  # noqa: E402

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
    for valore in ('boh:abc', 'chiaro:%%%'):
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

    try:
        sys.platform = 'win32'
        invii._dpapi = lambda dati, cifra: dati[::-1]       # una DPAPI finta che va: su Windows sempre «dpapi:»
        protetto = cruscotto_busta.proteggi('permesso_finto_123')
        assert protetto.startswith('dpapi:') and cruscotto_busta.svela(protetto) == 'permesso_finto_123', protetto[:6]
        invii._dpapi = rotta
        assert errore(ValueError, cruscotto_busta.proteggi, 'x') == cruscotto_busta.NON_PROTEGGE
        assert errore(ValueError, cruscotto_busta.svela, protetto) is not None, 'svela senza DPAPI'
    finally:
        sys.platform, invii._dpapi = piattaforma, dpapi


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
                    righe = [r for r in f.read().splitlines() if 'cryptography' in r]
                if righe:
                    nominano[os.path.join(cartella, nome)] = righe
    assert list(nominano) == ['cruscotto_busta.py'], list(nominano)
    importa = [r for r in nominano['cruscotto_busta.py'] if r.split()[0] in ('import', 'from')]
    assert importa and all(r[:1].isspace() for r in importa), importa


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
    cambia il corpo, o aspetta prima della risposta («pausa») o a metà del corpo («pausa_corpo»); «prima» e' una
    funzione che il finto chiama prima di rispondere, mentre chi ha fatto la chiamata aspetta."""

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
    assert corpi[3] == {'message': 'Dati del cruscotto', 'tree': ALBERO_NUOVO, 'parents': []}, corpi[3]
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
            ('GET ref', {'stato': 409}, False, CI.SPAZIO_VUOTO),
            ('POST commit', {'stato': 409}, False, CI.RIFIUTA),
            ('POST albero', {'stato': 422}, False, CI.RIFIUTA),
            ('GET ref', {'stato': 418}, False, CI.RIFIUTA),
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
    CI.ATTESA_RETE = ATTESA_VERA                    # su Windows una porta chiusa si dice tale dopo un paio di secondi
    CI.API = 'https://127.0.0.1:1'                  # nessuno ascolta
    assert errore_caricamento() == (True, CI.NON_RAGGIUNGIBILE)
    finto.azzera()
    CI.API, CI.contesto_tls = finto.radice, CONTESTO_VERO      # con i certificati veri quello finto non vale
    temporaneo, testo = errore_caricamento()
    assert temporaneo and testo.startswith('il certificato di GitHub non è valido:'), testo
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
    vero = CI._lucchetto
    CI._lucchetto = A.LUCCHETTO
    try:
        assert CO._lucchetto is A.LUCCHETTO and CI._lucchetto is A.LUCCHETTO
        CI.passo(fabbrica, ora(10, 10))
        filo = threading.Thread(target=CI.passo, args=(fabbrica, ora(10, 30)), daemon=True)
        filo.start()
        filo.join(20)
        assert not filo.is_alive(), 'passo non finisce in 20 secondi: il lucchetto chiuso due volte'
    finally:
        CI._lucchetto = vero
    assert libero == [True], 'il lucchetto del programma è chiuso mentre si carica'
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
    imposta(fabbrica, acceso='0', togli='1', storico_del='2026-12-11')
    assert CI.passo(fabbrica, ora(10, 10)) == ora(10, 11)
    assert finto.chiamate() == NOMI and json.loads(finto.richieste[2][4]) == {'tree': [
        {'path': 'README.md', 'mode': '100644', 'type': 'blob', 'content': CI.README}]}, finto.chiamate()
    assert (impostazione(fabbrica, 'togli'), impostazione(fabbrica, 'storico_del')) == ('', '')
    assert con_sessione(fabbrica, CI.registro)[0] == voce(ora(10, 10), 'dati tolti da internet')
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
    # senza organizzazione: il segno si toglie, niente da togliere, nessuna richiesta
    imposta(fabbrica, org='')
    CI.passo(fabbrica, ora(12, 31))
    assert giri(finto) == 4 and impostazione(fabbrica, 'togli') == '', finto.chiamate()
    assert con_sessione(fabbrica, CI.registro)[0] == voce(ora(12, 31), 'niente da togliere')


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
    imposta(fabbrica, ultimo_ok='2026-12-11T10:30')
    assert stato() == ('bene', CI.TUTTO_BENE % '10:30'), stato()
    imposta(fabbrica, ultimo_ok='2026-12-10T09:05')
    assert stato() == ('bene', CI.TUTTO_BENE % '9:05 del 10/12'), stato()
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
    try:
        filo = CI.avvia(lambda: None, A.LUCCHETTO)
        assert filo is CI._thread and filo.name == 'cruscotto' and filo.daemon, filo
        assert CI._lucchetto is A.LUCCHETTO, 'il lucchetto di avvia non sostituisce quello del modulo'
        assert aspetta(1), 'il filo non chiama passo'
        CI.sveglia()
        assert aspetta(2) and filo.is_alive(), 'il filo si ferma dopo un errore'
        assert CI.avvia(lambda: None) is filo, 'un secondo filo'
    finally:
        CI.passo = vero


if __name__ == '__main__':
    for f in (prova_busta_si_apre, prova_intestazione_legata, prova_iv_nuovo, prova_busta_limiti,
              prova_chiave_e_collegamento, prova_cambia_chiave, prova_segreti_illeggibili, prova_proteggi_rigido,
              prova_senza_cryptography, prova_un_solo_import, prova_cinque_chiamate, prova_da_zero, prova_errori,
              prova_orologio, prova_scadenza, prova_solo_https, prova_permesso_mai_fuori,
              prova_aspetta_il_primo_orario, prova_orari_persi, prova_orologio_indietro, prova_riprova, prova_storico,
              prova_buste_giuste, prova_lucchetto, prova_chiave_cambiata, prova_controlli_niente_parte, prova_guasto,
              prova_giro_senza_cryptography, prova_giro_segreti_illeggibili, prova_togli, prova_registro,
              prova_stato, prova_niente_segreti, prova_lavoro):                 # prova_lavoro per ultima
        prova(f)
    for e in esiti:
        print('%-6s %s %s' % e)
    rotte = [e for e in esiti if e[0] != 'OK']
    print('\n%d prove totali, %d superate, %d da sistemare' % (len(esiti), len(esiti) - len(rotte), len(rotte)))
    shutil.rmtree(PROVVISORIA, ignore_errors=True)
    sys.exit(1 if rotte else 0)
