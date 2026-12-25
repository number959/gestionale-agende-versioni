# -*- coding: utf-8 -*-
"""Il cruscotto online, passo 2: la busta, le chiavi e i segreti.

I pacchetti del cruscotto (cruscotto_online.py) escono dal PC chiusi in una
busta: AES-256-GCM con la chiave di chi li legge, la Direzione o il Reparto.
La chiave sta solo nel collegamento, dato di persona. La busta e' un JSON con
due parti: l'intestazione (formato, pubblico, generazione della chiave,
file), che si legge ma e' legata al sigillo, e il sigillo (IV, testo cifrato
ed etichetta). Prima di chiudere, il pacchetto si allunga con spazi fino a un
multiplo fisso: la grandezza della busta non dice quando cambia un numero.

Le chiavi e il permesso di GitHub si salvano nelle impostazioni protetti con
la protezione dati di Windows (DPAPI, invii._dpapi): li legge solo lo stesso
utente sullo stesso PC. A differenza delle password delle email
(invii.proteggi), su Windows mai il ripiego in chiaro: se DPAPI non va, il
cruscotto resta spento.

cryptography si importa solo qui, e solo dentro le funzioni: senza, il
programma parte lo stesso e il cruscotto dice NON_PARTE."""
import base64
import json
import os
import re
import sys

import invii
import modelli

FORMATO = 'cruscotto-busta-aes/1'
BLOCCO = {'oggi': 4096, 'storico': 65536}      # il testo si allunga con spazi fino al multiplo successivo
MASSIMO = 2097152                              # byte del pacchetto, prima degli spazi
PUBBLICI = ('direzione', 'reparto')

NON_PARTE = "Il cruscotto online non può partire: manca un pezzo del programma. Avvisa Giovanni."
NON_PROTEGGE = ("Windows non riesce a proteggere i segreti del cruscotto su questo PC: il cruscotto resta spento. "
                "Avvisa Giovanni.")
CHIAVI_ILLEGGIBILI = ("Le chiavi del cruscotto non si leggono su questo PC o con questo utente di Windows: crea chiavi "
                      "nuove in Configura → Cruscotto online e ridai i collegamenti di persona.")
PERMESSO_ILLEGGIBILE = ("Il permesso del cruscotto non si legge su questo PC o con questo utente di Windows: incollane "
                        "uno nuovo in Configura → Cruscotto online.")

_GENERAZIONE = re.compile('[1-9][0-9]{0,5}')   # da 1 a 999999, scritta come la scrive cambia_chiave
_TESTO_CHIAVE = re.compile('[A-Za-z0-9_-]{43}')  # 32 byte in base64url senza «=»


class ErroreBusta(Exception):
    """Una busta che non si chiude: il testo dice perche'. Nel testo nessun valore ricevuto, solo il tipo gia'
    controllato e le grandezze: con gli argomenti scambiati, un valore ricevuto potrebbe essere la chiave."""


def disponibile():
    """Vero se cryptography si importa, con la sua parte compilata."""
    try:
        from cryptography.hazmat.primitives.ciphers.aead import AESGCM  # noqa: F401
    except ImportError:
        return False
    return True


def _b64u(dati):
    return base64.urlsafe_b64encode(dati).rstrip(b'=').decode('ascii')


def nuova_chiave():
    return os.urandom(32)


def testo_chiave(chiave):
    """La chiave come si scrive nel collegamento e nelle impostazioni: base64url senza «=», 43 caratteri."""
    return _b64u(chiave)


def collegamento(org, pubblico, chiave, generazione):
    """Il collegamento del pubblico: la chiave sta nel frammento (#), che il browser non manda a nessun sito."""
    return 'https://%s.github.io/cruscotto/#p=%s.%d&k=%s' % (org, pubblico, generazione, testo_chiave(chiave))


def chiudi(pacchetto, chiave, pubblico, generazione):
    """La busta, in JSON compatto, del pacchetto («oggi» o «storico») per il pubblico, con la sua chiave di 32 byte e
    la sua generazione. ErroreBusta se manca cryptography o se qualcosa non va."""
    try:
        from cryptography.hazmat.primitives.ciphers.aead import AESGCM
    except ImportError:
        raise ErroreBusta(NON_PARTE) from None
    file = pacchetto.get('tipo')
    if pubblico not in PUBBLICI:
        raise ErroreBusta('La busta non si chiude: il pubblico deve essere la direzione o il reparto. Avvisa Giovanni.')
    if type(generazione) is not int or not 1 <= generazione <= 999999:
        raise ErroreBusta('La busta non si chiude: la generazione della chiave deve essere un numero da 1 a 999999. '
                          'Avvisa Giovanni.')
    if not isinstance(chiave, bytes) or len(chiave) != 32:      # con 16 o 24 byte AES chiude lo stesso, piu' debole
        raise ErroreBusta('La busta non si chiude: la chiave deve essere di 32 byte. Avvisa Giovanni.')
    if file not in ('oggi', 'storico'):
        raise ErroreBusta('La busta non si chiude: il tipo del pacchetto deve essere «oggi» o «storico». '
                          'Avvisa Giovanni.')
    if file == 'storico' and pacchetto.get('pubblico') != pubblico:
        raise ErroreBusta('La busta non si chiude: lo storico è di un altro pubblico. Avvisa Giovanni.')
    testo = json.dumps(pacchetto, separators=(',', ':'), ensure_ascii=False, allow_nan=False).encode('utf-8')
    if len(testo) > MASSIMO:
        raise ErroreBusta('La busta non si chiude: il pacchetto «%s» è di %d byte, al massimo %d. Avvisa Giovanni.'
                          % (file, len(testo), MASSIMO))
    testo += b' ' * (-len(testo) % BLOCCO[file])
    intestazione = json.dumps({'formato': FORMATO, 'pubblico': pubblico, 'generazione': generazione, 'file': file},
                              separators=(',', ':')).encode('ascii')
    iv = os.urandom(12)                         # nuovo a ogni busta: con la stessa chiave non si ripete
    sigillo = iv + AESGCM(chiave).encrypt(iv, testo, intestazione)
    return json.dumps({'intestazione': _b64u(intestazione), 'sigillo': _b64u(sigillo)}, separators=(',', ':'))


# ===================================================================== i segreti nelle impostazioni
def proteggi(testo):
    """Il segreto (una chiave, il permesso) come si salva: su Windows «dpapi:» e i byte di DPAPI in base64, fuori da
    Windows (le prove) «chiaro:» e il testo in base64. Su Windows, se DPAPI non va, ValueError(NON_PROTEGGE)."""
    dati = testo.encode('utf-8')
    if sys.platform != 'win32':
        return 'chiaro:' + base64.b64encode(dati).decode('ascii')
    try:
        return 'dpapi:' + base64.b64encode(invii._dpapi(dati, True)).decode('ascii')
    except Exception:
        raise ValueError(NON_PROTEGGE) from None


def svela(valore):
    """Il testo di un valore di proteggi. ValueError se su questo PC non si legge: il prefisso dell'altro sistema (un
    database copiato), uno sconosciuto, base64 rotto, DPAPI che non lo apre (un altro PC o un altro utente)."""
    try:
        tipo, resto = valore.split(':', 1)
        dati = base64.b64decode(resto, validate=True)
        if tipo == 'dpapi' and sys.platform == 'win32':
            return invii._dpapi(dati, False).decode('utf-8')
        if tipo == 'chiaro' and sys.platform != 'win32':
            return dati.decode('utf-8')
    except Exception:
        pass
    raise ValueError('il segreto salvato non si legge su questo PC o con questo utente di Windows')


def chiave(s, pubblico):
    """(chiave, generazione) del pubblico, dalle impostazioni; None se la chiave non c'e'. ValueError
    (CHIAVI_ILLEGGIBILI) se non si legge, non e' di 32 byte, o la generazione manca o non e' da 1 a 999999."""
    valore = modelli.leggi_impostazione(s, 'cruscotto_chiave_' + pubblico)
    if not valore:
        return None
    generazione = modelli.leggi_impostazione(s, 'cruscotto_generazione_' + pubblico)
    try:
        testo = svela(valore)
    except ValueError:
        raise ValueError(CHIAVI_ILLEGGIBILI) from None
    if not (_TESTO_CHIAVE.fullmatch(testo) and _GENERAZIONE.fullmatch(generazione)):
        raise ValueError(CHIAVI_ILLEGGIBILI)
    return base64.urlsafe_b64decode(testo + '='), int(generazione)


def cambia_chiave(s, pubblico):
    """Una chiave nuova per il pubblico, con la generazione dopo quella salvata (la prima e' 1): salvate tutte e due,
    il commit lo fa chi chiama. Non legge la chiave di prima: va anche quando quella non si legge piu'."""
    prima = modelli.leggi_impostazione(s, 'cruscotto_generazione_' + pubblico)
    generazione = int(prima) + 1 if _GENERAZIONE.fullmatch(prima) else 1
    modelli.scrivi_impostazione(s, 'cruscotto_chiave_' + pubblico, proteggi(testo_chiave(nuova_chiave())))
    modelli.scrivi_impostazione(s, 'cruscotto_generazione_' + pubblico, str(generazione))
    return generazione
