/* Gli avvisi della cornice (1.13, tappa 3 della base): i messaggi in basso e la campanella. Questo file sta nella testa
   di base.html, dopo domande.js e prima degli script delle pagine: Turni e Dove si fa (turni.js, dove.js) mandano i loro
   messaggi già mentre la pagina si carica (l'«Annulla» dopo il ricaricare).

   I MESSAGGI IN BASSO: avvisa(righe, livello, azione), una funzione sola per tutti (prima Turni e Dove si fa ne avevano
   ognuno una copia, e la checklist della Sala una finestrella del browser).
   - righe: un testo o un elenco di testi (le righe vuote non contano); livello: 'ok' (il normale), 'avviso' (giallo),
     'errore' (rosso); azione: {etichetta: 'Annulla', fai: function} per un bottone dentro il messaggio (Turni: Annulla e
     Rifai, anche con Ctrl+Z e Ctrl+Y; Dove si fa: Annulla dopo «Segna»), e/o {posto: 'nome'}: il messaggio prende il
     posto di quello di prima con lo stesso nome (Turni: il codice scritto che non c'è, uno solo alla volta). Rende il
     messaggio, o null.
   - La zona è una sola: quella di base.html, in cima a <main>, con i messaggi del programma dopo un'azione (i flash), con
     role="status" e il nome «Messaggi»; se la pagina non ne ha, la fa questo file (nelle pagine con la cornice subito,
     vuota, perché i lettori di schermo la conoscano prima del primo messaggio). Nella cornice veste.css la mette in basso,
     al centro della colonna, sopra la pagina; la pagina sotto prende in fondo lo spazio dei messaggi, così scorsa fino in
     fondo niente resta sotto di loro, e un campo che prende il fuoco non finisce sotto di loro (scroll-padding). Nelle
     pagine senza menu i messaggi restano in cima, come prima.
   - Ogni messaggio ha la × per chiuderlo. Gli errori e gli avvisi gialli restano finché si chiudono; gli altri spariscono
     dopo 6 secondi, di più se sono lunghi (1 secondo ogni 15 caratteri oltre gli 80) e almeno 9 secondi con un bottone
     («Annulla»: in Dove si fa era così; non mentre ci si passa sopra con il mouse o c'è il fuoco dentro) ma restano nella
     zona, senza bottoni, per i lettori di schermo, fino al cambio pagina (piano/DECISIONI-VESTE.md, Cornice). Sullo
     schermo al più 4: escono prima gli «ok», mai gli errori e gli avvisi gialli (restano finché si chiudono). Un
     messaggio uguale a uno sullo schermo (stesso livello e stesso testo) prende il suo posto invece di aggiungersi. Un
     messaggio «ok» nuovo toglie dallo schermo il messaggio «ok» di prima mandato da uno script (in Turni il suo «Annulla»
     non varrebbe più); quelli del programma restano. Più errori (o avvisi gialli) del programma arrivati insieme, dopo
     un salvataggio con più cose da correggere, sono un messaggio solo, una riga per errore, con una × sola: una pila di
     riquadri copriva i campi da correggere.
   - Il testo sta direttamente nell'elemento del messaggio (classe avviso, e errore se è rosso: aiuti_browser.nella_zona
     lo trova così), sempre con textContent, mai come HTML; data-livello dice il livello alle prove.

   LA CAMPANELLA (_campanella.html, nella barra in alto), al posto delle notifiche a scomparsa di prima (in basso a destra,
   coprivano la griglia), con gli stessi dati (/notifiche.json della struttura della pagina, l'indirizzo in data-indirizzo
   del pannello: dagli altri PC il programma li filtra per area) e le stesse azioni («Fatto», «Domani»: POST con
   X-Richiesta: notifica). Si chiedono 0,8 secondi dopo la pagina e poi ogni 5 minuti, come prima.
   - Il bottone ha il numero degli avvisi non chiusi, rosso se fra loro c'è un avviso rosso; il numero è anche nel nome
     del bottone, per i lettori di schermo («Avvisi: 3, di cui 1 urgente»), e nel title, che si vede passandoci sopra
     con il mouse (le icone senza testo hanno il nome nel title: piano/DECISIONI-VESTE.md).
   - Il pannello «Avvisi»: prima i rossi, poi gli altri, ognuno con titolo, testo (il collegamento di prima), Fatto e
     Domani se li ha, e la × per chiuderlo; in alto la × «Chiudi gli avvisi». Si apre con un clic sulla campanella (il
     fuoco va nel pannello) e si chiude con Esc (il fuoco torna alla campanella), con un clic fuori, con la campanella
     (anche quando si è aperto da solo), con la sua ×, o andando con il tasto Tab fuori.
   - Si apre da solo, come la notifica di prima: subito quando arriva un avviso mai visto in questa scheda (anche se si
     era aperto da poco: un avviso nuovo non passa inosservato), e per gli avvisi già visti più di 2 ore fa al più una
     volta ogni 2 ore. Aperto da solo mostra solo gli avvisi nuovi, al più 4, prima i rossi (come le notifiche di prima:
     gli altri nuovi alla pagina dopo), più «Tutti gli avvisi (N)», che apre l'elenco intero; non prende il fuoco, lo dice
     ai lettori di schermo e si richiude da solo dopo 15 secondi (non mentre ci si passa sopra con il mouse: uscito il
     mouse, dopo 6 secondi), come le notifiche di prima.
   - Non si apre da solo sopra quello che si sta usando (revisione dell'unione con la tappa 3, 29/11): con una tendina
     dei comandi della pagina aperta («Stampa e scarica», con il clic, passandoci sopra o con il fuoco) o con i
     suggerimenti di un campo aperti aspetta che si chiudano (guarda ogni mezzo secondo), poi si apre. Prima si metteva
     sopra la tendina aperta e il clic sulla voce finiva sull'avviso: un'altra pagina, o «Domani» su una cosa da fare.
     Aperto da solo, se poi se ne apre una si richiude (gli avvisi sono già visti e non tornano subito). Le tendine del
     menu e i risultati della ricerca rapida stanno sopra il pannello e non contano.
   - Un avviso chiuso (×, «Fatto», «Domani») resta chiuso finché la scheda del browser è aperta (sessionStorage
     «notifiche-chiuse», come prima); gli avvisi che si sono visti nel pannello sono «visti» per 2 ore
     («notifiche-viste»). «Fatto» e «Domani», mentre la richiesta parte, non si spengono con disabled (il browser
     porterebbe il fuoco fuori dal pannello): aria-disabled, e un secondo clic non conta; fatto, il fuoco va all'avviso
     dopo, come con la ×.
   - Nel riepilogo live (body.pagina-live, anche senza il Modo schermo) gli avvisi non si chiedono nemmeno (hanno dei
     nomi; e non visti risulterebbero visti nelle altre pagine): la campanella c'è, nascosta. Il pannello lo riempie solo
     questo file, mai il programma (prove_canarino.py). Se «Fatto» o «Domani» non si salvano, l'avviso resta e il motivo
     del programma (dagli altri PC «solo guardare») va in un messaggio rosso in basso. */
(function () {
  'use strict';

  var SVG = 'http://www.w3.org/2000/svg';

  // la × dei messaggi e degli avvisi: un'icona (Lucide «x», come _icone.html), il nome nel bottone
  function iconaChiudi() {
    var s = document.createElementNS(SVG, 'svg');
    s.setAttribute('viewBox', '0 0 24 24');
    s.setAttribute('aria-hidden', 'true');
    s.setAttribute('focusable', 'false');
    ['M18 6 6 18', 'm6 6 12 12'].forEach(function (d) {
      var p = document.createElementNS(SVG, 'path');
      p.setAttribute('d', d);
      s.appendChild(p);
    });
    return s;
  }

  function bottone(classe, testo, nome) {
    var b = document.createElement('button');
    b.type = 'button';
    b.className = classe;
    if (testo) { b.textContent = testo; }
    if (nome) { b.setAttribute('aria-label', nome); b.title = nome; }
    return b;
  }

  /* ================================================================ i messaggi in basso */
  var DURATA_OK = 6000;            // gli «ok» spariscono dopo 6 secondi...
  var CORTO = 80;                  // ... fino a 80 caratteri; poi 1 secondo in più ogni 15 caratteri
  var DURATA_AZIONE = 9000;        // e almeno 9 secondi con un bottone («Annulla»: in Dove si fa era così)
  var SULLO_SCHERMO = 4;           // al più 4 messaggi sullo schermo (escono prima gli «ok», mai gli errori)
  var NASCOSTI = 20;               // gli «ok» spariti che restano per i lettori di schermo (Turni ne fa molti)
  var zona = null;

  function laZona(crea) {
    if (zona && document.contains(zona)) { return zona; }
    zona = document.querySelector('[data-cornice="messaggi"]');
    if (zona || !crea) { return zona; }
    var dove = document.querySelector('main') || document.body;
    if (!dove) { return null; }
    zona = document.createElement('div');
    zona.className = 'avvisi v-messaggi';
    zona.setAttribute('data-cornice', 'messaggi');
    zona.setAttribute('role', 'status');
    zona.setAttribute('aria-label', 'Messaggi');
    dove.insertBefore(zona, dove.firstChild);
    osserva(zona);
    return zona;
  }

  // la pagina sotto prende in fondo lo spazio dei messaggi (veste.css, --v-spazio-messaggi): scorsa fino in fondo,
  // niente resta coperto; lo stesso spazio tiene sopra i messaggi il campo che prende il fuoco (scroll-padding), il
  // riquadro dei Turni che scorre e l'invito della guida
  var osservata = null;
  function misura() {
    var z = laZona(false);
    var alto = 0;
    if (z && getComputedStyle(z).position === 'fixed') {
      Array.prototype.forEach.call(z.children, function (m) {
        if (!m.classList.contains('v-messaggio-andato')) { alto = Math.max(alto, window.innerHeight - m.getBoundingClientRect().top); }
      });
    }
    document.documentElement.style.setProperty('--v-spazio-messaggi', alto ? Math.ceil(alto + 16) + 'px' : '0px');
  }
  function osserva(z) {
    if (osservata === z) { return; }
    osservata = z;
    if (window.ResizeObserver) { new ResizeObserver(misura).observe(z); }
    if (window.MutationObserver) { new MutationObserver(misura).observe(z, { childList: true, subtree: true, attributes: true }); }
    window.addEventListener('resize', misura);
  }

  function visibili() {
    var z = laZona(false);
    return z ? Array.prototype.filter.call(z.children, function (m) {
      return m.hasAttribute('data-livello') && !m.classList.contains('v-messaggio-andato');
    }) : [];
  }

  // il messaggio sparisce dallo schermo ma resta per i lettori di schermo, senza i bottoni (niente fuoco su un pezzo
  // che non si vede)
  function vai(m) {
    clearTimeout(m._timer);
    var b = m.querySelector('.v-messaggio-bottoni');
    if (b) { b.parentNode.removeChild(b); }
    m.removeAttribute('role');
    m.classList.add('v-messaggio-andato');
    m.setAttribute('data-andato', '');        // anche come attributo, per l'animata (animazioni.css non usa le classi v-)
    var z = laZona(false);
    if (z) {
      var andati = z.querySelectorAll(':scope > .v-messaggio-andato');
      for (var i = 0; i < andati.length - NASCOSTI; i++) { z.removeChild(andati[i]); }
    }
  }

  function chiudi(m) {
    clearTimeout(m._timer);
    var dentro = m.contains(document.activeElement);
    if (m.parentNode) { m.parentNode.removeChild(m); }
    if (dentro) {          // il fuoco non resta nel vuoto: al messaggio dopo, o alla pagina
      var altri = visibili();
      var x = altri.length && altri[altri.length - 1].querySelector('.v-messaggio-chiudi');
      if (x) { x.focus(); } else if (document.querySelector('main')) {
        var main = document.querySelector('main');
        if (!main.hasAttribute('tabindex')) { main.setAttribute('tabindex', '-1'); }
        main.focus();
      }
    }
  }

  // il testo di un messaggio, senza i suoi bottoni (per riconoscere i doppioni)
  function testoDi(m) {
    return Array.prototype.map.call(m.childNodes, function (n) {
      return n.nodeType === 3 ? n.textContent : (n.nodeName === 'BR' ? '\n' : '');
    }).join('').replace(/[ \t]+/g, ' ').trim();
  }

  // quanto resta sullo schermo un «ok»: 6 secondi, di più se è lungo, almeno 9 con un bottone
  function durata(m, azione) {
    var lungo = Math.max(0, testoDi(m).length - CORTO);
    var t = DURATA_OK + Math.ceil(lungo / 15) * 1000;
    return azione && azione.etichetta ? Math.max(t, DURATA_AZIONE) : t;
  }

  function aspetta(m) {
    clearTimeout(m._timer);
    m._timer = setTimeout(function () { vai(m); }, m._durata || DURATA_OK);
  }

  // i bottoni e il tempo di un messaggio, che sia del programma (scritto da base.html) o di uno script
  function prepara(m, livello, azione) {
    if (m.hasAttribute('data-pronto')) { return m; }
    m.setAttribute('data-pronto', '');
    m.setAttribute('data-livello', livello);
    m.classList.add('v-messaggio');
    if (livello === 'errore') { m.classList.add('errore', 'v-messaggio-errore'); }
    if (livello === 'avviso') { m.classList.add('avviso-giallo', 'v-messaggio-giallo'); }
    m._durata = durata(m, azione);
    var bottoni = document.createElement('span');
    bottoni.className = 'v-messaggio-bottoni';
    if (azione && azione.etichetta) {
      var b = bottone('v-messaggio-azione', azione.etichetta);
      b.addEventListener('click', function () { chiudi(m); if (azione.fai) { azione.fai(); } });
      bottoni.appendChild(b);
      m.setAttribute('data-azione', '');
    }
    var x = bottone('v-messaggio-chiudi', '', 'Chiudi il messaggio');
    x.appendChild(iconaChiudi());
    x.addEventListener('click', function () { chiudi(m); });
    bottoni.appendChild(x);
    m.appendChild(bottoni);
    if (livello === 'ok') {
      aspetta(m);
      var fermo = function () { clearTimeout(m._timer); };
      var riparti = function () { if (!m.matches(':hover') && !m.contains(document.activeElement)) { aspetta(m); } };
      m.addEventListener('mouseenter', fermo);
      m.addEventListener('focusin', fermo);
      m.addEventListener('mouseleave', function () { setTimeout(riparti, 0); });
      m.addEventListener('focusout', function () { setTimeout(riparti, 0); });
    }
    return m;
  }

  function avvisa(righe, livello, azione) {
    righe = [].concat(righe || []).filter(function (r) { return !!r; });
    if (!righe.length) { return null; }
    livello = livello === 'errore' || livello === 'avviso' ? livello : 'ok';
    var z = laZona(true);
    if (!z) { return null; }
    var posto = azione && azione.posto ? String(azione.posto) : '';
    if (livello === 'ok') {          // un «ok» nuovo prende il posto dell'«ok» di prima mandato da uno script
      visibili().forEach(function (v) { if (v.hasAttribute('data-dallo-script') && v.getAttribute('data-livello') === 'ok') { vai(v); } });
    }
    var m = document.createElement('div');
    m.className = 'avviso';
    m.setAttribute('data-dallo-script', '');
    if (posto) { m.setAttribute('data-posto', posto); }
    // gli errori si annunciano subito, gli altri quando il lettore di schermo ha finito (la zona è role="status")
    if (livello === 'errore') { m.setAttribute('role', 'alert'); }
    righe.slice(0, 6).forEach(function (r, i) {
      if (i) { m.appendChild(document.createElement('br')); }
      m.appendChild(document.createTextNode(String(r)));
    });
    // lo stesso messaggio già sullo schermo (o uno con lo stesso posto) se ne va: il nuovo prende il suo posto, in fondo
    var testo = testoDi(m), fuoco = false;
    visibili().forEach(function (v) {
      if ((posto && v.getAttribute('data-posto') === posto) ||
          (v.getAttribute('data-livello') === livello && testoDi(v) === testo)) {
        fuoco = fuoco || v.contains(document.activeElement);
        clearTimeout(v._timer);
        if (v.parentNode) { v.parentNode.removeChild(v); }
      }
    });
    prepara(m, livello, azione);
    z.appendChild(m);
    if (fuoco) { m.querySelector('.v-messaggio-chiudi').focus(); }
    // più di 4 sullo schermo: escono i più vecchi fra gli «ok» (mai quello appena arrivato); gli errori e gli avvisi
    // gialli restano finché si chiudono
    var sopra = visibili().filter(function (v) { return v !== m && v.getAttribute('data-livello') === 'ok'; });
    var troppi = visibili().length - SULLO_SCHERMO;
    for (var i = 0; i < sopra.length && troppi > 0; i++, troppi--) { vai(sopra[i]); }
    misura();
    return m;
  }

  window.avvisa = avvisa;

  // i messaggi del programma (base.html): la × e il tempo, e la zona vuota, nelle pagine con la cornice (le pagine senza
  // menu tengono i loro messaggi in cima, fermi, come prima). Più errori (o più avvisi gialli) arrivati insieme diventano
  // un messaggio solo, una riga ciascuno: dopo un salvataggio con tre cose da correggere, tre riquadri in basso coprivano
  // proprio i campi da correggere
  function livelloDi(m) {
    return m.getAttribute('data-livello') ||
           (m.classList.contains('errore') ? 'errore' : m.classList.contains('avviso-giallo') ? 'avviso' : 'ok');
  }
  function preparaLaZona() {
    if (!document.querySelector('.v-cornice')) { return; }
    var z = laZona(true);
    if (!z) { return; }
    osserva(z);
    var primo = {};
    Array.prototype.forEach.call(z.querySelectorAll(':scope > .avviso:not([data-pronto])'), function (m) {
      var l = livelloDi(m);
      if (l === 'ok') { return; }
      if (!primo[l]) { primo[l] = m; return; }
      primo[l].appendChild(document.createElement('br'));
      while (m.firstChild) { primo[l].appendChild(m.firstChild); }
      m.parentNode.removeChild(m);
    });
    Array.prototype.forEach.call(z.querySelectorAll(':scope > .avviso'), function (m) { prepara(m, livelloDi(m), null); });
    misura();
  }

  /* ================================================================ la campanella */
  var RIPRESENTA = 2 * 60 * 60 * 1000;   // un avviso visto torna nuovo dopo 2 ore; per lui il pannello si apre da solo al più ogni 2 ore
  var DA_SOLO = 15000;                    // aperto da solo, si richiude dopo 15 secondi
  var DOPO_IL_MOUSE = 6000;               // ... e uscito il mouse dopo 6, come le notifiche di prima
  var AL_PIU = 4;                         // aperto da solo, al più 4 avvisi nuovi, come le notifiche di prima
  var OGNI = 5 * 60 * 1000;               // gli avvisi si richiedono ogni 5 minuti
  var RIGUARDA = 500;                     // con una tendina aperta si riguarda ogni mezzo secondo

  // quello che si apre per lavorarci e che il pannello coprirebbe (sta sotto la barra in alto): le tendine dei comandi
  // della pagina (aperte con il clic, passandoci sopra o con il fuoco: conta se si vedono) e i suggerimenti dei campi.
  // La tendina Aiuto del menu e i risultati della ricerca rapida stanno sopra il pannello: non contano
  var IN_USO = '.gruppo-comandi .tendina, .suggerimenti';
  function inUso() {
    return Array.prototype.some.call(document.querySelectorAll(IN_USO), function (t) {
      var r = t.getClientRects();
      return r.length > 0 && r[0].width > 0 && r[0].height > 0;
    });
  }

  function leggi(chiave, vuoto) {
    try { var v = sessionStorage.getItem(chiave); return v ? JSON.parse(v) : vuoto; } catch (e) { return vuoto; }
  }
  function scrivi(chiave, valore) {
    try { sessionStorage.setItem(chiave, JSON.stringify(valore)); } catch (e) { /* senza memoria del browser: pazienza */ }
  }

  function campanella() {
    var box = document.querySelector('[data-cornice="campanella"]');
    var tasto = document.getElementById('campanella');
    var pannello = document.getElementById('notifiche');
    if (!box || !tasto || !pannello || !pannello.getAttribute('data-indirizzo')) { return; }
    if (box.hidden || document.body.classList.contains('pagina-live')) { return; }      // il riepilogo live
    var elenco = pannello.querySelector('.v-avvisi-elenco');
    var vuoto = pannello.querySelector('.v-avvisi-vuoto');
    var numero = tasto.querySelector('.v-campanella-numero');
    var annuncio = document.getElementById('notifiche-annuncio');
    var avvisi = [];            // quelli non chiusi: prima i rossi
    var righe = {};             // chiave → <li>
    var soloNuovi = null;       // aperto da solo: le chiavi degli avvisi nuovi che si vedono (gli altri nascosti)
    var daSolo = false, timer = null, chiesti = false;
    var rimando = null;         // l'apertura da sola che aspetta che si chiuda una tendina (inUso)
    var guardia = null;         // aperto da solo: guarda se si apre una tendina sotto di lui

    // in alto nel pannello, accanto al titolo, la × per chiuderlo (come nella tavola Avvisi); in fondo, aperto da solo,
    // «Tutti gli avvisi (N)». Li fa lo script, come tutto il contenuto del pannello
    var titolo = pannello.querySelector('.v-avvisi-titolo');
    var testa = document.createElement('div');
    testa.className = 'v-avvisi-testa';
    if (titolo) { pannello.insertBefore(testa, titolo); testa.appendChild(titolo); } else { pannello.insertBefore(testa, pannello.firstChild); }
    var chiudiTutto = bottone('v-avvisi-chiudi', '', 'Chiudi gli avvisi');
    chiudiTutto.appendChild(iconaChiudi());
    chiudiTutto.addEventListener('click', function () { chiudi(true); });
    testa.appendChild(chiudiTutto);
    var tuttiGli = bottone('v-avvisi-tutti', '');
    tuttiGli.hidden = true;
    tuttiGli.addEventListener('click', function () { apri(false); });
    pannello.appendChild(tuttiGli);
    tasto.title = tasto.getAttribute('aria-label') || '';

    var rosso = function (n) { return n.livello === 'errore'; };
    function chiuse() { var c = leggi('notifiche-chiuse', []); return Array.isArray(c) ? c : []; }
    function segnaChiusa(chiave) {
      var c = chiuse();
      if (c.indexOf(chiave) < 0) { c.push(chiave); }
      scrivi('notifiche-chiuse', c.slice(-200));
    }
    function viste() { var v = leggi('notifiche-viste', {}); return v && typeof v === 'object' ? v : {}; }
    function vistaDaPoco(chiave) {
      var v = viste();
      return !!(v[chiave] && (Date.now() - v[chiave]) < RIPRESENTA);
    }
    function maiVista(chiave) { return !viste()[chiave]; }
    function segnaViste(lista) {
      var v = viste();
      var adesso = Date.now();
      Object.keys(v).forEach(function (k) { if (adesso - v[k] > 12 * RIPRESENTA) { delete v[k]; } });
      lista.forEach(function (n) { v[n.chiave] = adesso; });
      scrivi('notifiche-viste', v);
    }
    // gli avvisi che si vedono nel pannello aperto (da solo: solo i nuovi)
    function siVedono() {
      return soloNuovi ? avvisi.filter(function (n) { return soloNuovi.indexOf(n.chiave) >= 0; }) : avvisi;
    }

    function nome(tutti, rossi) {
      if (!tutti) { return 'Avvisi: nessuno'; }
      if (!rossi) { return 'Avvisi: ' + tutti; }
      if (rossi === tutti) { return tutti === 1 ? 'Avvisi: 1, urgente' : 'Avvisi: ' + tutti + ', tutti urgenti'; }
      return 'Avvisi: ' + tutti + ', di cui ' + rossi + (rossi === 1 ? ' urgente' : ' urgenti');
    }

    function riga(n) {
      var li = document.createElement('li');
      li.className = 'v-avviso' + (rosso(n) ? ' v-avviso-rosso' : '');
      li.setAttribute('data-livello', rosso(n) ? 'errore' : 'normale');
      var titolo = document.createElement('b');
      titolo.className = 'v-avviso-titolo';
      titolo.textContent = n.titolo || '';
      li.appendChild(titolo);
      var testo = document.createElement('a');
      testo.className = 'v-avviso-testo';
      testo.href = n.link || '#';
      testo.textContent = n.testo || '';
      li.appendChild(testo);
      if (n.azioni && n.azioni.length) {
        var azioni = document.createElement('div');
        azioni.className = 'v-avviso-azioni';
        n.azioni.forEach(function (x) {
          var b = bottone('v-bottone v-bottone-piccolo', x.etichetta);
          b.addEventListener('click', function () { fai(n, x, b); });
          azioni.appendChild(b);
        });
        li.appendChild(azioni);
      }
      var c = bottone('v-avviso-chiudi', '', 'Chiudi l\'avviso «' + (n.titolo || '') + '»');
      c.appendChild(iconaChiudi());
      c.addEventListener('click', function () { togli(n.chiave); });
      li.appendChild(c);
      return li;
    }

    function disegna() {
      var nuove = {};
      avvisi.forEach(function (n, i) {
        var li = righe[n.chiave] || riga(n);
        nuove[n.chiave] = li;
        li.hidden = !!soloNuovi && soloNuovi.indexOf(n.chiave) < 0;
        if (elenco.children[i] !== li) { elenco.insertBefore(li, elenco.children[i] || null); }
      });
      Object.keys(righe).forEach(function (k) {
        if (!nuove[k] && righe[k].parentNode) { righe[k].parentNode.removeChild(righe[k]); }
      });
      righe = nuove;
      var rossi = avvisi.filter(rosso).length;
      vuoto.hidden = !chiesti || avvisi.length > 0;
      numero.hidden = !avvisi.length;
      numero.textContent = avvisi.length > 99 ? '99+' : String(avvisi.length);
      numero.classList.toggle('v-campanella-rosso', rossi > 0);
      tasto.setAttribute('aria-label', nome(avvisi.length, rossi));
      tasto.title = nome(avvisi.length, rossi);
      tuttiGli.hidden = !soloNuovi || siVedono().length >= avvisi.length;
      tuttiGli.textContent = 'Tutti gli avvisi (' + avvisi.length + ')';
      if (soloNuovi) { pannello.setAttribute('data-solo-nuovi', ''); } else { pannello.removeAttribute('data-solo-nuovi'); }
    }

    // un avviso tolto (×, Fatto, Domani): resta chiuso finché la scheda è aperta; se il fuoco era su di lui, va
    // all'avviso dopo (quello prima se era l'ultimo), o al pannello
    function togli(chiave) {
      segnaChiusa(chiave);
      var li = righe[chiave];
      var dentro = !!(li && li.contains(document.activeElement));
      var vicini = li ? [li.nextElementSibling, li.previousElementSibling] : [];
      avvisi = avvisi.filter(function (n) { return n.chiave !== chiave; });
      disegna();
      if (dentro && aperto()) {
        var dopo = vicini.filter(function (v) { return v && !v.hidden && v.parentNode; })[0];
        var f = dopo && dopo.querySelector('a, button');
        if (f) { f.focus(); } else { pannello.focus(); }
      }
    }

    // «Fatto» e «Domani»: aria-disabled e non disabled mentre la richiesta parte (un bottone spento perde il fuoco, che
    // il browser porta sul body: chi usa la tastiera non sapeva più dov'era); un secondo clic intanto non conta
    function fai(n, x, b) {
      if (b.getAttribute('aria-disabled') === 'true') { return; }
      b.setAttribute('aria-disabled', 'true');
      var male = function (motivo) {
        b.removeAttribute('aria-disabled');
        avvisa('Avviso non aggiornato: ' + motivo, 'errore');
      };
      fetch(x.url, { method: 'POST', headers: { 'X-Richiesta': 'notifica' } })
        .then(function (r) {
          if (r.ok) { togli(n.chiave); return; }          // il fuoco è ancora sul bottone: va all'avviso dopo
          return r.json().catch(function () { return {}; }).then(function (d) {
            male((d && d.errore) || 'il programma non l\'ha salvato. Riprovare.');
          });
        }, function () { male('il programma non risponde. Riprovare.'); });
    }

    function aperto() { return !pannello.hidden; }

    // soloPerVedere: aperto da solo, con i nuovi (al più AL_PIU, prima i rossi); altrimenti con un clic, tutto l'elenco
    function apri(soloPerVedere, nuovi) {
      clearTimeout(timer);
      clearTimeout(rimando);
      clearInterval(guardia);
      daSolo = !!soloPerVedere;
      soloNuovi = daSolo ? (nuovi || avvisi).slice(0, AL_PIU).map(function (n) { return n.chiave; }) : null;
      disegna();
      pannello.hidden = false;
      tasto.setAttribute('aria-expanded', 'true');
      segnaViste(siVedono());
      if (daSolo) {
        pannello.setAttribute('data-da-solo', '');
        scrivi('campanella-da-sola', Date.now());
        timer = setTimeout(function () { chiudi(false); }, DA_SOLO);
        // se intanto si apre una tendina della pagina (anche passandoci sopra) il pannello lascia il posto: coprirebbe
        // le sue voci, e il clic su una voce finirebbe sull'avviso
        guardia = setInterval(function () { if (daSolo && inUso()) { chiudi(false); } }, RIGUARDA / 2);
      } else {
        pannello.removeAttribute('data-da-solo');
        pannello.focus();
      }
    }

    function chiudi(rimettiFuoco) {
      clearTimeout(timer);
      clearInterval(guardia);
      if (!aperto()) { return; }
      var dentro = pannello.contains(document.activeElement);
      pannello.hidden = true;
      pannello.removeAttribute('data-da-solo');
      daSolo = false;
      soloNuovi = null;
      disegna();
      tasto.setAttribute('aria-expanded', 'false');
      if (rimettiFuoco || dentro) { tasto.focus(); }
    }

    // aperto da solo, chi ci entra (con il mouse o con il tasto Tab) lo tiene aperto
    function tieni() {
      if (!daSolo) { return; }
      clearTimeout(timer);
    }
    function lascia() {
      if (!daSolo) { return; }
      clearTimeout(timer);
      timer = setTimeout(function () { chiudi(false); }, DOPO_IL_MOUSE);
    }

    // un clic sulla campanella con il pannello aperto lo chiude, anche quando si è aperto da solo (prima serviva un
    // secondo clic: il primo lo faceva diventare «aperto con il clic»)
    tasto.addEventListener('click', function () {
      if (aperto()) { chiudi(true); } else { apri(false); }
    });
    pannello.addEventListener('mouseenter', tieni);
    pannello.addEventListener('mouseleave', lascia);
    pannello.addEventListener('focusin', function () {
      if (daSolo) { daSolo = false; pannello.removeAttribute('data-da-solo'); clearTimeout(timer); clearInterval(guardia); }
    });
    // il tasto Tab che esce dalla campanella la chiude
    box.addEventListener('focusout', function (e) {
      if (aperto() && e.relatedTarget && !box.contains(e.relatedTarget)) { chiudi(false); }
    });
    // Esc: prima della pagina (la scheda di Dove si fa resta aperta), mai con una domanda aperta (Esc è suo: vale no)
    window.addEventListener('keydown', function (e) {
      if (e.key !== 'Escape' || !aperto() || document.querySelector('dialog[open]')) { return; }
      e.preventDefault();
      chiudi(pannello.contains(document.activeElement) || document.activeElement === tasto);
    }, true);
    // un clic fuori la chiude (e il clic va dove è andato)
    document.addEventListener('pointerdown', function (e) {
      if (aperto() && !box.contains(e.target)) { chiudi(false); }
    }, true);

    function annuncia(quanti) {
      if (!annuncio) { return; }
      annuncio.textContent = '';
      setTimeout(function () {
        annuncio.textContent = (quanti === 1 ? '1 avviso nuovo' : quanti + ' avvisi nuovi') + ' nella campanella, in alto a destra.';
      }, 100);
    }

    function chiedi() {
      fetch(pannello.getAttribute('data-indirizzo'))
        .then(function (r) { return r.ok ? r.json() : []; })
        .then(function (lista) {
          if (!Array.isArray(lista)) { return; }
          var c = chiuse();
          var tutti = lista.filter(function (n) { return n && n.chiave && c.indexOf(n.chiave) < 0; });
          avvisi = tutti.filter(rosso).concat(tutti.filter(function (n) { return !rosso(n); }));
          chiesti = true;
          disegna();
          if (aperto()) { segnaViste(siVedono()); return; }
          apriSeNuovi();
        })
        .catch(function () { /* il programma non risponde: si riprova fra 5 minuti */ });
    }

    // i nuovi: non visti nelle ultime 2 ore. Un avviso mai visto in questa scheda apre il pannello subito; quelli visti
    // più di 2 ore fa al più una volta ogni 2 ore. Con una tendina della pagina aperta (inUso) si aspetta che si chiuda
    function apriSeNuovi() {
      clearTimeout(rimando);
      if (aperto()) { return; }
      var nuovi = avvisi.filter(function (n) { return !vistaDaPoco(n.chiave); });
      var ultima = leggi('campanella-da-sola', 0);
      if (ultima && Date.now() - ultima < RIPRESENTA) {
        nuovi = nuovi.filter(function (n) { return maiVista(n.chiave); });
      }
      if (!nuovi.length) { return; }
      if (inUso()) { rimando = setTimeout(apriSeNuovi, RIGUARDA); return; }
      apri(true, nuovi);
      annuncia(nuovi.length);
    }
    setTimeout(chiedi, 800);
    setInterval(chiedi, OGNI);
  }

  function pronta() {
    preparaLaZona();
    campanella();
  }
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', pronta);
  } else {
    pronta();
  }
})();
