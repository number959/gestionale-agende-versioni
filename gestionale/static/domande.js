/* Le domande nella pagina (1.13, tappa 3 della base): «Eliminare…?», «Annullare il pagamento?», «Togliere…?».
   Al posto delle finestrelle del browser (confirm e alert), una sola finestra nella pagina: <dialog id="domanda">
   (templates/_domanda.html), nelle pagine con la cornice. Questo file sta nella testa di base.html, prima di ogni altro
   script: il suo controllo dei moduli è in ascolto su window, nella fase di cattura, e parte prima di tutti gli altri.

   - Un modulo, o il bottone che lo manda, con data-conferma="<testo>" non parte subito: il controllo ferma l'invio e
     fa la domanda con quel testo (lo stesso di prima). Il bottone del sì dice il verbo: data-conferma-si (sul bottone o
     sul modulo), altrimenti il testo del bottone premuto, se è corto e non è «Annulla». Il no è «No, torna indietro»
     (così non si confonde con i bottoni che si chiamano «Annulla»).
   - Con il sì il modulo parte come se si premesse di nuovo proprio quel bottone: requestSubmit(bottone). Con
     form.submit() il bottone si perderebbe, e «Elimina» di un appuntamento diventerebbe «Salva appuntamento». Parte con
     risposta=si, il segno che il programma vuole per cancellare o cambiare dati (comune.senza_risposta): lo mette solo
     questo controllo e solo per quell'invio (nei moduli della pagina non c'è), poi lo toglie. Il modulo appena
     confermato passa senza domanda: la domanda non torna all'infinito.
   - Con il no, o con Esc, non parte niente. Il fuoco va sul no quando la domanda si apre e torna al bottone dopo.
   - I moduli «solo guardare» (data-solo-guardare, dagli altri PC, accessi.py) non fanno domande: i loro bottoni sono
     spenti e gestionale.js ne ferma l'invio.
   - chiedi(testo, {si: 'Togli'}) fa la stessa domanda da uno script (le due di Turni) e rende una promessa: true con il
     sì, false con il no. Una domanda alla volta. Senza la finestra nella pagina la risposta è no: mai le finestrelle
     del browser (prove_domande.py vuole la finestra in ogni pagina che ha una domanda).
   - I messaggi in basso (anche l'errore della checklist della Sala, che prima era una finestrella del browser) sono di
     static/avvisi.js: avvisa(righe, livello, azione), la funzione unica, usata anche da Turni e Dove si fa.
   I testi arrivano dalla pagina e si scrivono sempre con textContent, mai come HTML. */
(function () {
  'use strict';

  // il sì in rosso quando cancella o rimette una copia (come i bottoni «Elimina» delle tavole); gli altri nel colore
  // del bottone principale («Annulla il pagamento», «Sposta», «Importa»…)
  var PERICOLO = /^(Elimina|Togli|Cancella|Disdici|Ripristina)/;
  var aperta = null;                 // la domanda aperta: { risolvi, prima }

  function finestra() { return document.getElementById('domanda'); }

  function verbo(bottone, modulo) {
    var v = (bottone && bottone.getAttribute('data-conferma-si')) || (modulo && modulo.getAttribute('data-conferma-si'));
    if (v) { return v; }
    var t = bottone ? (bottone.textContent || '').replace(/\s+/g, ' ').trim() : '';
    return t && t.length <= 30 && !/^Annulla$/.test(t) && /[A-Za-zÀ-ú]/.test(t) ? t : 'Sì';
  }

  function chiudi(risposta) {
    var d = finestra();
    var a = aperta;
    if (!a) { return; }
    aperta = null;
    if (d && d.open) { d.close(); }
    if (a.prima && a.prima.focus && document.contains(a.prima)) { a.prima.focus(); }
    a.risolvi(risposta);
  }

  function prepara() {
    var d = finestra();
    if (!d || d.hasAttribute('data-pronta')) { return; }
    d.setAttribute('data-pronta', '');
    var si = d.querySelector('[data-risposta="si"]');
    var no = d.querySelector('[data-risposta="no"]');
    si.addEventListener('click', function () { chiudi(true); });
    no.addEventListener('click', function () { chiudi(false); });
    // Tab passa dall'uno all'altro: da solo il browser, dal secondo bottone, portava il fuoco fuori dalla domanda
    d.addEventListener('keydown', function (e) {
      if (e.key !== 'Tab') { return; }
      e.preventDefault();
      (document.activeElement === no ? si : no).focus();
    });
    // Esc: il browser manda «cancel» e chiuderebbe la finestra da solo; vale no
    d.addEventListener('cancel', function (e) { e.preventDefault(); chiudi(false); });
    d.addEventListener('close', function () { if (aperta) { chiudi(false); } });
  }

  function chiedi(testo, opzioni) {
    opzioni = opzioni || {};
    prepara();
    var d = finestra();
    if (!d || typeof d.showModal !== 'function' || aperta) { return Promise.resolve(false); }
    var si = d.querySelector('[data-risposta="si"]');
    var no = d.querySelector('[data-risposta="no"]');
    var parole = opzioni.si || 'Sì';
    d.querySelector('#domanda-testo').textContent = String(testo);
    si.textContent = parole;
    si.classList.toggle('v-domanda-pericolo', PERICOLO.test(parole));
    return new Promise(function (risolvi) {
      aperta = { risolvi: risolvi, prima: opzioni.dal || document.activeElement };
      try {
        d.showModal();
      } catch (e) {
        aperta = null;
        risolvi(false);
        return;
      }
      no.focus();
    });
  }

  /* ------------------------------------------ il controllo dei moduli con data-conferma */
  var confermato = null;             // il modulo appena confermato con il sì: il suo invio passa senza domanda

  window.addEventListener('submit', function (e) {
    var modulo = e.target;
    if (!modulo || modulo.tagName !== 'FORM') { return; }
    var bottone = e.submitter || null;
    var conferma = (bottone && bottone.getAttribute('data-conferma')) || modulo.getAttribute('data-conferma');
    if (!conferma) { return; }
    if (confermato === modulo) { return; }
    if (modulo.hasAttribute('data-solo-guardare')) { return; }      // non si salva: niente domanda (gestionale.js)
    e.preventDefault();
    e.stopImmediatePropagation();
    chiedi(conferma, { si: verbo(bottone, modulo), dal: bottone || document.activeElement }).then(function (si) {
      if (!si) { return; }
      var segno = document.createElement('input');
      segno.type = 'hidden';
      segno.name = 'risposta';
      segno.value = 'si';
      modulo.appendChild(segno);
      confermato = modulo;
      try {
        if (bottone && bottone.form === modulo) { modulo.requestSubmit(bottone); } else { modulo.requestSubmit(); }
      } finally {
        // i campi del modulo il browser li ha già presi (durante requestSubmit): il segno vale solo per questo invio
        confermato = null;
        if (segno.parentNode) { segno.parentNode.removeChild(segno); }
      }
    });
  }, true);

  window.chiedi = chiedi;
})();
