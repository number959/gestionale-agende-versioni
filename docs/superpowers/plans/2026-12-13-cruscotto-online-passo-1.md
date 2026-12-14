# Cruscotto online, passo 1: i numeri del programma e la pagina in locale — piano

> **Per chi esegue (agenti):** SOTTO-SKILL OBBLIGATORIA: superpowers:subagent-driven-development (consigliata) o
> superpowers:executing-plans, un compito alla volta. I passi usano le caselle (`- [ ]`).

**Obiettivo:** il programma calcola i numeri del cruscotto (solo numeri, da una lista chiusa) e una pagina con l'aspetto
del prototipo li mostra, aperta dal programma stesso, in locale.

**Architettura:** un modulo nuovo, `cruscotto_online.py` (un Blueprint come gli altri moduli), prepara tre pacchetti
JSON: «oggi», uguale per tutti, e «storico» per Direzione (con gli incassi) e per Reparto (senza). Usa solo le funzioni
di conto che ci sono già (`ambulatori.riepilogo_periodo`, `live.riepilogo`, `cassa`), controlla i pacchetti contro la
lista chiusa e li serve in `/cruscotto-online/dati/`. La pagina è statica (`static/cruscotto_online/`: HTML, CSS, JS) ed
è la stessa che al passo 3 andrà su GitHub Pages: legge i pacchetti, li ricontrolla con le stesse regole e disegna solo
con `createElement` e `textContent`. Al passo 2 la pagina leggerà le buste cifrate al posto di `dati/`.

**Tecnologie:** Python 3, Flask e SQLAlchemy del programma; HTML, CSS e JavaScript senza librerie; prove con gli script
`prove_*.py` del progetto e Playwright.

**Progetto:** `docs/superpowers/specs/2026-12-13-cruscotto-fhir-design.md`, sezioni 6 (cosa si vede) e 7 (il catalogo
dei numeri), con la nota in cima: il 13/12/2026 sera Giovanni ha ristretto la prima versione ai soli numeri del nostro
programma. Da quel progetto **non** si fanno FHIR, il kit, Centro Sud finta, il pubblico Prova, le buste a chiave
pubblica con i timbri, l'elenco firmato, lo strumento del gruppo. Il formato è il JSON descritto qui sotto.

## Vincoli di tutto il lavoro

- Worktree `/tmp/lc`, ramo `lavoro-cruscotto` (nato dal principale alla 1.12.9, `e33f9e6`). Si scrive in `gestionale/`;
  poi `python strumenti/allinea_animata.py --copia`, lanciato dentro `gestionale/`, porta i file comuni in
  `gestionale-animata/`; i file che lo script dice diversi si adattano a mano.
- Italiano semplice in pagina, messaggi, commenti e documenti: chi usa il programma è la segreteria.
- Mai dati veri. Nelle prove solo nomi inventati (strutture Centro Nord, Centro Sud, Poliambulatorio Mare; medici
  Fintini, Esempietti, Provolo; la paziente trappola «Trappola Fittizia»). Nei file nuovi e nelle immagini nessun nome
  vero di clinica, gruppo, persone o luoghi: il prototipo ne contiene, quindi da lì non si copiano titolo, nomi e dati
  dimostrativi.
- Nei pacchetti solo i numeri della lista chiusa: mai nomi o dati di pazienti, nomi di medici, nomi veri delle stanze,
  testi liberi, orari di singole visite, incassi di oggi.
- Alle funzioni di conto `adesso` si passa senza fuso (`datetime.now()` del PC), come fa tutto il programma. La pagina
  ragiona con l'ora italiana (`Intl`, fuso `Europe/Rome`).
- Pagina: mai `innerHTML`, `outerHTML`, `insertAdjacentHTML`, `document.write`, `eval`, `new Function`, attributi `on*`
  o `style` scritti con testo dei dati; nessuna risorsa esterna (niente Google Fonts: Inter e Manrope del programma);
  la regola CSP nel `<meta>` del Compito 3.
- Nessuna libreria nuova, né in Python né nella pagina.
- Prove nel browser sul programma di prova: `python strumenti/demo.py --porta 5811` (normale) o `--porta 5812`
  (animata). Mai le porte 5000–5002, 5050, 5080, 5085; si spengono solo i programmi avviati da sé.
- Prove complete: `python strumenti/tutte_le_prove.py` in ciascuna cartella, e con `--browser http://127.0.0.1:5811`
  (5812) anche quelle nel browser.
- Commit in italiano, per percorso (`git add -- <percorsi> && git commit -m "…" -- <percorsi>`), con le due righe
  finali di attribuzione dei commit precedenti del ramo. Dopo ogni compito `git push -u origin lavoro-cruscotto`.
  Niente fusioni nel ramo principale, niente versioni, niente pubblicazioni.

## Formato dei pacchetti

Gli «stati» sono sempre `{"totale", "fatti", "non_presentati", "disdetti", "da_segnare", "da_fare"}`, interi: i nomi di
`ambulatori.GRUPPI_PERIODO`, e i cinque sommano a `totale`.

`oggi.json`, uguale per tutti i pubblici:

```json
{"formato": 1, "tipo": "oggi", "creato": "2026-12-11T10:30",
 "strutture": [{"nome": "Centro Nord", "giorno": "2026-12-11",
                "appuntamenti": {"totale": 14, "fatti": 8, "non_presentati": 1, "disdetti": 1, "da_segnare": 0, "da_fare": 4},
                "da_confermare": {"giorno": "2026-12-14", "numero": 9},
                "mezze_prossime": {"totale": 24, "libere": 5}}]}
```

`da_confermare.giorno` è `null` quando non c'è un prossimo giorno con appuntamenti, e allora `numero` è 0.

`storico-direzione.json` (in `storico-reparto.json` mancano del tutto le chiavi `incassi` e `incassi_metodo`):

```json
{"formato": 1, "tipo": "storico", "pubblico": "direzione", "creato": "2026-12-11T10:30",
 "strutture": [{"nome": "Centro Nord",
   "giorni": [{"data": "2026-11-01", "appuntamenti": {"…": "stati"}, "incassi": {"numero": 3, "cent": 12000}}],
   "periodi": {
     "settimana": {"da": "2026-12-07", "a": "2026-12-10",
       "appuntamenti": {"…": "stati"}, "minuti_turno": 0, "minuti_occupati": 0, "mezze": 0, "libere": 0,
       "stanze": [{"nome": "Stanza 1", "appuntamenti": {"…": "stati"},
                   "minuti_turno": 0, "minuti_occupati": 0, "mezze": 0, "libere": 0}],
       "interventi": {"…": "stati"},
       "incassi_metodo": {"contanti": {"numero": 0, "cent": 0}, "pos": {"numero": 0, "cent": 0},
                          "bonifico": {"numero": 0, "cent": 0}, "assegno": {"numero": 0, "cent": 0},
                          "altro": {"numero": 0, "cent": 0}}},
     "settimana_scorsa": {"…": "come sopra"}, "mese": {"…": "come sopra"}, "mese_scorso": {"…": "come sopra"}}}]}
```

- `creato`: `adesso` al minuto, `AAAA-MM-GGTHH:MM`.
- `giorni`: ogni giorno dal primo del mese scorso a ieri (al massimo 61), anche a zero.
- Periodi: `settimana` dal lunedì a ieri (manca il lunedì); `settimana_scorsa` dal lunedì alla domenica prima; `mese`
  dal primo a ieri (manca il primo del mese); `mese_scorso` tutto il mese prima.
- Strutture: le attive, in ordine di id, come `comune.struttura_scelta`. Il nome è quello del programma (`st.nome`).
- Stanze: nome neutro «Stanza N», con N in ordine di id fra tutte le stanze non sala della struttura, attive o no.
  *shortcut: i nomi si ricalcolano a ogni pacchetto; al passo 2 si salvano e si cambiano in Configura.*

## Punti da guardare in revisione

1. Una struttura senza stanze, senza turni o chiusa oggi: tutto a zero e nessun errore; in pagina l'occupazione con 0
   minuti di turno è «—», mai `NaN` né «0%» (Compito 2, `prova_struttura_vuota`; Compito 5, `occupazione_zero`).
2. Una stanza disattivata con appuntamenti nel periodo compare come «Stanza N», mai con il suo nome né con «(non più
   attiva)» (Compito 2, `prova_stanze_neutre`).
3. Lunedì e primo del mese: `settimana` o `mese` mancano e la pagina lo dice, senza errori (Compito 2, `prova_periodi`;
   Compito 5, `periodo_mancante`).
4. Un pagamento con metodo vuoto o sconosciuto va in `altro`; nel pacchetto Reparto non c'è nessuna chiave `incassi`
   (Compito 2, `prova_incassi_direzione` e `prova_reparto_senza_incassi`).
5. Un nome di struttura con caratteri HTML (`<img src=x onerror=alert(1)>`) si legge come testo e non diventa un
   elemento (Compito 4, `nome_con_html`).

---

### Compito 1: la lista chiusa e il pacchetto «oggi»

**File:**
- Crea: `gestionale/cruscotto_online.py`, `gestionale/strumenti/cruscotto_vettori.json`
- Modifica: `gestionale/app.py` (registrazione dopo `live.collega(app, ses, LUCCHETTO)`)
- Prova: crea `gestionale/prove_cruscotto_online.py`; in `gestionale/strumenti/tutte_le_prove.py` aggiungere
  `prove_cruscotto_online.py` a `SENZA_BROWSER`

**Interfacce:**
- Produce:
  - `collega(app, fornitore_sessione, lucchetto=None)` e `ses()`, come in `cruscotto.py`
  - `STATI = ('fatti', 'non_presentati', 'disdetti', 'da_segnare', 'da_fare')`
  - `stati_da(d: dict) -> dict`: da una riga o dal totale di `riepilogo_periodo`, `totale` e i cinque `STATI`, interi
  - `pacchetto_oggi(s, adesso: datetime) -> dict`: il formato «oggi»
  - `controlla_pacchetto(p: dict) -> list[str]`: gli errori in italiano semplice; lista vuota vuol dire buono

- [ ] **Passo 1: le prove che falliscono.** `prove_cruscotto_online.py` segue lo schema di `prove_112.py` (cartella
  provvisoria in `LOCALAPPDATA`, `import app as A`, dati inventati, date fisse di dicembre 2026, `adesso` passato alle
  funzioni):
  - `prova_oggi_conta_come_il_riepilogo`: una struttura con cinque appuntamenti di oggi (uno ARRIVATO, uno
    NON_PRESENTATO, uno DISDETTO, uno finito prima di `adesso` senza esito, uno dopo `adesso`):
    `pacchetto_oggi(s, adesso)['strutture'][0]['appuntamenti'] == {'totale': 5, 'fatti': 1, 'non_presentati': 1,
    'disdetti': 1, 'da_segnare': 1, 'da_fare': 1}`, uguale a
    `stati_da(ambulatori.riepilogo_periodo(s, st, oggi, oggi, adesso)['totale'])`.
  - `prova_oggi_da_confermare_e_mezze`: con `r = live.riepilogo(s, st, adesso)`: `da_confermare.numero ==
    r['oggi']['da_confermare']` e `da_confermare.giorno == r['oggi']['prossimo_giorno']`; `mezze_prossime.totale` è il
    numero delle celle `'libera'` e `'occupata'` di `r['libere_tabella']['giorni'][*]['celle']`, `libere` quello delle
    `'libera'`.
  - `prova_niente_dati_personali`: la paziente «Trappola Fittizia» con note e telefono `3330000000`, il medico «Fittizi»,
    una stanza «Sala Trappola»: in `json.dumps(pacchetto_oggi(s, adesso))` non ci sono `Trappola`, `Fittizi`,
    `3330000000`.
  - `prova_vettori_python`: per ogni voce di `strumenti/cruscotto_vettori.json`,
    `(controlla_pacchetto(v['pacchetto']) == []) == v['valido']`, con il nome della voce nel messaggio.
  - `prova_oggi_passa_il_controllo`: `controlla_pacchetto(pacchetto_oggi(s, adesso)) == []`.
- [ ] **Passo 2:** `python prove_cruscotto_online.py` dentro `gestionale/`: fallisce perché `cruscotto_online` non c'è.
- [ ] **Passo 3: i vettori.** `strumenti/cruscotto_vettori.json` è una lista di `{"nome", "valido", "pacchetto"}`. Buoni:
  un «oggi»; uno «storico» Direzione e uno Reparto, piccoli (una struttura, due giorni, un periodo). Cattivi: una chiave
  sconosciuta (`"paziente": "x"`); stati che non sommano al totale; un numero negativo; `1.5`; `true` al posto di un
  numero; `"3"` al posto di un numero; una stanza `"Sala endoscopia"`; Reparto con `incassi`; `"formato": 2`; la data
  `"2026-13-01"`; `libere` più di `mezze`; `minuti_occupati` più di `minuti_turno`.
- [ ] **Passo 4: `cruscotto_online.py`** con `collega`, `ses`, `STATI`, `stati_da`, `pacchetto_oggi`,
  `controlla_pacchetto`.
  - `pacchetto_oggi`: per ogni struttura attiva (in ordine di id) `ambulatori.riepilogo_periodo(s, st, oggi, oggi,
    adesso)['totale']`, e una sola chiamata a `live.riepilogo(s, st, adesso)` per `da_confermare` e `mezze_prossime`.
  - `controlla_pacchetto`: confronta con uno schema fisso scritto nel modulo (chiavi permesse a ogni livello e tipi),
    poi le regole: i cinque stati sommano a `totale`; `libere <= mezze`; `minuti_occupati <= minuti_turno`; le stanze
    sommano agli appuntamenti del periodo; i `giorni` fra `da` e `a` sommano agli appuntamenti del periodo; nome di
    stanza solo `^Stanza [0-9]{1,3}$`; nome di struttura da 1 a 80 caratteri, senza caratteri di controllo; date
    `AAAA-MM-GG` vere; `creato` `AAAA-MM-GGTHH:MM`; numeri `int` (non `bool`) da 0 in su; `pubblico` solo nello storico,
    `direzione` o `reparto`; Reparto senza `incassi` e `incassi_metodo`; `formato == 1`. Ogni errore dice dove: «Centro
    Nord, settimana: i cinque stati fanno 9, il totale è 10».
- [ ] **Passo 5:** registrare il modulo in `app.py` (`cruscotto_online.collega(app, ses, LUCCHETTO)` dopo
  `live.collega`) e aggiungere la raccolta a `SENZA_BROWSER`.
- [ ] **Passo 6:** `python prove_cruscotto_online.py`: tutto passa.
- [ ] **Passo 7:** commit («Cruscotto online, passo 1: la lista chiusa e i numeri di oggi») e push.

### Compito 2: il pacchetto «storico» per Direzione e Reparto

**File:**
- Modifica: `gestionale/cruscotto_online.py`; `gestionale/ambulatori.py` (in `riepilogo_periodo`, il dizionario di ogni
  riga di `righe_stanze` prende anche `id=r.id`)
- Prova: `gestionale/prove_cruscotto_online.py`

**Interfacce:**
- Consuma: `stati_da`, `controlla_pacchetto` (Compito 1).
- Produce:
  - `nomi_stanze(st) -> dict[int, str]`: `{id: 'Stanza N'}` per tutte le stanze di `st.risorse` con
    `r.tipo != ambulatori.TIPO_SALA`, attive o no, N da 1 in ordine di id
  - `periodi(oggi: date) -> dict[str, tuple[date, date]]`: chiavi `settimana`, `settimana_scorsa`, `mese`,
    `mese_scorso`; senza `settimana` il lunedì e senza `mese` il primo del mese
  - `pacchetto_storico(s, adesso: datetime, pubblico: str) -> dict`: `pubblico` è `'direzione'` o `'reparto'`,
    altrimenti `ValueError`

- [ ] **Passo 1: le prove che falliscono.**
  - `prova_riepilogo_ha_id_stanza`: ogni riga di `riepilogo_periodo(...)['stanze']` ha `id` uguale a quello della sua
    stanza.
  - `prova_periodi`: con `date(2026, 12, 14)` (lunedì) non c'è `settimana`, `settimana_scorsa == (date(2026, 12, 7),
    date(2026, 12, 13))`, `mese == (date(2026, 12, 1), date(2026, 12, 13))`, `mese_scorso == (date(2026, 11, 1),
    date(2026, 11, 30))`; con `date(2026, 12, 1)` non c'è `mese`; con `date(2026, 12, 10)` (giovedì) `settimana ==
    (date(2026, 12, 7), date(2026, 12, 9))`.
  - `prova_giorni_dal_mese_scorso`: con `adesso = datetime(2026, 12, 10, 10, 0)` i `giorni` vanno dal `2026-11-01` al
    `2026-12-09` (39 giorni), ciascuno con gli stati della stessa riga di `riepilogo_periodo(s, st, date(2026, 11, 1),
    date(2026, 12, 9), adesso)['giorni']`.
  - `prova_stanze_neutre`: una stanza «Ecografia» attiva e una «Sala Trappola» disattivata dopo un appuntamento nel
    periodo diventano «Stanza 1» e «Stanza 2»; nel JSON del pacchetto non ci sono `Ecografia`, `Trappola`, `non più
    attiva`.
  - `prova_somme`: in ogni periodo le stanze e i giorni sommano agli appuntamenti; `controlla_pacchetto(...) == []` per
    tutti e due i pubblici.
  - `prova_incassi_direzione`: ieri tre pagamenti (CONTANTI 5000, POS 7000, uno con `pagamento` vuoto da 1000): il giorno
    di ieri ha `incassi == {'numero': 3, 'cent': 13000}`; nella settimana `incassi_metodo['contanti'] == {'numero': 1,
    'cent': 5000}`, `['pos'] == {'numero': 1, 'cent': 7000}`, `['altro'] == {'numero': 1, 'cent': 1000}`; un pagamento
    di oggi non compare da nessuna parte.
  - `prova_reparto_senza_incassi`: in `json.dumps(pacchetto_storico(s, adesso, 'reparto'))` non c'è `incassi`.
  - `prova_interventi`: un intervento di sala ARRIVATO e uno DISDETTO nella settimana scorsa: `interventi ==
    {'totale': 2, 'fatti': 1, 'non_presentati': 0, 'disdetti': 1, 'da_segnare': 0, 'da_fare': 0}`, uguale a
    `stati_da(riepilogo_periodo(..., parte='sala')['totale'])`.
  - `prova_struttura_vuota`: una struttura senza stanze né appuntamenti: tutto a zero, `controlla_pacchetto == []`.
- [ ] **Passo 2:** lanciare: falliscono.
- [ ] **Passo 3:** in `ambulatori.riepilogo_periodo` aggiungere `id=r.id` alle righe di `righe_stanze` (una riga).
- [ ] **Passo 4: `nomi_stanze`, `periodi`, `pacchetto_storico`.**
  - Giorni: una chiamata `ambulatori.riepilogo_periodo(s, st, primo_del_mese_scorso, ieri, adesso)` per gli appuntamenti
    e una `cassa.riepilogo_mese(s, primo_del_mese_scorso, ieri, st.id)` per gli incassi (`giorni[].n`,
    `giorni[].totale` in centesimi); se i giorni sono più di 61, `ValueError`.
  - Per ogni periodo: `riepilogo_periodo(s, st, da, a, adesso)` per totale e stanze (nomi da `nomi_stanze`, per `id`) e
    `riepilogo_periodo(..., parte='sala')['totale']` per gli interventi; gli incassi per metodo da
    `cassa.incassi(s, da, a, st.id)` (sempre con `st.id`: senza dà tutte le strutture), contati per `a.pagamento` nelle
    chiavi minuscole di `modelli.METODI_PAGAMENTO` e in `altro` per vuoto o sconosciuto, con gli importi da
    `a.pagato_cent or 0`.
  - Reparto: si fa il pacchetto Direzione e si tolgono `incassi` dai giorni e `incassi_metodo` dai periodi.
- [ ] **Passo 5:** lanciare `prove_cruscotto_online.py` e `prove_112.py`: passano tutte e due.
- [ ] **Passo 6:** commit («Cruscotto online, passo 1: lo storico per Direzione e Reparto») e push.

### Compito 3: gli indirizzi nel programma

**File:**
- Modifica: `gestionale/cruscotto_online.py`
- Crea: `gestionale/static/cruscotto_online/index.html` (per ora solo il `<head>` qui sotto e un `<body>` vuoto con lo
  script), `cruscotto.css` e `cruscotto.js` vuoti; li riempie il Compito 4
- Prova: `gestionale/prove_cruscotto_online.py`

**Interfacce:**
- Produce:
  - `GET /cruscotto-online/` dà `static/cruscotto_online/index.html`
  - `GET /cruscotto-online/<nome>` solo per `cruscotto.css` e `cruscotto.js`, altrimenti 404
  - `GET /cruscotto-online/fonts/<nome>` solo per i quattro `.woff2` di `static/fonts/`, altrimenti 404
  - `GET /cruscotto-online/dati/oggi.json`, `…/storico-direzione.json`, `…/storico-reparto.json`: il pacchetto con
    `comune.json_sicuro` e `Cache-Control: no-store`; se `controlla_pacchetto` trova errori, 500 con
    `{"errore": "numeri che non tornano", "dettagli": [...]}` e una riga nel registro (`logging`)

Il `<head>` di `index.html`: `charset` UTF-8, `viewport`, il titolo «Cruscotto del gruppo», `cruscotto.css`, e la regola
`<meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'self'; style-src 'self';
font-src 'self'; img-src 'self' data:; connect-src 'self' https://raw.githubusercontent.com; base-uri 'none';
form-action 'none'">`. Con `style-src 'self'` gli attributi `style` nell'HTML non valgono: si usano le classi.

- [ ] **Passo 1: le prove che falliscono** (con `A.app.test_client()`):
  - `prova_indirizzi`: le tre pagine di dati rispondono 200 con `formato == 1` e `no-store` in `Cache-Control`;
    `/cruscotto-online/` risponde 200 e contiene `Content-Security-Policy`; `/cruscotto-online/cruscotto.js` 200;
    `/cruscotto-online/fonts/inter-latin.woff2` 200; `/cruscotto-online/app.py`,
    `/cruscotto-online/fonts/..%2F..%2Fapp.py`, `/cruscotto-online/dati/altro.json` 404.
  - `prova_dati_non_validi`: con `cruscotto_online.controlla_pacchetto` sostituita per la prova da una che dà `['x']`,
    `/cruscotto-online/dati/oggi.json` risponde 500 con `errore`.
- [ ] **Passo 2:** lanciare: falliscono.
- [ ] **Passo 3:** le rotte nel Blueprint, con `send_from_directory` (cartelle da `current_app.static_folder`) e liste
  fisse dei nomi permessi.
- [ ] **Passo 4:** lanciare: passano.
- [ ] **Passo 5:** commit («Cruscotto online, passo 1: gli indirizzi nel programma») e push.

### Compito 4: la pagina, vista «Oggi»

**File:**
- Riempie: `gestionale/static/cruscotto_online/index.html`, `cruscotto.css`, `cruscotto.js`
- Prova: crea `gestionale/prove_cruscotto_online_browser.py` e lo aggiunge a `NEL_BROWSER` in
  `strumenti/tutte_le_prove.py`; aggiunge una prova a `gestionale/prove_cruscotto_online.py`

**Interfacce:**
- Consuma: i tre indirizzi `dati/` e il `<head>` (Compito 3), il formato dei pacchetti.
- Produce, in `window.CruscottoOnline`, per le prove e per il passo 2:
  - `controlla(p) -> string[]`: le stesse regole di `controlla_pacchetto`
  - `somma(strutture) -> {stati, mezze, da_confermare, escluse}`: le strutture con errori restano fuori (`escluse`, con
    il motivo); `da_confermare` si somma solo se il giorno è lo stesso per tutte, se no è `null`
  - `carica() -> Promise`: al passo 1 legge `dati/oggi.json` e `dati/storico-<pubblico>.json` (pubblico da
    `?pubblico=reparto`, altrimenti `direzione`); al passo 2 qui entrano le buste
  - dentro `cruscotto.js`, non esposta: `el(tag, attributi, figli)`, l'unico modo di creare elementi

**Aspetto**, dal prototipo `gestionale/strumenti/cruscotto_prototipo/cruscotto.html`: si tengono le variabili dei colori,
i quattro stili (`data-stile` su `<html>`: clinica, notturno, carta, contrasto; l'ultimo scelto si ricorda in
`localStorage`, chiave `cruscotto-stile`, dentro un `try`), il chiaro e lo scuro con `prefers-color-scheme`, le schede con
i numeri grandi, le barre, `prefers-reduced-motion`. Si tolgono Google Fonts (al loro posto `@font-face` su
`fonts/inter-latin.woff2`, `fonts/inter-latin-ext.woff2`, `fonts/manrope-latin.woff2`, `fonts/manrope-latin-ext.woff2`),
titolo e nomi del prototipo, «In diretta», «Adesso in clinica», «Tipo di visita», «Prestazioni più richieste»,
«Medici», «Da guardare» e i dati dimostrativi. Il codice che disegna si riscrive con una funzione
`el(tag, attributi, figli)` che usa solo `document.createElement`, `setAttribute` e `textContent`; i grafici con
`createElementNS` in SVG.

**Vista Oggi** (sezioni 6.3 e 6.7 del progetto):
- In cima «Cruscotto del gruppo · Direzione» (o «· Reparto»), il pulsante «Aggiorna», le schede [Oggi] [Settimana]
  [Sett. scorsa] [Mese] [Mese scorso] e i filtri [Tutte] più uno per struttura.
- La fascia «Gruppo · oggi venerdì 11/12»: appuntamenti e i cinque stati sommati; «mezze giornate senza medico nei
  prossimi 8 giorni: 12 su 60»; «da confermare» solo se il giorno è uguale per tutte.
- Un riquadro per struttura (sul telefono uno sotto l'altro): «dati delle 10:30» (da `creato`), appuntamenti, i cinque
  stati, «da confermare lunedì 14/12: 9», «mezze giornate senza medico, 8 giorni: 5 su 24».
- Un pacchetto che non passa `controlla`: in rosso «dati non validi: non li mostro»; una struttura con errori: il suo
  riquadro in rosso e la fascia «Gruppo (senza Centro Sud: dati non validi)». `giorno` diverso da oggi in ora
  italiana: «nessun dato di oggi». Errore di rete: «non riesco a leggere i dati: riprovo tra poco».
- «Oggi» si rilegge ogni 120 secondi e con «Aggiorna»; lo storico all'apertura e con «Aggiorna».
- Oggi in ora italiana: `new Intl.DateTimeFormat('en-CA', {timeZone: 'Europe/Rome', year: 'numeric', month:
  '2-digit', day: '2-digit'}).format(new Date())` dà `AAAA-MM-GG`. Le date dei pacchetti sono giorni senza ora: per il
  nome del giorno si usa `new Date(Date.UTC(a, m - 1, g))` con `timeZone: 'UTC'`, mai `new Date('AAAA-MM-GG')` in ora
  locale.
- `<noscript>`: «Per vedere il cruscotto serve JavaScript.»

- [ ] **Passo 1: le prove che falliscono.**
  - In `prove_cruscotto_online.py`, `prova_pagina_senza_html_dai_dati`: `cruscotto.js` non contiene `innerHTML`,
    `outerHTML`, `insertAdjacentHTML`, `document.write`, `eval(`, `new Function`; `index.html` e `cruscotto.css` non
    contengono `googleapis` né indirizzi `http://` o `https://` fuori dal `<meta>` CSP; nei tre file non c'è il testo
    del `<title>` del prototipo, letto dal prototipo stesso durante la prova (così la prova non scrive nomi veri).
  - In `prove_cruscotto_online_browser.py`, con lo schema di `prove_112_browser.py` (indirizzo dal primo argomento):
    - `oggi_come_i_dati`: aperta `/cruscotto-online/`, per ogni struttura di `dati/oggi.json` (letto con
      `page.request`) il riquadro ha il suo nome e gli stessi numeri; la fascia «Gruppo» ha la somma degli
      appuntamenti; nessun errore JavaScript né violazione CSP (`page.on('console')`, `page.on('pageerror')`).
    - `nome_con_html`: con `page.route('**/dati/oggi.json', …)` un pacchetto buono con una struttura di nome
      `<img src=x onerror=alert(1)>`: il nome si legge come testo, nella pagina non c'è nessun `img`, nessun dialogo.
    - `pacchetto_cattivo`: con `page.route` un pacchetto con gli stati che non sommano: «dati non validi» nel riquadro,
      «senza» nella fascia.
    - `stili`: i quattro pulsanti di stile cambiano `data-stile` su `<html>`; ricaricando resta l'ultimo.
    - `telefono`: a 390 px di larghezza niente scorrimento laterale (`scrollWidth <= clientWidth`).
    - `vettori_js`: per ogni voce di `strumenti/cruscotto_vettori.json`,
      `page.evaluate('p => CruscottoOnline.controlla(p).length === 0', v['pacchetto']) == v['valido']`.
- [ ] **Passo 2:** lanciare le prove senza browser e, con il programma di prova su 5811, quelle nel browser:
  falliscono.
- [ ] **Passo 3:** scrivere `index.html`, `cruscotto.css`, `cruscotto.js` per la vista Oggi.
- [ ] **Passo 4:** lanciare: passano.
- [ ] **Passo 5:** commit («Cruscotto online, passo 1: la pagina, vista Oggi») e push.

### Compito 5: la pagina, i quattro periodi

**File:**
- Modifica: `gestionale/static/cruscotto_online/cruscotto.js`, `cruscotto.css`
- Prova: `gestionale/prove_cruscotto_online_browser.py`

**Interfacce:**
- Consuma: `controlla`, `somma`, `carica`, `el` (Compito 4); il formato «storico».
- Produce, in `window.CruscottoOnline`: `sommaPeriodo(strutture, chiave) -> {appuntamenti, minuti_turno,
  minuti_occupati, mezze, libere, interventi, giorni, incassi_metodo, escluse}`: le somme del periodo `chiave` fra le
  strutture valide che lo hanno; `incassi_metodo` è `null` per Reparto.

Per ogni periodo (schede Settimana, Sett. scorsa, Mese, Mese scorso), nella fascia «Gruppo» e in ogni struttura:
- il titolo con le date e, per quelli in corso, «fino a ieri»; se il periodo manca: «La settimana è appena cominciata:
  i primi numeri arrivano domani» (o «Il mese è appena cominciato: …»);
- appuntamenti nei cinque stati; i non presentati in percentuale su fatti più non presentati, «—» se il divisore è 0;
- visite per giorno con le barre: i `giorni` dello storico dentro il periodo, `fatti` per giorno;
- per stanza: i cinque stati, l'occupazione `minuti_occupati / minuti_turno` («—» con 0 minuti di turno), le mezze
  giornate libere «x su y»;
- interventi di sala nei cinque stati, solo in totale;
- solo Direzione: incassi per giorno (barre) e per metodo, in euro con `Intl.NumberFormat('it-IT', {style: 'currency',
  currency: 'EUR'})` (12000 centesimi: «120,00 €»);
- in fondo «Come si contano», una nota per numero: «fatti» = arrivo segnato, anche con la visita in corso; «da
  segnare» = orario finito senza esito; «da confermare» conta anche gli interventi delle sale operatorie; il cruscotto
  conta come il Riepilogo del periodo, non come la pagina Statistiche, che lascia fuori i non presentati.
- Somme del gruppo: conteggi, minuti e centesimi; le percentuali si ricalcolano dalle somme; le stanze non si sommano
  fra strutture e restano nei riquadri.

- [ ] **Passo 1: le prove nel browser che falliscono.**
  - `periodi_come_i_dati`: in ogni scheda, per ogni struttura, i numeri sono quelli di `dati/storico-direzione.json`;
    la percentuale dei non presentati della fascia è calcolata dalle somme.
  - `reparto_senza_incassi`: con `?pubblico=reparto` nella pagina non ci sono «Incassi» né «€», e la pagina chiede
    `storico-reparto.json`.
  - `periodo_mancante`: con `page.route` uno storico senza `settimana`: la scheda Settimana dice «appena cominciata»,
    nessun errore JavaScript.
  - `occupazione_zero`: con `page.route` una stanza con `minuti_turno` 0: l'occupazione è «—».
- [ ] **Passo 2:** lanciare: falliscono.
- [ ] **Passo 3:** scrivere il codice.
- [ ] **Passo 4:** lanciare: passano.
- [ ] **Passo 5:** commit («Cruscotto online, passo 1: la pagina, i periodi») e push.

### Compito 6: le due cartelle, tutte le prove, i documenti, le immagini

**File:**
- Copia: `gestionale-animata/` con `allinea_animata.py --copia`
- Modifica: `gestionale/LEGGIMI.md` e `gestionale-animata/LEGGIMI.md` (un paragrafo «Cruscotto online (in
  costruzione)»: cosa fa il passo 1, gli indirizzi, le prove); `PASSAGGIO_DI_CONSEGNE.md` (stato: passo 1 fatto, ramo,
  cosa manca)

- [ ] **Passo 1:** dentro `gestionale/`, `python strumenti/allinea_animata.py --copia`; se dice file diversi, adattarli
  a mano.
- [ ] **Passo 2:** in tutte e due le cartelle `python strumenti/tutte_le_prove.py`; con il programma di prova (5811
  normale, 5812 animata) anche `--browser http://127.0.0.1:5811` (5812). Tutto passa; ogni guasto che c'era già prima
  di questo ramo si scrive con il motivo.
- [ ] **Passo 3:** due immagini della pagina dal programma di prova, solo con nomi inventati: vista Oggi e vista Mese,
  stile Clinica, 1280×800, `device_scale_factor` 2; fuori dal progetto, nel blocco appunti della sessione.
- [ ] **Passo 4:** documenti; commit («Cruscotto online, passo 1: le due cartelle e i documenti») e push.

## Fuori da questo passo

- Cifratura con una chiave per pubblico, collegamenti, invio su GitHub ogni 30 minuti, Configura con i nomi delle
  stanze salvati, `prossimo` e `fine_giornata` nei pacchetti, i riquadri «in ritardo», «non manda» e «giornata
  finita» (6.5), browser troppo vecchio: passo 2.
- Versione, guida, novità, pubblicazione della pagina, installazione in clinica: passo 3, solo con il via di Giovanni.
- Quando si unirà la 1.12.10 (accesso dagli altri PC): gli indirizzi `/cruscotto-online/` vanno nel censimento, con la
  parte «Statistiche e report».

## Decisioni prese durante il lavoro e cose rimandate

Copiate dal registro di lavoro del passo 1 (che git non tiene), così restano. Ogni decisione dice perché e quanto costa
se è sbagliata; ogni cosa rimandata dice dove è andata a finire.

- Ruling R1: controlla_pacchetto nel C1 copre i due formati; ogni chiave del formato è obbligatoria, tranne: uno qualsiasi dei quattro periodi può mancare; da_confermare.giorno può essere null (e allora numero 0); Direzione vuole incassi e incassi_metodo, Reparto non li deve avere; per ogni periodo tutti i giorni fra da e a devono esserci nei giorni — perché: i vettori del C1 hanno lo storico e la lista è chiusa — se sbagliato: un pacchetto buono scartato, lo prendono prova_oggi_passa_il_controllo e prova_somme.
- Ruling R2: le prove nel browser e le immagini usano il programma di prova con TZ=Europe/Rome — perché: la pagina ragiona in ora italiana, e su un PC in UTC fra le 23 e le 24 direbbe «nessun dato di oggi» — se sbagliato: tocca solo il modo di lanciare le prove.
- Ruling R3: portato nel ramo 96627e1 (prove_112.py, dal ramo lavoro-accessi) come b260faa — perché: dal 7/12/2026 prove_112 cade anche sulla 1.12.9 per la data, e il Compito 2 vuole prove_112 verde — se sbagliato: è solo una prova, la stessa modifica è già nel ramo della 1.12.10.
- Compito 1: minor (deferred): storico, date non confrontate con creato (giorni da oggi in poi, da dopo a, giorno doppio, due «Stanza 1») → Compito 2 (R4)
- Compito 1: minor (deferred): nessun vettore con chiavi speciali in JS (constructor, __proto__, toString) → Compito 2 (R4)
- Compito 1: minor (deferred): nessun vettore buono con nome di 80 punti di codice con un emoji → Compito 2 (R4)
- Compito 1: minor (deferred): l'ordine per id non è provato (Centro Nord viene prima anche per nome) → Compito 2 (R4)
- Compito 1: minor (deferred): messaggi «manca» e delle foglie con il trattino basso della chiave → Compito 2 (R4)
- Compito 1: minor (deferred): periodi {} accettato → settimana_scorsa e mese_scorso obbligatori (R4)
- Compito 1: minor (deferred): pulizia del nome scritta dentro pacchetto_oggi; i nomi puliti possono coincidere → funzione comune e nomi unici (R4)
- Compito 1: minor (deferred): Configura salva ancora tab e caratteri di controllo nei nomi (anagrafiche.py) — resta fuori: il pacchetto li pulisce dove li costruisce
- Compito 1: minor (deferred): 1.0 e 1e2 sono float in Python e interi in JS — nessun vettore deve averli; da dire al Compito 4
- Compito 1: minor (deferred): la guardia «numero ... if giorno else 0» non ha prova (servirebbe una disdetta fra due letture)
- Compito 1: minor (deferred): Python/JS: lo specchio usa Number.isSafeInteger(v) && v >= 0 — da dire al Compito 4
- Ruling R4: le minori del Compito 1 su storico, vettori, mondo di prova e nomi diventano requisiti del Compito 2 (date dei giorni prima del giorno di creato, date uniche, da ≤ a, nomi delle stanze unici nel periodo, settimana_scorsa e mese_scorso sempre, nomi di struttura unici nel pacchetto con una funzione comune, in Direzione gli incassi dei giorni del periodo uguali a quelli per metodo, vettori constructor/__proto__ e nome di 80 punti di codice con emoji, Centro Sud creato prima di Centro Nord, messaggi senza trattino basso) — perché: sono nella parte che il Compito 2 cambia e costano poco prima dello specchio in JS — se sbagliato: qualche riga da togliere.
- Ruling R5: la suite completa dopo il giro 1 non si rilancia a parte, la rilancia il Compito 2 su C1+C2 — perché: il giro tocca solo cruscotto_online.py, le sue prove e i vettori, e passano prove, prove_112 e prove_cruscotto_online — se sbagliato: un guasto del C1 esce nel Compito 2 e si corregge lì.
- Nota per dopo (non di questo piano): la 1.12.9 ascolta solo su 127.0.0.1 (app.presa_in_ascolto), quindi /cruscotto-online/ è solo per il PC stesso. Quando lavoro-accessi (altri PC) e lavoro-cruscotto si uniscono, le rotte /cruscotto-online/ vanno nel censimento degli accessi, con gli incassi solo a chi ha la cassa.
- Compito 2: minor (deferred): chiavi non permesse scritte con il trattino basso (due revisori) → Compito 3 (R6.1)
- Compito 2: minor (deferred): «da dopo a» dà a cascata altri messaggi → Compito 3 (R6.2)
- Compito 2: minor (deferred): giorni senza limite di numero → Compito 3 (R6.3, al massimo 61)
- Compito 2: minor (deferred): nessuna prova del pacchetto storico di lunedì e il primo del mese → Compito 3 (R6.4)
- Compito 2: minor (deferred): generatore dei vettori non nel repository (è in scratchpad/compito2, rifà il JSON byte per byte, copiato nel workspace) → Compito 3 (R6.5)
- Compito 2: minor (deferred): commento shortcut: vago → Compito 3 (R6.6)
- Compito 2: minor (deferred): un salvataggio durante la costruzione fa fallire il controllo del pacchetto (gara.py dell'attacco) → Compito 3 (R6.7, si ricostruisce una volta)
- Ruling R6: le sette minori del Compito 2 diventano requisiti del Compito 3 (stessi file, e il Compito 4 deve copiare regole e messaggi esatti) — perché: dopo lo specchio in JS ogni cambio di messaggio costa il doppio — se sbagliato: righe in più in un compito già piccolo.
- Compito 3: minor (deferred): la regola dei 61 giorni conta anche i giorni doppi o di oggi (due messaggi) — resta (R7)
- Compito 3: minor (deferred): due cascate di messaggi del Compito 2 (stanza che non somma: totale e fatti; giorno mancante in due periodi) — restano (R7)
- Compito 3: minor (deferred): manca il primo del mese che non è lunedì (1/12/2026) nella prova dello storico → Compito 4 (R7)
- Compito 3: minor (deferred): prova_indirizzi non prova la lista _FILE_PAGINA → Compito 4 (R7: /cruscotto-online/index.html fra i 404)
- Compito 3: minor (rifiutato): «Clinica Collina» non sarebbe fra i nomi inventati — invece c'è (gestionale/CLAUDE.md:51, come dice la revisione)
- Ruling R7: «un difetto, un messaggio» vale solo per «da dopo a» (R6.2); le altre cascate restano — perché: la prova del piano confronta Python e JavaScript solo sul verdetto, e i messaggi si leggono solo nel 500 e nel registro — se sbagliato: messaggi doppi nel registro, mai un numero sbagliato. Le due prove piccole (1/12/2026, index.html fra i 404) entrano nel Compito 4.
- Compito 4: minor (deferred): fetch senza tempo massimo, una lettura che non risponde blocca la pagina (due revisori) → Compito 5 (R8.1)
- Compito 4: minor (deferred): il primo disegno di Oggi aspetta lo storico → Compito 5 (R8.2)
- Compito 4: minor (deferred): «1 appuntamenti» → Compito 5 (R8.3)
- Compito 4: minor (deferred): nome di riserva «struttura n. N» / «strutture n. N», e doppione con un nome valido → Compito 5 (R8.4)
- Compito 4: minor (deferred): nessuna prova con da_confermare senza giorno → Compito 5 (R8.5)
- Compito 4: minor (deferred): aiuto BigInt e somma pubblica con lo stesso nome → Compito 5 (R8.6)
- Compito 4: minor (deferred): nomi con caratteri di direzione (U+202E) rovesciano la frase intorno → Compito 5 (R8.7: <bdi> nella pagina; i controlli restano come sono)
- Compito 4: minor (deferred): lo storico non letto all'apertura non si rilegge col giro dei 120 s → Compito 5 (R8.8)
- Compito 4: minor (deferred): la docstring della prova nel browser dice TZ=Europe/Rome, che su Windows non vale → Compito 5 (R8.10)
- Compito 4: minor (deferred): animata senza la nuova prova → Compito 6 (già nel piano)
- Ruling R8: le minori del Compito 4 diventano requisiti del Compito 5 (stessi tre file e la stessa prova); in più «oggi» in ora italiana con formatToParts invece del testo di en-CA (R8.9) — perché: il Compito 5 riscrive comunque carica/aggiorna e i riquadri, e la pagina andrà sui telefoni (Safari, non provato qui) — se sbagliato: righe in più nel Compito 5.
- Ruling R9a: approvato il giro 1 del Compito 5, che allarga la regola delle letture del piano (riga 292) e di R8.8 — perché: una pagina lasciata aperta di notte mostrerebbe i periodi sbagliati sotto «fino a ieri» — se sbagliato: una lettura dello storico in più al giorno, e una ogni 120 s finché non si può mostrare; si torna alla riga di prima.
- Compito 5: minor (deferred): la regola solo della pagina «stesse date in tutte le strutture» (non è in controlla_pacchetto, spegne tutte e quattro le schede, conta anche le strutture con errori, non è provata; con "da": {"toString": 0} si rompe e ferma il giro dei 120 s, anche in vistaPeriodo) → Compito 6 (R9.1-2: si toglie, la fascia prende le date dalla prima struttura; il giro dei 120 s chiama sempre aggiorna)
- Compito 5: minor (deferred): aria-busy resta vero finché non arriva anche lo storico → Compito 6 (R9.3)
- Compito 5: minor (deferred): euro() sbaglia l'ultimo centesimo sopra 2^46·100 centesimi → Compito 6 (R9.4)
- Compito 5: minor (deferred): un ?pubblico= scritto male dà la Direzione con gli incassi → Compito 6 (R9.5)
- Compito 5: minor (deferred): al Reparto un motivo può dire «incassi» → Compito 6 (R9.6)
- Compito 5: minor (deferred): reparto_senza_incassi guarda solo il testo del body → Compito 6 (R9.7)
- Compito 5: minor (deferred): non provato lo storico del Reparto servito alla Direzione → Compito 6 (R9.8)
- Compito 5: minor (risolto nel giro 1): uno storico con risposta 200 che non si può mostrare non si rileggeva
- Compito 5: minor (deferred, non si fa): sommaPeriodo ricontrolla le strutture già controllate — solo lavoro in più, con poche strutture
- Nota per il passo 2: con lo storico da GitHub, la regola «non di oggi» lo riscarica ogni 120 s dalla mezzanotte finché il programma non carica quello nuovo; servono l'avviso «storico non di oggi» e un ritmo più lento.
- Ruling R9: le minori del Compito 5 entrano nel Compito 6 come passo 0, prima della copia nell'animata — perché: sono nei file che il Compito 6 copia e prova tutti — se sbagliato: un commit in più nel Compito 6.
- Compito 6: minor (deferred): le prove di R9.5 non fissano la regola chiusa (manca un valore che non è né «direzione» né «reparto», e ?pubblico= vuoto) → correzione dopo la revisione finale
- Compito 6: minor (deferred): con il parametro doppio ?pubblico=direzione&pubblico=reparto conta il primo e si apre la Direzione, contro la frase del LEGGIMI → correzione dopo la revisione finale
- Compito 6: minor (deferred): in PASSAGGIO_DI_CONSEGNE mancano (a) per le immagini dal programma di prova le strutture vanno rinominate in una copia del database di prova; (b) nella matrice degli ambulatori il 25 e il 26/12 risultano «libera» e non «chiusa» (linea principale, da capire) → correzione dopo la revisione finale
- Revisione finale: revisione e attacco «With fixes», 0 Critical, 0 Important, nessun ruling contestato. Minori: F1 (la nota del passo 2 è solo nel registro), F2 (regola del pubblico, = righe 112-113), F3 (prove nel browser del cruscotto su «Prove su Windows», che è in UTC), F4 (LEGGIMI: incassi anche per giorno), A1 (il nome del parametro non è chiuso: ?publico=reparto, ?Pubblico=reparto, #pubblico=reparto danno la Direzione), A2 (8.0 e 1e0: Python no, la pagina sì; riga 45 ora provata)
- Revisione finale, minori rimandate: non servono, per tutti e due i revisori, i nomi con tab salvati da Configura, la guardia «numero ... if giorno else 0» senza prova, le due cascate di messaggi (R7) e sommaPeriodo; già fatta: Number.isSafeInteger; 1.0 e 1e2 → A2 (un commento shortcut); la nota sull'unione con lavoro-accessi è già in PASSAGGIO_DI_CONSEGNE; la nota del passo 2 → F1 (in PASSAGGIO_DI_CONSEGNE); le tre minori del Compito 6 → correzione unica (la b non è un difetto: «Chiusa nei giorni festivi» è spenta di base, modelli.py:140).
- Ruling R10: la correzione unica fa F1, F2 con A1 e le righe 112-113 (una sola regola: la Direzione solo con l'indirizzo nudo o proprio «?pubblico=direzione»), F3 (Windows di GitHub in ora italiana in prove.yml e una frase nei documenti), F4, A2 (solo un commento shortcut, niente codice), riga 114 (b scritta come spiegazione) — perché: sono tutte piccole e nei file del passo 1, e A1 chiude anche il parametro doppio — se sbagliato: la riga di prove.yml non è provata su Windows; se tzutil non va cade solo «Prove su Windows» e si toglie la riga.
- Ruling R11: CLAUDE.md (radice e gestionale/) lascia il comando del programma di prova senza TZ=Europe/Rome — perché: il lavoro ora si fa sul PC di Giovanni, che è in ora italiana, e il capitolo del cruscotto nel LEGGIMI lo dice; le istruzioni del progetto sono fuori da questo passo — se sbagliato: in una sessione Linux in UTC la prova nel browser del cruscotto può cadere nell'ora dopo la mezzanotte italiana; si aggiunge TZ=Europe/Rome alle due righe.
- Ruling R12: nel piano la riga 269 («da ?pubblico=reparto, altrimenti direzione») resta come storia del lavoro — perché: il piano dice cosa si è deciso allora; la regola di adesso è nel codice, nel suo commento e nel LEGGIMI — se sbagliato: chi legge il piano per il passo 2 trova la regola vecchia, ma il commento shortcut in cruscotto.js gli dice che cambia.
- Revisione finale: complete (correzione 952c6e9..024d27c, verifica pulita, 2 osservazioni fuori dalla correzione regolate con R11 e R12)
