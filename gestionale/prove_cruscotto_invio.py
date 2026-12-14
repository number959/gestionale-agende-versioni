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
  funzioni.

Le buste si aprono qui con AESGCM, senza passare da cruscotto_busta. Solo
chiavi finte fatte qui (bytes(range(32)) e bytes(range(32, 64))); nomi
inventati; le date sono fisse (venerdi 11 dicembre 2026)."""
import base64
import importlib
import json
import logging
import os
import re
import shutil
import sys
import tempfile
import traceback

CARTELLA = os.path.dirname(os.path.abspath(__file__))
PROVVISORIA = tempfile.mkdtemp(prefix='prove_cruscotto_invio_')
os.environ['LOCALAPPDATA'] = os.path.join(PROVVISORIA, 'localappdata')
os.environ['NO_PROXY'] = os.environ['no_proxy'] = '127.0.0.1,localhost'
sys.path.insert(0, CARTELLA)
logging.getLogger().setLevel(logging.CRITICAL)

import app as A  # noqa: E402
import cruscotto_busta  # noqa: E402
import invii  # noqa: E402
import modelli  # noqa: E402

A.app.config['TESTING'] = True
esiti, _n = [], [0]
SOLO = [x for x in os.environ.get('PROVE_SOLO', '').split(',') if x]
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


if __name__ == '__main__':
    for f in (prova_busta_si_apre, prova_intestazione_legata, prova_iv_nuovo, prova_busta_limiti,
              prova_chiave_e_collegamento, prova_cambia_chiave, prova_segreti_illeggibili, prova_proteggi_rigido,
              prova_senza_cryptography, prova_un_solo_import):
        prova(f)
    for e in esiti:
        print('%-6s %s %s' % e)
    rotte = [e for e in esiti if e[0] != 'OK']
    print('\n%d prove totali, %d superate, %d da sistemare' % (len(esiti), len(esiti) - len(rotte), len(rotte)))
    shutil.rmtree(PROVVISORIA, ignore_errors=True)
    sys.exit(1 if rotte else 0)
