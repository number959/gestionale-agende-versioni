// Cruscotto online: la pagina. Legge i pacchetti dei numeri (dati/), li controlla con le stesse regole del programma
// (controlla_pacchetto in cruscotto_online.py: le prove confrontano i due controlli sui vettori di
// strumenti/cruscotto_vettori.json) e li disegna. Ogni elemento nasce da el(): solo createElement, setAttribute con
// nomi scritti qui e testo con textContent, mai HTML preso dai dati.
(function () {
  'use strict';

  // ------------------------------------------------------------------ lo stile, subito (lo script e' nella testa)
  const STILI = ['clinica', 'notturno', 'carta', 'contrasto'];
  const CHIAVE_STILE = 'cruscotto-stile';
  function stileSalvato() {
    try {
      const s = localStorage.getItem(CHIAVE_STILE);
      return STILI.includes(s) ? s : 'clinica';
    } catch (e) {           // senza localStorage (navigazione privata, dati bloccati): lo stile di sempre
      return 'clinica';
    }
  }
  document.documentElement.setAttribute('data-stile', stileSalvato());

  // ------------------------------------------------------------------ lo schema fisso, come in cruscotto_online.py
  const STATI = ['fatti', 'non_presentati', 'disdetti', 'da_segnare', 'da_fare'];
  const PERIODI = ['settimana', 'settimana_scorsa', 'mese', 'mese_scorso'];
  const METODI = ['contanti', 'pos', 'bonifico', 'assegno', 'altro'];
  const POSSONO_MANCARE = ['settimana', 'mese'];
  const tutti = (chiavi, valore) => Object.fromEntries(chiavi.map(k => [k, valore]));
  const NUMERI = tutti(['totale'].concat(STATI), 'numero');
  const INCASSO = {numero: 'numero', cent: 'numero'};
  const OCCUPAZIONE = tutti(['minuti_turno', 'minuti_occupati', 'mezze', 'libere'], 'numero');
  const SCHEMA_OGGI = {formato: 'visto', tipo: 'visto', creato: 'creato', strutture: [{
    nome: 'struttura', giorno: 'data', appuntamenti: NUMERI,
    da_confermare: {giorno: 'data o null', numero: 'numero'},
    mezze_prossime: {totale: 'numero', libere: 'numero'}}]};
  function schemaStorico(incassi) {
    const giorno = {data: 'data', appuntamenti: NUMERI};
    const periodo = Object.assign({da: 'data', a: 'data', appuntamenti: NUMERI}, OCCUPAZIONE, {
      stanze: [Object.assign({nome: 'stanza', appuntamenti: NUMERI}, OCCUPAZIONE)], interventi: NUMERI});
    if (incassi) {
      giorno.incassi = INCASSO;
      periodo.incassi_metodo = tutti(METODI, INCASSO);
    }
    return {formato: 'visto', tipo: 'visto', pubblico: 'visto', creato: 'creato', strutture: [{
      nome: 'struttura', giorni: [giorno], periodi: tutti(PERIODI, periodo)}]};
  }
  const SCHEMA_STORICO = {direzione: schemaStorico(true), reparto: schemaStorico(false)};

  // le chiavi si guardano solo come proprie: «k in oggetto» direbbe di si' anche a constructor, __proto__, toString
  const ha = (o, k) => Object.prototype.hasOwnProperty.call(o, k);
  const gruppo = v => v !== null && typeof v === 'object' && !Array.isArray(v);
  const prendi = (o, k) => (gruppo(o) && ha(o, k) ? o[k] : undefined);
  const spazi = k => k.split('_').join(' ');
  const dove = (prima, pezzo) => (prima ? prima + ', ' + pezzo : pezzo);
  function chiavi(schema, insieme) {
    const s = Array.isArray(schema) ? schema[0] : schema;
    if (gruppo(s)) Object.keys(s).forEach(k => { insieme.add(k); chiavi(s[k], insieme); });
    return insieme;
  }
  // le chiavi della lista chiusa: nei messaggi si scrivono con gli spazi, anche dove non sono permesse
  const CHIAVI = [SCHEMA_OGGI, SCHEMA_STORICO.direzione, SCHEMA_STORICO.reparto].reduce((s, x) => chiavi(x, s), new Set());

  // il numero del giorno (dal 1/1/1970) di un testo AAAA-MM-GG scritto proprio cosi' e vero, se no null
  function giornoVero(t) {
    if (typeof t !== 'string' || !/^[0-9]{4}-[0-9]{2}-[0-9]{2}$/.test(t)) return null;
    const a = Number(t.slice(0, 4)), m = Number(t.slice(5, 7)), g = Number(t.slice(8, 10));
    const d = new Date(0);
    d.setUTCFullYear(a, m - 1, g);          // non Date.UTC: agli anni da 0 a 99 aggiungerebbe 1900
    const vero = a >= 1 && d.getUTCFullYear() === a && d.getUTCMonth() === m - 1 && d.getUTCDate() === g;
    return vero ? d.getTime() / 864e5 : null;
  }

  // che cosa va bene in ogni foglia dello schema, e come si dice quando non va
  const FOGLIE = {
    visto: [() => true, ''],
    // true non e' un numero; i numeri arrivano fino al piu' grande che JavaScript tiene esatto
    numero: [v => typeof v === 'number' && Number.isSafeInteger(v) && v >= 0,
      'deve essere un numero intero da 0 a ' + Number.MAX_SAFE_INTEGER],
    data: [v => giornoVero(v) !== null, 'deve essere una data vera, come 2026-12-11'],
    'data o null': [v => v === null || giornoVero(v) !== null, 'deve essere una data vera, come 2026-12-11, o null'],
    creato: [v => typeof v === 'string' && /^[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}$/.test(v)
      && giornoVero(v.slice(0, 10)) !== null && Number(v.slice(11, 13)) < 24 && Number(v.slice(14, 16)) < 60,
    'deve essere giorno e ora, come 2026-12-11T10:30'],
    // i caratteri si contano come Python, uno per punto di codice: un'emoji e' uno, non due
    struttura: [v => typeof v === 'string' && [...v].length >= 1 && [...v].length <= 80 && !/[\x00-\x1f\x7f-\x9f]/.test(v),
      'deve avere da 1 a 80 caratteri, senza caratteri di controllo'],
    stanza: [v => typeof v === 'string' && /^Stanza [0-9]{1,3}$/.test(v), 'deve essere «Stanza» e un numero, come «Stanza 1»'],
  };

  // ------------------------------------------------------------------ il controllo
  // Gli errori del pacchetto, come controlla_pacchetto: prima la forma, poi (solo con la forma giusta) le regole dei
  // numeri. Qualunque cosa arrivi non si ferma con un'eccezione: da' una lista di errori, vuota se il pacchetto e' buono.
  function controlla(p) {
    if (!gruppo(p)) return ['Pacchetto: non è nel formato giusto'];
    if (prendi(p, 'formato') !== 1) return ['Pacchetto: «formato» deve essere 1'];
    const tipo = prendi(p, 'tipo'), pubblico = prendi(p, 'pubblico');
    let schema;
    if (tipo === 'oggi') schema = SCHEMA_OGGI;
    else if (tipo !== 'storico') return ['Pacchetto: «tipo» deve essere «oggi» o «storico»'];
    else if (pubblico !== 'direzione' && pubblico !== 'reparto') {
      return ['Pacchetto: «pubblico» deve essere «direzione» o «reparto»'];
    } else schema = SCHEMA_STORICO[pubblico];
    const errori = [];
    forma(p, schema, '', errori);
    if (!errori.length) {
      ripetuti(p.strutture.map(st => st.nome)).forEach(n => errori.push(n + ': c\'è più di una struttura con questo nome'));
      p.strutture.forEach(st => (tipo === 'oggi' ? regoleOggi(st, errori) : regoleStorico(st, p.creato.slice(0, 10), errori)));
    }
    return errori;
  }

  function ripetuti(valori) {     // i valori che ci sono piu' di una volta, ognuno una volta sola
    const visti = new Set(), doppi = [];
    valori.forEach(v => {
      if (visti.has(v) && !doppi.includes(v)) doppi.push(v);
      visti.add(v);
    });
    return doppi;
  }

  function nomeDi(x, schema, ripiego) {   // come chiamare un elemento di un elenco: il suo nome o la sua data, se vanno
    const campo = ha(schema, 'nome') ? 'nome' : 'data';
    return FOGLIE[schema[campo]][0](prendi(x, campo)) ? x[campo] : ripiego;
  }

  function forma(v, schema, qui, errori) {    // chiavi in piu', chiavi che mancano, foglie sbagliate
    const luogo = qui || 'Pacchetto';
    Object.keys(v).forEach(k => {
      if (!ha(schema, k)) {
        const detta = CHIAVI.has(k) ? spazi(k) : [...k].slice(0, 40).join('');
        errori.push(luogo + ': «' + detta + '» non è fra i dati permessi');
      }
    });
    Object.keys(schema).forEach(k => {
      const sotto = schema[k], chiave = spazi(k);
      if (!ha(v, k)) {
        if (!POSSONO_MANCARE.includes(k)) errori.push(luogo + ': manca «' + chiave + '»');
      } else if (typeof sotto === 'string') {
        if (!FOGLIE[sotto][0](v[k])) errori.push(luogo + ': «' + chiave + '» ' + FOGLIE[sotto][1]);
      } else if (Array.isArray(sotto) ? !Array.isArray(v[k]) : !gruppo(v[k])) {
        errori.push(luogo + ': «' + chiave + '» non è nel formato giusto');
      } else if (!Array.isArray(sotto)) {
        // gli appuntamenti sono il numero principale e i periodi si nominano da soli: non allungano il posto
        forma(v[k], sotto, k === 'appuntamenti' || k === 'periodi' ? qui : dove(qui, chiave), errori);
      } else {
        v[k].forEach((y, i) => elemento(y, sotto[0], dove(qui, nomeDi(y, sotto[0], chiave + ' n. ' + (i + 1))), errori));
      }
    });
  }

  function elemento(y, schema, qui, errori) {
    if (gruppo(y)) forma(y, schema, qui, errori);
    else errori.push(qui + ': non è nel formato giusto');
  }

  // le somme esatte (BigInt): sommando numeri fino a 2^53 - 1 un Number arrotonderebbe, Python no
  const somma = valori => valori.reduce((t, n) => t + BigInt(n), 0n);

  function cinque(n, qui, errori) {
    const fanno = somma(STATI.map(k => n[k]));
    if (fanno !== BigInt(n.totale)) errori.push(qui + ': i cinque stati fanno ' + fanno + ', il totale è ' + n.totale);
  }

  function sommaParti(tutto, parti, qui, chi, errori) {     // le stanze o i giorni sommano al periodo, stato per stato
    ['totale'].concat(STATI).forEach(k => {
      const fanno = somma(parti.map(x => x[k]));
      if (fanno !== BigInt(tutto[k])) {
        errori.push(qui + ': sommando ' + chi + ', «' + spazi(k) + '» fa ' + fanno + ' invece di ' + tutto[k]);
      }
    });
  }

  function regoleOggi(st, errori) {
    cinque(st.appuntamenti, st.nome, errori);
    if (st.da_confermare.giorno === null && st.da_confermare.numero) {
      errori.push(st.nome + ': da confermare senza un giorno, il numero deve essere 0');
    }
    const m = st.mezze_prossime;
    if (m.libere > m.totale) {
      errori.push(st.nome + ': nei prossimi giorni le mezze giornate senza medico sono ' + m.libere
        + ', più di tutte (' + m.totale + ')');
    }
  }

  function regoleStorico(st, oggi, errori) {    // oggi: il giorno di «creato»; le date AAAA-MM-GG si confrontano come testo
    if (st.giorni.length > 61) {
      errori.push(st.nome + ': i giorni sono ' + st.giorni.length
        + ', più dei 61 che lo storico può avere (dal primo del mese scorso a ieri)');
    }
    st.giorni.forEach(g => {
      cinque(g.appuntamenti, dove(st.nome, g.data), errori);
      if (g.data >= oggi) {
        errori.push(dove(st.nome, g.data) + ': nello storico ci sono solo i giorni fino a ieri (il pacchetto è del '
          + oggi + ')');
      }
    });
    ripetuti(st.giorni.map(g => g.data)).forEach(d => errori.push(dove(st.nome, d) + ': il giorno c\'è più di una volta'));
    Object.keys(st.periodi).forEach(chiave => {
      const x = st.periodi[chiave], qui = dove(st.nome, spazi(chiave));
      if (x.da > x.a) {          // un difetto, un messaggio: gli altri conti del periodo non avrebbero senso
        errori.push(qui + ': comincia il ' + x.da + ', dopo la fine (il ' + x.a + ')');
        return;
      }
      ripetuti(x.stanze.map(r => r.nome)).forEach(n => errori.push(dove(qui, n) + ': c\'è più di una stanza con questo nome'));
      [[qui, x]].concat(x.stanze.map(r => [dove(qui, r.nome), r])).forEach(([q, d]) => {
        cinque(d.appuntamenti, q, errori);
        if (d.libere > d.mezze) {
          errori.push(q + ': le mezze giornate senza medico sono ' + d.libere + ', più di tutte (' + d.mezze + ')');
        }
        if (d.minuti_occupati > d.minuti_turno) {
          errori.push(q + ': i minuti occupati sono ' + d.minuti_occupati + ', più dei minuti di turno (' + d.minuti_turno + ')');
        }
      });
      cinque(x.interventi, dove(qui, 'interventi'), errori);
      sommaParti(x.appuntamenti, x.stanze.map(r => r.appuntamenti), qui, 'le stanze', errori);
      // ogni giorno fra da e a deve esserci
      const nelPeriodo = st.giorni.filter(g => x.da <= g.data && g.data <= x.a);
      if (new Set(nelPeriodo.map(g => g.data)).size < giornoVero(x.a) - giornoVero(x.da) + 1) {
        errori.push(qui + ': mancano dei giorni fra il ' + x.da + ' e il ' + x.a);
        return;
      }
      sommaParti(x.appuntamenti, nelPeriodo.map(g => g.appuntamenti), qui, 'i giorni', errori);
      if (ha(x, 'incassi_metodo')) {        // la Direzione: gli stessi pagamenti, per giorno e per modo di pagamento
        [['numero', 'i pagamenti'], ['cent', 'i centesimi incassati']].forEach(([k, chi]) => {
          const giorni = somma(nelPeriodo.map(g => g.incassi[k]));
          const metodi = somma(METODI.map(m => x.incassi_metodo[m][k]));
          if (giorni !== metodi) {
            errori.push(qui + ': ' + chi + ' sono ' + giorni + ' sommando i giorni e ' + metodi
              + ' sommando i modi di pagamento');
          }
        });
      }
    });
  }

  // ------------------------------------------------------------------ le somme del gruppo, oggi
  const ELEMENTO_OGGI = SCHEMA_OGGI.strutture[0];
  const nomeStruttura = (st, i) => nomeDi(st, ELEMENTO_OGGI, 'struttura n. ' + (i + 1));

  // gli errori di una sola struttura del pacchetto «oggi»: la sua forma e le sue regole (i nomi doppi sono del pacchetto)
  function erroriStruttura(st, i) {
    const errori = [];
    elemento(st, ELEMENTO_OGGI, nomeDi(st, ELEMENTO_OGGI, 'strutture n. ' + (i + 1)), errori);
    if (!errori.length) regoleOggi(st, errori);
    return errori;
  }

  // Le somme delle strutture del pacchetto «oggi»: quelle con errori restano fuori (escluse, con il motivo);
  // «da confermare» si somma solo se il giorno e' lo stesso per tutte, se no e' null.
  function sommaOggi(strutture) {
    const stati = tutti(['totale'].concat(STATI), 0), mezze = {totale: 0, libere: 0}, escluse = [], giorni = new Set();
    let confermare = 0;
    (Array.isArray(strutture) ? strutture : []).forEach((st, i) => {
      const errori = erroriStruttura(st, i);
      if (errori.length) {
        escluse.push({nome: nomeStruttura(st, i), motivo: errori.join('; ')});
        return;
      }
      Object.keys(stati).forEach(k => { stati[k] += st.appuntamenti[k]; });
      mezze.totale += st.mezze_prossime.totale;
      mezze.libere += st.mezze_prossime.libere;
      giorni.add(st.da_confermare.giorno);
      confermare += st.da_confermare.numero;
    });
    const daConfermare = giorni.size === 1 ? {giorno: [...giorni][0], numero: confermare} : null;
    return {stati: stati, mezze: mezze, da_confermare: daConfermare, escluse: escluse};
  }

  // ------------------------------------------------------------------ la lettura
  const PUBBLICO = new URLSearchParams(location.search).get('pubblico') === 'reparto' ? 'reparto' : 'direzione';

  // {pacchetto} se il programma ha risposto (un testo che non e' JSON da' un pacchetto undefined, che non passa il
  // controllo), {rete: true} se non ha risposto
  function leggi(nome) {
    return fetch('dati/' + nome, {cache: 'no-store'})
      .then(r => {
        if (!r.ok) throw new Error('risposta ' + r.status);
        return r.text();
      })
      .then(t => {
        try {
          return {pacchetto: JSON.parse(t)};
        } catch (e) {
          return {pacchetto: undefined};
        }
      }, () => ({rete: true}));
  }

  // Passo 1: oggi.json e lo storico del pubblico della pagina, dal programma (al passo 2 qui entrano le buste).
  // conStorico === false: solo oggi, e lo storico resta null.
  function carica(conStorico) {
    return Promise.all([leggi('oggi.json'), conStorico === false ? null : leggi('storico-' + PUBBLICO + '.json')])
      .then(([oggi, storico]) => ({oggi: oggi, storico: storico}));
  }

  window.CruscottoOnline = Object.freeze({controlla: controlla, somma: sommaOggi, carica: carica});

  // ------------------------------------------------------------------ il disegno
  // l'unico modo di creare un elemento: i nomi degli attributi sono scritti nel codice, il testo va con textContent
  function el(tag, attributi, figli) {
    const e = document.createElement(tag);
    Object.keys(attributi).forEach(k => e.setAttribute(k, attributi[k]));
    if (typeof figli === 'string') e.textContent = figli;
    else (figli || []).forEach(f => e.appendChild(typeof f === 'string' ? document.createTextNode(f) : f));
    return e;
  }

  // nell'ordine della pagina e della barra (fatti, da fare, da segnare, non presentati, disdetti): i colori vicini
  // sono provati per chi vede male i colori
  const ORDINE = [['fatti', 'fatti'], ['da_fare', 'da fare'], ['da_segnare', 'da segnare'],
    ['non_presentati', 'non presentati'], ['disdetti', 'disdetti']];
  const GIORNI = ['domenica', 'lunedì', 'martedì', 'mercoledì', 'giovedì', 'venerdì', 'sabato'];
  const ORA_ITALIANA = new Intl.DateTimeFormat('en-CA', {timeZone: 'Europe/Rome', year: 'numeric', month: '2-digit',
    day: '2-digit'});
  const oggiItaliano = () => ORA_ITALIANA.format(new Date());   // AAAA-MM-GG, anche su un dispositivo con un altro fuso

  function giornoDetto(t) {     // «venerdì 11/12» da «2026-12-11»: un giorno senza ora, letto in UTC
    const [a, m, g] = t.split('-').map(Number);
    return GIORNI[new Date(Date.UTC(a, m - 1, g)).getUTCDay()] + ' ' + g + '/' + m;
  }

  function testoConfermare(giorno, numero) {
    return giorno === null ? 'da confermare: nessun appuntamento nei prossimi giorni'
      : 'da confermare ' + giornoDetto(giorno) + ': ' + numero;
  }

  // la barra dei cinque stati: una parte per stato in proporzione (una a zero non c'e'); senza testo, i numeri sono
  // nell'elenco accanto
  function barra(n) {
    return el('div', {class: 'barra', 'aria-hidden': 'true'}, ORDINE.filter(([k]) => n[k] > 0).map(([k, detto]) => {
      const parte = el('span', {'data-parte': k, title: detto + ': ' + n[k]});
      parte.style.flexGrow = String(n[k]);        // dal codice (CSSOM): la CSP vieta solo l'attributo style
      return parte;
    }));
  }

  function numeri(n) {
    return [
      el('p', {class: 'appuntamenti', 'data-stato': 'totale'},
        [el('span', {class: 'numero'}, String(n.totale)), el('span', {class: 'etichetta'}, ' appuntamenti')]),
      barra(n),
      el('ul', {class: 'stati'}, ORDINE.map(([k, detto]) => el('li', {'data-stato': k}, [
        el('span', {class: 'campione', 'aria-hidden': 'true'}), el('span', {class: 'etichetta'}, detto), ' ',
        el('span', {class: 'numero'}, String(n[k]))]))),
    ];
  }

  function riquadro(r, ora) {
    if (r.errori.length) {
      return el('section', {class: 'riquadro non-valida'}, [el('h2', {}, r.nome),
        el('p', {class: 'avviso'}, 'dati non validi: non li mostro'), el('p', {class: 'motivo'}, r.errori.join('; '))]);
    }
    if (!r.diOggi) {
      return el('section', {class: 'riquadro senza-dati'}, [el('h2', {}, r.nome),
        el('p', {class: 'avviso'}, 'nessun dato di oggi')]);
    }
    const st = r.st;
    return el('section', {class: 'riquadro'}, [el('h2', {}, r.nome), el('p', {class: 'ora'}, ora)].concat(
      numeri(st.appuntamenti),
      [el('p', {class: 'da-confermare'}, testoConfermare(st.da_confermare.giorno, st.da_confermare.numero)),
        el('p', {class: 'mezze'}, 'mezze giornate senza medico, 8 giorni: ' + st.mezze_prossime.libere + ' su '
          + st.mezze_prossime.totale)]));
  }

  function fascia(righe, oggi) {
    const fuori = righe.filter(r => !r.diOggi)
      .map(r => r.nome + ': ' + (r.errori.length ? 'dati non validi' : 'nessun dato di oggi'));
    const titolo = 'Gruppo' + (fuori.length ? ' (senza ' + fuori.join(', ') + ')' : '') + ' · oggi ' + giornoDetto(oggi);
    const diOggi = righe.filter(r => r.diOggi).map(r => r.st);
    if (!diOggi.length) {
      return el('section', {class: 'fascia'}, [el('h2', {}, titolo), el('p', {class: 'nota'}, 'nessuna struttura da sommare')]);
    }
    const s = sommaOggi(diOggi);
    const parti = [el('h2', {}, titolo)].concat(numeri(s.stati),
      [el('p', {class: 'mezze'}, 'mezze giornate senza medico nei prossimi 8 giorni: ' + s.mezze.libere + ' su '
        + s.mezze.totale)]);
    if (s.da_confermare) {
      parti.push(el('p', {class: 'da-confermare'}, testoConfermare(s.da_confermare.giorno, s.da_confermare.numero)));
    }
    return el('section', {class: 'fascia'}, parti);
  }

  // un pacchetto «oggi» che si puo' mostrare: la busta senza errori (tutto tranne le strutture) e i nomi tutti diversi,
  // se no le strutture non si saprebbero distinguere. Gli errori di una struttura si mostrano nel suo riquadro.
  function pacchettoDaMostrare(p) {
    if (prendi(p, 'tipo') !== 'oggi' || !Array.isArray(prendi(p, 'strutture'))) return false;
    const nomi = p.strutture.map(st => prendi(st, 'nome')).filter(n => FOGLIE.struttura[0](n));
    // la copia con lo spread: Object.assign farebbe di una chiave «__proto__» il prototipo, e il controllo non la vedrebbe
    return controlla({...p, strutture: []}).length === 0 && !ripetuti(nomi).length;
  }

  const stato = {oggi: null, storico: null, rete: false, filtro: null};
  let vista, filtri, aggiornaBottone, nomiFiltri = null, inCorso = false;

  function disegnaFiltri(nomi) {    // [Tutte] e una per struttura; si rifanno solo se cambiano i nomi
    if (stato.filtro !== null && !nomi.includes(stato.filtro)) stato.filtro = null;
    if (nomiFiltri === null || nomi.length !== nomiFiltri.length || nomi.some((n, i) => n !== nomiFiltri[i])) {
      nomiFiltri = nomi;
      filtri.replaceChildren(...[null].concat(nomi).map(n => {
        const b = el('button', {type: 'button', 'aria-pressed': 'false'}, n === null ? 'Tutte' : n);
        b.addEventListener('click', () => {
          stato.filtro = n;
          disegna();
        });
        return b;
      }));
    }
    [...filtri.children].forEach((b, i) => b.setAttribute('aria-pressed', String((i === 0 ? null : nomi[i - 1]) === stato.filtro)));
  }

  function vistaOggi(p) {
    if (!pacchettoDaMostrare(p)) {
      disegnaFiltri([]);
      return [el('p', {class: 'avviso grave'}, 'dati non validi: non li mostro')];
    }
    const oggi = oggiItaliano();
    const ora = 'dati delle ' + Number(p.creato.slice(11, 13)) + ':' + p.creato.slice(14, 16);
    const righe = p.strutture.map((st, i) => {
      const errori = erroriStruttura(st, i);
      return {st: st, nome: nomeStruttura(st, i), errori: errori, diOggi: !errori.length && st.giorno === oggi};
    });
    disegnaFiltri(righe.map(r => r.nome));
    const scelte = righe.filter(r => stato.filtro === null || r.nome === stato.filtro);
    return (stato.filtro === null ? [fascia(righe, oggi)] : [])
      .concat([el('div', {class: 'riquadri'}, scelte.map(r => riquadro(r, ora)))]);
  }

  function disegna() {    // la vista si rifa' da capo: mai elementi aggiunti a quelli di prima
    const parti = [];
    if (stato.rete) parti.push(el('p', {class: 'avviso rete', role: 'status'}, 'non riesco a leggere i dati: riprovo tra poco'));
    if (stato.oggi) parti.push(...vistaOggi(stato.oggi.pacchetto));
    vista.replaceChildren(...parti);
  }

  // una lettura alla volta: se la precedente non e' finita, questa si salta
  function aggiorna(conStorico) {
    if (inCorso) return;
    inCorso = true;
    vista.setAttribute('aria-busy', 'true');
    aggiornaBottone.disabled = true;
    carica(conStorico).then(d => {
      stato.rete = Boolean(d.oggi.rete);
      if (!stato.rete) stato.oggi = d.oggi;           // con la rete giu' restano i numeri dell'ultima lettura
      if (d.storico && !d.storico.rete) stato.storico = d.storico;      // per i periodi (Compito 5)
      disegna();
    }).finally(() => {
      inCorso = false;
      aggiornaBottone.disabled = false;
      vista.setAttribute('aria-busy', 'false');
    });
  }

  function scegliStile(s) {
    document.documentElement.setAttribute('data-stile', s);
    document.querySelectorAll('#stili button').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.stile === s)));
  }

  function avvia() {
    vista = document.getElementById('vista');
    filtri = document.getElementById('filtri');
    aggiornaBottone = document.getElementById('aggiorna');
    document.getElementById('titolo').textContent = 'Cruscotto del gruppo · ' + (PUBBLICO === 'reparto' ? 'Reparto' : 'Direzione');
    scegliStile(document.documentElement.getAttribute('data-stile'));
    document.querySelectorAll('#stili button').forEach(b => b.addEventListener('click', () => {
      scegliStile(b.dataset.stile);
      try {
        localStorage.setItem(CHIAVE_STILE, b.dataset.stile);
      } catch (e) {               // senza localStorage lo stile vale finche' la pagina resta aperta
      }
    }));
    aggiornaBottone.addEventListener('click', () => aggiorna(true));
    aggiorna(true);
    setInterval(() => aggiorna(false), 120000);       // oggi ogni 2 minuti; lo storico all'apertura e con «Aggiorna»
  }

  document.addEventListener('DOMContentLoaded', avvia);
}());
