# -*- coding: utf-8 -*-
"""Configura → Cruscotto online: una pagina sola per accendere e spegnere
l'invio dei numeri su GitHub, salvare l'organizzazione e il permesso, dare i
collegamenti, cambiare le chiavi, togliere i dati da internet e vedere com'e'
andata.

Aprire la pagina non legge mai le chiavi: si apre, e da li' si ripara, anche
quando non si leggono piu'. Il permesso e le chiavi non tornano nella pagina,
in un messaggio o nel registro: solo «Mostra il collegamento» fa vedere la
chiave, dentro il collegamento e il suo QR, e solo in quella risposta.

Ogni bottone e' un POST con il campo azione, e finisce con il rinvio alla
pagina (tranne «Mostra il collegamento»). «Cambia la chiave» e «Togli i dati
da internet» vogliono anche il si' della domanda nella pagina (risposta=si).
Quello che non si puo' fare e' un ValueError con il testo da mostrare: niente
resta salvato."""
import contextlib
import logging
import re
import threading
from datetime import datetime

from flask import Blueprint, abort, flash, make_response, redirect, render_template, request, url_for
from markupsafe import Markup

import cruscotto_busta
import cruscotto_invio
import cruscotto_online
import modelli
from comune import senza_risposta

bp = Blueprint('cruscotto_configura', __name__)
_fornitore = None
_lucchetto = threading.Lock()       # quello dei salvataggi del programma, da collega(); questo solo senza

ORG_NON_VALIDA = "Il nome dell'organizzazione ha solo lettere, numeri e trattini, al massimo 39: copialo da GitHub."
PERMESSO_NON_VALIDO = "Il permesso ha solo lettere, numeri e trattini bassi: copialo di nuovo da GitHub, tutto intero."
STO_TOGLIENDO = ("Sto ancora togliendo i dati da «%s»: cambia il nome quando ho finito, o premi «Accendi» per "
                 "lasciarli lì.")
SERVE_TUTTO = "Per accendere servono il nome dell'organizzazione e il permesso."
TROPPO_PRESTO = "Un invio è appena partito: riprova tra due minuti."
SENZA_CHIAVI = "Le chiavi si creano quando accendi il cruscotto."
PRIMA_UN_INVIO = ("Il collegamento si può dare solo dopo il primo invio riuscito: premi «Manda adesso», aspetta un "
                  "minuto e riprova.")
CHIAVE_NUOVA = "Chiave nuova per %s: il collegamento di prima non apre più i dati nuovi. Dai quello nuovo di persona."
TOLTI = ("I dati si tolgono da internet adesso, e il cruscotto resta spento. GitHub può tenerne ancora per un po' una "
         "copia, sempre chiusa a chiave.")
AVVISO_COLLEGAMENTO = ("Il collegamento è la chiave: chi lo ha, vede i numeri. Dallo solo di persona, mai per email o "
                       "chat; anche la foto del QR è una chiave.")
VEDI = "Questo è tutto quello che esce dal PC, prima di essere chiuso nella busta. Non parte nient'altro."
SALVATO = "Salvato."
APPUNTI = "Adesso cancellalo dagli appunti di Windows: Win+V → «Cancella tutto»."
ACCESO = "Cruscotto acceso: il primo invio parte al prossimo orario, o subito con «Manda adesso»."
SPENTO_ORA = "Cruscotto spento."
CHIESTO = "Invio chiesto: parte entro un minuto. Poi riapri questa pagina per vedere com'è andato."
PRIMA_ACCENDI = "Il cruscotto è spento: accendilo prima."

_ORG = re.compile('[a-z0-9](?:[a-z0-9-]{0,37}[a-z0-9])?')
_PERMESSO = re.compile('[A-Za-z0-9_]{1,255}')
# come si chiama nella pagina il pubblico di ogni collegamento
_PUBBLICI = {'direzione': {'titolo': 'Direzione (con gli incassi)', 'il': 'la Direzione', 'del': 'della Direzione'},
             'reparto': {'titolo': 'Reparto (senza incassi)', 'il': 'il Reparto', 'del': 'del Reparto'}}


def collega(app, fornitore_sessione, lucchetto=None):
    global _fornitore, _lucchetto
    _fornitore = fornitore_sessione
    if lucchetto is not None:
        _lucchetto = lucchetto
    app.register_blueprint(bp)


def ses():
    return _fornitore()


def _leggi(s, chiave):
    return modelli.leggi_impostazione(s, 'cruscotto_' + chiave)


@contextlib.contextmanager
def _per_scrivere(s):
    """Il lucchetto del programma e, alla fine, il commit; se qualcosa non va il rollback, prima di lasciarlo. Dentro
    si scrive con la funzione che da'."""
    with _lucchetto:
        try:
            yield lambda chiave, valore: modelli.scrivi_impostazione(s, 'cruscotto_' + chiave, valore)
            s.commit()
        except Exception:
            s.rollback()
            raise


# ===================================================================== i bottoni
def _salva(s, adesso):
    org = request.form.get('org', '').strip().lower()
    permesso = re.sub(r'\s', '', request.form.get('permesso', ''))
    errori = [testo for testo, giusto in ((ORG_NON_VALIDA, _ORG.fullmatch(org)),
                                          (PERMESSO_NON_VALIDO, not permesso or _PERMESSO.fullmatch(permesso)))
              if not giusto]
    if errori:
        for testo in errori:
            flash(testo, 'errore')
        return
    protetto = cruscotto_busta.proteggi(permesso) if permesso else ''
    with _per_scrivere(s) as scrivi:
        prima, acceso = _leggi(s, 'org'), _leggi(s, 'acceso') == '1'
        altra = org != prima
        if altra and prima and _leggi(s, 'togli') == '1':      # i dati si toglierebbero dal posto sbagliato
            raise ValueError(STO_TOGLIENDO % prima)
        # ogni novita' e' anche una voce riuscita fra gli ultimi invii: gli errori di prima non contano piu'
        if altra:                               # con l'organizzazione nuova non e' ancora partito niente
            scrivi('org', org)
            for chiave in ('storico_del', 'ultimo_ok', 'errore'):
                scrivi(chiave, '')
            cruscotto_invio._voce(s, adesso, 'organizzazione nuova', True)
        if protetto:
            scrivi('permesso', protetto)
            scrivi('permesso_del', adesso.date().isoformat())
            for chiave in ('permesso_scade', 'errore'):
                scrivi(chiave, '')
            cruscotto_invio._voce(s, adesso, 'permesso nuovo', True)
    flash(SALVATO, 'ok')
    if protetto:
        flash(APPUNTI, 'ok')
    if acceso and (protetto or altra):
        cruscotto_invio.chiedi_invio(adesso, subito=True)
        flash(CHIESTO, 'ok')
    else:
        cruscotto_invio.sveglia()


def _accendi(s, adesso):
    with _per_scrivere(s) as scrivi:
        if not (_leggi(s, 'org') and _leggi(s, 'permesso')):
            raise ValueError(SERVE_TUTTO)
        if not cruscotto_busta.disponibile():
            raise ValueError(cruscotto_busta.NON_PARTE)
        for pubblico in cruscotto_busta.PUBBLICI:
            if not _leggi(s, 'chiave_' + pubblico):
                cruscotto_busta.cambia_chiave(s, pubblico)
        # i segreti si provano adesso: meglio restare spenti che dire «acceso» e sbagliare al primo orario
        try:
            cruscotto_busta.svela(_leggi(s, 'permesso'))
        except ValueError:
            raise ValueError(cruscotto_busta.PERMESSO_ILLEGGIBILE) from None
        for pubblico in cruscotto_busta.PUBBLICI:
            cruscotto_busta.chiave(s, pubblico)
        scrivi('acceso', '1')
        scrivi('togli', '')
        scrivi('errore', '')                    # si riparte: gli errori di prima non contano piu'
        cruscotto_invio._voce(s, adesso, 'cruscotto acceso', True)
    cruscotto_invio.sveglia()
    flash(ACCESO, 'ok')


def _spegni(s, adesso):
    with _per_scrivere(s) as scrivi:
        scrivi('acceso', '0')
        scrivi('errore', '')
    cruscotto_invio.sveglia()
    flash(SPENTO_ORA, 'ok')


def _manda(s, adesso):
    if _leggi(s, 'acceso') != '1':
        raise ValueError(PRIMA_ACCENDI)
    if not cruscotto_invio.chiedi_invio(adesso):
        raise ValueError(TROPPO_PRESTO)
    flash(CHIESTO, 'ok')


def _pubblico():
    pubblico = request.form.get('pubblico')
    if pubblico not in cruscotto_busta.PUBBLICI:
        abort(400)
    return pubblico


def _mostra(s, adesso):
    pubblico = _pubblico()
    chiave = cruscotto_busta.chiave(s, pubblico)
    if chiave is None:
        raise ValueError(SENZA_CHIAVI)
    if not _leggi(s, 'ultimo_ok'):              # con il nome sbagliato la chiave andrebbe alla pagina di un altro
        raise ValueError(PRIMA_UN_INVIO)
    collegamento = cruscotto_busta.collegamento(_leggi(s, 'org'), pubblico, *chiave)
    logging.info('cruscotto online: mostrato il collegamento, %s, chiave n. %d', pubblico, chiave[1])
    risposta = make_response(_pagina(s, adesso, mostrato=dict(
        _PUBBLICI[pubblico], collegamento=collegamento, generazione=chiave[1], qr=_qr(collegamento))))
    risposta.headers['Cache-Control'] = 'no-store'
    return risposta


def _cambia(s, adesso):
    pubblico = _pubblico()
    with _per_scrivere(s) as scrivi:
        cruscotto_busta.cambia_chiave(s, pubblico)
        scrivi('storico_del', '')               # lo storico si rimanda, chiuso con la chiave nuova
        scrivi('errore', '')
        cruscotto_invio._voce(s, adesso, 'chiave nuova per ' + _PUBBLICI[pubblico]['il'], True)
        acceso = _leggi(s, 'acceso') == '1'
    cruscotto_invio._stato['togliere'] = None   # come in _togli
    if acceso:
        cruscotto_invio.chiedi_invio(adesso, subito=True)
    flash(CHIAVE_NUOVA % _PUBBLICI[pubblico]['il'], 'ok')


def _togli(s, adesso):
    with _per_scrivere(s) as scrivi:
        scrivi('togli', '1')
        scrivi('acceso', '0')
        scrivi('errore', '')
        cruscotto_invio._voce(s, adesso, 'chiesto di togliere i dati', True)
    cruscotto_invio._stato['togliere'] = None   # l'errore di prima non si legge piu': si riprova subito, non fra un'ora
    cruscotto_invio.sveglia()
    flash(TOLTI, 'ok')


_AZIONI = {'salva': _salva, 'accendi': _accendi, 'spegni': _spegni, 'manda': _manda, 'mostra': _mostra,
           'cambia': _cambia, 'togli': _togli}


# ===================================================================== la pagina
@bp.route('/configura/cruscotto-online', methods=['GET', 'POST'])
def pagina():
    s, adesso = ses(), datetime.now()
    if request.method != 'POST':
        return _pagina(s, adesso)
    nome = request.form.get('azione')
    if nome not in _AZIONI:
        abort(400)
    if nome in ('cambia', 'togli') and senza_risposta():
        return redirect(url_for('cruscotto_configura.pagina'))
    try:
        risposta = _AZIONI[nome](s, adesso)
    except ValueError as e:
        flash(str(e), 'errore')
        risposta = None
    return risposta or redirect(url_for('cruscotto_configura.pagina'))


def _pagina(s, adesso, mostrato=None):
    """La pagina; mostrato: il collegamento chiesto con «Mostra il collegamento», e il suo QR."""
    nomi = []                                   # per primi: nomi_stanze puo' prendere il lucchetto e salvare
    for st, nome in cruscotto_online.strutture_del_pacchetto(s):
        stanze = cruscotto_online.nomi_stanze(s, st)
        veri = {r.id: r.nome for r in st.risorse}
        nomi.append((st.nome, nome, [(veri[i], stanza) for i, stanza in stanze.items()]))
    livello, stato = cruscotto_invio.stato(s, adesso)
    giorni = [(testo, cruscotto_invio._salvata(s, chiave, '%Y-%m-%d')) for testo, chiave in (
        ('salvato il %s', 'permesso_del'), ('scade il %s', 'permesso_scade'))]
    return render_template(
        'cruscotto_online.html', sezione='cruscotto_online', mostrato=mostrato, livello=livello, stato=stato,
        scadenza=cruscotto_invio.avviso_scadenza(s, adesso), acceso=_leggi(s, 'acceso') == '1', org=_leggi(s, 'org'),
        permesso_salvato=bool(_leggi(s, 'permesso')),
        permesso_giorni=', '.join(testo % g.strftime('%d/%m/%Y') for testo, g in giorni if g),
        pubblici=[dict(nome, pubblico=p, generazione=_leggi(s, 'generazione_' + p)) for p, nome in _PUBBLICI.items()],
        nomi=nomi, invii=cruscotto_invio.registro(s), senza_chiavi=SENZA_CHIAVI, avviso=AVVISO_COLLEGAMENTO,
        appunti=APPUNTI, vedi=VEDI)


def _qr(collegamento):
    """Il QR del collegamento, un <svg> di 240 px fatto qui: il collegamento non esce dal programma. Markup va bene
    perche' lo scrive reportlab dai soli quadratini del QR."""
    from reportlab.graphics import renderSVG    # solo quando serve: reportlab ci mette a caricarsi
    from reportlab.graphics.barcode.qr import QrCodeWidget
    from reportlab.graphics.shapes import Drawing
    disegno = Drawing(240, 240)
    disegno.add(QrCodeWidget(collegamento, barWidth=240, barHeight=240))
    svg = renderSVG.drawToString(disegno)
    return Markup(svg[svg.index('<svg'):])
