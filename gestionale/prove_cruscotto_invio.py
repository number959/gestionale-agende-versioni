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
  registro né nei testi degli errori.

Il GitHub e' finto: HTTPS su 127.0.0.1, con un certificato fatto con openssl
alla prima prova che lo usa (come in prove_16.py). Prima di ogni prova
cruscotto_invio.API punta a una porta chiusa: nessuna prova va sul GitHub
vero, neanche per sbaglio.

Le buste si aprono qui con AESGCM, senza passare da cruscotto_busta. Solo
chiavi e permesso finti fatti qui (bytes(range(32)), bytes(range(32, 64)) e
'permesso_finto_123'); nomi inventati; le date sono fisse (venerdi 11
dicembre 2026), tranne la scadenza del permesso, che si conta da oggi."""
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
from datetime import date, timedelta
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

CARTELLA = os.path.dirname(os.path.abspath(__file__))
PROVVISORIA = tempfile.mkdtemp(prefix='prove_cruscotto_invio_')
os.environ['LOCALAPPDATA'] = os.path.join(PROVVISORIA, 'localappdata')
os.environ['NO_PROXY'] = os.environ['no_proxy'] = '127.0.0.1,localhost'
sys.path.insert(0, CARTELLA)
logging.getLogger().setLevel(logging.CRITICAL)

import aggiornamenti  # noqa: E402
import app as A  # noqa: E402
import comune  # noqa: E402
import cruscotto_busta  # noqa: E402
import cruscotto_invio as CI  # noqa: E402
import invii  # noqa: E402
import modelli  # noqa: E402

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
    cambia il corpo, o aspetta prima della risposta («pausa») o a metà del corpo («pausa_corpo»)."""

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


if __name__ == '__main__':
    for f in (prova_busta_si_apre, prova_intestazione_legata, prova_iv_nuovo, prova_busta_limiti,
              prova_chiave_e_collegamento, prova_cambia_chiave, prova_segreti_illeggibili, prova_proteggi_rigido,
              prova_senza_cryptography, prova_un_solo_import, prova_cinque_chiamate, prova_da_zero, prova_errori,
              prova_orologio, prova_scadenza, prova_solo_https, prova_permesso_mai_fuori):
        prova(f)
    for e in esiti:
        print('%-6s %s %s' % e)
    rotte = [e for e in esiti if e[0] != 'OK']
    print('\n%d prove totali, %d superate, %d da sistemare' % (len(esiti), len(esiti) - len(rotte), len(rotte)))
    shutil.rmtree(PROVVISORIA, ignore_errors=True)
    sys.exit(1 if rotte else 0)
