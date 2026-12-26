// Cruscotto online: la pagina. Legge i pacchetti dei numeri (dal programma, in dati/, o su GitHub Pages chiusi a chiave
// nelle buste di cruscotto_busta.py), li controlla con le stesse regole del programma (controlla_pacchetto in
// cruscotto_online.py: le prove confrontano i due controlli sui vettori di strumenti/cruscotto_vettori.json) e li
// disegna come nella pagina di prova approvata (docs/superpowers/specs/2026-12-25-cruscotto-crescita/prova.html). Ogni
// elemento nasce da crea(), e le icone da icona(): il testo dei dati resta testo, mai HTML, e non va in un attributo.
(function () {
  'use strict';

  // ------------------------------------------------------------------ l'aspetto, subito (lo script e' nella testa)
  // chiaro o scuro: quello scelto o, finche' non si sceglie, quello del dispositivo, anche se cambia a pagina aperta
  const SCURO = matchMedia('(prefers-color-scheme: dark)');
  let aspetto = null, bottoneAspetto = null;
  try {
    const a = localStorage.getItem('cruscotto-aspetto');
    if (a === 'chiaro' || a === 'scuro') aspetto = a;
  } catch (e) {             // senza localStorage (navigazione privata, dati bloccati): come il dispositivo
  }
  function mettiAspetto() {
    const scuro = aspetto === null ? SCURO.matches : aspetto === 'scuro';
    document.documentElement.dataset.aspetto = scuro ? 'scuro' : 'chiaro';
    if (bottoneAspetto) {       // dice quello che si puo' scegliere
      const nome = bottoneAspetto.lastChild || crea('span');      // sempre lo stesso: accanto() gli ha dato il posto
      nome.textContent = scuro ? 'Aspetto chiaro' : 'Aspetto scuro';
      bottoneAspetto.replaceChildren(icona(scuro ? 'sole' : 'luna'), nome);
    }
    // i colori cambiano tutti insieme: niente sfumature
    for (const a of document.getAnimations()) if (a.transitionProperty) a.finish();
  }
  mettiAspetto();
  SCURO.addEventListener('change', mettiAspetto);

  // ------------------------------------------------------------------ lo schema fisso, come in cruscotto_online.py
  const STATI = ['fatti', 'non_presentati', 'disdetti', 'da_segnare', 'da_fare'];
  const PERIODI = ['settimana', 'settimana_scorsa', 'mese', 'mese_scorso'];
  const METODI = ['contanti', 'pos', 'bonifico', 'assegno', 'altro'];
  const POSSONO_MANCARE = ['settimana', 'mese', 'prima', 'anno', 'incassato'];
  const MESI = 26, SETTIMANE = 13;        // quanti ne ha lo storico, al massimo
  const tutti = (chiavi, valore) => Object.fromEntries(chiavi.map(k => [k, valore]));
  const NUMERI = tutti(['totale'].concat(STATI), 'numero');
  const INCASSO = {numero: 'numero', cent: 'numero'};
  const OCCUPAZIONE = tutti(['minuti_turno', 'minuti_occupati', 'mezze', 'libere'], 'numero');
  const SCHEMA_OGGI = {formato: 'visto', tipo: 'visto', creato: 'creato', prossimo: 'ora o null', strutture: [{
    nome: 'struttura', fine_giornata: 'ora o null', giorno: 'data', appuntamenti: NUMERI,
    da_confermare: {giorno: 'data o null', numero: 'numero'},
    mezze_prossime: {totale: 'numero', libere: 'numero'}}]};
  function schemaStorico(incassi) {
    const giorno = {data: 'data', appuntamenti: NUMERI};
    const totali = {da: 'data', a: 'data', giorni_aperti: 'numero', appuntamenti: NUMERI, minuti_turno: 'numero',
      minuti_occupati: 'numero'};         // un mese o una settimana
    const confronto = Object.assign({}, totali, OCCUPAZIONE, {
      stanze: [Object.assign({nome: 'stanza', appuntamenti: NUMERI}, OCCUPAZIONE)], interventi: NUMERI});
    const periodo = Object.assign({}, confronto, {prima: confronto, anno: confronto});
    if (incassi) {
      giorno.incassi = totali.incassato = confronto.incassato = INCASSO;
      periodo.incassi_metodo = tutti(METODI, INCASSO);      // «incassato» no: e' una copia fatta prima
    }
    return {formato: 'visto', tipo: 'visto', pubblico: 'visto', creato: 'creato', prossimo: 'ora o null', strutture: [{
      nome: 'struttura', giorni: [giorno], periodi: tutti(PERIODI, periodo), mesi: [totali], settimane: [totali]}]};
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

  // un testo AAAA-MM-GGTHH:MM scritto proprio cosi', con un giorno e un'ora veri
  const oraVera = v => typeof v === 'string' && /^[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}$/.test(v)
    && giornoVero(v.slice(0, 10)) !== null && Number(v.slice(11, 13)) < 24 && Number(v.slice(14, 16)) < 60;

  // che cosa va bene in ogni foglia dello schema, e come si dice quando non va
  const FOGLIE = {
    visto: [() => true, ''],
    // true non e' un numero; i numeri arrivano fino al piu' grande che JavaScript tiene esatto
    // shortcut: 8.0 o 8e0 (e «formato» 1.0) dopo JSON.parse sono interi e qui passano, mentre Python li rifiuta; oggi i
    // pacchetti li scrive solo il programma, con interi: da rivedere quando li scriveranno altri programmi
    numero: [v => typeof v === 'number' && Number.isSafeInteger(v) && v >= 0,
      'deve essere un numero intero da 0 a ' + Number.MAX_SAFE_INTEGER],
    data: [v => giornoVero(v) !== null, 'deve essere una data vera, come 2026-12-11'],
    'data o null': [v => v === null || giornoVero(v) !== null, 'deve essere una data vera, come 2026-12-11, o null'],
    creato: [oraVera, 'deve essere giorno e ora, come 2026-12-11T10:30'],
    'ora o null': [v => v === null || oraVera(v), 'deve essere giorno e ora, come 2026-12-11T10:30, o null'],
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

  // come chiamare un elemento di un elenco: il suo nome, la sua data o, per un mese e una settimana, il giorno in cui
  // comincia, se vanno bene
  function nomeDi(x, schema, ripiego) {
    const campo = ['nome', 'data', 'da'].find(k => ha(schema, k));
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
  const sommaEsatta = valori => valori.reduce((t, n) => t + BigInt(n), 0n);

  function cinque(n, qui, errori) {
    const fanno = sommaEsatta(STATI.map(k => n[k]));
    if (fanno !== BigInt(n.totale)) errori.push(qui + ': i cinque stati fanno ' + fanno + ', il totale è ' + n.totale);
  }

  function sommaParti(tutto, parti, qui, chi, errori) {     // le stanze o i giorni sommano al periodo, stato per stato
    ['totale'].concat(STATI).forEach(k => {
      const fanno = sommaEsatta(parti.map(x => x[k]));
      if (fanno !== BigInt(tutto[k])) {
        errori.push(qui + ': sommando ' + chi + ', «' + spazi(k) + '» fa ' + fanno + ' invece di ' + tutto[k]);
      }
    });
  }

  // quello che vale per un periodo, un suo confronto e una stanza e, senza le mezze giornate (undefined > undefined e'
  // falso), per un mese e una settimana
  function conti(d, qui, errori) {
    cinque(d.appuntamenti, qui, errori);
    if (d.libere > d.mezze) {
      errori.push(qui + ': le mezze giornate senza medico sono ' + d.libere + ', più di tutte (' + d.mezze + ')');
    }
    if (d.minuti_occupati > d.minuti_turno) {
      errori.push(qui + ': i minuti occupati sono ' + d.minuti_occupati + ', più dei minuti di turno (' + d.minuti_turno
        + ')');
    }
  }

  const giorniFra = (da, a) => giornoVero(a) - giornoVero(da);

  function regoleDate(x, qui, errori) {     // falso se comincia dopo la fine: gli altri conti non avrebbero senso
    if (x.da > x.a) {
      errori.push(qui + ': comincia il ' + x.da + ', dopo la fine (il ' + x.a + ')');
      return false;
    }
    const giorni = giorniFra(x.da, x.a) + 1;
    if (x.giorni_aperti > giorni) {
      errori.push(qui + ': i giorni aperti sono ' + x.giorni_aperti + ', ma i giorni dal ' + x.da + ' al ' + x.a
        + ' sono ' + giorni);
    }
    return true;
  }

  function regolePeriodo(x, qui, errori) {      // un periodo o un suo confronto; falso come regoleDate
    if (!regoleDate(x, qui, errori)) return false;
    ripetuti(x.stanze.map(r => r.nome)).forEach(n => {
      errori.push(dove(qui, n) + ': c\'è più di una stanza con questo nome');
    });
    [[qui, x]].concat(x.stanze.map(r => [dove(qui, r.nome), r])).forEach(([q, d]) => conti(d, q, errori));
    cinque(x.interventi, dove(qui, 'interventi'), errori);
    sommaParti(x.appuntamenti, x.stanze.map(r => r.appuntamenti), qui, 'le stanze', errori);
    return true;
  }

  // i mesi uno dopo l'altro, ognuno fino alla sua fine; solo l'ultimo, quello in corso, fino a ieri
  function regoleMesi(st, oggi, errori) {
    if (st.mesi.length > MESI) {
      errori.push(st.nome + ': i mesi sono ' + st.mesi.length + ', più dei ' + MESI + ' che lo storico può avere');
    }
    const numero = data => Number(data.slice(0, 4)) * 12 + Number(data.slice(5, 7));
    st.mesi.forEach((x, i) => {
      const qui = dove(st.nome, 'mese dal ' + x.da);
      if (!regoleDate(x, qui, errori)) return;
      // e' l'ultimo giorno del mese se quello dopo, scritto nello stesso mese, non e' una data vera
      const fine = giornoVero(x.a.slice(0, 8) + String(Number(x.a.slice(8)) + 1).padStart(2, '0')) === null;
      const ultimo = i === st.mesi.length - 1;
      if (x.da.slice(0, 7) !== x.a.slice(0, 7)) {
        errori.push(qui + ': finisce in un altro mese, il ' + x.a);
      } else if (!(fine && x.a < oggi) && !(ultimo && giorniFra(x.a, oggi) === 1)) {
        errori.push(qui + ': finisce il ' + x.a + ', ma deve arrivare alla fine del mese o, se è quello in corso, a'
          + ' ieri (il pacchetto è del ' + oggi + ')');
      }
      if (i && numero(x.da) !== numero(st.mesi[i - 1].da) + 1) {
        errori.push(qui + ': non viene subito dopo il mese dal ' + st.mesi[i - 1].da);
      }
      conti(x, qui, errori);
    });
  }

  // le settimane una dopo l'altra, dal lunedi' alla domenica; solo l'ultima, quella in corso, fino a ieri
  function regoleSettimane(st, oggi, errori) {
    if (st.settimane.length > SETTIMANE) {
      errori.push(st.nome + ': le settimane sono ' + st.settimane.length + ', più delle ' + SETTIMANE
        + ' che lo storico può avere');
    }
    st.settimane.forEach((x, i) => {
      const qui = dove(st.nome, 'settimana dal ' + x.da);
      if (!regoleDate(x, qui, errori)) return;
      const giorni = giorniFra(x.da, x.a) + 1, ultima = i === st.settimane.length - 1;
      if ((giornoVero(x.da) + 3) % 7 !== 0) {           // il giorno 0, il 1/1/1970, era un giovedi'
        errori.push(qui + ': non comincia di lunedì');
      } else if (!(giorni === 7 && x.a < oggi) && !(ultima && giorni < 7 && giorniFra(x.a, oggi) === 1)) {
        errori.push(qui + ': finisce il ' + x.a + ', ma deve arrivare alla sua domenica o, se è quella in corso, a'
          + ' ieri (il pacchetto è del ' + oggi + ')');
      }
      if (i && giorniFra(st.settimane[i - 1].da, x.da) !== 7) {
        errori.push(qui + ': non viene subito dopo la settimana dal ' + st.settimane[i - 1].da);
      }
      conti(x, qui, errori);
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
      if (!regolePeriodo(x, qui, errori)) return;
      ['prima', 'anno'].filter(base => ha(x, base)).forEach(base => {
        const y = x[base], q = dove(qui, base);
        if (regolePeriodo(y, q, errori) && y.a >= x.da) {
          errori.push(q + ': finisce il ' + y.a + ', ma deve finire prima del periodo, che comincia il ' + x.da);
        }
      });
      // ogni giorno fra da e a deve esserci (dei confronti lo storico non ha i giorni)
      const nelPeriodo = st.giorni.filter(g => x.da <= g.data && g.data <= x.a);
      if (new Set(nelPeriodo.map(g => g.data)).size < giorniFra(x.da, x.a) + 1) {
        errori.push(qui + ': mancano dei giorni fra il ' + x.da + ' e il ' + x.a);
        return;
      }
      sommaParti(x.appuntamenti, nelPeriodo.map(g => g.appuntamenti), qui, 'i giorni', errori);
      if (ha(x, 'incassi_metodo')) {        // la Direzione: gli stessi pagamenti, per giorno e per modo di pagamento
        [['numero', 'i pagamenti'], ['cent', 'i centesimi incassati']].forEach(([k, chi]) => {
          const giorni = sommaEsatta(nelPeriodo.map(g => g.incassi[k]));
          const metodi = sommaEsatta(METODI.map(m => x.incassi_metodo[m][k]));
          if (giorni !== metodi) {
            errori.push(qui + ': ' + chi + ' sono ' + giorni + ' sommando i giorni e ' + metodi
              + ' sommando i modi di pagamento');
          }
        });
      }
    });
    regoleMesi(st, oggi, errori);
    regoleSettimane(st, oggi, errori);
  }

  // ------------------------------------------------------------------ le somme del gruppo
  // il pubblico e' chiuso: la Direzione solo con l'indirizzo nudo o con proprio «?pubblico=direzione», se no il Reparto;
  // su GitHub Pages, invece, lo dice solo il collegamento (leggiChiave): fino ad allora e' il Reparto
  let PUBBLICO = !location.hostname.endsWith('.github.io') && location.hash === ''
    && ['', '?pubblico=direzione'].includes(location.search) ? 'direzione' : 'reparto';
  const ELEMENTO_OGGI = SCHEMA_OGGI.strutture[0];
  // come si chiama una struttura nella pagina: con il suo nome o, se il suo non va, «struttura n. 2» (le stesse parole
  // nel titolo e nel motivo)
  const nomeStruttura = (st, i) => nomeDi(st, ELEMENTO_OGGI, 'struttura n. ' + (i + 1));

  // gli errori di una sola struttura: la sua forma e le sue regole (i nomi doppi sono del pacchetto). Senza giorno e'
  // una struttura del pacchetto «oggi»; con il giorno del pacchetto, una dello storico del pubblico della pagina
  function erroriStruttura(st, i, giorno) {
    const errori = [], storico = giorno !== undefined;
    elemento(st, storico ? SCHEMA_STORICO[PUBBLICO].strutture[0] : ELEMENTO_OGGI, nomeStruttura(st, i), errori);
    if (!errori.length) {
      if (storico) regoleStorico(st, giorno, errori);
      else regoleOggi(st, errori);
    }
    return errori;
  }

  // oggi in ora italiana, AAAA-MM-GG, anche su un dispositivo con un altro fuso: dai pezzi della data, non dal testo di
  // un formato, che cambia da un browser all'altro
  const ORA_ITALIANA = new Intl.DateTimeFormat('it-IT', {timeZone: 'Europe/Rome', year: 'numeric', month: '2-digit',
    day: '2-digit'});
  function oggiItaliano() {
    const pezzi = Object.fromEntries(ORA_ITALIANA.formatToParts(new Date()).map(x => [x.type, x.value]));
    return pezzi.year + '-' + pezzi.month + '-' + pezzi.day;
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

  // ------------------------------------------------------------------ le buste (solo su GitHub Pages)
  // <organizzazione>.github.io: la pagina legge le buste; a ogni altro indirizzo i pacchetti del programma, in dati/
  const PAGES = /^(.+)\.github\.io$/.exec(location.hostname);
  // i testi a pagina intera: ognuno prende il posto di tutta la pagina, che si ferma
  const IFRAME = 'Il cruscotto non si apre dentro un\'altra pagina.';
  const ESTRANEO = 'In questo browser c\'è un programma estraneo legato al cruscotto: ho chiesto di toglierlo. Avvisa '
    + 'Giovanni e non usare questo collegamento finché non te ne dà uno nuovo.';
  const SOLO_HTTPS = 'Il cruscotto si apre solo dal suo collegamento https.';
  const TROPPO_VECCHIO = 'Questo browser è troppo vecchio per aprire il cruscotto in modo sicuro. Usa Chrome, Edge, '
    + 'Firefox o Safari aggiornati.';
  const SENZA_CHIAVE = 'Per vedere il cruscotto serve il collegamento completo, con la chiave. Chiedilo a Giovanni, di '
    + 'persona.';
  const NON_APRE = 'Questo collegamento non apre i dati: forse è incompleto o copiato male. Chiedi a Giovanni quello '
    + 'giusto.';
  const SOSTITUITO = 'Questo collegamento è stato sostituito. Chiedi quello nuovo.';
  // come in cruscotto_busta.py: il formato, il multiplo di byte del testo di ogni file, i byte al massimo del pacchetto
  const FORMATO = 'cruscotto-busta-aes/1', BLOCCO = {oggi: 4096, storico: 65536}, MASSIMO = 2097152;
  // la chiave (una CryptoKey, che non si puo' rileggere) e la sua generazione, dal collegamento: restano qui dentro
  let chiave = null, generazione = 0;

  const esatte = (o, chiavi) => gruppo(o) && Object.keys(o).length === chiavi.length && chiavi.every(k => ha(o, k));
  // UTF-8 stretto: un byte sbagliato e' un'eccezione, e un BOM in testa resta (JSON.parse lo rifiuta)
  const testoDi = byte => new TextDecoder('utf-8', {fatal: true, ignoreBOM: true}).decode(byte);

  // i byte di un testo in base64url stretto, senza «=» e scritto come lo riscriverebbe chi lo fa; se no null
  function byteDi(t) {
    if (typeof t !== 'string' || !/^[A-Za-z0-9_-]+$/.test(t) || t.length % 4 === 1) return null;
    const base64 = t.replace(/-/g, '+').replace(/_/g, '/'), binario = atob(base64);
    return btoa(binario).replace(/=+$/, '') === base64 ? Uint8Array.from(binario, c => c.charCodeAt(0)) : null;
  }

  // Apre una busta con la chiave del collegamento: {pacchetto} (undefined, o un'eccezione, se la busta e' rotta),
  // {avviso} (un testo al posto dei numeri di questo file) o {intera} (un testo a pagina intera). L'intestazione si
  // legge prima di aprire, ma e' legata al sigillo: se la si cambia, la busta non si apre.
  async function apriBusta(testo, file) {
    const rotta = {pacchetto: undefined};
    const busta = testo.length > 3000000 ? null : JSON.parse(testo);
    if (!esatte(busta, ['intestazione', 'sigillo'])) return rotta;
    const testa = byteDi(busta.intestazione), sigillo = byteDi(busta.sigillo);
    if (!testa || !sigillo || testa.length > 4096) return rotta;
    const dice = JSON.parse(testoDi(testa));
    if (!esatte(dice, ['formato', 'pubblico', 'generazione', 'file'])) return rotta;
    if (dice.formato !== FORMATO) return {avviso: 'i dati sono in un formato più nuovo: aggiorna la pagina'};
    if (dice.pubblico !== PUBBLICO || dice.file !== file || !Number.isInteger(dice.generazione)) return rotta;
    if (dice.generazione > generazione) return {intera: SOSTITUITO};
    if (dice.generazione < generazione) return {avviso: 'in attesa dei dati con la chiave nuova'};
    const cifrati = sigillo.length - 28;        // senza IV (12 byte) ed etichetta (16)
    if (cifrati <= 0 || cifrati % BLOCCO[file]) return rotta;
    let chiaro;
    try {
      chiaro = new Uint8Array(await crypto.subtle.decrypt({name: 'AES-GCM', iv: sigillo.subarray(0, 12),
        additionalData: testa}, chiave, sigillo.subarray(12)));
    } catch (e) {
      return {intera: NON_APRE};
    }
    let fine = chiaro.length;
    while (fine > 0 && chiaro[fine - 1] === 32) fine -= 1;      // gli spazi che allungano il testo
    return fine > MASSIMO ? rotta : {pacchetto: JSON.parse(testoDi(chiaro.subarray(0, fine)))};
  }

  // ------------------------------------------------------------------ la lettura
  // {pacchetto} se la risposta e' arrivata (un testo che non e' JSON, o una busta rotta, da' un pacchetto undefined, che
  // non passa il controllo), {rete: true} se non e' arrivata, anche entro 30 secondi: la lettura si lascia e la
  // prossima riprova. Su Pages anche {avviso} e {intera}, come apriBusta
  const ATTESA = 30000;
  function leggi(tipo) {
    const ferma = new AbortController();
    const orologio = setTimeout(() => ferma.abort(), ATTESA);
    const indirizzo = PAGES
      ? 'https://raw.githubusercontent.com/' + PAGES[1] + '/dati-1/main/' + PUBBLICO + '-' + tipo + '.json'
      : 'dati/' + (tipo === 'oggi' ? 'oggi' : 'storico-' + PUBBLICO) + '.json';
    return fetch(indirizzo, {cache: 'no-store', signal: ferma.signal})
      .then(r => {
        if (PAGES && r.status === 404) return null;
        if (!r.ok) throw new Error('risposta ' + r.status);
        return r.text();
      })
      .then(t => {
        if (t === null) return {avviso: 'nessun dato ancora'};
        if (PAGES) return apriBusta(t, tipo).catch(() => ({pacchetto: undefined}));
        try {
          return {pacchetto: JSON.parse(t)};
        } catch (e) {
          return {pacchetto: undefined};
        }
      }, () => ({rete: true}))
      .finally(() => clearTimeout(orologio));
  }

  // Oggi e lo storico del pubblico della pagina. conStorico === false: solo oggi, e lo storico resta null; conOggi ===
  // false: il contrario.
  // ogni(tipo, letto), se c'e', riceve ogni pacchetto appena arriva ('oggi' o 'storico'): cosi' Oggi non aspetta lo
  // storico, che e' piu' grande.
  function carica(conStorico, ogni, conOggi) {
    const uno = tipo => leggi(tipo).then(letto => {
      if (ogni) ogni(tipo, letto);
      return letto;
    });
    return Promise.all([conOggi === false ? null : uno('oggi'), conStorico === false ? null : uno('storico')])
      .then(([oggi, storico]) => ({oggi: oggi, storico: storico}));
  }

  window.CruscottoOnline = Object.freeze({controlla: controlla, somma: sommaOggi, carica: carica, crescita: crescita});

  // ------------------------------------------------------------------ i pezzi della pagina
  // l'unico modo di creare un elemento: il testo entra con append, che non legge HTML; gli attributi si mettono dopo,
  // con nomi e valori scritti qui. null, undefined e false si saltano
  function crea(tag, classe, ...dentro) {
    const e = document.createElement(tag);
    if (classe) e.className = classe;
    for (const x of dentro) if (x !== null && x !== undefined && x !== false) e.append(x);
    return e;
  }
  const conId = (id, e) => Object.assign(e, {id: id});

  // il nome di una struttura sta sempre dentro <bdi>: scritto da destra a sinistra non gira quello che gli sta accanto
  const isola = nome => crea('bdi', '', nome);

  function bottone(classe, premi, ...dentro) {
    const b = crea('button', classe, ...dentro);
    b.type = 'button';
    b.addEventListener('click', premi);
    return b;
  }

  const SVG = 'http://www.w3.org/2000/svg';
  const ICONE = {       // Lucide, le stesse di templates/_icone.html: c un cerchio, r un rettangolo, il resto linee
    sole: ['c12 12 4', 'M12 2v2', 'M12 20v2', 'm4.93 4.93 1.41 1.41', 'm17.66 17.66 1.41 1.41', 'M2 12h2', 'M20 12h2',
      'm6.34 17.66-1.41 1.41', 'm19.07 4.93-1.41 1.41'],
    settimana: ['r3 3 18 18 2', 'M16 2v3', 'M3 9h18', 'M8 2v3', 'M17 13h-6', 'M13 17H7', 'M7 13h.01', 'M17 17h.01'],
    mese: ['M8 2v3', 'M16 2v3', 'r3 3 18 18 2', 'M3 9h18', 'M8 13h.01', 'M12 13h.01', 'M16 13h.01', 'M8 17h.01',
      'M12 17h.01', 'M16 17h.01'],
    prima: ['M3 12a9 9 0 1 0 9-9 9.75 9.75 0 0 0-6.74 2.74L3 8', 'M3 3v5h5', 'M12 7v5l4 2'],
    casa: ['M10 12h4', 'M10 8h4', 'M14 21v-3a2 2 0 0 0-4 0v3',
      'M6 10H4a2 2 0 0 0-2 2v7a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V9a2 2 0 0 0-2-2h-2',
      'M6 21V5a2 2 0 0 1 2-2h8a2 2 0 0 1 2 2v16'],
    tutte: ['r3 3 7 7 1', 'r14 3 7 7 1', 'r3 14 7 7 1', 'r14 14 7 7 1'],
    luna: [
      'M20.985 12.486a9 9 0 1 1-9.473-9.472c.405-.022.617.46.402.803a6 6 0 0 0 8.268 8.268c.344-.215.825-.004.803.401'],
    aggiorna: ['M3 12a9 9 0 0 1 9-9 9.75 9.75 0 0 1 6.74 2.74L21 8', 'M21 3v5h-5',
      'M21 12a9 9 0 0 1-9 9 9.75 9.75 0 0 1-6.74-2.74L3 16', 'M8 16H3v5'],
    giu: ['m6 9 6 6 6-6'],
  };
  function icona(nome) {
    const s = document.createElementNS(SVG, 'svg');
    s.setAttribute('viewBox', '0 0 24 24');
    s.setAttribute('class', 'icona');
    s.setAttribute('aria-hidden', 'true');
    for (const d of ICONE[nome]) {
      const n = d.slice(1).split(' ');
      const [tag, attributi] = d[0] === 'c' ? ['circle', {cx: n[0], cy: n[1], r: n[2]}]
        : d[0] === 'r' ? ['rect', {x: n[0], y: n[1], width: n[2], height: n[3], rx: n[4]}] : ['path', {d: d}];
      const e = document.createElementNS(SVG, tag);
      for (const k in attributi) e.setAttribute(k, attributi[k]);
      s.append(e);
    }
    return s;
  }

  // ------------------------------------------------------------------ il movimento
  // breve, una volta sola, e solo se cambia qualcosa
  const calma = matchMedia('(prefers-reduced-motion: reduce)');
  const SALITA = 650, CAMBIO = 650, RITARDO = 350;          // millesimi di secondo
  const movimenti = {};         // in ogni posto un movimento solo: quello nuovo ferma quello di prima
  let fermo = false, inStampa = false;          // mentre la pagina si ridisegna da sola, e da beforeprint ad afterprint
  const collegamento = location.href;
  // il browser puo' scrivere l'indirizzo su ogni foglio, e su Pages li' c'e' la chiave: mentre si stampa si toglie
  function stampa(si) {
    inStampa = si;
    if (PAGES) history.replaceState(null, '', si ? location.pathname : collegamento);
  }
  const immobile = () => fermo || inStampa || calma.matches || document.hidden;

  // l'unico modo di muovere qualcosa dal codice: passo(t), t da 0 a 1, che rallenta alla fine; l'ultimo e' sempre 1
  function muovi(posto, ms, passo, attesa = 0) {
    const io = movimenti[posto] = {};
    if (!ms || immobile()) {
      passo(1);
      return;
    }
    const via = performance.now() + attesa;
    requestAnimationFrame(function avanti(adesso) {
      if (movimenti[posto] !== io) return;
      const t = Math.min(1, Math.max(0, (adesso - via) / ms));
      passo(t < 1 ? 1 - (1 - t) ** 3 : 1);
      if (t < 1) requestAnimationFrame(avanti);
    });
  }

  // disegni: quante volte la vista si e' disegnata con i numeri. La prima volta che si vede una linea (a mesi o a
  // settimane) nasce: si disegna l'anno prima e, dopo l'attesa, numeri e linee salgono insieme
  let disegni = 0, nascono = false, attesa = 0;
  const nate = new Set(), mostrati = {};        // mostrati: il numero che si vede adesso in ogni posto
  function cheScorre(e, posto, valore, scrivi, da) {    // il numero in e va da quello che si vede (o da «da») a valore
    if (valore === null) {
      delete mostrati[posto];
      delete movimenti[posto];
      return;
    }
    const nuovo = !(posto in mostrati), v = mostrati[posto] ?? da ?? valore;
    e.textContent = scrivi(v);
    muovi(posto, v === valore ? 0 : nuovo ? SALITA : CAMBIO, t => {
      mostrati[posto] = t < 1 ? v + (valore - v) * t : valore;
      e.textContent = scrivi(mostrati[posto]);
    }, nuovo ? attesa : 0);
  }

  // ------------------------------------------------------------------ numeri e parole
  // «—» quello che manca, che non e' uno zero, e una somma troppo grande per essere esatta
  const esatto = n => (Number.isSafeInteger(n) ? n : null);
  const cifre = d => new Intl.NumberFormat('it-IT',
    {useGrouping: 'always', minimumFractionDigits: d, maximumFractionDigits: d});
  const INTERO = cifre(0), UNO = cifre(1), DUE = cifre(2);
  const num = n => (Number.isSafeInteger(n) ? INTERO.format(n) : '—');
  const alEuro = cent => Math.sign(cent) * Math.round(Math.abs(cent) / 100);
  const euro = cent => (cent === null ? '—' : num(alEuro(cent)) + ' €');
  const alCentesimo = cent => (cent === null ? '—' : DUE.format(cent / 100) + ' €');
  const perc = n => (n === null ? '—' : UNO.format(n) + '%');
  const conSegno = (n, scrivi) => (n > 0 ? '+' : n < 0 ? '−' : '') + scrivi(Math.abs(n));
  const visite = n => num(n) + (n === 1 ? ' visita' : ' visite');
  const aperti = n => num(n) + (n === 1 ? ' giorno aperto' : ' giorni aperti');
  const pagamenti = n => num(n) + (n === 1 ? ' pagamento' : ' pagamenti');
  const piuMeno = n => (n > 0 ? 'in più' : 'in meno');

  const NOMI_MESI = ['gennaio', 'febbraio', 'marzo', 'aprile', 'maggio', 'giugno', 'luglio', 'agosto', 'settembre',
    'ottobre', 'novembre', 'dicembre'];
  const GIORNI = ['domenica', 'lunedì', 'martedì', 'mercoledì', 'giovedì', 'venerdì', 'sabato'];
  const data = iso => ({a: +iso.slice(0, 4), m: NOMI_MESI[+iso.slice(5, 7) - 1], g: +iso.slice(8)});
  const dataIntera = iso => data(iso).g + ' ' + data(iso).m + ' ' + data(iso).a;             // «18 dicembre 2026»
  const dataCorta = iso => data(iso).g + '/' + +iso.slice(5, 7);                             // «18/12»
  // «al 17», «all'8», «dall'11 dicembre», «dell'8/12»: a e' «a», «da» o «de»
  const articolo = (a, giorno) => a + (/^(8|11)\b/.test(giorno) ? "ll'" : 'l ') + giorno;
  // i giorni sono date senza ora: si contano in UTC
  const nomeGiorno = iso => GIORNI[new Date(iso + 'T00:00Z').getUTCDay()];
  const spostato = (iso, giorni) => new Date(Date.parse(iso + 'T00:00Z') + giorni * 864e5).toISOString().slice(0, 10);
  const maiuscola = t => t[0].toUpperCase() + t.slice(1);
  function tratto(p) {          // «1–17 dicembre», «30 novembre – 6 dicembre», «14 dicembre»
    const da = data(p.da), a = data(p.a), fine = a.g + ' ' + a.m;
    return p.da === p.a ? fine : da.m === a.m ? da.g + '–' + fine : da.g + ' ' + da.m + ' – ' + fine;
  }
  // «A, B e C», a pezzi per crea()
  const elenco = v => v.flatMap((n, i) => [i > 0 && (i === v.length - 1 ? ' e ' : ', '), isola(n)]);

  const MISURE = {              // verso: 1 se e' meglio salire, -1 se e' meglio scendere
    visite: {nome: 'Visite', scrivi: num, verso: 1},
    incasso: {nome: 'Incassi', scrivi: euro, verso: 1, cent: true},
    non_presentati_perc: {nome: 'Non presentati', scrivi: perc, verso: -1, punti: true},
    occupazione_perc: {nome: 'Stanze occupate', scrivi: perc, verso: 1, punti: true},
    disdetti: {nome: 'Disdetti', scrivi: num, verso: -1},
    interventi: {nome: 'Interventi di sala', scrivi: num, verso: 1},
    mezze_senza_medico: {nome: 'Mezze giornate senza medico', scrivi: num, verso: -1},
  };
  const POCO = {perc: 2, punti: 1};     // sotto, la crescita resta in grigio: e' quasi uguale

  // La crescita di una misura fra due numeriDi(); null se non c'e' con che cosa confrontare: manca uno dei due numeri,
  // si partirebbe da zero, o in uno dei due non c'era nessun giorno aperto
  function crescita(ora, prima, chiave) {
    const m = MISURE[chiave], a = ora && ora[chiave], b = prima && prima[chiave];
    if (typeof a !== 'number' || typeof b !== 'number' || ora.giorni_aperti === 0 || prima.giorni_aperti === 0
        || (!m.punti && !b)) return null;
    // la differenza prima di dividere: (a / b - 1) * 1000, quando il conto e' giusto a meta', puo' perdere un decimo
    // (da 80 a 81 e' +1,3%)
    const d = a - b, n = m.punti ? Math.round(d * 10) / 10 : Math.round(1000 * d / b) / 10;
    // il colore guarda la media per giorno aperto: un mese con due giorni aperti in meno non e' per questo un mese che
    // cala
    const gOra = ora.giorni_aperti || 1, gPrima = prima.giorni_aperti || 1;
    const peso = m.punti ? n : 100 * (a * gPrima - b * gOra) / (b * gOra);
    const volte = !m.punti && n >= 1000 && num(Math.round(a / b)) + ' volte', detto = conSegno(n, UNO.format);
    return {n: n, diff: m.punti ? n : d, testo: volte || detto + (m.punti ? ' punti' : '%'),
      corto: volte || detto + (m.punti ? '' : '%'),
      diffTesto: m.punti ? 'punti' : m.cent ? conSegno(alEuro(d), num) + ' €' : conSegno(d, num),
      segno: n > 0 ? '▲' : n < 0 ? '▼' : '=',
      tono: Math.abs(peso) < (m.punti ? POCO.punti : POCO.perc) || peso * n <= 0 ? 'poco'
        : n * m.verso > 0 ? 'bene' : 'male'};
  }

  function pillola(c, piena, corto) {       // corto: senza «punti», che si scrive sotto o nella testa
    if (!c) return crea('span', 'manca', '—');
    const freccia = crea('i', '', c.segno);
    freccia.setAttribute('aria-hidden', 'true');
    return crea('span', 'c ' + c.tono + (piena ? ' piena' : '') + (c.n < 0 ? ' giu' : ''), freccia,
      corto ? c.corto : c.testo);
  }

  // ------------------------------------------------------------------ i numeri di un blocco
  // un blocco e' un periodo dello storico, un suo confronto, un mese, una settimana, o la loro somma

  // Una percentuale come il Riepilogo del periodo: round(100 * parte / tutto, 1) di Python, o null se non si puo'
  // calcolare. toFixed arrotonda il valore esatto come Python, tranne a meta' esatta (un numero dispari di quarti, come
  // 6,25), dove Python va al decimo pari: 6,2.
  function percentuale(parte, tutto) {
    if (!tutto || !Number.isSafeInteger(parte) || !Number.isSafeInteger(tutto)) return null;
    const v = 100 * parte / tutto, quarti = 4 * v;
    return Number.isInteger(quarti) && quarti % 2 === 1 ? 2 * Math.round(5 * v) / 10 : Number(v.toFixed(1));
  }

  // Chi c'e' in uno solo di due periodi (0 giorni aperti: non c'e') o di due giorni (0 appuntamenti), quando in tutti e
  // due c'e' qualcuno: allora tutte insieme non si confrontano, sembrerebbe un calo o una crescita di tutto il gruppo
  const spaiate = (chi, ora, prima) => (chi.some(ora) && chi.some(prima)
    ? chi.filter(x => !ora(x) !== !prima(x)) : []);

  // La somma dei blocchi di piu' strutture, senza stanze ne' confronti. Gli incassi sono di quelle che li hanno: le
  // altre non segnavano i pagamenti
  function insieme(blocchi) {
    const s = {};
    for (const k of new Set(blocchi.flatMap(b => Object.keys(b)))) {
      if (k === 'stanze' || k === 'prima' || k === 'anno') continue;
      const v = blocchi.filter(b => ha(b, k)).map(b => b[k]);
      if (k === 'da' || k === 'a') s[k] = v.sort()[0];
      // shortcut: i giorni aperti del gruppo sono quelli della struttura che ne ha di più, servono per il colore, la
      // frase, le medie della linea e la colonna «Giorni aperti» dei mesi; se le strutture chiudono in giorni diversi,
      // vanno mandati dal programma.
      else if (k === 'giorni_aperti') s[k] = Math.max(...v);
      else s[k] = typeof v[0] === 'number' ? v.reduce((t, n) => t + n, 0) : insieme(v);
    }
    return s;
  }

  // I numeri di un blocco come li usa la pagina, gli incassi in centesimi; null quello che non c'e', che non si puo'
  // calcolare o che e' troppo grande per essere esatto
  function numeriDi(b) {
    const a = b.appuntamenti, soldi = b.incassi_metodo ? insieme(Object.values(b.incassi_metodo)) : b.incassato || {};
    return {da: b.da, a: b.a, giorni_aperti: b.giorni_aperti,
      visite: esatto(a.fatti), non_presentati: esatto(a.non_presentati), disdetti: esatto(a.disdetti),
      da_segnare: esatto(a.da_segnare), non_presentati_perc: percentuale(a.non_presentati, a.fatti + a.non_presentati),
      occupazione_perc: percentuale(b.minuti_occupati, b.minuti_turno), mezze: esatto(b.mezze),
      mezze_senza_medico: esatto(b.libere), interventi: b.interventi ? esatto(b.interventi.fatti) : null,
      // oltre 2^46 · 100 centesimi, cent / 100 in virgola mobile puo' sbagliare
      incasso: soldi.cent <= 2 ** 46 * 100 ? esatto(soldi.cent) : null, pagamenti: esatto(soldi.numero)};
  }

  // chi e' chiusa per tutto un periodo in quel periodo non c'e': tutte insieme non calano perche' una era in ferie
  const lavora = b => Boolean(b && b.giorni_aperti);
  const incassa = b => lavora(b) && Boolean(b.incassi_metodo || b.incassato);
  const somma = v => numeriDi(insieme(v.filter(v.some(lavora) ? lavora : Boolean)));

  // I numeri di prima con cui si confrontano quelli di adesso. ora e prima: i blocchi di due periodi, struttura per
  // struttura, undefined dove manca. null se non ci lavoravano le stesse; senza gli incassi se non li segnavano le
  // stesse, e senza le misure in cui conta anche chi in uno dei due non ha aperto (un bonifico, delle disdette): nel
  // totale ci sono, ma non sono una crescita.
  // shortcut: di chi era chiusa allora il programma non manda niente, nemmeno gli incassi: se ne aveva, la crescita
  // sembra piu' alta. Vanno mandati dal programma, se capita.
  function confronto(ora, prima) {
    const coppie = ora.map((b, i) => [b, prima[i]]);
    const sole = vale => spaiate(coppie, c => vale(c[0]), c => vale(c[1])).length > 0;
    if (!prima.some(lavora) || sole(lavora)) return null;
    const p = Object.assign(somma(prima), sole(incassa) && {incasso: null, pagamenti: null});
    const chiuse = [...(ora.some(lavora) ? ora : []), ...prima].filter(b => b && !lavora(b));
    for (const suoi of chiuse.map(numeriDi)) {
      for (const k in MISURE) if (suoi[k] || MISURE[k].punti && suoi[k] !== null) p[k] = null;
    }
    return p;
  }

  // i numeri di un periodo, di una struttura o di piu' insieme, e dei suoi due confronti, null se non si possono fare
  const conConfronti = blocchi => ({ora: numeriDi(insieme(blocchi)),
    prima: confronto(blocchi, blocchi.map(b => b.prima)), anno: confronto(blocchi, blocchi.map(b => b.anno))});

  const pagato = g => Boolean(g.incassi && g.incassi.numero);           // quel giorno c'e' un pagamento

  // Da che giorno una struttura segna i pagamenti: dalla prima settimana che ha gli incassi o, se nei sette giorni
  // prima ce n'e' gia' uno, da quel giorno. Un pagamento di prova piu' vecchio non basta, un mese che li ha si': poi e'
  // stata chiusa
  function cassaDa(st) {
    const s = st.settimane.find(x => x.incassato);
    const da = s ? s.da : spostato(st.giorni[st.giorni.length - 1].data, 1), inizio = spostato(da, -7);
    const mese = st.mesi.find(m => m.incassato && (!s || m.a < inizio));
    const primo = st.giorni.find(g => g.data >= inizio && g.data < da && pagato(g));
    return mese ? mese.da : primo ? primo.data : da;
  }

  // Il periodo k di una struttura come si mostra; null se non c'e', o se fino ad allora la struttura non ha mai avuto
  // niente. Se ha avuto solo la sala operatoria i suoi ambulatori non hanno aperto, anche se l'orario c'e': conta per
  // gli interventi. Se fino ad allora non segnava i pagamenti e' senza incassi, che non sono zero
  const SOLO_SALA = {giorni_aperti: 0, minuti_turno: 0, minuti_occupati: 0, mezze: 0, libere: 0, stanze: []};
  function periodo(st, k) {
    const x = st.periodi[k], modi = x && x.incassi_metodo, pagati = modi && Object.values(modi).some(m => m.numero);
    if (!x) return null;
    const ambulatori = x.appuntamenti.totale > 0 || st.mesi.some(m => m.da <= x.a), sala = x.interventi.totale > 0;
    if (!ambulatori && !sala && !pagati) return null;
    const b = {...x, ...(!ambulatori && sala && SOLO_SALA)};
    if (modi && !pagati && cassaDa(st) > x.a) delete b.incassi_metodo;
    return b;
  }

  // ------------------------------------------------------------------ che cosa si guarda
  // le viste: la chiave, il nome, l'icona e il nome corto per la barra del telefono
  const VISTE = [['oggi', 'Oggi', 'sole'], ['settimana', 'Settimana', 'settimana'],
    ['settimana_scorsa', 'Settimana scorsa', 'prima', 'Sett. scorsa'], ['mese', 'Mese', 'mese'],
    ['mese_scorso', 'Mese scorso', 'prima']];
  const NOMI_VISTE = Object.fromEntries(VISTE);
  // filtro: il nome della struttura scelta, null tutte. misura: il numero di cui si vede la linea. scelto: chi guarda
  // ha gia' scelto qualcosa, e la vista non cambia piu' da sola
  const stato = {dati: {oggi: null, storico: null}, rete: {oggi: false, storico: false},
    inViaggio: {oggi: false, storico: false}, filtro: null, scheda: 'mese', misura: 'visite', scelto: false};
  const fonte = () => (stato.scheda === 'oggi' ? 'oggi' : 'storico');      // il pacchetto della vista scelta
  const telefono = matchMedia('(max-width: 819px)');
  let vista, cornice, nomi = null, dopo = [], inCorso = false, giro = 0;

  const nomeChi = () => (stato.filtro !== null ? isola(stato.filtro)
    : nomi.length === 1 ? isola(nomi[0]) : 'Tutte le strutture');
  const diTutte = () => stato.filtro === null && nomi.length > 1;
  const aMesi = () => stato.scheda.startsWith('mese');

  function parole(p) {          // «su novembre» per i mesi, «sulla settimana prima» per le settimane
    const mese = p.prima && aMesi() && data(p.prima.da).m;
    return {ora: tratto(p.ora), prima: mese ? 'su ' + mese : 'sulla settimana prima',
      breve: mese ? 'su ' + mese : 'sulla sett. prima', di: mese ? 'di ' + mese : 'della settimana prima',
      anno: 'su un anno\u00a0fa'};
  }

  // «25 giorni aperti: 2 in meno di ottobre, 1 in più di un anno fa»; '' se sono gli stessi
  function giorniDiversi(p) {
    const g = p.ora.giorni_aperti;
    const v = [[p.prima, parole(p).di], [p.anno, 'di un anno fa']].filter(([b]) => b && b.giorni_aperti !== g)
      .map(([b, di]) => num(Math.abs(g - b.giorni_aperti)) + ' ' + piuMeno(g - b.giorni_aperti) + ' ' + di);
    return v.length ? aperti(g) + ': ' + v.join(', ') : '';
  }

  // «Dicembre 2026, dal 1° al 17», «Novembre 2026», «Settimana dal 14 al 17 dicembre 2026»; il primo giorno, «solo»
  function titoloPeriodo(p) {
    const da = data(p.da), a = data(p.a), solo = p.da === p.a;
    if (stato.scheda === 'mese_scorso') return maiuscola(a.m) + ' ' + a.a;
    if (stato.scheda === 'mese') {
      return maiuscola(a.m) + ' ' + a.a + (solo ? ', solo il 1°' : ', dal 1° ' + articolo('a', a.g));
    }
    if (solo) return 'Settimana, solo ' + nomeGiorno(p.a) + ' ' + dataIntera(p.a);
    return 'Settimana '
      + (da.m === a.m ? articolo('da', da.g) + ' ' + articolo('a', a.g) + ' ' + a.m : tratto(p)) + ' ' + a.a;
  }

  // ------------------------------------------------------------------ le parti della pagina
  function testata(titolo, laFrase, manca) {        // senza numeri il titolo e' il nome della vista
    const nome = NOMI_VISTE[stato.scheda], h = conId('titolo', crea('h1', '', titolo || nome));
    h.tabIndex = -1;
    return crea('div', 'testata', crea('p', 'sopra', nome + ' · ', nomeChi()), h,
      laFrase && conId('frase', crea('p', 'sotto', ...laFrase)),
      manca && manca.length > 0 && conId('manca', crea('p', 'sopra', ...manca)));
  }

  let schede = 0;
  function scheda(titolo, sotto, ...dentro) {
    const h = conId('scheda-' + (schede += 1), crea('h2', '', titolo));
    const s = crea('section', 'scheda', crea('div', 'testa', h, sotto && crea('p', '', sotto)), ...dentro);
    s.setAttribute('aria-labelledby', h.id);        // non aria-label: il titolo puo' essere il nome di una struttura
    return s;
  }

  function tabella(classe, didascalia, righeTesta, ...gruppi) {     // gruppi di righe, di solito uno
    const t = crea('table', classe, crea('caption', 'nascosto', ...[].concat(didascalia)),
      crea('thead', '', ...righeTesta), ...gruppi.map(righe => crea('tbody', '', ...righe)));
    for (const e of t.querySelectorAll('thead th')) e.scope = e.colSpan > 1 ? 'colgroup' : 'col';
    for (const e of t.querySelectorAll('tbody th')) e.scope = e.colSpan > 1 ? 'rowgroup' : 'row';
    return t;
  }
  const th = (testo, classe, larga = 1) => Object.assign(crea('th', classe, testo), {colSpan: larga});
  const td = (classe, ...dentro) => crea('td', classe, ...dentro);
  const tr = (classe, ...celle) => crea('tr', classe, ...celle);
  // una struttura senza numeri: il perche', e la sua riga nelle tabelle
  const perche = (r, quando) => (r.errori.length ? 'dati non validi' : 'nessun dato ' + quando);
  const rigaSenza = (classe, nome, testo, celle) => tr(classe, th(nome),
    Object.assign(td('manca', testo), {colSpan: celle}));

  const nota = (classe, ...testo) => crea('p', 'scheda avviso ' + classe, ...testo);

  // una struttura con errori: il nome, l'avviso e i motivi (che cominciano con il nome, isolato anche li'). Al Reparto
  // solo l'avviso: un motivo puo' nominare gli incassi
  function notaNonValida(r) {
    const motivi = r.errori.flatMap((e, i) => [i > 0 && '; '].concat(e.startsWith(r.nome)
      ? [isola(r.nome), e.slice(r.nome.length)] : e));
    return crea('div', 'scheda avviso grave non-valida',
      crea('p', '', crea('b', '', isola(r.nome)), ' · dati non validi: non li mostro'),
      PUBBLICO === 'direzione' && crea('p', 'motivo', ...motivi));
  }

  // un numero della striscia: quant'e', che cos'e' e, sotto, le crescite che si possono calcolare: [crescita, su che].
  // Quelli di un periodo (classe «numero») sono bottoni, che scelgono la linea
  function numero(classe, misura, quanto, cosa, ...crescite) {
    const dentro = [crea('span', 'grande', quanto), crea('span', 'cosa', cosa),
      ...crescite.filter(([c]) => c).map(([c, su], i) => crea('span', 'riga-crescita', pillola(c, i === 0),
        crea('span', '', su)))];
    const e = classe ? bottone(classe, () => cambiaMisura(misura), ...dentro) : crea('div', '', ...dentro);
    if (classe) e.setAttribute('aria-pressed', misura === stato.misura);
    e.dataset.misura = misura;
    return e;
  }

  // I confronti di cui parla la frase, e dal primo comincia: con un periodo tutto chiuso non c'e' confronto
  const confronti = p => ['anno', 'prima'].filter(k => p.ora.giorni_aperti && p[k] && p[k].giorni_aperti);

  // La risposta in due righe: si cresce? dove? rispetto a quando? A pezzi per crea(), o null senza niente con cui
  // confrontare. sommate: le strutture che p somma, null se e' una sola
  function frase(p, sommate) {
    const [b] = confronti(p);
    if (!b || p.ora.visite === null || p[b].visite === null) return null;
    const w = parole(p), v = p.ora.visite - p[b].visite;
    const soldi = p.ora.incasso === null || p[b].incasso === null ? 0 : alEuro(p.ora.incasso - p[b].incasso);
    // «178 visite e 17.350 € in più»; se vanno in versi opposti, «30 visite in più e 3.000 € in meno»
    const quante = v ? visite(Math.abs(v)) + (v * soldi > 0 ? '' : ' ' + piuMeno(v)) : 'Le stesse visite';
    const pezzi = [crea('b', '', quante + (soldi ? ' e ' + euro(100 * Math.abs(soldi)) + ' ' + piuMeno(soldi) : '')
      + (b === 'anno' ? ' di un anno fa.' : (stato.scheda === 'mese' ? ' degli stessi giorni ' : ' ') + w.di + '.'))];
    if (sommate) {
      const per = {bene: [], piu: [], male: [], meno: [], poco: []};
      for (const r of sommate) {
        const c = crescita(r.p.ora, r.p[b], 'visite');
        if (!c) continue;
        // il colore guarda la media per giorno aperto: qui le visite cambiano, ma solo perche' cambiano i giorni
        const g = c.tono === 'poco' && Math.abs(c.n) >= POCO.perc && r.p.ora.giorni_aperti - r.p[b].giorni_aperti;
        per[g ? (g > 0 ? 'piu' : 'meno') : c.tono].push(r.nome);
      }
      const gruppi = [[per.bene, 'cresce', 'crescono'],
        [per.piu, 'con più giorni aperti cresce', 'con più giorni aperti crescono'], [per.male, 'cala', 'calano'],
        [per.meno, 'con meno giorni aperti cala', 'con meno giorni aperti calano'],
        [per.poco, 'resta quasi uguale', 'restano quasi uguali']].filter(([quali]) => quali.length);
      gruppi.forEach(([quali, uno, tanti], i) => {
        const verbo = quali.length > 1 ? tanti : uno;
        pezzi.push(i ? ', ' + verbo + ' ' : ' ' + maiuscola(verbo) + ' ', ...elenco(quali));
      });
      if (gruppi.length) pezzi.push('.');
    }
    const c = b === 'anno' && crescita(p.ora, p.prima, 'visite');
    if (c) {
      const g = p.ora.giorni_aperti - p.prima.giorni_aperti;
      pezzi.push(' ' + maiuscola(w.prima)
        + (g ? '' : c.tono === 'poco' ? ' cambia poco' : c.n > 0 ? ' cresce' : ' cala') + ': '
        + (c.diff ? conSegno(c.diff, visite) + ' (' + c.testo + ')' : 'le stesse visite')
        + (g ? ', con ' + aperti(Math.abs(g)) + ' ' + piuMeno(g) : '') + '.');
    }
    return pezzi;
  }

  // «Centro Nord in questo periodo non ha aperto: tutte insieme non si confrontano.», a pezzi per crea(). gruppi: le
  // strutture, e che cosa si dice di una o di piu' di una
  const nonInsieme = (...gruppi) => [...gruppi.filter(([quali]) => quali.length).flatMap(([quali, una, tante], i) =>
    [i > 0 && ', ', ...elenco(quali.map(r => r.nome)), ' ' + (quali.length > 1 ? tante : una)]),
    ': tutte insieme non si confrontano.'];

  // Perche' tutte insieme non hanno un confronto che alcune hanno: «Su un anno fa manca Clinica Collina, che ha numeri
  // dal 12 marzo 2026.» o, se tutti e due i confronti mancano solo per chi in questo periodo non ha aperto, una frase
  // sola. Nomina chi c'e' in uno solo dei due periodi. A pezzi per crea()
  function chiManca(sommate, tutte) {
    const [anno, prima] = ['anno', 'prima'].map(k => (tutte[k] ? []
      : spaiate(sommate, r => r.p.ora.giorni_aperti, r => r.p[k] && r.p[k].giorni_aperti)));
    if ([anno, prima].every(v => v.length && v.every(r => !r.p.ora.giorni_aperti))) {
      return nonInsieme([sommate.filter(r => anno.includes(r) || prima.includes(r)),
        'in questo periodo non ha aperto', 'in questo periodo non hanno aperto']);
    }
    const pezzi = [];
    for (const [k, senza] of [['anno', anno], ['prima', prima]]) {
      const con = sommate.find(r => confronti(r.p).includes(k));
      if (!senza.length || !con) continue;
      pezzi.push(pezzi.length > 0 && ' ', k === 'anno' ? 'Su un anno fa' : maiuscola(parole(con.p).prima),
        senza.length > 1 ? ' mancano ' : ' manca ', ...senza.flatMap((r, i) => {
          const dal = r.st.mesi.length ? r.st.mesi[0].da : '';
          return [i > 0 && (i === senza.length - 1 ? ', e ' : ', '), isola(r.nome),
            !r.p.ora.giorni_aperti ? ', che in questo periodo non ha aperto'
              : dal > con.p[k].da ? ', che ha numeri ' + articolo('da', dataIntera(dal))
                : ', che in quei giorni non ha numeri'];
        }), '.');
    }
    return pezzi;
  }

  // Di chi sono gli incassi di tutte insieme: chi non segna i pagamenti, o ha cominciato dopo; e, se le visite si
  // confrontano e gli incassi no, chi li segna da poco o ne ha anche se non ha aperto. Una frase per volta, a pezzi per
  // crea(). Per il Reparto niente: gli incassi non li ha nessuna
  function chiNonIncassa(sommate, tutte) {
    const con = sommate.filter(r => r.p.ora.pagamenti !== null), senza = sommate.filter(r => !con.includes(r));
    const frasi = [];
    if (!con.length) return frasi;
    const dici = (inizio, quali, una, tante) => {
      if (quali.length) frasi.push([inizio, ...elenco(quali.map(r => r.nome)), quali.length > 1 ? tante : una]);
    };
    const piuAvanti = r => PERIODI.map(k => periodo(r.st, k)).some(x => x && x.a > r.x.a && x.incassi_metodo);
    dici('', senza.filter(r => !piuAvanti(r)), ' non segna i pagamenti: negli incassi non c\'è.',
      ' non segnano i pagamenti: negli incassi non ci sono.');
    dici('', senza.filter(piuAvanti), ' non segnava ancora i pagamenti: negli incassi non c\'è.',
      ' non segnavano ancora i pagamenti: negli incassi non ci sono.');
    for (const [conta, ...detto] of [
      [(r, k) => r.p[k] && r.p[k].pagamenti === null, ' non segnava ancora i pagamenti.',
        ' non segnavano ancora i pagamenti.'],
      [r => !r.p.ora.giorni_aperti && r.p.ora.incasso, ' in questo periodo non ha aperto, ma ne ha.',
        ' in questo periodo non hanno aperto, ma ne hanno.']]) {
      const [anno, prima] = ['anno', 'prima'].map(k => {
        const v = con.filter(r => confronti(tutte).includes(k) && conta(r, k));
        return v.length < con.length ? v : [];        // se vale per tutte non c'e' da dire chi
      });
      const uguali = anno.length === prima.length && anno.every((r, i) => r === prima[i]);
      dici((uguali ? 'Gli' : 'Su un anno fa gli') + ' incassi non si confrontano: ', anno, ...detto);
      if (!uguali) dici(maiuscola(parole(tutte).prima) + ' gli incassi non si confrontano: ', prima, ...detto);
    }
    return frasi;
  }

  // Gli appuntamenti passati e mai segnati, dal 2% in su: nel periodo mancano delle visite, e in un confronto la
  // crescita sembra piu' alta. Una nota per ognuno dei tre; se tutte insieme (sommate, come in frase) non ci arrivano,
  // la nota nomina le strutture che ci arrivano da sole
  function daSegnare(p, sommate) {
    const troppi = x => x.da_segnare > 0 && x.visite !== null && 50 * x.da_segnare >= x.visite + x.da_segnare;
    return ['ora', 'anno', 'prima'].map(k => {
      const passa = x => (k === 'ora' || confronti(x).includes(k)) && troppi(x[k]);
      const sole = passa(p) ? [] : (sommate || []).filter(r => passa(r.p));
      const quali = passa(p) ? [p] : sole.map(r => r.p);
      if (!quali.length) return null;
      const n = quali.reduce((t, x) => t + x[k].da_segnare, 0), uno = n === 1;
      const quanti = num(n) + (uno ? ' appuntamento ' : ' appuntamenti ') + (k === 'ora'
        ? (uno ? 'passato è' : 'passati sono') + ' ancora da segnare'
        : (k === 'anno' ? 'di un anno fa' : parole(quali[0]).di)
          + (uno ? ' non è mai stato segnato' : ' non sono mai stati segnati'));
      const quindi = k === 'ora' ? (uno ? 'una visita può mancare' : 'qualche visita manca') + ' nel conto.'
        : ['la', 'la sua', 'la loro'][Math.min(sole.length, 2)] + ' crescita può sembrare più alta.';
      return nota('sabbia', ...elenco(sole.map(r => r.nome)), sole.length > 0 && ': ', quanti,
        sole.length ? ', ' : ': ', quindi);
    });
  }

  // ------------------------------------------------------------------ la linea della crescita
  // al giorno, in media nei giorni aperti: cosi' un mese a meta', o con meno giorni, si confronta lo stesso. Un punto
  // senza giorni aperti non ha un valore, che non e' uno zero
  const alGiorno = k => n => (n.giorni_aperti && n[k] !== null ? n[k] / n.giorni_aperti : null);
  const seAperto = k => n => (n.giorni_aperti ? n[k] : null);
  const cifreTacca = new Intl.NumberFormat('it-IT', {useGrouping: 'always', maximumFractionDigits: 2});
  const LINEE = {               // tacca: i numeri della scala
    visite: {titolo: 'Visite al giorno', di: alGiorno('visite'), scrivi: n => (n < 20 ? UNO : INTERO).format(n),
      tacca: n => cifreTacca.format(n), unita: 'visite al giorno', media: true},
    incasso: {titolo: 'Incassi al giorno', di: alGiorno('incasso'), scrivi: euro,
      tacca: cent => cifreTacca.format(cent / 100), unita: 'al giorno', media: true},
    non_presentati_perc: {titolo: 'Non presentati', di: seAperto('non_presentati_perc'), scrivi: perc,
      tacca: n => cifreTacca.format(n) + '%', unita: 'non presentati'},
    occupazione_perc: {titolo: 'Stanze occupate', di: seAperto('occupazione_perc'), scrivi: perc,
      tacca: n => cifreTacca.format(n) + '%', unita: 'di stanze occupate'},
  };

  let delGruppo = [];           // le strutture delle somme, come sono nello storico: le mette vistaPeriodo
  const meseDi = b => b.da.slice(0, 7);
  // nelle viste della settimana, e finche' i mesi sono pochi, un punto per settimana; se no un punto per mese
  const aSettimane = () => !aMesi() || new Set(delGruppo.flatMap(st => st.mesi.map(meseDi))).size < 6;
  const eFinito = m => spostato(m.a, 1).endsWith('-01');
  // i mesi in cui la struttura ha cominciato a meta' non si confrontano
  const interi = mesi => mesi.every(m => !lavora(m) || m.da.endsWith('-01') && eFinito(m));
  // prima che una struttura cominci contano solo i giorni che hanno qualcosa
  const cominciata = (st, g) => st.mesi.length > 0 && g.data >= st.mesi[0].da;
  const haQualcosa = g => g.appuntamenti.totale > 0 || pagato(g);

  // i numeri e i confronti della striscia nel periodo k, di piu' strutture insieme; null se non c'e' nessuna
  function delPeriodo(quali, k) {
    const v = quali.map(st => periodo(st, k)).filter(Boolean);
    return v.length ? conConfronti(v) : null;
  }

  // I mesi di una o piu' strutture insieme, dal piu' vecchio, per la tabella e per la linea. blocchi: quelli di ogni
  // struttura, undefined dove manca; soli: la loro somma, da quando hanno cominciato; ora: i numeri da mostrare, con i
  // loro giorni; prima e anno: quelli con cui si confrontano. Il mese in corso e quello scorso sono anche un periodo, e
  // hanno i numeri della striscia, che parte dal 1°; i giorni restano quelli da quando hanno cominciato se prima non
  // c'e' niente (per il Reparto, che guarda le stanze occupate, nemmeno un turno).
  // shortcut: gli incassi di un mese in cui una era chiusa, o in cui ha cominciato a segnarli a meta', ci sono solo
  // finche' il mese e' anche un periodo, e cosi' i numeri della settimana in cui una ha cominciato a meta': dopo, nel
  // pacchetto non ci sono piu'. Vanno mandati dal programma, se serve.
  function mesiDi(quali) {
    const periodi = ['mese', 'mese_scorso'].map(k => delPeriodo(quali, k)).filter(Boolean);
    const mesi = [...new Set(quali.flatMap(st => st.mesi.map(meseDi)))].sort()
      .map(k => ({mese: k, blocchi: quali.map(st => st.mesi.find(m => meseDi(m) === k))}));
    const con = (m, altro) => (altro && interi(m.blocchi.concat(altro.blocchi)) ? confronto(m.blocchi, altro.blocchi)
      : null);
    return mesi.map((m, k) => {
      const soli = somma(m.blocchi), p = periodi.find(x => meseDi(x.ora) === m.mese);
      if (!p) return {...m, soli: soli, ora: soli, prima: con(m, mesi[k - 1]), anno: con(m, mesi[k - 12])};
      const anchePrima = PUBBLICO === 'reparto' && soli.occupazione_perc !== p.ora.occupazione_perc
        || quali.some(st => st.giorni.some(g => g.data >= p.ora.da && g.data <= p.ora.a && !cominciata(st, g)
          && haQualcosa(g)));
      return {...m, ...p, soli: soli,
        ora: anchePrima ? p.ora : {...p.ora, da: soli.da, giorni_aperti: soli.giorni_aperti}};
    });
  }

  // I punti della linea di una o piu' strutture (quali), fino al periodo che si guarda. Dove il punto e' anche un
  // periodo tutte insieme hanno i numeri della striscia (ora); una da sola si conta da quando ha cominciato (soli), e
  // dalla striscia prende gli incassi se il suo blocco non li ha: li segna da meta' mese, o da meta' settimana.
  // prima: lo stesso mese di un anno prima, null se non c'e' o non si puo' confrontare
  function punti(quali) {
    const fine = quali[0].periodi[stato.scheda].a;
    const delPunto = (soli, ora) => (quali.length > 1 ? ora
      : soli.pagamenti === null ? {...soli, incasso: ora.incasso, pagamenti: ora.pagamenti} : soli);
    const giorno = iso => data(iso).g + ' ' + data(iso).m.slice(0, 3);          // «14 dic»
    if (aSettimane()) {
      const lunedi = new Set(quali.flatMap(st => st.settimane.filter(x => x.a <= fine).map(x => x.da)));
      const periodi = ['settimana', 'settimana_scorsa'].map(k => delPeriodo(quali, k)).filter(Boolean);
      return [...lunedi].sort().map(da => {
        const soli = somma(quali.map(st => st.settimane.find(s => s.da === da)));
        const p = periodi.find(m => m.ora.da === da), x = delPunto(soli, p ? p.ora : soli);
        return {quale: da, ora: x, prima: null, corto: giorno(da), lungo: 'Settimana ' + tratto(x),
          qui: x.da === x.a ? giorno(x.a)
            : (data(x.da).m === data(x.a).m ? data(x.da).g : giorno(x.da)) + '–' + giorno(x.a)};
      });
    }
    return mesiDi(quali).filter(m => m.mese <= fine.slice(0, 7)).slice(-13).map(m => {
      const x = delPunto(m.soli, m.ora), d = data(x.da), finito = eFinito(x);
      return {quale: m.mese, ora: x, prima: m.anno, corto: d.m.slice(0, 3), anno: d.a, qui: d.m,
        lungo: (finito ? maiuscola(d.m) : tratto(x)) + ' ' + d.a
          + (finito && d.g > 1 ? ', ' + articolo('da', d.g) : '')};
    });
  }

  function gradini(alto) {      // da zero, tre o quattro righe con numeri tondi, senza andare oltre il numero piu' alto
    const g = alto / 4, p = 10 ** Math.floor(Math.log10(g || 1)), passo = [1, 2, 2.5, 5, 10].find(x => x * p >= g) * p;
    return Array.from({length: Math.floor(alto / passo + 1e-9) + 1}, (_, i) => i * passo);
  }

  function curva(p) {           // liscia, passa per tutti i punti e non li supera mai
    if (p.length === 1) return 'M' + p[0] + 'h0';           // un punto da solo si vede: un pallino
    const h = p[1][0] - p[0][0], d = p.slice(1).map((q, i) => q[1] - p[i][1]);
    const m = p.map((_, i) => (i === 0 ? d[0] : i === d.length ? d[i - 1]
      : d[i - 1] * d[i] <= 0 ? 0 : 2 * d[i - 1] * d[i] / (d[i - 1] + d[i])));
    return 'M' + p[0] + p.slice(1).map((q, i) => 'C' + [p[i][0] + h / 3, p[i][1] + m[i] / 3, q[0] - h / 3,
      q[1] - m[i + 1] / 3, q[0], q[1]]).join('');
  }

  function pezzi(xs, ...serie) {        // i tratti in cui tutte le serie hanno un valore
    const tratti = [];
    let aperto = null;
    xs.forEach((x, i) => {
      if (serie.some(v => v[i] === null)) {
        aperto = null;
        return;
      }
      if (!aperto) tratti.push(aperto = serie.map(() => []));
      aperto.forEach((r, j) => r.push([x, serie[j][i]]));
    });
    return tratti;
  }

  function sv(tag, attributi, ...dentro) {      // un pezzo di disegno: attributi e numeri scritti qui, mai dai dati
    const e = document.createElementNS(SVG, tag);
    for (const k in attributi) e.setAttribute(k, attributi[k]);
    e.append(...dentro);
    return e;
  }

  // Le due linee e lo spazio in mezzo, verde sopra l'anno prima e rosso sotto: due copie della stessa forma, tagliate
  // una sopra e una sotto la linea dell'anno prima. mostra(v) le mette ad altezze da 0 (in basso) a 1
  let quante = 0;
  function traccia(classe, xs, w, h, y) {
    const n = quante += 1, p = attributi => sv('path', attributi), sopra = p({}), sotto = p({});
    const velo = p({fill: 'url(#velo-' + n + ')', 'clip-path': 'url(#sotto-' + n + ')'});
    const piu = p({class: 'piu', 'clip-path': 'url(#sopra-' + n + ')'});
    const meno = p({class: 'meno', 'clip-path': 'url(#sotto-' + n + ')'});
    const prima = p({class: 'prima'}), ora = p({class: 'ora'});
    const svg = sv('svg', {class: 'tracce ' + classe, width: w, height: h, viewBox: '0 0 ' + w + ' ' + h,
      'aria-hidden': 'true'},
    sv('clipPath', {id: 'sopra-' + n}, sopra), sv('clipPath', {id: 'sotto-' + n}, sotto),
    sv('linearGradient', {id: 'velo-' + n, x1: 0, y1: 0, x2: 0, y2: 1}, sv('stop', {offset: 0, class: 'velo-su'}),
      sv('stop', {offset: 1, class: 'velo-giu'})),
    velo, piu, meno, prima, ora);
    const chiudi = (r, f) => curva(r) + 'L' + r[r.length - 1][0] + ',' + f + 'L' + r[0][0] + ',' + f + 'Z';
    return {svg: svg, mostra: (v, sale = 1) => {
      svg.classList.toggle('nasce', sale === 0 && v.prima.some(x => x !== null));
      const [o, a] = [v.ora, v.prima].map(s => s.map(x => (x === null ? null : y(x))));
      const due = pezzi(xs, o, a).filter(t => t[0].length > 1);
      const linea = s => pezzi(xs, s).map(t => curva(t[0])).join('');
      ora.setAttribute('d', linea(o));
      prima.setAttribute('d', linea(a));
      velo.setAttribute('d', classe ? '' : pezzi(xs, o).map(t => chiudi(t[0], y(0))).join(''));
      piu.setAttribute('d', due.map(t => chiudi(t[0], h)).join(''));
      sopra.setAttribute('d', due.map(t => chiudi(t[1], 0)).join(''));
      meno.setAttribute('d', due.map(t => chiudi(t[0], 0)).join(''));
      // anche dove l'anno prima non c'e': li' il velo si vede tutto
      sotto.setAttribute('d', due.map(t => chiudi(t[1], h)).join('') + xs.slice(1).map((x, i) =>
        (a[i] === null || a[i + 1] === null ? 'M' + xs[i] + ',0H' + x + 'V' + h + 'H' + xs[i] + 'Z' : '')).join(''));
    }};
  }

  // i valori da 0 a 1: la linea grande parte da zero, le linee piccole (strette) usano tutta la loro altezza
  function altezze(pp, k, stretti) {
    const di = LINEE[k].di, ora = pp.map(p => di(p.ora)), prima = pp.map(p => p.prima && di(p.prima));
    const tutti = [...ora, ...prima].filter(x => x !== null), massimo = Math.max(...tutti, 0);
    const basso = stretti ? Math.min(...tutti, massimo * .55) : 0, alto = massimo * (stretti ? 1 : 1.03);
    const su = x => (x === null ? null : (x - basso) / (alto - basso || 1));
    return {ora: ora.map(su), prima: prima.map(su),
      righe: gradini(alto).map(r => [su(r), r ? LINEE[k].tacca(r) : ''])};
  }

  function frammezzo(da, a, t) {
    if (t === 1) return a;
    const f = k => a[k].map((x, i) => (x === null || da[k][i] === null ? x : da[k][i] + (x - da[k][i]) * t));
    return {ora: f('ora'), prima: f('prima')};
  }

  const verso = (svg, k) => svg.classList.toggle('rovescio', MISURE[k].verso < 0);
  const viste = {};             // quello che ogni linea mostra adesso, per posto: da li' parte il movimento dopo
  let linee = {};               // per posto, come si cambia misura
  // Mette una linea nella pagina, e da' come si cambia. Con gli stessi punti si muove da quella che c'era; se no nasce,
  // o compare gia' al suo posto
  function inLinea(posto, pp, v, svg, mostra) {
    const quali = pp.map(p => p.quale).join(), c = viste[posto];
    const nasce = nascono && (!c || c.quali !== quali || c.disegno === disegni);
    const stessa = !nasce && c && c.quali === quali;
    if (!stessa) svg.classList.add(nasce ? 'scopri' : 'compare');
    // misura: quella dei colori che si vedono; un movimento interrotto li lascia a quello nuovo
    viste[posto] = {quali: quali, disegno: disegni, misura: stessa ? c.misura : stato.misura, q: stessa ? c.q
      : nasce ? {ora: v.ora.map((x, i) => (x === null ? null : v.prima[i] ?? x)), prima: v.prima} : v};
    verso(svg, viste[posto].misura);
    const vai = (a, ms, cresce) => {
      const da = viste[posto].q, uguale = '' + da.ora + da.prima === '' + a.ora + a.prima;
      mostra(da, cresce ? 0 : 1);
      muovi(posto, uguale && !cresce ? 0 : ms, t => {
        // il verde e il rosso si scambiano a sei decimi della strada
        if (t > .6) verso(svg, viste[posto].misura = stato.misura);
        mostra(viste[posto].q = frammezzo(da, a, t), cresce ? t : 1);
      }, cresce ? attesa : 0);
    };
    vai(v, nasce ? SALITA : CAMBIO, nasce);
    return a => vai(a, CAMBIO, false);
  }

  const dettoFilo = tag => crea(tag, 'detto', 'linea: ' + LINEE[stato.misura].titolo.toLowerCase());
  function filo(quali) {        // la linea piccola di una struttura, o di tutte insieme
    const pp = punti(quali), posto = 'filo ' + (quali === delGruppo ? '' : quali[0].nome), w = 150, h = 34;
    const xs = pp.map((_, i) => 2 + i * (w - 6) / (pp.length - 1 || 1));
    const t = traccia('filo', xs, w, h, x => h - 3 - x * (h - 6));
    const vai = inLinea(posto, pp, altezze(pp, stato.misura, true), t.svg, t.mostra);
    linee[posto] = k => vai(altezze(pp, k, true));
    return t.svg;
  }

  // La linea grande, con il cartello che dice ogni punto: si va da uno all'altro con il mouse, il dito o le frecce.
  // conNumeri: se la striscia ne ha, anche prima che ci sia una settimana intera
  function andamento(quali, conNumeri) {
    const pp = punti(quali), ultimo = pp.length - 1, settimane = aSettimane(), haPrima = pp.some(p => p.prima);
    if (!pp.length) {
      return crea('p', 'nota', conNumeri && settimane ? 'La linea comincia con la prima settimana intera.'
        : 'Per questo periodo non ci sono ancora numeri.');
    }
    const box = crea('div', 'linea'), titolo = conId('t-linea', crea('h2')), sotto = crea('p');
    box.tabIndex = 0;
    for (const [k, x] of [['role', 'slider'], ['aria-valuemin', 0], ['aria-valuemax', ultimo],
      ['aria-labelledby', 't-linea']]) box.setAttribute(k, x);
    // la vista di prima c'e' ancora: se la pagina si ridisegna da sola mentre si legge un cartello, resta aperto su
    // quel mese (o settimana); se nei numeri nuovi non c'e' piu' si chiude
    const aperta = vista.querySelector('.linea.segue');
    const letto = aperta && viste.linea.quali.split(',')[aperta.getAttribute('aria-valuenow')];
    let v, qui = pp.findIndex(p => p.quale === letto), geo;
    if (qui < 0) qui = ultimo;
    else box.classList.add('segue');

    const intesta = k => {
      const ce = q => pp.some(p => p[q] && LINEE[k].di(p[q]) !== null), [su, giu] = MISURE[k].verso > 0
        ? ['Sopra', 'sotto'] : ['Sotto', 'sopra'];
      titolo.textContent = LINEE[k].titolo;
      sotto.textContent = !ce('ora') ? 'Non ci sono numeri da mostrare.'
        : (settimane ? 'Settimana per settimana' : 'Mese per mese')
          + (LINEE[k].media ? ', in media nei giorni aperti' : '') + '.' + (ce('prima')
          ? ' ' + su + ' la linea di un anno prima è meglio (verde), ' + giu + ' è peggio (rosso).' : '');
    };

    const delPunto = i => {     // quello che dice un punto, per il cartello e per chi ascolta la pagina
      const p = pp[i], k = stato.misura, m = LINEE[k], o = m.di(p.ora), a = p.prima && m.di(p.prima);
      const g = p.ora.giorni_aperti, scrivi = MISURE[k].scrivi, conta = k === 'visite' ? visite : scrivi;
      // due medie al giorno si confrontano senza dividere: le visite di adesso per i giorni di un anno prima, e
      // viceversa
      const c = o === null || a === null ? null : !m.media ? crescita(p.ora, p.prima, k)
        : crescita({[k]: p.ora[k] * p.prima.giorni_aperti}, {[k]: p.prima[k] * g}, k);
      return {p: p, m: m, o: o, a: a, c: c, suGiorni: m.media ? 'a parità di giorni' : '',
        quanti: o === null ? (g ? 'nessun numero' : 'nessun giorno aperto')
          : m.media ? conta(p.ora[k]) + ' in ' + aperti(g) : '',
        altri: m.media && a !== null ? 'un anno prima ' + scrivi(p.prima[k]) + ' in ' + p.prima.giorni_aperti : ''};
    };

    const costruisci = () => {
      const w = box.clientWidth, tel = telefono.matches, h = tel ? 224 : 300, inizio = tel ? 42 : 52;
      // a destra ci sta il piu' largo dei numeri in fondo, di ogni misura: a un milione di euro 66 px non bastano
      const p = pp[ultimo], larghi = crea('span', 'fine', ...Object.values(LINEE).flatMap(m => [p.ora, p.prima]
        .map(n => n && m.di(n)).filter(n => n !== null).map(n => crea('b', '', m.scrivi(n)))));
      box.replaceChildren(larghi);
      const destra = Math.max(tel ? 66 : 104, larghi.offsetWidth + 4);
      const b = {su: tel ? 26 : 16, giu: settimane ? 26 : 40, sx: 4, dx: destra};
      const piano = h - b.giu, y = x => piano - x * (piano - b.su);
      const xs = pp.map((_, i) => inizio + (ultimo ? i / ultimo : .5) * (w - b.dx - inizio));
      box.style.height = h + 'px';
      v = altezze(pp, stato.misura);
      const t = traccia('', xs, w, h, y), assi = sv('svg', {class: 'assi', width: w, height: h, 'aria-hidden': 'true'});
      // sotto, i nomi dei mesi che ci stanno, contando dall'ultimo; l'anno dove cambia
      const passo = Math.ceil(pp.length * (tel ? 44 : 60) / (w - b.dx));
      const scritta = (i, giu, testo) => sv('text', {x: xs[i], y: piano + giu, 'text-anchor': 'middle'}, testo);
      const mesi = pp.map((p, i) => ((ultimo - i) % passo ? null : scritta(i, 18, p.corto)));
      const visti = pp.map((_, i) => i).filter(i => mesi[i]);
      const anni = visti.filter((i, j) => pp[i].anno && (!j || pp[i].anno !== pp[visti[j - 1]].anno))
        .map(i => scritta(i, 33, pp[i].anno));
      const righe = () => sv('g', {}, ...v.righe.flatMap(([r, testo]) => [
        sv('line', {x1: b.sx, x2: w - b.dx + 14, y1: y(r), y2: y(r)}), sv('text', {x: b.sx, y: y(r) - 5}, testo)]));
      let scala = righe();
      assi.append(scala, ...mesi.filter(Boolean), ...anni);

      const mira = crea('i', 'mira'), cartello = crea('div', 'cartello'), segno = crea('i', 'punto segno');
      const segnoPrima = crea('i', 'punto prima segno'), punto = crea('i', 'punto');
      const fine = crea('span', 'fine', crea('b'), tel ? p.corto : p.qui);
      const finePrima = haPrima && crea('span', 'fine prima', crea('b'),
        tel ? p.corto + ' ' + (p.anno - 1) : 'un anno prima');
      cartello.setAttribute('aria-hidden', 'true');
      mira.style.height = piano + 'px';
      const metti = (e, x, z) => { e.style.transform = 'translate(' + x + 'px, ' + z + 'px)'; };

      const scritte = sale => {         // i due numeri in fondo alla linea
        const u = delPunto(ultimo);
        fine.firstChild.textContent = u.o === null ? (u.p.ora.giorni_aperti ? '—' : 'chiuso')
          : u.m.scrivi(sale < 1 && u.a !== null ? u.a + (u.o - u.a) * sale : u.o);
        if (finePrima && u.a !== null) finePrima.firstChild.textContent = u.m.scrivi(u.a);
      };
      // un numero in fondo, alto 34, resta fra la frase sopra e i nomi sotto. m: lo spazio in piu' che serve per due
      const dentro = (z, m) => Math.min(Math.max(z, 17 + m), piano - 14 - m);
      let salita;       // a che punto e' la salita: i due numeri in fondo salgono con lei
      // le linee e il punto in fondo; i due numeri vanno subito al loro posto: a meta' strada si coprirebbero
      const mostra = (q, sale) => {
        t.mostra(q, sale);
        punto.hidden = q.ora[ultimo] === null;
        metti(punto, xs[ultimo], y(q.ora[ultimo] ?? 0));
        if (sale !== salita) scritte(salita = sale);
        const su = y(v.ora[ultimo] ?? v.prima[ultimo] ?? 0);
        let y1 = dentro(su, 0), y2 = v.prima[ultimo] === null ? null : dentro(y(v.prima[ultimo]), 0);
        if (y2 !== null && Math.abs(y2 - y1) < 38) {
          const c = dentro((y1 + y2) / 2, 19), s = su <= y(v.prima[ultimo]) ? 19 : -19;
          y1 = c - s;
          y2 = c + s;
        }
        metti(fine, xs[ultimo] + 14, y1);
        if (finePrima) finePrima.hidden = y2 === null;
        if (y2 !== null) metti(finePrima, xs[ultimo] + 14, y2);
      };

      const segna = i => {              // il punto che si guarda: la riga, i due pallini e il cartello
        const {p: del, m, o, a, c, suGiorni, quanti, altri} = delPunto(i), largo = 226;
        qui = i;
        mesi.forEach((e, j) => e && e.classList.toggle('qui', j === i));
        metti(mira, xs[i], 0);
        segno.hidden = o === null;
        if (o !== null) metti(segno, xs[i], y(v.ora[i]));
        segnoPrima.hidden = a === null;
        if (a !== null) metti(segnoPrima, xs[i], y(v.prima[i]));
        const due = (classe, n, che) => crea('div', classe, crea('b', '', n), crea('span', '', che));
        cartello.replaceChildren(...[crea('h3', '', del.lungo), o !== null && due('', m.scrivi(o), m.unita),
          a !== null && due('prima', m.scrivi(a), 'un anno prima'),
          c && crea('p', 'riga-crescita', pillola(c), suGiorni && crea('span', '', suGiorni)),
          (quanti || altri) && crea('small', '', quanti, altri && crea('span', '', ', ' + altri))].filter(Boolean));
        if (!tel) {     // accanto al punto, in basso, dove la linea passa di rado
          const x = xs[i] + 18 + largo > xs[ultimo] + 8 ? xs[i] - 18 - largo : xs[i] + 18;
          metti(cartello, Math.max(0, x), piano - cartello.offsetHeight - 8);
        }
        box.setAttribute('aria-valuenow', i);
        box.setAttribute('aria-valuetext', del.lungo + ': ' + [o === null ? quanti : m.scrivi(o) + ' ' + m.unita,
          a !== null && 'un anno prima ' + m.scrivi(a), c && [c.testo, suGiorni].filter(Boolean).join(' '),
          o !== null && quanti, altri].filter(Boolean).join(', '));
      };

      box.replaceChildren(assi, t.svg, mira, segnoPrima, segno, cartello, ...[punto, fine, finePrima].filter(Boolean));
      geo = {xs: xs, segna: segna};
      const vai = inLinea('linea', pp, v, t.svg, mostra);
      segna(qui);       // dopo, quando i due numeri in fondo hanno gia' il loro posto: il cartello si misura
      for (const a of cartello.getAnimations()) a.finish();     // se era gia' aperto non scivola al suo posto
      linee.linea = k => {
        v = altezze(pp, k);
        intesta(k);
        scritte(1);
        segna(qui);
        const nuova = righe();
        nuova.classList.add('nuova');       // compare sfumando anche in una vista che si e' ridisegnata da sola
        scala.replaceWith(nuova);
        scala = nuova;
        vai(v);
      };
    };

    const segui = i => {
      geo.segna(i);
      void box.offsetWidth;             // misurare prima fa comparire il cartello gia' al suo posto
      box.classList.add('segue');
    };
    const vicino = e => {
      const x = e.clientX - box.getBoundingClientRect().left, lontano = i => Math.abs(geo.xs[i] - x);
      segui(geo.xs.reduce((m, _, i) => (lontano(i) < lontano(m) ? i : m), 0));
    };
    const via = () => {
      box.classList.remove('segue');
      geo.segna(ultimo);
    };
    box.onpointermove = box.onpointerdown = vicino;
    box.onblur = box.onpointercancel = via;
    box.onpointerleave = e => {         // col dito il cartello resta, finche' non si tocca altrove (pagina)
      if (e.pointerType === 'mouse') via();
    };
    box.onkeydown = e => {
      const di = {ArrowLeft: -1, ArrowRight: 1, Home: -ultimo, End: ultimo}[e.key];
      if (e.key === 'Escape') via();
      if (di === undefined) return;
      e.preventDefault();
      segui(Math.min(ultimo, Math.max(0, qui + di)));
    };
    intesta(stato.misura);
    dopo.push(costruisci);
    return crea('div', 'andamento', crea('div', 'testa', titolo, sotto), box);
  }

  function cambiaMisura(k) {
    if (k === stato.misura) return;
    stato.misura = k;
    for (const b of vista.querySelectorAll('.numero')) b.setAttribute('aria-pressed', b.dataset.misura === k);
    for (const e of vista.querySelectorAll('.detto')) e.replaceWith(dettoFilo(e.localName));
    posaLuce();
    Object.values(linee).forEach(f => f(k));
  }

  function posaLuce(ferma) {    // la luce sotto il numero premuto. ferma: ci si mette senza scivolare
    const b = vista.querySelector('.numero[aria-pressed="true"]'), l = vista.querySelector('.luce');
    l.style.transition = ferma ? 'none' : '';
    l.style.width = b.offsetWidth + 'px';
    l.style.height = b.offsetHeight + 'px';
    l.style.transform = 'translate(' + b.offsetLeft + 'px, ' + b.offsetTop + 'px)';
  }

  // fai(false) e' la versione larga, fai(true) quella stretta: la larga si misura, e se non ci sta si cambia. Con incassi
  // molto grandi, o sotto i 360 px, puo' non starci nemmeno una scheda stretta: allora i nomi delle misure si spezzano
  // (.spezza). Fino a 8 px bastano i 14 del margine di destra
  function cheCiSta(fai) {
    const larga = fai(false), esce = (quali, di) => [...quali].some(e => e.scrollWidth > e.clientWidth + di);
    dopo.push(() => {
      if (!esce(larga.querySelectorAll('.gira'), 1)) return;
      const stretta = fai(true);
      larga.replaceWith(stretta);
      stretta.classList.toggle('spezza', esce(stretta.children, 8));
    });
    return larga;
  }

  const misure = () => ['visite', 'incasso', 'non_presentati_perc', 'occupazione_perc']
    .filter(k => k !== 'incasso' || PUBBLICO === 'direzione');      // il Reparto non vede gli incassi

  // i numeri del periodo, con la crescita su un anno fa e sul periodo prima, e la linea di quello premuto. La prima
  // volta partono da quelli di un anno fa
  function numeri(p, quali) {
    const w = parole(p), cosa = {visite: p.ora.visite === 1 ? 'visita fatta' : 'visite fatte', incasso: 'incassati'};
    const base = p.anno || p.prima;
    const uno = k => {
      const e = numero('numero', k, MISURE[k].scrivi(p.ora[k]), cosa[k] || MISURE[k].nome.toLowerCase(),
        [crescita(p.ora, p.anno, k), w.anno], [crescita(p.ora, p.prima, k), w.breve]);
      cheScorre(e.firstChild, k, p.ora[k], n => MISURE[k].scrivi(k === 'visite' ? Math.round(n) : n), base && base[k]);
      return e;
    };
    dopo.push(() => posaLuce(true));
    return conId('striscia', crea('section', 'scheda crescente',
      crea('p', 'invito', 'Premi un numero per vedere la sua linea.'),
      crea('div', 'numeri', crea('i', 'luce'), ...misure().map(uno)),
      andamento(quali, misure().some(k => p.ora[k]))));
  }

  // La crescita di ogni struttura e, nella versione larga, di tutte insieme, con la loro linea piccola. righe: [{nome,
  // errori, st, p}], p null se la struttura e' fuori dalle somme; tutte: p di tutte insieme
  function tabellaCrescita(righe, tutte, stretto) {
    const righeTutte = righe.length < 2 ? righe
      : righe.concat({nome: 'Tutte insieme', errori: [], p: tutte, totale: true});
    const con = righeTutte.filter(r => r.p), prima = con.find(r => r.p.prima), haAnno = con.some(r => r.p.anno);
    const w = parole((prima || con[0]).p), colonne = 1 + Boolean(prima) + haAnno;       // se almeno una ce l'ha
    const testa = taglio => [th('adesso', taglio), prima && th(w.prima), haAnno && th(w.anno)];
    const celle = (p, k, taglio) => {
      const suPrima = crescita(p.ora, p.prima, k), suAnno = crescita(p.ora, p.anno, k);
      return [td('v' + taglio, MISURE[k].scrivi(p.ora[k])),
        prima && td('', pillola(suPrima, !haAnno, true), suPrima && crea('small', '', suPrima.diffTesto)),
        haAnno && td('', pillola(suAnno, true, true), suAnno && crea('small', '', suAnno.diffTesto))];
    };
    if (stretto) {
      const conFilo = (r, s) => {
        s.firstChild.append(crea('div', '', filo([r.st]), dettoFilo('p')));
        return s;
      };
      // di chi ha cominciato in questo mese i giorni aperti sono quelli della sua riga dei mesi
      const suoi = r => (aMesi() && mesiDi([r.st]).find(m => m.mese === meseDi(r.x)) || r.p).ora.giorni_aperti;
      return conId('crescita', crea('div', 'schede-strutture', ...righe.map(r => (r.p
        ? conFilo(r, scheda(isola(r.nome), giorniDiversi(r.p) || aperti(suoi(r)),
          tabella('', [isola(r.nome), ': la crescita'], [tr('', td(''), ...testa(''))],
            misure().map(k => tr('', th(MISURE[k].nome), ...celle(r.p, k, ''))))))
        : scheda(isola(r.nome), perche(r, 'del periodo'))))));
    }
    const diversi = con.map(r => giorniDiversi(r.p)), uguali = new Set(diversi).size === 1;
    // un nome porta a quella struttura, con il fuoco sul titolo
    const nome = r => (r.totale ? r.nome : righe.length < 2 ? isola(r.nome) : bottone('apri', () => {
      scegli('filtro', r.nome);
      document.getElementById('titolo').focus({preventScroll: true});
    }, isola(r.nome)));
    const classe = r => (r.totale ? 'totale' : r.nome === stato.filtro ? 'scelta' : '');
    const riga = r => (!r.p ? rigaSenza(classe(r), nome(r), perche(r, 'del periodo'), colonne * misure().length)
      : tr(classe(r), crea('th', '', nome(r), filo(r.totale ? delGruppo : [r.st]),
        !uguali && giorniDiversi(r.p) && crea('small', '', giorniDiversi(r.p))),
      ...misure().flatMap(k => celle(r.p, k, ' taglio'))));
    const quando = maiuscola(w.ora) + (uguali && diversi[0] ? ' · ' + diversi[0]
      : stato.scheda === 'mese' && colonne > 1 ? ', confrontato con gli stessi giorni' : '');
    return conId('crescita', scheda('La crescita, struttura per struttura', quando,
      crea('div', 'gira', tabella('crescita', 'La crescita di ogni struttura',
        [tr('', td(''), ...misure().map(k => th(MISURE[k].nome, 'centro taglio', colonne))),
          tr('poi', crea('th', '', 'Struttura', dettoFilo('small')), ...misure().flatMap(() => testa('taglio')))],
        righeTutte.map(riga)))));
  }

  // Le schede sotto la crescita. quali: le strutture che si guardano, con la loro parte dello storico (st) e, in un
  // periodo, con i suoi numeri (x come arrivano, p per la pagina)

  function parteMesi(quali, stretto) {          // gli ultimi 13 mesi, dal piu' nuovo
    const mesi = mesiDi(quali.map(r => r.st)), somme = mesi.map(m => m.soli), righe = mesi.slice(-13).reverse();
    const ultimo = mesi.length - 1, adesso = mesi[ultimo], fine = data(adesso.soli.a), finito = eFinito(adesso.soli);
    const due = ['visite', PUBBLICO === 'direzione' ? 'incasso' : 'occupazione_perc'];
    const conAnno = due.filter(k => !stretto && righe.some(r => crescita(r.ora, r.anno, k)));
    const taglio = k => (k === 'visite' ? '' : 'taglio');
    const punti = k => (MISURE[k].punti ? 'punti ' : '');       // nella testa: in ogni riga la larga non ci starebbe
    const nome = m => maiuscola(data(m.da).m) + (data(m.da).a === fine.a ? '' : ' ' + data(m.da).a);
    const quando = (m, k) => (!m.giorni_aperti ? 'chiuso'
      : !k && !finito ? (fine.g === 1 ? 'solo il 1°' : 'fino ' + articolo('a', fine.g))
        : data(m.da).g > 1 ? articolo('da', data(m.da).g) : aperti(m.giorni_aperti));
    const celle = (r, k) => {
      const prima = crescita(r.ora, r.prima, k), anno = conAnno.includes(k);
      return [td('v ' + taglio(k), MISURE[k].scrivi(r.ora[k]), stretto && crea('small', '', pillola(prima))),
        !stretto && td('', pillola(prima, !anno, true)),
        anno && td('', pillola(crescita(r.ora, r.anno, k), true, true))];
    };
    // il piu' vecchio con cui la tabella si confronta, e chi in uno di quei mesi manca
    const inizio = Math.max(0, ultimo - (conAnno.length ? 24 : 13)), primo = somme[inizio];
    const manca = quali.flatMap((r, i) => {
      const dal = r.st.mesi.length ? r.st.mesi[0].da : '';
      const chiusi = somme.filter((m, k) => k >= inizio && m.giorni_aperti && mesi[k].blocchi[i]
        && !lavora(mesi[k].blocchi[i]));
      // la prima riga con i suoi incassi, che sono del mese o del periodo: solo se viene dopo il primo mese che ha, e
      // prima c'erano quelli di un'altra
      const soldi = [...r.st.mesi.filter(m => m.incassato), ...['mese', 'mese_scorso'].map(k => periodo(r.st, k))
        .filter(x => x && x.incassi_metodo)].map(meseDi).sort()[0];
      const altre = soldi > dal.slice(0, 7)
        && mesi.some((m, k) => k >= inizio && m.mese < soldi && m.ora.pagamenti !== null);
      return [dal > primo.da && ' ha numeri ' + articolo('da', dataIntera(dal)),
        altre && ' ha gli incassi da ' + data(soldi).m + ' ' + data(soldi).a,
        chiusi.length > 0 && ' non ha aperto in ' + chiusi.map(m => nome(m).toLowerCase()).join(' e in ')]
        .filter(Boolean).map(x => [isola(r.nome), x]);
    });
    const note = [
      !finito && nome(somme[ultimo]) + ' non è finito' + (!adesso.prima && !adesso.anno ? '.' : ': è confrontato con '
        + (fine.g === 1 ? 'il primo giorno' : 'i primi ' + fine.g + ' giorni') + ' degli altri mesi.'),
      !primo.da.endsWith('-01') && nome(primo) + ' comincia ' + articolo('da', data(primo.da).g)
        + ': non si confronta con un mese intero.',
      manca.length > 0 && ['Un mese si confronta solo con le stesse strutture: ',
        ...manca.flatMap((x, i) => [i > 0 && ', ', ...x]), '.'],
      stretto && 'Sotto ogni numero, la crescita sul mese prima.'].filter(Boolean);
    const cosa = 'Visite e ' + MISURE[due[1]].nome.toLowerCase();
    return conId('mesi', scheda('Mese per mese',
      crea('span', '', cosa + ' di ', diTutte() ? 'tutte le strutture' : nomeChi()),
      crea('div', 'gira', tabella('mesi', cosa + ' mese per mese',
        [tr('', th('Mese'), !stretto && th('Giorni aperti'), ...due.flatMap(k => [th(MISURE[k].nome, taglio(k)),
          !stretto && th(punti(k) + 'sul mese prima'), conAnno.includes(k) && th(punti(k) + 'su un anno\u00a0fa')]))],
        righe.map((r, i) => tr('', crea('th', '', nome(r.ora), stretto && crea('small', '', quando(r.ora, i))),
          !stretto && td('', r.ora.giorni_aperti ? num(r.ora.giorni_aperti) : 'chiuso'),
          ...due.flatMap(k => celle(r, k)))))),
      note.length > 0 && crea('p', 'nota', ...note.flatMap((n, i) => [i > 0 && ' '].concat(n)))));
  }

  // gli incassi al centesimo, e in quanti pagamenti
  const incassati = n => td('v', alCentesimo(n.incasso), crea('small', '', pagamenti(n.pagamenti)));

  const SETTE = [0, 1, 2, 3, 4, 5, 6];
  let ogniGiorno = false;       // «I numeri di ogni giorno» resta aperto anche quando la vista si rifa'
  // Le ultime 7 settimane; con p, da aprire, ogni giorno di quel periodo (in Oggi non c'e' un periodo)
  // anche: i nomi di chi conta qui e non nei totali di oggi
  function parteGiorni(quali, p, anche = []) {
    // per data, un blocco per struttura: ogni giorno da quando ha cominciato e, prima, quelli che hanno qualcosa, che
    // contano anche nella striscia. Gli incassi solo da quando segna i pagamenti, o di un giorno che ne ha
    const giorni = new Map();
    for (const {st} of quali) {
      const cassa = PUBBLICO === 'direzione' && cassaDa(st);
      for (const g of st.giorni) {
        if (!cominciata(st, g) && !haQualcosa(g)) continue;
        giorni.set(g.data, (giorni.get(g.data) || []).concat({appuntamenti: g.appuntamenti,
          ...(cassa && (pagato(g) || g.data >= cassa) && {incassato: g.incassi})}));
      }
    }
    const date = [...giorni.keys()].sort(), ultima = date[date.length - 1];
    if (!ultima) return null;
    const primo = quali[0].st.giorni[0].data;
    const lunedi = spostato(ultima, -((GIORNI.indexOf(nomeGiorno(ultima)) + 6) % 7));
    // via la settimana cominciata prima dei giorni del pacchetto, che avrebbe il totale di un pezzo, e quelle di cui
    // c'e' solo una domenica senza visite
    const settimane = SETTE.map(n => spostato(lunedi, -7 * n)).filter(inizio => inizio >= primo).map(inizio => {
      const blocchi = SETTE.map(g => giorni.get(spostato(inizio, g)));
      return {inizio: data(inizio), blocchi: blocchi, visite: blocchi.map(b => b && somma(b).visite)};
    }).filter(s => s.visite.some((n, g) => n !== undefined && (n || g < 6)));
    const quanti = settimane.some(s => s.visite[6]) ? 7 : 6;        // la domenica solo se ci sono visite
    const massimo = Math.max(...settimane.flatMap(s => s.visite.map(n => n || 0)));
    const livello = n => 'n' + (n ? Math.min(4, 1 + Math.floor(3.999 * n / massimo)) : 0);
    const righe = p ? date.filter(d => d >= p.ora.da && d <= p.ora.a).reverse() : [];
    if (!settimane.length && !righe.length) return null;
    const dettagli = righe.length > 0 && crea('details', '', crea('summary', 'nota', 'I numeri di ogni giorno'),
      crea('div', 'gira', tabella('mesi altro', 'I numeri di ogni giorno',
        [tr('', th('Giorno'), th('Visite'), th('Non presentati'), PUBBLICO === 'direzione' && th('Incassato'))],
        righe.map(d => {
          const n = somma(giorni.get(d));
          return tr('', th(nomeGiorno(d).slice(0, 3) + ' ' + dataCorta(d)), td('v', num(n.visite)),
            td('', num(n.non_presentati)),
            PUBBLICO === 'direzione' && (n.pagamenti === null ? td('v', '—') : incassati(n)));
        }))));
    if (dettagli) {
      dettagli.open = ogniGiorno;
      dettagli.addEventListener('toggle', () => { ogniGiorno = dettagli.open; });
    }
    return conId('giorni', scheda('Giorno per giorno', crea('span', '', 'Le visite, settimana per settimana',
      anche.length > 0 && ', anche di ', ...elenco(anche)),
      settimane.length > 0 && crea('div', 'giorni gira', tabella('', 'Visite di ogni giorno',
        [tr('', th('dal'), ...SETTE.slice(0, quanti).map(g => th(GIORNI[(g + 1) % 7].slice(0, 3))), th('totale'))],
        settimane.map(s => tr('', th(s.inizio.g + ' ' + s.inizio.m.slice(0, 3)),
          ...s.visite.slice(0, quanti).map(n => (n === undefined ? td('')
            : td('', crea('span', livello(n), n === 0 ? '–' : num(n))))),
          td('', num(somma(s.blocchi.flatMap(b => b || [])).visite)))))), dettagli));
  }

  function parteAltro(p) {
    const w = parole(p);
    return conId('altri', scheda('Altri numeri', maiuscola(w.ora), crea('div', 'gira',
      tabella('mesi altro', 'Altri numeri',
        [tr('', th('Che cosa'), th('adesso'), p.prima && th(w.prima), p.anno && th(w.anno))],
        ['interventi', 'mezze_senza_medico', 'disdetti'].map(k => tr('', th(MISURE[k].nome),
          td('v', MISURE[k].scrivi(p.ora[k])), p.prima && td('', pillola(crescita(p.ora, p.prima, k), !p.anno)),
          p.anno && td('', pillola(crescita(p.ora, p.anno, k), true))))))));
  }

  const NOMI_METODI = {contanti: 'Contanti', pos: 'POS / carta', bonifico: 'Bonifico', assegno: 'Assegno',
    altro: 'Altro'};
  function partePagati(x, p) {          // solo per la Direzione. x: il blocco del periodo p, con ogni modo di pagamento
    const righe = METODI.filter(m => x.incassi_metodo && x.incassi_metodo[m].numero).map(m => {
      const n = numeriDi({...x, incassi_metodo: {[m]: x.incassi_metodo[m]}});
      const parte = percentuale(n.incasso, p.ora.incasso);
      return tr('', th(NOMI_METODI[m]), incassati(n), td('', conBarra(parte, perc(parte))));
    });
    return conId('pagati', scheda('Come hanno pagato', maiuscola(parole(p).ora), righe.length
      ? crea('div', 'gira', tabella('mesi altro', 'Come hanno pagato',
        [tr('', th('Modo di pagamento'), th('Incassato'), th('Parte del totale'))],
        righe.concat(tr('totale', th('Totale'), incassati(p.ora), td('')))))
      : crea('p', 'nota', 'nessun pagamento nel periodo')));
  }

  function parteStanze(quali, stretto) {        // una per una, nell'ordine del pacchetto: mai sommate
    const w = parole((quali.find(r => r.p.prima) || quali[0]).p);
    const nel = (b, nome) => {          // i numeri di una stanza in un blocco; null se li' non c'era
      const s = b && b.stanze.find(x => x.nome === nome);
      return s ? numeriDi({...s, giorni_aperti: b.giorni_aperti}) : null;
    };
    const gruppi = quali.filter(r => r.x.stanze.length).map(r => ({nome: r.nome, stanze: r.x.stanze.map(s => ({
      nome: s.nome, ora: nel(r.x, s.nome), prima: nel(r.x.prima, s.nome), anno: nel(r.x.anno, s.nome)}))}));
    // le colonne dei confronti che almeno una stanza ha; l'ultima e' quella in evidenza
    const basi = ['prima', 'anno'].filter(b => gruppi.some(g => g.stanze.some(s => s[b])));
    const piena = basi[basi.length - 1], larghe = stretto ? [] : basi;
    const celle = (s, k, classe, scritta) => [td(classe, scritta,
      stretto && piena && crea('small', '', pillola(crescita(s.ora, s[piena], k)))),
    ...larghe.map(b => td('', pillola(crescita(s.ora, s[b], k), b === piena)))];
    const riga = s => tr('', th(s.nome), ...celle(s, 'visite', 'v', num(s.ora.visite)),
      ...(stretto ? celle(s, 'occupazione_perc', 'v', perc(s.ora.occupazione_perc))
        : celle(s, 'occupazione_perc', 'v taglio', conBarra(s.ora.occupazione_perc, perc(s.ora.occupazione_perc)))),
      !stretto && td('', num(s.ora.mezze_senza_medico) + ' su ' + num(s.ora.mezze)));
    return conId('stanze', scheda('Le stanze', maiuscola(w.ora) + ', quante visite e quanto sono state occupate'
      + (stretto && piena ? '; sotto, la crescita ' + w[piena] : ''),
      crea('div', 'gira', tabella('stanze', 'La crescita di ogni stanza',
        [tr('', th('Stanza'), th('Visite'), ...larghe.map(b => th(w[b])), th('Occupazione', stretto ? '' : 'taglio'),
          ...larghe.map(b => th(w[b])), !stretto && th('Mezze giornate senza medico'))],
        ...gruppi.map(g => [diTutte() && tr('blocco', th(isola(g.nome), '', stretto ? 3 : 4 + 2 * basi.length)),
          ...g.stanze.map(riga)])))));
  }

  // ------------------------------------------------------------------ il ritmo e i ritardi (solo su GitHub Pages)
  // Il programma manda «oggi» ogni mezz'ora e lo storico una volta al giorno, e in ognuno scrive quando manda il
  // prossimo. Le ore sono dell'orologio italiano: si confrontano come minuti, contati come se fossero UTC
  const OROLOGIO = new Intl.DateTimeFormat('it-IT', {timeZone: 'Europe/Rome', year: 'numeric', month: '2-digit',
    day: '2-digit', hour: '2-digit', minute: '2-digit', hourCycle: 'h23'});
  const minuti = ora => Date.parse(ora + 'Z') / 6e4;
  // shortcut: nell'ora del cambio d'ora i confronti sbagliano di 60 minuti; se dà fastidio, mandare anche lo scarto
  // dall'UTC.
  function minutiAdesso() {
    const x = Object.fromEntries(OROLOGIO.formatToParts(new Date()).map(y => [y.type, y.value]));
    return minuti(x.year + '-' + x.month + '-' + x.day + 'T' + x.hour + ':' + x.minute);
  }
  // minuti dopo l'ora del prossimo invio: da li' una struttura e' in ritardo, poi e' ferma. FUTURO: di quanto un
  // orologio puo' essere avanti senza che si dica
  const TARDI = 15, FERMA = 120, FUTURO = 10;
  // prossima: i minuti da cui un pacchetto si rilegge. visto: l'ora del pacchetto piu' nuovo gia' visto, se l'ultimo
  // letto e' piu' vecchio. toni: come stava ogni struttura l'ultima volta che si e' vista in Oggi
  const prossima = {oggi: 0, storico: 0}, visto = {oggi: null, storico: null}, toni = new Map();
  let tonoOra = '', disegnata = '';         // il colore del punto accanto all'ora dei dati, e la firma della vista
  let ultimoGiro = Date.now();              // non in ora italiana: a ottobre torna indietro con l'orologio giusto
  // diRado: due ore dopo il prossimo invio. Da li' si riprova ogni 10 minuti e non 2: GitHub ha un limite che non dice
  const diRado = {oggi: Infinity, storico: Infinity}, passo = tipo => (minutiAdesso() > diRado[tipo] ? 10 : 2);
  // l'ultima lettura di «oggi» non e' riuscita, o ha dato una copia piu' vecchia di quella gia' vista: se una struttura
  // si e' fermata non si sa, si sa solo di quando sono i suoi numeri
  const nonSiSa = () => stato.rete.oggi || visto.oggi !== null;

  const oraDi = ora => Number(ora.slice(11, 13)) + ':' + ora.slice(14, 16);
  // «10:30», e di un altro giorno «20:30 del 10/12»
  const quandoDi = ora => oraDi(ora)
    + (ora.slice(0, 10) === oggiItaliano() ? '' : ' ' + articolo('de', dataCorta(ora.slice(0, 10))));

  // Una struttura che il giorno di p aveva finito, o non mandava: le manca al piu' l'ultimo invio, che parte fino a
  // mezz'ora dopo la chiusura, a PC magari gia' spento. Non si e' fermata
  const avevaFinito = (st, p) => st.fine_giornata === null || p.prossimo === null
    || minuti(st.fine_giornata) <= minuti(p.prossimo) + FERMA;

  // L'invio che si aspetta da una struttura nei giorni dopo quello di p: il prossimo di p. Ma se aveva finito, e manca
  // solo l'ultimo di quel giorno, il primo del giorno in cui si manda di nuovo: lo dice lo storico di quel giorno o, se
  // ce n'e' gia' uno piu' nuovo, e' l'invio che l'ha portato. null: non si aspetta niente, o lo storico deve arrivare
  function atteso(st, p) {
    const giorno = v => v && v.slice(0, 10), suo = giorno(p.creato), s = mostrabile('storico');
    if (giorno(p.prossimo) !== suo || !avevaFinito(st, p)) return p.prossimo;
    if (s && giorno(s.creato) >= suo) return giorno(s.creato) === suo ? s.prossimo : s.creato;
    return !stato.dati.storico || stato.rete.storico || haDormito('storico') ? null : p.prossimo;
  }

  // Come sta a quest'ora una struttura di «oggi»: che cosa dice la sua pastiglia, e di che colore; null se non c'e'
  // niente da dire. Vale il primo caso: chi si era fermato prima della fine della giornata resta fermo
  function comeSta(st, p) {
    const ora = minutiAdesso(), oggi = oggiItaliano(), diOggi = p.creato.slice(0, 10) === oggi;
    const prossimo = diOggi ? p.prossimo : atteso(st, p);
    const ritardo = prossimo === null ? -Infinity : ora - minuti(prossimo);
    const ferma = {tono: 'grave', testo: (nonSiSa() ? 'dati delle ' : 'ferma dalle ') + quandoDi(p.creato)};
    if (!diOggi) {
      if (ritardo > FERMA) return ferma;
      const niente = 'nessun dato di oggi';
      if (ritardo > TARDI) return {tono: 'sabbia', testo: niente + ' · in ritardo: dati delle ' + quandoDi(p.creato)};
      if (prossimo === null) return {tono: '', testo: niente};
      const g = prossimo.slice(0, 10);
      return {tono: '', testo: niente + ' · primo invio atteso '
        + (g === oggi ? '' : nomeGiorno(g) + ' ' + dataCorta(g) + ' ') + 'alle ' + oraDi(prossimo)};
    }
    if (st.fine_giornata === null) return null;         // oggi non manda: niente da aspettare
    if (ora >= minuti(st.fine_giornata) && avevaFinito(st, p)) {
      return {tono: 'finita', testo: 'giornata finita · ultimi dati delle ' + oraDi(p.creato)};
    }
    if (ritardo > FERMA) return ferma;
    return ritardo > TARDI ? {tono: 'sabbia', testo: 'in ritardo: dati delle ' + oraDi(p.creato)} : null;
  }

  const pastiglia = come => crea('span', 'pastiglia ' + come.tono, come.testo);
  const conPastiglia = r => (r.come ? crea('span', '', isola(r.nome), pastiglia(r.come)) : isola(r.nome));
  const nonMandano = (righe, p) => [...elenco(righe.map(r => r.nome)), (righe.length > 1 ? ' non mandano' : ' non manda')
    + ' dalle ' + quandoDi(p.creato)];

  // La testa di Oggi con quello che si sa a quest'ora: di una struttura sola la pastiglia, sotto il titolo; di piu' di
  // una, nella riga piccola, chi e' fuori dalla somma, e perche', poi chi e' in ritardo
  function conRitardi(testa, righe, sommate) {
    if (righe.length === 1 && righe[0].come) testa.querySelector('h1').after(pastiglia(righe[0].come));
    if (!PAGES || righe.length < 2) return testa;
    const fuori = righe.filter(r => !sommate.includes(r)).flatMap((r, i) => [i ? ', ' : 'senza ', isola(r.nome),
      ': ' + (!r.diOggi ? perche(r, 'di oggi') : nonSiSa() ? 'dati vecchi' : 'ferma')]);
    const tardi = elenco(sommate.filter(r => r.come && r.come.tono === 'sabbia').map(r => r.nome));
    if (fuori.length || tardi.length) {
      testa.firstChild.append(crea('span', '', ' (', ...fuori, fuori.length > 0 && tardi.length > 0 && '; ', ...tardi,
        tardi.length > 0 && ' in ritardo', ')'));
    }
    return testa;
  }

  // Oggi senza nessun numero: i nomi, ognuno con il suo perche'
  const soloNomi = righe => conId('oggi', scheda('Struttura per struttura', '', tabella('mesi nomi',
    'Oggi, struttura per struttura', [tr('', th('Struttura'))], righe.map(r => tr('', th(conPastiglia(r.come ? r
      : {nome: r.nome, come: {tono: 'grave', testo: perche(r, 'di oggi')}})))))));

  // Per chi ascolta: una struttura che da quando si guarda va in ritardo, o si ferma, si dice una volta sola
  // Se non si sa se e' ferma si dice con la prima lettura che riesce. La riga resta finche' e' vera
  let detta = null, nomiDetti = [], oraDetta = '';
  function annuncia(righe, p) {
    const tono = r => (r.come && r.come.tono === 'grave' && nonSiSa() ? toni.get(r.nome) : r.come && r.come.tono);
    const nuove = t => righe.filter(r => tono(r) === t && toni.has(r.nome) && toni.get(r.nome) !== t);
    const ferme = nuove('grave'), tardi = nuove('sabbia');
    righe.forEach(r => toni.set(r.nome, tono(r)));
    const frasi = [ferme.length > 0 && nonMandano(ferme, p), tardi.length > 0
      && [...elenco(tardi.map(r => r.nome)), ' in ritardo: dati delle ' + quandoDi(p.creato)]].filter(Boolean);
    if (frasi.length) {
      detta = crea('span', '', ...frasi.flatMap((f, i) => (i ? ['. ', ...f] : f)));
      nomiDetti = ferme.concat(tardi).map(r => r.nome);
      oraDetta = p.creato;
      cornice.detto.replaceChildren(detta);
    } else if (detta && (oraDetta !== p.creato || !righe.some(r => nomiDetti.includes(r.nome)
      && (tono(r) === 'sabbia' || (tono(r) === 'grave' && !nonSiSa()))))) {
      detta.remove();           // se intanto ha scritto scegli, detta non e' gia' piu' nella pagina
    }
  }

  // il punto in Oggi: grigio solo se hanno finito tutte quelle che oggi mandano
  function tonoDi(righe) {
    const ce = tono => righe.some(r => r.come && r.come.tono === tono);
    if (ce('grave') || ce('sabbia')) return ce('grave') ? 'grave' : 'sabbia';
    return ce('finita') && righe.every(r => r.come || r.st.fine_giornata === null) ? 'finita' : '';
  }

  // il pacchetto che la pagina ha adesso, se si puo' mostrare
  function mostrabile(tipo) {
    const p = stato.dati[tipo] && stato.dati[tipo].pacchetto;
    return pacchettoDaMostrare(p, tipo) ? p : null;
  }

  function storicoVecchio() {
    const p = PAGES && mostrabile('storico');
    return p && p.creato.slice(0, 10) !== oggiItaliano();
  }

  // La pagina ha dormito (il telefono spento, il PC sospeso): quello che ha e' in ritardo, e finche' non lo rilegge non
  // si sa se qualcuno si e' fermato. A pagina sveglia, invece, una lettura comincia al piu' un minuto dopo la sua ora
  function haDormito(tipo) {
    const p = PAGES && mostrabile(tipo), ora = minutiAdesso();
    return p && p.prossimo && ora > prossima[tipo] + 1 && ora > minuti(p.prossimo) + TARDI;
  }

  function noteDelTempo(tipo) {       // sopra la striscia, in sabbia
    if (!PAGES) return [];
    const p = mostrabile(tipo), ora = minutiAdesso();
    return [visto[tipo] && 'in attesa di dati più nuovi di quelli delle ' + quandoDi(visto[tipo]),
      p && minuti(p.creato) > ora + FUTURO && 'l\'ora di questi dati è nel futuro: l\'orologio di questo dispositivo, o '
        + 'del PC che li manda, è sbagliato',
      p && tipo === 'storico' && p.prossimo && ora > minuti(p.prossimo) + FERMA && !haDormito(tipo)
        && 'settimana e mese fermi a ' + dataCorta(spostato(p.creato.slice(0, 10), -1))].filter(Boolean);
  }

  // Quello che la vista dice oltre ai numeri, e che cambia con l'ora o con una lettura che non ne porta di nuovi. Con la
  // stessa firma e gli stessi numeri la vista non si rifa'
  function firma() {
    const tipo = fonte(), p = mostrabile(tipo);
    return JSON.stringify([oggiItaliano(), stato.rete[tipo], p && p.creato.slice(0, 10), noteDelTempo(tipo),
      PAGES && p && tipo === 'oggi' && (haDormito(tipo)
        || p.strutture.map((st, i) => !erroriStruttura(st, i).length && comeSta(st, p)))]);
  }

  // i numeri sono gli stessi: la vista si rifa' se deve dire altro, se no cambia al piu' l'ora in alto
  function rifai() {
    if (firma() !== disegnata) ridisegna();
    else if (fonte() === 'oggi' && !cornice.ore[0].hidden) {
      mettiOra('dati delle ', oraDi(stato.dati.oggi.pacchetto.creato));
    }
  }

  // Una lettura arrivata: decide quando fare la prossima, e se prende il posto dei numeri di prima. Una copia piu'
  // vecchia dell'ultima che questo browser ha mostrato no: restano quelli di prima o, a pagina appena aperta, nessuno
  function accogli(tipo, letto) {
    const ora = minutiAdesso(), p = letto.pacchetto, prima = mostrabile(tipo);
    prossima[tipo] = ora + passo(tipo);
    if (letto.rete) return;
    visto[tipo] = null;
    if (!pacchettoDaMostrare(p, tipo)) {
      stato.dati[tipo] = letto;
      return;
    }
    // un'ora che deve ancora venire non si ricorda: poi i dati giusti sembrerebbero tutti vecchi
    const buona = v => oraVera(v) && minuti(v) <= ora + FUTURO, posto = 'cruscotto-visto-' + PUBBLICO + '-' + tipo;
    let ricordo = null;
    try {
      ricordo = localStorage.getItem(posto);
    } catch (e) {               // senza localStorage vale quello che si vede
    }
    const ultima = [ricordo, prima && prima.creato].filter(buona).sort().pop();
    if (ultima && p.creato < ultima) {
      visto[tipo] = ultima;
      prossima[tipo] = ora + 2;         // anche con numeri di ore fa: di piu' nuovi ce ne sono
      if (!prima) stato.dati[tipo] = null;
      return;
    }
    // «oggi» con gli stessi dati non aspetta: dopo «Manda adesso» GitHub puo' dare ancora la copia di prima
    const aspetta = p.prossimo && (tipo === 'storico' || !prima || prima.creato !== p.creato)
      && buona(p.creato);       // nel futuro no: con un orologio indietro si aspetterebbe troppo
    diRado[tipo] = p.prossimo ? minuti(p.prossimo) + FERMA : Infinity;
    prossima[tipo] = Math.max(aspetta ? minuti(p.prossimo) + 1 : 0, ora + passo(tipo));
    stato.dati[tipo] = letto;
    try {
      if (buona(p.creato)) localStorage.setItem(posto, p.creato);
    } catch (e) {
    }
  }

  // ogni 30 secondi e, con torna, quando la pagina torna in primo piano: li' bastano 2 minuti dall'ultima lettura
  function controllo(torna) {
    const ora = minutiAdesso(), tocca = tipo => ora >= prossima[tipo] - (torna ? passo(tipo) - 2 : 0);
    if (Date.now() < ultimoGiro) prossima.oggi = prossima.storico = ora;        // era avanti, e si e' corretto
    ultimoGiro = Date.now();
    if (tocca('oggi') || tocca('storico')) aggiorna(tocca('storico'), tocca('oggi'));
    else rifai();
  }

  // ------------------------------------------------------------------ la vista Oggi
  function conBarra(parte, scritta) {       // la barra non ha testo: il numero e' accanto
    if (parte === null) return crea('span', 'cifra', scritta);
    const b = crea('span', 'barra', crea('i'));
    b.firstChild.style.width = parte + '%';         // dal codice (CSSOM): la CSP vieta solo l'attributo style
    return crea('span', '', b, crea('span', 'cifra', scritta));
  }

  function vistaOggi(p, storico) {
    if (!pacchettoDaMostrare(p, 'oggi')) return nonValidi();
    const oggi = oggiItaliano(), giorno = nomeGiorno(oggi), setteGiorniFa = spostato(oggi, -7);
    const scorso = giorno + (giorno === 'domenica' ? ' scorsa' : ' scorso');
    const tutte = p.strutture.map((st, i) => {
      const nome = nomeStruttura(st, i), errori = erroriStruttura(st, i);
      // lo stesso giorno della settimana prima sta nello storico: null finche' non arriva, o se quel giorno manca
      const s = (storico || []).find(r => r.nome === nome && !r.errori.length);
      const g = s && s.st.giorni.find(x => x.data === setteGiorniFa);
      return {st: st, nome: nome, errori: errori, diOggi: !errori.length && st.giorno === oggi
        && (!PAGES || p.creato.slice(0, 10) === oggi), storico: s,
        prima: g ? g.appuntamenti.totale : null, come: PAGES && !errori.length ? comeSta(st, p) : null};
    });
    menuStrutture(tutte.map(r => r.nome));
    const righe = tutte.filter(r => stato.filtro === null || r.nome === stato.filtro);
    // quelle ferme si vedono, ma restano fuori dalla somma
    const conNumeri = righe.filter(r => r.diOggi), ferme = righe.filter(r => r.come && r.come.tono === 'grave');
    const diOggi = righe.length > 1 ? conNumeri.filter(r => !ferme.includes(r)) : conNumeri;
    const rosse = righe.filter(r => r.errori.length).map(notaNonValida)
      .concat(ferme.length && !nonSiSa() ? nota('grave', ...nonMandano(ferme, p)) : []);
    const titolo = maiuscola(giorno) + ' ' + dataIntera(oggi);
    annuncia(righe, p);
    if (!conNumeri.length && righe.some(r => r.come)) {
      return [conRitardi(testata(titolo), righe, []), ...rosse, righe.length > 1 && soloNomi(righe)];
    }
    if (!conNumeri.length) {       // di una struttura con errori basta la sua nota
      const testo = righe.some(r => !r.errori.length) ? 'nessun dato di oggi'
        : (stato.filtro === null || !righe.length) && 'nessuna struttura da sommare';
      return [testata(titolo), ...rosse, testo && nota('', testo)];
    }
    disegni += 1;
    tonoOra = tonoDi(conNumeri);
    mettiOra('dati delle ', oraDi(p.creato));

    const somma = sommaOggi(diOggi.map(r => r.st)), t = somma.stati;
    // il confronto di tutte insieme c'e' solo se quel giorno ce l'hanno tutte, e nei due giorni ci sono le stesse
    const manca = diOggi.some(r => r.prima === null);
    const sole = manca ? [] : spaiate(diOggi, r => r.st.appuntamenti.totale, r => r.prima);
    const prima = manca || sole.length ? null : diOggi.reduce((n, r) => n + r.prima, 0);
    // senza appuntamenti oggi e' chiuso, non un calo del 100%
    const suScorso = (n, m) => (n ? crescita({visite: esatto(n)}, {visite: esatto(m)}, 'visite') : null);
    const laFrase = [crea('b', '', num(t.totale) + (t.totale === 1 ? ' appuntamento, ' : ' appuntamenti, ')
      + num(t.fatti) + (t.fatti === 1 ? ' già fatto.' : ' già fatti.')), prima !== null && ' ' + maiuscola(scorso)
      + (prima === 0 ? ' non ce n\'erano.' : prima === 1 ? ' era 1.' : ' erano ' + num(prima) + '.')];
    const altri = [['fatti', 'fatti', t.fatti], ['da_fare', 'da fare', t.da_fare],
      ['da_segnare', 'da segnare', t.da_segnare],
      ['altri', 'disdetti o non presentati', t.disdetti + t.non_presentati]];
    const striscia = conId('striscia', crea('section', 'scheda striscia',
      numero('', 'totale', num(t.totale), t.totale === 1 ? 'appuntamento oggi' : 'appuntamenti oggi',
        [suScorso(t.totale, prima), 'su ' + scorso]),
      ...altri.map(([k, cosa, n]) => numero('', k, num(n), cosa))));

    // le righe di una tabella: ogni struttura con le sue celle o con il perche' non ci sono, poi tutte insieme
    const righeCon = (colonne, celle, totale, nome = r => isola(r.nome)) => righe.map(r => (r.diOggi
      ? tr('', th(nome(r)), ...celle(r)) : rigaSenza('', nome(r), perche(r, 'di oggi'), colonne)))
      .concat(righe.length > 1 && diOggi.length ? tr('totale', th('Tutte insieme'), ...totale) : []);
    const perStruttura = corta => {     // corta, sul telefono o dove non ci sta: oggi, la crescita, fatti e da fare
      const celle = (a, quanti, fatti) => [td('v', num(a.totale)), td('', pillola(suScorso(a.totale, quanti), true)),
        !corta && td('', num(quanti)), td('v taglio', fatti), td('', num(a.da_fare)),
        ...(corta ? [] : ['da_segnare', 'non_presentati', 'disdetti'].map(k => td('', num(a[k]))))];
      const fatti = a => (telefono.matches || !a.totale ? num(a.fatti)
        : conBarra(100 * a.fatti / a.totale, num(a.fatti)));
      return conId('oggi', scheda('Struttura per struttura', 'Gli appuntamenti di oggi e quelli di ' + scorso,
        crea('div', 'gira', tabella('mesi nomi', 'Oggi, struttura per struttura',
          [tr('', th('Struttura'), th('Oggi'), th('su ' + scorso), !corta && th(maiuscola(scorso)),
            th('Fatti', 'taglio'), th('Da fare'),
            ...(corta ? [] : ['Da segnare', 'Non presentati', 'Disdetti'].map(x => th(x))))],
          righeCon(corta ? 4 : 8, ({st: {appuntamenti: a}, prima: quanti}) => celle(a, quanti, fatti(a)),
            celle(t, prima, num(t.fatti)), righe.length > 1 ? conPastiglia : undefined)))));
    };
    const daConfermare = c => (!c ? td('v', pillola(null)) : c.giorno === null
      ? td('v', pillola(null), crea('small', '', 'nessun appuntamento nei prossimi giorni'))
      : td('v', num(c.numero), crea('small', '', nomeGiorno(c.giorno) + ' ' + dataCorta(c.giorno))));
    const mezze = m => td('v', num(m.libere) + ' su ' + num(m.totale));
    // ferme tutte, non c'e' niente da sommare: uno zero sembrerebbe un numero
    return [conRitardi(testata(titolo, diOggi.length > 0 && laFrase, sole.length > 0 && nonInsieme(
      [sole.filter(r => !r.prima), scorso + ' non aveva appuntamenti', scorso + ' non avevano appuntamenti'],
      [sole.filter(r => r.prima), 'oggi non ha appuntamenti', 'oggi non hanno appuntamenti'])), righe, diOggi),
      ...rosse, diOggi.length > 0 && striscia,
      telefono.matches ? perStruttura(true) : cheCiSta(perStruttura),
      conId('prossimi', scheda('I prossimi giorni',
        'Gli appuntamenti da confermare, e le mezze giornate senza medico negli 8 giorni da oggi',
        crea('div', 'gira', tabella('mesi nomi', 'I prossimi giorni, struttura per struttura',
          [tr('', th('Struttura'), th('Da confermare'), th('Mezze giornate senza medico'))],
          righeCon(2, r => [daConfermare(r.st.da_confermare), mezze(r.st.mezze_prossime)],
            [daConfermare(somma.da_confermare), mezze(somma.mezze)], righe.length > 1 ? conPastiglia : undefined))))),
      // solo se nello storico ci sono tutte quelle che si guardano: se no sembrerebbero le visite di tutte
      conNumeri.every(r => r.storico) && parteGiorni(conNumeri.map(r => r.storico), null,
        conNumeri.filter(r => !diOggi.includes(r)).map(r => r.nome))];
  }

  // ------------------------------------------------------------------ la vista di un periodo
  // il lunedi' la settimana non c'e', il primo del mese il mese: comincerebbero oggi, che non e' finito
  const APPENA = {settimana: 'La settimana è appena cominciata', mese: 'Il mese è appena cominciato'};
  const COLORI = 'Verde è una buona notizia, rosso no: per i non presentati, i disdetti e le mezze giornate senza '
    + 'medico è meglio scendere. In grigio quello che cambia poco: meno del 2% (o di 1 punto) contando la media per '
    + 'giorno aperto, così un mese con meno giorni non diventa rosso per questo. La differenza fra due percentuali si '
    + 'conta in punti: dal 40% al 45% sono +5 punti.';

  function vistaPeriodo(storico) {
    if (!storico) return nonValidi();
    menuStrutture(storico.map(r => r.nome));
    const righe = storico.map(r => {
      const x = r.errori.length ? null : periodo(r.st, stato.scheda);
      return Object.assign({x: x, p: x && conConfronti([x])}, r);
    });
    const con = righe.filter(r => r.p), scelta = righe.find(r => r.nome === stato.filtro);
    const rosse = (scelta ? [scelta] : righe).filter(r => r.errori.length).map(notaNonValida);
    const buone = righe.filter(r => !r.errori.length);
    if (!con.length) {
      const poi = (stato.dati.storico.pacchetto.prossimo || '').slice(0, 10);     // il giorno in cui si manda di nuovo
      const testo = buone.length ? buone.some(r => ha(r.st.periodi, stato.scheda)) && 'nessun dato del periodo'
        || APPENA[stato.scheda] + (poi >= oggiItaliano()         // passato, se il PC si e' fermato
          ? ': i primi numeri arrivano ' + nomeGiorno(poi) + ' ' + dataCorta(poi) : '')
        : !scelta && 'nessuna struttura da sommare';
      return [testata(), ...rosse, testo && nota('', testo)];
    }
    const creato = stato.dati.storico.pacchetto.creato.slice(0, 10);
    mettiOra('dati ', creato === oggiItaliano() ? 'fino a ieri'
      : 'fino ' + articolo('a', dataCorta(spostato(creato, -1))));
    // shortcut: le date sono quelle della prima struttura con il periodo, perche' il programma fa i periodi una volta
    // sola per tutte (pacchetto_storico li calcola con periodi(oggi)); se le strutture arriveranno da programmi
    // diversi, quelle con altre date andranno lasciate fuori dalle somme
    const tutte = conConfronti(con.map(r => r.x)), p = scelta ? scelta.p : tutte;
    const sommate = !scelta && con.length > 1 ? con : null, quali = scelta ? [scelta] : con;
    const sempre = scelta ? quali : buone;      // nei mesi e nei giorni c'e' anche chi nel periodo non c'era ancora
    delGruppo = con.map(r => r.st);
    const mostrate = scelta ? [scelta.st] : delGruppo, tipo = aSettimane() ? 'settimane' : 'mesi';
    disegni += 1;
    nascono = !nate.has(tipo);
    nate.add(tipo);
    attesa = nascono && p && punti(mostrate).some(q => q.prima) ? RITARDO : 0;
    return [testata(titoloPeriodo(tutte.ora), p && frase(p, sommate), sommate
      && [chiManca(sommate, tutte), ...chiNonIncassa(sommate, tutte)].filter(f => f.length)
        .flatMap((f, i) => [i > 0 && ' ', ...f])), ...rosse,
      ...(p ? daSegnare(p, sommate).concat(numeri(p, mostrate))
        : [!scelta.errori.length && nota('', 'nessun dato del periodo')]),
      cheCiSta(stretto => tabellaCrescita(righe, tutte, stretto)),
      p && crea('div', 'due', sempre.some(r => r.st.mesi.length) && cheCiSta(stretto => parteMesi(sempre, stretto)),
        crea('div', 'pila', parteGiorni(sempre, p), parteAltro(p)),
        PUBBLICO === 'direzione' && partePagati(insieme(quali.map(r => r.x)), p)),
      p && quali.some(r => r.x.stanze.length) && cheCiSta(stretto => parteStanze(quali, stretto)),
      crea('p', 'sopra', COLORI)];
  }

  // ------------------------------------------------------------------ la pagina
  // Un pacchetto che si puo' mostrare: del tipo giusto (lo storico del pubblico della pagina: al Reparto mai gli
  // incassi), la busta senza errori (tutto tranne le strutture) e i nomi mostrati tutti diversi, anche quelli di
  // ripiego (se no le strutture non si saprebbero distinguere). Gli errori di una struttura si mostrano nella sua nota.
  function pacchettoDaMostrare(p, tipo) {
    if (prendi(p, 'tipo') !== tipo || !Array.isArray(prendi(p, 'strutture'))) return false;
    if (tipo === 'storico' && prendi(p, 'pubblico') !== PUBBLICO) return false;
    // la copia con lo spread: Object.assign farebbe di una chiave «__proto__» il prototipo, e il controllo non la vedrebbe
    return controlla({...p, strutture: []}).length === 0 && !ripetuti(p.strutture.map(nomeStruttura)).length;
  }

  // la vista e' occupata (aria-busy) solo mentre e' in viaggio il pacchetto della vista scelta
  const occupata = () => vista.setAttribute('aria-busy', String(stato.inViaggio[fonte()]));

  const nonValidi = () => {
    menuStrutture([]);
    return [testata(), nota('grave', 'dati non validi: non li mostro')];
  };

  // le strutture dello storico con i loro errori; null se lo storico non c'e' o non si puo' mostrare
  function leggiStorico() {
    const p = stato.dati.storico && stato.dati.storico.pacchetto;
    if (!pacchettoDaMostrare(p, 'storico')) return null;
    const creato = p.creato.slice(0, 10);
    return p.strutture.map((st, i) => ({st: st, nome: nomeStruttura(st, i), errori: erroriStruttura(st, i, creato)}));
  }

  let perso = null;       // il comando che aveva il fuoco e nella vista di adesso non c'e': il suo tipo e il suo posto
  function disegna() {    // la vista scelta si rifa' da capo: mai elementi aggiunti a quelli di prima
    const storico = leggiStorico(), maiVista = disegni === 0;
    // si apre su Mese o, se non ha ancora un giorno aperto (i primi del mese), su Mese scorso; una scelta fatta resta
    if (!stato.scelto && storico) {
      stato.scheda = storico.some(r => !r.errori.length && ha(r.st.periodi, 'mese') && r.st.periodi.mese.giorni_aperti)
        ? 'mese' : 'mese_scorso';
    }
    // di oggi, dopo aver dormito, non si mostra niente finche' non si rilegge
    const tipo = fonte(), dorme = tipo === 'oggi' && haDormito(tipo), letto = dorme ? null : stato.dati[tipo];
    let parti;
    dopo = [];
    linee = {};
    disegnata = firma();
    tonoOra = tipo === 'storico' && storicoVecchio() ? 'sabbia' : '';
    mettiOra('', '');
    if (letto && letto.avviso) {            // su Pages, il testo che sta al posto dei numeri di un file
      menuStrutture([]);
      parti = [testata(), nota('', letto.avviso)];
    } else if (letto) parti = tipo === 'oggi' ? vistaOggi(letto.pacchetto, storico) : vistaPeriodo(storico);
    else parti = [testata(), !stato.rete[tipo] && !visto[tipo] && nota('', 'carico i dati…')];
    parti.splice(1, 0, ...noteDelTempo(tipo).map(testo => nota('sabbia', testo)));
    if (stato.rete[tipo]) {
      const rete = nota('rete', 'non riesco a leggere i dati: riprovo tra poco');
      rete.setAttribute('role', 'status');
      parti.splice(1, 0, rete);
    }
    // Il fuoco che era nella vista torna sullo stesso comando o, se non c'e' piu', sul titolo; se al disegno dopo e'
    // ancora li' si riprova: le schede strette non hanno i nomi da premere della tabella larga. Si cerca fra quelli
    // dello stesso tipo, perche' i bottoni delle due non sono tanti uguali
    const fuoco = document.activeElement, dentro = vista.contains(fuoco), tutti = q => [...vista.querySelectorAll(q)];
    const tipoDi = dentro && ['button', 'summary', '.linea'].find(q => fuoco.matches(q));
    const dove = tipoDi ? [tipoDi, tutti(tipoDi).indexOf(fuoco)] : dentro && fuoco.id === 'titolo' && perso;
    // la vista entra solo la prima volta che ha i numeri, non con i messaggi di attesa
    vista.classList.toggle('prima-volta', maiVista && disegni > 0);
    vista.classList.toggle('ferma', immobile());
    // finche' non rilegge resta alta com'era: chi leggeva a meta' pagina ritrova i numeri dov'erano
    if (dorme) vista.style.minHeight = vista.offsetHeight + 'px';
    vista.style.width = inStampa ? '670px' : '';        // per la carta si misura su un A4 in piedi
    vista.replaceChildren(...parti.filter(Boolean));
    dopo.forEach(f => f());
    vista.style.width = '';
    if (!dorme) vista.style.minHeight = '';
    const ritrovato = dove && tutti(dove[0])[dove[1]];
    if (dentro) (ritrovato || vista.querySelector('h1')).focus({preventScroll: true});
    perso = !ritrovato && dove;
    occupata();
    cornice.ore.forEach(e => e.classList.toggle('vivo', stato.scheda === 'oggi'));      // il punto batte tre volte
    cornice.ore.forEach(e => { e.dataset.tono = tonoOra; });
    cornice.viste.forEach(b => accendi(b, b.dataset.scheda === stato.scheda));
    const n = stato.filtro === null ? 0 : 1 + nomi.indexOf(stato.filtro);
    cornice.strutture.querySelectorAll('button').forEach((b, i) => accendi(b, i === n));
    cornice.scelta.selectedIndex = n;
    cornice.percorso.replaceChildren(crea('span', '', 'Cruscotto'), crea('span', '', nomeChi()),
      crea('span', '', NOMI_VISTE[stato.scheda]));
  }

  // la pagina che si ridisegna da sola (la finestra, il telefono girato, la stampa, i caratteri, o quello che dice
  // oltre ai numeri: un ritardo, la rete, il giorno nuovo): subito tutto al suo posto, senza movimenti
  function ridisegna() {
    fermo = true;
    disegna();
    fermo = false;
  }
  // Se cambia quello che ci sta. Mentre si stampa no: il browser conta i fogli e poi li riempie, e se in mezzo la
  // pagina diventa piu' alta la fine si perde
  const riadatta = () => {
    if (!inStampa) ridisegna();
  };

  // i caratteri possono arrivare un momento dopo i numeri: se la pagina si muove si aspetta un secondo, per non fermare
  // l'apertura a meta'. Ha un nome, e non e' scritta dentro l'ascolto, perche' Safari butta via una funzione data solo
  // a document.fonts
  let caratteri;
  function rimisura() {
    clearTimeout(caratteri);
    if (!disegni) return;
    if (immobile()) riadatta();
    else caratteri = setTimeout(riadatta, RITARDO + SALITA);
  }

  // Un testo al posto di tutta la pagina, che si ferma: niente giri, e se arriva una lettura ancora in viaggio disegna
  // in elementi che nella pagina non ci sono piu'
  function paginaIntera(testo) {
    clearInterval(giro);
    document.body.textContent = '';         // non replaceChildren: un browser troppo vecchio puo' non averlo
    const p = crea('p', 'messaggio', testo);
    p.setAttribute('role', 'alert');
    document.body.appendChild(p);
    addEventListener('beforeprint', () => stampa(true));       // la chiave puo' esserci anche qui, tutta
    addEventListener('afterprint', () => stampa(false));
  }

  // Una lettura alla volta: se la precedente non e' finita, questa si salta. Ogni pacchetto si disegna appena arriva
  // (Oggi non aspetta lo storico) se e' quello della vista scelta; lo storico anche in Oggi, che ci legge lo stesso
  // giorno della settimana prima.
  const soloNumeri = letto => JSON.stringify(letto, (k, x) => (k === 'creato' || k === 'prossimo' ? undefined : x));
  let tornata = false;          // la rete e' tornata mentre si leggeva
  function aggiorna(conStorico, conOggi) {
    // se la rete e' lenta, dopo un secondo la vista guarda che ore sono, senza aspettare la fine della lettura
    if (PAGES) setTimeout(rifai, 1000);
    if (inCorso) return;
    inCorso = true;
    stato.inViaggio = {oggi: conOggi !== false, storico: conStorico !== false};
    occupata();
    const premuto = cornice.aggiorna.find(b => b === document.activeElement);
    cornice.aggiorna.forEach(b => { b.disabled = true; });
    carica(conStorico, (tipo, letto) => {
      if (letto.intera) {
        paginaIntera(letto.intera);
        return;
      }
      const prima = soloNumeri(stato.dati[tipo]);
      stato.inViaggio[tipo] = false;
      stato.rete[tipo] = Boolean(letto.rete);
      if (PAGES) accogli(tipo, letto);
      else if (!letto.rete) stato.dati[tipo] = letto;      // con la rete giu' restano i numeri dell'ultima lettura
      occupata();
      // in Oggi le barre crescono solo quando si apre: i numeri nuovi prendono il posto di quelli di prima e basta
      const nuovi = soloNumeri(stato.dati[tipo]) !== prima, inOggi = fonte() === 'oggi';
      if (tipo === 'storico' || inOggi) (!nuovi ? rifai : vista.querySelector('#oggi') ? ridisegna : disegna)();
    }, conOggi).finally(() => {
      inCorso = false;
      cornice.aggiorna.forEach(b => { b.disabled = false; });
      // spento, il bottone ha perso il fuoco: ci torna, se intanto non e' andato altrove
      if (premuto && document.activeElement === document.body) premuto.focus({preventScroll: true});
      occupata();
      if (tornata) tornaLaRete();
    });
  }

  // Torna la rete: quello che non si era riuscito a leggere si rilegge subito o, se si sta leggendo, appena finito
  function tornaLaRete() {
    const r = stato.rete;
    tornata = inCorso;
    if (!inCorso && (r.oggi || r.storico) && vista.isConnected) aggiorna(r.storico, r.oggi);
  }

  // ------------------------------------------------------------------ la cornice
  // si costruisce una volta: poi cambiano solo la voce accesa, i nomi delle strutture e l'ora dei dati
  const voce = (ic, premi, ...testo) => bottone('voce', premi, icona(ic), crea('span', '', ...testo));
  function accendi(b, si) {
    if (si) b.setAttribute('aria-current', 'true');
    else b.removeAttribute('aria-current');
  }

  // Le strutture nel menu e nella tendina del telefono: si rifanno solo se cambiano i nomi. Con una sola non c'e' da
  // scegliere, e sul telefono il suo nome sta al posto della tendina. Una scelta che non c'e' piu' torna a tutte; una
  // lettura senza nomi, perche' non si puo' mostrare, non cambia niente
  function menuStrutture(nuovi) {
    if (nomi !== null && !nuovi.length) return;
    if (stato.filtro !== null && !nuovi.includes(stato.filtro)) stato.filtro = null;
    if (nomi !== null && nuovi.length === nomi.length && nuovi.every((n, i) => n === nomi[i])) return;
    nomi = nuovi;
    cornice.strutture.replaceChildren(crea('h2', '', 'Strutture'),
      voce('tutte', () => scegli('filtro', null), 'Tutte le strutture'),
      ...nomi.map(n => voce('casa', () => scegli('filtro', n), isola(n))));
    cornice.strutture.hidden = nomi.length < 2;
    cornice.scelta.replaceChildren(...['Tutte le strutture', ...nomi].map(n =>
      Object.assign(crea('option', '', n), {dir: 'auto'})));
    cornice.tendina.replaceChildren(...(nomi.length === 1 ? [crea('b', '', isola(nomi[0]))]
      : [cornice.scelta, icona('giu')]));
  }

  // di quando sono i numeri che si vedono, sul telefono senza le prime parole; senza numeri, niente
  function mettiOra(prima, quando) {
    cornice.ore.forEach((e, i) => {
      e.hidden = !quando;
      e.replaceChildren(crea('span', '', i === 0 && prima, crea('b', '', quando)));
    });
  }

  function scegli(che, quale) {         // una scelta: 'scheda', la vista, o 'filtro', la struttura
    const cambia = stato[che] !== quale || inStampa;
    stato[che] = quale;
    stato.scelto = true;
    if (inStampa) stampa(false);        // chi sceglie ha finito di stampare: un browser puo' non mandare afterprint
    if (cambia) disegna();
    scrollTo(0, 0);
    // per chi ascolta: il titolo e la frase o, senza numeri, il perche'
    const detti = [...vista.querySelector('.testata').children,
      ...(vista.querySelector('#striscia') ? [] : vista.querySelectorAll('.avviso'))];
    cornice.detto.replaceChildren(...detti.flatMap((e, i) =>
      [i ? (detti[i - 1].textContent.endsWith('.') ? ' ' : '. ') : '', ...e.cloneNode(true).childNodes]));
  }

  // «Come si contano», in fondo alla pagina: una nota per numero (gli incassi solo per la Direzione)
  const COME_SI_CONTANO = [
    ['appuntamenti', 'gli appuntamenti delle stanze, nei cinque stati qui sotto.'],
    ['fatti', 'arrivo segnato, anche con la visita ancora in corso.'],
    ['da fare', 'orario non ancora finito, senza esito.'],
    ['da segnare', 'orario finito senza esito: né arrivo, né non presentato, né disdetta. Si sistemano dalla giornata.'],
    ['non presentati', 'la percentuale è su chi doveva venire: fatti più non presentati.'],
    ['disdetti', 'gli appuntamenti disdetti.'],
    ['da confermare', 'i prenotati ancora da confermare nel prossimo giorno con appuntamenti; conta anche gli '
      + 'interventi delle sale operatorie.'],
    ['mezze giornate senza medico', 'le mezze giornate delle stanze aperte senza nessun medico in turno, su tutte: '
      + 'in «Oggi» da oggi a 7 giorni dopo, senza quelle già passate o chiuse; nei periodi, nei giorni del periodo.'],
    ['occupazione delle stanze', 'i minuti dentro i turni dei medici con un appuntamento (anche dei non presentati, che '
      + 'tenevano il posto; i disdetti no), su tutti i minuti di turno, tolte assenze e chiusure.'],
    ['visite', 'gli appuntamenti fatti, nel giorno in cui erano.'],
    ['interventi di sala', 'gli interventi fatti nelle sale operatorie; non sono fra le visite.'],
    ['incassi', 'i pagamenti segnati in cassa, per giorno di pagamento e per modo di pagamento. Quelli di tutte '
      + 'insieme sono delle strutture che segnano i pagamenti: si confrontano solo se nei due periodi li segnavano le '
      + 'stesse.', 'direzione'],
    ['giorni aperti', 'i giorni in cui la struttura era aperta, senza le chiusure. Per tutte insieme sono quelli della '
      + 'struttura che ne ha di più. La media per giorno aperto decide il colore della crescita.'],
    ['crescita', 'quanto è cambiato un numero. La settimana si confronta con gli stessi giorni della settimana prima e '
      + 'di 52 settimane prima; il mese in corso con gli stessi giorni del mese prima e di un anno prima; un mese '
      + 'finito con i mesi interi. Dal 1000% in su si legge «12 volte».'],
    ['punti', 'la differenza fra due percentuali: dal 40% al 45% sono +5 punti.'],
    ['quando non c\'è un confronto', 'al posto della crescita si legge «—»: in quei giorni la struttura non lavorava '
      + 'ancora con il programma o era sempre chiusa, un mese è cominciato a metà, o si partirebbe da zero. Tutte le '
      + 'strutture insieme si confrontano solo se nei due periodi hanno lavorato le stesse.'],
    ['—', 'un numero che non si può dire: di quando non si segnava ancora, una percentuale senza divisore (nessuno '
      + 'doveva venire, nessun minuto di turno) o una somma troppo grande.'],
  ];

  function comeSiContano() {
    const note = COME_SI_CONTANO.filter(([, , solo]) => !solo || solo === PUBBLICO);
    return crea('details', 'come-si-contano', crea('summary', '', 'Come si contano'),
      crea('dl', '', ...note.flatMap(([cosa, come]) => [crea('dt', '', cosa), crea('dd', '', come)])),
      crea('p', '', 'Il cruscotto conta come il Riepilogo del periodo, non come la pagina Statistiche, che '
        + 'lascia fuori i non presentati.'));
  }

  function gira(b) {      // l'icona di «Aggiorna»
    if (calma.matches) return;
    b.firstChild.animate([{transform: 'rotate(0)'}, {transform: 'rotate(360deg)'}],
      {duration: 700, easing: 'ease-in-out'});
  }

  function pagina() {     // la cornice, la prima lettura e quelle dopo
    const riempi = (dove, ...dentro) => document.querySelector(dove).append(...dentro);
    const menu = (nome, ...voci) => {
      const n = crea('nav', 'gruppo', ...voci);
      n.setAttribute('aria-label', nome);
      return n;
    };
    const viste = corto => VISTE.map(([k, nome, ic, breve]) => {
      const b = voce(ic, () => scegli('scheda', k), corto && breve || nome);
      b.dataset.scheda = k;
      return b;
    });
    const nelMenu = viste(false), inBasso = viste(true);
    const rileggi = e => {
      gira(e.currentTarget);
      aggiorna(true);
    };
    vista = document.getElementById('vista');
    cornice = {viste: nelMenu.concat(inBasso), strutture: conId('strutture', menu('Strutture')),
      scelta: conId('scelta', crea('select')), tendina: crea('span', 'tendina'),
      percorso: conId('percorso', crea('div', 'percorso')),
      ore: [conId('ora', crea('span', 'stato')), crea('span', 'stato')],
      aggiorna: [conId('aggiorna', bottone('bottone', rileggi, icona('aggiorna'), 'Aggiorna')),
        bottone('quadro', rileggi, icona('aggiorna'))],
      detto: document.getElementById('detto')};
    cornice.aggiorna[1].setAttribute('aria-label', 'Aggiorna i dati');
    cornice.scelta.setAttribute('aria-label', 'Struttura');
    cornice.scelta.addEventListener('change', () => {
      const n = cornice.scelta.selectedIndex;
      scegli('filtro', n ? nomi[n - 1] : null);
    });
    bottoneAspetto = conId('aspetto', bottone('voce', () => {
      aspetto = document.documentElement.dataset.aspetto === 'scuro' ? 'chiaro' : 'scuro';
      try {
        localStorage.setItem('cruscotto-aspetto', aspetto);
      } catch (e) {               // senza localStorage l'aspetto vale finche' la pagina resta aperta
      }
      mettiAspetto();
    }));
    mettiAspetto();
    const chiGuarda = 'del gruppo · ' + (PUBBLICO === 'reparto' ? 'Reparto' : 'Direzione');
    riempi('.lato', crea('div', 'nome', crea('b', '', 'Cruscotto'), conId('pubblico', crea('span', '', chiGuarda))),
      menu('Periodo', crea('h2', '', 'Periodo'), ...nelMenu), cornice.strutture,
      crea('div', 'fondo-menu gruppo', bottoneAspetto));
    // dove il menu ha solo le icone, il nome accanto alla sua: alla stessa altezza anche se il menu scorre
    const accanto = e => {
      const v = e.target.closest('.voce');
      if (v) v.lastChild.style.top = v.getBoundingClientRect().top + v.offsetHeight / 2 + 'px';
    };
    for (const quando of ['mouseover', 'focusin']) document.querySelector('.lato').addEventListener(quando, accanto);
    riempi('.alto', cornice.percorso, crea('div', 'alto-destra', cornice.ore[0], cornice.aggiorna[0]));
    riempi('.telefono', crea('div', '', cornice.tendina, cornice.ore[1], cornice.aggiorna[1]));
    riempi('.basso', ...inBasso);
    vista.after(comeSiContano());
    // col dito il cartello della linea resta, finche' non si tocca altrove
    document.addEventListener('pointerdown', e => {
      const l = vista.querySelector('.linea.segue');
      if (l && !l.contains(e.target)) l.onblur();
    });
    menuStrutture([]);
    disegna();          // «carico i dati…» finche' non arrivano
    // la vista si rifa' anche quando cambia quello che ci sta: la larghezza, i caratteri appena arrivati
    let larga = 0;
    new ResizeObserver(([x]) => {
      const ora = Math.round(x.contentRect.width);
      if (larga && ora !== larga) riadatta();
      larga = ora;
    }).observe(document.querySelector('.pagina'));
    document.fonts.addEventListener('loadingdone', rimisura);
    telefono.addEventListener('change', riadatta);
    // per la stampa si rifa' prima e dopo; dopo si torna all'altezza dov'era: sulla carta puo' essere piu' bassa
    let altezza = 0;
    addEventListener('beforeprint', () => {
      altezza = scrollY;
      stampa(true);
      ridisegna();
    });
    addEventListener('afterprint', () => {
      if (!inStampa) return;
      stampa(false);
      ridisegna();
      scrollTo(0, altezza);
    });
    aggiorna(true);
    if (PAGES) {
      giro = setInterval(controllo, 30000);
      document.addEventListener('visibilitychange', () => {
        if (!document.hidden && vista.isConnected) controllo(true);     // una pagina che si e' fermata resta ferma
      });
      addEventListener('online', tornaLaRete);
      return;
    }
    // oggi ogni 2 minuti; lo storico all'apertura, con «Aggiorna» e qui se manca, se l'ultima lettura non e' andata,
    // se non si puo' mostrare o se e' di un altro giorno: passata la mezzanotte italiana i periodi cambiano
    giro = setInterval(() => {
      let anche = true;
      try {
        const s = stato.dati.storico;
        anche = s === null || stato.rete.storico || !pacchettoDaMostrare(s.pacchetto, 'storico')
          || s.pacchetto.creato.slice(0, 10) !== oggiItaliano();
      } catch (e) {     // qualunque cosa sia arrivata, il giro non si ferma: nel dubbio rilegge anche lo storico
      }
      aggiorna(anche);
    }, 120000);
  }

  // ------------------------------------------------------------------ l'avvio
  // Su Pages i controlli prima di leggere i dati, in quest'ordine: da' il testo a pagina intera che ferma tutto o, con
  // la chiave pronta, null. La chiave si legge dal collegamento solo quando il resto e' a posto
  async function leggiChiave() {
    if (window.top !== window.self) return IFRAME;
    if ('serviceWorker' in navigator) {     // il cruscotto non ne ha: uno potrebbe vedere e cambiare tutta la pagina
      let trovati = [], comanda = null;
      // due prove, una per domanda: il browser puo' negarne una sola (dati dei siti bloccati)
      try {
        comanda = navigator.serviceWorker.controller;
      } catch (e) {
      }
      try {
        trovati = await navigator.serviceWorker.getRegistrations();
      } catch (e) {
      }
      if (trovati.length || comanda) {
        Promise.allSettled(trovati.map(r => r.unregister()));      // si chiede e non si aspetta: uno puo' bloccarsi
        return ESTRANEO;
      }
    }
    if (!window.isSecureContext) return SOLO_HTTPS;
    try {           // una prova vera di AES-GCM, con una chiave usa e getta
      const usa = await crypto.subtle.generateKey({name: 'AES-GCM', length: 256}, false, ['encrypt', 'decrypt']);
      const come = {name: 'AES-GCM', iv: new Uint8Array(12)}, prova = Uint8Array.from('prova', c => c.charCodeAt(0));
      const aperto = await crypto.subtle.decrypt(come, usa, await crypto.subtle.encrypt(come, usa, prova));
      if (testoDi(aperto) !== 'prova' || typeof fetch !== 'function') return TROPPO_VECCHIO;
    } catch (e) {
      return TROPPO_VECCHIO;
    }
    const frammento = location.hash.slice(1);
    if (!frammento) return SENZA_CHIAVE;
    const parti = new URLSearchParams(frammento), byte = byteDi(parti.get('k'));
    const p = /^(direzione|reparto)\.([1-9][0-9]{0,5})$/.exec(parti.get('p'));
    // proprio p e k, e k di 32 byte: 43 caratteri
    if ([...parti].length !== 2 || !p || !byte || byte.length !== 32) return NON_APRE;
    chiave = await crypto.subtle.importKey('raw', byte, 'AES-GCM', false, ['decrypt']);
    byte.fill(0);
    PUBBLICO = p[1];
    generazione = Number(p[2]);
    return null;
  }

  function avvia() {
    document.getElementById('troppo-vecchio').remove();
    if (!PAGES) {
      pagina();
      return;
    }
    // subito, anche se poi la pagina si ferma: incollare un altro collegamento cambia solo il frammento, e il browser
    // da solo non ricaricherebbe
    addEventListener('hashchange', () => location.reload());
    leggiChiave().then(testo => (testo === null ? pagina() : paginaIntera(testo))).catch(e => {
      paginaIntera(TROPPO_VECCHIO);     // manca qualcos'altro: mai una pagina bianca
      throw e;
    });
  }

  document.addEventListener('DOMContentLoaded', avvia);
  // l'ultima riga: cruscotto.css nasconde il testo «troppo vecchio» solo se lo script si e' letto fino in fondo
  document.documentElement.setAttribute('data-partito', '');
}());
