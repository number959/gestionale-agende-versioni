# Cruscotto online: le tabelle della crescita — piano

> **Per chi esegue (agenti):** SOTTO-SKILL OBBLIGATORIA: superpowers:subagent-driven-development (consigliata) o
> superpowers:executing-plans, un compito alla volta. I passi usano le caselle (`- [ ]`).

**Obiettivo:** il cruscotto dice quanto crescono il gruppo, ogni struttura e ogni stanza, sul periodo prima e su un anno
fa, con l'aspetto che Giovanni ha scelto per il programma nuovo.

**Architettura:** `pacchetto_storico` aggiunge a ogni periodo i suoi due confronti e a ogni struttura i totali dei mesi,
letti con lo stesso `ambulatori.riepilogo_periodo`; schema e regole cambiano insieme in Python e in `cruscotto.js`, sugli
stessi esempi. Della pagina restano lettura, buste, controlli e giro delle letture; si riscrive la parte che disegna,
seguendo la pagina di prova.

**Tecnologie:** quelle del passo 2; niente di nuovo.

**Progetto:** `docs/superpowers/specs/2026-12-25-cruscotto-crescita-design.md`, con la pagina di prova accanto
(`2026-12-25-cruscotto-crescita/prova.html`, `pc.png`, `telefono.png`). Il suo aspetto è vincolante: colori, misure,
caratteri, icone e disposizione si copiano da lì.

## Vincoli di tutto il lavoro

- Worktree `/tmp/lc`, ramo `lavoro-cruscotto`. Si scrive in `gestionale/`; alla fine di ogni compito
  `python strumenti/allinea_animata.py --copia`, lanciato dentro `gestionale/`; i file propri (`LEGGIMI.md` e gli altri che
  lo script dice diversi) si adattano a mano.
- Italiano semplice in pagina, messaggi, commenti e documenti: chi usa il programma è la segreteria.
- Mai dati veri. Solo nomi inventati: strutture Centro Nord, Centro Sud, Poliambulatorio Mare, Clinica Collina,
  Diagnostica Lago; medici Fintini, Esempietti, Provolo; la paziente «Trappola Fittizia»; `organizzazione-finta`. Dal
  prototipo e da `seed.py`, che hanno nomi veri, non si copia niente.
- Nessuna chiamata al GitHub vero né ad altri siti. Chiavi, permesso, collegamenti, QR e buste mai nel registro, in un
  indirizzo (tranne il frammento `#` del collegamento), in un messaggio d'errore, nel repository o nelle prove; nelle prove
  solo i valori finti del passo 2.
- Pagina: mai `innerHTML`, `outerHTML`, `insertAdjacentHTML`, `document.write`, `eval`, `new Function`, attributi `on*` o
  `style` scritti con testo dei dati; nessuna risorsa esterna; solo `createElement` (`createElementNS` per le icone e le
  linee) e `textContent`. I nomi delle strutture dentro `<bdi>`.
- Nel Reparto mai un incasso: né numeri, né parole («incass», «€»), nemmeno nel codice della pagina che si vede.
- `formato` dei pacchetti resta 1. I conti sono quelli di oggi: la pagina non cambia che cosa vuol dire un numero.
- Il programma di prova (`TZ=Europe/Rome python strumenti/demo.py --porta 5811`, 5812 per l'animata) non manda niente. Mai
  le porte 5000–5002, 5050, 5080, 5085; si spengono solo i programmi avviati da sé.
- Ogni compito fa girare `python strumenti/tutte_le_prove.py` nelle due cartelle, una dopo l'altra; dal Compito 2 con
  `--browser http://127.0.0.1:5811` (5812).
- Commit in italiano, per percorso (`git add -- <percorsi> && git commit -F <messaggio fuori dal repository> --
  <percorsi>`), con le due righe finali di attribuzione dei commit precedenti del ramo. Niente fusioni nel ramo principale,
  versioni, pubblicazioni.

## Punti da guardare in revisione

1. Un appuntamento con l'anno sbagliato, o qualche prova prima dell'inizio vero: i mesi non devono partire da lì, con righe di
   zeri e una crescita falsa il mese dopo (Compito 1, `prova_inizio` e `prova_mesi_da_quando`).
2. Una struttura aperta da poco insieme a due vecchie: «Tutte insieme» dice «—» e perché, non una crescita falsa (Compito 2,
   `gruppo_senza_confronto`).
3. Un mese tutto chiuso, come agosto: niente «−100%» rosso, niente «NaN» o «Infinity» nel mese dopo (Compito 4,
   `mese_chiuso`), e nella linea un buco, non una discesa a zero (Compito 3, `linea_buchi`).
4. Un nome di struttura di 80 caratteri senza spazi, otto strutture: niente esce di lato, a 360 come a 1280 px (Compito 2,
   `nomi_lunghi`).
5. Chi preme un numero dopo l'altro senza aspettare: le linee e i numeri finiscono su quelli dell'ultima scelta (Compito 3,
   `movimento_arriva`).
6. Lunedì 1° del mese: non ci sono né la settimana né il mese; la pagina si apre su Mese scorso e le due voci dicono perché
   sono vuote (Compito 2, `primo_di_lunedi`).

---

### Compito 1: i numeri della crescita nello storico

**File:**
- Modifica: `gestionale/cruscotto_online.py`; `gestionale/cruscotto_invio.py` (`_pacchetto`, `_buste`);
  `gestionale/static/cruscotto_online/cruscotto.js` (solo lo schema e le regole dello storico, e `nomeDi`);
  `gestionale/strumenti/genera_cruscotto_vettori.py` e `cruscotto_vettori.json`, rifatto dal generatore
- Prova: `gestionale/prove_cruscotto_online.py`, `gestionale/prove_cruscotto_invio.py`,
  `gestionale/prove_cruscotto_online_browser.py` (solo i pacchetti inventati, che prendono le chiavi nuove)

**Interfacce:**
- Usa: `periodi(oggi)`, `stati_da`, `occupazione_da`, `nomi_stanze`, `ambulatori.riepilogo_periodo(s, st, da, a, adesso,
  parte)`, `cassa.incassi(s, da, a, struttura_id)`.
- Produce: `MESI = 26`, `SETTIMANE = 13`; `mesi_prima(g, n)` → `date`; `confronti(oggi)` → `{periodo: {'prima': (da, a), 'anno': (da, a)}}`;
  `per_reparto(p)` → il pacchetto senza incassi; nello storico le chiavi del progetto, sezione «I dati».

Le regole:
- `mesi_prima(g, n)`: lo stesso giorno n mesi prima, o l'ultimo del mese se quel giorno non c'è (`calendar.monthrange`).
- `confronti(oggi)`, per i periodi di `periodi(oggi)` e basta: `settimana` e `settimana_scorsa` 7 e 364 giorni prima;
  `mese` con `mesi_prima` di `da` e di `a`, 1 e 12; `mese_scorso` il mese intero prima e lo stesso mese intero un anno prima.
- Ogni numero di un periodo, di un confronto e di un mese viene da `riepilogo_periodo` con proprio quelle date: mai sommando
  i giorni di una lettura più lunga, che conta in un altro modo i turni di una stanza spenta. Le stesse date si leggono una
  volta sola per struttura (`functools.lru_cache` su una funzione locale). I `giorni` sono quelli delle letture di
  `mese_scorso` e `mese`. `interventi` (`parte='sala'`) solo per periodi e confronti.
- I pagamenti di una struttura si leggono una volta, per tutta la storia: da lì gli incassi dei giorni, i modi di pagamento
  dei periodi e `incassato`.
- La storia sono i 25 mesi chiusi prima di quello in corso e quello in corso, se ha già un giorno. Si legge anche il mese
  prima del primo, solo per sapere se la struttura lavorava già: non si manda.
- Un giorno è aperto se la sua riga ha `aperto` e `chiusa is None`. Quando un periodo si può confrontare lo dicono queste
  due, con le date in testo AAAA-MM-GG (per gli incassi le stesse, con i giorni dei pagamenti e gli stessi giorni aperti):

```python
def _da_quando(quanti):
    """Il giorno in cui la struttura ha cominciato, da quanti appuntamenti ha ogni suo giorno ({AAAA-MM-GG: numero});
    None se i giorni sono meno di due. Quelli di prova, prima dell'inizio vero, non contano: finiscono con l'ultimo, fra
    i primi 24 giorni, per cui vale almeno una di queste:
    - nessun giorno fin li' supera un terzo della media dei 12 dopo. Vale anche per chi comincia piano, con le agende di
      una stanza alla volta: non e' crescita;
    - subito dopo c'e' un vuoto lungo almeno il doppio di ognuno dei sei che lo seguono. Dal settimo giorno serve anche
      che nessuno fin li' arrivi a quella media, se no il vuoto e' una chiusura."""
    # shortcut: nelle prime settimane, con pochi giorni dopo, anche un fine settimana o una chiusura sembrano la fine
    # delle prove, e l'inizio esce piu' avanti di quello vero. Piu' di sei giorni di prova, se anche uno solo ha tanti
    # appuntamenti quanti quelli veri (o piu' di un terzo, senza un vuoto lungo), non si distinguono dal lavoro, e
    # l'inizio esce piu' indietro. Se da' fastidio, farlo scrivere nei dati della struttura
    giorni, inizio, piu = sorted(quanti), 0, 0
    vuoti = [_giorni_fra(x, y) for x, y in zip(giorni, giorni[1:])]
    for n, vuoto in enumerate(vuoti[:24]):
        piu = max(piu, quanti[giorni[n]])
        dopo = [quanti[g] for g in giorni[n + 1:n + 13]]
        media = sum(dopo) / len(dopo)
        lungo = vuoti[n + 1:] and vuoto >= 2 * max(vuoti[n + 1:n + 7])
        if 3 * piu <= media or lungo and (n < 6 or piu < media):
            inizio = n + 1
    return giorni[inizio] if vuoti else None


def _coperto(aperti, inizio):
    """Vero se la struttura lavorava gia' per tutto un periodo: ha giorni aperti (qui, in ordine) e aveva cominciato al
    piu' tardi il primo. Da quando ha cominciato, lavora: una settimana senza appuntamenti non e' un altro inizio."""
    return bool(aperti) and inizio is not None and inizio <= aperti[0]
```

- `prima` e `anno` ci sono solo se `_coperto`. In `mesi` c'è ogni mese da quello di `_da_quando` in poi, anche vuoto; `da` è
  il primo del mese se `_coperto` o se il mese non ha giorni aperti, se no il giorno in cui la struttura ha cominciato, e i
  numeri sono quelli da lì. Senza `_da_quando`: `mesi` vuoto e nessun confronto. `incassato` manca dove i pagamenti non coprono.
- `settimane`: le ultime 13, dal lunedì alla domenica, compresa quella in corso (fino a ieri) se ha già un giorno; le stesse
  chiavi e le stesse letture dei mesi. C'è ogni settimana in cui la struttura aveva già cominciato il primo giorno aperto (o il
  lunedì, se è tutta chiusa): mai una a metà. Senza `_da_quando`: vuoto. `incassato` manca dove i pagamenti non coprono.
- `per_reparto(p)`: una copia con `pubblico` «reparto» e senza `incassi`, `incassi_metodo` e `incassato`, da nessuna parte.
  `pacchetto_storico(…, 'reparto')` la usa. `_buste` fa lo storico una volta sola: la Direzione con `_pacchetto`, il
  Reparto da quello con `per_reparto`, controllato allo stesso modo (stesse righe nel registro, stesso
  `_Fermo(CONTROLLI)`).
- Schema, in Python e in `cruscotto.js`: `mesi`, `settimane` e `giorni_aperti` obbligatori; possono mancare `settimana`, `mese`, `prima`,
  `anno`, `incassato`; `incassato` solo nella Direzione. Nei messaggi un elemento di `mesi` e di `settimane` si chiama con la sua data `da`
  (`_nome` e `nomeDi`: `nome`, se no `data`, se no `da`).
- Regole dei numeri nuove, uguali nei due controlli, ognuna con il suo messaggio nello stile di quelli che ci sono:
  - `giorni_aperti` non più dei giorni da `da` ad `a` (periodi, confronti, mesi, settimane);
  - confronti: `da` non dopo `a`; `a` prima di `da` del periodo; poi le stesse regole dei periodi su stati, mezze giornate,
    minuti, nomi delle stanze, somma delle stanze e interventi. Non quella dei giorni: lo storico non li ha;
  - mesi: al massimo 26; `da` e `a` nello stesso mese, `da` non dopo `a`; `a` è l'ultimo del mese o, solo nell'ultimo
    dell'elenco, il giorno prima di «creato»; ognuno è il mese dopo quello prima; cinque stati e minuti come sopra;
  - settimane: al massimo 13; `da` è un lunedì; `a` è la sua domenica o, solo nell'ultima dell'elenco, il giorno prima di
    «creato» se cade prima; ognuna comincia 7 giorni dopo quella prima; cinque stati e minuti come sopra.

- [ ] **Passo 1: le prove che falliscono.** In `prove_cruscotto_online.py`:
  - `prova_mesi_prima`: il 31/3/2027 un mese prima è il 28/2/2027; il 29/2/2028 dodici mesi prima il 28/2/2027; il 15/1/2027
    un mese prima il 15/12/2026; il 1/12/2026 venticinque mesi prima il 1/11/2024.
  - `prova_confronti`: venerdì 11/12/2026 → settimana (7–10/12): prima 30/11–3/12, anno 8–11/12/2025; settimana scorsa: prima
    23–29/11, anno 1–7/12/2025; mese (1–10/12): prima 1–10/11, anno 1–10/12/2025; mese scorso: prima 1–31/10/2026, anno
    1–30/11/2025. Il 31/3/2027: mese prima 1–28/2/2027. Il 1/3/2028: niente `mese`; mese scorso (1–29/2/2028) anno
    1–28/2/2027.
  - `prova_crescita_come_il_riepilogo`: `mondo()` con in più due visite alla settimana, alcune pagate, dal 1/10/2024: ogni
    confronto e ogni mese ha gli stessi numeri di `riepilogo_periodo` e di `cassa.incassi` richiamati dalla prova con le sue
    date; ci sono tutti gli `anno` e i `prima`; i mesi sono 26, il primo comincia il 1/11/2024, l'ultimo va dal 1 al 10/12.
  - `prova_mesi_da_quando`: con `mondo()` com'è i mesi sono due, il primo dal 6/11 al 30/11/2026 e il secondo dal 1/12 al
    10/12; ci sono `prima` in settimana e settimana scorsa e basta, e nessun `anno`, nessun `incassato`. Con in più una
    visita sola il 10/3/2026 non cambia niente. Se due visite alla settimana cominciano il 12/11/2024 il primo mese comincia
    il 12/11/2024, non il primo del mese.
  - `prova_settimane`: venerdì 11/12/2026, con le due visite alla settimana dal 1/10/2024: sono 13, dal lunedì 14/9 al giovedì
    10/12 (l'ultima 7–10/12), tutte uguali a `riepilogo_periodo` con le stesse date, e quella del 30/11–6/12 uguale a
    `settimana_scorsa`; lunedì 14/12 l'ultima è 7–13/12. Con `mondo()` com'è (prima visita venerdì 6/11/2026): la prima
    settimana comincia il 9/11, e ogni settimana ha `da` di lunedì. Una settimana tutta chiusa resta, con 0 giorni aperti.
  - `prova_confronto_chiuso`: una chiusura su tutti i giorni di un confronto lo toglie; un mese tutto chiuso resta
    nell'elenco con 0 giorni aperti.
  - `prova_incassato`: pagamenti cominciati a metà novembre: `incassato` c'è in dicembre e manca in novembre e prima.
  - `prova_struttura_vuota` e `prova_reparto_senza_incassi`: `mesi` vuoto; nel testo del Reparto «incass» non c'è.
  - gli esempi nuovi nel generatore: buoni, la Direzione con `prima`, `anno`, tre mesi, il primo a metà, e tre settimane, e la
    stessa per il Reparto; cattivi, uno per ogni regola qui sopra e per ogni chiave che manca o non è permessa (`incassato` nel Reparto, in
    un confronto, in un mese e in una settimana; una chiave `dopo`). `prova_vettori_python` e, nel browser, `vettori_js` danno lo stesso
    verdetto.

  In `prove_cruscotto_invio.py`, `prova_storico_una_volta`: in un giro con lo storico `pacchetto_storico` si chiama una volta
  sola, le due buste si aprono e in quella del Reparto «incass» non c'è.
- [ ] **Passo 2:** `python prove_cruscotto_online.py` e `python prove_cruscotto_invio.py`: le prove nuove falliscono per le
  chiavi e le funzioni che mancano.
- [ ] **Passo 3:** il codice Python, poi lo schema e le regole in `cruscotto.js`; il generatore rifà il file degli esempi.
- [ ] **Passo 4:** la copia nell'animata; tutte le prove nelle due cartelle, `prove_cruscotto_online_browser.py` compresa.
- [ ] **Passo 5:** commit («Cruscotto online: nello storico i confronti e i totali dei mesi»).

### Compito 2: la pagina nell'aspetto scelto: cornice, Oggi, la crescita di ogni struttura

**File:**
- Modifica: `gestionale/static/cruscotto_online/index.html`, `cruscotto.css` (rifatto), `cruscotto.js` (dal disegno in giù)
- Prova: `gestionale/prove_cruscotto_online_browser.py`, `gestionale/prove_cruscotto_online.py` (il contrasto)

**Interfacce:**
- Usa: lo storico del Compito 1; `carica`, `controlla`, `erroriStruttura`, `pacchettoDaMostrare`, `leggiChiave`,
  `paginaIntera`, `aggiorna` e il giro dei 2 minuti, che restano come sono.
- Produce, per i compiti dopo: `numeriDi(blocco)`, che da un periodo, un confronto o un mese fa `{da, a, giorni_aperti,
  visite, non_presentati, disdetti, da_segnare, non_presentati_perc, occupazione_perc, mezze, mezze_senza_medico,
  interventi, incasso, pagamenti}`, `null` quello che non c'è; `insieme(blocchi)`, il blocco somma; `crescita(ora, prima,
  chiave)`, `null` o gli stessi campi della pagina di prova; la vista scelta in `stato.scheda` e la struttura in
  `stato.filtro`, com'è oggi.

Le regole, oltre al progetto e alla pagina di prova:
- **La pagina di prova è quella approvata** (Giovanni, 25/12: «Mi piace ok»). Disegno, parole, classi e stili si portano da
  `prova.html`, non si riscrivono: le icone, `crescita`, `pillola`, `parole`, `giorniDiversi`, `scheda`, `tabella`, `frase`,
  `tabellaCrescita`, `cheCiSta`, `voce`, `vistaOggi`. Cambiano i dati da cui leggono, che sono quelli dei pacchetti
  (`numeriDi`, `insieme`), e la cornice, che si costruisce una volta. Dove questo foglio dice altro, vale questo foglio.
- **Cornice.** Sotto il nome «del gruppo · Direzione» (o Reparto). Il menu si costruisce una volta: un clic cambia
  `aria-current` e rifà la vista, il fuoco resta sulla voce; si rifà il gruppo Strutture solo se cambiano i nomi. Il nome
  di una struttura nella tabella porta a quella struttura e mette il fuoco sul titolo (`h1` con `tabindex="-1"`). Con una
  struttura sola non c'è il gruppo Strutture, né la riga «Tutte insieme», e sul telefono il suo nome sta al posto della
  scelta.
- **Aspetto.** `data-aspetto` «chiaro» o «scuro» su `<html>`, messo subito dallo script nella testa; si salva in
  `cruscotto-aspetto` solo quando si sceglie; senza scelta segue `prefers-color-scheme`, anche se cambia a pagina aperta.
  Ogni uso di `localStorage` in `try`/`catch`.
- **Apertura.** Su Mese; se lo storico non ha il mese, su Mese scorso. Una scelta fatta non la cambia una lettura nuova.
- **In alto a destra:** in Oggi «dati delle 10:31»; nei periodi «dati fino a ieri» o, se lo storico non è di oggi, «dati
  fino al 16/12» (il giorno prima di `creato`).
- **Messaggi.** I testi di oggi, tutti, in una scheda; gli errori con il rosso della veste (`#FCE9E7`, `#8A1C16`; scuro
  `#322523`, `#E8A8A5`). Una struttura con errori resta fuori dalle somme: sopra la striscia la nota rossa con il suo nome,
  «dati non validi: non li mostro» e, solo per la Direzione, i motivi; nella tabella la sua riga dice «dati non validi».
- **Numeri.** Percentuali con `percentuale` di oggi (un decimale); i punti sono la differenza fra le due percentuali come si
  leggono. La crescita è `Math.round((ora / prima - 1) * 1000) / 10`, per gli incassi sui centesimi; da 1000% in su «12
  volte» (`Math.round(ora / prima)`). Euro interi in striscia e tabelle, con il punto delle migliaia anche a 4 cifre; una
  somma troppo grande per essere esatta resta «—», com'è oggi. Niente crescita quando `giorni_aperti` è 0 da una parte.
- **Quello che manca non è zero.** Quello che non si può calcolare (occupazione senza turni, non presentati senza nessuno
  atteso, incassi di prima dei pagamenti) è `null` in `numeriDi` e «—» nella pagina: mai «0», «0,0%», «0 €» o «NaN». Non ha
  crescita né barra, e la frase non ne parla.
- **Colore.** Come `crescita()` della pagina di prova: grigio sotto il 2% (o 1 punto) guardando la media per giorno aperto, o
  se media e numero vanno in versi opposti; se no verde o rosso secondo il verso buono della misura.
- **Gruppo.** Le somme dei numeri, le percentuali dalle somme. `// shortcut: i giorni aperti del gruppo sono quelli della
  struttura che ne ha di più, servono solo per il colore e la frase; se le strutture chiudono in giorni diversi, vanno
  mandati dal programma.` Un confronto c'è solo se ce l'hanno tutte le strutture mostrate. Se manca a qualcuna ma non a
  tutte, sotto la frase: «Su un anno fa manca Clinica Collina, che ha numeri dal 12 marzo 2026.» Una struttura con 0 giorni
  aperti nel periodo, mentre altre erano aperte, vale come se mancasse: «—», e al posto di quelle righe «Centro Nord in questo
  periodo non ha aperto: tutte insieme non si confrontano.»
- **Frase.** «178 visite e 17.350 € in più di un anno fa.» (Reparto, o senza gli incassi del confronto: solo le visite; con
  differenza 0 «Le stesse visite di un anno fa.»), poi chi cresce, chi cala, chi resta quasi uguale (chi cambia dal 2% in su
  solo perché cambiano i giorni aperti: «con meno giorni aperti cala Centro Nord»), poi il confronto con il
  periodo prima, con i giorni aperti in più o in meno. Senza un anno fa si parte dal periodo prima; senza nessuno dei due
  niente frase.
- **Da segnare.** Sotto la frase, nota sabbia (`#F3EEDF`, `#7A5412`; scuro `#3B3729`, `#EAD3AC`) quando `da_segnare` è almeno
  il 2% di fatti più da segnare: nel periodo «12 appuntamenti passati sono ancora da segnare: qualche visita manca nel
  conto.»; in un confronto mostrato «140 appuntamenti di novembre non sono mai stati segnati: la crescita può sembrare più
  alta.» Una nota per ogni confronto che lo passa. Se il totale non lo passa ma una struttura sì: «Clinica Collina: 58
  appuntamenti di novembre non sono mai stati segnati, la sua crescita può sembrare più alta.»
- **Tabella della crescita** com'è nella prova; una colonna di confronto c'è se almeno una struttura ce l'ha. Reparto:
  visite, non presentati, stanze occupate. La versione stretta, una scheda per struttura, si usa quando la larga non ci sta,
  misurandola (`cheCiSta`).
- **In fondo**, nei quattro periodi, la riga della prova che spiega colori e punti; poi «Come si contano».
- **Chi ascolta e chi stampa.** Dopo una scelta una riga nascosta con `role="status"` dice il titolo e la frase nuova. Su
  carta la cornice non c'è, e una riga di tabella non si spezza fra due fogli.
- **Oggi.** Sotto il titolo la frase della prova: «157 appuntamenti, 33 già fatti. Venerdì scorso erano 163.» (la seconda
  parte solo con il confronto). Striscia: appuntamenti (con la crescita sullo stesso giorno della settimana prima), fatti, da fare, da segnare,
  non presentati o disdetti. Tabella «Struttura per struttura»: oggi, su venerdì scorso, venerdì scorso, fatti, da fare, da
  segnare, non presentati, disdetti; sul telefono solo oggi, crescita, fatti e da fare. Tabella «I prossimi giorni»: da
  confermare e di che giorno, mezze giornate senza medico «5 su 24» (il totale dei da confermare solo se il giorno è lo
  stesso per tutte). Il confronto è `appuntamenti.totale` del giorno di 7 giorni prima nei `giorni` dello storico; finché lo
  storico non c'è, o quel giorno manca, «—», e quando arriva Oggi si ridisegna. Una struttura senza dati di oggi ha la riga
  «nessun dato di oggi» ed è fuori dalle somme. Con 0 appuntamenti oggi niente crescita. Se una struttura ha 0 appuntamenti in
  uno solo dei due giorni e altre no, tutte insieme non si confrontano, e una riga dice quale.
- Dal codice e dagli stili di prima esce tutto quello che non serve più, anche `sommaPeriodo` e i quattro stili. Quello che
  la pagina di oggi mostra e qui non c'è ancora (mesi, giorni, stanze, altri numeri, modi di pagamento) arriva con il
  Compito 4; `comeSiContano` resta. La linea, le linee piccole e il movimento della pagina di prova arrivano con il Compito
  3: qui la striscia ha i quattro numeri, fermi.

- [ ] **Passo 1: le prove che falliscono.** Le prove di oggi restano, con i nomi e i punti nuovi della pagina: ogni
  controllo tolto va scritto nel resoconto con il motivo. In più, con pacchetti inventati e l'orologio di `pg.clock`:
  - `crescita_come_i_dati`: nei quattro periodi, per il gruppo e per ogni struttura, ogni numero e ogni crescita di striscia e
    tabella è quello che la prova calcola da sé dal pacchetto, in Python con `Decimal`; lo stesso con i dati del programma di
    prova;
  - `toni`: visite 100 → 101 grigio; 100 → 110 con 20 e 20 giorni aperti verde; 2.895 contro 3.131 con 25 e 27 giorni grigio;
    non presentati 6,0% → 4,5% verde con «−1,5 punti»; disdetti 40 → 50 rosso; 1 → 12 «12 volte»; 0 → 5 «—»;
  - `gruppo_senza_confronto`: tre strutture, una senza `anno`: le due hanno la crescita, «Tutte insieme» e la striscia no, e la
    riga dice quale manca e da quando;
  - `da_segnare`: le due note con i loro numeri; sotto il 2% nessuna;
  - `primo_di_lunedi`: lunedì 1/3/2027 → si apre su Mese scorso; Settimana e Mese dicono «… è appena cominciat…»;
  - `apertura`: si apre su Mese; scelta Settimana, una lettura nuova non la cambia;
  - `oggi_contro_la_settimana_prima`: con lo storico, senza, e con lo storico che arriva dopo;
  - `una_struttura`, `nomi_lunghi` (80 caratteri senza spazi, otto strutture), `struttura_non_valida`;
  - `numero_che_manca`: una struttura senza turni, un periodo con giorni aperti e nessuna visita, pagamenti cominciati dopo
    il confronto: «—» nella striscia e nella tabella, la frase parla solo delle visite, e nel testo della pagina non ci sono
    «NaN», «null», «undefined» o «Infinity»;
  - `larghezze`: 360, 390, 768, 1024, 1200, 1280, 1366, 1440 e 1920 px, nelle cinque viste, Direzione e Reparto: la pagina
    non scorre di lato e nessuna tabella è tagliata (`scrollWidth` non più di `clientWidth`). Sotto gli 820 px con
    `is_mobile=True, has_touch=True`: un telefono vero non dà un posto alla barra di scorrimento;
  - `ascolto_e_stampa`: dopo una scelta la riga nascosta dice titolo e frase; con `emulate_media(media='print')` la cornice
    non si vede;
  - `aspetto`: segue il dispositivo, si sceglie, resta dopo aver ricaricato, funziona senza `localStorage`;
  - `tastiera`: dopo un clic nel menu il fuoco è ancora lì; dal nome nella tabella va sul titolo;
  - in `prove_cruscotto_online.py`, `prova_contrasto`: dai colori scritti in `cruscotto.css`, ogni testo contro ogni fondo su
    cui sta, almeno 4,5, chiaro e scuro.
- [ ] **Passo 2:** le prove nuove falliscono.
- [ ] **Passo 3:** `index.html` (la CSP, il `referrer` e il testo «troppo vecchio» restano), `cruscotto.css`,
  `cruscotto.js`.
- [ ] **Passo 4:** foto della pagina a 1440, 1280, 768 e 390 px, chiara e scura, Oggi e Mese, guardate accanto a `pc.png` e
  `telefono.png`: quello che non torna si corregge.
- [ ] **Passo 5:** copia nell'animata; tutte le prove nelle due cartelle, con il browser.
- [ ] **Passo 6:** commit («Cruscotto online: la pagina nell'aspetto scelto, con la crescita di ogni struttura»).

### Compito 3: la linea della crescita e il movimento

**File:**
- Modifica: `gestionale/static/cruscotto_online/cruscotto.js`, `cruscotto.css`
- Prova: `gestionale/prove_cruscotto_online_browser.py`

**Interfacce:**
- Usa: `numeriDi`, `insieme`, `crescita`, `stato`, la striscia e la tabella del Compito 2; `mesi`, `settimane` e
  `periodi.mese` dello storico.
- Produce: `stato.misura` («visite», «incasso», «non_presentati_perc», «occupazione_perc»); `muovi(posto, ms, passo,
  attesa)`, il solo modo di muovere qualcosa dal codice; `filo(blocchi)`, la linea piccola.

Le regole, oltre alle sezioni «La linea della crescita» e «Il movimento» del progetto. Il codice si porta dalla pagina di
prova (`muovi`, `cheScorre`, `LINEE`, `punti`, `intero`, `stesse`, `confrontabili`, `altezze`, `gradini`, `curva`, `pezzi`,
`traccia`, `frammezzo`, `inLinea`, `chiave`, `verso`, `filo`, `dettoFilo`, `andamento`, `cambiaMisura`, `posaLuce`), non si
riscrive:
- **Punti.** Gli ultimi 13 mesi fino a quello del periodo scelto; in Settimana e Settimana scorsa, e in tutte le viste quando
  il gruppo ha meno di 6 mesi, le settimane fino a quella del periodo. Per il gruppo un punto è la somma delle strutture che
  ce l'hanno; se è anche un periodo (il mese in corso, quello scorso, la settimana scorsa) ha i numeri della striscia. Una
  struttura da sola si conta da quando ha cominciato. Il titolo del cartello ha i giorni del suo numero: «14–17 dicembre
  2026», «Novembre 2026, dal 16». L'anno prima di un mese chiuso c'è solo se i due mesi sono interi e, per il gruppo, con le
  stesse strutture aperte; quello del mese in corso è `periodi.mese.anno`.
- **Valori.** Visite e incassi divisi per i giorni aperti; le percentuali come sono. Un punto con 0 giorni aperti non ha
  valore: la linea si interrompe e riprende, un punto da solo fra due buchi si vede come un pallino, il cartello dice «nessun
  giorno aperto» e, se è l'ultimo, al posto del numero c'è «chiuso». Senza nemmeno un punto la linea non c'è: «Per questo
  periodo non ci sono ancora numeri.» o, se la striscia ne ha (si è cominciato a metà settimana), «La linea comincia con la
  prima settimana intera.» Un numero che manca con dei giorni aperti è un buco anche lui: «nessun numero» e «—». Gli incassi
  del gruppo sono di chi segna i pagamenti, come nella striscia.
- **La striscia** diventa di bottoni con `aria-pressed`. Reparto: tre, e «incasso» non è una misura.
- **Il cartello** e i valori per chi ascolta (`role="slider"`, `aria-valuetext`) dicono le stesse cose.
- **Un movimento per posto:** quello nuovo ferma quello di prima e parte da quello che si vede. Senza movimento
  (`prefers-reduced-motion`, scheda nascosta, pagina che si ridisegna da sola: finestra, telefono girato, stampa, aspetto) si
  scrive subito l'ultimo valore. La «prima apertura» è il primo disegno con i numeri, non quello dei messaggi di attesa.
- **Il cartello misura se stesso** per stare in basso: prima di misurarlo, i due numeri in fondo devono avere già il loro posto,
  se no scivolano dall'angolo (`.fine` non ha transizioni).
- La vista rifatta con gli stessi numeri non si muove, e un cartello aperto resta aperto. In Oggi nemmeno i numeri nuovi fanno
  ricrescere le barre; una voce o una struttura già scelta, premuta di nuovo, non ridisegna.

- [ ] **Passo 1: le prove che falliscono.** Con pacchetti inventati e l'orologio di `pg.clock`:
  - `linea_come_i_dati`: nei quattro periodi, per il gruppo e per ogni struttura, nelle quattro misure, ogni punto (letto dal
    cartello con le frecce) ha i valori che la prova calcola da sé in Python; lo stesso per i due numeri in fondo;
  - `linea_settimane`: un gruppo con due mesi ha la linea per settimane anche in Mese, senza «un anno prima»;
  - `linea_buchi`: agosto con 0 giorni aperti, una struttura cominciata a marzo, un anno prima a zero, un mese solo: niente
    «NaN» né «Infinity» in nessun attributo, il buco c'è, il colore non dice una crescita che non esiste;
  - `linea_reparto`: tre bottoni, e «€» o «incass» da nessuna parte;
  - `movimento_arriva`: 40 cambi di misura, struttura e periodo ogni 15, 70 e 240 ms, anche appena aperta: alla fine la vista è
    uguale a quella di una pagina aperta lì;
  - `movimento_fermo`: con `reduced_motion='reduce'` i numeri giusti ci sono al primo disegno e niente si muove; una lettura
    nuova con gli stessi dati non cambia né muove niente; nemmeno la finestra che cambia durante l'apertura, l'aspetto e la
    stampa; scelta una struttura, le frecce delle tabelle restano ferme;
  - `linea_colori`: da visite a non presentati il verde e il rosso si scambiano a sei decimi della strada, non prima; da Mese a
    Mese scorso la linea nuova è subito al suo posto;
  - `due_percentuali`: in Mese scorso, con giorni aperti diversi, il cartello dice «a parità di giorni» e le tabelle no;
  - `cartello`: a ogni punto, a 360, 390, 768, 1280 e 1920 px, sta dentro la scheda, e sul telefono non copre la linea; col dito
    resta finché non si tocca altrove; col mouse fuori torna l'ultimo punto;
  - `linea_tastiera`: frecce, Inizio, Fine, Esc;
  - `larghezze` e `prova_contrasto` del Compito 2 con la linea: le due linee almeno 3:1 sulla scheda e sui due colori.
- [ ] **Passo 2:** falliscono.
- [ ] **Passo 3:** il codice.
- [ ] **Passo 4:** foto come nel Compito 2, più quattro fotogrammi della prima apertura e tre di un cambio di misura.
- [ ] **Passo 5:** copia nell'animata; tutte le prove nelle due cartelle, con il browser.
- [ ] **Passo 6:** commit («Cruscotto online: la linea della crescita e il movimento»).

### Compito 4: mese per mese, giorno per giorno, le stanze e gli altri numeri

**File:**
- Modifica: `gestionale/static/cruscotto_online/cruscotto.js`, `cruscotto.css`
- Prova: `gestionale/prove_cruscotto_online_browser.py`

**Interfacce:**
- Usa: `numeriDi`, `insieme`, `crescita`, `stato` e i pezzi (scheda, tabella, pastiglia della crescita) del Compito 2.

Le regole, oltre al progetto e alla pagina di prova:
- Anche qui il codice e gli stili si portano da `prova.html` (`parteMesi`, `parteGiorni`, `parteAltro`, `conBarra`,
  `parteStanze`); «Quello che manca non è zero» del Compito 2 vale in ogni tabella.
- **Mese per mese.** La tabella degli ultimi 13 mesi. Un mese è intero se `da` è il primo e `a` è l'ultimo del mese. Un
  mese chiuso si confronta con quello prima e con lo stesso di un anno prima, tutti interi; quello in corso con `prima` e
  `anno` di `periodi.mese`. Per il gruppo un mese è la somma delle strutture che ce l'hanno, e si confronta solo se nei due
  mesi sono aperte le stesse, tutte intere. Un mese con 0 giorni aperti dice «chiuso» al posto dei giorni. La colonna «su un anno
  fa» c'è se almeno una riga la riempie. Reparto: al posto di Incassi, Stanze occupate. Sotto, la nota della prova sul mese
  in corso e su quello cominciato a metà. Senza mesi la scheda non c'è.
- **Giorno per giorno**, anche in Oggi com'è nella prova. Le ultime 7 settimane; la domenica ha la sua colonna solo se in una di quelle ci sono visite. Da
  aprire (`details`, «I numeri di ogni giorno»): per ogni giorno del periodo scelto visite e non presentati e, per la
  Direzione, pagamenti e incassato con i centesimi.
- **Altri numeri** com'è nella prova.
- **Come hanno pagato**, solo Direzione: per ogni modo con almeno un pagamento quanti pagamenti, quanto (con i centesimi) e la
  parte del totale con la sua barra; totale in fondo; senza pagamenti «nessun pagamento nel periodo».
- **Le stanze**, nei quattro periodi: quelle del periodo, in ordine di numero, con visite, stanze occupate e mezze giornate
  senza medico; una che nel confronto non c'era ha «—». Per il gruppo a blocchi, una struttura dopo l'altra: mai sommate.
- **Come si contano**: le voci di oggi, più crescita, punti, giorni aperti e «quando non c'è un confronto»; via quelle di
  numeri che la pagina non mostra più.

- [ ] **Passo 1: le prove che falliscono:** `mesi_come_i_dati`, `giorni_come_i_dati`, `pagati_come_i_dati` e
  `stanze_come_i_dati`, con i numeri ricalcolati dalla prova come nel Compito 2, su pacchetti inventati e sui dati del
  programma di prova; `mese_a_meta` (ottobre dal 12: né lui né novembre hanno il confronto, e la nota lo dice);
  `mese_chiuso` (agosto con 0 giorni aperti: «chiuso», «—» in agosto e in settembre, niente «NaN»);
  `struttura_nuova_nei_mesi` (una comincia a marzo: per il gruppo «—» solo in marzo e nei mesi il cui confronto è prima di
  marzo); `domenica`; `stanza_nuova`; `reparto_senza_incassi` su tutta la pagina, `details` aperti compresi; `larghezze` del
  Compito 2 con la pagina intera.
- [ ] **Passo 2:** falliscono.
- [ ] **Passo 3:** il codice.
- [ ] **Passo 4:** foto come nel Compito 2, della pagina intera.
- [ ] **Passo 5:** copia nell'animata; tutte le prove nelle due cartelle, con il browser.
- [ ] **Passo 6:** commit («Cruscotto online: mese per mese, giorno per giorno, le stanze»).

### Dopo le revisioni dei Compiti 3 e 4 (26 dicembre): le regole che cambiano

Decise da chi coordina sui rilievi dei revisori, per l'albero unito. Dove dicono altro, valgono queste.

1. **I giorni.** Un giorno prima dell'inizio resta se ha qualcosa, un appuntamento o un pagamento; uno vuoto conta solo da
   quando la struttura ha cominciato. I giorni sommano sempre alla striscia.
2. **Gli incassi di un giorno** si sanno dalla prima settimana che ha `incassato` o, nei sette giorni prima, dal primo
   pagamento; più indietro solo nei giorni che ne hanno uno. Se no «—».
3. **Su carta** la pagina si ridisegna una volta prima della stampa e una dopo, e in mezzo nessun altro la ridisegna.
4. **Il calendario** non ha la settimana cominciata prima del primo giorno dello storico: sarebbe un pezzo. Vale al posto della
   regola «la domenica solo se ci sono visite» per quella settimana.
5. **Ogni tabella** che può essere più larga della scheda scorre dentro la scheda.
6. **Il fuoco**, dopo un ridisegno, torna allo stesso comando: per tipo, poi per posto.
7. **Il gruppo.** Una struttura mai usata non entra nelle somme né nei confronti; una chiusa in tutti e due i periodi non toglie il
   confronto alle altre. La riga nomina solo chi c'è in uno solo dei due. Una funzione sola per striscia, tabella, mesi e linea.
8. **Gli incassi del gruppo** sono di chi segna i pagamenti, e si confrontano se nei due periodi li segnavano le stesse; una riga
   dice chi non li segna, o da poco. Chi non li ha mai segnati ha «—», non «0 €».
9. **Le righe dei mesi** che sono anche un periodo (quello in corso e quello scorso) hanno gli stessi numeri della striscia.
10. Senza giorni la scheda «Giorno per giorno» non c'è, e senza righe non c'è «I numeri di ogni giorno».
11. **Chi in un periodo non ha aperto non fa crescere il gruppo.** I suoi numeri (un bonifico, dei disdetti, degli
    interventi) restano nel totale, ma quella misura nel confronto è «—», anche nei mesi e nella linea. Per gli incassi una riga
    lo dice: «Gli incassi non si confrontano: Centro Sud in questo periodo non ha aperto, ma ne ha.»
12. **Chi usa solo la sala operatoria** conta per i suoi interventi, con 0 giorni aperti, e non toglie alle altre il confronto
    delle visite.
13. **La linea di una struttura sola** prende gli incassi dal periodo, quando il blocco del mese o della settimana non li ha
    ancora.
14. **Chi manca.** La frase corta del Compito 2 («… non ha aperto: tutte insieme non si confrontano.») c'è solo se è l'unico
    motivo di tutti e due i confronti che mancano; se no una frase per confronto, con tutte quelle che mancano. Chi comincia a
    segnare i pagamenti dopo «non segnava ancora i pagamenti: negli incassi non c'è».
15. **Su carta**, al posto della regola 3: da `beforeprint` ad `afterprint` ogni disegno è quello della carta, a 670 px e fermo,
    anche con numeri nuovi; la finestra che cambia non ridisegna, una scelta finisce la stampa, e dopo si torna all'altezza
    dov'era la pagina. Su Pages intanto l'indirizzo, che il browser può scrivere su ogni foglio, è senza la chiave.
16. **Il fuoco** che non trova il suo comando (nelle schede strette i nomi non si premono) va sul titolo, e torna al comando
    quando c'è di nuovo.

### Compito 5: ritmo, ritardi, giornata finita, ultimo visto; documenti

È il Compito 7 del piano del passo 2 (`2026-12-14-cruscotto-online-passo-2.md`): valgono le sue regole, i suoi testi e le
sue prove, con queste differenze per la pagina nuova.

- **Dove si vedono.** Quello che lì sta nel riquadro di una struttura qui sta nella sua riga della tabella di Oggi, sotto il
  nome, in una pastiglia: sabbia «in ritardo: dati delle 10:30», rossa «ferma dalle 10:30», grigia «giornata finita · ultimi
  dati delle 20:30»; con una struttura scelta, sotto il titolo. Quello che lì sta sopra i riquadri («Centro Nord non manda
  dalle 10:30», «settimana e mese fermi a 10/12», «in attesa di dati più nuovi…», «l'ora di questi dati è nel futuro…») qui è
  una nota sopra la striscia, rossa o sabbia come lì. Quello che lì sta nel titolo del gruppo qui sta nella riga piccola
  sopra il titolo: «Oggi · Tutte le strutture (senza Centro Sud: ferma; Centro Nord in ritardo)».
- **Il punto in alto a destra:** verde; sabbia con un ritardo; rosso con una struttura ferma; grigio a giornata finita per
  tutte. Le parole accanto non cambiano: il colore non è mai da solo.
- **Storico non di oggi:** lo dicono già le parole in alto («dati fino al 16/12»), con il punto sabbia; il finale «, storico
  non di oggi» nei titoli non serve.
- **Dopo le revisioni (26/12/2026)**, in più o al posto delle regole del Compito 7:
  - regola 2, i dati di un altro giorno: se quel giorno la struttura aveva finito, o non mandava, le manca al più l'ultimo
    invio, che parte fino a mezz'ora dopo la chiusura, a PC magari già spento. Allora si aspetta il primo invio del giorno in
    cui si manda di nuovo: il `prossimo` dello storico dello stesso giorno o, con uno storico più nuovo, il suo `creato`; se
    lo storico non c'è ancora, nessuna ora e nessun ritardo. Così la notte e la domenica non sono rosse (D24);
  - il risveglio: con i dati in ritardo e una lettura che doveva essere cominciata da più di un minuto (il telefono spento, il
    PC sospeso), in Oggi c'è «carico i dati…» finché la lettura non finisce; nei periodi restano i numeri con la loro data,
    senza la nota «fermi». La pagina guarda che ore sono un secondo dopo l'inizio di ogni lettura, senza aspettarne la fine;
  - chi non riesce a leggere non dice «ferma»: niente nota rossa e niente annuncio, la pastiglia dice «dati delle 10:30» e la
    riga piccola «(senza Centro Nord: dati vecchi)»;
  - il ritmo: lo storico riletto uguale (con «Aggiorna») aspetta il suo prossimo invio; con un'ora nel futuro si rilegge
    ogni 2 minuti; passate due ore dal prossimo invio ogni 10 minuti e non ogni 2, perché GitHub ha un limite che non dice
    quale; subito quando torna la rete dopo una lettura non riuscita (se si sta leggendo, appena finito), e quando
    l'orologio torna indietro;
  - una copia più vecchia di quella già vista, anche in un'altra scheda del browser, non cancella i numeri che si vedono:
    nemmeno allora si dice «ferma», e si riprova dopo 2 minuti;
  - la pastiglia c'è anche in «I prossimi giorni»; «Giorno per giorno» in Oggi dice se conta anche chi oggi è fuori dai totali;
    la riga per chi ascolta si svuota quando il ritardo finisce.
- **La vista si rifà solo se cambia**, e i `details` aperti restano aperti: qui sono «I numeri di ogni giorno» e «Come si
  contano». `.scorre` non c'è più: le tabelle non sono mai tagliate. Il contrasto è già del Compito 2.
- **Documenti:** nei due `LEGGIMI.md` la pagina com'è adesso (viste, crescita e quando non c'è, aspetto, ritardi), al posto
  degli stili e delle schede di prima; nei due `CLAUDE.md` lo stato vero del cruscotto online e i moduli
  `cruscotto_busta.py`, `cruscotto_invio.py`, `cruscotto_configura.py` con `prove_cruscotto_invio.py`; in
  `PASSAGGIO_DI_CONSEGNE.md` lo stato e che cosa manca al passo 3; nel progetto del 13/12, sezione 9, i 25 mesi di totali; nel
  piano del passo 2 la decisione D27: «Accendi», un permesso nuovo e un'organizzazione nuova scrivono nel registro una riga
  riuscita, così gli errori di prima non contano più.

- [ ] **Passo 1: le prove che falliscono:** quelle del Compito 7 (tranne il contrasto e `.scorre`), con i posti di qui sopra.
- [ ] **Passo 2:** falliscono.
- [ ] **Passo 3:** il codice.
- [ ] **Passo 4:** copia nell'animata; tutte le prove nelle due cartelle, con il browser.
- [ ] **Passo 5:** documenti; commit («Cruscotto online: ritmo e ritardi nella pagina, documenti»).

Dopo il Compito 5 la revisione finale di tutto il passo 2, con i minori rimandati del registro di lavoro, e una correzione
sola.

## Difetti piccoli lasciati così (26 dicembre 2026)

Visti nelle revisioni; per chi rilegge nessuno andava corretto prima di pubblicare. Quelli del programma e quelli rimasti
dopo la rilettura finale sono in fondo al piano del passo 2, «Rimandate e non fatte».

- Il file delle prove nel browser (6.066 righe) e cruscotto.js (circa 2.450) sono cresciuti molto e non sono divisi.
- WebKit: «ResizeObserver loop completed…» nella console in una prova; larghezza 1400 px con milioni di euro al mese:
  1 px di troppo; `cheCiSta` lascia passare 1 px.
- Se il mouse sta fermo mentre la linea si ridisegna e poi salta fuori senza passarci, il cartello resta aperto fino
  al movimento dopo (visto solo con Playwright in WebKit, un mouse vero passa).
- «dal 1 marzo 2026» senza «1°» (`dataIntera`), mentre il titolo dice «dal 1° al 17».
- In Safari con la finestra bassa il nome accanto a un'icona nascosta appare spostato.
- Se si apre Oggi mentre arriva lo storico, la sua entrata si ferma subito.
- La linea piccola di un anno prima ha meno di 3:1 di contrasto sulle righe colorate (lasciato così).
- Sul telefono una pagina corta scorre 72 px vuoti; le pastiglie vanno su tre righe; sotto i 360 px la striscia si
  sovrappone.
- Schede strette: con circa 90 milioni di euro al mese il numero esce.
- Un mese con i turni messi prima dell'inizio: Direzione «dal 16», Reparto «25 giorni aperti»; e le «Stanze occupate»
  della Direzione contate da prima delle date scritte.
- Numeri che cambiano quando un mese o una settimana non è più un periodo (gli incassi di un mese chiuso o cominciato
  a segnarli a metà, la settimana in cui una struttura ha cominciato): commento shortcut: in `mesiDi`.
- Una struttura chiusa un anno fa con degli incassi in quei giorni: il programma non manda i suoi numeri di allora, e
  la crescita sembra più alta (shortcut: in `confronto`).
- Se a non confrontarsi sono le visite, per qualche visita in un giorno di chiusura, c'è solo «—», senza una riga che
  dica perché.
- Con un browser che non manda `afterprint` la pagina resta disposta come sulla carta fino alla prima scelta; in
  Firefox un titolo può restare in fondo a un foglio con le sue righe su quello dopo.
- Un dispositivo con l'orologio avanti di oltre 10 minuti vede ritardi che non ci sono; nell'ora del cambio d'ora i
  confronti sbagliano di 60 minuti (shortcut:).
- Dopo due ore di fermo i dati nuovi si vedono al più 10 minuti dopo; un risveglio con la prima lettura non riuscita
  riprova dopo 10 minuti, mentre la nota dice «riprovo tra poco».
- Durante la lettura del risveglio, chi era sceso in fondo vede spazio vuoto; stampando una pagina appena svegliata
  esce «carico i dati…».
- In due casi rari («Aggiorna» premuto dopo l'ultimo invio, orologio indietro di oltre 10 minuti) «oggi» si rilegge
  ogni 2 minuti anche di notte (deciso così).
- Se `getRegistrations()` non risponde la pagina resta ferma; la pagina sul PC smette di aspettare dopo 30 secondi, e
  lo storico con due anni pieni ne prende circa 8 (da misurare in clinica).
- I giorni dei periodi sono quelli della prima struttura (shortcut:).
- Con una struttura chiusa per tutto un mese e un'altra appena nata, la nota di «Mese per mese» nomina solo quella
  nuova: i «—» del mese in cui era chiusa la prima restano senza motivo.
