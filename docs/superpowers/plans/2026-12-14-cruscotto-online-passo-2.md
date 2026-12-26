# Cruscotto online, passo 2: i numeri chiusi a chiave e mandati su GitHub — piano

> **Per chi esegue (agenti):** SOTTO-SKILL OBBLIGATORIA: superpowers:subagent-driven-development (consigliata) o
> superpowers:executing-plans, un compito alla volta. I passi usano le caselle (`- [ ]`).

**Obiettivo:** ogni 30 minuti, nelle ore di apertura, il programma chiude i pacchetti del passo 1 in buste cifrate (una
chiave per la Direzione, una per il Reparto) e le carica in un progetto GitHub; la pagina del cruscotto, quando sta su
GitHub Pages, legge le buste con la chiave scritta nel collegamento e dice quando i dati sono in ritardo.

**Architettura:** tre moduli nuovi accanto a `cruscotto_online.py`. `cruscotto_busta.py` fa chiavi, buste e segreti
protetti, ed è l'unico che importa `cryptography` (solo dentro le funzioni). `cruscotto_invio.py` carica su GitHub
(cinque chiamate della Git Data API) e tiene il lavoro in sottofondo con i suoi orari, lo stato, il registro e le
notifiche. `cruscotto_configura.py` è la pagina *Configura → Cruscotto online*. `cruscotto_online.py` aggiunge gli
orari fissi, `prossimo` e `fine_giornata` nei pacchetti, i numeri delle stanze salvati e `pacchetto_controllato`. La
pagina statica resta una: su un indirizzo `*.github.io` legge le buste da `raw.githubusercontent.com`, altrove fa
esattamente quello che fa al passo 1.

**Tecnologie:** Python 3, Flask, SQLAlchemy; `cryptography` (AES-256-GCM), l'unica libreria nuova; `urllib` per GitHub;
reportlab (già nel programma) per il QR; nella pagina Web Crypto (`crypto.subtle`), senza librerie; prove con gli
script `prove_*.py`, un GitHub finto in HTTPS su 127.0.0.1 e Playwright.

**Progetto:** `docs/superpowers/specs/2026-12-13-cruscotto-fhir-design.md` con la nota in cima (la prima versione ha
solo i numeri del nostro programma) e il piano del passo 1 (`2026-12-13-cruscotto-online-passo-1.md`: «Fuori da questo
passo» e le decisioni R1–R12). La busta, il trasporto e i ritmi sono decisi qui, nelle sezioni Formati e Testi e nelle
decisioni D1–D27 in fondo. Da quel progetto **non** si fanno: buste a chiave pubblica, timbri, elenco firmato, pubblico
Prova, FHIR, kit.

## Vincoli di tutto il lavoro

- Worktree `/tmp/lc`, ramo `lavoro-cruscotto`. Si scrive in `gestionale/`; alla fine di ogni compito
  `python strumenti/allinea_animata.py --copia`, lanciato dentro `gestionale/`, porta i file comuni (anche i nuovi) in
  `gestionale-animata/`; i file propri (`LEGGIMI.md` e gli altri che lo script dice diversi) si adattano a mano.
- Italiano semplice in pagina, messaggi, commenti e documenti: chi usa il programma è la segreteria.
- Mai dati veri. Nelle prove solo nomi inventati: strutture Centro Nord, Centro Sud, Poliambulatorio Mare; medici
  Fintini, Esempietti, Provolo; la paziente «Trappola Fittizia»; l'organizzazione GitHub `organizzazione-finta`. Nei
  file nuovi nessun nome vero di clinica, gruppo, persone o luoghi (il prototipo e `seed.py` ne contengono: da lì non
  si copia niente).
- Nessuna chiamata al GitHub vero né ad altri siti. Nelle prove un GitHub finto in HTTPS su 127.0.0.1 (certificato
  fatto con openssl come in `prove_16.py`, alla prima prova che lo usa, non all'import) e, nel browser, `page.route`
  per `https://organizzazione-finta.github.io/` e `https://raw.githubusercontent.com/`. `prove_cruscotto_invio.py`
  mette in cima `os.environ['NO_PROXY'] = os.environ['no_proxy'] = '127.0.0.1,localhost'` (come `prove_112.py`) e,
  dal Compito 3, prima di ogni prova `cruscotto_invio.API = 'https://127.0.0.1:1'`.
- Chiavi, permesso (il token di GitHub), collegamenti, QR, buste e l'intestazione `Authorization` mai nel registro
  (`logging`), in un indirizzo (tranne il frammento `#` del collegamento), in un messaggio d'errore, nel repository o
  nelle prove. Nelle prove solo valori finti fatti lì: `bytes(range(32))`, `bytes(range(32, 64))`, `'permesso_finto_123'`.
- Una sola libreria nuova: `cryptography>=51.0.1,<52`, importata solo da `cruscotto_busta.py` e solo dentro le funzioni;
  negli altri file la parola `cryptography` non c'è, neanche nei commenti. Senza di lei il programma parte e funziona;
  il cruscotto resta spento e lo dice.
- I moduli si usano attraverso il modulo (`import cruscotto_busta` e `cruscotto_busta.disponibile()`, `import modelli`
  e `modelli.scrivi_impostazione(…)`; la busta arriva a DPAPI con `import invii` e `invii._dpapi`), mai con
  `from … import` delle funzioni che le prove sostituiscono.
- Ore: nei pacchetti e nella pagina l'ora italiana scritta `AAAA-MM-GGTHH:MM`; `adesso` senza fuso, come in tutto il
  programma.
- Pagina: le regole del passo 1 (mai `innerHTML`, `outerHTML`, `insertAdjacentHTML`, `document.write`, `eval`,
  `new Function`, attributi `on*` o `style` scritti con testo dei dati; nessuna risorsa esterna; solo `createElement`
  e `textContent`).
- Il programma di prova (`TZ=Europe/Rome python strumenti/demo.py --porta 5811`, 5812 per l'animata) non avvia i lavori
  in sottofondo: non manda niente. Mai le porte 5000–5002, 5050, 5080, 5085; si spengono solo i programmi avviati da sé.
- Prove: ogni compito fa girare le sue raccolte nelle due cartelle; `python strumenti/tutte_le_prove.py` nelle due
  cartelle ai Compiti 4, 5 e 7; con `--browser http://127.0.0.1:5811` (5812) ai Compiti 6 e 7. Ogni guasto che c'era
  già prima di questo ramo si scrive con il motivo.
- Commit in italiano, per percorso (`git add -- <percorsi> && git commit -F <messaggio fuori dal repository> --
  <percorsi>`), con le due righe finali di attribuzione dei commit precedenti del ramo. Dopo ogni compito
  `git push -u origin lavoro-cruscotto`. Niente fusioni nel ramo principale, versioni, pubblicazioni; nessun progetto
  GitHub creato e niente caricato davvero.

## Formati

### La busta

Ogni file dei dati (tranne `README.md`) è una busta, in JSON compatto:

```json
{"intestazione":"<base64url senza = dei byte dell'intestazione>","sigillo":"<base64url senza = di IV + cifrato + etichetta>"}
```

- Intestazione: JSON compatto, con queste chiavi in quest'ordine e nessuno spazio:
  `{"formato":"cruscotto-busta-aes/1","pubblico":"direzione","generazione":1,"file":"oggi"}`. `pubblico` è `direzione`
  o `reparto`; `generazione` un intero da 1 a 999999 (quella della chiave del pubblico); `file` è `oggi` o `storico`.
- Cifratura: AES-256-GCM con la chiave di 32 byte del pubblico; IV di 12 byte nuovo a ogni busta (`os.urandom`);
  dati aggiunti (AAD) = i byte dell'intestazione; etichetta di 16 byte. Il sigillo è IV + cifrato + etichetta.
- Testo in chiaro: il pacchetto in JSON compatto (`separators=(',', ':')`, `ensure_ascii=False`, `allow_nan=False`),
  in UTF-8, allungato con spazi fino al multiplo successivo di 4096 byte (`oggi`) o di 65536 (`storico`); un testo che
  è già un multiplo resta com'è. Il pacchetto prima degli spazi è al massimo 2.097.152 byte.

I file stanno nella radice del progetto `<org>/dati-1`, ramo `main`: `direzione-oggi.json`, `direzione-storico.json`,
`reparto-oggi.json`, `reparto-storico.json` e `README.md` (il testo `README` della sezione Testi, in chiaro). Il
pacchetto «oggi» è uno solo e si chiude due volte, una per chiave.

### Il collegamento

`https://<org>.github.io/cruscotto/#p=<pubblico>.<generazione>&k=<chiave>`: la chiave in base64url senza `=`, 43
caratteri. Nel frammento ci sono esattamente `p` e `k`.

### I pacchetti: cosa cambia

- «oggi»: `prossimo` dopo `creato`; in ogni struttura `fine_giornata`, dopo `nome`.
- «storico» (Direzione e Reparto): `prossimo` dopo `creato`.
- Tutti e due sono `AAAA-MM-GGTHH:MM` (ora italiana) o `null`: foglia nuova `'ora o null'` nei controlli, Python e
  JavaScript, con il messaggio «deve essere giorno e ora, come 2026-12-11T10:30, o null». Nessuna regola che li
  confronti con altri campi. `formato` resta 1.

### Giorni di invio e orari fissi

- Una struttura attiva manda in un giorno se per `servizi.Regole` è un giorno di apertura (`giorno_di_apertura`) senza
  `chiusura` e senza `chiude_festivo`, oppure se quel giorno ha almeno un appuntamento in `modelli.STATI_ATTIVI` in una
  sua stanza che non è una sala operatoria (`tipo != ambulatori.TIPO_SALA`).
- Finestra di quel giorno: da `apertura` − 30 minuti a `chiusura` + 30 minuti (con 8–20: 7:30–20:30), tagliata dentro
  il giorno: al più dalle 0:00 alle 23:59.
- Orari fissi del giorno: per ogni struttura che manda, l'inizio della finestra + k·30 minuti fino alla fine, più la
  fine; poi l'unione su tutte le strutture. Con 8–20 sono 27: 7:30, 8:00, …, 20:30.
- `prossimo` di «oggi»: il primo orario fisso strettamente dopo `creato`, cercando nei giorni da oggi a oggi + 61
  compresi. `prossimo` dello storico: il primo orario del primo giorno di invio fra il giorno dopo `creato` e il giorno
  di `creato` + 62, compresi. Se non c'è: `null`.
- `fine_giornata`: la fine della finestra di oggi di quella struttura, `null` se oggi non manda.

### Le impostazioni (tabella `impostazioni`; `VERSIONE_SCHEMA` resta 12)

| chiave | valore |
| --- | --- |
| `cruscotto_acceso` | `'1'` acceso; altro spento |
| `cruscotto_org` | il nome dell'organizzazione GitHub |
| `cruscotto_permesso` | il permesso, protetto (`cruscotto_busta.proteggi`) |
| `cruscotto_permesso_del` | il giorno in cui è stato salvato, `AAAA-MM-GG` |
| `cruscotto_permesso_scade` | la scadenza letta da GitHub, `AAAA-MM-GG`, o vuoto |
| `cruscotto_chiave_direzione`, `cruscotto_chiave_reparto` | la chiave in base64url, protetta |
| `cruscotto_generazione_direzione`, `cruscotto_generazione_reparto` | intero da 1 |
| `cruscotto_stanze` | JSON `{"<id stanza>": [<id struttura>, <numero>]}` |
| `cruscotto_storico_del` | il giorno dell'ultimo storico mandato, `AAAA-MM-GG` |
| `cruscotto_togli` | `'1'`: al prossimo passo si toglie tutto da GitHub |
| `cruscotto_invii` | JSON, gli ultimi 20 `{"ora", "esito", "riuscito"}`, il più nuovo prima |
| `cruscotto_errore` | l'errore che blocca, vuoto se non c'è |
| `cruscotto_ultimo_ok` | l'ora dell'ultimo invio riuscito con l'organizzazione salvata, `AAAA-MM-GGTHH:MM`, o vuoto |

## Testi

Esatti, da usare così. Nel programma:

```python
# cruscotto_busta.py
NON_PARTE = "Il cruscotto online non può partire: manca un pezzo del programma. Avvisa Giovanni."
NON_PROTEGGE = "Windows non riesce a proteggere i segreti del cruscotto su questo PC: il cruscotto resta spento. Avvisa Giovanni."
CHIAVI_ILLEGGIBILI = ("Le chiavi del cruscotto non si leggono su questo PC o con questo utente di Windows: crea chiavi "
                      "nuove in Configura → Cruscotto online e ridai i collegamenti di persona.")
PERMESSO_ILLEGGIBILE = ("Il permesso del cruscotto non si legge su questo PC o con questo utente di Windows: incollane "
                        "uno nuovo in Configura → Cruscotto online.")
# cruscotto_invio.py
PERMESSO_RIFIUTATO = ("GitHub non accetta il permesso, o il nome dell'organizzazione è sbagliato: controlla il nome, o "
                      "chiedi a Giovanni un permesso nuovo. Se il permesso è nuovo, Giovanni deve ancora approvarlo.")
SPAZIO_VUOTO = "Lo spazio dei dati su GitHub è vuoto: va creato con «Add a README». Avvisa Giovanni."
RIFIUTA = "GitHub rifiuta il caricamento nello spazio dei dati: avvisa Giovanni."
OROLOGIO = "L'orologio di questo PC è sbagliato di %d minuti."
NON_RAGGIUNGIBILE = "internet non raggiungibile: riprovo più tardi"
NON_RISPONDE = "GitHub non risponde: riprovo più tardi"
NON_RISPONDE_ERRORE = "GitHub non risponde (errore %d): riprovo più tardi"
ASPETTARE = "GitHub chiede di aspettare: riprovo più tardi"
CERTIFICATO = "il certificato di GitHub non è valido: %s"          # %s = comune.spiega_certificato(e)
CONTROLLI = "Un pacchetto non è partito perché non ha passato i controlli. Avvisa Giovanni."
SCADE = "Il permesso scade il %s: chiedi a Giovanni quello nuovo."    # %s = GG/MM/AAAA
GUASTO = "Il cruscotto ha avuto un errore del programma: avvisa Giovanni."
DA_UNA_COPIA = ("il database è stato rimesso da una copia, o riparato. Se dopo quella copia hai cambiato una chiave, "
                "cambiala di nuovo; poi, se vuoi ancora i numeri su internet, premi «Accendi».")
README = "Dati del cruscotto del gruppo, chiusi a chiave: si leggono solo con il collegamento giusto.\n"
# lo stato (cruscotto_invio.stato); %s di un'ora = «10:30» se è di oggi, «10:30 del 10/12» se no
NON_TOLTI = "Spento, ma non sono riuscito a togliere i dati da internet: %s"
TOGLIERE = "Spento: tolgo i dati da internet appena GitHub risponde."
SPENTO_ERRORE = "Spento: %s"
SPENTO = "Spento: non manda niente."
BLOCCATO = "Acceso, ma non manda: %s"
DA_UN_ORA = "Acceso: non riesco a mandare da un'ora. C'è internet?"
RIPROVO = "Acceso: ultimo invio riuscito alle %s; riprovo tra poco."
PRIMO_FALLITO = "Acceso: il primo invio non è riuscito; riprovo tra poco."
TUTTO_BENE = "Acceso: ultimo invio alle %s, tutto bene."
PRIMO_INVIO = "Acceso: il primo invio parte il %s alle %s."          # GG/MM e H:MM
NESSUN_GIORNO = "Acceso: nei prossimi due mesi non c'è un giorno di invio."
# le voci riuscite del registro: «inviati oggi», «inviati oggi e storico», «dati tolti da internet», «niente da
# togliere»; quelle fallite hanno come esito il testo dell'errore
# cruscotto_configura.py
ORG_NON_VALIDA = "Il nome dell'organizzazione ha solo lettere, numeri e trattini, al massimo 39: copialo da GitHub."
PERMESSO_NON_VALIDO = "Il permesso ha solo lettere, numeri e trattini bassi: copialo di nuovo da GitHub, tutto intero."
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
```

Nella pagina (modo Pages), a pagina intera: costanti di `cruscotto.js` con questi nomi (`TROPPO_VECCHIO` anche nel
paragrafo di `index.html`):

```text
IFRAME          Il cruscotto non si apre dentro un'altra pagina.
ESTRANEO        In questo browser c'era un programma estraneo legato al cruscotto: l'ho tolto. Avvisa Giovanni e non usare questo collegamento finché non te ne dà uno nuovo.
SOLO_HTTPS      Il cruscotto si apre solo dal suo collegamento https.
TROPPO_VECCHIO  Questo browser è troppo vecchio per aprire il cruscotto in modo sicuro. Usa Chrome, Edge, Firefox o Safari aggiornati.
SENZA_CHIAVE    Per vedere il cruscotto serve il collegamento completo, con la chiave. Chiedilo a Giovanni, di persona.
NON_APRE        Questo collegamento non apre i dati: forse è incompleto o copiato male. Chiedi a Giovanni quello giusto.
SOSTITUITO      Questo collegamento è stato sostituito. Chiedi quello nuovo.
```

e nei riquadri e nelle fasce (`%s` di un'ora = `H:MM`):

```text
in attesa dei dati con la chiave nuova
i dati sono in un formato più nuovo: aggiorna la pagina
nessun dato ancora
in ritardo: dati delle %s
nessun dato di oggi · in ritardo: dati delle %s del %s   (H:MM e GG/MM di creato)
ferma dalle %s                             (con creato non di oggi: «ferma dalle %s del %s»)
%s non manda dalle %s                      (nome della struttura, ora di creato; con creato non di oggi «… del %s»)
ferma                                      (il perché nel titolo del gruppo: «senza Centro Nord: ferma»)
%s in ritardo                              (nel titolo del gruppo, dopo i «senza»)
giornata finita · ultimi dati delle %s
nessun dato di oggi · primo invio atteso %salle %s     (primo %s: "" se è oggi, se no "lunedì 14/12 ")
in attesa di dati più nuovi di quelli delle %s
l'ora di questi dati è nel futuro: l'orologio di questo dispositivo, o del PC che li manda, è sbagliato
, storico non di oggi                      (in fondo ai quattro titoli dei periodi)
settimana e mese fermi a %s                (GG/MM: il giorno prima di creato, l'ultimo contato)
```

Restano quelli del passo 1 («dati non validi: non li mostro», «nessun dato di oggi», «dati delle H:MM», …).

## Punti da guardare in revisione

1. PC spento o in sospensione durante gli orari, orologio spostato avanti o indietro: niente raffica di invii, si
   riparte dal primo orario dopo adesso (Compito 4, `prova_orari_persi` e `prova_orologio_indietro`).
2. `raw.githubusercontent.com` che dà una copia vecchia dopo una nuova: la pagina tiene la più nuova e lo dice
   (Compito 7, `copia_vecchia`).
3. Un permesso incollato con spazi o a capo, o uno nuovo non ancora approvato (GitHub dà 403 o 404): salvato pulito; il
   testo dice di chiedere a Giovanni (Compito 5, `prova_salva`; Compito 3, `prova_errori`).
4. Database spostato su un altro PC o utente di Windows: DPAPI non legge chiavi e permesso; testo chiaro, nessun
   crollo, niente parte (Compito 1, `prova_segreti_illeggibili`; Compito 4, `prova_segreti_illeggibili`).
5. Un collegamento vecchio dopo «Cambia la chiave»: «Questo collegamento è stato sostituito…», mai numeri vecchi
   presentati come nuovi (Compito 6, `pages_sostituito`).

---

### Compito 1: la busta, le chiavi e i segreti

**File:**
- Crea: `gestionale/cruscotto_busta.py`
- Modifica: `gestionale/requirements.txt` (`cryptography>=51.0.1,<52`); `gestionale/static/icone/LICENZE.txt` (intere,
  prese dai pacchetti installati, senza numeri di versione: cryptography, la BSD fra le due a scelta; OpenSSL, Apache
  2.0, che sta dentro il modulo binario di cryptography; le librerie che `pip` installa con lei, oggi cffi e pycparser)
- Prova: crea `gestionale/prove_cruscotto_invio.py` (schema di `prove_112.py`: cartella provvisoria in `LOCALAPPDATA`,
  `import app as A`, date fisse di dicembre 2026); in `strumenti/tutte_le_prove.py` aggiungerla a `SENZA_BROWSER`

**Interfacce:**
- Usa: `invii._dpapi(dati, cifra)`; `modelli.leggi_impostazione(s, chiave, difetto)`, `scrivi_impostazione(s, chiave,
  valore)`.
- Produce:
  - `FORMATO = 'cruscotto-busta-aes/1'`, `BLOCCO = {'oggi': 4096, 'storico': 65536}`, `MASSIMO = 2097152`,
    `PUBBLICI = ('direzione', 'reparto')`; i quattro testi della sezione Testi
  - `class ErroreBusta(Exception)`: il testo è `str(e)`
  - `disponibile() -> bool`: `cryptography` si importa
  - `nuova_chiave() -> bytes` (32 byte); `testo_chiave(chiave: bytes) -> str` (base64url senza `=`)
  - `chiudi(pacchetto: dict, chiave: bytes, pubblico: str, generazione: int) -> str`: la busta, con `file =
    pacchetto['tipo']`. `ErroreBusta(NON_PARTE)` senza cryptography; `ErroreBusta` con un testo che dice cosa se
    pubblico, generazione (anche `bool`) o tipo non vanno, se uno storico è di un altro pubblico
    (`pacchetto.get('pubblico') != pubblico`), o se il pacchetto supera `MASSIMO`.
  - `proteggi(testo: str) -> str`, `svela(valore: str) -> str`, rigidi: su Windows (`sys.platform == 'win32'`, letto
    a ogni chiamata) solo `'dpapi:'` + base64 dei byte di `invii._dpapi`, e se DPAPI non va `ValueError(NON_PROTEGGE)`
    (mai il ripiego in chiaro di `invii.proteggi`); fuori da Windows solo `'chiaro:'` + base64. `svela` di un valore
    che non si legge (il prefisso dell'altro sistema, uno sconosciuto, base64 rotto, qualsiasi eccezione di DPAPI) →
    `ValueError`.
  - `chiave(s, pubblico) -> tuple[bytes, int] | None`: la chiave e la sua generazione; `None` se la chiave non c'è;
    `ValueError(CHIAVI_ILLEGGIBILI)` se non si legge, non è di 32 byte, o la generazione manca o non è un intero da 1
    a 999999.
  - `cambia_chiave(s, pubblico) -> int`: chiave nuova e generazione + 1 (la prima è 1), salvate; non fa commit.
  - `collegamento(org, pubblico, chiave, generazione) -> str`

- [ ] **Passo 1: le prove che falliscono**, con un aiuto `apri_busta(testo, chiave) -> (byte dell'intestazione,
  testo in chiaro)` che decifra con `AESGCM` direttamente:
  - `prova_busta_si_apre`: `chiudi(p_oggi, bytes(range(32)), 'direzione', 1)`: il JSON ha solo `intestazione` e
    `sigillo`; l'intestazione è esattamente
    `b'{"formato":"cruscotto-busta-aes/1","pubblico":"direzione","generazione":1,"file":"oggi"}'`; il testo in chiaro
    ha lunghezza multipla di 4096 e `json.loads(chiaro.rstrip(b' ')) == p_oggi`; con un pacchetto storico, `"file":
    "storico"` e multiplo di 65536.
  - `prova_intestazione_legata`: stesso sigillo con l'intestazione della generazione 2 → `InvalidTag`; con
    `bytes(range(32, 64))` → `InvalidTag`.
  - `prova_iv_nuovo`: due `chiudi` dello stesso pacchetto danno sigilli diversi.
  - `prova_busta_limiti`: un pacchetto di 2.097.152 byte in JSON compatto passa, uno di 2.097.153 → `ErroreBusta`;
    generazione 0, 1000000 e `True`, pubblico `'prova'`, tipo `'altro'`, uno storico del Reparto chiuso come
    `'direzione'` → `ErroreBusta`.
  - `prova_chiave_e_collegamento`: `len(nuova_chiave()) == 32` e due chiavi diverse; `testo_chiave(bytes(range(32)))`
    fa `^[A-Za-z0-9_-]{43}$`; `collegamento('organizzazione-finta', 'reparto', bytes(range(32)), 3) ==
    'https://organizzazione-finta.github.io/cruscotto/#p=reparto.3&k=' + testo_chiave(bytes(range(32)))`.
  - `prova_cambia_chiave`: all'inizio `chiave(s, 'direzione') is None`; `cambia_chiave` dà 1, poi 2 con una chiave
    diversa; il valore salvato comincia con `'dpapi:' if sys.platform == 'win32' else 'chiaro:'` e non contiene
    `testo_chiave` della chiave; la chiave del Reparto resta `None`.
  - `prova_segreti_illeggibili`: `cruscotto_chiave_direzione = 'dpapi:AAAA'` → `chiave()` dà `ValueError` con
    `CHIAVI_ILLEGGIBILI`; lo stesso con `proteggi(testo_chiave(bytes(31)))`, e con una chiave buona ma la generazione
    che manca, `'0'` o `'abc'`; `svela('boh:abc')` e `svela('chiaro:%%%')` → `ValueError`. Con `sys.platform` messo a
    `'win32'` (rimesso alla fine): `svela('chiaro:eA==')` → `ValueError`, e una chiave di 32 byte salvata `chiaro:` →
    `CHIAVI_ILLEGGIBILI`.
  - `prova_proteggi_rigido`: con `sys.platform` messo a `'win32'` e `invii._dpapi` che solleva `OSError`,
    `proteggi('x')` → `ValueError(NON_PROTEGGE)`; alla fine si rimettono a posto tutti e due.
  - `prova_senza_cryptography`: con `sys.modules['cryptography'] = None` e i `cryptography.*` già caricati tolti:
    `importlib.reload(cruscotto_busta)` non dà errori, `disponibile()` è falso, `chiudi` dà `ErroreBusta` con
    `NON_PARTE`. Alla fine si rimettono i moduli e si ricarica di nuovo `cruscotto_busta` (`disponibile()` vero): da lì
    `ErroreBusta` è una classe nuova, e le prove la leggono sempre come `cruscotto_busta.ErroreBusta`.
  - `prova_un_solo_import`: fra i `.py` di `gestionale/` e `gestionale/strumenti/` che non cominciano per `prove`,
    solo `cruscotto_busta.py` nomina `cryptography`, e lì ogni riga `import`/`from` che la nomina è rientrata.
- [ ] **Passo 2:** `python prove_cruscotto_invio.py` dentro `gestionale/`: fallisce perché il modulo non c'è.
- [ ] **Passo 3:** `pip install "cryptography>=51.0.1,<52"` (qui c'è la 50); `cruscotto_busta.py`; `requirements.txt`,
  `LICENZE.txt`, la raccolta in `SENZA_BROWSER`.
- [ ] **Passo 4:** `python prove_cruscotto_invio.py`: tutto passa. `allinea_animata.py --copia`; passa anche in
  `gestionale-animata/`.
- [ ] **Passo 5:** commit («Cruscotto online, passo 2: la busta, le chiavi e i segreti») e push.

### Compito 2: orari fissi, `prossimo`, `fine_giornata`, stanze salvate

**File:**
- Modifica: `gestionale/cruscotto_online.py`; `gestionale/static/cruscotto_online/cruscotto.js` (lo specchio dei
  controlli); `gestionale/strumenti/genera_cruscotto_vettori.py` e, rifatto da lui, `strumenti/cruscotto_vettori.json`
- Prova: `gestionale/prove_cruscotto_online.py`; `gestionale/prove_cruscotto_online_browser.py` (gli aiuti prendono
  già qui i campi nuovi: `struttura(nome, stati, confermare, mezze, quando=OGGI, fine_giornata=None)`,
  `pacchetto(*strutture, creato='2026-12-11T10:30', prossimo=None)`, `inventato(pubblico, *strutture,
  creato='2026-12-10T06:00', prossimo=None)`)

**Interfacce:**
- Usa: `servizi.Regole(s, dal, al).giorno(g, st)` (chiavi `giorno_di_apertura`, `chiusura`, `chiude_festivo`);
  `modelli.STATI_ATTIVI`; `Struttura.apertura`, `.chiusura`; `ambulatori.TIPO_SALA`; `modelli.leggi_impostazione`,
  `modelli.scrivi_impostazione`, `modelli.Impostazione`.
- Produce (in `cruscotto_online`):
  - `MARGINE = timedelta(minutes=30)`, `PASSO = timedelta(minutes=30)`, `GIORNI_AVANTI = 62`
  - `finestra(s, st, g, regole=None, con_appuntamenti=None) -> tuple[datetime, datetime] | None`: `None` se quel
    giorno la struttura non manda. `con_appuntamenti` è l'insieme delle coppie `(id struttura, giorno)` con almeno un
    appuntamento in `STATI_ATTIVI` in una stanza non sala; con `None` la funzione lo legge da sé per quel giorno
  - `orari(s, g, regole=None, con_appuntamenti=None) -> list[datetime]`: gli orari fissi del giorno, in ordine
  - `prossimo_orario(s, dopo: datetime) -> datetime | None`: il primo strettamente dopo `dopo`;
    `primo_del_giorno_dopo(s, g: date) -> datetime | None`. Tutti e due leggono `regole` e `con_appuntamenti` una volta
    sola per tutto l'intervallo
  - `nomi_stanze(s, st) -> dict[int, str]` (era `nomi_stanze(st)`: i chiamanti e `prova_stanze_neutre` si aggiornano)
  - `pacchetto_controllato(s, pubblico=None, adesso=None) -> tuple[dict, list[str]]`: `pubblico` `None` per «oggi»,
    `'direzione'` o `'reparto'` per lo storico; costruisce, controlla, e se il controllo non passa `s.expire_all()` e
    rifà una volta (il giro che oggi sta in `dati()`); con `adesso` `None` ogni giro usa `datetime.now()`. Restituisce
    il pacchetto e gli errori (lista vuota: buono).
  - `collega(app, fornitore_sessione, lucchetto=None)` ora tiene il lucchetto in `_lucchetto` (`app.LUCCHETTO`; senza,
    uno suo)

- [ ] **Passo 1: le prove che falliscono** (il `mondo()` di sempre; OGGI venerdì 11/12/2026; orari 8–20, giorni
  `1111110`):
  - `prova_orari`: con Centro Sud aperta 9:00–13:15 (`ora_apertura = time(9)`, `ora_chiusura = time(13, 15)`; così
    anche in `prova_orari_chiusura` e `prova_prossimo_nei_pacchetti`), `orari(s, OGGI)` ha 28 orari: il primo 7:30,
    l'ultimo 20:30, c'è 13:45 e tutti gli altri sono a :00 o :30.
  - `prova_orari_chiusura`: con una `Chiusura` di Centro Nord il 15/12, `orari(s, date(2026, 12, 15))` ha 12 orari,
    da 8:30 a 13:45.
  - `prova_prossimo_orario`: dopo 11/12 15:00 → 15:30; dopo 15:10 → 15:30; dopo 20:30 → sabato 12/12 7:30; dopo sabato
    12/12 21:00 → lunedì 14/12 7:30; con un appuntamento PRENOTATO in Ambulatorio 1 domenica 13/12 → domenica 7:30;
    con uno DISDETTO, o uno nella sala operatoria, no.
  - `prova_primo_del_giorno_dopo`: dal 10/12 → 11/12 7:30; dal 12/12 → 14/12 7:30.
  - `prova_nessun_giorno_di_invio`: tutte le strutture con `giorni_apertura = '0000000'` e nessun appuntamento:
    `prossimo_orario` e `primo_del_giorno_dopo` danno `None`; i pacchetti hanno `"prossimo": null` e passano il
    controllo.
  - `prova_prossimo_nei_pacchetti`: alle 11/12 10:30, «oggi» ha `prossimo == '2026-12-11T11:00'`, `fine_giornata`
    `'2026-12-11T20:30'` per Centro Nord e `'2026-12-11T13:45'` per Centro Sud; i due storici `prossimo ==
    '2026-12-12T07:30'`; tutti passano `controlla_pacchetto`.
  - `prova_fine_giornata_null`: con una `Chiusura` di Centro Sud l'11/12 la sua `fine_giornata` è `None`.
  - `prova_stanze_salvate`: in Centro Nord A = Ambulatorio 1, B = Sala Trappola e C, una stanza nuova (in ordine di
    id) → Stanza 1, 2, 3, e `cruscotto_stanze` le ha come `[id di Centro Nord, n]`; B diventa sala operatoria → A e C
    restano Stanza 1 e 3; una stanza nuova D → Stanza 4; due stanze nuove di Centro Sud, numerate prima → Stanza 1 e 2;
    A passa a Centro Sud → A è Stanza 3 di Centro Sud e C resta Stanza 3 di Centro Nord; una seconda chiamata uguale
    non scrive niente (`modelli.scrivi_impostazione` sostituito da uno che conta: 0 chiamate).
  - `prova_stanze_neutre` (c'è già) chiama `CO.nomi_stanze(s, sud)`.
  - `prova_pacchetto_controllato`: con `controlla_pacchetto` finto che sbaglia solo la prima volta → pacchetto buono,
    errori vuoti, due costruzioni; se sbaglia sempre → gli errori; la rotta `dati/oggi.json` dà ancora 500 con lo
    stesso JSON del passo 1.
  - `prova_vettori_python` (c'è già) prende anche i vettori nuovi del Passo 4.
- [ ] **Passo 2:** `python prove_cruscotto_online.py`: fallisce.
- [ ] **Passo 3: `cruscotto_online.py`.** Giorni, finestre e orari come in Formati; un solo `servizi.Regole` per tutto
  l'intervallo e una sola lettura degli appuntamenti attivi dell'intervallo; solo strutture attive. Nei pacchetti
  `prossimo` e `fine_giornata` come in Formati (`creato` è `adesso` al minuto). La foglia `'ora o null'`; `SCHEMA_OGGI`
  e `_schema_storico` con i campi nuovi. `nomi_stanze(s, st)`: una stanza non sala già salvata per questa struttura
  tiene il suo numero; una nuova, o arrivata da un'altra struttura, prende il più grande numero salvato per questa
  struttura + 1; se qualcosa cambia, sotto il lucchetto rilegge `cruscotto_stanze` dal database (`s.get(Impostazione,
  'cruscotto_stanze', populate_existing=True)`, non la copia in memoria), rifà i numeri su quello letto, lo scrive e
  fa commit. `dati()` usa `pacchetto_controllato` (registro e 500 come prima).
- [ ] **Passo 4: lo specchio.** In `cruscotto.js` la foglia `'ora o null'` con lo stesso messaggio e i campi nuovi negli
  schemi. Nel generatore: i buoni hanno `prossimo` (uno con un'ora, uno `null`) e `fine_giornata`; cattivi nuovi
  `"prossimo": "2026-12-11 10:30"`, `"prossimo": "2026-12-11T25:00"`, `"fine_giornata": "domani"`, un «oggi» senza
  `prossimo`. Rifare `cruscotto_vettori.json` con il generatore.
- [ ] **Passo 5:** `python prove_cruscotto_online.py` passa; con il programma di prova (5811), riavviato dopo i cambi
  di Python, `python prove_cruscotto_online_browser.py http://127.0.0.1:5811` passa, vettori compresi.
- [ ] **Passo 6:** `allinea_animata.py --copia`; le due raccolte passano anche nell'animata (5812).
- [ ] **Passo 7:** commit («Cruscotto online, passo 2: orari, prossimo e stanze salvate») e push.

### Compito 3: il caricamento su GitHub

**File:**
- Crea: `gestionale/cruscotto_invio.py` (la prima parte: il caricamento)
- Prova: `gestionale/prove_cruscotto_invio.py`

**Interfacce:**
- Usa: `comune.contesto_tls()`, `comune.spiega_certificato(e)`, `comune.VERSIONE`, `aggiornamenti.VARIANTE`.
- Produce:
  - `API = 'https://api.github.com'` (letta a ogni chiamata), `SPAZIO = 'dati-1'`, `ATTESA_RETE = 30`
  - `contesto_tls()`: chiama `comune.contesto_tls()` (le prove lo sostituiscono)
  - `class ErroreCaricamento(Exception)` con `.testo: str` e `.temporaneo: bool`
  - i testi del caricamento (sezione Testi)
  - `carica(org: str, permesso: str, file: dict[str, str], da_zero=False) -> date | None`: carica i file (nome →
    contenuto) in un commit solo e restituisce la scadenza del permesso, se GitHub la dice

- [ ] **Passo 1: il GitHub finto e le prove che falliscono.** Come in `prove_16.py` (certificato openssl per 127.0.0.1,
  fatto alla prima prova che lo usa; `ThreadingHTTPServer` con ssl, porta 0): risponde alle cinque chiamate, registra
  metodo, percorso, intestazioni e corpo, e si può programmare per dare uno stato, delle intestazioni, un corpo o una
  pausa a una chiamata; la `Date` delle risposte viene dalla sua `date_time_string()`, che le prove possono
  sostituire. Le prove mettono `CI.API = 'https://127.0.0.1:%d' % porta` e `CI.contesto_tls = lambda: FIDATO`. La
  raccolta gira anche con `TZ=Europe/Rome`.
  - `prova_cinque_chiamate`: `carica('organizzazione-finta', 'permesso_finto_123', {'reparto-oggi.json': 'B',
    'README.md': 'R', 'direzione-oggi.json': 'A'})` fa in ordine: GET
    `/repos/organizzazione-finta/dati-1/git/ref/heads/main`; GET `…/git/commits/<sha del ref>`; POST `…/git/trees`
    con `base_tree` = l'albero di quel commit e `tree` = le tre voci in ordine di nome, ognuna `{"path", "mode":
    "100644", "type": "blob", "content"}`; POST `…/git/commits` con esattamente `{"message": "Dati del cruscotto",
    "tree": <sha dell'albero>, "parents": []}`; PATCH `…/git/refs/heads/main` con `{"sha": <sha del commit>, "force":
    true}`. In tutte: `Authorization: Bearer permesso_finto_123`, `Accept: application/vnd.github+json`, `User-Agent`
    che comincia con `GestionaleAgende/`, nessuna `X-GitHub-Api-Version`.
  - `prova_da_zero`: con `da_zero=True` la POST dell'albero non ha `base_tree`.
  - `prova_errori`, una tabella (risposta del finto → `temporaneo`, testo):
    - 500 al primo GET → `True`, `NON_RISPONDE_ERRORE % 500`; 502 alla PATCH → `True`, `NON_RISPONDE_ERRORE % 502`
    - 429; 403 con `retry-after: 60`; 403 con `x-ratelimit-remaining: 0` → `True`, `ASPETTARE`
    - 401, 403, 404 → `False`, `PERMESSO_RIFIUTATO`; 302 verso un altro percorso → `False`, `PERMESSO_RIFIUTATO`, e
      quel percorso non riceve niente
    - 409 al primo GET → `False`, `SPAZIO_VUOTO`; 409 alla POST del commit, 422 alla POST dell'albero, 418 al primo
      GET → `False`, `RIFIUTA`
    - 200 con un JSON rotto, o senza `object.sha`, al primo GET → `True`, `NON_RISPONDE`
    - porta chiusa → `True`, `NON_RAGGIUNGIBILE`; pausa più lunga di `ATTESA_RETE` (messa a 1) prima della risposta,
      o a metà del corpo → `True`, `NON_RISPONDE`
    - certificato non fidato (senza sostituire `contesto_tls`) → `True`, testo che comincia con
      «il certificato di GitHub non è valido:»
  - `prova_orologio`: il finto con `date_time_string()` = `email.utils.formatdate(time.time() + 11 * 60,
    usegmt=True)` → `False`, `OROLOGIO % 11`, e nessuna POST arriva; con 9 minuti carica; senza `Date`, o con una
    `Date` che non si legge, carica.
  - `prova_scadenza`, con D = `date.today()` + 80 giorni: `GitHub-Authentication-Token-Expiration` = `D 10:00:00
    +0100` → D; `D 09:00:00 UTC` → D (il giorno è quello scritto); ieri, `date.today()` + 368 giorni, scritta male o
    assente → `None`.
  - `prova_solo_https`: con `CI.API = 'http://127.0.0.1:1'` → `ValueError` prima di ogni connessione.
  - `prova_permesso_mai_fuori`: registro catturato a livello DEBUG durante le prove di questo compito, e i testi di
    tutti gli `ErroreCaricamento`: mai `permesso_finto_123`.
- [ ] **Passo 2:** `python prove_cruscotto_invio.py`: le prove nuove falliscono.
- [ ] **Passo 3: `cruscotto_invio.py`, prima parte.** Un opener con `HTTPSHandler(context=contesto_tls())` e un gestore
  che rifiuta ogni rinvio (3xx → `PERMESSO_RIFIUTATO`); `Authorization` con `add_unredirected_header`; la `User-Agent`
  di `aggiornamenti.apri()`; `ValueError` se l'indirizzo non comincia con `https://`; ogni chiamata con `ATTESA_RETE`.
  Il controllo dell'orologio e la scadenza dalla prima risposta, prima di ogni POST: lo scarto è
  `abs(email.utils.parsedate_to_datetime(Date).timestamp() − time.time())`, più di 10 minuti → `OROLOGIO %` i minuti
  arrotondati; senza `Date`, o con una che non si legge, nessun controllo. Gli stati, in quest'ordine: 3xx; 429 e i 403
  con `retry-after` o `x-ratelimit-remaining: 0`; 401, 403, 404; 409 al primo GET; 5xx; ogni altro 4xx; poi un corpo
  che non è il JSON atteso. `TimeoutError` e `socket.timeout`, ovunque → `NON_RISPONDE`. `Retry-After` serve solo a
  riconoscere l'attesa, non a decidere quando riprovare; nessuna rilettura dopo un 409 o un 422.
- [ ] **Passo 4:** le prove passano; `allinea_animata.py --copia`; passano anche nell'animata.
- [ ] **Passo 5:** commit («Cruscotto online, passo 2: il caricamento su GitHub») e push.

### Compito 4: il lavoro in sottofondo, lo stato e il registro

**File:**
- Modifica: `gestionale/cruscotto_invio.py` (seconda parte); `gestionale/app.py` (`avvia_lavori`);
  `gestionale/autoripara.py` (`NOMI_LAVORI['cruscotto'] = "l'invio dei numeri al cruscotto online"`)
- Prova: `gestionale/prove_cruscotto_invio.py`

**Interfacce:**
- Usa: dal Compito 1 `disponibile`, `chiave`, `chiudi`, `svela`, `ErroreBusta`, i testi; dal Compito 2 `orari`,
  `prossimo_orario`, `pacchetto_controllato`; dal Compito 3 `carica`, `ErroreCaricamento`.
- Produce:
  - `_lucchetto = threading.Lock()`, sostituito da quello che riceve `avvia`; `_stato`, il dizionario con `fatto`,
    `riprove`, `ultimo`, la richiesta di «Manda adesso» con la sua ora e il prossimo tentativo di togliere; `_azzera()`
    lo rimette com'è all'avvio
  - `passo(fabbrica, adesso: datetime) -> datetime`: un giro del lavoro; restituisce quando guardare di nuovo
  - `avvia(fabbrica, lucchetto=None)`: il filo demone `'cruscotto'` (`_thread`): chiama `passo` dentro un
    `try`/`except` (l'errore va nel registro al più una volta all'ora, come `invii._registra_errore`) e aspetta su
    `_sveglia` (`threading.Event`) `max(1, min(60, (ritorno − datetime.now()).total_seconds()))` secondi; `sveglia()`
  - `chiedi_invio(adesso: datetime) -> bool`: `False` se `0 ≤ adesso − l'ora dell'ultima richiesta < 2 minuti`; se no
    segna la richiesta e la sua ora, chiama `sveglia()` e dà `True`
  - `stato(s, adesso) -> tuple[str, str]`: livello (`'spento'`, `'bene'`, `'attenzione'`, `'errore'`) e testo
  - `avviso_scadenza(s, adesso) -> str`: `SCADE % 'GG/MM/AAAA'` se la scadenza salvata è fra 0 e 30 giorni, se no `''`
  - `registro(s) -> list[dict]`: le voci di `cruscotto_invii`, la più nuova prima
  - i testi `GUASTO`, `NON_TOLTI`, `TOGLIERE`, `SPENTO_ERRORE` (sezione Testi)

`passo`, in quest'ordine (le prove non lo fissano tutto):

```text
1. togliere, anche da spento: se cruscotto_togli == '1' e il tentativo è dovuto (sotto, «Togliere»)
2. «Manda adesso»: una richiesta si toglie sempre; da spento si butta; da acceso un giro con lo storico, subito, fuori
   dal piano (se fallisce non mette riprove)
3. spento: fatto = None, riprove = []; restituisci adesso + 60 s
4. se fatto è None, o adesso < ultimo − 1 minuto (orologio indietro): fatto = adesso, riprove = []
   poi ultimo = adesso
5. t = l'ultimo di orari(s, oggi) con fatto < t ≤ adesso; r = la prima riprova ≤ adesso
   (se al punto 2 è partito un giro, qui nessun altro giro: solo i due aggiornamenti in fondo)
   se c'è t e adesso − t ≤ 2 minuti: giro, con lo storico se cruscotto_storico_del non è oggi
       errore temporaneo → riprove = [adesso + 2 min, adesso + 10 min]; riuscito → riprove = []
   altrimenti, se c'è r e adesso − r ≤ 2 minuti: giro di riprova (se fallisce non mette riprove nuove)
   se c'è t: fatto = t                                   (gli orari persi da più di 2 minuti si saltano)
   togli dalle riprove quelle ≤ adesso
6. restituisci il più vicino fra prossimo_orario(s, adesso) e le riprove; se non ce n'è nessuno, adesso + 60 s
```

Togliere (il segno `cruscotto_togli = '1'` lo mette Configura, `accendi` lo toglie):
- senza organizzazione: si toglie il segno, voce «niente da togliere», nessuna richiesta;
- se no `carica(org, permesso, {'README.md': README}, da_zero=True)`; riuscito, o `SPAZIO_VUOTO` (non c'è niente da
  togliere): si toglie il segno, `cruscotto_storico_del` vuoto, voce «dati tolti da internet»;
- permesso vuoto o che non si svela, o errore bloccante: errore con il suo testo, il segno resta; si riprova dopo un'ora,
  o subito se l'organizzazione o il permesso salvati cambiano; errore temporaneo: la voce, si riprova dopo 10 minuti.

Un giro:
1. senza `cruscotto_busta.disponibile()`: `cruscotto_acceso = '0'` ed errore `NON_PARTE`;
2. in una sessione da `fabbrica()`, senza il lucchetto: il permesso che non si svela → errore `PERMESSO_ILLEGGIBILE`;
   una chiave che manca o non si legge → errore `CHIAVI_ILLEGGIBILI`; `pacchetto_controllato` per «oggi» e, con lo
   storico, per Direzione e Reparto (`nomi_stanze` prende il lucchetto da sé, solo per scrivere): se uno ha errori,
   errore `CONTROLLI`, i messaggi in `logging.error` (solo i messaggi dei controlli), e non parte niente; le buste con
   `chiudi` (`ErroreBusta` → errore con `str(e)`); commit, e la sessione si chiude;
3. una sola `carica` con `README.md`, `direzione-oggi.json`, `reparto-oggi.json` e, con lo storico,
   `direzione-storico.json` e `reparto-storico.json`: senza il lucchetto e senza transazioni aperte;
4. in una sessione nuova, `with _lucchetto:` si rileggono le impostazioni, si scrive l'esito e si fa commit:
   - riuscito: `cruscotto_ultimo_ok`, `cruscotto_errore` vuoto, `cruscotto_permesso_scade` (se `carica` ha dato una
     data), con lo storico `cruscotto_storico_del` = oggi (solo se le generazioni delle chiavi sono ancora quelle delle
     buste), la voce «inviati oggi» o «inviati oggi e storico» (dal Compito 5, con l'organizzazione o il permesso
     cambiati intanto, solo la voce);
   - `ErroreCaricamento` temporaneo: solo la voce, con il testo;
   - bloccante: la voce con il testo, e `cruscotto_errore` = il testo solo se l'organizzazione e il permesso salvati
     sono ancora quelli usati.

«Errore X» vuol dire, sotto il lucchetto e con commit: `cruscotto_errore = X` e la voce `{"ora", "esito": X,
"riuscito": false}`. Ogni altra eccezione di un giro: `logging.exception('cruscotto online: giro non riuscito')` ed
errore `GUASTO`. Nessuna eccezione esce da `passo`. Il lucchetto non è rientrante: niente, né qui né in Configura, chiama
`nomi_stanze` o i `pacchetto_*` tenendolo.

Il registro tiene 20 voci `{"ora": "AAAA-MM-GGTHH:MM", "esito": testo, "riuscito": bool}`. Lo `stato`, nella prima
riga che vale:

| condizione | livello | testo |
| --- | --- | --- |
| `cruscotto_togli` è `'1'` e l'ultima voce è fallita | `errore` | `NON_TOLTI % esito dell'ultima voce` |
| `cruscotto_togli` è `'1'` | `attenzione` | `TOGLIERE` |
| spento, con `cruscotto_errore` | `errore` | `SPENTO_ERRORE % errore` |
| spento | `spento` | `SPENTO` |
| `cruscotto_errore` non vuoto | `errore` | `BLOCCATO % errore` |
| le ultime voci sono fallite, e la prima di loro ha più di un'ora | `errore` | `DA_UN_ORA` |
| l'ultima voce è fallita e c'è `cruscotto_ultimo_ok` | `attenzione` | `RIPROVO % ora` |
| l'ultima voce è fallita | `attenzione` | `PRIMO_FALLITO` |
| c'è `cruscotto_ultimo_ok` | `bene` | `TUTTO_BENE % ora` |
| c'è un `prossimo_orario` | `bene` | `PRIMO_INVIO % (GG/MM, H:MM)` |
| altrimenti | `attenzione` | `NESSUN_GIORNO` |

- [ ] **Passo 1: le prove che falliscono**, con il GitHub finto del Compito 3, un mondo piccolo come quello di
  `prove_cruscotto_online.py` (Centro Nord 8–20, Centro Sud, un appuntamento di oggi), acceso con `organizzazione-finta`,
  `permesso_finto_123` e le due chiavi, e `adesso` passato a mano. Ogni prova comincia con `CI._azzera()` e un `passo`
  prima del primo orario che vuole vedere.
  - `prova_aspetta_il_primo_orario`: `passo(11/12 10:10)` non manda e restituisce un'ora ≤ 10:30; `passo(10:30)` manda
    una `carica` con README, i due «oggi» e i due storici; `passo(10:31)` niente; `passo(11:00)` manda README e i due
    «oggi».
  - `prova_orari_persi`: dopo il giro delle 10:30, `passo(12:05)` non manda e restituisce 12:30; `passo(12:30)` manda;
    in tutto due giri.
  - `prova_orologio_indietro`: dopo il giro delle 10:30, `passo(09:00)` non manda e restituisce 09:30; `passo(09:30)`
    manda una volta.
  - `prova_riprova`: 500 alle 10:30 → si manda di nuovo alle 10:32 e alle 10:40, poi alle 11:00; se anche le riprove
    falliscono, niente riprove nuove prima delle 11:00. 401 alle 10:30 → niente alle 10:32 e alle 10:40, si riprova
    alle 11:00; un giro riuscito toglie l'errore.
  - `prova_storico`: il primo giro del giorno dopo rimanda lo storico; `chiedi_invio` → il passo dopo manda subito
    «oggi» e storico; una seconda `chiedi_invio` entro 2 minuti dà `False`; da spento la richiesta si butta: acceso
    dopo, nessun giro fino al primo orario.
  - `prova_buste_giuste`: dopo un giro con lo storico, ognuno dei quattro file caricati si apre solo con la chiave del
    suo pubblico e ha l'intestazione giusta; `reparto-storico.json` ha `"pubblico": "reparto"` e nessun `incassi` né
    `incassi_metodo`.
  - `prova_lucchetto`: `CI._lucchetto` e il lucchetto di `cruscotto_online` sono tutti e due `A.LUCCHETTO`, e c'è una
    stanza nuova (il giro deve scrivere i numeri delle stanze); `passo(10:30)` in un filo finisce entro 20 secondi;
    mentre il finto si ferma sulla POST dell'albero, `A.LUCCHETTO.acquire(blocking=False)` riesce (e si rilascia).
  - `prova_chiave_cambiata`: durante la PATCH il finto fa quello che fa Configura (sotto `A.LUCCHETTO`, con commit:
    `cambia_chiave` della Direzione e `cruscotto_storico_del` vuoto) → dopo il giro `cruscotto_storico_del` resta
    vuoto.
  - `prova_controlli_niente_parte`: `controlla_pacchetto` finto che sbaglia per lo storico del Reparto → il GitHub
    finto non riceve niente; `stato` è `('errore', BLOCCATO % CONTROLLI)`.
  - `prova_guasto`: `pacchetto_controllato` finto che solleva `RuntimeError` → `passo` finisce normalmente,
    `cruscotto_errore == GUASTO`, la voce c'è, e nel registro `logging` «cruscotto online: giro non riuscito».
  - `prova_senza_cryptography`: `disponibile` falso → `cruscotto_acceso` diventa `'0'`, nessuna richiesta, `stato` è
    `('errore', SPENTO_ERRORE % NON_PARTE)`.
  - `prova_segreti_illeggibili`: chiave `dpapi:AAAA` → `CHIAVI_ILLEGGIBILI`; permesso `dpapi:AAAA` →
    `PERMESSO_ILLEGGIBILE`; con `sys.platform` messo a `'win32'` (rimesso alla fine) un permesso `chiaro:` →
    `PERMESSO_ILLEGGIBILE`; nessuna eccezione esce da `passo`, nessuna richiesta.
  - `prova_togli`: spento e `cruscotto_togli = '1'` → una `carica` da zero con solo `README.md`; il segno si toglie,
    `cruscotto_storico_del` è vuoto, voce «dati tolti da internet»; con il finto che dà 409 al primo GET lo stesso; con
    500 il segno resta e si riprova dopo 10 minuti, non prima; con 401 il segno resta, `stato` è `('errore', NON_TOLTI %
    PERMESSO_RIFIUTATO)`, nessuna richiesta prima di un'ora, e una subito dopo un permesso nuovo salvato; senza
    organizzazione il segno si toglie, con la voce «niente da togliere» e nessuna richiesta.
  - `prova_registro`: dopo 25 giri ci sono 20 voci, la più nuova prima.
  - `prova_stato`: ognuna delle undici righe della tabella con il suo testo esatto; `avviso_scadenza` a 30 giorni sì, a
    31 no.
  - `prova_niente_segreti`: nel registro `logging` (DEBUG) e in `cruscotto_invii`, dopo giri riusciti e falliti, mai
    `permesso_finto_123`, `testo_chiave` delle due chiavi o `"sigillo"`.
  - `prova_lavoro`, l'ultima della raccolta: `autoripara.NOMI_LAVORI['cruscotto']` c'è; con `CI.passo` sostituito da un
    finto che conta e restituisce adesso + 60 s senza toccare il database, `avvia` fa partire un filo demone
    `'cruscotto'` vivo e il finto viene chiamato; un finto che solleva una volta non ferma il filo.
- [ ] **Passo 2:** le prove nuove falliscono.
- [ ] **Passo 3:** `cruscotto_invio.py`, seconda parte; in `app.avvia_lavori`, come per `invii`:
  `cruscotto_invio.avvia(lambda: Sessione(), LUCCHETTO)` e `autoripara.sorveglia('cruscotto', lambda:
  cruscotto_invio._thread, lambda: cruscotto_invio.avvia(lambda: Sessione(), LUCCHETTO))`; `NOMI_LAVORI`.
- [ ] **Passo 4:** le prove passano; `allinea_animata.py --copia`; `python strumenti/tutte_le_prove.py` passa nelle due
  cartelle.
- [ ] **Passo 5:** commit («Cruscotto online, passo 2: l'invio ogni 30 minuti») e push.

### Compito 5: Configura → Cruscotto online, e le notifiche

**File:**
- Crea: `gestionale/cruscotto_configura.py`, `gestionale/templates/cruscotto_online.html`
- Modifica: `gestionale/app.py` (`cruscotto_configura.collega(app, ses, LUCCHETTO)` dopo `cruscotto_online.collega`);
  `gestionale/templates/_menu.html` (riga 10: `'cruscotto_online'` in `_configura`; la voce subito dopo «Email e
  WhatsApp»: `<b>Cruscotto online</b><small>numeri chiusi a chiave su GitHub, collegamenti</small>`);
  `gestionale/cruscotto_invio.py` (`notifiche`, `chiedi_invio` con `subito` e le tre correzioni in «Nell'invio»);
  `gestionale/segreteria.py` (`notifiche_di` aggiunge `cruscotto_invio.notifiche(s, adesso)`); `gestionale/LEGGIMI.md`
  e, a mano, `gestionale-animata/LEGGIMI.md` (la parte di Configura nel capitolo del cruscotto; anche: prima di cambiare
  organizzazione «Togli i dati da internet», se no i dati restano in quella di prima, chiusi a chiave)
- Prova: `gestionale/prove_cruscotto_invio.py`

**Interfacce:**
- Usa: Compito 1 (`proteggi`, `svela`, `chiave`, `cambia_chiave`, `collegamento`, `testo_chiave`, `disponibile`);
  Compito 2 (`strutture_del_pacchetto`, `nomi_stanze`); Compito 4 (`stato`, `avviso_scadenza`, `registro`,
  `chiedi_invio`, `sveglia`).
- Produce: il Blueprint `'cruscotto_configura'`, rotta `/configura/cruscotto-online` (GET e POST), endpoint
  `cruscotto_configura.pagina`, sezione `'cruscotto_online'`; `cruscotto_invio.notifiche(s, adesso) -> list[dict]`
  (chiavi `chiave`, `titolo`, `testo`, `link`, `azioni`, `livello` come in `invii.notifiche`);
  `cruscotto_invio.chiedi_invio(adesso, subito=False) -> bool`.

La pagina, dall'alto: lo stato e l'avviso di scadenza; Accendi, Spegni, Manda adesso; GitHub (organizzazione; permesso in
un campo password mai riempito, con `autocomplete="new-password"` e «salvato il GG/MM/AAAA, scade il GG/MM/AAAA»
quando li sa); Collegamenti, per «Direzione (con gli incassi)» e «Reparto (senza incassi)»: «chiave n. N» (da
`cruscotto_generazione_<pubblico>`: la pagina non chiama mai `chiave()`), «Mostra il collegamento», «Cambia la chiave»
(con `confirm`: «Cambiare la chiave della Direzione? Il collegamento di adesso non aprirà più i dati nuovi: quello nuovo
va dato di persona.», o «… del Reparto? …»),
e `AVVISO_COLLEGAMENTO`; «Vedi cosa viene mandato»: `VEDI`, i link a `/cruscotto-online/` (Direzione) e a
`/cruscotto-online/?pubblico=reparto`, e i tre `dati/` con `download`; Nomi sul cruscotto, in sola lettura: struttura e
stanze con il nome del programma accanto a quello del cruscotto; «Togli i dati da internet» con `confirm` come gli
altri bottoni pericolosi del programma; Ultimi invii. Messaggi con `flash(…, 'ok' | 'errore')`.

Il POST ha il campo `azione`; tutto finisce con un rinvio alla pagina, tranne `mostra`. Le scritture stanno sotto il
lucchetto, con commit (nessuna chiama `nomi_stanze` o i `pacchetto_*` tenendolo); un `ValueError` (`NON_PROTEGGE`,
`CHIAVI_ILLEGGIBILI`) in `salva`, `accendi`, `mostra` o `cambia` → `rollback`, `flash(str(e), 'errore')`, rinvio.
- `salva`: organizzazione (spazi tolti, minuscole, poi `^[a-z0-9](?:[a-z0-9-]{0,37}[a-z0-9])?$`, se no
  `ORG_NON_VALIDA`) e permesso (vuoto = non cambia; ogni spazio e a capo tolto, al massimo 255 caratteri,
  `^[A-Za-z0-9_]+$`, se no `PERMESSO_NON_VALIDO`); un permesso nuovo si salva con `proteggi` (`NON_PROTEGGE` → niente
  salvato, resta spento), e solo allora `cruscotto_permesso_del` = oggi e `cruscotto_permesso_scade` e
  `cruscotto_errore` vuoti; un'organizzazione diversa da quella salvata svuota `cruscotto_storico_del`,
  `cruscotto_ultimo_ok` e `cruscotto_errore`; `SALVATO`, e con un permesso nuovo anche `APPUNTI`; da acceso, con un
  permesso nuovo o un'organizzazione diversa, `chiedi_invio(adesso, subito=True)` e `CHIESTO` (D26), se no `sveglia()`.
- `accendi`: senza organizzazione o permesso `SERVE_TUTTO`; senza `disponibile()` `NON_PARTE`; crea solo le chiavi
  che non ci sono (`cruscotto_chiave_<pubblico>` vuota); poi legge il permesso (`svela`: se non si legge
  `PERMESSO_ILLEGGIBILE`) e le due chiavi (`chiave`: `CHIAVI_ILLEGGIBILI`), e se uno non si legge resta spento e niente
  si salva, invece di dire «acceso» e sbagliare al primo orario; `cruscotto_acceso = '1'`, `cruscotto_togli` tolto;
  `sveglia()`; `ACCESO`. `spegni`: `'0'`, `cruscotto_errore` vuoto; `sveglia()`; `SPENTO_ORA`.
- `manda`: da spento `PRIMA_ACCENDI`; se no `chiedi_invio(adesso)`: `True` → `CHIESTO`, `False` → `TROPPO_PRESTO`.
- `mostra` + `pubblico`: senza chiave `SENZA_CHIAVI`; con la chiave che si legge ma senza `cruscotto_ultimo_ok`
  `PRIMA_UN_INVIO` (D23); se no la pagina con il collegamento in un campo `readonly`,
  `APPUNTI` accanto, e il QR in SVG dentro la pagina (reportlab: `QrCodeWidget` e `renderSVG.drawToString`, dal primo
  `<svg` in poi, `svg[svg.index('<svg'):]`, largo circa 240 px), `Cache-Control: no-store`; nel registro
  `logging.info` «mostrato il collegamento» con pubblico e generazione, senza chiave.
- `cambia` + `pubblico`: `cambia_chiave`, `cruscotto_storico_del` vuoto, `CHIAVE_NUOVA % 'la Direzione' | 'il Reparto'`;
  da acceso anche `chiedi_invio(adesso, subito=True)`, perché le buste nuove partano subito: anche entro 2 minuti
  dall'ultima richiesta, se no, cambiate una dopo l'altra le due chiavi, il secondo collegamento non si aprirebbe fino
  al prossimo orario.
- `togli`: `cruscotto_togli = '1'`, `cruscotto_acceso = '0'`, `sveglia()`, `TOLTI`.

Nell'invio (`cruscotto_invio.py`), perché quello che dice la pagina sia vero:
- `chiedi_invio(adesso, subito=False)`: con `subito` i 2 minuti dall'ultima richiesta non contano; il resto è uguale.
- Una richiesta non si perde: `_passo` azzera `_stato['chiesto']` solo se era vero, e legge `cruscotto_acceso` dopo
  averlo azzerato. Oggi si perde una richiesta che arriva fra la lettura e l'azzeramento, e una fatta appena riacceso il
  cruscotto mentre il passo sta ancora togliendo i dati.
- Un giro riuscito scrive `cruscotto_ultimo_ok`, `cruscotto_errore`, `cruscotto_permesso_scade` e
  `cruscotto_storico_del` solo se l'organizzazione e il permesso salvati sono ancora quelli usati, come fa già l'errore
  che blocca; se no lascia solo la voce nel registro. Se no un invio finito verso l'organizzazione di prima
  direbbe che quella nuova funziona.
- Un «togliere» riuscito svuota anche `cruscotto_ultimo_ok`: riacceso, lo stato dice quando parte il primo invio, non
  «ultimo invio alle 10:30, tutto bene» con i dati già tolti.

`notifiche` non calcola `stato`: livello `'errore'` solo se `cruscotto_errore` non è vuoto, con testo `BLOCCATO %
errore` (acceso) o `SPENTO_ERRORE % errore` (spento) e chiave `'cruscotto-errore-'` + i primi 8 caratteri esadecimali
dello sha256 del testo dell'errore; livello `'normale'` con `avviso_scadenza` (chiave `'cruscotto-scade-'` + la data;
D13); titolo «Cruscotto online», link alla pagina, `azioni` vuote.

- [ ] **Passo 1: le prove che falliscono** (client di prova di Flask):
  - `prova_configura_si_apre`: GET 200; nel menu la voce «Cruscotto online» viene subito dopo «Email e WhatsApp» ed è
    `attivo` qui; il campo del permesso non ha valore e ha `autocomplete="new-password"`; la pagina non contiene il
    permesso salvato né `testo_chiave` delle chiavi.
  - `prova_salva`: `'  ORGANIZZAZIONE-FINTA '` → `organizzazione-finta`; `' permesso_finto_123\n'` → `svela` del
    salvato è `permesso_finto_123`, con `SALVATO` e `APPUNTI`; `org_finta`, `-finta` e 40 caratteri →
    `ORG_NON_VALIDA`, niente salvato; un permesso con `-` o di 256 caratteri → `PERMESSO_NON_VALIDO`; con `proteggi`
    che dà `NON_PROTEGGE` → quel testo, niente salvato, spento; un salva con il permesso vuoto non tocca
    `cruscotto_permesso_del`, `cruscotto_permesso_scade`, `cruscotto_errore` e `cruscotto_ultimo_ok`; un'organizzazione
    diversa svuota `cruscotto_storico_del`, `cruscotto_ultimo_ok` e `cruscotto_errore`; da acceso un permesso nuovo, o
    un'organizzazione diversa, chiama `chiedi_invio` (sostituito da uno che conta) una volta con `subito=True` e dice
    `CHIESTO`; da spento, o senza cambiare niente, no.
  - `prova_accendi`: senza permesso → `SERVE_TUTTO`, spento; con tutto → acceso, `ACCESO`, `cruscotto_togli` tolto,
    chiavi di generazione 1 per i due pubblici, e una seconda accensione non le cambia; con `disponibile()` falso →
    `NON_PARTE`, spento; con il permesso salvato `dpapi:AAAA` → `PERMESSO_ILLEGGIBILE`, spento; con la chiave della
    Direzione `dpapi:AAAA` e quella del Reparto che non c'è → `CHIAVI_ILLEGGIBILI`, spento, e quella del Reparto non
    resta salvata; `spegni` → spento, `cruscotto_errore` vuoto, `SPENTO_ORA`.
  - `prova_configura_illeggibili` (con `cruscotto_ultimo_ok` scritto): chiave della Direzione `dpapi:AAAA` con
    generazione 1 → GET 200 con «chiave n. 1»; `mostra` → `CHIAVI_ILLEGGIBILI`; `cambia` → generazione 2, e dopo
    `mostra` dà il collegamento.
  - `prova_mostra`: senza chiavi `SENZA_CHIAVI`; con le chiavi e senza `cruscotto_ultimo_ok` `PRIMA_UN_INVIO`, e nella
    risposta né il collegamento né un `<svg` del QR; con `cruscotto_ultimo_ok`, POST `mostra` Direzione → 200,
    `Cache-Control: no-store`, il collegamento esatto in un campo `readonly`, `APPUNTI`, un `<svg` senza `<?xml` né
    `<!DOCTYPE`; la riga del registro senza la chiave; un GET dopo non ha il collegamento.
  - `prova_cambia`: generazione 2, `cruscotto_storico_del` vuoto, `CHIAVE_NUOVA`; il collegamento nuovo è diverso; da
    acceso `chiedi_invio` (sostituito da uno che conta) è chiamato una volta, con `subito=True`, da spento mai.
  - `prova_due_chiavi_di_fila`, con il GitHub finto e il `chiedi_invio` vero: acceso, `cambia` Direzione, un passo,
    `cambia` Reparto entro 2 minuti, un passo → due caricamenti, e nel secondo le quattro buste sono tutte di
    generazione 2.
  - `prova_richiesta_non_persa`: una richiesta che arriva subito dopo che il passo ha letto che non ce n'era resta, e il
    passo dopo manda; cruscotto spento con `cruscotto_togli` `'1'`, e mentre il passo toglie i dati arrivano «Accendi» e
    «Manda adesso» → lo stesso passo, finito di togliere, manda.
  - `prova_esito_di_prima`: mentre il giro carica cambia l'organizzazione salvata → `cruscotto_ultimo_ok` e
    `cruscotto_storico_del` restano vuoti, `cruscotto_permesso_scade` e `cruscotto_errore` come prima, e nel registro
    c'è la voce riuscita; lo stesso se cambia il permesso.
  - `prova_manda_adesso`: da spento → `PRIMA_ACCENDI`; acceso, due POST `manda` di fila → `CHIESTO`, poi
    `TROPPO_PRESTO`.
  - `prova_configura_togli`: dopo, `cruscotto_togli == '1'` e spento; `TOLTI`. Nella `prova_togli` che c'è già: dopo un
    «togliere» riuscito `cruscotto_ultimo_ok` è vuoto, e riacceso lo stato è `PRIMO_INVIO`.
  - `prova_vedi_e_nomi`: i cinque link di «Vedi cosa viene mandato»; nella tabella dei nomi una stanza col suo nome del
    programma accanto a «Stanza N».
  - `prova_altra_origine`: POST con `Origin: https://esempio.invalid` → 403.
  - `prova_notifiche`: un 401 → una notifica `'errore'` con titolo «Cruscotto online», testo `BLOCCATO %
    PERMESSO_RIFIUTATO` e il link alla pagina; lo stesso 401 una seconda volta → la stessa chiave; da spento con un
    errore → testo `SPENTO_ERRORE % …`; un errore di rete da più di un'ora (stato `DA_UN_ORA`) → nessuna notifica;
    scadenza fra 20 giorni → una `'normale'` con `SCADE`; spento senza errori → nessuna; `segreteria.notifiche_di` le
    contiene.
- [ ] **Passo 2:** le prove nuove falliscono.
- [ ] **Passo 3:** modulo, modello, menu, `app.py`, `notifiche`, `segreteria.py`; LEGGIMI (le due cartelle).
- [ ] **Passo 4:** le prove passano; `allinea_animata.py --copia`; `python strumenti/tutte_le_prove.py` passa nelle due
  cartelle.
- [ ] **Passo 5:** commit («Cruscotto online, passo 2: Configura e notifiche») e push.

### Compito 6: la pagina apre le buste (modo Pages)

**File:**
- Modifica: `gestionale/static/cruscotto_online/index.html`, `cruscotto.js` (e `cruscotto.css` solo se servono stili
  per i messaggi a pagina intera); `gestionale/prove_cruscotto_online.py` (la CSP attesa)
- Prova: `gestionale/prove_cruscotto_online_browser.py`

**Interfacce:**
- Usa: `cruscotto_busta.chiudi` e `testo_chiave` nelle prove; i campi del Compito 2.
- Produce: nella pagina il modo Pages, se e solo se `location.hostname` finisce con `.github.io`: l'organizzazione è il
  nome prima di `.github.io`, i dati si leggono da `https://raw.githubusercontent.com/<org>/dati-1/main/<pubblico>-oggi.json`
  e `…-storico.json` (`fetch` con `cache: 'no-store'` e il tempo massimo del passo 1). Ogni altro indirizzo è il modo
  locale, esattamente quello del passo 1.

`index.html`: la CSP aggiunge `worker-src 'none'; require-trusted-types-for 'script'; trusted-types 'none'` e `img-src`
diventa `'self'` (senza `data:`, che la pagina non usa; `connect-src 'self' https://raw.githubusercontent.com` resta);
in più `<meta name="referrer" content="no-referrer">`; nel corpo un paragrafo (`id="troppo-vecchio"`) con
`TROPPO_VECCHIO`, che `avvia()` toglie al `DOMContentLoaded` (lo script sta nella testa, senza `defer`); il
`<noscript>` resta «Per vedere il cruscotto serve JavaScript.» (D22).

In modo Pages, all'avvio, in quest'ordine, e ognuno ferma tutto con il suo testo a pagina intera:
1. dentro un'altra pagina (`window.top !== window.self`) → `IFRAME`;
2. solo se `'serviceWorker' in navigator`: se `getRegistrations()` ne dà almeno uno, o
   `navigator.serviceWorker.controller` non è `null`, si tolgono tutti (`unregister`) → `ESTRANEO`; la chiave non si
   legge;
3. non `isSecureContext` → `SOLO_HTTPS`; senza `crypto.subtle`, `TextDecoder`, `fetch` o se una prova di AES-GCM
   (chiave usa e getta, cifra e decifra) non riesce → `TROPPO_VECCHIO`;
4. il frammento, letto una volta: vuoto → `SENZA_CHIAVE`; se no devono esserci esattamente `p` e `k`, `p` fa
   `^(direzione|reparto)\.([1-9][0-9]{0,5})$`, `k` fa `^[A-Za-z0-9_-]{43}$` e ricodificata dà lo stesso testo, se no
   `NON_APRE`;
5. `importKey('raw', …, 'AES-GCM', false, ['decrypt'])`, poi i byte della chiave a zero (`fill(0)`); la `CryptoKey`,
   il frammento e i byte della chiave stanno solo in variabili della chiusura, mai in `window`, nel DOM o in
   `CruscottoOnline`;
6. il pubblico viene da `p`;
7. `hashchange` → `location.reload()`.

Lettura di una busta (stesso ordine): 404 → «nessun dato ancora»; testo più lungo di 3.000.000 caratteri, JSON che non
è un oggetto con esattamente `intestazione` e `sigillo`, base64url non stretto (solo `[A-Za-z0-9_-]`, ricodificato
uguale), intestazione di più di 4096 byte o non UTF-8 stretto o non JSON con esattamente `formato`, `pubblico`,
`generazione`, `file` → «dati non validi: non li mostro»; `formato` diverso → «i dati sono in un formato più nuovo:
aggiorna la pagina»; `pubblico` o `file` diversi da quelli attesi → «dati non validi…»; `generazione` più alta di quella
del collegamento → «Questo collegamento è stato sostituito…» a pagina intera; più bassa → «in attesa dei dati con la
chiave nuova»; sigillo − 28 byte non multiplo positivo del blocco del file → «dati non validi…»; decifratura (IV = i
primi 12 byte, AAD = i byte dell'intestazione) che non riesce → «Questo collegamento non apre i dati…» a pagina
intera; testo in chiaro non UTF-8 stretto, oltre 2.097.152 byte senza gli spazi in fondo, o non JSON → «dati non
validi…»; poi i controlli del passo 1.

- [ ] **Passo 1: le prove che falliscono.** In `prove_cruscotto_online.py` la CSP attesa (le tre parti nuove e
  `img-src 'self'`), il `referrer` e il paragrafo. In `prove_cruscotto_online_browser.py` un aiuto `pages(pg, buste,
  frammento)`:
  - per primo `pg.route('**/*')` che interrompe (`abort`) e conta; poi una rotta 404 per `favicon.ico`; poi le rotte
    precise, che registrate dopo valgono prima:
    - `https://organizzazione-finta.github.io/cruscotto/**`: i file della pagina presi dal programma di prova, con
      solo il corpo e il `Content-Type`;
    - `https://raw.githubusercontent.com/organizzazione-finta/dati-1/main/*`: le `buste` (nome → testo) con
      `content_type='application/json'` e `Access-Control-Allow-Origin: *`; se no 404;
    - per `pages_iframe`, `https://esempio.invalid/`;
  - registra tutte le richieste e gli errori della console; ogni prova `pages_*` finisce controllando che gli host
    siano solo `organizzazione-finta.github.io` e `raw.githubusercontent.com` (più `esempio.invalid` in
    `pages_iframe`), che il valore di `k` non sia mai in un indirizzo o in un `referer`, e che non ci siano errori
    JavaScript, violazioni della CSP o richieste interrotte;
  - le buste fatte con `chiudi` dai pacchetti del programma di prova (`dati/`), chiave `bytes(range(32))` per la
    Direzione e `bytes(range(32, 64))` per il Reparto, generazione 1.

  Le prove:
  - `pages_direzione`: stessi nomi e numeri di «oggi» della pagina locale; gli incassi nei periodi; le chiavi di
    `window.CruscottoOnline` sono quelle del passo 1 e nessun valore è una `CryptoKey`.
  - `pages_reparto`: nessun «incass» nella pagina; si leggono solo i file `reparto-*`.
  - `pages_senza_frammento`: il testo «serve il collegamento completo»; nessuna richiesta a raw.
  - `pages_frammento_storto`: senza `k`; `k` di 42 caratteri; `k` con `+`; `k` con l'ultimo carattere non canonico;
    `p=prova.1`; `p=direzione.0`; un parametro in più → «Questo collegamento non apre i dati…»; nessuna richiesta a raw.
  - `pages_chiave_sbagliata`: buste chiuse con un'altra chiave → «Questo collegamento non apre i dati…».
  - `pages_sostituito`: busta di generazione 2, collegamento 1 → «Questo collegamento è stato sostituito…».
  - `pages_in_attesa`: busta di generazione 1, collegamento 2 → «in attesa dei dati con la chiave nuova».
  - `pages_formato_nuovo`: `formato` `cruscotto-busta-aes/2` → «i dati sono in un formato più nuovo…».
  - `pages_busta_rotta`: 3.000.001 caratteri; sigillo di lunghezza sbagliata; intestazione con una chiave in più;
    `pubblico` Reparto nel file della Direzione; base64url non canonico → «dati non validi: non li mostro».
  - `pages_nessun_dato`: raw dà 404 → «nessun dato ancora».
  - `pages_iframe`: una pagina su `https://esempio.invalid/` con un `iframe` del cruscotto → nell'iframe il testo
    dell'altra pagina; nessuna richiesta a raw.
  - `pages_service_worker`: con `add_init_script` un `navigator.serviceWorker.getRegistrations` finto che dà una
    registrazione il cui `unregister` lascia un segno → `ESTRANEO`, il segno c'è, nessuna richiesta a raw; un secondo
    caso, con nessuna registrazione e un `navigator.serviceWorker.controller` finto non `null` → `ESTRANEO`.
  - `pages_non_https`: l'indirizzo https, con `add_init_script` di `Object.defineProperty(window, 'isSecureContext',
    {get: () => false})` → `SOLO_HTTPS`.
  - `pages_troppo_vecchio`: con `add_init_script` che toglie `crypto.subtle` → `TROPPO_VECCHIO`.
  - `pages_cambio_frammento`: da `p=direzione.1` a `p=reparto.1` (con la sua chiave) la pagina si ricarica e mostra il
    Reparto.
  - le prove del passo 1 (modo locale) passano tutte come prima.
- [ ] **Passo 2:** le prove nuove falliscono.
- [ ] **Passo 3:** `index.html` e `cruscotto.js` (modo Pages, i controlli d'avvio, la lettura delle buste).
- [ ] **Passo 4:** le due raccolte passano (5811); `allinea_animata.py --copia`; nell'animata (5812) anche;
  `python strumenti/tutte_le_prove.py --browser http://127.0.0.1:5811` (5812) nelle due cartelle.
- [ ] **Passo 5:** commit («Cruscotto online, passo 2: la pagina apre le buste») e push.

### Compito 7: ritmo, ritardi, giornata finita, ultimo visto; documenti

**File:**
- Modifica: `gestionale/static/cruscotto_online/cruscotto.js` (e `cruscotto.css` per i riquadri gialli, rossi e
  grigi); `gestionale/LEGGIMI.md` e, a mano, `gestionale-animata/LEGGIMI.md` (la pagina su GitHub Pages: collegamento,
  riquadri, cosa fare); `PASSAGGIO_DI_CONSEGNE.md` (stato e «Cose aperte»: passo 2 fatto, cosa resta per il passo 3,
  le note D1 e D16 per Giovanni)
- Prova: `gestionale/prove_cruscotto_online_browser.py`, `gestionale/prove_cruscotto_online.py` (il contrasto)

**Interfacce:**
- Usa: i campi del Compito 2 e il modo Pages del Compito 6. Solo in modo Pages, tranne le voci «Anche in modo locale»:
  il resto del modo locale resta com'è.

Le regole:
- Le ore si confrontano come minuti dell'orologio italiano: `creato`, `prossimo`, `fine_giornata` e adesso diventano
  minuti contati come se fossero UTC. Adesso viene da un secondo `Intl.DateTimeFormat('it-IT', {timeZone:
  'Europe/Rome', year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit', hourCycle:
  'h23'})`, letto con `formatToParts`. `// shortcut: nell'ora del cambio d'ora i confronti sbagliano di 60 minuti; se
  dà fastidio, mandare anche lo scarto dall'UTC.`
- Ultimo visto: in `localStorage`, chiave `cruscotto-visto-<pubblico>-<oggi|storico>`, il `creato` del pacchetto più
  nuovo mostrato. Un pacchetto letto più vecchio di quello ricordato: se la pagina ne mostra già uno più nuovo lo
  tiene; se no (pagina appena aperta) non mostra numeri. In tutti e due i casi la fascia del gruppo dice «in attesa di
  dati più nuovi di quelli delle H:MM». Un `creato` più di 10 minuti nel futuro si mostra, con i numeri e con la riga
  «l'ora di questi dati è nel futuro…» sotto il titolo del gruppo, e non si salva. Ogni uso di `localStorage` sta in
  `try`/`catch`: senza, la pagina funziona e non ricorda.
- Riquadri di «oggi», per ogni struttura, nel primo caso che vale:
  1. errori: il rosso «dati non validi» del passo 1;
  2. `creato` non di oggi: fuori dalla somma come al passo 1 («senza <nome>: nessun dato di oggi» nel titolo del
     gruppo), senza numeri; il riquadro dice: con `prossimo` `null` «nessun dato di oggi»; con adesso ≤ `prossimo` + 15
     minuti «nessun dato di oggi · primo invio atteso [lunedì 14/12 ]alle H:MM»; fino a `prossimo` + 120 minuti,
     giallo, «nessun dato di oggi · in ritardo: dati delle H:MM del GG/MM»; dopo, rosso, «ferma dalle H:MM del GG/MM»,
     e sopra i riquadri «<nome> non manda dalle H:MM del GG/MM»;
  3. `fine_giornata` non `null`, adesso ≥ `fine_giornata` e (`prossimo` `null` o `fine_giornata` ≤ `prossimo` + 120
     minuti): grigio, «giornata finita · ultimi dati delle H:MM» al posto della riga dell'ora; numeri e somma come al
     passo 1. Una struttura che a fine giornata era già ferma non torna grigia: vale il caso 5 (D24);
  4. `fine_giornata` `null` (oggi la struttura non manda): come al passo 1, mai giallo né rosso;
  5. adesso > `prossimo` + 120 minuti: rosso; «ferma dalle H:MM» al posto della riga dell'ora; i numeri si vedono ma
     la struttura è fuori dalla somma («senza <nome>: ferma» nel titolo del gruppo); sopra i riquadri «<nome> non
     manda dalle H:MM»;
  6. adesso > `prossimo` + 15 minuti: giallo; «in ritardo: dati delle H:MM» al posto della riga dell'ora; i numeri si
     vedono e restano nella somma; nel titolo del gruppo «<nome> in ritardo»;
  7. se no come al passo 1.

  Con `prossimo` `null` né 5 né 6. Nel titolo del gruppo i ritardi vanno dopo i «senza», nella stessa parentesi:
  «Gruppo (senza Centro Sud: ferma; Centro Nord in ritardo) · oggi venerdì 11/12», «Gruppo (Centro Nord in ritardo) ·
  oggi venerdì 11/12». Le ore H:MM e GG/MM di questi testi sono quelle di `creato`.
- Storico: con `creato` non di oggi tutti e quattro i titoli dei periodi finiscono con «, storico non di oggi» (al
  posto di «, fino a ieri» dove c'è); con `prossimo` non `null` e adesso > `prossimo` + 120 minuti una fascia gialla
  «settimana e mese fermi a GG/MM».
- Ritmo, per «oggi» e per lo storico, ognuno con la sua prossima lettura: all'apertura subito; dopo una lettura con un
  pacchetto più nuovo, `prossimo` ? max(`prossimo` + 1 minuto, adesso + 2 minuti) : adesso + 2 minuti; dopo una
  lettura uguale, più vecchia o fallita, adesso + 2 minuti. Un controllo ogni 30 secondi (`setInterval`), e uno subito
  quando la pagina torna in primo piano (`visibilitychange`, se non è `document.hidden`): sul telefono, a schermo
  spento, il giro si ferma.
- Anche in modo locale:
  - la vista si rifà solo se cambia: `disegna` tiene il testo dell'ultima vista fatta (`XMLSerializer`, prima di
    metterla nella pagina) e, se quella nuova è uguale, non tocca la pagina; se cambia, le tabelle aperte (riconosciute
    dalla struttura e dal grafico) restano aperte. Oggi a ogni giro si richiudono (D25);
  - le righe da aprire (`summary`) sono alte almeno 24 px; `.scorre` ha `tabindex="0"`, `role="region"` e
    `aria-label="Per stanza"`; `--muto` fa almeno 4,5 di contrasto su `--bg`, `--superficie` e `--primario-tenue` in
    tutti gli stili, chiari e scuri (oggi Carta chiaro sulla fascia fa 4,46).

- [ ] **Passo 1: le prove che falliscono**, in modo Pages, con `pg.clock` e buste fatte dagli aiuti `pacchetto()` e
  `inventato()` (Centro Nord e Centro Sud; `creato`, `prossimo` e `fine_giornata` scelti; oggi venerdì 11/12):
  - `ritmo`: «oggi» con `creato` 10:30 e `prossimo` 11:00, lo storico con `prossimo` sabato 12/12 07:30, orologio alle
    10:31; contando solo le richieste di `direzione-oggi.json`: una all'apertura, nessuna fino alle 11:00:59, una alle
    11:01; se dà lo stesso pacchetto, la prossima alle 11:03.
  - `in_ritardo`: Centro Nord con `fine_giornata` 20:30, `creato` 10:30, `prossimo` 11:00: alle 11:14 normale; alle
    11:20 il suo riquadro è giallo con «in ritardo: dati delle 10:30» e i suoi numeri, Centro Nord è nella somma e il
    titolo del gruppo ha «Centro Nord in ritardo».
  - `non_manda`: lo stesso alle 13:01: rosso con «ferma dalle 10:30» e i numeri, sopra i riquadri «Centro Nord non manda
    dalle 10:30», Centro Nord fuori dalla somma e «senza Centro Nord: ferma» nel titolo; Centro Sud, con
    `fine_giornata` `null`, resta come al passo 1.
  - `giornata_finita`: `creato` 20:30, `prossimo` sabato 07:30, `fine_giornata` 20:30: alle 20:31 grigio «giornata
    finita · ultimi dati delle 20:30», i numeri, nella somma; alle 23:00 lo stesso. `creato` 20:00, `prossimo` 20:30,
    `fine_giornata` 20:30, alle 23:00 → grigio «giornata finita · ultimi dati delle 20:00», niente rosso.
  - `ferma_dalla_mattina`: `creato` 10:30, `prossimo` 11:00, `fine_giornata` 20:30: alle 13:01 rosso, e alle 20:31 e
    alle 23:00 ancora rosso «ferma dalle 10:30», fuori dalla somma. Con `creato` 18:00 e `prossimo` 18:30 alle 20:31 è
    grigio.
  - `nessun_dato_di_oggi`: `creato` ieri 20:30 e `prossimo` oggi 07:30, orologio alle 07:40 → «nessun dato di oggi ·
    primo invio atteso alle 7:30»; con `prossimo` lunedì 14/12 07:30 → «… atteso lunedì 14/12 alle 7:30».
  - `nessun_dato_in_ritardo`: `creato` 10/12 20:30 e `prossimo` 11/12 07:30: alle 7:50 giallo «nessun dato di oggi · in
    ritardo: dati delle 20:30 del 10/12»; alle 9:31 rosso «ferma dalle 20:30 del 10/12» e sopra i riquadri «Centro Nord
    non manda dalle 20:30 del 10/12»; fuori dalla somma tutte e due le volte.
  - `copia_vecchia`: prima una busta delle 10:30, poi raw ridà quella delle 10:00 → restano i numeri delle 10:30 con
    «in attesa di dati più nuovi di quelli delle 10:30»; una pagina nuova, con le 10:30 ricordate e raw alle 10:00 →
    nessun numero, solo la fascia.
  - `futuro`: `creato` 12:00 con l'orologio alle 10:31 → i numeri e la riga del futuro sotto il titolo del gruppo;
    `localStorage` non scritto.
  - `storico_non_di_oggi`: storico con `creato` di ieri → tutti e quattro i titoli finiscono con «, storico non di
    oggi», mai «fino a ieri».
  - `settimana_ferma`: storico con `creato` 11/12 06:00 e `prossimo` sabato 12/12 07:30, orologio sabato 12/12 alle
    9:31 → «settimana e mese fermi a 10/12».
  - `senza_localstorage`: con `add_init_script` che fa sollevare `localStorage` → la pagina mostra i dati.
  - `in_primo_piano`: con l'orologio spostato oltre la prossima lettura senza far scattare il giro, un
    `visibilitychange` legge subito; con la pagina nascosta no.
  - `tabelle_aperte`, in modo locale e in modo Pages: una tabella aperta resta aperta dopo una lettura con lo stesso
    pacchetto (e la vista non si rifà) e dopo una con un pacchetto nuovo, e lì i numeri cambiano.
  - `righe_da_aprire`: a 375 px ogni `summary` è alto almeno 24 px, e `.scorre` si raggiunge con il tasto Tab.
  - in `prove_cruscotto_online.py`, `prova_contrasto`: dai colori scritti in `cruscotto.css`, `--muto` contro i tre
    sfondi in ogni stile, chiaro e scuro, almeno 4,5.
- [ ] **Passo 2:** le prove nuove falliscono.
- [ ] **Passo 3:** `cruscotto.js` e `cruscotto.css`.
- [ ] **Passo 4:** `allinea_animata.py --copia`; in tutte e due le cartelle `python strumenti/tutte_le_prove.py
  --browser http://127.0.0.1:5811` (5812): tutto passa.
- [ ] **Passo 5:** documenti; commit («Cruscotto online, passo 2: ritmo e ritardi nella pagina, documenti») e push.

## Decisioni di questo piano

Ognuna dice perché e quanto costa se è sbagliata.

- D1: le chiavi stanno sul PC della clinica, protette con DPAPI; chi usa quel PC con quell'utente può mostrare i
  collegamenti. Perché: le buste si chiudono ogni 30 minuti, senza nessuno davanti. Se sbagliata: chi entra nel PC vede
  anche i numeri del cruscotto, ma vede già tutto il programma. Da dire a Giovanni in una riga.
- D2: un solo gruppo di file (Formati), «oggi» uguale per tutti e chiuso due volte. Perché: gli indirizzi di raw non
  dipendono da altro, e un pubblico non vede mai i file dell'altro. Se sbagliata: si cambiano i nomi in due punti.
- D3: nessuno scarto dall'UTC nei pacchetti, solo l'ora italiana scritta (shortcut del cambio d'ora). Perché: è il modo
  del passo 1. Se sbagliata: per un'ora all'anno un «in ritardo» sbagliato.
- D4: `prossimo` per pacchetto, `fine_giornata` per struttura, tutti e due anche `null`. Perché: la pagina sa quando
  aspettare e quando la giornata è finita senza sapere gli orari. Se sbagliata: due chiavi da togliere.
- D5: modo Pages dal nome dell'host; nessuna rotta delle buste nel programma; le prove usano `page.route`. Se
  sbagliata: le buste si vedono solo nelle prove, non dal programma.
- D6: «Vedi cosa viene mandato» è la pagina locale in chiaro più i JSON da scaricare. Perché: è esattamente quello che
  va nella busta.
- D7: i numeri delle stanze si salvano e si mostrano in sola lettura; cambiarli (C12) viene dopo.
- D8: il ritmo della pagina del Compito 7. Perché: legge poco quando i dati sono freschi e subito dopo l'invio atteso.
  Se sbagliata: letture più rade o più fitte, nessun numero sbagliato.
- D9: gli orari persi si saltano. Perché: un PC acceso dopo ore non manda una raffica di pacchetti uguali.
- D10: Git Data API, commit senza autore e senza genitori con `force`, niente intestazione della versione dell'API.
  Senza autore GitHub mette l'account del permesso (al passo 3 l'utente macchina). Perché: il progetto dei dati non
  accumula storia, e le chiamate sono cinque. Se sbagliata: GitHub può tenere per un po' le versioni vecchie, che sono
  comunque chiuse a chiave.
- D11: le classi di errore del Compito 3; `Retry-After` serve solo a riconoscere l'attesa; niente rilettura dopo 409 o
  422; una sola soglia d'orologio, 10 minuti; gli errori bloccanti si riprovano a ogni orario fisso, senza le riprove
  a 2 e 10 minuti. Se sbagliata: un giro perso, il prossimo riprova.
- D12: se un pacchetto non passa i controlli, il giro non manda niente. Perché: meglio dati in ritardo che sbagliati.
  Il testo `CONTROLLI` è diverso da quello del §9.2 del progetto, perché i controlli fermano anche i numeri che non
  tornano.
- D13: la scadenza del permesso solo dall'intestazione di GitHub, con l'avviso 30 giorni prima, anche nelle notifiche
  (livello normale): la segreteria non apre Configura. Se sbagliata: senza intestazione nessun avviso, e il 401 lo dice
  comunque.
- D14: niente promemoria dei 12 mesi, niente copia delle chiavi, nessun blocco sul collegamento nuovo. Perché: si
  rifanno in un minuto con «Cambia la chiave».
- D15: il QR con un POST e `no-store`, nel registro senza la chiave; chiunque al PC della clinica lo può mostrare
  (come D1).
- D16: niente SRI né confronto con la pagina pubblicata: una pagina falsa sullo stesso indirizzo non si riconosce dalla
  pagina stessa. Da dire a Giovanni al passo 3.
- D17: i controlli del service worker e dell'iframe si fanno già al passo 2.
- D18: «Togli i dati da internet» spegne anche il cruscotto.
- D19: `cryptography` da 51.0.1, sotto la 52; la prova dell'eseguibile in Wine è del passo 3.
- D20: numeri che non tornano nella pagina restano il rosso «dati non validi» del passo 1.
- D21: la ricerca degli orari va avanti 62 giorni; oltre, `prossimo` è `null`.
- D22: il `<noscript>` resta «Per vedere il cruscotto serve JavaScript.» anche in modo Pages, e il paragrafo
  `TROPPO_VECCHIO` lo toglie `avvia()`. Perché: senza JavaScript i controlli non partono, e un browser troppo vecchio
  per lo script vede il paragrafo. Se sbagliata: un testo da cambiare.
- D23 (25/12/2026): il collegamento e il QR si mostrano solo dopo un primo invio riuscito con quell'organizzazione.
  Perché: con il nome sbagliato il collegamento porterebbe la chiave alla pagina di un altro. Se sbagliata: un passaggio
  in più la prima volta.
- D24 (25/12/2026): una struttura già ferma resta rossa e fuori dalla somma anche dopo la fine della giornata; chi
  spegne il PC meno di due ore e mezza prima della fine non dà nessun allarme. Perché: se no i numeri della mattina
  tornerebbero la sera nella somma del gruppo. Se sbagliata: qualche rosso di troppo la sera.
- D25 (25/12/2026): la vista si rifà solo se cambia, e le tabelle aperte restano aperte. Perché: a ogni giro si
  richiudevano. Se sbagliata: niente, la vista è la stessa.
- D26 (25/12/2026): da acceso, un permesso nuovo o un'organizzazione diversa fanno partire subito un invio. Perché: se no
  lo stato direbbe «Acceso: non riesco a mandare da un'ora. C'è internet?» fino al prossimo orario, proprio a chi ha
  appena sistemato (provato). Se sbagliata: un invio in più.
- D27 (25/12/2026): «Accendi», un permesso nuovo e un'organizzazione nuova scrivono nell'elenco degli invii una riga
  riuscita, e lo stesso fanno «Cambia la chiave» e «Togli i dati da internet»: gli errori di prima non contano più.
  Perché: lo stato guarda gli errori in cima all'elenco, e a chi ha appena sistemato direbbe ancora «Acceso: non riesco
  a mandare da un'ora. C'è internet?». Se sbagliata: un guasto che c'è ancora si vede solo al prossimo invio.

## Fuori da questo passo

- Il nome dell'organizzazione e tutto il GitHub vero (organizzazione, utente macchina, permesso, `dati-1`, il progetto
  `cruscotto`, Pages); la pubblicazione della pagina (uno script con il permesso temporaneo di Giovanni, con il suo
  via): passo 3.
- Versione, novità, guida; eseguibile e Setup con `cryptography` (prova in Wine) e il controllo di `LICENZE.txt` in
  `prove_installato.py`, che conta anche 3 lavori in sottofondo (con il cruscotto sono 4): passo 3.
- La persona della privacy legge il §9 del progetto; la settimana di prova sul PC di Giovanni.
- Cambiare i nomi delle stanze sul cruscotto (C12); immagini della pagina su Pages.
- Quando si unirà la 1.12.10 (accesso dagli altri PC): `/cruscotto-online/` e `/configura/cruscotto-online` nel
  censimento.

## Decisioni prese durante il lavoro e cose rimandate

Dai due registri di lavoro, che git non tiene. Le regole della crescita, con i perché, sono nel suo progetto
(`docs/superpowers/specs/2026-12-25-cruscotto-crescita-design.md`).

Decise:

- Una stanza tiene il suo numero anche se diventa una sala o si toglie; una nuova prende il più grande più uno.
  Perché: così «Stanza 2» resta la stessa. Se sbagliata: numeri che saltano.
- Se i numeri delle stanze salvati nel database sono rovinati, si rifanno da capo. Perché: un'impostazione rotta non
  deve fermare gli invii. Se sbagliata: una stanza può cambiare numero.
- Il nome dell'organizzazione lo controlla «Salva»; `collegamento()` si fida di quello salvato. Se sbagliata: un nome
  strano cambierebbe il sito del collegamento, che porta la chiave.
- Un permesso con caratteri che GitHub non usa si rifiuta prima di chiamarlo. Perché: `http.client` lo scriverebbe nel
  suo errore. Se sbagliata: un permesso buono rifiutato, se un giorno GitHub usa altri caratteri.
- Un orario conta come fatto già prima del giro. Perché: un giro che si rompe non si ripete ogni minuto. Se sbagliata:
  si aspetta il prossimo orario.
- `hide_parameters=True` in `modelli.py`, per tutto il programma. Perché: un errore del database scriveva nel registro
  anche i valori, dati dei pazienti compresi. Se sbagliata: errori meno facili da capire.
- `servizi.Regole` legge solo i turni delle date chieste, in tutto il programma. Perché: con molti turni salvati lo
  storico era più lento dei 30 secondi che la pagina aspetta. Se sbagliata: lo dicono le prove delle due cartelle.
- `gestionale.spec` prende tutti i codici a barre di `reportlab`. Perché: senza, il QR cade solo nel programma
  installato. Se sbagliata: qualche file in più.
- `strumenti/demo.py` ha una cartella di dati per ogni porta. Perché: due programmi di prova insieme si cancellavano il
  database. Se sbagliata: qualche cartella in più fra i file temporanei.
- Su Windows si prova all'unione (fatto il 26/12/2026: tutto verde). Perché: il ramo è fuori dalle prove automatiche
  apposta. Se sbagliata: un guasto solo di Windows si vede più tardi.
- (dalla rilettura finale, 26/12/2026) Una copia di sicurezza rimessa non riporta indietro il cruscotto, come gli
  accessi dagli altri PC; dopo una riparazione, o su un PC nuovo, com'era non si sa e il cruscotto si spegne, e se era
  già spento avvisa: le chiavi possono essere quelle vecchie. Lo stesso se poi l'aggiornamento della copia non riesce.
  Perché: la chiave cambiata tornava valida, e i dati tolti da internet ripartivano. Se sbagliata: dopo una riparazione
  va riacceso.
- (idem) Gli invii hanno un autore fisso, «Cruscotto». Perché: senza, GitHub ci scrive il nome e l'email di chi ha creato
  il permesso, e il progetto dei dati è pubblico. Se sbagliata: niente, il resto dell'invio non cambia.
- (idem) Il certificato di GitHub non valido ferma gli invii e va fra le notifiche; prima era un errore che passa da
  solo. Perché: di solito è un antivirus che controlla la rete, e nessuno lo diceva. Se sbagliata: un avviso in più.
- (idem) Mentre si stampa, la pagina (anche quelle di errore) toglie la chiave dal suo indirizzo, e dopo la rimette.
  Perché: Chrome e Firefox scrivono l'indirizzo su ogni foglio, anche nei PDF. Se sbagliata: con un browser che non dice
  quando ha finito, la chiave torna solo alla prima scelta, e chi prima ricarica deve riaprire il collegamento.
- (idem) «I primi numeri arrivano» dice il giorno del prossimo invio, non più «domani»: domani può essere festa.

Rimandate e non fatte, oltre a quelle di *Cose aperte* nel `PASSAGGIO_DI_CONSEGNE.md`:

- lo storico letto dalla pagina sul PC: se in clinica ci mette più di 10 secondi, dare 90 secondi solo a lui;
- se GitHub risponde per sbaglio «non c'è» (404) i numeri buoni spariscono fino alla lettura dopo, due minuti: la pagina
  non sa distinguerlo da «Togli i dati da internet»;
- di una struttura che usa solo la sala operatoria la pagina dice «non ha aperto»: sono gli ambulatori;
- se l'ultimo invio della sera non riesce, fino al mattino *Configura* scrive «riprovo tra poco»;
- mentre si rimette una copia, per un secondo o due il lavoro degli invii può leggere le impostazioni della copia: se
  proprio lì scatta un orario, parte un invio con la chiave di allora; quello di mezz'ora dopo lo copre;
- in un mese in cui in tutto il gruppo ha lavorato solo la sala operatoria la pagina si apre su Mese scorso;
- sul GitHub vero: un'organizzazione con le maiuscole, la data in cui scade il permesso, il ramo riscritto a ogni invio.
  `raw` tiene ogni file per 5 minuti (visto il 25/12 su un file pubblico): un invio si può vedere con quel ritardo;
- `prove_15.py`, `i_thread`: guarda l'esito prima che il lavoro in sottofondo lo scriva, e con il PC carico qualche
  volta cade. Non è di questo ramo.
