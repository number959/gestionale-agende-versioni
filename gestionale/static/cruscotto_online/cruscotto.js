// Cruscotto online: la pagina. Legge i pacchetti dei numeri (dal programma, in dati/, o su GitHub Pages chiusi a chiave
// nelle buste di cruscotto_busta.py), li controlla con le stesse regole del programma (controlla_pacchetto in
// cruscotto_online.py: le prove confrontano i due controlli sui vettori di strumenti/cruscotto_vettori.json) e li
// disegna. Ogni elemento nasce da el(): solo createElement, setAttribute con nomi scritti qui e testo con textContent,
// mai HTML preso dai dati.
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

  const zeri = () => tutti(['totale'].concat(STATI), 0);
  const aggiungi = (a, b) => Object.keys(a).forEach(k => { a[k] += b[k]; });       // b ha le chiavi di a

  // Le somme del periodo «chiave» fra le strutture valide dello storico che lo hanno (quelle con errori restano fuori,
  // escluse con il motivo): conteggi, minuti e centesimi, e i giorni del periodo sommati per data; le percentuali si
  // calcolano dopo, dalle somme. giorno: quello del pacchetto, per la regola «nello storico solo i giorni fino a ieri»
  // (se manca, oggi in ora italiana). incassi_metodo e' null per il Reparto, che non vede gli incassi.
  function sommaPeriodo(strutture, chiave, giorno) {
    const quando = giorno === undefined ? oggiItaliano() : giorno, giorni = new Map();
    const incassi = PUBBLICO === 'direzione';
    const s = {appuntamenti: zeri(), minuti_turno: 0, minuti_occupati: 0, mezze: 0, libere: 0, interventi: zeri(),
      giorni: [], incassi_metodo: incassi ? Object.fromEntries(METODI.map(m => [m, {numero: 0, cent: 0}])) : null,
      escluse: []};
    (Array.isArray(strutture) ? strutture : []).forEach((st, i) => {
      const errori = erroriStruttura(st, i, quando);
      if (errori.length) {
        s.escluse.push({nome: nomeStruttura(st, i), motivo: errori.join('; ')});
        return;
      }
      if (!ha(st.periodi, chiave)) return;
      const x = st.periodi[chiave];
      aggiungi(s.appuntamenti, x.appuntamenti);
      aggiungi(s.interventi, x.interventi);
      ['minuti_turno', 'minuti_occupati', 'mezze', 'libere'].forEach(k => { s[k] += x[k]; });
      if (incassi) METODI.forEach(m => aggiungi(s.incassi_metodo[m], x.incassi_metodo[m]));
      st.giorni.filter(g => x.da <= g.data && g.data <= x.a).forEach(g => {
        if (!giorni.has(g.data)) {
          giorni.set(g.data, Object.assign({data: g.data, appuntamenti: zeri()}, incassi ? {incassi: {numero: 0, cent: 0}} : {}));
        }
        const d = giorni.get(g.data);
        aggiungi(d.appuntamenti, g.appuntamenti);
        if (incassi) aggiungi(d.incassi, g.incassi);
      });
    });
    s.giorni = [...giorni.keys()].sort().map(d => giorni.get(d));
    return s;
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

  // Oggi e lo storico del pubblico della pagina. conStorico === false: solo oggi, e lo storico resta null.
  // ogni(tipo, letto), se c'e', riceve ogni pacchetto appena arriva ('oggi' o 'storico'): cosi' Oggi non aspetta lo
  // storico, che e' piu' grande.
  function carica(conStorico, ogni) {
    const uno = tipo => leggi(tipo).then(letto => {
      if (ogni) ogni(tipo, letto);
      return letto;
    });
    return Promise.all([uno('oggi'), conStorico === false ? null : uno('storico')])
      .then(([oggi, storico]) => ({oggi: oggi, storico: storico}));
  }

  window.CruscottoOnline = Object.freeze({controlla: controlla, somma: sommaOggi, sommaPeriodo: sommaPeriodo, carica: carica});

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

  function giornoDetto(t) {     // «venerdì 11/12» da «2026-12-11»: un giorno senza ora, letto in UTC
    const [a, m, g] = t.split('-').map(Number);
    return GIORNI[new Date(Date.UTC(a, m - 1, g)).getUTCDay()] + ' ' + g + '/' + m;
  }

  // i numeri come si leggono: una somma troppo grande per essere esatta e' «—», come una percentuale senza divisore
  const cifra = n => (Number.isSafeInteger(n) ? String(n) : '—');
  const conta = (n, uno, tanti) => cifra(n) + ' ' + (n === 1 ? uno : tanti);
  const pagamenti = n => conta(n, 'pagamento', 'pagamenti');
  const EURO = new Intl.NumberFormat('it-IT', {style: 'currency', currency: 'EUR'});
  // oltre 2^46 · 100 centesimi, cent / 100 in virgola mobile puo' sbagliare l'ultimo centesimo: li' «—»
  const euro = cent => (Number.isSafeInteger(cent) && cent <= 2 ** 46 * 100 ? EURO.format(cent / 100) : '—');

  // Una percentuale come il Riepilogo del periodo: round(100 * parte / tutto, 1) di Python, con la virgola. toFixed
  // arrotonda il valore esatto come Python, tranne a meta' esatta (un numero dispari di quarti, come 6,25), dove
  // Python va al decimo pari: 6,2.
  function percentuale(parte, tutto) {
    if (!tutto || !Number.isSafeInteger(parte) || !Number.isSafeInteger(tutto)) return '—';
    const v = 100 * parte / tutto, quarti = 4 * v;
    const tondo = Number.isInteger(quarti) && quarti % 2 === 1 ? 2 * Math.round(5 * v) / 10 : Number(v.toFixed(1));
    return String(tondo).replace('.', ',') + '%';
  }

  function testoConfermare(giorno, numero) {
    return giorno === null ? 'da confermare: nessun appuntamento nei prossimi giorni'
      : 'da confermare ' + giornoDetto(giorno) + ': ' + cifra(numero);
  }

  // la barra dei cinque stati: una parte per stato in proporzione (una a zero non c'e'); senza testo, i numeri sono
  // nell'elenco accanto
  function barra(n) {
    return el('div', {class: 'barra', 'aria-hidden': 'true'}, ORDINE.filter(([k]) => n[k] > 0).map(([k, detto]) => {
      const parte = el('span', {'data-parte': k, title: detto + ': ' + cifra(n[k])});
      parte.style.flexGrow = String(n[k]);        // dal codice (CSSOM): la CSP vieta solo l'attributo style
      return parte;
    }));
  }

  // il totale grande (uno/tanti: come si chiama, al singolare e al plurale), la barra e i cinque stati
  function numeri(n, uno = 'appuntamento', tanti = 'appuntamenti') {
    return [
      el('p', {class: 'totale', 'data-stato': 'totale'},
        [el('span', {class: 'numero'}, cifra(n.totale)), el('span', {class: 'etichetta'}, ' ' + (n.totale === 1 ? uno : tanti))]),
      barra(n),
      el('ul', {class: 'stati'}, ORDINE.map(([k, detto]) => el('li', {'data-stato': k}, [
        el('span', {class: 'campione', 'aria-hidden': 'true'}), el('span', {class: 'etichetta'}, detto), ' ',
        el('span', {class: 'numero'}, cifra(n[k]))]))),
    ];
  }

  const riga = (classe, detto, valore) => el('p', {class: classe}, [detto + ': ', el('span', {class: 'numero'}, valore)]);

  // i nomi delle strutture e delle stanze dentro <bdi>: un nome scritto da destra a sinistra non gira il resto
  const titoloNome = nome => el('h2', {}, [el('bdi', {}, nome)]);

  function titoloGruppo(fuori, dopo) {    // «Gruppo (senza Centro Sud: dati non validi) · …»; fuori: [[nome, perche']]
    const parti = ['Gruppo'];
    fuori.forEach(([nome, perche], i) => parti.push(i ? ', ' : ' (senza ', el('bdi', {}, nome), ': ' + perche));
    parti.push((fuori.length ? ')' : '') + ' · ' + dopo);
    return el('h2', {}, parti);
  }

  // una struttura con errori: il nome, l'avviso e i motivi (che cominciano con il nome, isolato anche li'). Al Reparto
  // solo l'avviso: un motivo puo' nominare gli incassi
  function riquadroNonValido(r) {
    const motivi = r.errori.flatMap((e, i) => (i ? ['; '] : []).concat(e.startsWith(r.nome)
      ? [el('bdi', {}, r.nome), e.slice(r.nome.length)] : [e]));
    return el('section', {class: 'riquadro non-valida'}, [titoloNome(r.nome),
      el('p', {class: 'avviso'}, 'dati non validi: non li mostro')]
      .concat(PUBBLICO === 'reparto' ? [] : [el('p', {class: 'motivo'}, motivi)]));
  }

  // ------------------------------------------------------------------ la scheda «Oggi»
  function riquadro(r, ora) {
    if (r.errori.length) return riquadroNonValido(r);
    if (!r.diOggi) {
      return el('section', {class: 'riquadro senza-dati'}, [titoloNome(r.nome), el('p', {class: 'avviso'}, 'nessun dato di oggi')]);
    }
    const st = r.st;
    return el('section', {class: 'riquadro'}, [titoloNome(r.nome), el('p', {class: 'ora'}, ora)].concat(
      numeri(st.appuntamenti),
      [el('p', {class: 'da-confermare'}, testoConfermare(st.da_confermare.giorno, st.da_confermare.numero)),
        el('p', {class: 'mezze'}, 'mezze giornate senza medico, 8 giorni: ' + st.mezze_prossime.libere + ' su '
          + st.mezze_prossime.totale)]));
  }

  function fascia(righe, oggi) {
    const fuori = righe.filter(r => !r.diOggi)
      .map(r => [r.nome, r.errori.length ? 'dati non validi' : 'nessun dato di oggi']);
    const titolo = titoloGruppo(fuori, 'oggi ' + giornoDetto(oggi));
    const diOggi = righe.filter(r => r.diOggi).map(r => r.st);
    if (!diOggi.length) {
      return el('section', {class: 'fascia'}, [titolo, el('p', {class: 'nota'}, 'nessuna struttura da sommare')]);
    }
    const s = sommaOggi(diOggi);
    const parti = [titolo].concat(numeri(s.stati),
      [el('p', {class: 'mezze'}, 'mezze giornate senza medico nei prossimi 8 giorni: ' + cifra(s.mezze.libere) + ' su '
        + cifra(s.mezze.totale))]);
    if (s.da_confermare) {
      parti.push(el('p', {class: 'da-confermare'}, testoConfermare(s.da_confermare.giorno, s.da_confermare.numero)));
    }
    return el('section', {class: 'fascia'}, parti);
  }

  // ------------------------------------------------------------------ le schede dei periodi
  const NOMI_PERIODO = {settimana: 'Settimana', settimana_scorsa: 'Settimana scorsa', mese: 'Mese',
    mese_scorso: 'Mese scorso'};
  // il lunedi' la settimana non c'e', il primo del mese il mese: comincerebbero oggi, che non e' finito
  const APPENA = {settimana: 'La settimana è appena cominciata: i primi numeri arrivano domani',
    mese: 'Il mese è appena cominciato: i primi numeri arrivano domani'};
  const NOMI_METODO = {contanti: 'contanti', pos: 'POS / carta', bonifico: 'bonifico', assegno: 'assegno', altro: 'altro'};

  function titoloPeriodo(chiave, x) {     // «Mese: da martedì 1/12 a domenica 13/12, fino a ieri»
    return NOMI_PERIODO[chiave] + ': '
      + (x.da === x.a ? giornoDetto(x.da) : 'da ' + giornoDetto(x.da) + ' a ' + giornoDetto(x.a))
      + (POSSONO_MANCARE.includes(chiave) ? ', fino a ieri' : '');
  }

  // Un grafico a colonne, una per giorno: alta in proporzione al giorno piu' alto, che va a tutta altezza; il giorno e
  // il numero nel titolo della colonna (al passaggio del mouse). Sotto il primo e l'ultimo giorno e, da aprire, la
  // tabella con gli stessi numeri, per chi non vede le colonne. punti: [{data, valore, detto, celle}]
  function grafico(serie, titolo, punti, colonne) {
    const massimo = Math.max(0, ...punti.map(p => p.valore));
    const estremi = punti.length ? [...new Set([punti[0].data, punti[punti.length - 1].data])] : [];
    return el('figure', {class: 'grafico', 'data-serie': serie}, [
      el('figcaption', {}, titolo),
      el('div', {class: 'colonne', 'aria-hidden': 'true'}, punti.map(p => {
        const pieno = el('span', {class: 'pieno'});
        pieno.style.height = (massimo > 0 ? 100 * p.valore / massimo : 0) + '%';     // dal codice (CSSOM), come la barra
        return el('span', {class: 'colonna', title: giornoDetto(p.data) + ': ' + p.detto}, [pieno]);
      })),
      el('div', {class: 'asse', 'aria-hidden': 'true'}, estremi.map(d => el('span', {}, giornoDetto(d)))),
      el('details', {class: 'tabella'}, [el('summary', {}, 'i numeri giorno per giorno'), el('table', {}, [
        el('thead', {}, [el('tr', {}, colonne.map(c => el('th', {scope: 'col'}, c)))]),
        el('tbody', {}, punti.map(p => el('tr', {}, [el('th', {scope: 'row'}, giornoDetto(p.data))].concat(
          p.celle.map(c => el('td', {}, c))))))])])]);
  }

  function tabellaStanze(stanze) {    // le stanze di una struttura: non si sommano fra strutture, restano nei riquadri
    // le parole corte del Riepilogo del periodo: la tabella deve stare in un riquadro (sul telefono scorre dentro)
    const titoli = ['stanza', 'appunt.'].concat(ORDINE.map(([, detto]) => detto), ['occupazione', 'mezze senza medico']);
    return el('div', {class: 'scorre'}, [el('table', {class: 'stanze'}, [
      el('caption', {}, 'Per stanza'),
      el('thead', {}, [el('tr', {}, titoli.map(t => el('th', {scope: 'col'}, t)))]),
      el('tbody', {}, stanze.map(r => el('tr', {}, [el('th', {scope: 'row'}, [el('bdi', {}, r.nome)]),
        el('td', {}, cifra(r.appuntamenti.totale))].concat(ORDINE.map(([k]) => el('td', {}, cifra(r.appuntamenti[k]))),
        [el('td', {}, percentuale(r.minuti_occupati, r.minuti_turno)), el('td', {}, cifra(r.libere) + ' su ' + cifra(r.mezze))]))))])]);
  }

  function incassi(x) {       // solo la Direzione: quanto, in quanti pagamenti, per giorno e per modo di pagamento
    let numero = 0, cent = 0;
    METODI.forEach(m => {
      numero += x.incassi_metodo[m].numero;
      cent += x.incassi_metodo[m].cent;
    });
    return [el('h3', {}, 'Incassi'),
      el('p', {class: 'incassato'}, [el('span', {class: 'numero'}, euro(cent)), ' in ' + pagamenti(numero)]),
      grafico('incassi', 'Incassi per giorno', x.giorni.map(g => ({data: g.data, valore: g.incassi.cent,
        detto: euro(g.incassi.cent) + ' (' + pagamenti(g.incassi.numero) + ')',
        celle: [cifra(g.incassi.numero), euro(g.incassi.cent)]})), ['giorno', 'pagamenti', 'incassato']),
      el('ul', {class: 'metodi'}, METODI.map(m => el('li', {'data-metodo': m}, [
        el('span', {class: 'etichetta'}, NOMI_METODO[m] + ': '), el('span', {class: 'numero'}, euro(x.incassi_metodo[m].cent)),
        ' (' + pagamenti(x.incassi_metodo[m].numero) + ')'])))];
  }

  // i numeri di un periodo, x come lo da' sommaPeriodo: di una struttura (con le sue stanze) o del gruppo (senza)
  function numeriPeriodo(x, stanze) {
    const a = x.appuntamenti;
    const parti = [el('div', {'data-blocco': 'appuntamenti'}, numeri(a)),
      riga('quota', 'non presentati su chi doveva venire', percentuale(a.non_presentati, a.fatti + a.non_presentati)),
      riga('occupazione', 'occupazione delle stanze', percentuale(x.minuti_occupati, x.minuti_turno)),
      riga('libere', 'mezze giornate senza medico', cifra(x.libere) + ' su ' + cifra(x.mezze)),
      grafico('visite', 'Visite per giorno', x.giorni.map(g => ({data: g.data, valore: g.appuntamenti.fatti,
        detto: conta(g.appuntamenti.fatti, 'visita', 'visite'), celle: [cifra(g.appuntamenti.fatti)]})),
      ['giorno', 'visite'])];
    if (stanze.length) parti.push(tabellaStanze(stanze));
    parti.push(el('h3', {}, 'Interventi di sala'),
      el('div', {'data-blocco': 'interventi'}, numeri(x.interventi, 'intervento', 'interventi')));
    return x.incassi_metodo ? parti.concat(incassi(x)) : parti;
  }

  function riquadroPeriodo(r, chiave, giorno) {
    if (r.errori.length) return riquadroNonValido(r);
    if (!ha(r.st.periodi, chiave)) {
      return el('section', {class: 'riquadro senza-dati'}, [titoloNome(r.nome), el('p', {class: 'avviso'}, APPENA[chiave])]);
    }
    const x = r.st.periodi[chiave];
    return el('section', {class: 'riquadro'}, [titoloNome(r.nome), el('p', {class: 'ora'}, titoloPeriodo(chiave, x))]
      .concat(numeriPeriodo(sommaPeriodo([r.st], chiave, giorno), x.stanze)));
  }

  function fasciaPeriodo(righe, chiave, giorno) {
    const valide = righe.filter(r => !r.errori.length), con = valide.filter(r => ha(r.st.periodi, chiave));
    // fuori dalle somme: quelle con errori e, se altre ce l'hanno, quelle senza il periodo
    const fuori = righe.filter(r => r.errori.length || (con.length && !ha(r.st.periodi, chiave)))
      .map(r => [r.nome, r.errori.length ? 'dati non validi' : 'nessun dato del periodo']);
    if (!con.length) {
      return el('section', {class: 'fascia'}, [titoloGruppo(fuori, NOMI_PERIODO[chiave]),
        el('p', {class: 'nota'}, valide.length ? APPENA[chiave] : 'nessuna struttura da sommare')]);
    }
    // shortcut: le date della fascia sono quelle della prima struttura con il periodo, perche' il programma fa i periodi
    // una volta sola per tutte (pacchetto_storico li calcola con periodi(oggi)); se le strutture arriveranno da
    // programmi diversi, quelle con altre date andranno lasciate fuori dalla fascia
    return el('section', {class: 'fascia'}, [titoloGruppo(fuori, titoloPeriodo(chiave, con[0].st.periodi[chiave]))]
      .concat(numeriPeriodo(sommaPeriodo(con.map(r => r.st), chiave, giorno), [])));
  }

  // ------------------------------------------------------------------ la pagina
  // Un pacchetto che si puo' mostrare: del tipo giusto (lo storico del pubblico della pagina: al Reparto mai gli
  // incassi), la busta senza errori (tutto tranne le strutture) e i nomi mostrati tutti diversi, anche quelli di
  // ripiego (se no le strutture non si saprebbero distinguere). Gli errori di una struttura si mostrano nel suo riquadro.
  function pacchettoDaMostrare(p, tipo) {
    if (prendi(p, 'tipo') !== tipo || !Array.isArray(prendi(p, 'strutture'))) return false;
    if (tipo === 'storico' && prendi(p, 'pubblico') !== PUBBLICO) return false;
    // la copia con lo spread: Object.assign farebbe di una chiave «__proto__» il prototipo, e il controllo non la vedrebbe
    return controlla({...p, strutture: []}).length === 0 && !ripetuti(p.strutture.map(nomeStruttura)).length;
  }

  const SCHEDE = ['oggi'].concat(PERIODI);        // nell'ordine dei pulsanti di #schede
  const stato = {dati: {oggi: null, storico: null}, rete: {oggi: false, storico: false},
    inViaggio: {oggi: false, storico: false}, filtro: null, scheda: 'oggi'};
  const fonte = () => (stato.scheda === 'oggi' ? 'oggi' : 'storico');      // il pacchetto della scheda scelta
  let vista, filtri, schede, aggiornaBottone, nomiFiltri = null, inCorso = false, giro = 0;
  // la vista e' occupata (aria-busy) solo mentre e' in viaggio il pacchetto della scheda scelta
  const occupata = () => vista.setAttribute('aria-busy', String(stato.inViaggio[fonte()]));

  function disegnaFiltri(nomi) {    // [Tutte] e una per struttura; si rifanno solo se cambiano i nomi
    if (stato.filtro !== null && !nomi.includes(stato.filtro)) stato.filtro = null;
    if (nomiFiltri === null || nomi.length !== nomiFiltri.length || nomi.some((n, i) => n !== nomiFiltri[i])) {
      nomiFiltri = nomi;
      filtri.replaceChildren(...[null].concat(nomi).map(n => {
        const b = el('button', {type: 'button', 'aria-pressed': 'false'}, n === null ? 'Tutte' : [el('bdi', {}, n)]);
        b.addEventListener('click', () => {
          stato.filtro = n;
          disegna();
        });
        return b;
      }));
    }
    [...filtri.children].forEach((b, i) => b.setAttribute('aria-pressed', String((i === 0 ? null : nomi[i - 1]) === stato.filtro)));
  }

  // la fascia del gruppo (senza filtro) e i riquadri delle strutture scelte; righe: [{st, nome, errori, ...}]
  function vistaStrutture(righe, laFascia, ilRiquadro) {
    disegnaFiltri(righe.map(r => r.nome));
    const scelte = righe.filter(r => stato.filtro === null || r.nome === stato.filtro);
    return (stato.filtro === null ? [laFascia()] : []).concat([el('div', {class: 'riquadri'}, scelte.map(ilRiquadro))]);
  }

  const nonValidi = () => {
    disegnaFiltri([]);
    return [el('p', {class: 'avviso grave'}, 'dati non validi: non li mostro')];
  };

  function vistaOggi(p) {
    if (!pacchettoDaMostrare(p, 'oggi')) return nonValidi();
    const oggi = oggiItaliano();
    const ora = 'dati delle ' + Number(p.creato.slice(11, 13)) + ':' + p.creato.slice(14, 16);
    const righe = p.strutture.map((st, i) => {
      const errori = erroriStruttura(st, i);
      return {st: st, nome: nomeStruttura(st, i), errori: errori, diOggi: !errori.length && st.giorno === oggi};
    });
    return vistaStrutture(righe, () => fascia(righe, oggi), r => riquadro(r, ora));
  }

  function vistaPeriodo(p, chiave) {
    if (!pacchettoDaMostrare(p, 'storico')) return nonValidi();
    const giorno = p.creato.slice(0, 10);
    const righe = p.strutture.map((st, i) => ({st: st, nome: nomeStruttura(st, i), errori: erroriStruttura(st, i, giorno)}));
    return vistaStrutture(righe, () => fasciaPeriodo(righe, chiave, giorno), r => riquadroPeriodo(r, chiave, giorno));
  }

  // su Pages, il testo che sta al posto dei numeri di un file
  const avviso = testo => {
    disegnaFiltri([]);
    return [el('section', {class: 'riquadro senza-dati'}, [el('p', {class: 'avviso'}, testo)])];
  };

  function disegna() {    // la vista della scheda scelta si rifa' da capo: mai elementi aggiunti a quelli di prima
    const tipo = fonte(), letto = stato.dati[tipo], parti = [];
    if (stato.rete[tipo]) parti.push(el('p', {class: 'avviso rete', role: 'status'}, 'non riesco a leggere i dati: riprovo tra poco'));
    if (letto && letto.avviso) parti.push(...avviso(letto.avviso));
    else if (letto) parti.push(...(tipo === 'oggi' ? vistaOggi(letto.pacchetto) : vistaPeriodo(letto.pacchetto, stato.scheda)));
    else if (!stato.rete[tipo]) parti.push(el('p', {class: 'nota'}, 'carico i dati…'));
    vista.replaceChildren(...parti);
    occupata();
    [...schede.children].forEach((b, i) => b.setAttribute('aria-pressed', String(SCHEDE[i] === stato.scheda)));
  }

  // Un testo al posto di tutta la pagina, che si ferma: niente giri, e se arriva una lettura ancora in viaggio disegna
  // in elementi che nella pagina non ci sono piu'
  function paginaIntera(testo) {
    clearInterval(giro);
    document.body.textContent = '';         // non replaceChildren: un browser troppo vecchio puo' non averlo
    document.body.appendChild(el('p', {class: 'messaggio', role: 'alert'}, testo));
  }

  // Una lettura alla volta: se la precedente non e' finita, questa si salta. Ogni pacchetto si disegna appena arriva
  // (Oggi non aspetta lo storico) e rifa' la vista solo se e' quello della scheda scelta.
  function aggiorna(conStorico) {
    if (inCorso) return;
    inCorso = true;
    stato.inViaggio = {oggi: true, storico: conStorico !== false};
    occupata();
    aggiornaBottone.disabled = true;
    carica(conStorico, (tipo, letto) => {
      if (letto.intera) {
        paginaIntera(letto.intera);
        return;
      }
      stato.inViaggio[tipo] = false;
      stato.rete[tipo] = Boolean(letto.rete);
      if (!letto.rete) stato.dati[tipo] = letto;      // con la rete giu' restano i numeri dell'ultima lettura
      if (tipo === fonte()) disegna();
    }).finally(() => {
      inCorso = false;
      aggiornaBottone.disabled = false;
      occupata();
    });
  }

  function scegliStile(s) {
    document.documentElement.setAttribute('data-stile', s);
    document.querySelectorAll('#stili button').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.stile === s)));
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
    ['visite per giorno', 'i fatti di ogni giorno del periodo.'],
    ['interventi di sala', 'gli interventi delle sale operatorie, negli stessi cinque stati; solo il totale.'],
    ['incassi', 'i pagamenti segnati in cassa, per giorno di pagamento e per modo di pagamento.', 'direzione'],
    ['—', 'un numero che non si può dire: una percentuale senza divisore (nessuno doveva venire, nessun minuto di '
      + 'turno) o una somma troppo grande.'],
  ];

  function comeSiContano() {
    const note = COME_SI_CONTANO.filter(([, , solo]) => !solo || solo === PUBBLICO);
    return el('details', {class: 'come-si-contano'}, [el('summary', {}, 'Come si contano'),
      el('dl', {}, note.flatMap(([cosa, come]) => [el('dt', {}, cosa), el('dd', {}, come)])),
      el('p', {class: 'nota'}, 'Il cruscotto conta come il Riepilogo del periodo, non come la pagina Statistiche, che '
        + 'lascia fuori i non presentati.')]);
  }

  function pagina() {     // i pulsanti, la prima lettura e quelle dopo
    vista = document.getElementById('vista');
    filtri = document.getElementById('filtri');
    schede = document.getElementById('schede');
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
    [...schede.children].forEach((b, i) => {
      b.disabled = false;
      b.addEventListener('click', () => {
        stato.scheda = SCHEDE[i];
        disegna();
      });
    });
    vista.after(comeSiContano());
    aggiornaBottone.addEventListener('click', () => aggiorna(true));
    disegna();          // «carico i dati…» finche' non arriva oggi
    aggiorna(true);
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
