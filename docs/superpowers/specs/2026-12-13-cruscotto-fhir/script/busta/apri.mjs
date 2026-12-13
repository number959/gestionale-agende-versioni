// La pagina del cruscotto, ridotta all'apertura della busta, in Node con le sole API del browser
// (globalThis.crypto.subtle, atob, btoa, TextEncoder/TextDecoder): niente Buffer, niente librerie.
// La busta del progetto: 10.1-10.5 con A2 (elenco con `file`), A11 (riempimento: chi apre toglie gli spazi in fondo),
// B44-B47. Uso: node apri.mjs <cartella fatta da chiudi.py> [test-vectors.json del CFRG]
import { readFileSync } from 'node:fs';

const BLOCCO = { oggi: 4096, storico: 65536 };          // A11
const MASSIMO_PACCHETTO = 2 * 1024 * 1024;              // B45: contato prima del riempimento
const MASSIMO_INTESTAZIONE = 4096;
const MASSIMO_ELENCO = 256 * 1024;

const subtle = globalThis.crypto.subtle;
const testo = new TextEncoder();
const leggi = new TextDecoder('utf-8', { fatal: true });

// ---------------------------------------------------------------- byte e base64url (senza =)
function daB64u(t) {
  if (typeof t !== 'string' || !/^[A-Za-z0-9_-]*$/.test(t) || t.length % 4 === 1) throw new Error('base64url non valido');
  const s = atob(t.replace(/-/g, '+').replace(/_/g, '/') + '='.repeat((4 - (t.length % 4)) % 4));
  return Uint8Array.from(s, (c) => c.charCodeAt(0));
}
function aB64u(b) {
  let s = '';
  for (const x of b) s += String.fromCharCode(x);
  return btoa(s).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
}
const daHex = (h) => Uint8Array.from(h.match(/../g) || [], (x) => parseInt(x, 16));
const aHex = (b) => Array.from(b, (x) => x.toString(16).padStart(2, '0')).join('');
function unisci(...parti) {
  const u = new Uint8Array(parti.reduce((n, p) => n + p.length, 0));
  let i = 0;
  for (const p of parti) { u.set(p, i); i += p.length; }
  return u;
}
const due = (n) => Uint8Array.of(n >> 8, n & 255);

// ---------------------------------------------------------------- HPKE, RFC 9180: modo base, apertura in un colpo
// DHKEM(P-256, HKDF-SHA256) = 0x0010, HKDF-SHA256 = 0x0001, AES-256-GCM = 0x0002
const ID_KEM = unisci(testo.encode('KEM'), due(0x0010));
const ID_HPKE = unisci(testo.encode('HPKE'), due(0x0010), due(0x0001), due(0x0002));
const V1 = testo.encode('HPKE-v1');
async function hmac(chiave, dati) {
  // un sale vuoto vale come 32 zeri (RFC 5869); WebCrypto non importa chiavi HMAC vuote
  const k = await subtle.importKey('raw', chiave.length ? chiave : new Uint8Array(32), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']);
  return new Uint8Array(await subtle.sign('HMAC', k, dati));
}
const estrai = (sale, id, etichetta, ikm) => hmac(sale, unisci(V1, id, testo.encode(etichetta), ikm));
async function espandi(prk, id, etichetta, info, n) { // n <= 32: basta il primo blocco
  return (await hmac(prk, unisci(due(n), V1, id, testo.encode(etichetta), info, Uint8Array.of(1)))).slice(0, n);
}
async function chiaviHpke(privata, pkRm, enc, info) {
  const pkE = await subtle.importKey('raw', enc, { name: 'ECDH', namedCurve: 'P-256' }, false, []);
  const dh = new Uint8Array(await subtle.deriveBits({ name: 'ECDH', public: pkE }, privata, 256));
  const prk = await estrai(new Uint8Array(), ID_KEM, 'eae_prk', dh);
  const condiviso = await espandi(prk, ID_KEM, 'shared_secret', unisci(enc, pkRm), 32);
  const ctx = unisci(Uint8Array.of(0),
    await estrai(new Uint8Array(), ID_HPKE, 'psk_id_hash', new Uint8Array()),
    await estrai(new Uint8Array(), ID_HPKE, 'info_hash', info));
  const segreto = await estrai(condiviso, ID_HPKE, 'secret', new Uint8Array());
  return { condiviso, ctx, chiave: await espandi(segreto, ID_HPKE, 'key', ctx, 32),
           nonce: await espandi(segreto, ID_HPKE, 'base_nonce', ctx, 12) };
}
async function apriSigillo(privata, pkRm, sigillo, info, aad = new Uint8Array(), seq = 0) {
  const { chiave, nonce } = await chiaviHpke(privata, pkRm, sigillo.slice(0, 65), info);
  for (let i = 0; i < 4; i++) nonce[11 - i] ^= (seq >>> (8 * i)) & 255; // la busta usa solo seq 0; i vettori arrivano a 256
  const k = await subtle.importKey('raw', chiave, 'AES-GCM', false, ['decrypt']);
  return new Uint8Array(await subtle.decrypt({ name: 'AES-GCM', iv: nonce, additionalData: aad, tagLength: 128 }, k, sigillo.slice(65)));
}

// ---------------------------------------------------------------- chiavi
// 10.5: dal collegamento solo i 32 byte segreti; la meta' pubblica (65 byte, 0x04||X||Y) viene dall'elenco firmato
async function chiaveDiLettura(k32, punto65) {
  if (k32.length !== 32 || punto65.length !== 65 || punto65[0] !== 4) throw new Error('chiave di lettura di forma sbagliata');
  const jwk = { kty: 'EC', crv: 'P-256', x: aB64u(punto65.slice(1, 33)), y: aB64u(punto65.slice(33)), d: aB64u(k32) };
  return subtle.importKey('jwk', jwk, { name: 'ECDH', namedCurve: 'P-256' }, false, ['deriveBits']);
}
const timbro = (spkiB64u) => subtle.importKey('spki', daB64u(spkiB64u), { name: 'ECDSA', namedCurve: 'P-384' }, false, ['verify']);
async function firmaGiusta(chiave, firma96, dati) {
  if (firma96.length !== 96) return false;
  return subtle.verify({ name: 'ECDSA', hash: 'SHA-384' }, chiave, firma96, dati);
}
async function impronta(spkiB64u) { // 10.1: SHA-256 dello SPKI DER, primi 100 bit in base32 RFC 4648, gruppi di 4
  const h = new Uint8Array(await subtle.digest('SHA-256', daB64u(spkiB64u)));
  const A = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ234567';
  let bit = '';
  for (const x of h.slice(0, 13)) bit += x.toString(2).padStart(8, '0');
  let t = '';
  for (let i = 0; i < 100; i += 5) t += A[parseInt(bit.slice(i, i + 5), 2)];
  return t.match(/.{4}/g).join('-');
}

// ---------------------------------------------------------------- la pagina: elenco, collegamento, busta
async function leggiElenco(el, timbroGruppoMeta) {
  if (JSON.stringify(el).length > MASSIMO_ELENCO) throw new Error('elenco: oltre 256 KB');
  const g = await timbro(timbroGruppoMeta);
  // B46: la firma e' sui byte ASCII del testo base64url di «contenuto», cosi' com'e' scritto
  if (!(await firmaGiusta(g, daB64u(el.firma), testo.encode(el.contenuto)))) throw new Error('elenco: firma non valida');
  const c = JSON.parse(leggi.decode(daB64u(el.contenuto)));
  if (c.formato !== 'cruscotto-elenco/1') throw new Error('elenco: formato sconosciuto');
  if (c.gruppo.timbro !== timbroGruppoMeta) throw new Error('elenco: timbro del gruppo diverso da quello della pagina');
  // A2: niente piu' «pagina»; «file» = {percorso: sha256 esadecimale minuscolo} di tutto lo spazio tranne elenco.json
  const f = c.file;
  if ('pagina' in c || !f || typeof f !== 'object' || Array.isArray(f) || !Object.keys(f).length || 'elenco.json' in f ||
      !Object.entries(f).every(([k, v]) => typeof k === 'string' && /^[0-9a-f]{64}$/.test(v))) {
    throw new Error('elenco: lista «file» mancante o di forma sbagliata');
  }
  return c;
}
function leggiCollegamento(hash) {
  const q = new URLSearchParams(hash.replace(/^#/, ''));
  const m = /^([a-z][a-z0-9-]{1,30})\.([1-9][0-9]*)$/.exec(q.get('p') || '');
  const k = q.get('k') || '';
  if (!m || !/^[A-Za-z0-9_-]{43}$/.test(k)) throw new Error('collegamento non valido');
  return { pubblico: m[1], generazione: Number(m[2]), k: daB64u(k) };
}
async function apriBusta(busta, elenco, coll, attese) {
  const testa = daB64u(busta.intestazione);
  if (testa.length > MASSIMO_INTESTAZIONE) throw new Error('intestazione oltre 4 KB');
  const t = JSON.parse(leggi.decode(testa));
  const st = elenco.strutture.find((s) => s.codice === t.struttura);
  if (!st) throw new Error('struttura non nell\'elenco');
  const ok = await firmaGiusta(await timbro(st.timbro), daB64u(busta.firma), testo.encode(busta.intestazione + '.' + busta.sigillo));
  if (!ok) throw new Error('firma non valida (timbro sconosciuto o busta cambiata)');
  if (t.formato !== 'cruscotto-busta/1' || t.struttura !== attese.struttura || t.file !== attese.file) throw new Error('busta di un\'altra struttura o di un altro file');
  if (t.pubblico !== coll.pubblico || t.generazione !== coll.generazione) throw new Error('busta di un altro pubblico o di un\'altra generazione');
  const pub = elenco.pubblici.find((p) => p.codice === coll.pubblico && p.generazione === coll.generazione);
  if (!pub) throw new Error('collegamento sostituito');
  const pkRm = daB64u(pub.chiave_pubblica);
  const privata = await chiaveDiLettura(coll.k, pkRm);
  let riempito;
  try {
    riempito = await apriSigillo(privata, pkRm, daB64u(busta.sigillo), testa); // info = i byte decodificati dell'intestazione
  } catch (e) {
    throw new Error('sigillo che non si apre (' + e.name + ')');
  }
  // A11: il pacchetto arriva riempito di spazi fino al multiplo del blocco; si tolgono gli spazi in fondo
  if (riempito.length % BLOCCO[t.file] !== 0) throw new Error(`busta non riempita a multipli di ${BLOCCO[t.file]} byte`);
  let fine = riempito.length;
  while (fine > 0 && riempito[fine - 1] === 0x20) fine--;
  const chiaro = riempito.subarray(0, fine);
  if (chiaro.length > MASSIMO_PACCHETTO) throw new Error('pacchetto oltre 2 MB');
  return { testa: t, pacchetto: JSON.parse(leggi.decode(chiaro)), byte: chiaro, riempito: riempito.length, privata };
}

// ---------------------------------------------------------------- prove
let falliti = 0;
const esito = (bene, msg) => { if (!bene) falliti++; console.log((bene ? 'ok      ' : 'SBAGLIATO ') + msg); };

async function vettoreCfrg(percorso) {
  const tutti = JSON.parse(readFileSync(percorso, 'utf-8'));
  const v = tutti.filter((x) => x.mode === 0 && x.kem_id === 16 && x.kdf_id === 1 && x.aead_id === 2);
  esito(v.length === 1, `CFRG: un vettore per modo 0, kem 0x0010, kdf 0x0001, aead 0x0002 (trovati ${v.length})`);
  const x = v[0];
  const priv = await chiaveDiLettura(daHex(x.skRm), daHex(x.pkRm)); // stessa strada del collegamento: 32 byte + punto
  const c = await chiaviHpke(priv, daHex(x.pkRm), daHex(x.enc), daHex(x.info));
  esito(aHex(c.condiviso) === x.shared_secret, 'CFRG: shared_secret uguale');
  esito(aHex(c.ctx) === x.key_schedule_context, 'CFRG: key_schedule_context uguale');
  esito(aHex(c.chiave) === x.key && aHex(c.nonce) === x.base_nonce, 'CFRG: key e base_nonce uguali');
  let giusti = 0;
  for (let i = 0; i < x.encryptions.length; i++) {
    const e = x.encryptions[i];
    const pt = await apriSigillo(priv, daHex(x.pkRm), unisci(daHex(x.enc), daHex(e.ct)), daHex(x.info), daHex(e.aad), i);
    if (aHex(pt) === e.pt) giusti++;
  }
  esito(giusti === x.encryptions.length, `CFRG: ${giusti} cifrati su ${x.encryptions.length} aperti uguali al testo atteso`);
}

async function main() {
  const C = process.argv[2];
  const j = (n) => JSON.parse(readFileSync(`${C}/${n}`, 'utf-8'));
  const pagina = j('prova.json');
  if (process.argv[3]) await vettoreCfrg(process.argv[3]);
  console.log('busta fatta con cryptography', pagina.cryptography);
  const elenco = await leggiElenco(j('elenco.json'), pagina.timbro_gruppo_meta);
  esito(true, `elenco firmato verificato (versione ${elenco.versione})`);
  esito(Object.keys(elenco.file).length > 0, `elenco con la lista file: ${Object.keys(elenco.file).length} file (${Object.keys(elenco.file).join(', ')})`);
  for (const n of ['elenco-cambiato.json', 'elenco-firmato-da-altri.json', 'elenco-con-pagina.json']) {
    try { await leggiElenco(j(n), pagina.timbro_gruppo_meta); esito(false, `${n} accettato`); }
    catch (e) { esito(true, `${n} rifiutato: ${e.message}`); }
  }
  const dir = leggiCollegamento(pagina.collegamenti.direzione);
  const rep = leggiCollegamento(pagina.collegamenti.reparto);
  esito(pagina.collegamenti.direzione.split('k=')[1].length === 43, 'k= di 43 caratteri');
  const attese = { struttura: 'centro-nord', file: 'oggi' };
  const sha = async (b) => aHex(new Uint8Array(await subtle.digest('SHA-256', b)));
  const buona = await apriBusta(j('busta-buona.json'), elenco, dir, attese);
  esito(await sha(buona.byte) === pagina.sha256.buona, `busta buona aperta: pacchetto uguale a quello chiuso in Python (${buona.byte.length} byte, riempito a ${buona.riempito}, ${buona.pacchetto.entry.length} voci)`);
  const dieci = await apriBusta(j('busta-dieci.json'), elenco, dir, attese);
  const conta = (p) => p.entry.find((v) => v.resource.resourceType === 'MeasureReport' &&
    v.resource.identifier[0].value.includes('/da-confermare/')).resource.group[0].population[0].count;
  esito(await sha(dieci.byte) === pagina.sha256.dieci && conta(buona.pacchetto) === 9 && conta(dieci.pacchetto) === 10 &&
    JSON.stringify(j('busta-dieci.json')).length === JSON.stringify(j('busta-buona.json')).length,
    `da confermare 9 -> 10: pacchetto ${buona.byte.length} -> ${dieci.byte.length} byte, busta uguale (${JSON.stringify(j('busta-dieci.json')).length} byte)`);
  const st = await apriBusta(j('busta-storico.json'), elenco, dir, { struttura: 'centro-nord', file: 'storico' });
  esito(await sha(st.byte) === pagina.sha256.storico && st.riempito % 65536 === 0,
    `busta dello storico aperta: ${st.byte.length} byte, riempito a ${st.riempito} (${st.riempito / 65536} x 65536), ${st.pacchetto.entry.length} voci`);
  esito(buona.privata.extractable === false, 'chiave di lettura importata come non esportabile');
  try { await subtle.exportKey('jwk', buona.privata); esito(false, 'la chiave si esporta'); }
  catch (e) { esito(true, `exportKey rifiutato (${e.name})`); }
  const casi = [['busta-byte-cambiato.json', dir], ['busta-carattere-cambiato.json', dir], ['busta-timbro-altra-struttura.json', dir],
    ['busta-chiave-altro-pubblico.json', dir], ['busta-lucchetto-altro-pubblico.json', dir],
    ['busta-sigillo-cambiato-rifirmato.json', dir], ['busta-intestazione-cambiata-rifirmata.json', dir],
    ['busta-senza-riempimento.json', dir], ['busta-buona.json', rep]];
  for (const [n, coll] of casi) {
    try { await apriBusta(j(n), elenco, coll, attese); esito(false, `${n} con il collegamento ${coll.pubblico}: APERTA`); }
    catch (e) { esito(true, `${n} con il collegamento ${coll.pubblico}: rifiutata · ${e.message}`); }
  }
  // senza il controllo dell'intestazione: la chiave di reparto sulla busta della direzione deve fallire nel sigillo
  const pubRep = elenco.pubblici.find((p) => p.codice === 'reparto');
  try {
    await apriSigillo(await chiaveDiLettura(rep.k, daB64u(pubRep.chiave_pubblica)), daB64u(pubRep.chiave_pubblica),
      daB64u(j('busta-buona.json').sigillo), daB64u(j('busta-buona.json').intestazione));
    esito(false, 'chiave di reparto apre il sigillo della direzione');
  } catch (e) { esito(true, `chiave di un altro pubblico, anche saltando i controlli: il sigillo non si apre (${e.name})`); }
  // k di reparto con il punto della direzione: WebCrypto lo rifiuta all'import o il sigillo non si apre
  try {
    const pubDir = elenco.pubblici.find((p) => p.codice === 'direzione');
    const pk = daB64u(pubDir.chiave_pubblica);
    await apriSigillo(await chiaveDiLettura(rep.k, pk), pk, daB64u(j('busta-buona.json').sigillo), daB64u(j('busta-buona.json').intestazione));
    esito(false, 'k di un altro pubblico con il punto giusto apre');
  } catch (e) { esito(true, `k di un altro pubblico con il punto della direzione: rifiutata (${e.name}: ${e.message.slice(0, 60)})`); }
  // impronte: le calcola anche la pagina e devono essere quelle di Python
  const imp = { gruppo: await impronta(elenco.gruppo.timbro) };
  for (const s of elenco.strutture) imp[s.codice] = await impronta(s.timbro);
  esito(JSON.stringify(imp) === JSON.stringify(pagina.impronte_python), `impronte uguali a Python: ${JSON.stringify(imp)}`);
  console.log(falliti ? `${falliti} PROVE SBAGLIATE` : 'tutte le prove giuste');
  process.exitCode = falliti ? 1 : 0;
}
main().catch((e) => { console.error('ERRORE', e); process.exitCode = 2; });
