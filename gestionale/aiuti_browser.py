# -*- coding: utf-8 -*-
"""Aiuti comuni delle prove nel browser (tappa 1 della base, 22/11/2026). Non è una raccolta di prove: non scrive la
riga finale e non sta nell'elenco di strumenti/tutte_le_prove.py; lo importano le raccolte prove_*_browser.py e
strumenti/equivalenza_selettori.py.

I pezzi della cornice (menu, tendine, ricerca rapida, campanella, messaggi, domande) si cercano come li cerca un
lettore di schermo: per ruolo e nome («il pulsante Segreteria», «il collegamento Conferme»), non per classe. Così
una veste nuova può cambiare classi, colori e posti senza rompere le prove; se invece sparisce un nome, o due
pezzi prendono lo stesso nome, la prova lo dice. Il passaggio fra le pagine sta in un aiuto solo (vai_dal_menu), la
risposta alle domande del browser in un altro (rispondi): se la veste cambia il menu o le domande, si cambia qui.

    from aiuti_browser import prepara_domande, rispondi, vai_dal_menu

    pg = ctx.new_page()
    domande = prepara_domande(pg)           # subito: ogni domanda del browser passa da qui
    vai_dal_menu(pg, 'Segreteria', 'Conferme')
    with rispondi(pg, si=False) as d:
        pg.get_by_role('button', name='Elimina il tariffario').click()
    ok('fa la domanda', d.testo == 'Eliminare il tariffario «…»? …', d.testo)
    ok('nessuna domanda inattesa', not domande.inattese, domande.inattese)

Attenzione:
- per ruolo si vedono solo i pezzi visibili: una tendina chiusa non c'è (include_hidden=True per contarla);
- name= di Playwright cerca un pezzo del nome senza badare alle maiuscole: «Elimina» trova anche «Elimina il
  tariffario». Per le voci del menu nome_voce(), per i pulsanti exact=True;
- role="menu" lo conoscono solo questi aiuti (tendina_aperta, apri_comandi): la veste nuova può cambiarlo.
I selettori vecchi si tolgono dalle raccolte solo dopo che strumenti/equivalenza_selettori.py ha visto che il nuovo
trova lo stesso elemento."""
import re
import time
from contextlib import contextmanager

NOME_MENU = 'Pagine'            # aria-label di <nav class="menu"> in _menu.html
GRUPPI = ('Aiuto',)             # dalla tappa 2 l'unica voce del menu con una tendina (le altre sono collegamenti)
ZONA = 'Messaggi'               # la zona dei messaggi del programma in base.html: role="status" aria-label="Messaggi"
AVVISI = 'Avvisi'               # la campanella (il bottone, «Avvisi: 3…») e il suo pannello (una regione «Avvisi»)
# dalla tappa 2 le pagine di un'area sono linguette della sua voce (prima: le tendine del menu, e Giorno, Settimana e
# Mese in fila). Per la linguetta, la voce del menu da cui si arriva: vai_dal_menu(pg, 'Settimana') passa dall'Agenda
VOCE_DELLA_LINGUETTA = {
    'Giorno': 'Agenda', 'Settimana': 'Agenda', 'Mese': 'Agenda', 'Elenco': 'Agenda',
    'Conferme': 'Segreteria', 'Da confermare': 'Segreteria', 'Chiusura della giornata': 'Segreteria',
    'Da fare': 'Segreteria', "Lista d'attesa": 'Segreteria', 'Prima disponibilità': 'Segreteria',
    'Elenco del giorno': 'Segreteria',
    'Pianificazione della settimana': 'Ambulatori', 'Programmazione del mese': 'Ambulatori',
    'Riepilogo live': 'Ambulatori', 'Riepilogo del periodo': 'Ambulatori', 'Esportazioni in Excel': 'Ambulatori',
    'Anagrafiche': 'Configura', 'Strutture del gruppo': 'Configura', 'Email e WhatsApp': 'Configura',
    'Cruscotto online': 'Configura', 'Importa da Excel': 'Configura', 'Impostazioni': 'Configura',
    'Aggiornamenti': 'Configura', 'Aree e accessi': 'Configura',
}


def indirizzo_di_prova(argv):
    """L'indirizzo del gestionale di prova, dal primo argomento della raccolta (tutte_le_prove.py lo passa sempre).
    Senza indirizzo, o con la porta 5000 (quella del programma vero), la raccolta si ferma prima di aprire il
    browser: le prove nel browser salvano dati e vanno solo su un gestionale di prova (strumenti/demo.py)."""
    if len(argv) < 2 or not argv[1].strip():
        raise SystemExit('Manca l\'indirizzo del gestionale di prova: per esempio\n'
                         '    python strumenti/demo.py --porta 5001\n    python %s http://127.0.0.1:5001' % argv[0])
    b = argv[1].strip().rstrip('/')
    if re.search(r':5000(?:/|$)', b):
        raise SystemExit('Il gestionale sulla porta 5000 è quello vero: le prove nel browser salvano dati e vanno '
                         'solo su un gestionale di prova (python strumenti/demo.py --porta 5001).')
    return b


def nome_voce(testo):
    """Il nome di una voce del menu comincia con la sua parola e può continuare: con la spiegazione in piccolo nella
    tendina Aiuto («Come fare… tutte le guide, con immagini e video»), con il contatore («Segreteria 3», «Da
    confermare 3»): si confronta l'inizio, fino a uno spazio o alla fine. «Conferme» non trova «Da confermare»."""
    return re.compile(r'^\s*' + re.escape(testo) + r'(?=\s|$)', re.IGNORECASE)


def _uno(loc, cosa):
    """Il locator deve trovare un elemento solo: zero vuol dire nome sparito, due nome ripetuto."""
    n = loc.count()
    if n != 1:
        raise AssertionError('%s: %s' % (cosa, 'non trovato' if n == 0 else 'trovato %d volte' % n))
    return loc


# --------------------------------------------------------------- il menu, le linguette, la barra in alto
def menu(pg):
    """Il menu a sinistra (il landmark «navigation» di nome Pagine)."""
    return pg.get_by_role('navigation', name=NOME_MENU, exact=True)


def gruppo(pg, nome):
    """Il pulsante di una voce del menu con la tendina: dalla tappa 2 solo Aiuto."""
    return menu(pg).get_by_role('button', name=nome_voce(nome))


def tendina_aperta(pg):
    """La tendina del menu aperta adesso (le chiuse non si vedono e non contano)."""
    return menu(pg).get_by_role('menu')


def apri_gruppo(pg, nome):
    """Apre la tendina di una voce del menu (Aiuto) con un clic, come una persona, e la torna: quella con il nome della
    voce (aria-label in _menu.html). wait_for vuole una tendina sola aperta: con due aperte la prova cade."""
    b = _uno(gruppo(pg, nome), 'il pulsante «%s» del menu' % nome)
    if b.get_attribute('aria-expanded') != 'true':
        b.click()
    tendina_aperta(pg).wait_for(state='visible', timeout=5000)
    return _uno(menu(pg).get_by_role('menu', name=nome, exact=True), 'la tendina «%s» del menu' % nome)


# i nomi delle file di linguette (aria-label del <nav> fatto dal pezzo linguette, da menu.py: l'etichetta della prima
# linguetta di ogni voce)
NOMI_LINGUETTE = re.compile(r"^(Viste dell'agenda|Pagine di (Segreteria|Ambulatori|Configura))$")


def linguette(pg):
    """Le linguette della pagina (le pagine della sua area, in cima al contenuto): il landmark «navigation» con il nome
    della sua fila (Viste dell'agenda, Pagine di Segreteria, Pagine di Ambulatori, Pagine di Configura)."""
    return pg.get_by_role('navigation', name=NOMI_LINGUETTE)


def linguetta(pg, nome):
    """Il collegamento di una linguetta della pagina, per nome («Settimana», «Da confermare»)."""
    return _uno(linguette(pg).get_by_role('link', name=nome_voce(nome)), 'la linguetta «%s»' % nome)


def voce_del_menu(pg, voce, linguetta_=None):
    """Il collegamento di una pagina: voce_del_menu(pg, 'Pazienti') è la voce del menu; voce_del_menu(pg, 'Aiuto',
    'Novità') una voce della tendina Aiuto (la tendina si apre); voce_del_menu(pg, 'Segreteria', 'Conferme') la
    linguetta della pagina aperta, che deve essere della stessa area (vai_dal_menu ci arriva da sola)."""
    if linguetta_ is None:
        link = menu(pg).get_by_role('link', name=nome_voce(voce))
        return _uno(link, 'la voce «%s» del menu' % voce)
    if voce in GRUPPI:
        link = apri_gruppo(pg, voce).get_by_role('link', name=nome_voce(linguetta_))
        return _uno(link, 'la voce «%s» della tendina «%s»' % (linguetta_, voce))
    return linguetta(pg, linguetta_)


def _naviga(pg, link, attesa):
    pg.mouse.move(700, 500)
    with pg.expect_navigation(timeout=attesa):
        link.click()


def vai_dal_menu(pg, voce, linguetta_=None, attesa=10000):
    """Va a una pagina come una persona, dal menu e dalle linguette, e torna l'indirizzo della pagina nuova:
        vai_dal_menu(pg, 'Pazienti')                     # una voce del menu
        vai_dal_menu(pg, 'Segreteria', 'Da confermare')  # la voce, poi la sua linguetta (se non è già accesa)
        vai_dal_menu(pg, 'Settimana')                    # una linguetta da sola: prima la sua voce (l'Agenda)
        vai_dal_menu(pg, 'Aiuto', 'Novità')              # una voce della tendina Aiuto
    Per le voci che non cambiano pagina («Tasti rapidi», «Guida di questa pagina») voce_del_menu(...).click()."""
    if linguetta_ is None and voce in VOCE_DELLA_LINGUETTA:
        voce, linguetta_ = VOCE_DELLA_LINGUETTA[voce], voce
    if voce in GRUPPI:
        _naviga(pg, voce_del_menu(pg, voce, linguetta_), attesa)
        return pg.url
    v = voce_del_menu(pg, voce)
    if v.get_attribute('aria-current') != 'page' or linguetta_ is None:
        _naviga(pg, v, attesa)
    if linguetta_ is not None:
        l = linguetta(pg, linguetta_)
        if l.get_attribute('aria-current') != 'page':
            _naviga(pg, l, attesa)
    return pg.url


def voce_attiva(pg):
    """La voce del menu della pagina aperta (aria-current="page"; per la tendina Aiuto aria-current="true")."""
    return menu(pg).locator('[aria-current="page"], [aria-current="true"]')


def voce_accesa(pg):
    """Il nome della voce del menu accesa (None se nessuna; i nomi separati da virgole se più d'una): dalla tappa 2 al
    posto di gruppo_attivo, che resta per le raccolte e dice la stessa cosa."""
    nomi = [re.sub(r'\s+\d+$', '', ' '.join(x.split())) for x in voce_attiva(pg).all_inner_texts()]
    return ', '.join(nomi) or None


gruppo_attivo = voce_accesa


def linguetta_accesa(pg):
    """Il nome della linguetta accesa della pagina (aria-current="page"), None se non ce n'è."""
    nomi = [re.sub(r'\s+\d+$', '', ' '.join(x.split()))
            for x in linguette(pg).locator('[aria-current="page"]').all_inner_texts()]
    return ', '.join(nomi) or None


def barra_in_alto(pg):
    """La barra in alto (il landmark «banner»: percorso, ricerca rapida, campanella)."""
    return pg.get_by_role('banner')


def zona_ricerca(pg):
    """La ricerca rapida (role="search" nella barra in alto; fino alla tappa 2 stava nel menu)."""
    return barra_in_alto(pg).get_by_role('search')


# --------------------------------------------------------------- comandi e ricerca della pagina
def principale(pg):
    """Il contenuto della pagina, fuori dal menu (il <main> di base.html)."""
    return pg.get_by_role('main')


def apri_comandi(pg, nome):
    """Una tendina dei comandi della pagina («Stampa e scarica», «Altre esportazioni», «Strumenti») aperta con un
    clic, con il mouse prima in un punto neutro; torna la tendina. Si cerca dentro la pagina, fuori dal menu:
    «Programmazione del mese» c'è in tutti e due."""
    pg.mouse.move(2, 500)
    b = _uno(principale(pg).get_by_role('button', name=nome_voce(nome)), 'il pulsante «%s»' % nome)
    if b.get_attribute('aria-expanded') != 'true':
        b.click()
    t = principale(pg).get_by_role('menu')
    t.wait_for(state='visible', timeout=5000)
    return t


def cerca_rapido(pg, testo, attesa=5000):
    """Scrive nella ricerca rapida della barra in alto, come una persona, e torna i risultati (i collegamenti sotto il campo;
    nessuno se il programma risponde «Nessun risultato.»)."""
    zona = zona_ricerca(pg)
    campo = _uno(zona.get_by_role('searchbox'), 'il campo della ricerca rapida')
    campo.click()
    campo.fill('')
    pg.keyboard.type(testo, delay=40)
    risultati = zona.get_by_role('link')
    risultati.or_(zona.get_by_text('Nessun risultato.')).first.wait_for(timeout=attesa)
    return risultati


# --------------------------------------------------------------- messaggi del programma («Impostazioni salvate»)
# Dalla tappa 3 della base i messaggi stanno in basso (nella cornice), tutti nella stessa zona: quelli del programma
# dopo un'azione e quelli degli script (Turni, Dove si fa, la checklist della Sala), fatti da avvisa() di static/avvisi.js.
# Ognuno ha data-livello («ok», «avviso», «errore»), il bottone «Chiudi il messaggio» e, se c'è, quello della sua azione
# («Annulla», «Rifai»); gli errori hanno anche role="alert". Gli «ok» spariscono dallo schermo dopo 6 secondi ma restano
# nella zona per i lettori di schermo, senza bottoni.
def zona_messaggi(pg):
    """La zona dei messaggi del programma (in base.html, dentro <main>; nella cornice in basso, e c'è sempre, anche
    vuota: static/avvisi.js)."""
    return pg.get_by_role('status', name=ZONA, exact=True)


def messaggi(pg):
    """Il testo dei messaggi del programma («Impostazioni salvate», «Persona eliminata»), '' se non ce ne sono."""
    zona = zona_messaggi(pg)
    return zona.inner_text() if zona.count() else ''


def nella_zona(pg, testo, errore):
    """(va bene, dettaglio): il messaggio con quel testo c'è una volta sola nella pagina, dentro la zona dei
    messaggi, visibile, e rosso solo se è un errore."""
    trovati = pg.get_by_text(testo)
    zona = zona_messaggi(pg)
    if trovati.count() != 1:
        return False, '%r trovato %d volte; zone dei messaggi: %d' % (testo, trovati.count(), zona.count())
    m = trovati.first
    dentro = zona.count() == 1 and zona.evaluate('(z, e) => z !== e && z.contains(e)', m.element_handle())
    rosso = 'errore' in (m.get_attribute('class') or '').split()      # l'aspetto: per ora solo la classe lo dice
    return dentro and m.is_visible() and rosso == errore, {'dentro': dentro, 'visibile': m.is_visible(), 'errore': rosso}


def messaggi_scritti(pg, livello=None):
    """I messaggi nella zona (tutti, anche quelli spariti dallo schermo; con livello solo quelli), nel loro ordine."""
    zona = zona_messaggi(pg)
    return zona.locator(':scope > [data-livello%s]' % ('="%s"' % livello if livello else ''))


# il testo di un messaggio, senza i suoi bottoni (le righe separate da uno spazio)
TESTO_DEL_MESSAGGIO = """(m) => [...m.childNodes].map(n => n.nodeType === 3 ? n.textContent : (n.nodeName === 'BR' ? ' ' : ''))
  .join('').replace(/\\s+/g, ' ').trim()"""


def ultimo_messaggio(pg, livello=None):
    """Il testo dell'ultimo messaggio arrivato (con livello: di quel livello), '' se non ce n'è."""
    loc = messaggi_scritti(pg, livello)
    return loc.last.evaluate(TESTO_DEL_MESSAGGIO) if loc.count() else ''


def azione_del_messaggio(pg, nome):
    """Il bottone dell'azione di un messaggio sullo schermo («Annulla», «Rifai»), per nome."""
    return zona_messaggi(pg).get_by_role('button', name=nome, exact=True)


def togli_i_messaggi(pg):
    """Toglie dalla pagina tutti i messaggi (fra un passo e l'altro di una prova, come prima si toglievano i riquadri)."""
    if zona_messaggi(pg).count():
        messaggi_scritti(pg).evaluate_all('(ms) => ms.forEach((m) => m.remove())')


def messaggio_in_basso(pg, attesa=3000):
    """(testo, errore) dell'ultimo messaggio arrivato da uno script (la checklist della Sala, Turni, Dove si fa),
    errore=True se è rosso (role="alert"); (None, None) se entro attesa millisecondi non ne è arrivato nessuno."""
    fine = time.monotonic() + attesa / 1000
    while time.monotonic() < fine:
        zona = zona_messaggi(pg)
        if zona.count() == 1:
            ultimi = zona.locator(':scope > [data-livello][data-dallo-script]')
            if ultimi.count():
                m = ultimi.last
                return m.evaluate(TESTO_DEL_MESSAGGIO), m.get_attribute('role') == 'alert'
        pg.wait_for_timeout(50)
    return None, None


# --------------------------------------------------------------- la campanella degli avvisi (dalla tappa 3)
# Nella barra in alto: il bottone «Avvisi: N» (il numero degli avvisi non chiusi, «di cui M urgenti» per i rossi) e il
# pannello «Avvisi», una regione con l'elenco degli avvisi (ognuno con il titolo, il collegamento, «Fatto» e «Domani» se
# li ha, e «Chiudi l'avviso «titolo»»). Al posto delle notifiche a scomparsa di prima (la regione «Notifiche»).
def campanella(pg):
    """Il bottone della campanella nella barra in alto."""
    return barra_in_alto(pg).get_by_role('button', name=re.compile(r'^%s\b' % AVVISI))


def pannello_avvisi(pg, anche_nascosto=False):
    """Il pannello degli avvisi (chiuso non si vede: anche_nascosto=True per trovarlo lo stesso)."""
    return pg.get_by_role('region', name=AVVISI, exact=True, include_hidden=anche_nascosto)


def problemi_pannello(pg):
    """Il pannello degli avvisi, aperto da solo, sta tutto nella finestra (sul telefono si apriva per tre quarti fuori, a
    sinistra: revisione della veste nuova, 28/12/2026)."""
    s, d, w = pg.evaluate("""() => { const n = document.getElementById('notifiche'); n.hidden = false; n.dataset.daSolo = '';
        const b = n.getBoundingClientRect(); return [Math.round(b.left), Math.round(b.right), innerWidth]; }""")
    return [] if 0 <= s < d <= w else ['il pannello degli avvisi va da %d a %d px, la finestra è larga %d' % (s, d, w)]


def avvisi_della_campanella(pg):
    """Gli avvisi del pannello aperto (le voci del suo elenco)."""
    return pannello_avvisi(pg).get_by_role('listitem')


def aspetta_la_campanella(pg, attesa=8000):
    """Aspetta che la campanella abbia chiesto gli avvisi (il suo nome dice quanti sono): True se è successo."""
    fine = time.monotonic() + attesa / 1000
    while time.monotonic() < fine:
        c = campanella(pg)
        if c.count() == 1 and (c.get_attribute('aria-label') or '') != AVVISI:
            return True
        pg.wait_for_timeout(100)
    return False


def apri_la_campanella(pg):
    """Apre con un clic il pannello degli avvisi, con l'elenco intero, e lo rende. Se è già aperto con un clic lo
    lascia; se si è aperto da solo (data-da-solo, o con i soli avvisi nuovi: data-solo-nuovi) il primo clic lo chiude
    (dalla revisione della tappa 3) e il secondo lo riapre con tutto l'elenco."""
    c = _uno(campanella(pg), 'la campanella')
    p = pannello_avvisi(pg)
    if p.count() and (p.get_attribute('data-da-solo') is not None or p.get_attribute('data-solo-nuovi') is not None):
        c.click()
    if not pannello_avvisi(pg).count():
        c.click()
    p = pannello_avvisi(pg)
    p.wait_for(timeout=3000)
    return p


# --------------------------------------------------------------- domande («Eliminare…?»)
# Dalla tappa 3 della base le domande sono nella pagina: una sola finestra (templates/_domanda.html, role="alertdialog",
# con il nome dato dal testo della domanda), il bottone del sì con il verbo («Elimina», «Togli»…) e il no «No, torna
# indietro». Prima erano le finestrelle del browser (confirm e alert). rispondi() risponde alla domanda nella pagina, e
# anche a una finestrella del browser se ne arrivasse una, così le raccolte non cambiano; le finestrelle del browser
# rimaste (devono essere zero) le prende prepara_domande, fra le inattese se nessuno le aspettava.
NO = 'No, torna indietro'          # il bottone del no della domanda nella pagina


def domanda_aperta(pg):
    """La domanda nella pagina, se è aperta (per ruolo: chiusa non si vede e non c'è)."""
    return pg.get_by_role('alertdialog')


class Risposta:
    """La risposta preparata per una domanda: si (il bottone del sì) o no («No, torna indietro», o Esc con esc=True).
    Dopo: testo è la domanda, se è arrivata; verbo il bottone del sì; nella_pagina True se era la domanda nella pagina
    (False: una finestrella del browser)."""

    def __init__(self, si, esc=False):
        self.si = si
        self.esc = esc
        self.testo = None
        self.verbo = None
        self.nella_pagina = None


class Domande:
    """Tutte le finestrelle del browser (confirm, alert) di una pagina passano da qui. Ognuna prende la risposta
    preparata da rispondi(); una senza risposta preparata si segna fra le inattese e si risponde Annulla, come farebbe
    Playwright da solo senza nessun gestore. Dalla tappa 3 il programma non ne fa più nessuna: le inattese restano
    il controllo che nessuna sia tornata."""

    def __init__(self, pg):
        self.pg = pg
        self.pronte = []           # le risposte preparate, in ordine
        self.viste = []            # tutti i testi arrivati
        self.inattese = []         # quelli arrivati senza rispondi()
        pg.on('dialog', self._arrivata)

    def _arrivata(self, d):
        self.viste.append(d.message)
        if self.pronte:
            r = self.pronte.pop(0)
            r.testo = d.message
            r.nella_pagina = False
            if r.si:
                d.accept()
            else:
                d.dismiss()
        else:
            self.inattese.append(d.message)
            d.dismiss()


_DOMANDE = []                      # una Domande per pagina


def prepara_domande(pg):
    """Da chiamare appena aperta la pagina, prima di qualsiasi clic: dopo, una finestrella del browser inattesa non
    passa inosservata (finisce in .inattese invece di essere chiusa in silenzio). Una volta per pagina: chiamata di
    nuovo torna la stessa. Mai insieme a un pg.on('dialog') della raccolta: due gestori sulla stessa domanda
    danno «dialog already handled». Dalla tappa 3 ferma anche la campanella che si apre da sola (ferma_la_campanella)."""
    for d in _DOMANDE:
        if d.pg is pg:
            return d
    ferma_la_campanella(pg)
    d = Domande(pg)
    _DOMANDE.append(d)
    return d


# la prima pagina di una scheda del browser apre da sola il pannello della campanella (static/avvisi.js), che copre per
# 15 secondi la pagina in alto a destra (come le notifiche di prima in basso a destra), e lo riapre quando arriva un
# avviso mai visto: le raccolte che non provano la campanella fanno come se ogni avviso fosse già stato visto. Lo script
# sta davanti alla richiesta degli avvisi (fetch di /notifiche.json): prima che avvisi.js legga la risposta, segna come
# visti in sessionStorage tutti gli avvisi che arrivano, come se il pannello li avesse appena mostrati; e la prima volta
# scrive anche «campanella-da-sola» (l'apertura da sola delle ultime 2 ore). Il programma non sa niente di questo: è solo
# della prova. Chi lo vuole vedere aprirsi da solo, come in clinica, chiama campanella_libera(pg) (la scheda resta
# libera fino a campanella_libera(pg, False))
FERMA_CAMPANELLA = r"""(function () {
  try {
    var stato = sessionStorage.getItem('prova-campanella-ferma');
    if (stato === 'libera') { return; }
    if (!stato) { sessionStorage.setItem('prova-campanella-ferma', '1');
      sessionStorage.setItem('campanella-da-sola', JSON.stringify(Date.now())); }
  } catch (e) { return; }
  var prima = window.fetch;
  window.fetch = function (indirizzo) {
    var r = prima.apply(this, arguments);
    if (String(indirizzo).indexOf('/notifiche.json') < 0) { return r; }
    return r.then(function (risposta) {
      return risposta.clone().json().then(function (lista) {
        try {
          if (sessionStorage.getItem('prova-campanella-ferma') !== 'libera' && Array.isArray(lista)) {
            var v = JSON.parse(sessionStorage.getItem('notifiche-viste') || '{}') || {};
            lista.forEach(function (n) { if (n && n.chiave && !v[n.chiave]) { v[n.chiave] = Date.now(); } });
            sessionStorage.setItem('notifiche-viste', JSON.stringify(v));
          }
        } catch (e) { /* senza memoria del browser la prova lo vede: il pannello si apre */ }
        return risposta;
      }, function () { return risposta; });
    });
  };
})();"""


def ferma_la_campanella(pg):
    """Il pannello della campanella non si apre da solo nella scheda pg (vedi FERMA_CAMPANELLA)."""
    pg.add_init_script(FERMA_CAMPANELLA)


def campanella_libera(pg, libera=True):
    """Nella scheda pg, ferma con prepara_domande, il pannello della campanella torna ad aprirsi da solo come in clinica
    (libera=True: dalla pagina dopo, e con la memoria degli avvisi visti e dell'ultima apertura da sola dimenticata, come
    in una scheda nuova); libera=False lo ferma di nuovo (gli avvisi visti restano)."""
    if libera:
        pg.evaluate("""() => { try { sessionStorage.setItem('prova-campanella-ferma', 'libera');
            sessionStorage.removeItem('notifiche-viste'); sessionStorage.removeItem('campanella-da-sola'); } catch (e) {} }""")
    else:
        pg.evaluate("() => { try { sessionStorage.setItem('prova-campanella-ferma', '1'); } catch (e) {} }")


def _rispondi_nella_pagina(pg, r):
    """Risponde alla domanda nella pagina, se è aperta: True se ha risposto."""
    fin = domanda_aperta(pg)
    if fin.count() != 1 or not fin.is_visible():
        return False
    r.testo = fin.evaluate("f => (document.getElementById(f.getAttribute('aria-labelledby')) || f).textContent")
    si = fin.get_by_role('button').filter(has_not_text=NO)
    r.verbo = si.first.inner_text().strip() if si.count() == 1 else None
    r.nella_pagina = True
    if r.si:
        # come accettare la finestrella del browser: non si aspetta la pagina dopo (chi la vuole ha «with
        # pg.expect_navigation():» fuori da rispondi)
        si.first.click(no_wait_after=True)
    elif r.esc:
        pg.keyboard.press('Escape')
    else:
        fin.get_by_role('button', name=NO, exact=True).click()
    return True


@contextmanager
def rispondi(pg, si=True, attesa=3000, esc=False):
    """Risponde alla domanda che fa il clic dentro il blocco: il sì con si=True, il no con si=False («No, torna
    indietro»; con esc=True il tasto Esc al posto del bottone).
        with rispondi(pg, si=False) as d:
            pg.get_by_role('button', name='Elimina', exact=True).click()
        ok('... fa la domanda', d.testo == "Eliminare D'Esempio Anna?", d.testo)
    Se la pagina cambia con il sì: «with pg.expect_navigation():» fuori, «with rispondi(pg) as d:» dentro.
    Non lancia eccezioni: se la domanda non arriva entro attesa millisecondi d.testo resta None e la prova che
    lo controlla cade (è il difetto dell'apostrofo della 1.12.7: niente domanda e il modulo partiva lo stesso)."""
    domande = prepara_domande(pg)
    r = Risposta(si, esc)
    domande.pronte.append(r)
    try:
        yield r
        fine = time.monotonic() + attesa / 1000
        while r.testo is None and time.monotonic() < fine:
            if r in domande.pronte and _rispondi_nella_pagina(pg, r):
                domande.pronte.remove(r)
                break
            pg.wait_for_timeout(50)
    finally:
        if r in domande.pronte:            # non usata: non deve rispondere alla domanda di un altro clic
            domande.pronte.remove(r)
