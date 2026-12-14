# -*- coding: utf-8 -*-
"""Il cruscotto online, passo 2: i numeri mandati su GitHub.

carica mette i file del cruscotto (le buste e il README) nella radice del
progetto <organizzazione>/dati-1, ramo main, con cinque chiamate della Git
Data API: legge dove sta main e il suo commit, fa l'albero con i file, un
commit senza genitori e sposta main su di lui (force). Cosi' il progetto dei
dati non accumula storia: c'e' solo l'ultimo invio.

Il permesso (il token di GitHub) va solo nell'intestazione Authorization, che
non passa a un altro indirizzo, e un rinvio non si segue mai. Il permesso non
va nel registro, in un indirizzo o in un messaggio d'errore. Ogni cosa che non
va diventa un ErroreCaricamento: il testo per la segreteria e se e'
temporaneo (si riprova piu' tardi) o no (serve Giovanni)."""
import email.utils
import http.client
import json
import re
import socket
import ssl
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import date, timedelta

import aggiornamenti
import comune

API = 'https://api.github.com'                 # letta a ogni caricamento: le prove la cambiano
SPAZIO = 'dati-1'                              # il progetto dei dati, dentro l'organizzazione
ATTESA_RETE = 30                               # secondi per ogni chiamata: oltre, «GitHub non risponde»
# uno sha di git (SHA-1 o SHA-256): va nell'indirizzo o nel corpo della chiamata dopo, e nient'altro ci va
_SHA = re.compile('[0-9a-f]{40}|[0-9a-f]{64}')
# i caratteri dei permessi di GitHub, come li salva Configura: un a capo finirebbe nell'errore di http.client
_PERMESSO = re.compile('[A-Za-z0-9_]+')
# GitHub-Authentication-Token-Expiration, come «2027-03-04 10:00:00 +0100» o «2027-03-04 09:00:00 UTC»
_SCADENZA = re.compile(r'(\d{4}-\d{2}-\d{2}) \d{2}:\d{2}:\d{2} (?:UTC|[+-]\d{4})')

PERMESSO_RIFIUTATO = ("GitHub non accetta il permesso: chiedi a Giovanni un permesso nuovo. Se il permesso è nuovo, "
                      "Giovanni deve ancora approvarlo.")
SPAZIO_VUOTO = "Lo spazio dei dati su GitHub è vuoto: va creato con «Add a README». Avvisa Giovanni."
RIFIUTA = "GitHub rifiuta il caricamento nello spazio dei dati: avvisa Giovanni."
OROLOGIO = "L'orologio di questo PC è sbagliato di %d minuti."
NON_RAGGIUNGIBILE = "internet non raggiungibile: riprovo più tardi"
NON_RISPONDE = "GitHub non risponde: riprovo più tardi"
NON_RISPONDE_ERRORE = "GitHub non risponde (errore %d): riprovo più tardi"
ASPETTARE = "GitHub chiede di aspettare: riprovo più tardi"
CERTIFICATO = "il certificato di GitHub non è valido: %s"          # %s = comune.spiega_certificato(e)


class ErroreCaricamento(Exception):
    """Il caricamento non e' riuscito: testo, per la segreteria, senza valori ricevuti; temporaneo, vero se basta
    riprovare piu' tardi, falso se serve qualcuno (il permesso, lo spazio dei dati, l'orologio del PC)."""

    def __init__(self, testo, temporaneo):
        super().__init__(testo)
        self.testo, self.temporaneo = testo, temporaneo


class _NessunRinvio(urllib.request.HTTPRedirectHandler):
    """Un rinvio non si segue (alle cinque chiamate l'API di GitHub non ne fa): diventa un errore 3xx."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def contesto_tls():
    """La connessione protetta del programma (comune.contesto_tls); le prove la sostituiscono."""
    return comune.contesto_tls()


def _errore_http(e, primo):
    """L'ErroreCaricamento di una risposta con uno stato d'errore; primo: la prima chiamata (il ref di main)."""
    codice = e.code
    attesa = 'retry-after' in e.headers or e.headers.get('x-ratelimit-remaining', '').strip() == '0'
    if 300 <= codice < 400:
        return ErroreCaricamento(PERMESSO_RIFIUTATO, False)
    if codice == 429 or (codice == 403 and attesa):
        return ErroreCaricamento(ASPETTARE, True)
    if codice in (401, 403, 404):
        return ErroreCaricamento(PERMESSO_RIFIUTATO, False)
    if codice == 409 and primo:                 # cosi' GitHub dice di un progetto senza nemmeno un file
        return ErroreCaricamento(SPAZIO_VUOTO, False)
    if 400 <= codice < 500:
        return ErroreCaricamento(RIFIUTA, False)
    return ErroreCaricamento(NON_RISPONDE_ERRORE % codice, True)      # 5xx, o uno stato strano


def _controlla_orologio(data):
    """OROLOGIO se l'ora di GitHub (l'intestazione Date) e quella del PC distano piu' di 10 minuti: i pacchetti
    dicono quando sono stati fatti, e la pagina lo confronta con la sua ora. Senza Date, o con una che non si legge,
    nessun controllo."""
    try:
        scarto = abs(email.utils.parsedate_to_datetime(data).timestamp() - time.time())
    except (TypeError, ValueError, OverflowError, OSError):
        return
    if scarto > 10 * 60:
        raise ErroreCaricamento(OROLOGIO % round(scarto / 60), False)


def _scadenza(testo):
    """Il giorno in cui scade il permesso, come lo scrive GitHub: il giorno scritto, senza conti di fuso. None se
    manca, se non si legge o se non e' credibile (gia' passato, o piu' di un anno avanti)."""
    trovato = _SCADENZA.fullmatch((testo or '').strip())
    try:
        giorno = date.fromisoformat(trovato.group(1)) if trovato else None
    except ValueError:
        return None
    oggi = date.today()
    return giorno if giorno and oggi <= giorno <= oggi + timedelta(days=367) else None


def carica(org, permesso, file, da_zero=False):
    """Mette i file (nome -> contenuto) nella radice di <org>/dati-1, ramo main, in un commit solo: con da_zero
    l'albero ha solo questi file, se no gli altri restano. Restituisce il giorno in cui scade il permesso, se GitHub
    lo dice, se no None. ValueError se API non e' https; un problema della rete, di GitHub o del permesso e' un
    ErroreCaricamento."""
    api = API
    if not api.startswith('https://'):
        raise ValueError('il cruscotto manda i dati solo in https')
    if not _PERMESSO.fullmatch(permesso):
        raise ErroreCaricamento(PERMESSO_RIFIUTATO, False)
    apertura = urllib.request.build_opener(urllib.request.HTTPSHandler(context=contesto_tls()), _NessunRinvio)
    git = '%s/repos/%s/%s/git/' % (api, urllib.parse.quote(org, safe=''), SPAZIO)

    def chiama(metodo, percorso, corpo, *chiavi, primo=False):
        """Una chiamata: (lo sha che nella risposta sta sotto chiavi, le intestazioni della risposta)."""
        richiesta = urllib.request.Request(git + percorso, method=metodo, headers={
            'Accept': 'application/vnd.github+json',
            'User-Agent': 'GestionaleAgende/%s (%s)' % (comune.VERSIONE, aggiornamenti.VARIANTE)})
        if corpo is not None:
            richiesta.data = json.dumps(corpo).encode('utf-8')
            richiesta.add_header('Content-Type', 'application/json')
        richiesta.add_unredirected_header('Authorization', 'Bearer ' + permesso)
        try:
            with apertura.open(richiesta, timeout=ATTESA_RETE) as risposta:
                dati, intestazioni = risposta.read(), risposta.headers
        except urllib.error.HTTPError as e:
            raise _errore_http(e, primo)
        except urllib.error.URLError as e:
            if isinstance(e.reason, ssl.SSLCertVerificationError):
                raise ErroreCaricamento(CERTIFICATO % comune.spiega_certificato(e.reason), True)
            if isinstance(e.reason, (TimeoutError, socket.timeout)):
                raise ErroreCaricamento(NON_RISPONDE, True)
            raise ErroreCaricamento(NON_RAGGIUNGIBILE, True)
        except (OSError, http.client.HTTPException):     # il tempo finito, o la risposta interrotta a meta'
            raise ErroreCaricamento(NON_RISPONDE, True)
        try:
            valore = json.loads(dati)
        except (ValueError, RecursionError):
            valore = None
        for chiave in chiavi:
            valore = valore.get(chiave) if isinstance(valore, dict) else None
        if not (isinstance(valore, str) and _SHA.fullmatch(valore)):
            raise ErroreCaricamento(NON_RISPONDE, True)
        return valore, intestazioni

    ref, prima = chiama('GET', 'ref/heads/main', None, 'object', 'sha', primo=True)
    _controlla_orologio(prima.get('Date'))
    scadenza = _scadenza(prima.get('GitHub-Authentication-Token-Expiration'))
    base, _ = chiama('GET', 'commits/' + ref, None, 'tree', 'sha')
    voci = [{'path': nome, 'mode': '100644', 'type': 'blob', 'content': file[nome]} for nome in sorted(file)]
    albero, _ = chiama('POST', 'trees', {'tree': voci} if da_zero else {'base_tree': base, 'tree': voci}, 'sha')
    commit, _ = chiama('POST', 'commits', {'message': 'Dati del cruscotto', 'tree': albero, 'parents': []}, 'sha')
    chiama('PATCH', 'refs/heads/main', {'sha': commit, 'force': True}, 'object', 'sha')
    return scadenza
