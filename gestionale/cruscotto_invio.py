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
temporaneo (si riprova piu' tardi) o no (serve Giovanni).

Il lavoro in sottofondo (avvia: il filo 'cruscotto') chiama passo almeno una
volta al minuto. A ogni orario fisso (cruscotto_online.orari) passo fa un
giro: i pacchetti, le buste delle due chiavi, una carica sola; lo storico una
volta al giorno. Un errore che passa da solo si riprova dopo 2 e 10 minuti;
uno che blocca resta in cruscotto_errore fino a un giro riuscito. Gli orari
persi (PC spento, orologio spostato) si saltano: niente raffiche di invii. Il
lucchetto del programma si prende solo per scrivere l'esito, mai mentre si
fanno i pacchetti o si carica. Ogni giro lascia una voce nel registro degli
invii (registro); stato ne fa il testo per Configura, notifiche l'avviso per
la campanella delle altre pagine (registrata in fondo, con agganci)."""
import contextlib
import email.utils
import hashlib
import http.client
import itertools
import json
import logging
import re
import socket
import ssl
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import date, datetime, timedelta, timezone

from flask import url_for
from sqlalchemy import select

import accessi
import agganci
import aggiornamenti
import comune
import cruscotto_busta
import cruscotto_online
import invii
import modelli

API = 'https://api.github.com'                 # letta a ogni caricamento: le prove la cambiano
SPAZIO = 'dati-1'                              # il progetto dei dati, dentro l'organizzazione
# secondi per ogni attesa della rete (la connessione, ogni pezzo della risposta), non per la chiamata intera: oltre,
# «GitHub non risponde»
ATTESA_RETE = 30
# uno sha di git (SHA-1 o SHA-256): va nell'indirizzo o nel corpo della chiamata dopo, e nient'altro ci va
_SHA = re.compile('[0-9a-f]{40}|[0-9a-f]{64}')
# i caratteri dei permessi di GitHub, come li salva Configura: un a capo finirebbe nell'errore di http.client
_PERMESSO = re.compile('[A-Za-z0-9_]+')
# GitHub-Authentication-Token-Expiration, come «2027-03-04 10:00:00 +0100» o «2027-03-04 09:00:00 UTC»
_SCADENZA = re.compile(r'(\d{4}-\d{2}-\d{2}) \d{2}:\d{2}:\d{2} (?:UTC|[+-]\d{4})')

PERMESSO_RIFIUTATO = ("GitHub non accetta il permesso, o il nome dell'organizzazione è sbagliato: controlla il nome, o "
                      "chiedi a Giovanni un permesso nuovo. Se il permesso è nuovo, Giovanni deve ancora approvarlo.")
SPAZIO_VUOTO = "Lo spazio dei dati su GitHub è vuoto: va creato con «Add a README». Avvisa Giovanni."
RIFIUTA = "GitHub rifiuta il caricamento nello spazio dei dati: avvisa Giovanni."
OROLOGIO = "L'orologio di questo PC è sbagliato di %d minuti."
NON_RAGGIUNGIBILE = "internet non raggiungibile: riprovo più tardi"
NON_RISPONDE = "GitHub non risponde: riprovo più tardi"
NON_RISPONDE_ERRORE = "GitHub non risponde (errore %d): riprovo più tardi"
ASPETTARE = "GitHub chiede di aspettare: riprovo più tardi"
CERTIFICATO = "il certificato di GitHub non è valido: %s"          # %s = comune.spiega_certificato(e)
CONTROLLI = "Un pacchetto non è partito perché non ha passato i controlli. Avvisa Giovanni."
SCADE = "Il permesso scade il %s: chiedi a Giovanni quello nuovo."    # %s = GG/MM/AAAA
GUASTO = "Il cruscotto ha avuto un errore del programma: avvisa Giovanni."
DA_UNA_COPIA = ("il database è stato rimesso da una copia, o riparato. Se dopo quella copia hai cambiato una chiave, "
                "cambiala di nuovo; poi, se vuoi ancora i numeri su internet, premi «Accendi».")
# senza, GitHub scrive in ogni invio il nome e l'email di chi ha creato il permesso, e il progetto dei dati e' pubblico
AUTORE = {'name': 'Cruscotto', 'email': 'cruscotto@example.invalid'}
README = "Dati del cruscotto del gruppo, chiusi a chiave: si leggono solo con il collegamento giusto.\n"
# lo stato (stato); %s di un'ora = «10:30» se è di oggi, «10:30 del 10/12» se no
NON_TOLTI = "Spento, ma non sono riuscito a togliere i dati da internet: %s"
TOGLIERE = "Spento: tolgo i dati da internet appena GitHub risponde."
SPENTO_ERRORE = "Spento: %s"
SPENTO = "Spento: non manda niente."
BLOCCATO = "Acceso, ma non manda: %s"
DA_UN_ORA = "Acceso: non riesco a mandare da un'ora. C'è internet?"
RIPROVO = "Acceso: ultimo invio riuscito alle %s; riprovo tra poco."
PRIMO_FALLITO = "Acceso: il primo invio non è riuscito; riprovo tra poco."
TUTTO_BENE = "Acceso: ultimo invio alle %s, tutto bene."
PRIMO_INVIO = "Acceso: il primo invio parte il %s alle %s."          # GG/MM e H:MM
RIPRENDE = "Acceso: ultimo invio riuscito alle %s; il prossimo parte il %s alle %s."
NESSUN_GIORNO = "Acceso: nei prossimi due mesi non c'è un giorno di invio."
# le voci riuscite del registro: «inviati oggi», «inviati oggi e storico», «dati tolti da internet», «niente da
# togliere» e, da Configura, «cruscotto acceso», «permesso nuovo», «organizzazione nuova», «chiave nuova per la
# Direzione», «chiave nuova per il Reparto», «chiesto di togliere i dati»; quelle fallite hanno come esito il testo
# dell'errore


class ErroreCaricamento(Exception):
    """Il caricamento non e' riuscito: testo, per la segreteria, senza valori ricevuti; temporaneo, vero se basta
    riprovare piu' tardi, falso se serve qualcuno (il permesso, lo spazio dei dati, l'orologio del PC)."""

    def __init__(self, testo, temporaneo):
        super().__init__(testo)
        self.testo, self.temporaneo = testo, temporaneo


class _NessunRinvio(urllib.request.HTTPRedirectHandler):
    """Un rinvio non si segue, e la sua Location non si guarda nemmeno (alle cinque chiamate l'API di GitHub non ne
    fa): diventa un errore 3xx."""

    def http_error_302(self, req, fp, code, msg, headers):
        return None
    http_error_301 = http_error_303 = http_error_307 = http_error_308 = http_error_302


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
    dicono quando sono stati fatti, e la pagina lo confronta con la sua ora. Una Date senza il fuso e' in UTC. Senza
    Date, o con una che non si legge, nessun controllo."""
    try:
        ora = email.utils.parsedate_to_datetime(data)
        if ora.tzinfo is None:
            ora = ora.replace(tzinfo=timezone.utc)
        scarto = abs(ora.timestamp() - time.time())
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
                # di solito e' un antivirus che controlla la rete: non passa da solo, e va fra le notifiche
                raise ErroreCaricamento(CERTIFICATO % comune.spiega_certificato(e.reason), False)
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
    commit, _ = chiama('POST', 'commits', {'message': 'Dati del cruscotto', 'tree': albero, 'parents': [],
                                           'author': AUTORE}, 'sha')
    chiama('PATCH', 'refs/heads/main', {'sha': commit, 'force': True}, 'object', 'sha')
    return scadenza


# ============================================================ il lavoro in sottofondo
RITARDO = timedelta(minutes=2)      # quanto puo' tardare un orario fisso o una riprova; e fra due «Manda adesso»
RIPROVE = (timedelta(minutes=2), timedelta(minutes=10))     # dopo un errore che passa da solo
MINUTO = timedelta(minutes=1)
ORA = timedelta(hours=1)
VOCI = 20                           # le voci che il registro degli invii tiene
_FORMATO = '%Y-%m-%dT%H:%M'         # le ore salvate: AAAA-MM-GGTHH:MM

_lucchetto = threading.Lock()       # quello dei salvataggi del programma, da avvia(); questo solo senza
_sveglia = threading.Event()
_thread = None
_stato = {}


def _azzera():
    """Lo stato in memoria com'e' all'avvio del programma: fatto, l'ultimo orario fisso gia' considerato; riprove;
    ultimo, l'ora dell'ultimo passo acceso; chiesto e chiesto_alle, la richiesta di «Manda adesso» e la sua ora;
    togliere, l'attesa prima di riprovare a togliere i dati (da quando, fino a quando, l'organizzazione e il permesso
    salvato di quel tentativo)."""
    _stato.clear()
    _stato.update(fatto=None, riprove=[], ultimo=None, chiesto=False, chiesto_alle=None, togliere=None)


_azzera()


def _leggi(s, chiave):
    return modelli.leggi_impostazione(s, 'cruscotto_' + chiave)


def _scrivi(s, chiave, valore):
    modelli.scrivi_impostazione(s, 'cruscotto_' + chiave, valore)


@contextlib.contextmanager
def _per_scrivere(fabbrica):
    """Una sessione nuova sotto il lucchetto del programma, per scrivere l'esito; commit alla fine."""
    s = fabbrica()
    try:
        with _lucchetto:
            yield s
            s.commit()
    finally:
        s.close()


def _voce(s, adesso, esito, riuscito):
    """Una voce in cima al registro degli invii, che tiene le ultime VOCI."""
    voci = [{'ora': adesso.strftime(_FORMATO), 'esito': esito, 'riuscito': riuscito}] + registro(s)
    _scrivi(s, 'invii', json.dumps(voci[:VOCI], ensure_ascii=False))


def _errore(fabbrica, adesso, testo, spegni=False):
    """«Errore testo»: cruscotto_errore, se il cruscotto e' ancora acceso (durante il giro puo' arrivare «Spegni»), e
    una voce fallita, sotto il lucchetto e con commit; con spegni l'errore sempre, e anche il cruscotto spento."""
    with _per_scrivere(fabbrica) as s:
        if spegni:
            _scrivi(s, 'acceso', '0')
        if spegni or _leggi(s, 'acceso') == '1':
            _scrivi(s, 'errore', testo)
        _voce(s, adesso, testo, False)


class _Fermo(Exception):
    """Un giro che si ferma prima di caricare: il testo e' l'errore da scrivere."""


def _pacchetto(s, pubblico, adesso):
    """Il pacchetto «oggi» (pubblico None) o lo storico del pubblico, controllato (vedi _controllato)."""
    p, errori = cruscotto_online.pacchetto_controllato(s, pubblico, adesso)
    return _controllato(p, errori, 'storico ' + pubblico if pubblico else 'oggi')


def _controllato(p, errori, che_cosa):
    """Il pacchetto p, se passa i controlli (errori vuoto). Se no: tutti i loro messaggi nel registro, che qui e'
    l'unico posto dove si leggono (l'indirizzo dei dati ne scrive cinque: gli altri sono nella sua risposta), e
    _Fermo(CONTROLLI)."""
    if errori:
        logging.error('cruscotto online, %s: numeri che non tornano (%d in tutto): %s', che_cosa, len(errori),
                      '; '.join(errori))
        raise _Fermo(CONTROLLI)
    return p


def _buste(fabbrica, adesso, storico):
    """Quello che un giro carica, fatto in una sessione sua senza il lucchetto (nomi_stanze lo prende da se', solo
    per scrivere): (organizzazione, permesso salvato, permesso, i file, {pubblico: generazione della chiave usata}).
    _Fermo se un segreto non si legge, se un pacchetto non passa i controlli o se una busta non si chiude."""
    s = fabbrica()
    try:
        org, salvato = _leggi(s, 'org'), _leggi(s, 'permesso')
        try:
            permesso = cruscotto_busta.svela(salvato)
        except ValueError:
            raise _Fermo(cruscotto_busta.PERMESSO_ILLEGGIBILE)
        try:
            chiavi = {p: cruscotto_busta.chiave(s, p) for p in cruscotto_busta.PUBBLICI}
            if None in chiavi.values():
                raise ValueError('una chiave manca')
        except ValueError:
            raise _Fermo(cruscotto_busta.CHIAVI_ILLEGGIBILI)
        oggi = _pacchetto(s, None, adesso)
        storici = {}
        if storico:                 # si fa una volta sola: quello del Reparto e' lo stesso, senza gli incassi
            storici['direzione'] = _pacchetto(s, 'direzione', adesso)
            reparto = cruscotto_online.per_reparto(storici['direzione'])
            errori = cruscotto_online.controlla_pacchetto(reparto)
            storici['reparto'] = _controllato(reparto, errori, 'storico reparto')
        file = {'README.md': README}
        try:
            for pubblico, (chiave, generazione) in chiavi.items():
                file[pubblico + '-oggi.json'] = cruscotto_busta.chiudi(oggi, chiave, pubblico, generazione)
                if storico:
                    file[pubblico + '-storico.json'] = cruscotto_busta.chiudi(storici[pubblico], chiave, pubblico,
                                                                              generazione)
        except cruscotto_busta.ErroreBusta as e:
            raise _Fermo(str(e))
        s.commit()
    finally:
        s.close()
    return org, salvato, permesso, file, {p: g for p, (_, g) in chiavi.items()}


def _giro(fabbrica, adesso, storico):
    """Un giro: i pacchetti e le buste, una carica sola senza il lucchetto e senza transazioni aperte, l'esito
    scritto (vedi passo). 'riuscito', 'temporaneo' (un errore che passa da solo) o 'fallito'."""
    try:
        if not cruscotto_busta.disponibile():
            _errore(fabbrica, adesso, cruscotto_busta.NON_PARTE, spegni=True)
            return 'fallito'
        try:
            org, salvato, permesso, file, generazioni = _buste(fabbrica, adesso, storico)
        except _Fermo as e:
            _errore(fabbrica, adesso, str(e))
            return 'fallito'
        try:
            scade = carica(org, permesso, file)
        except ErroreCaricamento as e:
            with _per_scrivere(fabbrica) as s:
                # l'errore che blocca vale solo da acceso, e per l'organizzazione e il permesso usati: Configura puo'
                # averli cambiati
                if not e.temporaneo and [_leggi(s, k) for k in ('acceso', 'org', 'permesso')] == ['1', org, salvato]:
                    _scrivi(s, 'errore', e.testo)
                if storico:                 # chiesto a mano e non arrivato: la riprova deve rimandare anche quello
                    _scrivi(s, 'storico_del', '')
                _voce(s, adesso, e.testo, False)
            return 'temporaneo' if e.temporaneo else 'fallito'
        with _per_scrivere(fabbrica) as s:
            # come per l'errore: un invio finito verso l'organizzazione di prima non dice che quella nuova funziona
            if (_leggi(s, 'org'), _leggi(s, 'permesso')) == (org, salvato):
                _scrivi(s, 'ultimo_ok', adesso.strftime(_FORMATO))
                _scrivi(s, 'errore', '')
                if scade:
                    _scrivi(s, 'permesso_scade', scade.isoformat())
                # con una chiave cambiata intanto, lo storico mandato non si apre con il collegamento nuovo: si rimanda
                if storico and all(_leggi(s, 'generazione_' + p) == str(g) for p, g in generazioni.items()):
                    _scrivi(s, 'storico_del', adesso.date().isoformat())
            _voce(s, adesso, 'inviati oggi e storico' if storico else 'inviati oggi', True)
        return 'riuscito'
    except Exception:
        logging.exception('cruscotto online: giro non riuscito')
        _errore(fabbrica, adesso, GUASTO)
        return 'fallito'


def _togli(fabbrica, adesso, org, salvato):
    """Toglie i dati da GitHub, anche da spento: carica da zero il solo README. Riuscito, o lo spazio dei dati vuoto
    (non c'e' niente da togliere), o senza organizzazione o permesso (non e' mai partito niente): il segno si toglie. Se
    no l'errore resta scritto (quello che blocca, o un guasto, anche in cruscotto_errore) e si riprova dopo 10 minuti, o
    dopo un'ora se blocca."""
    _stato['togliere'] = (adesso, adesso + ORA, org, salvato)      # se qualcosa va storto, fra un'ora
    da_togliere = org and salvato
    try:
        if da_togliere:
            try:
                permesso = cruscotto_busta.svela(salvato)
            except ValueError:
                raise ErroreCaricamento(cruscotto_busta.PERMESSO_ILLEGGIBILE, False)
            try:
                carica(org, permesso, {'README.md': README}, da_zero=True)
            except ErroreCaricamento as e:
                if e.testo != SPAZIO_VUOTO:
                    raise
        with _per_scrivere(fabbrica) as s:
            for chiave in ('togli', 'storico_del', 'ultimo_ok', 'errore'):
                _scrivi(s, chiave, '')
            _voce(s, adesso, 'dati tolti da internet' if da_togliere else 'niente da togliere', True)
        _stato['togliere'] = None
        return
    except ErroreCaricamento as e:
        testo, temporaneo = e.testo, e.temporaneo
    except Exception:
        logging.exception('cruscotto online: i dati non si tolgono da internet')
        testo, temporaneo = GUASTO, False
    if temporaneo:
        _stato['togliere'] = (adesso, adesso + timedelta(minutes=10), org, salvato)
    with _per_scrivere(fabbrica) as s:
        # come in _giro: solo per l'organizzazione e il permesso usati, e se c'e' ancora il segno
        if not temporaneo and [_leggi(s, k) for k in ('togli', 'org', 'permesso')] == ['1', org, salvato]:
            _scrivi(s, 'errore', testo)
        _voce(s, adesso, testo, False)


def passo(fabbrica, adesso):
    """Un giro del lavoro, all'ora adesso: restituisce quando guardare di nuovo. Nessuna eccezione esce: un errore va
    nel registro al piu' una volta all'ora, e si riguarda fra un minuto.

    1. togliere i dati, anche da spento, se c'e' il segno e il tentativo e' dovuto;
    2. «Manda adesso»: da spento la richiesta si butta, da acceso un giro con lo storico, subito, e le riprove come per
       quello del punto 5;
    3. da spento nient'altro;
    4. all'avvio, o con l'orologio tornato indietro, si riparte da adesso;
    5. all'ultimo orario fisso passato da al piu' 2 minuti un giro (lo storico se oggi non e' ancora partito), con le
       riprove dopo 2 e 10 minuti se l'errore passa da solo; se no una riprova dovuta. Gli orari e le riprove persi
       da piu' di 2 minuti si saltano;
    6. si riguarda al prossimo orario fisso o alla prossima riprova."""
    try:
        return _passo(fabbrica, adesso)
    except Exception:
        invii._registra_errore('cruscotto online')
        return adesso + MINUTO


def _passo(fabbrica, adesso):
    s = fabbrica()
    try:
        org, salvato, togli = (_leggi(s, k) for k in ('org', 'permesso', 'togli'))
    finally:
        s.close()
    attesa = _stato['togliere']
    if togli != '1':
        _stato['togliere'] = None
    elif attesa is None or attesa[2:] != (org, salvato) or not attesa[0] <= adesso < attesa[1]:
        _togli(fabbrica, adesso, org, salvato)
    a_mano = _stato['chiesto']
    if a_mano:
        # solo se c'era, e prima di leggere acceso: se no si perde una richiesta arrivata proprio adesso, o fatta
        # appena riacceso mentre si toglievano i dati
        _stato['chiesto'] = False
        s = fabbrica()
        try:
            a_mano = _leggi(s, 'acceso') == '1'
        finally:
            s.close()
    esito = _giro(fabbrica, adesso, True) if a_mano else None
    s = fabbrica()
    try:
        if _leggi(s, 'acceso') != '1':
            _stato.update(fatto=None, riprove=[])
            return adesso + MINUTO
        if _stato['fatto'] is None or adesso < _stato['ultimo'] - MINUTO:
            _stato.update(fatto=adesso, riprove=[])
        _stato['ultimo'] = adesso
        t = max((o for o in cruscotto_online.orari(s, adesso.date()) if _stato['fatto'] < o <= adesso), default=None)
        r = max((o for o in _stato['riprove'] if o <= adesso), default=None)
        storico = _leggi(s, 'storico_del') != adesso.date().isoformat()
        prossimo = cruscotto_online.prossimo_orario(s, adesso)
    finally:
        s.close()           # il giro carica senza transazioni aperte
    # l'orario e le riprove di adesso contano come fatti gia' prima del giro: anche se il giro si rompe, non si rifanno
    _stato['fatto'] = t or _stato['fatto']
    _stato['riprove'] = [o for o in _stato['riprove'] if o > adesso]
    nuovo = a_mano or (t and adesso - t <= RITARDO)     # se no una riprova: se non riesce non ne mette altre
    if not a_mano and (nuovo or (r and adesso - r <= RITARDO)):
        esito = _giro(fabbrica, adesso, storico)
    if nuovo or esito in ('riuscito', 'fallito'):
        _stato['riprove'] = [adesso + d for d in RIPROVE] if esito == 'temporaneo' else []
    return min(_stato['riprove'] + ([prossimo] if prossimo else []), default=adesso + MINUTO)


def sveglia():
    _sveglia.set()


def avvia(fabbrica, lucchetto=None):
    """Il filo 'cruscotto': chiama passo e aspetta fino all'ora che passo restituisce (da 1 a 60 secondi), o meno se
    sveglia() lo chiama. lucchetto: quello dei salvataggi del programma."""
    global _thread, _lucchetto
    if lucchetto is not None:
        _lucchetto = lucchetto
    if _thread is not None and _thread.is_alive():
        return _thread

    def lavoro():
        while True:
            try:
                attesa = (passo(fabbrica, datetime.now()) - datetime.now()).total_seconds()
            except Exception:
                invii._registra_errore('filo del cruscotto online')
                attesa = 60
            _sveglia.wait(max(1, min(60, attesa)))
            _sveglia.clear()
    _thread = threading.Thread(target=lavoro, name='cruscotto', daemon=True)
    _thread.start()
    return _thread


def chiedi_invio(adesso, subito=False):
    """«Manda adesso»: False se l'ultima richiesta e' di meno di 2 minuti fa (con subito quei minuti non contano); se
    no la segna per il passo dopo, sveglia il filo e da' True."""
    prima = _stato['chiesto_alle']
    if not subito and prima is not None and timedelta(0) <= adesso - prima < RITARDO:
        return False
    _stato.update(chiesto=True, chiesto_alle=adesso)
    sveglia()
    return True


# ============================================================ una copia di sicurezza rimessa
def istantanea(s):
    """Le impostazioni del cruscotto come sono adesso, per copia_rimessa: tutte tranne i numeri delle stanze, che
    seguono le stanze della copia."""
    return {r.chiave: r.valore for r in s.scalars(select(modelli.Impostazione))
            if r.chiave.startswith('cruscotto_') and r.chiave != 'cruscotto_stanze'}


def copia_rimessa(fabbrica, prima=None):
    """Dopo una copia di sicurezza rimessa (chi chiama tiene gia' fermi i salvataggi) il cruscotto resta com'era prima,
    istantanea(): con la copia ripartivano i numeri chiusi con la chiave appena cambiata, o quelli tolti da internet.
    Se com'era non si sa (una riparazione, un PC dove non c'era ancora) si spegne, e dice che cosa guardare: anche se
    era gia' spento, perche' «Accendi» userebbe le chiavi della copia."""
    s = fabbrica()
    try:
        if prima and prima.get('cruscotto_org'):
            for chiave in {**istantanea(s), **prima}:
                modelli.scrivi_impostazione(s, chiave, prima.get(chiave, ''))
            _scrivi(s, 'storico_del', '')       # i giorni passati sono quelli della copia: lo storico si rimanda
        elif _leggi(s, 'acceso') == '1' or _leggi(s, 'chiave_direzione'):
            _scrivi(s, 'acceso', '0')
            _scrivi(s, 'errore', DA_UNA_COPIA)
        s.commit()
    finally:
        s.close()


# ============================================================ per Configura
def registro(s):
    """Le voci del registro degli invii, {'ora', 'esito', 'riuscito'}, la piu' nuova prima. Un valore rovinato vale
    come vuoto, con una riga nel registro del programma senza il valore: la voce dopo lo riscrive."""
    valore = _leggi(s, 'invii')
    if not valore:
        return []
    try:
        voci = json.loads(valore)
        if isinstance(voci, list) and all(
                isinstance(v, dict) and set(v) == {'ora', 'esito', 'riuscito'} and isinstance(v['esito'], str)
                and isinstance(v['riuscito'], bool) and datetime.strptime(v['ora'], _FORMATO) for v in voci):
            return voci
    except (ValueError, TypeError, RecursionError):
        pass
    logging.warning('cruscotto online: il registro degli invii non si legge, vale come vuoto')
    return []


def _salvata(s, chiave, formato):
    """L'ora salvata in cruscotto_<chiave>; None se manca o non si legge (allora con una riga nel registro, senza il
    valore)."""
    valore = _leggi(s, chiave)
    try:
        return datetime.strptime(valore, formato) if valore else None
    except ValueError:
        logging.warning('cruscotto online: cruscotto_%s non si legge, vale come vuoto', chiave)
        return None


def _hmm(t):
    return '%d:%02d' % (t.hour, t.minute)


def _quando(t, adesso):
    """Un'ora per lo stato: «10:30» se e' di oggi, «10:30 del 10/12» se no."""
    return _hmm(t) if t.date() == adesso.date() else _hmm(t) + t.strftime(' del %d/%m')


def stato(s, adesso):
    """(livello, testo) del cruscotto: livello 'spento', 'bene', 'attenzione' o 'errore'; la prima riga che vale."""
    voci, errore = registro(s), _leggi(s, 'errore')
    fallite = list(itertools.takewhile(lambda v: not v['riuscito'], voci))     # le ultime voci, se fallite
    if _leggi(s, 'togli') == '1':
        return ('errore', NON_TOLTI % fallite[0]['esito']) if fallite else ('attenzione', TOGLIERE)
    if _leggi(s, 'acceso') != '1':
        return ('errore', SPENTO_ERRORE % errore) if errore else ('spento', SPENTO)
    if errore:
        return 'errore', BLOCCATO % errore
    if fallite and adesso - datetime.strptime(fallite[-1]['ora'], _FORMATO) > ORA:
        return 'errore', DA_UN_ORA
    ultimo_ok = _salvata(s, 'ultimo_ok', _FORMATO)
    if fallite:
        return 'attenzione', (RIPROVO % _quando(ultimo_ok, adesso) if ultimo_ok else PRIMO_FALLITO)
    if ultimo_ok and voci and voci[0]['esito'].startswith('inviati'):
        return 'bene', TUTTO_BENE % _quando(ultimo_ok, adesso)
    # se l'ultima voce e' una novita' (riacceso, un permesso nuovo) non si sa ancora se funziona: lo dira' il prossimo
    prossimo = cruscotto_online.prossimo_orario(s, adesso)
    if not prossimo:
        return 'attenzione', NESSUN_GIORNO
    quando = prossimo.strftime('%d/%m'), _hmm(prossimo)
    return 'bene', (RIPRENDE % (_quando(ultimo_ok, adesso), *quando) if ultimo_ok else PRIMO_INVIO % quando)


def avviso_scadenza(s, adesso):
    """SCADE con il giorno, se il permesso salvato scade fra 0 e 30 giorni; se no ''."""
    scade = _salvata(s, 'permesso_scade', '%Y-%m-%d')
    if scade and 0 <= (scade.date() - adesso.date()).days <= 30:
        return SCADE % scade.strftime('%d/%m/%Y')
    return ''


def notifiche(s, adesso):
    """Le notifiche per le altre pagine (come invii.notifiche): l'errore che blocca, anche da spento, e, da acceso, il
    permesso che scade. Un errore che passa da solo non ne da'."""
    acceso, errore = _leggi(s, 'acceso') == '1', _leggi(s, 'errore')
    trovate = []
    if errore:
        # la chiave viene dal testo: chiusa una volta, la notifica non torna a ogni giro che si ferma per lo stesso
        trovate.append(('errore', (BLOCCATO if acceso else SPENTO_ERRORE) % errore,
                        'cruscotto-errore-' + hashlib.sha256(errore.encode('utf-8')).hexdigest()[:8]))
    scade = avviso_scadenza(s, adesso) if acceso else ''
    if scade:
        trovate.append(('normale', scade, 'cruscotto-scade-' + _leggi(s, 'permesso_scade')))
    return [{'chiave': chiave, 'titolo': 'Cruscotto online', 'testo': testo,
             'link': url_for('cruscotto_configura.pagina'), 'azioni': [], 'livello': livello}
            for livello, testo, chiave in trovate]


# nella campanella dopo gli aggiornamenti; è del Sistema (dagli altri PC non si mostra)
agganci.registra_notifiche('nucleo', 'cruscotto online', lambda s, struttura_id, adesso: notifiche(s, adesso),
                           ordine=45, chiavi=(('cruscotto-', accessi.SISTEMA, None),))
