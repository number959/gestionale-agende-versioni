"""Prove nel browser: le tendine e i riquadri che si aprono sopra la pagina si
vedono per intero, senza niente sopra (nota del giorno, avvisi, griglia) e
senza pezzi tagliati, su un gestionale avviato con i dati di prova (vedi
LEGGIMI, «Prove»):
    python prove_tendine_browser.py http://127.0.0.1:5001
- la tendina Aiuto del menu (dalla tappa 2 l'unica rimasta: Segreteria e
  Configura sono voci con le loro linguette) su tutte le pagine del menu e
  delle linguette;
- «Stampa e scarica» nella griglia, nei giorni con la nota del giorno, la sala
  operatoria, gli appunti da confermare, la chiusura della struttura, un festivo;
- i risultati della ricerca rapida (Cerca, nella barra in alto);
- i suggerimenti del paziente e del luogo di nascita nella prenotazione, nella
  scheda del paziente e nella lista d'attesa;
- il riquadro dei tasti rapidi e il pannello della campanella (dalla tappa 3, al posto delle notifiche).
Per ogni voce il punto al centro e quelli ai due lati devono essere proprio
della voce (document.elementFromPoint): se un altro riquadro ci sta sopra, o la
voce esce dallo schermo, la prova lo dice. A 1366x657 (lo schermo della
segreteria con le barre del browser) e a 1920x969. Non salva niente.

Dalla tappa 2 (la cornice: menu a sinistra, barra in alto, linguette):
- menu, barra e linguette non coprono niente della pagina, e niente copre le loro voci, a 1366x657, 1024x657 e
  683x657, in cima alla pagina e scorsa in fondo (CORNICE_COPRE, con il gemello: un riquadro della pagina messo apposta
  sotto il menu viene visto);
- ogni pagina del menu e delle sue linguette si raggiunge da lì (il giro parte dalle voci del menu e passa per le
  linguette di ognuna);
- i tasti G, E, C e D portano alla pagina giusta, con la struttura e il giorno della pagina;
- in stampa la cornice sparisce (con il media «print»: nessun pezzo con data-cornice si vede, e la pagina comincia
  dal bordo).

Dalla revisione della pianificazione delle sale (28/11): la tendina «Stampa e scarica» delle pagine Sala e Posti letto
a 1280x657 e a 1024x657, aperta con il clic e passandoci sopra. Lì il bottone va a capo, all'inizio della riga, e la
tendina usciva a sinistra sotto il menu (voci tagliate: «…ne delle sale in Excel»); ora gestionale.js la sposta a destra
del menu. Gemello: con la posizione di prima (tolto lo spostamento) il controllo vede il menu sopra le voci.
Dalla revisione dell'unione con la tappa 3 (29/11): i Posti letto con il loro indirizzo (/posti-letto: prima la prova
apriva /sala/posti-letto, che è la Sala di oggi) e ogni pagina controllata dal titolo in cima (gemello: con l'indirizzo
di prima il controllo vede la Sala); il riquadro dei tasti rapidi al centro della finestra e per intero a 1366, 1024 e
683 px su cinque pagine (nell'animata stava a destra di mezza larghezza, e a 683 usciva dallo schermo; gemello: senza lo
spostamento a sinistra il controllo lo vede).
Dall'unione con la 1.12.11 (28/12): la tendina della Sala a 683 px con la pagina spostata di lato (la tabella è più
larga dello schermo). Il menu esce a sinistra, e la tendina, che si regolava su di lui, usciva anche lei.
Dalla grafica nuova (28/12): a 1280x600 il riquadro del «+» della settimana degli Ambulatori, il messaggio sotto il
codice fiscale e i luoghi di nascita, aperti appena sopra il bordo basso della finestra. Restavano sotto il bordo
(«Metti», il motivo, le voci); ora gestionale.js scorre la pagina quanto basta. Gemello: senza lo scorrimento il
controllo li vede fuori.

Dalla tappa 3 (campanella, messaggi in basso, domande nella pagina) i riquadri nuovi, a 1366x657, 1024x657 e 683x657,
in chiaro e in scuro (e nell'animata, che ha la sua copia di questa raccolta), su quattro pagine (RIQUADRI_DI_PROVA):
- la campanella nella barra: niente la copre; il suo pannello aperto (con un clic, e da solo con «Oggi») ha ogni avviso,
  collegamento e bottone scoperto e dentro la finestra, e non copre la barra (ricerca, campanella) né il menu; Esc lo
  chiude e rimette il fuoco sulla campanella. Le notifiche di prima coprivano la griglia: chiuso, il pannello non
  copre niente (CORNICE_COPRE guarda la barra intera, campanella compresa);
- i messaggi in basso (un «ok» con «Annulla», un errore, un avviso giallo, con avvisa()): ognuno scoperto, dentro la
  finestra e dentro la colonna della pagina (non sopra il menu, non sopra la barra, le linguette o il pannello aperto),
  e con la pagina scorsa in fondo niente della pagina resta sotto di loro (SOTTO_I_MESSAGGI); il pannello aperto
  finisce sopra i messaggi: né lui copre loro né loro coprono lui;
- la domanda nella pagina (chiedi()): i suoi bottoni scoperti e dentro la finestra; Esc la chiude;
- Dove si fa con la scheda della struttura aperta (a destra): da 900 px i messaggi stanno al centro di quello che resta,
  la scheda non li copre e loro non coprono la scheda; sotto (683) stanno sopra la scheda, e la scheda scorsa fino in
  fondo non resta sotto di loro.
Ognuno ha il suo gemello: un riquadro messo apposta sopra i messaggi, la pagina senza lo spazio dei messaggi in fondo,
il pannello lungo quanto prima della tappa 3 (sopra i messaggi).

Nella versione animata la tendina «Stampa e scarica» finiva sotto la nota del
giorno, gli avvisi e la griglia: ogni riquadro che entra con un'animazione sta
su un piano suo, e quelli dopo nella pagina coprivano la barra. Ora la barra ha
un piano più alto (stile.css, .barra).

Le tendine, la ricerca rapida, le notifiche e i tasti rapidi si cercano per ruolo e nome, come un lettore di
schermo, con gli aiuti di aiuti_browser.py (tappa 1 della base); il controllo di cosa c'è sopra resta quello
visivo (elementFromPoint), sui pezzi trovati così."""
import os
import sys
from datetime import date, timedelta
from urllib.parse import urlparse

from playwright.sync_api import Error as ErrorePlaywright, sync_playwright

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from aiuti_browser import (GRUPPI, TESTO_DEL_MESSAGGIO, apri_comandi, apri_gruppo, apri_la_campanella,  # noqa: E402
                           aspetta_la_campanella, avvisi_della_campanella, campanella, campanella_libera, cerca_rapido,
                           linguette, menu, messaggi_scritti, pannello_avvisi, prepara_domande, principale,
                           togli_i_messaggi, zona_messaggi)

from aiuti_browser import indirizzo_di_prova  # noqa: E402
B = indirizzo_di_prova(sys.argv)   # mai la porta 5000, quella del programma vero
esiti = []
oggi = date.today()
mar = oggi - timedelta(days=(oggi.weekday() - 1) % 7)       # i giorni dei dati di prova (strumenti/demo.py)
GIORNI = [('oggi', oggi), ('domani', oggi + timedelta(days=1)), ('con la sala operatoria', mar),
          ('con la nota del giorno', mar + timedelta(days=2)), ('chiuso (vigilia di Natale)', date(oggi.year, 12, 24)),
          ('festivo (8 dicembre)', date(oggi.year, 12, 8))]
# GRUPPI (aiuti_browser): le voci del menu con una tendina, per nome; dalla tappa 2 solo Aiuto
STAMPA = 'Stampa e scarica'                             # la tendina dei comandi della griglia

VISIBILI = r"""(trovate) => {
  const voci = trovate.filter(e => e.getClientRects().length && getComputedStyle(e).visibility !== 'hidden');
  const male = [];
  const nome = (e) => (e.textContent || '').trim().replace(/\s+/g, ' ').slice(0, 32);
  const chi = (t) => t ? t.tagName.toLowerCase() + (t.className && typeof t.className === 'string' ? '.' + t.className.trim().split(/\s+/)[0] : '')
    + ((t.closest('[class]') && t.closest('[class]') !== t) ? ' dentro .' + String(t.closest('[class]').className).trim().split(/\s+/)[0] : '')
    + (t.closest('.giro-invito') ? ' dentro .giro-invito' : '') : 'niente';
  for (const e of voci) {
    e.scrollIntoView({block: 'nearest', inline: 'nearest'});
    const r = e.getBoundingClientRect();
    if (r.width < 4 || r.height < 4) { continue; }
    if (r.left < -1 || r.right > innerWidth + 1 || r.top < -1 || r.bottom > innerHeight + 1) { male.push(nome(e) + ': fuori dallo schermo'); continue; }
    const y = r.top + r.height / 2;
    for (const x of [r.left + 5, r.left + r.width / 2, r.right - 5]) {
      const t = document.elementFromPoint(x, y);
      if (!(t && (t === e || e.contains(t)))) { male.push(nome(e) + ': sopra c\'è ' + chi(t)); break; }
    }
  }
  return {n: voci.length, male: male};
}"""


# menu, barra e linguette non coprono niente della pagina (dentro <main>), e niente copre le loro voci: per ogni pezzo
# che si vede nella finestra, il punto al centro e quello a 5 pixel dal bordo sinistro. Le notifiche (la campanella di
# oggi, in basso a destra, si chiudono) e i messaggi non sono qui: sono riquadri che stanno sopra la pagina apposta
CORNICE_COPRE = r"""() => {
  const cornice = [...document.querySelectorAll('[data-cornice="menu"], [data-cornice="barra"], [data-cornice="linguette"]')];
  const della = (t) => cornice.find(c => c.contains(t));
  const nome = (e) => e.tagName.toLowerCase() + ' «' + (e.textContent || e.value || '').trim().replace(/\s+/g, ' ').slice(0, 24) + '»';
  const male = [];
  const punti = (r) => [[r.left + Math.min(5, r.width / 2), r.top + r.height / 2], [r.left + r.width / 2, r.top + r.height / 2]]
    .filter(([x, y]) => x >= 0 && y >= 0 && x < innerWidth && y < innerHeight);
  let pagina = 0, voci = 0;
  for (const e of document.querySelectorAll('main a, main button, main input:not([type=hidden]), main select, main textarea, ' +
                                            'main h1, main h2, main th, main td, main label, main li, [data-prova-sotto-al-menu]')) {
    const r = e.getBoundingClientRect();
    if (r.width < 4 || r.height < 4 || getComputedStyle(e).visibility === 'hidden') { continue; }
    if (r.bottom <= 0 || r.top >= innerHeight || r.right <= 0 || r.left >= innerWidth) { continue; }
    pagina += 1;
    for (const [x, y] of punti(r)) {
      const t = document.elementFromPoint(x, y);
      if (t && della(t) && !e.contains(t)) { male.push(nome(e) + ' sotto ' + della(t).getAttribute('data-cornice')); break; }
    }
  }
  for (const c of cornice) {
    for (const e of c.querySelectorAll('a, button, input')) {
      const r = e.getBoundingClientRect();
      if (r.width < 4 || r.height < 4 || r.bottom <= 0 || r.top >= innerHeight || r.right <= 0 || r.left >= innerWidth) { continue; }
      if (e.closest('.v-menu-scorre') && (r.top < e.closest('.v-menu-scorre').getBoundingClientRect().top - 1 ||
          r.bottom > e.closest('.v-menu-scorre').getBoundingClientRect().bottom + 1)) { continue; }   // la parte del menu che scorre
      voci += 1;
      for (const [x, y] of punti(r)) {
        const t = document.elementFromPoint(x, y);
        if (!(t && (t === e || e.contains(t)))) { male.push(c.getAttribute('data-cornice') + ' ' + nome(e) + ': sopra c\'è ' + (t ? nome(t) : 'niente')); break; }
      }
    }
  }
  return {pagina: pagina, voci: voci, male: male};
}"""


def guarda_la_cornice(pg, dove):
    """Menu, barra e linguette non coprono la pagina e non sono coperti: in cima e con la pagina scorsa in fondo."""
    for posto, y in (('in cima', 0), ('in fondo', 100000)):
        pg.evaluate('(y) => window.scrollTo(0, y)', y)
        pg.wait_for_timeout(150)
        r = pg.evaluate(CORNICE_COPRE)
        ok('%s, %s: menu, barra e linguette non coprono niente (%d pezzi della pagina, %d voci)' % (dove, posto, r['pagina'], r['voci']),
           r['voci'] >= 10 and not r['male'], r['male'][:4] or r)
    pg.evaluate('window.scrollTo(0, 0)')


def fine_animazioni(pg, dove):
    """Nell'animata il pannello della campanella scende e i suoi avvisi entrano da destra uno dopo l'altro (i messaggi
    in basso salgono): si aspetta che siano ferme le animazioni dentro dove (un Locator), tranne quelle che non
    finiscono (la barretta del tempo che resta del pannello aperto da solo scorre per 15 secondi)."""
    pg.wait_for_function("(zona) => document.getAnimations().every(a => a.playState !== 'running' || "
                         "!(a.effect && a.effect.target && zona.contains(a.effect.target)) || "
                         "a.effect.getComputedTiming().duration > 5000)",
                         arg=dove.element_handle(), timeout=8000)


# ---------------------------------------------- i riquadri nuovi della tappa 3
RIQUADRI_DI_PROVA = None          # le pagine, scritte più sotto (servono i giorni dei dati di prova)

# niente della cornice (i tipi dati: menu, barra in alto con la campanella, linguette) sta sotto il riquadro (un
# contenitore): per ogni pezzo della cornice che si vede, il punto al centro e quello a 5 px dal bordo sinistro sono suoi.
# Il pannello della campanella aperto sta sopra la pagina come una tendina (anche sopra le linguette, che sono in cima
# alla pagina): non deve coprire il menu e la barra. I messaggi in basso non coprono nemmeno le linguette
NON_COPRE = r"""(riquadro, tipi) => {
  const nome = (e) => e.tagName.toLowerCase() + ' «' + (e.textContent || e.value || e.getAttribute('aria-label') || '').trim().replace(/\s+/g, ' ').slice(0, 24) + '»';
  const male = [];
  for (const c of document.querySelectorAll(tipi.map(t => '[data-cornice="' + t + '"]').join(', '))) {
    for (const e of c.querySelectorAll('a, button, input')) {
      if (riquadro.contains(e)) { continue; }
      const r = e.getBoundingClientRect();
      if (r.width < 4 || r.height < 4 || r.bottom <= 0 || r.top >= innerHeight || r.right <= 0 || r.left >= innerWidth) { continue; }
      const scorre = e.closest('.v-menu-scorre');
      if (scorre && (r.top < scorre.getBoundingClientRect().top - 1 || r.bottom > scorre.getBoundingClientRect().bottom + 1)) { continue; }
      for (const [x, y] of [[r.left + Math.min(5, r.width / 2), r.top + r.height / 2], [r.left + r.width / 2, r.top + r.height / 2]]) {
        const t = document.elementFromPoint(x, y);
        if (t && riquadro.contains(t)) { male.push(c.getAttribute('data-cornice') + ' ' + nome(e) + ' sotto ' + nome(riquadro)); break; }
      }
    }
  }
  return male;
}"""

# i messaggi in basso stanno nella colonna della pagina: a destra del menu, sotto la barra, dentro la finestra
NELLA_COLONNA = r"""(messaggi) => {
  const lato = document.querySelector('[data-cornice="menu"]'), barra = document.querySelector('[data-cornice="barra"]');
  const destra = lato && innerWidth >= 600 ? lato.getBoundingClientRect().right : 0;
  const sotto = barra ? barra.getBoundingClientRect().bottom : 0;
  return messaggi.filter(m => m.getClientRects().length && m.getBoundingClientRect().width > 4).map(m => {
    const r = m.getBoundingClientRect();
    return (r.left < destra - 1 || r.top < sotto - 1 || r.right > innerWidth + 1 || r.bottom > innerHeight + 1)
      ? (m.textContent || '').trim().slice(0, 30) + ': fuori dalla colonna ' + JSON.stringify([r.left, r.top, r.right, r.bottom, destra, sotto]) : null;
  }).filter(x => x);
}"""

# scorsa la pagina fino in fondo, niente della pagina (dentro <main>) resta sotto i messaggi: la pagina prende in fondo
# lo spazio dei messaggi (--v-spazio-messaggi di static/avvisi.js). Conta solo la parte che si vede: una cella di un
# riquadro che scorre per conto suo (i Turni), fuori dal riquadro, non si vede comunque
SOTTO_I_MESSAGGI = r"""() => {
  const siVede = (e, x, y) => { for (let a = e.parentElement; a && a !== document.body; a = a.parentElement) {
      const st = getComputedStyle(a);
      if (st.overflowX !== 'visible' || st.overflowY !== 'visible') { const r = a.getBoundingClientRect();
        if (x < r.left || x > r.right || y < r.top || y > r.bottom) { return false; } } }
    return true; };
  window.scrollTo(0, document.documentElement.scrollHeight);
  const zona = document.querySelector('[data-cornice="messaggi"]');
  if (!zona) { return ['nessuna zona dei messaggi']; }
  const male = [];
  for (const e of document.querySelectorAll('main a, main button, main input:not([type=hidden]), main select, main textarea, main h1, main h2, main th, main td, main label, main li, main p')) {
    if (zona.contains(e)) { continue; }
    const r = e.getBoundingClientRect();
    if (r.width < 4 || r.height < 4 || r.bottom <= 0 || r.top >= innerHeight || r.right <= 0 || r.left >= innerWidth) { continue; }
    for (const [x, y] of [[r.left + Math.min(5, r.width / 2), r.top + r.height / 2], [r.left + r.width / 2, r.top + r.height / 2]]) {
      if (!siVede(e, x, y)) { continue; }
      const t = document.elementFromPoint(x, y);
      if (t && zona.contains(t) && !e.contains(t)) { male.push(e.tagName.toLowerCase() + ' «' + (e.textContent || '').trim().slice(0, 24) + '» sotto i messaggi'); break; }
    }
  }
  window.scrollTo(0, 0);
  return male;
}"""

TRE_MESSAGGI = """() => { window.avvisa('Mattina a Fittizi Mario: salvato.', 'ok', {etichetta: 'Annulla', fai: function () {}});
  window.avvisa('Checklist non salvata: il programma non risponde. Riprovare.', 'errore');
  window.avvisa('Solo 10 ore di riposo fra il turno di Esempietti Anna e quello dopo: il messaggio è lungo e va a capo, ' +
                'come quelli del programma che arrivano a più di centosettanta caratteri con le parti variabili.', 'avviso'); }"""


# niente della scheda di Dove si fa (collegamenti, bottoni, campi, titoli) sta sotto i messaggi in basso; in_fondo: con
# la scheda scorsa fino in fondo
SCHEDA_SCOPERTA = r"""(in_fondo) => {
  const zona = document.querySelector('[data-cornice="messaggi"]'), scheda = document.getElementById('scheda-dove');
  scheda.scrollTop = in_fondo ? scheda.scrollHeight : 0;
  const male = [];
  for (const e of scheda.querySelectorAll('a, button, textarea, input, h2, h3')) {
    const r = e.getBoundingClientRect();
    if (r.width < 4 || r.height < 4 || r.bottom <= 0 || r.top >= innerHeight) { continue; }
    for (const [x, y] of [[r.left + Math.min(5, r.width / 2), r.top + r.height / 2], [r.left + r.width / 2, r.top + r.height / 2]]) {
      const t = document.elementFromPoint(x, y);
      if (t && zona.contains(t)) { male.push(e.tagName.toLowerCase() + ' «' + (e.textContent || '').trim().slice(0, 24) + '» sotto i messaggi'); break; }
    }
  }
  return male;
}"""


def messaggi_con_la_scheda(pg, dove):
    """Dove si fa con la scheda di una struttura aperta: i messaggi in basso scoperti, dentro la finestra, e la scheda
    scoperta (prima #avvisi-dove si spostava al centro di quello che resta; dalla tappa 3 la zona dei messaggi di tutti)."""
    pg.goto(B + '/dove-si-fa/?q=rm+ginocchio&struttura=1')
    pg.locator('#risultati-dove a.sede').first.click()
    pg.wait_for_selector('#scheda-dove:not([hidden]) .dentro-scheda')
    pg.wait_for_timeout(400)                     # nell'animata la scheda entra da destra
    togli_i_messaggi(pg)
    pg.evaluate(TRE_MESSAGGI)
    fine_animazioni(pg, zona_messaggi(pg))
    scritti = messaggi_scritti(pg)
    controlla(pg, scritti.or_(zona_messaggi(pg).get_by_role('button')), '%s: i messaggi con la scheda aperta' % dove)
    largo = pg.viewport_size['width'] >= 900
    male = pg.evaluate(SCHEDA_SCOPERTA, True) + (pg.evaluate(SCHEDA_SCOPERTA, False) if largo else [])
    ok('%s: i messaggi non coprono la scheda della struttura (%s)' % (dove, 'scorsa in cima e in fondo' if largo else 'scorsa in fondo'),
       not male, male[:4])
    togli_i_messaggi(pg)
    pg.keyboard.press('Escape')


def riquadri_nuovi(pg, dove, gemelli=False):
    """La campanella, il suo pannello, i messaggi in basso e la domanda nella pagina aperta: scoperti, dentro la
    finestra, e non sopra la cornice (vedi in cima)."""
    togli_i_messaggi(pg)
    controlla(pg, campanella(pg), '%s: la campanella' % dove)
    # il pannello aperto con un clic: ogni avviso, collegamento e bottone scoperto; la barra e il menu non sotto
    aspetta_la_campanella(pg)
    pannello = apri_la_campanella(pg)
    fine_animazioni(pg, pannello)
    avvisi = avvisi_della_campanella(pg)
    ok('%s: nel pannello della campanella gli avvisi dei dati di prova (%d)' % (dove, avvisi.count()), avvisi.count() >= 1)
    controlla(pg, avvisi.or_(pannello.get_by_role('link')).or_(pannello.get_by_role('button')), '%s: il pannello degli avvisi' % dove)
    # VISIBILI fa scorrere il pannello per vedere ogni avviso: si rimette in cima
    pannello.evaluate('(p) => { p.scrollTop = 0; }')
    male = pannello.evaluate(NON_COPRE, ['menu', 'barra'])
    ok('%s: il pannello aperto non copre la barra né il menu' % dove, not male, male[:4])
    pg.keyboard.press('Escape')
    pg.wait_for_timeout(150)
    ok('%s: Esc chiude il pannello e rimette il fuoco sulla campanella' % dove,
       pannello_avvisi(pg).count() == 0 and pg.evaluate("document.activeElement.id") == 'campanella',
       (pannello_avvisi(pg).count(), pg.evaluate("document.activeElement.id")))
    # i messaggi in basso: tre, di tre livelli
    pg.evaluate(TRE_MESSAGGI)
    fine_animazioni(pg, zona_messaggi(pg))
    scritti = messaggi_scritti(pg)
    controlla(pg, scritti.or_(zona_messaggi(pg).get_by_role('button')), '%s: i messaggi in basso' % dove)
    fuori = scritti.evaluate_all(NELLA_COLONNA)
    ok('%s: i messaggi in basso nella colonna della pagina (non sopra il menu, sotto la barra)' % dove,
       scritti.count() == 3 and not fuori, fuori or scritti.count())
    male = zona_messaggi(pg).evaluate(NON_COPRE, ['menu', 'barra', 'linguette'])
    ok('%s: i messaggi non coprono il menu, la barra e le linguette' % dove, not male, male[:4])
    male = pg.evaluate(SOTTO_I_MESSAGGI)
    ok('%s: scorsa la pagina in fondo, niente della pagina sotto i messaggi' % dove, not male, male[:4])
    # il pannello aperto con i messaggi sullo schermo: finisce sopra di loro, nessuno copre l'altro
    pannello = apri_la_campanella(pg)
    fine_animazioni(pg, pannello)
    pannello.evaluate('(p) => { p.scrollTop = p.scrollHeight; }')
    controlla(pg, scritti.or_(zona_messaggi(pg).get_by_role('button')), '%s: i messaggi con il pannello aperto' % dove)
    controlla(pg, avvisi_della_campanella(pg).last.or_(pannello.get_by_role('button').last), '%s: il pannello con i messaggi' % dove)
    pg.keyboard.press('Escape')
    if gemelli:
        # gemello di VISIBILI sui messaggi: un riquadro della pagina messo apposta sopra i messaggi si vede
        pg.evaluate("""() => { const d = document.createElement('div'); d.id = 'prova-sopra'; d.textContent = 'riquadro di prova';
            d.style.cssText = 'position: fixed; left: 0; right: 0; bottom: 0; height: 45vh; z-index: 60; background: rgba(0,0,0,.1)';
            document.body.appendChild(d); }""")
        r = scritti.evaluate_all(VISIBILI)
        ok('gemello: un riquadro sopra i messaggi si vede', any('sopra c\'è div' in m for m in r['male']), r)
        pg.evaluate("document.getElementById('prova-sopra').remove()")
        # gemello di SOTTO_I_MESSAGGI: senza lo spazio in fondo, la fine della pagina resta sotto i messaggi
        pg.add_style_tag(content='.v-cornice > main { padding-bottom: 0 !important; }')
        male = pg.evaluate(SOTTO_I_MESSAGGI)
        ok('gemello: senza lo spazio dei messaggi in fondo, la pagina sotto i messaggi si vede', male, male)
        # gemello del pannello con i messaggi: lungo quanto la finestra, copre i messaggi (senza lo scroll-padding della
        # pagina, che altrimenti farebbe scorrere la pagina perché ogni avviso resti sopra i messaggi)
        pg.add_style_tag(content='[data-cornice="campanella"] section { max-height: none !important; min-height: 90vh !important; } '
                                 'html { scroll-padding-bottom: 0 !important; }')
        pannello = apri_la_campanella(pg)
        fine_animazioni(pg, pannello)
        r = avvisi_della_campanella(pg).or_(pannello.get_by_role('button')).evaluate_all(VISIBILI)
        ok('gemello: il pannello lungo fino in fondo finisce sotto i messaggi, e si vede', any('sopra c' in m for m in r['male']), r)
        # gemello di NON_COPRE: il pannello spostato sopra il menu (con la barra più in alto del menu)
        pg.add_style_tag(content='[data-cornice="campanella"] section { right: auto !important; left: calc(-100vw + 2px) !important; } '
                                 '[data-cornice="barra"] { z-index: 60 !important; }')
        male = pannello.evaluate(NON_COPRE, ['menu', 'barra'])
        ok('gemello: il pannello sopra il menu si vede', any(m.startswith('menu ') for m in male), male[:3])
        pg.keyboard.press('Escape')
    togli_i_messaggi(pg)
    # la domanda nella pagina: i bottoni scoperti, dentro la finestra; Esc la chiude
    pg.evaluate("() => { window.chiedi('Eliminare questa prova di Fittizi Mario? Il testo è lungo e va a capo come le domande vere.', {si: 'Elimina'}); }")
    pg.wait_for_timeout(250)
    domanda = pg.get_by_role('alertdialog')
    controlla(pg, domanda.get_by_role('button'), '%s: la domanda nella pagina' % dove)
    pg.keyboard.press('Escape')
    pg.wait_for_timeout(150)
    ok('%s: Esc chiude la domanda' % dove, pg.get_by_role('alertdialog').count() == 0)


# con il tasto Tab, da un campo in poi: i campi della pagina (dentro <main>) che prendono il fuoco sotto i messaggi
SOTTO_IL_FUOCO = r"""() => { const e = document.activeElement; const zona = document.querySelector('[data-cornice="messaggi"]');
  if (!e || !zona || zona.contains(e) || !e.closest('main')) { return null; }
  const r = e.getBoundingClientRect(); if (r.width < 4 || r.height < 4) { return null; }
  const t = document.elementFromPoint(r.left + Math.min(r.width / 2, 40), r.top + r.height / 2);
  return t && zona.contains(t) ? (e.name || e.id || e.tagName) : null; }"""


def coperti_con_il_tab(pg, dal, volte=60):
    """I campi che, andando avanti con il tasto Tab da dal, prendono il fuoco sotto i messaggi in basso."""
    pg.locator(dal).focus()
    coperti = []
    for _ in range(volte):
        c = pg.evaluate(SOTTO_IL_FUOCO)
        if c and c not in coperti:
            coperti.append(c)
        pg.keyboard.press('Tab')
    return coperti


def errori_del_modulo(pg, dove, gemelli=False):
    """Revisione della tappa 3: dopo «Salva appuntamento» con tre cose da correggere, i messaggi rossi in basso coprivano
    proprio i campi da correggere, e con il tasto Tab sette campi prendevano il fuoco sotto di loro. Ora i tre errori
    sono un messaggio solo, una riga ciascuno, e un campo che prende il fuoco resta sopra i messaggi (scroll-padding).
    Il salvataggio non riesce: i dati non cambiano. Gemello: senza lo scroll-padding qualche campo finisce sotto."""
    pg.goto(B + '/giorno/%s?struttura=1' % mar.isoformat())
    href = pg.locator('main a[href^="/appuntamento/"]').evaluate_all(
        "as => as.map(a => a.getAttribute('href')).filter(h => /^\\/appuntamento\\/\\d+/.test(h))")
    if not href:
        ok('%s: un appuntamento dei dati di prova da aprire' % dove, False, href)
        return
    pg.goto(B + href[0])
    pg.fill('#telefono', '12')
    pg.evaluate("() => { document.querySelectorAll('form [required]').forEach(e => e.removeAttribute('required')); "
                "document.getElementById('email_paziente').type = 'text'; }")
    pg.fill('#email_paziente', 'fittizi@')
    pg.fill('#importo', 'abc')
    with pg.expect_navigation():
        pg.get_by_role('button', name='Salva appuntamento', exact=True).click()
    rossi = messaggi_scritti(pg, 'errore')
    testo = rossi.first.evaluate(TESTO_DEL_MESSAGGIO) if rossi.count() else ''
    ok('%s: tre errori dopo «Salva appuntamento» in un messaggio rosso solo, una riga ciascuno' % dove,
       rossi.count() == 1 and all(x in testo for x in ('Telefono', 'Email del paziente', 'Importo')) and
       rossi.first.locator('br').count() == 2, (rossi.count(), testo))
    controlla(pg, rossi.or_(zona_messaggi(pg).get_by_role('button')), '%s: il messaggio degli errori' % dove)
    coperti = coperti_con_il_tab(pg, '#telefono')
    ok('%s: con il tasto Tab nessun campo prende il fuoco sotto i messaggi' % dove, not coperti, coperti)
    if gemelli:
        pg.add_style_tag(content='html { scroll-padding-bottom: 0 !important; }')
        coperti = coperti_con_il_tab(pg, '#telefono')
        ok('gemello: senza lo scroll-padding qualche campo prende il fuoco sotto i messaggi', coperti, coperti)


def invito_e_messaggi(br, larghezza, altezza, gemelli=False):
    """Revisione della tappa 3: l'invito della guida («Prima volta su questa pagina?», in basso a sinistra, finché non
    si chiude) copriva l'inizio dei messaggi in basso, anche degli errori che restano. Ora sale sopra di loro: con
    l'invito aperto (una pagina con la guida mai vista) niente copre i messaggi, e i messaggi non coprono l'invito.
    Gemello: l'invito al suo posto di prima copre i messaggi."""
    dove = '%dx%d, invito della guida' % (larghezza, altezza)
    ctx = br.new_context(viewport={'width': larghezza, 'height': altezza})
    ctx.add_init_script("try { localStorage.setItem('guida-benvenuto','2'); localStorage.removeItem('guida-viste'); } catch (e) {}")
    pg = ctx.new_page()
    domande.append(prepara_domande(pg))
    pg.on('pageerror', lambda e: errori.append(str(e)))
    pg.goto(B + '/cose-da-fare')
    invito = pg.get_by_role('button', name='Mostrami come funziona', exact=True)
    try:
        invito.wait_for(timeout=5000)
    except ErrorePlaywright:
        pass
    ok('%s: nella pagina mai vista c\'è l\'invito' % dove, invito.count() == 1)
    pg.evaluate(TRE_MESSAGGI)
    fine_animazioni(pg, zona_messaggi(pg))
    scritti = messaggi_scritti(pg)
    controlla(pg, scritti.or_(zona_messaggi(pg).get_by_role('button')), '%s: i messaggi con l\'invito aperto' % dove)
    controlla(pg, invito.or_(pg.get_by_role('button', name='Non ora', exact=True)), '%s: l\'invito con i messaggi' % dove)
    if gemelli:
        pg.add_style_tag(content='.giro-invito { bottom: 16px !important; }')
        r = scritti.evaluate_all(VISIBILI)
        ok('gemello: l\'invito al suo posto di prima copre i messaggi, e si vede', any('giro-invito' in m for m in r['male']), r)
    ctx.close()


def ok(nome, condizione, dettaglio=''):
    esiti.append(bool(condizione))
    print(('OK ' if condizione else 'KO ') + nome, '' if condizione else dettaglio)


def controlla(pg, voci, nome):
    """voci: un Locator (le voci di una tendina, i risultati, le righe); None se la tendina non si è aperta (la
    prova è già caduta in apri)."""
    if voci is None:
        return
    r = voci.evaluate_all(VISIBILI)
    ok(nome + ' (%d voci)' % r['n'], r['n'] > 0 and not r['male'], r['male'][:4] or 'nessuna voce visibile')


def apri(pg, nome, dove):
    """Apre con un clic la tendina «Stampa e scarica» della pagina o un gruppo del menu (per nome) e torna le sue
    voci; se non si apre la prova cade qui e la raccolta va avanti."""
    try:
        tendina = apri_comandi(pg, nome) if nome == STAMPA else apri_gruppo(pg, nome)
    except (AssertionError, ErrorePlaywright) as e:
        ok('%s: %s si apre' % (dove, nome), False, str(e)[:200])
        return None
    pg.wait_for_timeout(350)                 # nell'animata la tendina entra in .18 s
    return tendina.get_by_role('link')


# il riquadro dei tasti rapidi aperto: dove sta nella finestra (sta al centro con left: 50% e translateX(-50%), stile.css)
DOVE_I_TASTI = """(d) => { const r = d.getBoundingClientRect();
    return {sinistra: Math.round(r.left), destra: Math.round(r.right), finestra: innerWidth,
            centro: Math.round((r.left + r.right) / 2), transform: getComputedStyle(d).transform}; }"""


def tasti_al_centro(pg, dove, gemello=False):
    """Il riquadro dei tasti rapidi (tasto «?») si apre al centro della finestra, per intero, con le righe scoperte
    (revisione dell'unione con la tappa 3, 29/11: nell'animata a-pop finiva con «transform: none» e cancellava il
    translateX(-50%); il riquadro stava a destra di mezza larghezza, e a 683 px usciva dallo schermo, in ogni pagina).
    Gemello: con lo spostamento tolto il controllo vede il riquadro fuori posto."""
    tasti = pg.get_by_role('dialog', name='Tasti rapidi', exact=True)
    pg.evaluate('() => document.activeElement && document.activeElement.blur && document.activeElement.blur()')
    pg.keyboard.press('?')
    try:
        tasti.wait_for(state='visible', timeout=3000)
        fine_animazioni(pg, tasti)
    except ErrorePlaywright as e:
        ok('%s: il tasto «?» apre i tasti rapidi' % dove, False, str(e)[:200])
        return
    if gemello:
        pg.add_style_tag(content='#aiuto-tasti { transform: none !important; animation: none !important; }')
        pg.wait_for_timeout(100)
    r = tasti.evaluate(DOVE_I_TASTI)
    al_centro = r['sinistra'] >= 0 and r['destra'] <= r['finestra'] and abs(r['centro'] - r['finestra'] / 2) <= 2
    if gemello:
        ok('gemello: %s, il riquadro dei tasti senza lo spostamento a sinistra non sta al centro, e il controllo lo vede'
           % dove, not al_centro, r)
    else:
        ok('%s: i tasti rapidi al centro della finestra e per intero' % dove, al_centro, r)
        controlla(pg, tasti.get_by_role('row'), '%s: le righe dei tasti rapidi' % dove)
    pg.keyboard.press('Escape')
    pg.wait_for_timeout(150)


def titolo_della_pagina(pg):
    """Il titolo in cima alla pagina (il primo <h1> della parte principale), con gli spazi semplici."""
    h = principale(pg).get_by_role('heading', level=1)
    return ' '.join(h.first.inner_text().split()) if h.count() else ''


def chiudi(pg):
    pg.keyboard.press('Escape')
    pg.mouse.move(3, 3)
    pg.wait_for_timeout(150)


def rapida(pg, testo, dove):
    """I risultati della ricerca rapida del menu per testo (cerca_rapido di aiuti_browser.py)."""
    try:
        risultati = cerca_rapido(pg, testo)
    except (AssertionError, ErrorePlaywright) as e:
        ok('%s: la ricerca rapida risponde' % dove, False, str(e)[:200])
        return None
    pg.wait_for_timeout(300)
    return risultati


def scrivi(pg, campo, testo, attesa):
    pg.click(campo)
    pg.fill(campo, '')
    pg.keyboard.type(testo, delay=40)
    pg.wait_for_selector(attesa, timeout=5000)
    pg.wait_for_timeout(300)


with sync_playwright() as p:
    br = p.chromium.launch(executable_path=os.environ.get('CHROMIUM') or None)
    errori = []
    domande = []
    for larghezza, altezza in ((1366, 657), (1920, 969)):
        ctx = br.new_context(viewport={'width': larghezza, 'height': altezza})
        ctx.add_init_script("try { localStorage.setItem('guida-benvenuto','2'); "
                            "localStorage.setItem('guida-viste', '{\"*\":1}'); } catch (e) {}")
        pg = ctx.new_page()
        domande.append(prepara_domande(pg))       # ogni domanda del browser passa da qui: nessuna è attesa
        pg.on('pageerror', lambda e: errori.append(str(e)))
        dim = '%dx%d' % (larghezza, altezza)

        # ---------------------------------------------- la griglia del giorno
        for nome, g in GIORNI:
            pg.goto(B + '/giorno/%s?struttura=1' % g.isoformat())
            pg.wait_for_timeout(800)          # le animazioni d'entrata finite
            dove = '%s, giorno %s' % (dim, nome)
            controlla(pg, apri(pg, STAMPA, dove), '%s: Stampa e scarica' % dove)
            for gruppo in GRUPPI:
                controlla(pg, apri(pg, gruppo, dove), '%s: %s' % (dove, gruppo))
            chiudi(pg)
            if nome == 'oggi':
                # appena aperta la pagina, mentre le animazioni d'entrata sono ancora in corso. Il pannello della
                # campanella si apre da solo con gli avvisi mai visti (static/avvisi.js): la scheda torna libera, con
                # la memoria degli avvisi visti dimenticata, come una sessione nuova (aiuti_browser.campanella_libera)
                campanella_libera(pg)
                pg.goto(B + '/giorno/%s?struttura=1' % g.isoformat())
                # gli avvisi arrivano 0,8 secondi dopo la pagina e il pannello si apre da solo: si aspettano, prima di
                # toccare altro (un clic fuori lo chiuderebbe: nell'animata «Stampa e scarica» si apriva dopo il
                # pannello, e lo chiudeva). I dati di prova ne hanno sempre (almeno «Aggiornamento disponibile» e
                # «Messaggi non partiti»): se non arrivano la prova cade, non si salta
                avvisi = avvisi_della_campanella(pg)
                try:
                    avvisi.first.wait_for(timeout=10000)     # con il PC carico la risposta può tardare
                except ErrorePlaywright:
                    pass
                if avvisi.count():
                    fine_animazioni(pg, pannello_avvisi(pg))
                    # di ognuno il riquadro, il collegamento e i bottoni; il titolo (<b>) non ha un ruolo e si prende
                    # dentro gli avvisi trovati per ruolo, come lo prendeva la prova di prima
                    controlla(pg, avvisi.or_(avvisi.get_by_role('link')).or_(avvisi.locator('b')),
                              '%s: il pannello della campanella aperto da solo' % dim)
                    ok('%s: il pannello aperto da solo non prende il fuoco' % dim,
                       pg.evaluate("!document.activeElement || !document.activeElement.closest('[data-cornice=\"campanella\"]')"))
                    pg.keyboard.press('Escape')
                else:
                    ok('%s: il pannello della campanella si apre da solo (gli avvisi arrivano)' % dim, False,
                       'nessun avviso in 10 secondi')
                # aperto da solo mostra al più 4 avvisi nuovi: gli altri arriverebbero alle pagine dopo, come le
                # notifiche di prima. Qui la scheda si ferma di nuovo (gli avvisi rimasti risultano visti)
                campanella_libera(pg, False)
                # «Stampa e scarica» appena aperta la pagina, mentre le animazioni d'entrata sono ancora in corso (il
                # pannello non si riapre: si è appena aperto da solo)
                pg.goto(B + '/giorno/%s?struttura=1' % g.isoformat())
                controlla(pg, apri(pg, STAMPA, '%s, giorno appena aperto' % dim), '%s, giorno appena aperto: Stampa e scarica' % dim)
                chiudi(pg)
                pg.keyboard.press('?')
                pg.wait_for_timeout(300)
                controlla(pg, pg.get_by_role('dialog', name='Tasti rapidi', exact=True).get_by_role('row'), '%s: tasti rapidi' % dim)
                pg.keyboard.press('Escape')

        # ---------------------------------------------- tutte le pagine del menu e delle linguette
        if larghezza == 1366:
            pg.goto(B + '/giorno/%s?struttura=1' % oggi.isoformat())
            indirizzi = []

            def aggiungi(hrefs):
                for h in hrefs:
                    if h and not h.startswith('#') and urlparse(h).path not in [urlparse(x).path for x in indirizzi]:
                        indirizzi.append(h)
            voci = menu(pg).get_by_role('link', include_hidden=True).evaluate_all('as => as.map(a => a.getAttribute("href"))')
            aggiungi(voci)
            # le linguette di ogni voce: si raggiungono dalla pagina della voce
            for h in list(indirizzi):
                pg.goto(B + h if h.startswith('/') else h)
                if linguette(pg).count():
                    aggiungi(linguette(pg).get_by_role('link').evaluate_all('as => as.map(a => a.getAttribute("href"))'))
            dal_menu = list(indirizzi)
            for extra in ('/appuntamento?data=%s&struttura=1' % mar.isoformat(), '/pazienti/nuovo', '/attesa/nuova'):
                indirizzi.append(extra)
            for h in indirizzi:
                pg.goto(B + h if h.startswith('/') else h)
                pg.wait_for_timeout(600)
                dove = '%s, %s' % (dim, urlparse(h).path)
                for gruppo in GRUPPI:
                    controlla(pg, apri(pg, gruppo, dove), '%s: %s' % (dove, gruppo))
                chiudi(pg)
                guarda_la_cornice(pg, dove)
            ok('%s: pagine del menu e delle linguette provate (%d)' % (dim, len(dal_menu)), len(dal_menu) >= 28, dal_menu)
            # il gemello di CORNICE_COPRE: un riquadro della pagina messo apposta sotto il menu si vede
            pg.goto(B + '/pazienti')
            pg.evaluate("""() => { const d = document.createElement('div'); d.setAttribute('data-prova-sotto-al-menu', '');
                d.textContent = 'riquadro di prova'; d.style.cssText = 'position: fixed; left: 20px; top: 300px; width: 120px; height: 30px;';
                document.querySelector('main').appendChild(d); }""")
            r = pg.evaluate(CORNICE_COPRE)
            ok('gemello: un riquadro della pagina sotto il menu viene visto', any('riquadro di prova' in m for m in r['male']), r['male'])

        # ---------------------------------------------- ricerca rapida e suggerimenti
        for pagina in ('/giorno/%s?struttura=1' % mar.isoformat(), '/pazienti'):
            pg.goto(B + pagina)
            pg.wait_for_timeout(600)
            dove = '%s, %s' % (dim, pagina.split('?')[0])
            controlla(pg, rapida(pg, 'Sep', dove), '%s: risultati della ricerca rapida' % dove)
            chiudi(pg)
        # i suggerimenti sono il contenuto delle pagine (prenotazione, scheda, lista d'attesa), non la cornice:
        # restano con i loro selettori fino alla tappa della loro area
        pg.goto(B + '/appuntamento?data=%s&struttura=1' % mar.isoformat())
        pg.wait_for_timeout(600)
        scrivi(pg, '#cerca_paziente', 'Sep', '#suggerimenti button')
        controlla(pg, pg.locator('#suggerimenti button'), '%s, prenotazione: suggerimenti del paziente' % dim)
        chiudi(pg)
        scrivi(pg, '#luogo_nascita_testo', 'nap', '#suggerimenti-luogo button')
        controlla(pg, pg.locator('#suggerimenti-luogo button'), '%s, prenotazione: suggerimenti del luogo di nascita' % dim)
        chiudi(pg)
        pg.goto(B + '/pazienti/nuovo')
        pg.wait_for_timeout(600)
        scrivi(pg, '#luogo_nascita_testo', 'san gi', '#suggerimenti-luogo button')
        controlla(pg, pg.locator('#suggerimenti-luogo button'), '%s, scheda nuova: suggerimenti del luogo di nascita' % dim)
        chiudi(pg)
        pg.goto(B + '/attesa/nuova')
        pg.wait_for_timeout(600)
        scrivi(pg, '#cerca_paziente', 'Sep', '#suggerimenti button')
        controlla(pg, pg.locator('#suggerimenti button'), '%s, lista d\'attesa: suggerimenti del paziente' % dim)
        ctx.close()

    # ---------------------------------------------- la tendina della Sala e dei Posti letto a 1280 e 1024 (28/11)
    for larghezza in (1280, 1024):
        ctx = br.new_context(viewport={'width': larghezza, 'height': 657})
        ctx.add_init_script("try { localStorage.setItem('guida-benvenuto','2'); "
                            "localStorage.setItem('guida-viste', '{\"*\":1}'); } catch (e) {}")
        pg = ctx.new_page()
        domande.append(prepara_domande(pg))
        pg.on('pageerror', lambda e: errori.append(str(e)))
        dim = '%dx657' % larghezza
        # i Posti letto stanno in /posti-letto (fino alla revisione dell'unione con la tappa 3 qui c'era
        # /sala/posti-letto, che è la Sala di oggi: la tendina dei Posti letto non era mai provata). Ogni pagina dice
        # chi è dal titolo in cima; il gemello, una volta, con l'indirizzo di prima: il controllo vede la Sala
        for nome, h, titolo in (('Sala', '/sala/%s?struttura=1' % mar.isoformat(), 'Sala operatoria · '),
                                ('Posti letto', '/posti-letto?dal=%s&struttura=1' % mar.isoformat(), 'Posti letto · ')):
            pg.goto(B + h)
            pg.wait_for_timeout(400)
            dove = '%s, %s' % (dim, nome)
            ok('%s: la pagina è proprio quella (%s)' % (dove, h.split('?')[0]), titolo_della_pagina(pg).startswith(titolo),
               titolo_della_pagina(pg))
            if larghezza == 1280 and nome == 'Posti letto':
                pg.goto(B + '/sala/posti-letto?dal=%s&struttura=1' % mar.isoformat())
                ok('gemello: con l\'indirizzo di prima (/sala/posti-letto) la pagina è la Sala, e il controllo lo vede',
                   titolo_della_pagina(pg).startswith('Sala operatoria · '), titolo_della_pagina(pg))
                pg.goto(B + h)
                pg.wait_for_timeout(400)
            voci = apri(pg, STAMPA, dove)
            controlla(pg, voci, '%s: Stampa e scarica aperta con il clic, fuori dal menu' % dove)
            if voci is not None and nome == 'Sala':
                # il gemello: la tendina rimessa dove la metteva gestionale.js prima (allineata al bordo destro del
                # bottone, che è andato a capo, e spostata solo fin dentro lo schermo, a 8 px) finisce sotto il menu, e
                # il controllo lo vede
                sotto = pg.evaluate("""() => { const t = document.querySelector('[data-guida="sala-pianificazione"] .tendina');
                    t.style.left = ''; t.style.right = '';
                    let r = t.getBoundingClientRect();
                    if (r.left < 8) { t.style.left = Math.round(8 - t.parentElement.getBoundingClientRect().left) + 'px'; t.style.right = 'auto'; }
                    r = t.getBoundingClientRect();
                    const e = document.elementFromPoint(r.left + 20, r.top + 20);
                    return !!(e && e.closest('[data-cornice="menu"]')); }""")
                r = voci.evaluate_all(VISIBILI)
                ok('%s: gemello, la tendina dove si apriva prima finisce sotto il menu e il controllo lo vede' % dove,
                   sotto and r['male'], r)
            chiudi(pg)
            # passandoci sopra con il mouse, senza clic (si apre con il CSS)
            pg.goto(B + h)
            pg.wait_for_timeout(400)
            bottone = principale(pg).get_by_role('button', name=STAMPA, exact=True)
            bottone.hover()
            pg.wait_for_timeout(350)
            controlla(pg, principale(pg).get_by_role('menu').get_by_role('link'),
                      '%s: Stampa e scarica aperta passandoci sopra, fuori dal menu' % dove)
            pg.mouse.move(3, 600)
        ctx.close()

    # ---------------------------------------------- la pagina spostata di lato (unione con la 1.12.11, 28/12)
    ctx = br.new_context(viewport={'width': 683, 'height': 657})
    ctx.add_init_script("try { localStorage.setItem('guida-benvenuto','2'); "
                        "localStorage.setItem('guida-viste', '{\"*\":1}'); } catch (e) {}")
    pg = ctx.new_page()
    domande.append(prepara_domande(pg))
    pg.on('pageerror', lambda e: errori.append(str(e)))
    pg.goto(B + '/sala/%s?struttura=1' % mar.isoformat())
    pg.wait_for_timeout(400)
    # una riga larga in fondo alla pagina, come la tabella di un giorno pieno: così non dipende dai dati di prova
    pg.evaluate("""() => { const d = document.createElement('div'); d.style.cssText = 'width: 1000px; height: 1px';
        document.querySelector('main').appendChild(d); window.scrollTo(190, 0); }""")
    dove = '683x657, Sala spostata di lato'
    ok('%s: il menu è uscito a sinistra' % dove, pg.evaluate(
        "() => document.querySelector('[data-cornice=\"menu\"]').getBoundingClientRect().right < 0"))
    # si misura la tendina, senza VISIBILI: lui porta ogni voce dentro lo schermo, e il difetto non si vedrebbe
    dentro = """() => { const r = document.querySelector('[data-guida="sala-pianificazione"] .tendina')
        .getBoundingClientRect(); return r.width > 0 && r.left >= 0 && r.right <= innerWidth; }"""
    voci = apri(pg, STAMPA, dove)
    ok('%s: Stampa e scarica aperta con il clic, per intero nello schermo' % dove,
       voci is not None and pg.evaluate(dentro))
    # il gemello: la tendina allineata al bottone, com'era finché si regolava sul menu uscito dallo schermo
    pg.evaluate("""() => { const t = document.querySelector('[data-guida="sala-pianificazione"] .tendina');
        t.style.left = ''; t.style.right = ''; }""")
    ok('%s: gemello, la tendina allineata al bottone esce dallo schermo e il controllo lo vede' % dove,
       voci is not None and not pg.evaluate(dentro))
    ctx.close()

    # ---------------------------------------------- quello che si apre sotto il bordo della finestra (28/12)
    # quello che si preme o si scrive sta appena sopra il bordo, il posto peggiore. Anche qui si misura senza VISIBILI
    PRENOTA = '/appuntamento?data=%s&struttura=1' % mar.isoformat()
    SI_APRONO = (
        ('il riquadro del «+» degli Ambulatori',
         '/ambulatori/settimana/%s?struttura=1' % (oggi + timedelta(days=7)).isoformat(),
         '#matrice-ambulatori tbody tr:nth-child(3) .metti > summary', None, '.metti[open] form'),
        ('il messaggio del codice fiscale', PRENOTA, '#codice_fiscale', 'FNTPRV80A01F839X', '#esito-cf:not(:empty)'),
        ('i luoghi di nascita', PRENOTA, '#luogo_nascita_testo', 'san g', '#suggerimenti-luogo:not([hidden])'))
    for gemello in (False, True):
        ctx = br.new_context(viewport={'width': 1280, 'height': 600})
        ctx.add_init_script("try { localStorage.setItem('guida-benvenuto','2'); "
                            "localStorage.setItem('guida-viste', '{\"*\":1}'); } catch (e) {}")
        if gemello:                                     # la pagina che non scorre da sola, com'era
            ctx.add_init_script("Element.prototype.scrollIntoView = function () {};")
        pg = ctx.new_page()
        domande.append(prepara_domande(pg))
        pg.on('pageerror', lambda e: errori.append(str(e)))
        for nome, h, da, testo, aperto in SI_APRONO:
            pg.goto(B + h)
            pg.wait_for_timeout(400)
            pg.locator(da).first.evaluate("e => scrollBy(0, e.getBoundingClientRect().bottom - innerHeight + 8)")
            if testo:
                scrivi(pg, da, testo, aperto)
            else:
                pg.locator(da).first.click()
                pg.wait_for_timeout(300)
            r = pg.locator(aperto).bounding_box()
            intero = min(r['x'], r['y']) >= 0 and r['x'] + r['width'] <= 1280 and r['y'] + r['height'] <= 600
            if gemello:
                ok('gemello: senza lo scorrimento il controllo vede fuori dalla finestra %s' % nome, not intero, r)
            else:
                ok('1280x600: %s per intero nella finestra' % nome, intero, r)
        ctx.close()

    # ---------------------------------------------- i riquadri nuovi della tappa 3, in chiaro e in scuro
    RIQUADRI_DI_PROVA = ('/giorno/%s?struttura=1' % mar.isoformat(), '/personale/turni', '/conferme', '/oggi')
    for larghezza, altezza in ((1366, 657), (1024, 657), (683, 657)):
        for tema in ('chiaro', 'scuro'):
            ctx = br.new_context(viewport={'width': larghezza, 'height': altezza})
            ctx.add_init_script("try { localStorage.setItem('guida-benvenuto','2'); "
                                "localStorage.setItem('guida-viste', '{\"*\":1}'); "
                                "localStorage.setItem('gestionale-tema', '%s'); } catch (e) {}" % tema)
            pg = ctx.new_page()
            domande.append(prepara_domande(pg))
            pg.on('pageerror', lambda e: errori.append(str(e)))
            for h in RIQUADRI_DI_PROVA:
                pg.goto(B + h)
                pg.wait_for_timeout(500)
                dove = '%dx%d %s, %s' % (larghezza, altezza, tema, urlparse(h).path)
                ok('%s: il tema %s' % (dove, tema), pg.evaluate("document.documentElement.classList.contains('scuro')") == (tema == 'scuro'))
                riquadri_nuovi(pg, dove, gemelli=(h == RIQUADRI_DI_PROVA[0] and tema == 'chiaro'))
            messaggi_con_la_scheda(pg, '%dx%d %s, Dove si fa' % (larghezza, altezza, tema))
            if tema == 'chiaro' and larghezza == 1366:
                # il gemello: la zona dei messaggi senza lo spostamento a sinistra, sotto la scheda (più in alto)
                pg.goto(B + '/dove-si-fa/?q=rm+ginocchio&struttura=1')
                pg.locator('#risultati-dove a.sede').first.click()
                pg.wait_for_selector('#scheda-dove:not([hidden]) .dentro-scheda')
                pg.wait_for_timeout(400)
                pg.add_style_tag(content='[data-cornice="messaggi"] { right: 0 !important; }')
                pg.evaluate(TRE_MESSAGGI)
                pg.wait_for_timeout(500)
                r = messaggi_scritti(pg).evaluate_all(VISIBILI)
                ok('gemello: i messaggi non spostati, sotto la scheda di Dove si fa, si vedono', r['male'], r)
            ctx.close()

    # ---------------------------------------------- gli errori di un modulo e l'invito della guida, con i messaggi in basso
    for larghezza, altezza in ((1366, 657), (1024, 657), (683, 657)):
        ctx = br.new_context(viewport={'width': larghezza, 'height': altezza})
        ctx.add_init_script("try { localStorage.setItem('guida-benvenuto','2'); "
                            "localStorage.setItem('guida-viste', '{\"*\":1}'); } catch (e) {}")
        pg = ctx.new_page()
        domande.append(prepara_domande(pg))
        pg.on('pageerror', lambda e: errori.append(str(e)))
        errori_del_modulo(pg, '%dx%d, appuntamento' % (larghezza, altezza), gemelli=(larghezza == 1366))
        ctx.close()
        invito_e_messaggi(br, larghezza, altezza, gemelli=(larghezza == 1366))

    # ---------------------------------------------- la cornice a 1024 e 683 (menu a sole icone), tasti, stampa
    for larghezza, altezza in ((1024, 657), (683, 657)):
        ctx = br.new_context(viewport={'width': larghezza, 'height': altezza})
        ctx.add_init_script("try { localStorage.setItem('guida-benvenuto','2'); "
                            "localStorage.setItem('guida-viste', '{\"*\":1}'); } catch (e) {}")
        pg = ctx.new_page()
        domande.append(prepara_domande(pg))
        pg.on('pageerror', lambda e: errori.append(str(e)))
        dim = '%dx%d' % (larghezza, altezza)
        for h in dal_menu:
            pg.goto(B + h if h.startswith('/') else h)
            pg.wait_for_timeout(400)
            guarda_la_cornice(pg, '%s, %s' % (dim, urlparse(h).path))
        pg.goto(B + '/giorno/%s?struttura=1' % mar.isoformat())
        pg.wait_for_timeout(400)
        controlla(pg, apri(pg, 'Aiuto', '%s, giorno' % dim), '%s, giorno: Aiuto' % dim)
        chiudi(pg)
        ctx.close()

    # ---------------------------------------------- il riquadro dei tasti rapidi al centro (revisione dell'unione, 29/11)
    for larghezza in (1366, 1024, 683):
        ctx = br.new_context(viewport={'width': larghezza, 'height': 657})
        ctx.add_init_script("try { localStorage.setItem('guida-benvenuto','2'); "
                            "localStorage.setItem('guida-viste', '{\"*\":1}'); } catch (e) {}")
        pg = ctx.new_page()
        domande.append(prepara_domande(pg))
        pg.on('pageerror', lambda e: errori.append(str(e)))
        for h in ('/sala/%s?struttura=1' % mar.isoformat(), '/posti-letto?struttura=1', '/esportazioni?struttura=1',
                  '/pazienti', '/giorno/%s?struttura=1' % mar.isoformat()):
            pg.goto(B + h)
            pg.wait_for_timeout(500)
            tasti_al_centro(pg, '%dx657, %s' % (larghezza, urlparse(h).path))
        if larghezza == 683:
            tasti_al_centro(pg, '%dx657, %s' % (larghezza, urlparse(h).path), gemello=True)
        ctx.close()

    ctx = br.new_context(viewport={'width': 1366, 'height': 657})
    ctx.add_init_script("try { localStorage.setItem('guida-benvenuto','2'); "
                        "localStorage.setItem('guida-viste', '{\"*\":1}'); } catch (e) {}")
    pg = ctx.new_page()
    domande.append(prepara_domande(pg))
    pg.on('pageerror', lambda e: errori.append(str(e)))
    # i tasti G, E, C e D (gestionale.js clicca il primo [data-tasto]): dalla settimana della seconda struttura, in un
    # giorno che non è oggi, portano alla pagina giusta con struttura e giorno
    altro = oggi + timedelta(days=9)
    partenza = B + '/settimana/%s?struttura=2' % altro.isoformat()
    for tasto, atteso in (('g', '/giorno/%s?struttura=2' % altro.isoformat()),
                          ('e', '/giorno/%s/elenco?struttura=2' % altro.isoformat()),
                          ('c', '/conferme?struttura=2'), ('d', '/dove-si-fa/?struttura=2')):
        pg.goto(partenza)
        pg.wait_for_timeout(300)
        pg.mouse.click(900, 600)                    # il fuoco nella pagina, fuori dai campi
        try:
            with pg.expect_navigation(timeout=5000):
                pg.keyboard.press(tasto)
        except ErrorePlaywright:
            pass
        ok('tasto %s: %s' % (tasto.upper(), atteso), pg.url == B + atteso, pg.url)
    # in stampa la cornice sparisce e la pagina comincia dal bordo (le 8 pagine che si stampano le confronta in PDF
    # strumenti/confronta_rami.py)
    IN_STAMPA = """() => ({cornice: [...document.querySelectorAll('[data-cornice]')].filter(e => e.getClientRects().length)
                        .map(e => e.getAttribute('data-cornice')), sinistra: document.querySelector('main').getBoundingClientRect().left})"""
    for h in ('/mese/%s?struttura=1' % oggi.isoformat()[:7], '/cassa/%s?struttura=1' % oggi.isoformat(), '/conferme'):
        pg.goto(B + h)
        pg.emulate_media(media='print')
        r = pg.evaluate(IN_STAMPA)
        ok('in stampa la cornice sparisce: %s' % urlparse(h).path, not r['cornice'] and r['sinistra'] < 1, r)
        pg.emulate_media(media='screen')
    # il gemello: con il menu rimesso in stampa (una regola aggiunta nella pagina) il controllo lo vede
    pg.add_style_tag(content='@media print { [data-cornice="menu"] { display: flex !important; } }')
    pg.emulate_media(media='print')
    r = pg.evaluate(IN_STAMPA)
    ok('gemello: il menu rimesso in stampa si vede', r['cornice'] == ['menu'], r)
    pg.emulate_media(media='screen')
    pg.reload()
    pg.add_style_tag(content='@media print { main { margin-left: 248px !important; } }')    # il posto del menu lasciato
    pg.emulate_media(media='print')
    r = pg.evaluate(IN_STAMPA)
    ok('gemello: la pagina spostata a destra in stampa si vede', not r['cornice'] and r['sinistra'] >= 247, r)
    pg.emulate_media(media='screen')
    ctx.close()
    ok('nessun errore JavaScript', not errori, errori[:3])
    inattese = [x for d in domande for x in d.inattese]
    ok('nessuna domanda del browser inattesa', not inattese, inattese)
    br.close()
print('\n%d prove nel browser, %d superate' % (len(esiti), sum(esiti)))
sys.exit(0 if all(esiti) else 1)
