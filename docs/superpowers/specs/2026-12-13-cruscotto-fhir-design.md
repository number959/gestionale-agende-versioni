# Cruscotto online del Gestionale Agende — progetto

> **13/12/2026, sera: Giovanni restringe la prima versione.** «Pubblichiamo solo la dashboard coi dati attuali del
> mio programma, poi pensiamo a quello degli altri.» Si fanno solo i numeri del nostro programma, in un formato JSON
> nostro, cifrati con una chiave per pubblico (Direzione, Reparto) e caricati su GitHub. Restano valide le sezioni 6
> (cosa si vede) e 7 (il catalogo dei numeri). Per ora non si fanno FHIR, il kit per gli altri gestionali, Centro Sud
> finta, il pubblico Prova, le buste a chiave pubblica con i timbri, l'elenco firmato e lo strumento del gruppo:
> tornano quando si penserà agli altri gestionali. I piani sono in `docs/superpowers/plans/`.

Progetto del 13/12/2026, da approvare. Lo legge e lo approva Giovanni; deve bastare anche a chi costruisce (FHIR,
pagine web, Python e Flask su Windows) per organizzare il lavoro senza fare domande. Nel repository andrà in
`docs/superpowers/specs/2026-12-13-cruscotto-fhir-design.md`, con accanto la cartella `2026-12-13-cruscotto-fhir/`:
in `esempi/` gli esempi FHIR completi e validati (qui sotto: `esempi/…`), con le definizioni in `esempi/definizioni/`
e i negativi in `esempi/negativi/`; in `script/` i loro generatori (`crea_esempi.py`, `crea_negativi.py`), il lancio
del validatore (`valida_hl7.sh`, con `conta_hl7.py` che ne conta i messaggi), un controllo C1–C13 di riferimento per
chi costruisce (`controlla.py`), la prova della busta (`busta/`), le grandezze di 11.2 (`grandezze.py`), la lettura
con fhir.resources (`leggi_fhir_resources.py`) e `prove.sh`, che rifà esempi e prove; in `esiti/` i risultati, un
file per prova, e il loro riassunto (`riassunto.txt`).

Nasce da tre bozze (semplicità, contratto FHIR, riservatezza) e dal giudizio di due revisori: la base è «riservatezza»,
con innesti dalle altre due e con gli errori segnalati corretti. Poi sei revisori indipendenti l'hanno verificato,
ognuno da un lato (codice del programma, esempi, chi costruisce, sicurezza, FHIR, progetto): le loro correzioni sono
dentro. **Decisa da Giovanni** vuol dire che non si riapre; **scelta nostra** vuol dire che la proponiamo noi e
Giovanni può cambiarla (sezione 18). Strutture, stanze e medici hanno nomi inventati (Centro Nord, Centro Sud,
«Ambulatorio 1», Fintini); quelle vere sono «la clinica» e «il gruppo». Negli esempi FHIR le stanze si chiamano
«Ambulatorio 1», «Ambulatorio 2»…, come un nome sul cruscotto scelto in Configura: nel programma il nome parte neutro,
«Stanza 1» (7).

## 0 · In breve

- **Cosa avrai.** Una pagina web privata, il cruscotto del gruppo. Per ogni struttura e in totale: gli appuntamenti di
  oggi per stato (fatti, da fare, da segnare, non presentati, disdetti), aggiornati ogni 30 minuti a orari fissi;
  quanti sono da confermare per il prossimo giorno; le mezze giornate senza medico nei prossimi 8 giorni, oggi
  compreso. Per settimana e mese, in corso e scorsi: visite, occupazione e mezze giornate libere di ogni stanza,
  interventi di sala; gli incassi solo per Direzione e Prova.
- **Come arrivano i numeri.** Il nostro programma li prepara da solo in FHIR R4 (lo standard internazionale dei dati
  sanitari), solo numeri, li chiude in una «busta» cifrata e timbrata e la carica su GitHub. La busta si apre solo nel
  browser di chi ha il collegamento giusto: la chiave sta nel collegamento, dopo il `#`. Aprendo la pagina quel pezzo
  non va al sito, ma resta nella cronologia e nei segnalibri del browser, che se sono sincronizzati finiscono sui
  server di chi fa il browser (Google, Apple, Microsoft o Mozilla, che fa Firefox): per questo i collegamenti si danno
  di persona, mai per email o chat. Le chiavi stanno anche nel tuo «strumento del gruppo» (una pagina del gestionale,
  solo sul tuo PC, che tiene chiavi e timbro del gruppo e pubblica la pagina) e nella copia su chiavetta, per rifare
  collegamenti e QR.
- **Cosa non esce mai.** Nessun dato dei pazienti, nessun orario di singole visite, nessun testo libero. Il pacchetto
  nasce da una lista chiusa di numeri permessi, e prove automatiche con nomi trappola lo controllano sempre.
- **Cosa vedrai.** Tre collegamenti, ognuno con il suo QR: Direzione (tutto), Reparto (senza incassi), Prova (per te,
  con le strutture ancora in prova). La pagina dice sempre di quando sono i dati, e se una struttura non manda.
- **Altri gestionali.** Mandano lo stesso formato con un kit: definizioni, esempi, un controllo che funziona senza rete
  e un trasmettitore che accetta anche un semplice file CSV. Nella prima versione il trasmettitore è uno script
  Python: serve a provare (Centro Sud finta) e a far preparare i file ai fornitori. Per far mandare davvero un
  fornitore serve il trasmettitore come programma per Windows, che arriva con il primo fornitore vero (2–4 giornate).
- **Cosa fai tu.** Una volta, circa un'ora e mezza: un'organizzazione gratuita su GitHub; un secondo account GitHub,
  «delle macchine», per gli invii dei PC; sul tuo PC un utente di Windows solo per lo «strumento del gruppo», con il
  gestionale e una password dello strumento, che crei tu; una copia delle chiavi su chiavetta. Alla clinica, la prima
  volta, la versione nuova si installa a mano con il Setup scaricato dalla pagina delle versioni, perché la 1.9 che c'è
  non si aggiorna da sola (così al 5/12/2026); poi gli aggiornamenti tornano da soli. Per ogni struttura circa 20
  minuti: uno spazio su GitHub, che crei tu, e un permesso, che crea l'account delle macchine e approvi tu;
  l'attivazione sul suo PC; un controllo al telefono (legge chi sta al PC, confronti tu). Ogni anno: un permesso nuovo
  per ogni PC che manda e per lo strumento (lo strumento lo ricorda 30 giorni prima; circa 10 minuti per struttura) e
  chiavi nuove dei tre pubblici (circa 10 minuti nello strumento), con i collegamenti ridati di persona a ognuno,
  schermi in ufficio compresi. Decidi tu chi riceve quale collegamento; il cruscotto resta spento finché non lo accendi,
  e niente va online senza il tuo via. Ci dai anche due nomi: quello dell'organizzazione, prima della prova vera
  (tappa 8), e quello di chi segue la privacy nel gruppo, prima dell'accensione.
- **Tempi.** Circa 22 giornate di lavoro fino alla prova (fra 19 e 24), più una settimana di prova con la clinica e una
  struttura finta (Centro Sud); poi circa 2 giornate per farne un modulo della 1.13, quando arriva: fra 21 e 26 in
  tutto. Esce su una 1.12 dopo la 1.12.10 (**decisa da Giovanni**, domanda 2). Quasi tutto può partire subito.
- **Le tue risposte** (sezione 19, 13/12/2026): hai scelto tutte le nostre proposte, ora **decise da Giovanni**:
  1. dove stanno pagina e dati: un'organizzazione GitHub nuova, solo per il cruscotto; il nome lo dai prima della prova
     vera (tappa 8);
  2. con quale versione esce: su una 1.12, spento finché non lo accendi; la prova con Centro Sud finta sul tuo PC, e
     il confronto di ogni giorno con il Riepilogo (circa 5 minuti) lo fai tu;
  3. se gli incassi vanno online: sì, per Direzione e Prova, per metodo solo settimana e mese;
  4. se «oggi» ogni mezz'ora va bene anche dove c'è un solo medico: sì, per tutte le strutture;
  5. numeri piccoli: nessuna soglia; chi segue la privacy nel gruppo, che legge la sezione 9, lo dici prima
     dell'accensione;
  6. i medici sul cruscotto: no, nella prima versione; dopo, se serve.

## 1 · Perché e per chi

Le parole di Giovanni, il 12/12/2026: «sviluppiamo quella dashboard in maniera parallela perché voglio pubblicarla e
combinarla con altri software gestionali medici». La proposta era un pacchetto di numeri in un formato aperto (mai nomi
di pazienti), cifrato, su GitHub Pages, con una prima versione fatta dal nostro programma più una struttura finta. Il
13/12/2026: «Parti da FHIR, prepara il progetto del cruscotto». Con quali altri gestionali non si sa ancora: il formato
deve essere scritto, controllabile e indipendente dal nostro programma.

| Chi guarda | Collegamento | Da dove | Per fare cosa |
|---|---|---|---|
| Direzione del gruppo (Giovanni, chi dirige le strutture) | Direzione | telefono, PC | come va oggi, la settimana e il mese (anche quelli scorsi), per struttura e in totale; incassi |
| Responsabili di sede o di reparto | Reparto | telefono, PC, schermo in ufficio | visite di oggi, da confermare, mezze giornate libere da riempire, non presentati, occupazione delle stanze |
| Giovanni | Prova, più lo strumento del gruppo | PC | provare una struttura nuova prima di metterla in servizio; controllare che tutto mandi |
| Segreteria | nessuno | — | continua con «Oggi» e il Riepilogo live del programma; per il cruscotto non fa niente |
| Fornitore di un altro gestionale | nessuno | — | manda il pacchetto della sua struttura; non vede i numeri di nessuno |

**Chi non deve vedere niente:** i pazienti; chi è fuori dal gruppo; chi lavora per GitHub o per chi ospita il sito; i
fornitori, per i numeri delle altre strutture.

## 2 · Obiettivi, non-obiettivi, anti-obiettivi

**Obiettivi della prima versione.**
1. Una pagina con i numeri di oggi e dei periodi, per struttura, affiancati e sommati.
2. Il nostro programma manda da solo, a orari fissi; la segreteria non fa niente.
3. Un formato aperto e scritto (FHIR R4: profili, misure, esempi, controllo) che un altro gestionale produce da solo.
4. Legge solo chi ha il collegamento del suo pubblico; scrive solo chi ha un timbro nell'elenco firmato da Giovanni.
5. La pagina dice sempre di quando sono i dati, e se mancano o non tornano.
6. Una prova vera: la clinica più Centro Sud finta, che entra dal kit come un gestionale qualsiasi.

**Non-obiettivi (fuori dalla prima versione):** tempo reale e «In diretta»; lo stato di ogni stanza adesso
(anti-obiettivo 8, domanda 4); accessi per persona con nome e password; medici, prestazioni, tipi di visita, letti,
singole sale; storia oltre il mese scorso; scrivere nel gestionale; un server FHIR; avvisi per email; un'app da
installare. Rimandati a dopo la prima versione, per farla più piccola e provata (**scelta nostra**, 16): la porta 3 per
i fornitori (busta fatta da sé, con la sua spiegazione scritta, `busta.md`, e i vettori, cioè buste di prova con il
risultato atteso); il controllo del CSV nel browser (lo fa già il trasmettitore); i pubblici per una sola struttura; il
foglio PDF dei collegamenti; la vista «Confronto».

**Anti-obiettivi: il progetto fallisce anche se «funziona», quando:**
1. **un dato di un paziente finisce online**, anche una volta sola, anche dentro una busta;
2. **Giovanni deve fare passi da tecnico** (riga di comando, Python, file caricati a mano): usa solo lo strumento,
   Configura e poche schermate di GitHub descritte passo per passo (11.6);
3. **un altro gestionale non riesce a entrare** perché il formato dipende dal nostro programma;
4. **la pagina mostra numeri sbagliati o vecchi senza dirlo**; un numero che manca si mostra «—», mai 0;
5. **il cruscotto rallenta o blocca il programma**: una prenotazione non aspetta mai il cruscotto;
6. **un collegamento scappato non si può più chiudere**: il cambio di chiave c'è sempre;
7. **il cruscotto apre una porta** sul PC della clinica, fa girare programmi su un sito del gruppo o tocca il progetto
   delle versioni;
8. **da fuori si capisce quando lavora una stanza**, cioè un medico: per questo invii a orari fissi e stanze solo per
   periodi contati fino a ieri, mai oggi.

## 3 · Vincoli

**Dal committente** (in `gestionale/CLAUDE.md`). «Voglio un installer semplice con già tutto completo, click e via»: il
cruscotto sta nello stesso Setup. «…sarà tutto in locale gestito da una persona»: il programma resta locale, il
cruscotto è un'aggiunta spenta finché non si attiva e senza internet il programma lavora uguale. «Non darmi cose a
metà»: prima versione piccola ma intera e provata. **Decisa da Giovanni:** niente pubblicazioni, push o modifiche al
programma della clinica senza il suo via; anche la pagina e le definizioni FHIR messe online sono una pubblicazione.

**Dal repository.** Due cartelle, `gestionale/` e `gestionale-animata/`: i file comuni sono identici e si portano con
`python strumenti/allinea_animata.py --copia`, i pochi file propri (come `LEGGIMI.md` e `installer.iss`) si adattano a
mano; prove in tutte e due (sezione 15). Eseguibile con PyInstaller (`gestionale.spec`), Setup con Inno Setup,
`comune.VERSIONE` uguale a `installer.iss`, una voce in `novita.py`. HTTPS sempre con `comune.contesto_tls()`;
caratteri dal programma (`static/fonts`), mai da internet.

**Tecnici.** PC della clinica con Windows 11. Il programma risponde su 127.0.0.1:5000 e, dalla 1.12.10, con l'accesso
dalla rete acceso, anche agli altri PC (di solito porta 5080): **il cruscotto non apre nessuna porta**, esce soltanto,
in HTTPS. Internet può mancare per ore: il lavoro in sottofondo riprova da solo. Ore: si prende l'ora una volta, con il
fuso (`adesso = datetime.now().astimezone()`; il cambio dell'ora lo sa `calendario.cambio_ora`). Il fuso
(`Europe/Rome`, +01:00 o +02:00) va solo nei campi che escono (`date`, `timestamp`, `creato`, `prossimo`,
`fine_giornata`). Alle funzioni del programma si passa la stessa ora **senza** fuso (`adesso.replace(tzinfo=None)`):
nel database le ore sono senza fuso, e con il fuso il conto si ferma con un errore. Nel browser la crittografia
(WebCrypto) va solo in un contesto sicuro: HTTPS, o `localhost` per le prove. GitHub Pages non permette intestazioni
nostre: la regola di sicurezza della pagina (CSP) va in un `<meta>`, che ignora `frame-ancestors` e `sandbox`.

**Riservatezza (decisa da Giovanni).** Online solo numeri aggregati, scelti da una lista di cose permesse, non con un
filtro su tutti i dati. Il pacchetto esce dal PC già cifrato; la chiave per leggere sta nel collegamento, non su un
server nostro. In più (scelta nostra) non sta sui PC che mandano: sta solo nel collegamento, nello strumento di
Giovanni e nella copia su chiavetta. Aprendo la pagina il pezzo dopo il `#` non va al sito; però il browser lo tiene
nella cronologia e nei segnalibri, che se sono sincronizzati finiscono sui server di chi fa il browser, e le
estensioni del browser lo possono leggere (10.5).

## 4 · Le strade considerate

**4.1 Formato dei numeri**

| Strada | Si guadagna | Si perde |
|---|---|---|
| FHIR R4 4.0.1: `Bundle` con `MeasureReport` | standard aperto, validatore ufficiale, altri gestionali lo conoscono; per i numeri aggregati si usa già così | più parole, più regole da scrivere |
| Il JSON del Riepilogo live così com'è | già pronto | è il formato del nostro programma; ha righe per singola visita e testi |
| Solo CSV | facile per chiunque | niente versioni, definizioni, controlli formali |

Scelta: FHIR R4, **decisa da Giovanni**. Il CSV resta come porta d'ingresso per chi non ha FHIR, tradotto dal
trasmettitore del kit (**scelta nostra**).

**4.2 Dove stanno i dati**

| Strada | Si guadagna | Si perde |
|---|---|---|
| A1: lo spazio web del gruppo (cPanel, Web Disk o FTPS) | c'è già | chi ruba il permesso di un PC può caricare file `.php` o `.htaccess` che il server esegue: riscrive la pagina e ruba le chiavi di tutti; non si sa chi gestisce lo spazio |
| B: GitHub, un'organizzazione gratuita solo per il cruscotto, uno spazio (repository) per ogni PC che manda; la pagina legge da `raw.githubusercontent.com` | gratis; ogni PC scrive solo nel suo spazio; `raw` dà tutto come testo semplice (`nosniff`), quindi un file caricato da un ladro non si esegue mai | un'organizzazione e un account delle macchine da proteggere; regole d'uso di GitHub; buste pubbliche (ma chiuse), che chiunque può conservare; l'ora di ogni invio si vede |
| C: un piccolo servizio online con accesso per persona | tempo reale, accesso e revoca per persona | 8–10 giornate in più, un server da curare |

Scelta: B (**decisa da Giovanni**, domanda 1, risposta (a)), con uno spazio per ogni PC e la lettura da `raw`
(**scelta nostra**, 18). A1 si poteva usare solo con la conferma scritta di chi gestisce lo spazio che lì si servono
solo file, o con una prova che `.php` e `.htaccess` non hanno effetto. C più avanti, se serviranno tempo reale e accessi
per persona. Lo spazio contiene solo l'ultimo invio (11.3), ma le buste vecchie non spariscono: copie (fork), archivi
pubblici degli eventi di GitHub (che riportano gli id dei commit) e commit non più collegati possono restare leggibili
per chi li cerca. Chi ha la chiave di una generazione apre tutte le buste di quella generazione, anche vecchie (10.6).

**4.3 Come si chiude la busta**

| Strada | Si guadagna | Si perde |
|---|---|---|
| Una chiave AES uguale per pubblico, su tutti i PC | semplice | ogni PC legge tutto; un PC rubato apre i numeri del gruppo; chi ha la chiave scrive numeri falsi |
| Busta a chiave pubblica (HPKE, RFC 9180) e un timbro di firma per ogni PC che manda | chi manda chiude ma non apre; ogni busta dice chi l'ha mandata | circa 40 righe di HPKE nella pagina; una libreria nuova nel programma |
| Solo HTTPS e password su un server | niente crittografia nostra | serve il server, che legge tutto |

Scelta: busta a chiave pubblica e timbri (**scelta nostra**); la chiave nel collegamento è **decisa da Giovanni**.
Provata nelle ricerche e nella verifica, nella forma di questo progetto: Python chiude, il browser apre (10.4).

**4.4 Dove vive la pagina, e l'indirizzo fisso dei formati**

| Strada | Si guadagna | Si perde |
|---|---|---|
| GitHub Pages di uno spazio `cruscotto` nell'organizzazione nuova, dove scrive solo lo strumento di Giovanni | separata da tutto; pagina, definizioni FHIR, kit ed elenco in un posto solo | l'indirizzo dipende dal nome dell'organizzazione, da scegliere prima |
| GitHub Pages del progetto delle versioni | indirizzo già noto | lì scrivono anche le sessioni di sviluppo e i lavori automatici: chi manda un ramo cambia la pagina e ruba le chiavi; lega il cruscotto al canale degli aggiornamenti della clinica |
| Lo spazio web del gruppo | indirizzo del gruppo | chi gestisce il sito può cambiare la pagina e rubare le chiavi |

Scelta: la prima (**decisa da Giovanni**, domanda 1). L'indirizzo fisso dei formati (la «base canonica», scritta in ogni
pacchetto) diventa `https://<org>.github.io/cruscotto/fhir` e si fissa prima della 1.0.0, perché poi gli
altri gestionali lo useranno per anni. Il progetto delle versioni non si tocca. Nell'organizzazione Pages c'è solo sullo
spazio `cruscotto` e non c'è uno spazio `<org>.github.io` (servirebbe pagine a tutto l'indirizzo, `/cruscotto/`
compreso), salvo quello della cura per qualche settimana dopo un attacco (10.7): i PC lo controllano a ogni giro (11.3).

**4.5 Come entrano gli altri gestionali.** Quattro porte (13.2): CSV tradotto dal nostro trasmettitore; pacchetto FHIR
che il trasmettitore controlla, chiude e manda; busta fatta da sé con le regole del kit; più avanti un server che
raccoglie (SMART Backend Services, solo con la strada C). Scelta: nella prima versione le porte 1 e 2; la 3 dopo, con
`busta.md` e i vettori per chi chiude da sé (**scelta nostra**).

**4.6 «Oggi»: quanto dettaglio e ogni quanto**

| Strada | Si guadagna | Si perde |
|---|---|---|
| Ogni 10 minuti, stanza per stanza, con lo stato di ogni stanza adesso | quasi in diretta | due invii di fila dicono quando comincia e finisce ogni visita, stanza per stanza, cioè quando lavora ogni medico |
| Ogni 30 minuti a orari fissi (7:30, 8:00, 8:30…), sempre, solo i numeri della struttura per stato; stanze solo per periodi contati fino a ieri | utile durante il giorno; non dice niente di una singola stanza; l'ora dei caricamenti dice gli orari di apertura e, a mezz'ora, se e da quando il PC è acceso, non il minuto in cui si accende; le riprove dopo un errore di rete escono fuori orario | lo stato delle stanze resta sullo schermo live del PC |
| Una volta al giorno | il più riservato | per il giorno in corso non serve |

Scelta: la seconda (**decisa da Giovanni**, domanda 4), con un modo solo di contare, quello del riepilogo del periodo,
anche per oggi (**scelta nostra**): così giorni, settimane e strutture si sommano. Il ritmo fisso è **scelta nostra**
(18): si manda sempre, e i giri partono a orari fissi, dall'inizio della finestra e poi ogni 30 minuti, mai
«2 minuti dopo l'avvio» (11.3). Così l'ora dei caricamenti, che è pubblica, dice gli orari di apertura e, a mezz'ora, se
e da quando il PC è acceso, non il minuto in cui si accende; le riprove dopo un errore di rete escono fuori orario. Va
detto onesto: dove lavora un solo medico, «oggi» ogni 30 minuti mostra a chi ha il collegamento come procede la sua
giornata, e le mezze giornate senza medico sono le sue assenze.

**4.7 Lo strumento di Giovanni.** a) Dentro il gestionale, sul PC di Giovanni, con i segreti protetti da Windows: niente
da installare in più, carica da solo pagina ed elenco, stesso codice e stesse prove della busta, QR con reportlab che
c'è già. b) Un file HTML senza rete, con le chiavi in un file a password: niente gestionale, ma caricamenti a mano e una
seconda crittografia da curare. c) Uno script Python: passi da tecnico. Scelta: a) (**scelta nostra**), in un utente
di Windows solo per lo strumento (per esempio «Cruscotto»), con password, dove non girano Claude Code, gh, il browser
di tutti i giorni e i programmi di sviluppo: DPAPI protegge dagli altri utenti di Windows, non dagli altri programmi
dello stesso utente (14). Se Giovanni non vuole il gestionale sul suo PC, b) (+2 giornate).

## 5 · Il quadro d'insieme

```
 PRODUTTORI
 Centro Nord: il nostro gestionale              Centro Sud (finta; domani un altro gestionale)
   conta con le funzioni che ha già               esporta un CSV (o un pacchetto FHIR)
   -> PACCHETTO FHIR, solo numeri, per pubblico   -> TRASMETTITORE del kit -> PACCHETTO FHIR
   -> CONTROLLO C1–C13                            -> lo stesso CONTROLLO
   -> BUSTA chiusa col lucchetto del pubblico,    -> BUSTA timbrata da Centro Sud
      timbrata da Centro Nord
          | solo in uscita, HTTPS, con un permesso che scrive un solo spazio |
          v                                                                 v
 SPAZIO WEB: organizzazione GitHub del cruscotto
   dati-1/ centro-nord/direzione-oggi.json …        dati-2/ centro-sud/prova-oggi.json …
   cruscotto/ pagina (GitHub Pages) · elenco.json firmato · fhir/ · kit/    <- scrive solo lo strumento
          |  il browser scarica da raw.githubusercontent.com, controlla elenco e timbri,
          v  apre con la chiave del collegamento (il pezzo dopo # non va al sito)
 PAGINA  https://<org>.github.io/cruscotto/#p=direzione.1&k=…
          v
 Direzione, Reparto, Prova: telefono, PC, schermo in ufficio

 A parte, sul PC di Giovanni, in un utente di Windows solo per lui: STRUMENTO DEL GRUPPO (dentro il gestionale)
   timbro del gruppo, chiavi dei pubblici, collegamenti e QR, elenco firmato, pubblicazione
```

**Chi tiene cosa**

| Oggetto | Cos'è, in parole semplici | Dove sta | Chi lo vede | Se si perde o lo rubano |
|---|---|---|---|---|
| Pacchetto | i numeri in FHIR, prima della busta | solo in memoria: sul PC che lo fa e nel browser di chi apre | — | — |
| Busta | il pacchetto chiuso e timbrato | spazio dati su GitHub (solo l'ultima; le vecchie possono restare in copie e archivi: 4.2) | tutti, ma chiusa | si rifà al giro dopo |
| Chiave di lettura (una per pubblico) | apre le buste di quel pubblico | nel collegamento, nello strumento di Giovanni e nella copia su chiavetta | chi ha il collegamento (il browser lo tiene nella cronologia: 10.5) | si cambia (10.6) |
| Lucchetto (nel codice `chiave_pubblica`) | la metà pubblica della chiave: chiude, non apre | nell'elenco | tutti | niente |
| Timbro della struttura (uno per PC che manda) | firma le buste di quel PC | sul PC, protetto da Windows (DPAPI) | nessuno | timbro nuovo; il vecchio esce dall'elenco |
| Timbro del gruppo | firma l'elenco | PC di Giovanni, nell'utente di Windows dello strumento (DPAPI), e copia su chiavetta | nessuno | procedura grande (10.6) |
| Impronta | 20 caratteri che riconoscono un timbro (`K7QF-2M4D-HV3A-PZ6R-T5LC`) | schermate, elenco, telefono | tutti | — |
| Elenco del gruppo | chi può mandare, con quali timbri, a quali pubblici, con quali lucchetti; la lista di tutti i file dello spazio `cruscotto`, con il loro codice di controllo (sha256) | spazio `cruscotto`, firmato | tutti | lo strumento lo ricarica |
| Permesso di scrittura (token GitHub) | lascia scrivere un solo spazio | sul PC che manda, o nello strumento di Giovanni per lo spazio `cruscotto`; protetto da Windows. Quelli dei PC li crea l'account delle macchine, quello dello strumento l'account di Giovanni | nessuno | si revoca e se ne fa un altro |
| Copia di sicurezza | timbro del gruppo, chiavi, strutture, in un file cifrato con una password creata dallo strumento | chiavetta in cassaforte; la password scritta su un foglio, in un altro posto | Giovanni, con la password | 10.7 |

## 6 · Cosa si vede

**6.1 Tre viste.** Il collegamento decide il pubblico: Direzione vede tutto il catalogo (sezione 7) delle strutture «in
servizio»; Reparto tutto tranne gli incassi, che nel suo pacchetto non ci sono proprio; Prova come la Direzione, più le
strutture «in prova». I pubblici per una sola struttura («Reparto Centro Nord») arrivano dopo la prima versione (2).

**6.2 Affiancate e sommate.** Una colonna per struttura (sul telefono una sotto l'altra); in cima la fascia «Gruppo» con
le somme; pulsanti «Tutte» e uno per struttura. Si sommano solo rapporti della stessa misura e dello stesso periodo
(settimane dal lunedì, mesi dal primo): conteggi, minuti ed euro in centesimi interi; le percentuali si ricalcolano
dalle somme. Una struttura ferma, non valida o con numeri che non tornano resta fuori, e la fascia lo scrive: «Gruppo
(senza Centro Sud: ferma dalle 9:30)»; una in ritardo si somma, e la fascia lo segna. «Da confermare» si somma solo se
il giorno è lo stesso; se no resta nei riquadri delle strutture.

**6.3 Cosa c'è.** *Oggi*, per struttura e gruppo: appuntamenti nei cinque stati; da confermare (appuntamenti e
interventi di sala) per il prossimo giorno con appuntamenti, con la sua data; «mezze giornate senza medico nei
prossimi 8 giorni: 5 su 24». *Settimana, Settimana scorsa, Mese, Mese scorso* (quelli in corso arrivano fino a ieri, e
lo dicono): stati; percentuale dei non presentati su fatti + non presentati; visite per giorno con le barre; per
stanza stati, occupazione (minuti occupati / minuti di turno) e mezze giornate libere; interventi di sala per stato,
solo in totale; per Direzione e Prova incassi per giorno e per metodo (**decisa da Giovanni**, domanda 3). La vista
«Confronto» («questa settimana fino a ieri» con gli stessi giorni della settimana scorsa) arriva dopo la prima versione
(2). *Come si contano*: una nota per numero, per esempio «fatti» = arrivo segnato, anche con la visita in corso; «da
segnare» = orario finito senza esito; «da confermare» conta anche gli interventi delle sale operatorie, come il
Riepilogo live. La pagina Statistiche del programma conta in un altro modo (lascia fuori i non presentati): il cruscotto
segue il Riepilogo del periodo, e lo scrive.

**6.4 Ogni quanto.** I numeri di oggi arrivano ogni 30 minuti a orari fissi, quelli dei periodi una volta al giorno (e
al giro dopo un elenco nuovo, 11.3). Ogni busta dice, firmato, quando è stata fatta (`creato`) e quando arriva la
prossima (`prossimo`). La pagina la rilegge un minuto dopo `prossimo`, poi ogni 2 minuti finché non ne trova una
nuova; c'è anche «Aggiorna». GitHub può tenere un file in memoria per 5 minuti: lo accettiamo. Ogni riquadro dice l'ora
dei suoi dati («dati delle 10:30»), presa dalla busta firmata.

**6.5 Dati vecchi, mancanti o sbagliati.** La pagina ragiona con l'ora italiana (fuso `Europe/Rome`, con `Intl` del
browser) e mostra i numeri «oggi» solo se la busta è di oggi. L'ultimo `creato` visto per struttura e file e la
versione più alta dell'elenco restano nel browser (non sono segreti), per riconoscere buste ed elenchi vecchi; un
`creato` oltre adesso + 10 minuti non si salva mai come ultimo visto. Su un browser senza dati (prima visita,
navigazione privata) la pagina non sa qual è l'elenco più nuovo: per questo rifiuta anche un elenco più vecchio di
quello citato da una busta valida (campo `elenco` dell'intestazione, 10.2) o di quello che serve alla generazione del
collegamento (un collegamento più nuovo dell'elenco vuol dire elenco vecchio). Prima però lo rilegge, senza la memoria
del browser, perché `raw` può dare ancora quello vecchio per qualche minuto (6.4): intanto mostra «arriva un elenco
nuovo, attendi qualche minuto» e riprova ogni minuto; solo se dopo circa 10 minuti è ancora vecchio lo dice non
valido. Lo stesso a pagina aperta (uno schermo in ufficio), quando arriva una busta che cita un elenco più nuovo.

| Situazione | Cosa si vede |
|---|---|
| adesso ≤ `prossimo` + 15 minuti | «dati delle 10:30» |
| fino a `prossimo` + 2 ore | in giallo «in ritardo: dati delle 10:30»; si somma, ma la fascia lo segna |
| oltre | in rosso «Centro Sud non manda dalle 10:30»; fuori dalla somma |
| adesso dopo `fine_giornata` | in grigio «giornata finita · ultimi dati delle 19:30» |
| l'ultima busta «oggi» è di un altro giorno, o non ce n'è nessuna | «nessun dato di oggi» («nessun dato ancora» se non è mai arrivato niente): con «primo invio atteso lunedì alle 7:30» se `prossimo` deve ancora venire, se no in giallo o in rosso come sopra |
| periodi oltre il `prossimo` dello storico + 2 ore | in giallo «settimana e mese fermi a …» |
| timbro sconosciuto, busta rovinata, di un'altra struttura o di un altro pubblico | in rosso «dati non validi: non li mostro» |
| busta più vecchia dell'ultima vista | ignorata; se la pagina non ha niente di più nuovo, «in attesa di dati più nuovi di quelli delle 10:30» |
| controlli C1–C13 non passati | in giallo «numeri che non tornano: non li sommo», con il messaggio (8.6) |
| formato con un primo numero che la pagina non conosce | «questa struttura manda un formato più nuovo: aggiorna la pagina» |
| misura sconosciuta dello stesso formato | nella parte «Altri numeri», con il suo nome, fuori dalle somme |
| collegamento con una chiave sostituita | a tutta pagina «Questo collegamento è stato sostituito. Chiedi quello nuovo.»; se invece è una struttura a non avere ancora la chiave nuova, nel suo riquadro «non ha ancora la chiave nuova» |
| busta «dal futuro» di più di 10 minuti | si mostra, con «l'ora di questi dati è nel futuro: l'orologio di questo dispositivo, o del PC che li manda, è sbagliato»; non si salva come ultima vista, così non blocca le buste dopo |
| elenco più vecchio di quello citato da una busta valida o di quello che serve alla generazione del collegamento | «arriva un elenco nuovo, attendi qualche minuto»; la pagina lo rilegge ogni minuto e, se dopo circa 10 minuti è ancora vecchio, come la riga sotto |
| elenco del gruppo non valido o più vecchio dell'ultimo visto | «l'elenco del gruppo non è valido: avvisa Giovanni»; nessun numero |
| un service worker (un programma che il browser tiene per un sito) registrato per la pagina, o che la controlla | la pagina lo toglie, non usa la chiave e mostra a tutta pagina: «In questo browser c'era un programma estraneo legato al cruscotto: l'ho tolto. Avvisa Giovanni e non usare questo collegamento finché non te ne dà uno nuovo.» Aiuta poco: se un service worker falso comanda già la pagina, il nostro codice non parte nemmeno (9.7) |

**6.6 Browser troppo vecchio.** Servono il contesto sicuro e, in WebCrypto, ECDH P-256, HKDF, HMAC SHA-256, AES-GCM ed
ECDSA P-384. La pagina lo scopre provando le operazioni, non leggendo il nome del browser. Se manca qualcosa compare
solo: «Questo browser è troppo vecchio per aprire il cruscotto in modo sicuro. Usa Chrome, Edge, Firefox o Safari
aggiornati.» Lo stesso testo in `<noscript>`. Mai un modo «meno sicuro» per far funzionare un browser vecchio.

**6.7 Schizzo** (vista Prova di venerdì 11/12, guardata alle 10:40 sul PC; numeri degli esempi: l'ultima busta di
Centro Sud è delle 9:30 e quella delle 10:00 non è arrivata)

```
┌ Cruscotto del gruppo · Prova ───────────────────────────────────────────────── [Aggiorna] ┐
│ [Oggi] [Settimana] [Sett. scorsa] [Mese] [Mese scorso]   [Tutte] [Centro Nord] [Centro Sud] │
├─────────────────────────────────────────────────────────────────────────────────────────────┤
│ GRUPPO · oggi venerdì 11/12   appuntamenti 32 · fatti 14 · da fare 13 · da segnare 1         │
│                               non presentati 1 · disdetti 3 · Centro Sud in ritardo          │
│                               mezze giornate senza medico nei prossimi 8 giorni: 12 su 60    │
├──────────────── Centro Nord ─────────────────┬──────────── Centro Sud (prova) ───────────────┤
│ dati delle 10:30                             │ (giallo) in ritardo: dati delle 9:30           │
│ appuntamenti 14                              │ appuntamenti 18                                │
│ fatti 8 · da fare 4 · da segnare 0           │ fatti 6 · da fare 9 · da segnare 1             │
│ non presentati 1 · disdetti 1                │ non presentati 0 · disdetti 2                  │
│ da confermare lunedì 14/12: 9                │ da confermare sabato 12/12: 5                  │
│ mezze libere, 8 giorni: 5 su 24              │ mezze libere, 8 giorni: 7 su 36                │
└──────────────────────────────────────────────┴────────────────────────────────────────────────┘
  Come si contano · Stile: Clinica
```

**6.8 Dal prototipo** (`strumenti/cruscotto_prototipo/cruscotto.html`) si tiene l'aspetto: colori, i quattro stili
(Clinica, Notturno, Carta, Contrasto, ricordati sul dispositivo), schede con numeri grandi, barre per giorno, «movimenti
ridotti». Si toglie: i caratteri da Google (si usano Inter e Manrope del programma), «In diretta», «Tipo di visita»,
«Prestazioni più richieste», «Medici», i dati dimostrativi. Il codice che disegna si riscrive: il prototipo usa
`innerHTML` in 18 punti, la pagina nuova crea gli elementi uno per uno e scrive solo con `textContent`.

## 7 · Il catalogo dei numeri della prima versione

Funzioni viste nel codice della 1.12.9. Tutte le misure contano solo numeri e partono dalla versione 1.0.0.

| Misura | Cosa conta | Unità | Divisioni | Periodo | Da dove | Chi la vede | Regola |
|---|---|---|---|---|---|---|---|
| `appuntamenti` | appuntamenti degli ambulatori (sale escluse) con inizio nel giorno, in cinque stati che sommano al totale: fatto (arrivo segnato), non presentato, disdetto, da segnare (fine passata senza esito), da fare | numero | `per-stato` | oggi (`pending`, ogni 30 minuti) e ogni giorno dal primo del mese scorso a ieri (`complete`, anche a zero) | oggi: `ambulatori.riepilogo_periodo(ses, st, oggi, oggi, adesso)`, chiavi di `GRUPPI_PERIODO` nel totale; giorni passati: la lista `giorni` della stessa funzione, da primo del mese scorso a ieri | tutti | solo struttura e stato; mai una stanza nel giorno |
| `appuntamenti-stanze` | gli stessi, per stanza | numero | `per-stanza-e-stato` | settimana e mese in corso fino a ieri (`pending`); settimana e mese scorsi (`complete`) | `riepilogo_periodo(...)`: le righe delle stanze; l'id della stanza si **aggiunge alle righe** dentro `riepilogo_periodo` (una riga, con una prova) | tutti | «nome sul cruscotto» della stanza; mai oggi |
| `occupazione-stanze` | minuti di turno (turni effettivi di ogni stanza, uniti dove si sovrappongono) e minuti occupati (tempo coperto da appuntamenti che tengono il posto, dentro i turni; due appuntamenti sovrapposti non contano doppio) | minuti | `turno-per-stanza`, `occupati-per-stanza` | come sopra | `minuti_turno` e `minuti_occupati` del totale e delle righe; il conteggio di tutti e due i gruppi è `mezze` − `libere` (le mezze giornate con almeno un medico) | tutti | la percentuale la calcola la pagina |
| `mezze-giornate` | mezze giornate di apertura di ogni stanza e quante senza nessun medico in turno | numero | `mezze-per-stanza`, `libere-per-stanza` | come sopra | `mezze` e `libere` del totale e delle righe | tutti | — |
| `mezze-prossime` | 8 giorni, oggi e i 7 dopo: mezze giornate non ancora passate e quante senza medico | numero | nessuna | oggi … oggi + 7 (`pending`, ogni 30 minuti) | `live.riepilogo(s, st, adesso)`: celle `libera` e `occupata` di `libere_tabella`, e `n_libere` | tutti | solo il totale della struttura |
| `interventi` | interventi di sala operatoria, nei cinque stati | numero | `per-stato` | come `appuntamenti-stanze` | `riepilogo_periodo(..., parte='sala')`, totale | tutti | mai per sala, mai per giorno |
| `da-confermare` | appuntamenti e interventi ancora «prenotato» del prossimo giorno con appuntamenti attivi, in tutte le stanze della struttura, **sale operatorie comprese** (come il Riepilogo live) | numero | nessuna | quel giorno (`pending`) | come `live.riepilogo`: il giorno da `servizi.prossimo_giorno_con_appuntamenti(s, oggi, st.id)` (il primo entro 14 giorni, se no domani), il numero da `servizi.elenco_giorno(s, giorno, st.id, ('PRENOTATO',))` | tutti | sempre presente, con la sua data |
| `incassi` | pagamenti del giorno, per data di pagamento: quanti e quanto; solo i soldi entrati (storni e rimborsi non si sottraggono, come nel nostro programma, che non li ha). Un pagamento annullato in Cassa sparisce dal suo giorno: lo storico, rimandato ogni giorno, corregge anche i giorni già `complete` (fra due rapporti uguali vale quello con la `date` più recente, 8.4) | numero; euro | nessuna | ogni giorno dal primo del mese scorso a ieri | `cassa.riepilogo_mese(s, primo, ultimo, st.id)`: `giorni[].n` e `giorni[].totale` (centesimi) | Direzione, Prova (**decisa da Giovanni**, domanda 3) | niente incassi di oggi |
| `incassi-metodo` | gli stessi, per metodo: contanti, pos, bonifico, assegno, altro | numero; euro | `per-metodo` | come `appuntamenti-stanze` | `cassa.incassi(s, da, a, st.id)` contati per `pagamento`, somme con `cassa.totali` | Direzione, Prova (**decisa da Giovanni**, domanda 3) | metodi solo per settimana e mese |

**I due file per struttura e pubblico.** «Oggi» (`appuntamenti` di oggi, `da-confermare`, `mezze-prossime`) parte ogni
30 minuti ed è uguale per tutti i pubblici. «Storico» (giorni passati di `appuntamenti` e `incassi`; i quattro periodi
delle altre cinque misure) parte una volta al giorno, e anche al giro dopo un elenco nuovo (11.3); la settimana in
corso manca il lunedì e il mese in corso manca il primo, perché non hanno ancora giorni finiti. Reparto non riceve
`incassi` e `incassi-metodo`.

**Regole di conto.** Le parti sommano al totale e i giorni al periodo. Mezze giornate: mattina fino alle 14, pomeriggio
dopo (`ambulatori.mezze_giornate`, `META`); un giorno di chiusura non conta. Tengono il posto tutti gli appuntamenti
tranne i disdetti (`ambulatori.STATI_OCCUPANO`). `riepilogo_periodo` da sola non ha limiti: il limite di 93 giorni
(`MASSIMO_GIORNI_RIEPILOGO`) lo mette la pagina Riepilogo, in `ambulatori._periodo_chiesto`. Il cruscotto la chiama al
massimo su 61 giorni (dal primo del mese scorso a ieri) e lo controlla da sé. Alle funzioni `adesso` si passa senza
fuso (sezione 3). `cassa.incassi` senza struttura dà **tutte** le strutture: si passa sempre `st.id`. I metodi del
programma sono quattro; uno vuoto o sconosciuto è «altro».

**Fuori dalla prima versione, e perché.** Stato delle stanze adesso e visite «in corso» per stanza: dicono quando lavora
ogni medico (domanda 4). Medici: dati di lavoratori (**decisa da Giovanni**, domanda 6). Prestazioni, tipi di visita,
specialità: dicono qualcosa sulla salute. Singole sale e letti: numeri piccoli con significato clinico. Incassi di oggi:
un pagamento appena fatto si riconosce. Storia oltre il mese scorso: dopo aver misurato i tempi. Mezze giornate future
per stanza o per giorno: dicono troppo sugli orari dei medici.

**Nomi delle stanze.** Il «nome sul cruscotto» di ogni stanza parte neutro: «Stanza 1», «Stanza 2»…, assegnati una
volta in ordine di id e salvati. Non parte dal nome nel programma, perché quel nome può dire il tipo di esame (il
programma nasce con una «Sala endoscopia»). Si cambia in Configura, che non lascia salvare un nome che C12 scarterebbe
e dice perché: così un nome non ferma mai l'invio (9.4, 12.2).

## 8 · Il contratto FHIR

**8.1 Risorse e profili.** FHIR R4 4.0.1, JSON, UTF-8. Un pacchetto è un `Bundle` di tipo `collection` per **una**
struttura, **un** pubblico e **un** file (oggi o storico). Dentro solo: un'`Organization` (la struttura), una `Location`
(la sede) e i `MeasureReport` di tipo `summary`, uno per misura e periodo. Il soggetto del rapporto è la `Location` e
chi lo manda (`reporter`) è l'`Organization`: in R4 un'`Organization` non può essere il soggetto.

Il pacchetto e ognuna delle tre risorse dentro hanno un profilo, che permette solo i campi scritti qui e mette a 0 tutto
il resto: così anche il validatore HL7 scarta un telefono o un nome di persona messi in un campo in più. In tutti e
quattro i profili sono a 0 `id`, `language`, `implicitRules` e `meta` (nel `Bundle` resta solo `meta.profile`); nelle
tre risorse dentro anche `text`, `contained`, `extension` e `modifierExtension`. I campi dentro identificativi,
riferimenti e codici (`Identifier.assigner`, `Reference.type`, `Coding.version`…) i profili per ora non li chiudono:
oggi li scarta solo C3 (8.6); chi costruisce li chiude anche nei profili prima di pubblicare la 1.0.0 (20).

| Profilo | Su | Cosa chiede |
|---|---|---|
| `pacchetto-cruscotto` | `Bundle` | `identifier` 1..1; `type` = `collection`; `timestamp` 1..1; `link` 0; `entry` almeno 3, ognuna con solo `fullUrl` e `resource`, divise in fette per tipo: una sola `Organization` conforme a `organizzazione-cruscotto`, una sola `Location` conforme a `luogo-cruscotto`, almeno un `MeasureReport` conforme a `rapporto-cruscotto`, nient'altro; `signature` 0 |
| `organizzazione-cruscotto` | `Organization` | solo un `identifier`, `active`, `type` e `name`; a 0 tutto il resto (`telecom`, `address`, `contact`, `alias`, `partOf`, `endpoint`…) |
| `luogo-cruscotto` | `Location` | solo un `identifier`, `status`, `name`, `mode`, `physicalType` e `managingOrganization`; a 0 tutto il resto (`telecom`, `address`, `alias`, `description`, `position`, `partOf`, `hoursOfOperation`, `endpoint`…) |
| `rapporto-cruscotto` | `MeasureReport` | `identifier` almeno 1; `type` = `summary`; `subject` una `Location` con `identifier`; `reporter` un'`Organization` con `identifier`; `date` 1..1; `period` con inizio e fine; `group` almeno 1, ognuno con `code`; `population` con `code` e `count`; `measureScore` 1..1; al massimo una divisione (`stratifier`) per gruppo, con `id` e senza `code`; ogni strato con almeno un `component`, senza `value`, con `population`; `extension` 0 anche in `group`, `population` (compreso `count`), `stratifier`, `stratum`, `component` e `measureScore`; `text` 0 in ogni `CodeableConcept`; `subjectResults` ed `evaluatedResource` 0 |

- **`Organization`:** `identifier` con sistema `{B}/sid/struttura` e valore il codice della struttura (`centro-nord`);
  `active`; `type` (`prov`); `name` (il nome sul cruscotto). **Niente** indirizzo, telefono o email, anche se il
  programma li ha. **`Location`:** `identifier` con sistema `{B}/sid/luogo` e valore **lo stesso codice della
  struttura**; `status`; `name` («Centro Nord - sede»); `mode` (`instance`); `physicalType` (`si`);
  `managingOrganization`.
- **Stanze:** solo come codici negli strati, nel sistema `{B}/CodeSystem/stanza` (senza elenco: li scrive ogni
  struttura), nella forma `<codice della struttura>.<id della stanza>` (`centro-nord.1`), con il nome sul cruscotto in
  `display`. Codici dei gruppi e valori degli strati portano sempre il `display` in italiano, così una pagina vecchia
  mostra anche un codice nuovo; i codici delle componenti (`stato`, `stanza`, `metodo`) no.
- Niente testo narrativo (`text`): il validatore lo segnala come avviso (`dom-6`) e lo accettiamo apposta, perché ogni
  testo in più è un posto dove può finire un dato.
- Lo «0 errori» del validatore HL7 non basta: il validatore non controlla né le somme né gli strati, e delle regole
  C4–C13 prende solo pochi casi (8.10). Un pacchetto è buono quando passa anche il nostro controllo C1–C13 (8.6).

**8.2 Codici e indirizzi canonici.** `{B}` è la base: negli esempi `https://cruscotto.prova.invalid/fhir` (un dominio
`.invalid` non può esistere); quella vera è `https://<org>.github.io/cruscotto/fhir` (**decisa da Giovanni**,
domanda 1), con il nome dell'organizzazione che Giovanni dà prima della prova vera (tappa 8); è una costante di
`cruscotto_formato.py`, quindi entra già nella versione di prova (tappa 7) e nelle definizioni che lo strumento pubblica
dal programma installato (12.1): se il nome arriva dopo la tappa 7, quella versione si rifà con il nome prima della
prova vera. Non cambia più dopo la 1.0.0. Sotto la base: `{B}/Measure/<codice>` (9 misure);
`{B}/StructureDefinition/` con i quattro profili (`pacchetto-cruscotto`, `organizzazione-cruscotto`, `luogo-cruscotto`,
`rapporto-cruscotto`); `{B}/CodeSystem/cruscotto` con 21 codici (`appuntamenti`, `minuti-turno`, `minuti-occupati`,
`mezze-giornate`, `mezze-libere`, `interventi`, `da-confermare`, `incassi`, `stanza`; `stato` con `fatto`,
`non-presentato`, `disdetto`, `da-segnare`, `da-fare`; `metodo` con `contanti`, `pos`, `bonifico`, `assegno`, `altro`);
`{B}/CodeSystem/stanza`; i sistemi `{B}/sid/struttura`, `{B}/sid/luogo`, `{B}/sid/rapporto`. Codici standard:
`initial-population`, `measure-population`, `measure-observation`, `cohort`, `continuous-variable`, `prov`, `si`, `min`
(UCUM), `EUR` (`urn:iso:std:iso:4217`). Gli indirizzi canonici sono nomi: FHIR non chiede che si aprano. Sotto `fhir/`
si pubblicano i file con il loro nome e la versione (`Measure-appuntamenti-1.0.0.json`), così più versioni della stessa
misura stanno insieme (8.5), e un `index.html` che li elenca.

**8.3 Misure e divisioni** (file in `esempi/definizioni/`)

| Misura | Tipo | Gruppi (`code`) | Divisione (`id`: componenti) | Punteggio |
|---|---|---|---|---|
| `appuntamenti` | `cohort` | `appuntamenti` | `per-stato`: `stato` | = `count` |
| `appuntamenti-stanze` | `cohort` | `appuntamenti` | `per-stanza-e-stato`: `stanza`, `stato` | = `count` |
| `occupazione-stanze` | `continuous-variable` | `minuti-turno`; `minuti-occupati` | `turno-per-stanza`; `occupati-per-stanza`: `stanza` | minuti (`min`) |
| `mezze-giornate` | `cohort` | `mezze-giornate`; `mezze-libere` | `mezze-per-stanza`; `libere-per-stanza`: `stanza` | = `count` |
| `mezze-prossime` | `cohort` | `mezze-giornate`; `mezze-libere` | nessuna | = `count` |
| `interventi` | `cohort` | `interventi` | `per-stato`: `stato` | = `count` |
| `da-confermare` | `cohort` | `da-confermare` | nessuna | = `count` |
| `incassi` | `continuous-variable` | `incassi` | nessuna | euro (`EUR`) |
| `incassi-metodo` | `continuous-variable` | `incassi` | `per-metodo`: `metodo` | euro (`EUR`) |

Regole: una sola divisione per gruppo, con lo stesso `id` della `Measure` e solo `component` (mai `code` nella
divisione del rapporto, mai `value` nello strato); ogni strato c'è sempre, anche a zero; ogni gruppo ha il suo `code`.

- **`cohort`:** punteggio = conteggio, senza unità. Negli strati solo `count`, senza `measureScore`.
- **`continuous-variable`** (`occupazione-stanze`, `incassi`, `incassi-metodo`): R4 chiede che la `Measure` abbia
  `initial-population` e `measure-population` (qui gli stessi membri); aggiungiamo `measure-observation`, che R4
  permette, per dire cosa si somma (il numero di ogni membro), e `rateAggregation` = «somma delle osservazioni». Nel
  rapporto, nel gruppo e in ogni strato: `initial-population` e
  `measure-population` con lo stesso `count`, e `measureScore` con la stessa unità del gruppo. La
  `measure-observation` nel rapporto non serve.
- **Minuti:** in tutti e due i gruppi i membri sono le mezze giornate con almeno un medico, quindi il conteggio è
  mezze − libere (della misura `mezze-giornate`, stessa stanza e stesso periodo). L'osservazione sono i minuti di turno
  (`minuti-turno`) o i minuti occupati (`minuti-occupati`) di quella mezza giornata; il punteggio è la loro somma.
- **Euro:** il conteggio è il numero dei pagamenti, l'osservazione l'importo di ognuno. Chi scrive mette due decimali
  calcolati dai centesimi interi (`1694.75`), mai `Money`; chi legge non li controlla sul testo e fa le somme in
  centesimi (C10).

**8.4 Identificativi, periodi, ore**
- **Rapporto:** sistema `{B}/sid/rapporto`, valore `<struttura>/<misura>/<tipo>/<inizio>`, con `tipo` fra `giorno`,
  `settimana`, `mese`, `sette-giorni` (`centro-nord/appuntamenti-stanze/settimana/2026-12-07`). Il nome `sette-giorni`
  è rimasto, ma il periodo è di 8 giorni (vedi `period`). L'identificativo resta uguale mentre la settimana in corso
  cresce; fra due rapporti uguali vale quello con la `date` più recente.
- **`status`:** `complete` per i giorni passati e per settimane e mesi finiti; `pending` per il resto: oggi, settimana
  e mese in corso (anche se il loro `period` finisce ieri), `da-confermare`, `mezze-prossime`.
- **`period`:** solo date, fine compresa; settimana dal lunedì, mese dal primo, quelli in corso fino a ieri.
  `mezze-prossime` va da oggi a oggi + 7, cioè **8 giorni: oggi e i 7 dopo**, come lo schermo live
  (`live.GIORNI_AVANTI`); `da-confermare` è il suo giorno.
- **Fuso:** giorni, periodi, ora di fine degli appuntamenti e data dei pagamenti si leggono nell'ora italiana
  (`Europe/Rome`); le ore portano il fuso, `+01:00` o `+02:00`. Chi salva le ore in UTC le porta prima all'ora
  italiana, se no appuntamenti e pagamenti fra mezzanotte e l'una (le due d'estate) finiscono nel giorno prima.
- **`date`:** istante con il fuso (`2026-12-11T10:30:00+01:00`), uguale al `timestamp` del `Bundle` e, con al massimo 2
  minuti di differenza, al `creato` della busta. Gli stati valgono a quell'istante.
- **`Bundle`:** in `meta` solo `profile` = `{B}/StructureDefinition/pacchetto-cruscotto|1.0.0` (niente `lastUpdated`);
  `identifier` con sistema `urn:ietf:rfc:3986` e valore `urn:uuid:` nuovo a ogni invio; i riferimenti portano
  `reference`, `identifier` e `display` (il nome della risorsa).
- **`fullUrl`:** `urn:uuid:` più uuid5 (`NAMESPACE_URL`) del testo `'<system>|<value>'` del primo identificativo della
  risorsa (`{B}/sid/struttura|centro-nord`), quindi stabile da un invio all'altro. Chi legge non ci conta: collega le
  risorse con gli identificativi.

**8.5 Versioni.** La versione del formato è quella del profilo in `Bundle.meta.profile` (`|1.0.0`), che è anche quella
del kit; ogni rapporto cita la sua misura con la versione (`{B}/Measure/appuntamenti|1.0.0`). **1.0.x:** solo parole.
**1.x:** si aggiungono solo misure nuove e codici nuovi: i pacchetti 1.0 restano validi; una pagina 1.0 mostra quello
che conosce, mette il resto in «Altri numeri» e mostra un codice nuovo con il suo `display`. Un gruppo nuovo in una
misura che c'è già non si aggiunge: in R4 un rapporto deve avere tutti i gruppi della sua misura, quindi diventa una
misura nuova (o aspetta la 2.0). Dentro la 1.x una misura cambia versione solo per le parole; la pagina la riconosce
dall'indirizzo più la versione maggiore (`appuntamenti|1.x`) e somma insieme `appuntamenti|1.0.0` e
`appuntamenti|1.1.0`. Il kit tiene tutte le versioni pubblicate delle misure, una per file, con la versione nel nome
(8.2). **2.0:** qualcosa cambia significato o sparisce; la pagina legge il formato attuale e il precedente per sei mesi.
Busta (`cruscotto-busta/1`), elenco (`cruscotto-elenco/1`) e CSV (`cruscotto-csv/1`) hanno un numero loro. Le
definizioni restano `draft` fino alla pubblicazione della 1.0.0.

**8.6 I controlli C1–C13.** Scritti una volta nel kit (`regole.md`, ognuno con un esempio sbagliato) e due volte nel
codice, in Python (`cruscotto_formato.py`: programma e trasmettitore, prima di chiudere la busta) e in JavaScript
(pagina e `controlla.html`, stesso file). Le due versioni girano sugli stessi vettori di prova (gli esempi buoni, i
negativi di 8.10 e casi fatti apposta, come un importo scritto `460` o una stanza «Unità operativa») e danno lo stesso
codice di regola. Il validatore HL7 non controlla né le somme né gli strati (`esempi/negativi/negativo-somme.json`
passa senza errori) e delle regole C4–C13 prende solo pochi casi (8.10): queste regole sono nostre e le rifà la pagina.

| Regola | Cosa controlla | Se non va |
|---|---|---|
| C1 Forma | JSON UTF-8, al massimo 2 MB; `Bundle` `collection` con `identifier` (`urn:uuid`), `timestamp` con il fuso e profilo di un formato conosciuto | pacchetto scartato |
| C2 Risorse | una `Organization`, una `Location`, almeno un `MeasureReport`; nient'altro (un `Patient` dentro: scartato) | pacchetto scartato |
| C3 Campi | solo i campi di 8.1, anche dentro identificativi, riferimenti e codici; in `meta` solo `profile`; niente `id`, `language`, `text`, `contained`, `extension`, `modifierExtension`, `note` | pacchetto scartato |
| C4 Struttura | il codice dell'`Organization` è quello dell'intestazione della busta ed è nell'elenco; `subject` e `reporter` puntano alle risorse del pacchetto | pacchetto scartato |
| C5 Misura | `measure` con versione; la misura si riconosce da indirizzo e versione maggiore (8.5); misura sconosciuta dello stesso formato | rapporto in «Altri numeri», fuori dalle somme |
| C6 Periodo | solo date; forma ammessa per quella misura (8.4); `status` coerente; identificativo coerente con misura, tipo e inizio | rapporto scartato |
| C7 Ora | `date` con il fuso, uguale al `timestamp` del `Bundle` ed entro 2 minuti dal `creato` della busta | rapporto scartato |
| C8 Codici | gruppi, popolazioni e divisioni come nella misura; stati e metodi del `CodeSystem`; ogni strato una volta sola e sempre presente, anche a zero; stanze che cominciano con il codice della struttura; `display` presenti (nei riferimenti, il nome della risorsa); minuti in `min` ed euro in `EUR` | rapporto scartato |
| C9 Somme | strati = gruppo (conteggi, minuti, centesimi); `cohort`: punteggio = conteggio; `measure-population` = `initial-population`; minuti occupati ≤ minuti di turno; libere ≤ mezze; per stanza e periodo, conteggio di `minuti-turno` = conteggio di `minuti-occupati` = mezze − libere; nei giorni passati `da-fare` = 0; i giorni di un periodo sommano al periodo, stato per stato e per gli incassi | rapporto scartato |
| C10 Numeri | conteggi e minuti interi ≥ 0; conteggi fino a 100.000; minuti fino a giorni × 1440 × stanze; euro ≥ 0 con al massimo due decimali, controllati in centesimi: `Math.round(v × 100)` differisce da `v × 100` per meno di 0,001 (in Python con `Decimal`), quindi `460` e `460.00` vanno bene tutti e due; euro fino a 10.000.000; le somme sempre in centesimi interi | rapporto scartato |
| C11 Pubblico | solo le misure di quel file e del livello del pubblico (Reparto: niente incassi) | pacchetto scartato |
| C12 Testi | nomi e `display` da 1 a 40 caratteri fra lettere, anche accentate (Python `str.isalpha()`, JavaScript `/\p{L}/u`), cifre 0–9, spazio e `.,'()/-`; nessun carattere di controllo o di direzione del testo (U+202A–202E, U+2066–2069); niente che sembri un telefono, un'email, un codice fiscale, un IBAN o un orario | pacchetto scartato |
| C13 Doppioni | ogni identificativo e ogni `fullUrl` una volta sola nel pacchetto | rapporto scartato |

Ogni messaggio dice regola, misura, periodo e cosa non torna, in parole: «C9 · Appuntamenti · settimana dal 7/12 · per
stanza: le stanze fanno 52, il totale è 53».

**8.7 Esempio corto** (Centro Nord, oggi alle 10:30; `{B}` è la base, `MP` sta per
`http://terminology.hl7.org/CodeSystem/measure-population`, «…» per parti tolte). Il file intero e valido è
`esempi/Bundle-centro-nord-direzione-oggi.json`.

```json
{"resourceType": "Bundle", "type": "collection", "timestamp": "2026-12-11T10:30:00+01:00",
 "meta": {"profile": ["{B}/StructureDefinition/pacchetto-cruscotto|1.0.0"]},
 "identifier": {"system": "urn:ietf:rfc:3986", "value": "urn:uuid:ce6f955a-8923-5b88-b62d-f1b380e5849c"},
 "entry": [
  {"fullUrl": "urn:uuid:265f57a9-…", "resource": {"resourceType": "Organization", "name": "Centro Nord", …}},
  {"fullUrl": "urn:uuid:0478233d-…", "resource": {"resourceType": "Location", "name": "Centro Nord - sede", …}},
  {"fullUrl": "urn:uuid:55c0e471-…", "resource": {"resourceType": "MeasureReport", "status": "pending", "type": "summary",
   "identifier": [{"system": "{B}/sid/rapporto", "value": "centro-nord/appuntamenti/giorno/2026-12-11"}],
   "measure": "{B}/Measure/appuntamenti|1.0.0",
   "subject": {"reference": "urn:uuid:0478233d-…", "display": "Centro Nord - sede",
               "identifier": {"system": "{B}/sid/luogo", "value": "centro-nord"}},
   "reporter": {"reference": "urn:uuid:265f57a9-…", "display": "Centro Nord",
                "identifier": {"system": "{B}/sid/struttura", "value": "centro-nord"}},
   "date": "2026-12-11T10:30:00+01:00", "period": {"start": "2026-12-11", "end": "2026-12-11"},
   "group": [{"code": {"coding": [{"system": "{B}/CodeSystem/cruscotto", "code": "appuntamenti", "display": "Appuntamenti"}]},
     "population": [{"code": {"coding": [{"system": "MP", "code": "initial-population"}]}, "count": 14}],
     "measureScore": {"value": 14},
     "stratifier": [{"id": "per-stato", "stratum": [
       {"component": [{"code": {"coding": [{"system": "{B}/CodeSystem/cruscotto", "code": "stato"}]},
          "value": {"coding": [{"system": "{B}/CodeSystem/cruscotto", "code": "fatto", "display": "Fatto"}]}}],
        "population": [{"code": {"coding": [{"system": "MP", "code": "initial-population"}]}, "count": 8}]},
       …]}]}]}},
  …]}
```

Gli altri quattro strati hanno la stessa forma: non presentato 1, disdetto 1, da segnare 0, da fare 4 (in tutto 14).
Nello stesso pacchetto ci sono `da-confermare` (lunedì 14/12: 9) e `mezze-prossime` (negli 8 giorni 24 mezze
giornate, 5 libere).

**8.8 Vietato nel pacchetto.** Ogni altra risorsa (`Patient`, `Practitioner`, `Appointment`, `Encounter`, `Slot`, …);
`id`, `language`, `implicitRules`; in `meta` tutto tranne il profilo del `Bundle`; `text`, `note`, `contained`,
`subjectResults`, `evaluatedResource`, estensioni a ogni livello; indirizzi, telefoni, email e ogni altro campo che 8.1
non elenca; codici nella divisione del rapporto (con due codici il validatore 7.0.10 si blocca); due divisioni in un
gruppo; orari di singole visite; nomi di persone; percentuali (le calcola la pagina); identificativi con sistemi
diversi dai nostri.

**8.9 Differenze dagli esempi delle ricerche** (che restano la base e avevano 0 errori). «Oggi» non è più
`appuntamenti-oggi` (quattro stati del Riepilogo live, per stanza e stato) ma la stessa `appuntamenti` dei giorni
passati, nei cinque stati del periodo e solo per stato; esce il codice `in-corso`. Misure nuove: `appuntamenti-stanze`,
`mezze-giornate`, `mezze-prossime`, `interventi`, `da-confermare`, `incassi-metodo`, con i loro codici e divisioni.
L'identificativo del rapporto perde la data di fine. Profili più severi (`text`, `contained`, `extension`,
`modifierExtension`, `link`, `signature` a 0; una divisione per gruppo, senza `code`; `measureScore` obbligatorio) e
due profili nuovi, `organizzazione-cruscotto` e `luogo-cruscotto`; in tutti `id`, `language` e `meta` a 0 (nel
`Bundle` resta solo `meta.profile`, niente `lastUpdated`) ed `extension` a 0 anche dentro i gruppi. Le tre misure
`continuous-variable` hanno `measure-population` e `rateAggregation`; il conteggio dei minuti occupati è quello delle
mezze giornate con almeno un medico. `CodeSystem` e `Measure` hanno `language` = `it`. Base provvisoria `.invalid`,
non più sotto il progetto delle versioni; definizioni `draft`. Restano uguali: `Bundle` `collection`, soggetto
`Location`, `reporter` `Organization`, euro dai centesimi, `urn:uuid` con `identifier`.

**8.10 I file d'esempio e la validazione.** In `esempi/definizioni/` i due `CodeSystem`, le 9 `Measure-<codice>.json`
e le quattro `StructureDefinition`. Pacchetti buoni: `Bundle-centro-nord-direzione-oggi.json` (alle 10:30),
`Bundle-centro-sud-prova-oggi.json` (alle 9:30) e `Bundle-centro-nord-direzione-storico.json` (alle 7:30, 100
rapporti: 40 giorni di `appuntamenti` e 40 di `incassi`, più quattro periodi, due settimane e due mesi, per ciascuna
delle altre cinque misure). In `esempi/negativi/` almeno un file per ogni regola C1–C13, 39 in tutto (C1 2, C2 1,
C3 5, C4 1, C5 1, C6 5, C7 2, C8 6, C9 7, C10 4, C11 2, C12 2, C13 1): i cinque di prima (`negativo-paziente`, con un
`Patient` «Trappola Fittizia», C2; `negativo-due-divisioni`, C8; `negativo-codice-nella-divisione` e
`negativo-testo-narrativo`, C3; `negativo-somme`, con uno strato più 1, C9), i due dei profili nuovi
(`negativo-c3-telefono-della-struttura`, un telefono finto nell'`Organization`; `negativo-c3-descrizione-del-luogo`,
una descrizione nella `Location`) e gli altri, con la regola nel nome (`negativo-c9-libere-oltre-mezze`).
`esempi/negativi/attesi.json` dice per ogni file la regola e il messaggio attesi (basta che il messaggio vero lo
contenga) e i dati della busta che servono a C4, C7 e C11: struttura, livello del pubblico, file e `creato`. Per
esempio `negativo-c11-incassi-a-reparto` è uguale allo storico buono ed è sbagliato solo perché va a un pubblico di
livello Reparto. Li generano `script/crea_esempi.py` e `script/crea_negativi.py`, con numeri finti e seme fisso;
`script/prove.sh` rifà esempi e prove e scrive gli esiti in `esiti/`.

- **Validatore HL7 7.0.10** (`-version 4.0.1 -tx n/a -ig esempi/definizioni`) sui 18 file buoni, definizioni e
  pacchetti: **0 errori** (in questo giro 283 avvisi e 470 note). Avvisi e note sono tutti di tipi attesi: il testo
  narrativo che manca apposta (`dom-6`); il sistema delle stanze, che non ha elenco; `min`, il codice di lingua `it` e
  le espressioni in testo semplice, che senza server dei termini non si controllano (anche il tipo `text/plain`, che il
  validatore non riesce a confrontare con la lista BCP 13); le note dicono lo stesso di `EUR`, più una per ogni
  `display`, perché sono in italiano e il validatore li cerca in inglese (406 note). Con `-language it` queste ultime
  spariscono (provato sui 3 pacchetti: 0 errori, 208 avvisi, 64 note), quindi il kit e `strumenti/valida_fhir.py`
  usano anche `-language it`. Il numero degli avvisi non lo promettiamo: cambia da un giro all'altro.
- Sui negativi il validatore prende solo una parte: 13 file su 39 (16 errori), cioè tutti quelli di C2 e C3 e 7 su 14
  di C1, C7, C8 e C10; nessuno di C4, C5, C6, C9, C11, C12 e C13. Non vede né le somme né gli strati. Su due dà solo
  un avviso, non un errore: `negativo-c4-riferimento-fuori` e `negativo-c1-formato-sconosciuto` (un profilo 2.0.0, che
  il validatore prova a scaricare dalla rete). Per questo nel kit c'è un negativo per regola.
- `fhir.resources` 6.4.0 (Python, R4) legge soltanto: dei 57 file ne scarta uno, `negativo-c1-ora-senza-fuso` (un
  `timestamp` senza fuso), e non conosce i nostri profili e le nostre regole. Gli altri scarti vengono dal validatore
  HL7 e dal nostro controllo.
- **Controllo di riferimento** `script/controlla.py` (C1–C13, solo libreria standard, per chi costruisce): 0 errori e
  0 note sui 3 pacchetti buoni; su tutti i 39 negativi la regola e il messaggio attesi. Prova anche i vettori di C10 e
  C12: 15 importi (fra cui `460` e `460.00`, buoni, e `"460"` scritto come testo, scartato) e 19 testi (fra cui «Unità
  operativa», buono, e uno di 41 caratteri, scartato).

**8.11 Il contesto italiano.** HL7 Italia e il Fascicolo sanitario 2.0 usano FHIR R4, ma per singoli pazienti: il
cruscotto non manda niente al Fascicolo, e non abbiamo trovato profili italiani per numeri aggregati. I decreti DM
7/9/2023 e DM 31/12/2024 li abbiamo letti solo da fonti secondarie (**INCERTO**): non promettiamo conformità a niente.
Codici ufficiali delle strutture, se ci sono, si aggiungeranno come secondo `identifier`.

## 9 · Riservatezza

**Nella prima versione** (solo i numeri del nostro programma, vedi la nota in cima) non ci sono lo strumento del gruppo,
il pubblico Prova, i timbri, l'elenco firmato e i controlli sulla pagina pubblicata (nemmeno `integrity`). Dove qui
sotto se ne parla come di una protezione, quella protezione oggi manca. Restano questi rischi:

- le chiavi dei due collegamenti, Direzione e Reparto, stanno sul PC della clinica, protette da Windows (la tabella qui
  sotto dice che sul PC non ci sono: sarà vero solo con lo strumento del gruppo). Chi usa quel PC con quell'utente può
  mostrare un collegamento e portarselo via: da fuori vede i numeri finché non si cambia la chiave;
- chi riesce a cambiare la pagina pubblicata può prendere la chiave di chi la apre e leggere i numeri. Il programma non
  la controlla, e chi guarda non se ne accorge;
- chi ha un collegamento e anche il permesso di scrivere su GitHub può mettere numeri falsi, e la pagina li mostra.

Le stanze sono «Stanza 1», «Stanza 2»… e il nome non si cambia (decisioni D1, D7 e D16 del piano del passo 2).

**9.1 Chi può attaccare.** Si protegge, in ordine: i pazienti (nessun loro dato esce, nemmeno chiuso); i numeri del
gruppo (solo chi ha il collegamento del suo pubblico); la verità dei numeri (nessuno scrive a nome di una struttura); il
programma della clinica (non rallenta, nessuna porta); i siti del gruppo e il progetto delle versioni (non si toccano).

| Chi | Cosa potrebbe fare | Cosa glielo impedisce | Cosa resta |
|---|---|---|---|
| Un estraneo con un collegamento (inoltrato, foto di uno schermo, cronologia o segnalibri sincronizzati con Google, Apple, Microsoft o Mozilla, un'estensione del browser) | leggere i numeri di quel pubblico, anche nelle buste vecchie della stessa generazione che ha conservato o ritrova (4.2) | non trova nomi né orari; con Reparto non vede incassi; i collegamenti si danno di persona (10.5) | si cambia la chiave (10.6): protegge le buste dopo, non quelle che ha già |
| Chi lavora per GitHub | guardare buste e ore degli invii | buste chiuse, timbrate e riempite a grandezze fisse; invii a orari fissi | l'ora dei caricamenti dice gli orari di apertura e, a mezz'ora, se e da quando il PC è acceso, non il minuto in cui si accende; le riprove dopo un errore di rete escono fuori orario (9.5) |
| Chi ruba il permesso di scrittura di un PC | cancellare le sue buste o rimetterne di vecchie | non firma (non ha il timbro), non legge, non fa eseguire niente (`raw` dà testo); il permesso lo crea l'account delle macchine e scrive solo il suo spazio `dati-N`, mai `cruscotto` (10.1); la pagina ignora buste più vecchie dell'ultima vista | la pagina mostra «ferma»; si revoca |
| Chi ruba un PC di una struttura | ha il database: un problema più grande del cruscotto | sul PC non ci sono chiavi di lettura; timbro e permesso sono protetti da Windows | si tolgono dall'elenco e si revocano (10.7) |
| Chi prende l'account GitHub di Giovanni o lo spazio `cruscotto` | servire per poco tempo (di notte, nel fine settimana) una pagina falsa che lascia nei browser che la aprono un «service worker» (un programma che il browser tiene per un sito): resta anche dopo e ruba le chiavi di quei browser, anche quelle nuove, finché non si toglie; uno spazio `<org>.github.io` con Pages può farlo per tutto l'indirizzo, `/cruscotto/` compreso | nell'organizzazione verifica in due passaggi obbligatoria, nessuna app esterna approvata, permessi classici bloccati, niente spazi e Pages creati dai membri (11.6); strumento in un utente di Windows a parte, con una password sua (14); lista firmata di tutti i file (10.3); a ogni giro i PC controllano commit e attività dello spazio `cruscotto`, spazi dell'organizzazione e pagina come la serve Pages e, se non torna, smettono di mandare (11.3) | le app esterne bloccate non fermano una chiave SSH dell'account di Giovanni: se ce n'è una nell'utente dello sviluppo, un suo programma scrive in `cruscotto` (per questo il passo 1 di 11.6 fa togliere quelle che non usa; 17, punto 10). Un cambio con un commit si scopre al primo giro dopo; uno senza commit (un dominio personalizzato per la pagina, Pages spento o servito da un altro spazio, la pagina rifatta) se è online durante un giro; uno fatto di notte e tolto prima del primo giro non si vede (17, punto 1). Non si impedisce: fermare l'invio è un allarme, non protegge chi ha già aperto la pagina falsa; il rimedio va fatto nell'ordine di 10.7 |
| Chi ruba l'account delle macchine | creare permessi, disturbare gli spazi `dati-N` | verifica in due passaggi; si usa solo nell'utente «Cruscotto»; i permessi che crea vanno approvati da Giovanni; i membri non creano spazi né Pages (11.6) | può solo disturbare gli spazi `dati-N` (la pagina mostra «ferma»): si riprende l'account, si revocano tutti i permessi che ha creato e se ne fanno di nuovi (10.7) |
| Chi può pubblicare una versione del gestionale (nel progetto delle versioni scrivono anche sessioni di sviluppo e lavori automatici) | far arrivare allo strumento, con l'aggiornamento automatico, un programma cambiato che prende timbro del gruppo, chiavi e permesso dello strumento | nell'utente «Cruscotto» Configura → Aggiornamenti resta vuoto: lo strumento si aggiorna solo con un Setup che Giovanni sceglie dopo aver letto le novità (11.6) | un Setup cambiato installato a mano passa lo stesso |
| Un programma di un altro utente dello stesso PC, mentre lo strumento è aperto | chiamare 127.0.0.1, che è di tutti gli utenti del PC: dalla 1.12.10 da lì si è «il PC principale», senza password, e senza altro leggerebbe i collegamenti, farebbe «Salva una copia», firmerebbe elenchi e pubblicherebbe | nel ruolo `gruppo` il gestionale chiede la password dello strumento per tutte le pagine, anche da 127.0.0.1, Configura compresa: una richiesta senza sessione valida è rifiutata, anche un POST senza `Origin`, cioè una richiesta che cambia qualcosa e non dice da quale pagina arriva, come quelle di un programma che non è il browser (14); in più, come igiene, niente avvio con Windows e «Esci» a lavoro finito (11.6, passo 5) | la password chiude la porta, non i file: da un utente amministratore si prendono i file dell'altro utente (11.6, passo 3; 17, punto 10) |
| Un programma o un assistente che gira nell'utente di Windows dello strumento | prendere timbro del gruppo, chiavi dei pubblici e permesso dello strumento: legge tutti i numeri e firma elenchi che sembrano giusti | lo strumento ha un utente di Windows solo per lui, con password, dove non girano Claude Code, gh, il browser di tutti i giorni e i programmi di sviluppo (14) | DPAPI protegge dagli altri utenti, non dagli altri programmi dello stesso utente: se succede, non si scopre. E l'utente a parte non protegge da un programma a cui, nell'altro utente, dai i permessi di amministratore: lì approva solo installazioni che conosci |
| Il fornitore di un altro gestionale | mandare per errore un dato di un paziente | trasmettitore e pagina scartano tutto quello che non è nella lista (C1–C13) | i nomi delle stanze li sceglie lui, dentro le regole di C12 |
| Un errore nel nostro programma | mettere un nome nel pacchetto | si copiano solo numeri da campi elencati; poi C1–C13; poi le prove con nomi trappola | — |
| Chi guarda l'ora dei caricamenti | capire quando succede qualcosa in clinica | si manda sempre, a orari fissi (7:30, 8:00, 8:30…), anche se niente cambia; mai «2 minuti dopo l'avvio» (11.3) | l'ora dei caricamenti dice gli orari di apertura e, a mezz'ora, se e da quando il PC è acceso, non il minuto in cui si accende; le riprove dopo un errore di rete escono fuori orario, e un «Manda adesso» fuori orario si vede |

**9.2 La lista dei permessi, a quattro strati.** 1) *Costruzione*: il catalogo (sezione 7) dice campo per campo cosa si
copia; il codice non scorre mai «tutti i campi» di un risultato e non legge mai pazienti, note o testi; gli unici testi
sono i nomi sul cruscotto di struttura e stanze. 2) *Forma*: le risorse le scrive il nostro codice, sempre le stesse
tre. 3) *Controllo prima della busta* (C1–C13): se qualcosa non va quel pacchetto non parte e Configura dice «Un
pacchetto non è partito perché conteneva un dato non permesso (un campo che non è nella lista). Avvisa Giovanni.»
4) *Controllo nella pagina*: solo i campi conosciuti, sempre come testo. Sopra tutto, le prove con nomi trappola (15).

**9.3 Cosa non esce mai.** Dati dei pazienti, qualsiasi campo; singoli appuntamenti; orari di singole visite e la linea
delle visite del Riepilogo live; testi liberi (note, appunti, attività, documenti, messaggi, motivi delle chiusure,
notifiche); lista d'attesa; registro delle modifiche; medici (nella prima versione anche i conteggi); personale;
impostazioni e segreti; indirizzo, telefono ed email delle strutture; tariffari; file. Gli appuntamenti pagati dati da
`cassa.incassi` e `cassa.riepilogo_mese` (`pagati`) servono solo a contare e non escono dalla funzione che conta.

**9.4 Numeri piccoli: la regola e perché** (**decisa da Giovanni**, domanda 5)
- **Il problema.** Un numero piccolo fa riconoscere una persona se chi guarda sa già qualcosa e il numero aggiunge
  un'informazione delicata: «so che il mio vicino aveva appuntamento lì oggi, e oggi c'è un solo non presentato».
- **Una soglia qui protegge poco.** Mandiamo giorni, settimane e mesi esatti: una casella nascosta sotto 3 si ricava
  sottraendo (la settimana meno gli altri giorni, o la settimana di oggi meno quella di ieri). E in una clinica con
  poche stanze quasi ogni casella sta sotto 3 o 5: il cruscotto diventerebbe vuoto.
- **La regola: togliere quello che fa riconoscere qualcuno, non i numeri.**
  1. Nessuna riga per persona o appuntamento, nessun orario di singole visite, nessun testo libero, niente «In diretta».
  2. Il giorno è l'unità più piccola; durante la giornata solo i numeri della struttura per stato, da confermare e
     mezze giornate libere degli 8 giorni da oggi (oggi e i 7 dopo) in totale. Dove lavora un solo medico, questi
     numeri dicono come procede la sua giornata e le mezze giornate libere sono le sue assenze: Giovanni ha deciso che
     va bene per tutte le strutture (domanda 4).
  3. Stanze solo per settimane e mesi contati fino a ieri, ricalcolati una volta al giorno: la differenza fra due
     giorni dà al massimo i numeri di una stanza in un giorno finito, e lo accettiamo.
  4. Ogni stanza ha un «nome sul cruscotto», perché un nome può rivelare una specialità o un tipo di esame (il
     programma nasce con una «Sala endoscopia»): parte neutro, «Stanza 1», «Stanza 2»… (assegnati una volta in ordine
     di id e salvati), e si cambia in Configura, che non lascia salvare un nome che C12 scarterebbe e dice perché.
  5. Niente divisioni che dicono qualcosa sulla salute (prestazione, tipo di visita, specialità), niente medici.
  6. Sala operatoria: solo i totali della struttura, per settimana e mese.
  7. Soldi: solo Direzione e Prova; per giorno totale e numero dei pagamenti, per metodo solo settimana e mese, niente
     incassi di oggi. **Il rischio, detto giusto:** chi ha il collegamento della Direzione e sa chi è venuto in un
     giorno con pochi pagamenti può ricavare quanto ha pagato e, dal prezzo, spesso quale prestazione; anche per metodo
     una settimana può avere un solo pagamento. Giovanni ha deciso che va bene così (domanda 3).
  8. La crescita (25/12/2026): per ogni struttura escono anche i totali di 25 mesi finiti, del mese in corso e di 13
     settimane: appuntamenti per stato, minuti di turno e occupati, giorni aperti e, solo per la Direzione, quanto è
     stato incassato e in quanti pagamenti. Ogni periodo porta anche gli stessi numeri del periodo prima e di un anno
     prima, stanze comprese; degli incassi solo il totale. **Il rischio che cambia, detto giusto:** chi ha un
     collegamento vede, oltre ai giorni dal primo del mese scorso a ieri, due anni di totali per mese, e li trova tutti
     in una busta sola. Un mese, una settimana o una stanza con pochi appuntamenti o pochi pagamenti può far riconoscere
     una persona anche un anno o due dopo. Dove lavora un medico solo, i totali dicono quanto ha lavorato lui, mese per
     mese, per due anni e, nel collegamento della Direzione, quanto ha incassato la struttura. Giovanni ha chiesto la
     crescita; quanti mesi escono è una **scelta nostra**.
- **Alternativa, scartata da Giovanni** (domanda 5): soglia 3, con i numeri da 1 a 2 di stati, stanze e metodi uniti in
  «altri» perché le somme restino giuste; circa una giornata e una versione 1.1 del formato, per poca protezione.
  Prima dell'accensione chi segue la privacy nel gruppo, che Giovanni indica, legge la sezione 9.

**9.5 Cosa si vede da fuori.** Gli spazi su GitHub sono pubblici: si vedono i nomi di organizzazione, spazi e file
(struttura, pubblico, oggi o storico), l'ora di ogni caricamento (che dice gli orari di apertura e, a mezz'ora, se e
da quando il PC è acceso, non il minuto in cui si accende; le riprove dopo un errore di rete escono fuori orario), la
grandezza delle buste e l'elenco (codici, stati, timbri e lucchetti, indirizzi dei dati, la lista dei file dello
spazio `cruscotto` con i loro codici di controllo; **nessun nome**). Nessun numero. Le buste sono riempite con
spazi fino a grandezze fisse (10.2): la grandezza dice al più, all'ingrosso, quante stanze ha una struttura, non
quando un numero passa da 9 a 10. Per questo nomi e codici neutri (proposta: strutture `s1`, `s2`, spazi `dati-1`,
`dati-2`; negli esempi `centro-nord` per farci capire) e caricamenti con autore «Cruscotto» e un messaggio fisso.
Negli eventi pubblici di GitHub chi carica negli spazi `dati-N` è l'account delle macchine (10.1), mai Giovanni;
nello spazio `cruscotto` compare l'account di Giovanni, perché il permesso dello strumento è suo. Lo spazio dati
tiene solo l'ultimo invio, ma le buste vecchie possono restare in copie e archivi (4.2), e chi ha la chiave di una
generazione le apre tutte.

**9.6 «Vedi cosa viene mandato».** In Configura → Cruscotto online, per ogni pubblico: una tabella leggibile di quello
che partirebbe adesso (misure, numeri, nomi che escono) e il pulsante «Scarica il pacchetto» (il JSON FHIR prima della
busta). Sopra: «Questo è tutto quello che esce dal PC, prima di essere chiuso nella busta. Non parte nient'altro.»

**9.7 La pagina non deve far uscire la chiave**
- Niente da fuori: niente script, caratteri, immagini o statistiche da altri siti; niente collegamenti verso l'esterno.
- CSP in un `<meta>` prima di ogni script: `default-src 'none'; script-src 'self'; style-src 'self'; img-src 'self';
  font-src 'self'; connect-src https://raw.githubusercontent.com; worker-src 'none'; base-uri 'none';
  form-action 'none'; require-trusted-types-for 'script'; trusted-types 'none'`; in più
  `<meta name="referrer" content="no-referrer">`. Senza `worker-src 'none'` per i service worker varrebbe
  `script-src 'self'`, e uno dello stesso sito sarebbe permesso.
- Disegno solo con `textContent`, `createElement` e `createElementNS` (barre in SVG; larghezze con `element.style.width`
  o `style.setProperty`, che la CSP lascia fare; mai `setAttribute('style', …)` né `style.cssText`). Mai `innerHTML`,
  `outerHTML`, `insertAdjacentHTML`, `document.write`, `eval`, `Function`.
- Script e stile in file a parte con `integrity`; il codice di controllo (sha256) di ogni file dello spazio
  `cruscotto`, pagina compresa, sta nella lista firmata dell'elenco (10.3). Un file vuoto `.nojekyll` fa servire i file
  così come sono. Niente
  service worker; dentro un riquadro la pagina si ferma.
- All'apertura, prima di leggere la chiave, la pagina guarda se per il sito c'è un service worker registrato
  (`navigator.serviceWorker.getRegistrations()`) o uno che la controlla (`navigator.serviceWorker.controller`): se sì,
  li toglie, **non usa la chiave** e mostra il messaggio di 6.5. Aiuta poco: se un service worker falso comanda già la
  pagina, il nostro codice non parte nemmeno. La difesa vera è che nessuno cambi i file dello spazio `cruscotto` e che,
  se succede, i PC se ne accorgano (11.3): un cambio con un commit si scopre al primo giro dopo, dalla storia dei
  caricamenti; uno senza commit se è online durante un giro, perché i PC controllano anche la pagina come la serve
  Pages; uno fatto di notte e tolto prima del primo giro non si vede (17, punto 1).
- La chiave si legge da `location.hash` una volta e si importa in WebCrypto come non esportabile; mai nella pagina, in
  `localStorage`, nella console o nei messaggi d'errore. Resta nell'indirizzo (**scelta nostra**): segnalibri e
  schermi in ufficio si riaprono da soli. Aprendo la pagina il pezzo dopo il `#` non va al sito, ma resta nella
  cronologia e nei segnalibri del browser, e le estensioni lo possono leggere: per questo i consigli di 10.5.
- I permessi dei PC li crea l'account delle macchine, con scrittura solo negli spazi `dati-N`, mai in `cruscotto`; non
  hanno il diritto «Workflows», e Pages c'è solo su `cruscotto` (più lo spazio della cura di 10.7, finché serve; i PC lo
  controllano a ogni giro, 11.3): chi ruba un permesso dei PC non aggiunge automatismi né pagine, e non tocca mai la
  pagina.

## 10 · Busta, chiavi e timbri

**10.1 Gli oggetti** (in parole semplici nella tabella della sezione 5)
- **Chiave di lettura e lucchetto:** una coppia P-256 per pubblico, con una «generazione» (1, 2, 3…) che cresce a ogni
  cambio. Nel codice il lucchetto si chiama `chiave_pubblica`: `LUCCHETTO` in `app.py` è già il blocco che mette in
  fila i salvataggi.
- **Timbri:** coppie P-384 per firmare. Uno per ogni PC che manda (due strutture nello stesso programma usano lo
  stesso): la metà segreta nasce sul PC all'attivazione e non lo lascia mai, quella pubblica va in `timbro.json` nel
  suo spazio dati e nell'elenco. Uno del gruppo: la metà segreta sul PC di Giovanni e nella copia, quella pubblica in un
  `<meta>` di `index.html` e su ogni PC che manda, salvata all'attivazione dopo il controllo al telefono.
- **Impronta:** SHA-256 dei byte DER della chiave pubblica (SubjectPublicKeyInfo); i primi 20 caratteri del base32
  RFC 4648 (A–Z e 2–7, maiuscole, senza `=`), cioè i primi 100 bit, in gruppi di 4 separati da `-`
  (`K7QF-2M4D-HV3A-PZ6R-T5LC`).
- **Permessi di scrittura:** token GitHub «a grana fine» per un solo spazio, con «Contents: Read and write» (più
  «Metadata: Read», che GitHub mette da solo), scadenza un anno, promemoria 30 giorni prima; quello dello strumento ha
  in più «Pages: Read», per controllare le impostazioni di Pages (14). Quelli dei PC (uno per spazio `dati-N`) li crea
  l'**account delle macchine** (**scelta nostra**): un secondo account GitHub, con un nome neutro, membro
  dell'organizzazione, con verifica in due passaggi e scrittura solo sugli spazi `dati-N`, mai su `cruscotto`, usato
  solo nell'utente di Windows dello strumento (11.6). Così il nome di Giovanni non compare negli invii pubblici, e un
  clic sbagliato («All repositories») non dà mai a un permesso dei PC la scrittura sulla pagina. Le regole di GitHub
  permettono un account «macchina» gratuito per persona, usato solo per lavori automatici. I permessi che crea vanno
  approvati da Giovanni, proprietario dell'organizzazione (11.6). Il permesso dello strumento resta di Giovanni, solo
  per `cruscotto`: è suo, quindi non va approvato.

**10.2 La busta**

```
{ "intestazione": "<base64url del JSON qui sotto>",
  "sigillo":      "<base64url: chiave usa-e-getta (65 byte) + testo cifrato AES-256-GCM + tag (16 byte)>",
  "firma":        "<base64url: 96 byte r‖s, ECDSA P-384/SHA-384 sul testo «intestazione.sigillo»>" }

intestazione = { "formato": "cruscotto-busta/1", "struttura": "centro-nord", "pubblico": "direzione",
                 "generazione": 1, "file": "oggi", "creato": "2026-12-11T10:30:00+01:00",
                 "prossimo": "2026-12-11T11:00:00+01:00", "fine_giornata": "2026-12-11T19:30:00+01:00",
                 "elenco": 7 }
```

`file` è `oggi` o `storico`; `fine_giornata` c'è solo in «oggi»; `elenco` è la versione dell'elenco usata, che
serve anche alla pagina per riconoscere un elenco vecchio (10.3); `prossimo` e `fine_giornata` come in 11.3. Al
massimo 4 KB di intestazione e 2 MB di pacchetto, contati prima del riempimento. **Riempimento** (fa parte del
formato `cruscotto-busta/1`): prima di chiudere, il pacchetto JSON si allunga con spazi fino al multiplo di 4096
byte («oggi») o di 65.536 byte («storico»); chi apre toglie gli spazi in fondo (il JSON resta valido anche con gli
spazi). Così la grandezza della busta non dice quando un numero passa da 9 a 10. Una busta con il pacchetto non
riempito al multiplo giusto non è valida. La pagina, in quest'ordine: verifica la firma con il timbro della struttura
preso dall'elenco; controlla struttura, pubblico, generazione e file; ignora una busta più vecchia dell'ultima vista;
segnala una «dal futuro» di più di 10 minuti, la mostra ma non la salva mai come ultima vista (così non blocca le
buste dopo, 6.5); apre il sigillo, controlla il riempimento e toglie gli spazi in fondo; fa C1–C13.

**10.3 L'elenco del gruppo.** Forma `{"contenuto": "<base64url del JSON>", "firma": "<base64url di r‖s>"}`, al
massimo 256 KB. La firma è del timbro del gruppo: ECDSA P-384 con SHA-384, r‖s di 96 byte, fatta sui byte ASCII del
testo di `contenuto` così com'è scritto (mai sul JSON decodificato o riscritto); base64url sempre senza `=`:

```
{ "formato": "cruscotto-elenco/1", "versione": 7, "creato": "2026-12-14T09:00:00+01:00",
  "gruppo":    {"timbro": "<SPKI base64url>"},
  "pubblici":  [{"codice": "direzione", "nome": "Direzione", "livello": "direzione", "generazione": 1,
                 "chiave_pubblica": "<65 byte base64url>"}, …],
  "strutture": [{"codice": "centro-nord", "stato": "in-servizio", "timbro": "<SPKI base64url>",
                 "dati": "https://raw.githubusercontent.com/<org>/dati-1/main/centro-nord/",
                 "pubblici": ["direzione", "reparto", "prova"]}, …],
  "file":      {"index.html": "<sha256>", ".nojekyll": "<sha256>", "README.md": "<sha256>",
                "fhir/Measure-appuntamenti-1.0.0.json": "<sha256>", "kit/LEGGIMI.md": "<sha256>", …},
  "ritmo_oggi_minuti": 30 }
```

`livello` è `direzione` (tutto) o `reparto` (niente incassi); Prova ha livello `direzione`. `stato` è `in-prova` (manda
solo a Prova), `in-servizio` o `spenta` (non manda). `file` elenca **tutti** i file dello spazio `cruscotto` tranne
`elenco.json` (pagina, `.nojekyll`, `fhir/`, `kit/`, README), ognuno con lo sha256 dei suoi byte in esadecimale
minuscolo (64 caratteri). Ogni caricamento dello strumento è **un commit solo** con i file e un elenco nuovo
(versione + 1): file nuovi ed elenco nuovo arrivano insieme (**scelta nostra**). I PC rileggono l'elenco a ogni giro
e lo accettano solo se è firmato dal timbro del gruppo salvato all'attivazione, se la versione non è più bassa di
quella già vista e se pesa meno di 256 KB; controllano anche che l'albero dello spazio sia uguale a `file` (11.3);
non eseguono mai niente di quello che scaricano. La pagina fa gli stessi controlli con il timbro del gruppo del suo
`<meta>` e in più rifiuta un elenco più vecchio di quello citato da una busta valida (campo `elenco`, 10.2) o di
quello che serve alla generazione del collegamento, perché su un browser senza dati non sa qual è il più nuovo (6.5).
Prima di rifiutarlo lo rilegge senza la memoria del browser, ogni minuto per circa 10 minuti, perché `raw` può dare
ancora quello vecchio: lo fa anche a pagina aperta, quando una busta cita un elenco più nuovo del suo (6.5).

Solo per il rimedio di 10.7 l'elenco può avere anche il campo facoltativo `cura` (**scelta nostra**):
`"cura": {"spazio": "<org>.github.io", "file": {"sw.js": "<sha256>"}, "fino": "2027-01-31"}`. Lo scrive lo strumento,
con un campo nascosto di «Pubblica» che Giovanni usa solo seguendo 10.7 con chi costruisce: non è una funzione per la
segreteria. Fino al giorno di `fino` compreso i PC accettano quello spazio, con Pages, se contiene **solo** quei file
con quei codici di controllo, in ogni ramo e come li serve Pages (11.3); lo spazio della cura si crea senza README, e
solo dopo la «Pubblica» con il campo `cura`. Dopo quel giorno lo spazio non deve più esserci, e se c'è non torna (11.3):
per questo si toglie l'ultimo giorno di `fino`, la sera dopo l'ultimo giro dei PC. Per tenerlo di più, prima si sposta
la data con «Pubblica»; tolto lo spazio, «Pubblica» toglie il campo `cura`. Il rischio che resta: solo il timbro del
gruppo scrive l'elenco, ma per qualche settimana c'è uno spazio con Pages su tutto l'indirizzo, e un cambio lì fatto di
notte e tolto prima del giro non si vede, come in 17, punto 1.

**10.4 Gli algoritmi.** Per chiudere: HPKE (RFC 9180), modo base, DHKEM(P-256, HKDF-SHA256), HKDF-SHA256,
AES-256-GCM; nel browser con i pezzi di WebCrypto (circa 40 righe nostre), in Python con `hpke.Suite(KEM.P256,
KDF.HKDF_SHA256, AEAD.AES_256_GCM)` di `cryptography` (dà i 65 byte della chiave usa-e-getta e poi il testo cifrato).
I dettagli da rispettare alla lettera, perché Python e browser si capiscano:
- `info` di HPKE = esattamente i byte che si ottengono decodificando il base64url di `intestazione`: mai il testo
  base64url, mai il JSON riscritto. Se l'intestazione cambia di un carattere, la busta non si apre.
- AAD vuoto; un solo messaggio per busta (numero di sequenza 0); sigillo = enc (65 byte, punto non compresso) ‖
  testo cifrato ‖ tag GCM di 16 byte. Prima di chiudere, il pacchetto si riempie di spazi (10.2).
- `k` nel collegamento = la metà segreta come intero di 32 byte con gli zeri davanti, quindi sempre 43 caratteri;
  `chiave_pubblica` = 0x04 ‖ X ‖ Y. Nel browser la coppia si importa come JWK `{kty: 'EC', crv: 'P-256', x, y, d}`
  con `importKey('jwk', …, {name: 'ECDH', namedCurve: 'P-256'}, false, ['deriveBits'])`. HPKE usa anche un Extract da
  solo (per `info_hash`), cioè un HMAC SHA-256 con il sale come chiave, e WebCrypto non accetta una chiave HMAC
  vuota: il sale vuoto di Extract si passa come 32 byte a zero, che per l'RFC 5869 dà lo stesso risultato. HKDF lo
  accetta anche vuoto.
- Per timbrare: ECDSA P-384 con SHA-384, firma r‖s di 96 byte, con r e s interi di 48 byte e gli zeri davanti
  (Python la dà in DER: si converte con `decode_dss_signature` e `to_bytes(48, 'big')`).

Copia di sicurezza: PBKDF2-HMAC-SHA256 con 600.000 giri, poi AES-256-GCM. La password la **crea lo strumento** (per
esempio 6 gruppi di 4 lettere e cifre, senza caratteri che si confondono come 0 e O), si mostra una volta e si
scrive su un foglio che sta in un posto diverso dalla chiavetta: con una password così i 600.000 giri bastano.
Scrittura: base64url senza `=`. **Niente compressione nella 1.0**: pacchetti sotto il MB (11.2), meno lavoro per i
fornitori, e la grandezza della busta dice meno sui numeri. Libreria: `cryptography>=51.0.1,<52`.

**Provato** nella forma di questo progetto (elenco firmato, `#p=…&k=` di 43 caratteri, chiave pubblica presa
dall'elenco, timbri SPKI), con `cryptography` 50.0.1 e 51.0.1: Python chiude e timbra, il codice WebCrypto (provato
in Node) verifica e apre, e rifiuta un carattere cambiato, il timbro di un'altra struttura, la chiave di un altro
pubblico. Con il riempimento (`script/busta/`, esiti in `esiti/busta.txt`): «oggi» passa da 7.120 byte a 8.192
(2 × 4096), «storico» da 274.941 a 327.680 (5 × 65.536), e chi apre ritrova lo stesso pacchetto; con «da confermare»
da 9 a 10 il pacchetto cresce di 2 byte e la busta resta di 11.524 byte. Sono rifiutate anche una busta senza
riempimento, una con il sigillo o l'intestazione cambiati e rifirmati, una busta buona aperta con il collegamento
Reparto. L'elenco con `file` (20 file) si verifica; uno con `pagina` al posto di `file` è rifiutato. Il controllo
dell'albero (un file in più, uno in meno o uno cambiato danno l'allarme) è provato solo su una cartella del PC, non
ancora su GitHub; il codice della pagina solo in Node 22, non ancora in un browser. Valori di prova: `test-vectors.json`
del CFRG (`https://raw.githubusercontent.com/cfrg/draft-irtf-cfrg-hpke/master/test-vectors.json`, sha256
`61fc662f01996cd06d713dacf5e133167bd309a1f329442d53f1e21a47b3ede6`), con un vettore per la nostra combinazione
(modo 0, kem 0x0010, kdf 0x0001, aead 0x0002; l'appendice dell'RFC 9180 non ce l'ha): 257 testi cifrati, tutti
aperti da una HPKE in JavaScript sopra WebCrypto. Quei testi hanno un AAD, che la libreria Python non accetta:
servono alla pagina, il cui codice HPKE deve quindi accettare un AAD (nella busta resta vuoto). Python si prova con
i valori fissi nostri, fatti in Python e aperti dalla pagina.

**10.5 Il collegamento.** `https://<org>.github.io/cruscotto/#p=direzione.1&k=<43 caratteri>`: `p` è il
pubblico con la generazione, `k` la chiave (32 byte). WebCrypto non importa i soli 32 byte segreti: la pagina prende la
metà pubblica (`chiave_pubblica`) dall'elenco firmato e importa la coppia come JWK non esportabile; così collegamento e
QR restano corti. **Il collegamento è la chiave:** chi lo ha, vede; non si inoltra, e anche la foto di un QR è una
chiave. Aprendo la pagina, il pezzo dopo il `#` non viene mandato al sito: GitHub non lo vede. Però resta nella
cronologia e nei segnalibri del browser, che se sono sincronizzati (Google, Apple, Microsoft o Mozilla, che fa
Firefox) finiscono sui loro server; le estensioni del browser con il permesso sulle schede lo leggono; sugli schermi in
ufficio si legge nella barra degli indirizzi e nelle foto dello schermo. Togliere il `#` dopo l'apertura non basta: la
riga con la chiave resta nella cronologia. Le chiavi stanno anche nello strumento di Giovanni e nella copia su
chiavetta, per rifare collegamenti e QR. Per questo (guida e 11.6) i collegamenti si danno **di persona**, inquadrando
il QR sullo schermo dello strumento, mai per email o chat; sui dispositivi che lo aprono, meglio cronologia e segnalibri
non sincronizzati; per uno schermo in ufficio, un profilo del browser senza sincronizzazione e senza estensioni, a tutto
schermo. La chiave **resta nel collegamento** (**scelta nostra**): schermi e segnalibri si riaprono da soli. Salvarla
nel browser (IndexedDB, come chiave WebCrypto non esportabile) e togliere il `#` si può aggiungere dopo, ma ogni
dispositivo andrebbe attivato a mano.

**10.6 Come si cambia una chiave**
- **Chiave di un pubblico** (ogni 12 mesi, **scelta nostra**; quando chi ha il collegamento cambia ruolo, o se
  scappa; circa 10 minuti nello strumento, più la consegna di persona a ognuno): «Cambia la chiave» nello strumento
  pubblica l'elenco e mostra collegamento e QR nuovi solo quando `raw` dà già l'elenco nuovo (6.5); Giovanni li dà di
  persona a chi deve averli (10.5). Ogni PC, al primo giro dopo l'elenco nuovo, rimanda «oggi» e
  anche lo storico e rifà da zero l'albero del suo spazio (11.3): nella finestra di invio, entro circa 40 minuti
  tutti e due i file sono chiusi con il lucchetto nuovo e i collegamenti vecchi dicono «sostituito». Il cambio
  protegge le buste future, non quelle già scaricate: chi ha la chiave di una generazione apre tutte le buste di
  quella generazione, anche vecchie, se qualcuno le ha conservate o le ritrova in copie e archivi (4.2). Con 12
  mesi, un collegamento che scappa all'undicesimo mese apre anche gli undici mesi prima, per chi li ha conservati
  (solo numeri aggregati); con 3 mesi si apre meno storia, ma i collegamenti vanno ridistribuiti quattro volte
  l'anno.
- **Timbro di una struttura** (PC nuovo, Windows reinstallato, database su un altro PC o utente, sospetto di furto):
  «Crea un timbro nuovo» in Configura; al telefono chi sta al PC legge l'impronta e Giovanni la confronta, tutti i 20
  caratteri, con lo strumento; poi «Conferma il timbro».
- **Permesso di scrittura:** si revoca su GitHub e se ne crea uno nuovo (per un PC lo crea l'account delle macchine e
  Giovanni lo approva, 11.6); si incolla in Configura o nello strumento e poi si cancella dagli appunti di Windows
  (come, in 11.6, «Collegamenti»).
- **Timbro del gruppo** (copia rubata con la password, o persa senza copie; circa un'ora più 10 minuti per struttura):
  timbro nuovo, pagina con il `<meta>` nuovo, impronta nuova su ogni PC controllata al telefono, chiavi dei pubblici
  nuove.
- **Pagina nuova:** come ogni caricamento dello strumento, un commit solo con i file nuovi e l'elenco nuovo che
  ne porta i codici di controllo (sha256, 10.3): arrivano insieme, e i PC trovano sempre file ed elenco d'accordo.

**10.7 Perdite e furti**

| Cosa succede | Cosa si fa | Quanto è grave |
|---|---|---|
| Un collegamento è arrivato alla persona sbagliata, o è perso un telefono con il collegamento | si cambia la chiave di quel pubblico (10.6) | ha visto numeri aggregati fino al cambio, e apre anche le buste vecchie della stessa generazione che ha potuto scaricare o ritrovare (4.2) |
| PC di una struttura rubato | si toglie il suo timbro dall'elenco, si revoca il permesso | per il cruscotto basso: lì non ci sono chiavi di lettura; il problema vero è il database |
| Copia del database finita fuori | niente: timbro e permesso non si leggono fuori da quel PC e quell'utente | — |
| Chiavetta con la copia rubata, senza password | con la password creata dallo strumento resta chiusa; per prudenza si cambiano le chiavi dei pubblici | basso |
| Chiavetta e password rubate insieme | timbro del gruppo nuovo (10.6) | alto finché non è fatto: si possono firmare elenchi falsi |
| PC di Giovanni perso o rotto | gestionale su un PC nuovo, «Riprendi da una copia», poi chiavi dei pubblici nuove | medio |
| Copia e PC persi insieme | il cruscotto continua com'è, ma non si cambia niente: timbro del gruppo nuovo | medio |
| Permesso di scrittura di un PC rubato | si revoca e se ne fa un altro (10.6) | basso: solo disturbo, perché scrive solo nel suo spazio `dati-N` e mai nella pagina (10.1) |
| Account delle macchine rubato | si riprende l'account, si revocano tutti i permessi che ha creato e se ne fanno di nuovi (10.6) | basso: con la creazione di spazi e Pages tolta ai membri (11.6) può solo disturbare gli spazi `dati-N` |
| Account GitHub di Giovanni violato, o file cambiati nello spazio `cruscotto`, o una pagina servita da Pages diversa da quella firmata (i PC smettono di mandare e lo segnalano, 11.3) | in quest'ordine: 1) si riprende l'account e si rimettono le impostazioni di Pages (sorgente `main` e `/`, nessun dominio); 2) si rimette la pagina giusta con «Pubblica» dello strumento, con i file `.js` con nomi nuovi; 3) a ogni indirizzo di script usato dall'attaccante (lo dicono i commit e le attività degli spazi, 11.3) si mette, con quel nome, il file della cura (`sw.js`), che all'installazione chiama `self.skipWaiting()` e all'attivazione chiama `self.registration.unregister()` e poi ricarica le schede aperte (`clients.matchAll()`, `client.navigate(client.url)`): dentro `cruscotto` con «Pubblica»; in uno spazio `<org>.github.io`: prima «Pubblica» scrive nell'elenco il campo `cura` (10.3), con la data di fine qualche settimana dopo, poi si crea lo spazio, da solo e senza README, che resta nelle mani di Giovanni finché serve; 4) chi ha aperto la pagina chiude tutte le schede del sito e ne cancella dati e file nella cache; 5) **solo dopo** si danno le chiavi nuove di tutti i pubblici («Cambia la chiave»), se no vanno anche quelle all'attaccante. Lo spazio della cura si toglie l'ultimo giorno di `fino`, la sera dopo l'ultimo giro dei PC: tolto prima, il suo `sw.js` dà 404 e il service worker dell'attaccante resta; se c'è ancora il giorno dopo, i PC vanno in allarme (10.3). Per tenerlo di più, prima si sposta la data con «Pubblica»; tolto lo spazio, «Pubblica» toglie il campo `cura`. Ogni passo con lo strumento finisce con «Pubblica»: al primo giro che trova l'elenco nuovo e un controllo che torna i PC ripartono da soli, e con il campo `cura` continuano a mandare anche mentre lo spazio della cura c'è (11.3). Nella prima versione gli indirizzi degli script estranei li cerca Giovanni con chi costruisce, con il file della cura pronto (tappa 3) e provato (15); la funzione «Ripara dopo un attacco», che lo fa da sola, arriva dopo (16) | alto per chi ha aperto la pagina falsa: le sue chiavi sono perse |
| La pagina trova un service worker estraneo (6.5), o i PC trovano uno spazio `<org>.github.io` o Pages dove non deve esserci | come la riga sopra, nello stesso ordine; uno spazio `<org>.github.io` dell'attaccante si cancella (la sua storia, con i suoi caricamenti, non tornerebbe mai, 11.3) e, dopo la «Pubblica» con il campo `cura`, si rifà con il solo file della cura (10.3): resta fino all'ultimo giorno di `fino` e quella sera, dopo l'ultimo giro, si toglie; le Pages in più su altri spazi si tolgono subito, prima di «Pubblica» (un service worker di un altro spazio non arriva a `/cruscotto/`) | alto per i browser che lo avevano |
| I PC sono fermi per un allarme, ma «Controlla» dello strumento dice che ora tutto torna e fra i caricamenti che mostra non ce n'è nessuno che Giovanni non conosce (Pages in ritardo oltre i 60 minuti, un guasto di GitHub) | «Pubblica» anche senza cambi (versione + 1): i PC ripartono al giro dopo (11.3); se no, la riga «Account GitHub di Giovanni violato» | basso: i PC non hanno mandato per un po' |

**10.8 I segreti sui PC.** Timbro e permesso si salvano con DPAPI di Windows, legata all'utente (come le password delle
email), nella tabella `impostazioni`; sul PC di Giovanni allo stesso modo timbro del gruppo, chiavi dei pubblici e
permesso dello strumento. `invii.proteggi` così com'è non basta: se DPAPI non va, ripiega su `chiaro:` (solo base64)
prima di ogni controllo, e il segreto sarebbe già salvato leggibile, anche nelle copie del database. Il cruscotto usa
una variante rigorosa (**scelta nostra**): su Windows, se DPAPI non va, si ferma con un errore, **non salva niente** e
lo dice; `chiaro:` solo fuori da Windows, per prove e dimostrazione. Per leggere usa `invii.svela`, e su Windows non usa
mai un valore che non comincia con `dpapi:`. Quando non riesce a leggere, il cruscotto mostra un messaggio suo («Il
timbro del cruscotto non si legge su questo PC o con questo utente di Windows: crea un timbro nuovo in Configura →
Cruscotto online»), non quello di «Email e WhatsApp». Una copia del database rimessa su un altro PC vuol dire timbro
nuovo, ed è voluto. DPAPI protegge dagli altri utenti di Windows, non dagli altri programmi dello stesso utente: per
questo, sul PC di Giovanni, lo strumento sta in un utente di Windows solo per lui (14). L'utente a parte protegge i file
e DPAPI, non la porta del gestionale: 127.0.0.1 è di tutti gli utenti del PC, e la porta la chiude la password dello
strumento (14). Mai nel registro permesso, timbro o intestazioni verso GitHub. La guida consiglia password e BitLocker.

## 11 · Pubblicazione

**11.1 Dove sta cosa** (strada B, **decisa da Giovanni**, domanda 1)

| Cosa | Dove | Indirizzo |
|---|---|---|
| Pagina | spazio `cruscotto`, GitHub Pages dal ramo `main`, con `.nojekyll` | `https://<org>.github.io/cruscotto/` |
| Definizioni FHIR | `cruscotto/fhir/` | `https://<org>.github.io/cruscotto/fhir/…` (anche base canonica) |
| Kit | `cruscotto/kit/` e `kit-1.0.0.zip` | `https://<org>.github.io/cruscotto/kit/` |
| Elenco firmato, con la lista di tutti gli altri file dello spazio `cruscotto` e i loro codici di controllo (sha256) | `cruscotto/elenco.json` | `https://raw.githubusercontent.com/<org>/cruscotto/main/elenco.json` |
| Buste | uno spazio per PC che manda (`dati-1`, …), scritto con il permesso creato dall'account delle macchine | `https://raw.githubusercontent.com/<org>/dati-1/main/<struttura>/<pubblico>-oggi.json` e `-storico.json` |
| Timbro pubblico del PC | stesso spazio dati | `…/dati-1/main/timbro.json` |

Nello spazio `cruscotto` scrive solo lo strumento di Giovanni, con caricamenti normali (un commit solo per volta, con i
file e l'elenco nuovo, 10.3); una regola sul ramo `main` vieta caricamenti forzati e cancellazioni. Ogni PC scrive solo
nel suo spazio dati, con un permesso creato dall'account delle macchine (10.1). Pages c'è solo sullo spazio `cruscotto`,
e nell'organizzazione non c'è uno spazio `<org>.github.io`, salvo quello della cura durante il rimedio di 10.7 (campo
`cura`, 10.3): i PC lo controllano a ogni giro (11.3). I dati si leggono da `raw`, non da Pages: niente costruzioni da
aspettare, e un file caricato da un estraneo non diventa mai una pagina attiva.

**11.2 Nomi e grandezze.** `<struttura>/<pubblico>-oggi.json` e `-storico.json`; un programma con due strutture scrive
due cartelle nello stesso spazio. Con il riempimento (10.2), misurate sugli esempi e stimate, in byte
(`script/grandezze.py`, esiti in `esiti/grandezze.txt`):

| File | Pacchetto (JSON compatto) | Riempito | Busta |
|---|---|---|---|
| «oggi» di Centro Nord | 7.120 | 8.192 (2 × 4096) | 11.524 |
| «storico» di Centro Nord, 2 stanze | 274.941 | 327.680 (5 × 65.536) | 437.453 |
| «storico» con 10 stanze (stima) | 445.405 | 458.752 (7 × 65.536) | 612.216 |
| «storico» con 20 stanze (stima) | 659.115 | 720.896 (11 × 65.536) | 961.741 |

La busta pesa circa un terzo in più del pacchetto riempito, perché il sigillo è scritto in base64url. Le stime
copiano gli strati di una stanza. Il pacchetto resta molto sotto i 2 MB di C1.

**11.3 Ogni quanto.** La finestra di invio va da 30 minuti prima di `st.apertura` a 30 minuti dopo `st.chiusura` (la
fine è `fine_giornata`), nei giorni di apertura (`servizi.Regole(ses, g, g).giorno(g, st)`: `giorno_di_apertura`, senza
`chiusura` e senza `chiude_festivo`) e in quelli con appuntamenti (`servizi.elenco_giorno`). I giri partono a
**orari fissi** (**scelta nostra**): l'inizio della finestra e poi ogni 30 minuti (per esempio 7:30, 8:00, 8:30…),
mai «2 minuti dopo l'avvio». Se il programma parte a finestra aperta, il primo invio aspetta l'orario fisso dopo:
così l'ora dei caricamenti, che è pubblica, dice gli orari di apertura e, a mezz'ora, se e da quando il PC è acceso,
non il minuto in cui si accende; le riprove dopo un errore di rete escono fuori orario (11.4). A ogni orario
fisso parte «oggi», **sempre**, anche se niente è cambiato; `prossimo` è il prossimo orario fisso, o l'inizio della
prossima finestra se cade dopo la fine. Un programma con due strutture (un solo spazio, 11.2) fa un giro a ogni
orario fisso dell'una o dell'altra, ognuna con la sua finestra; a ogni giro manda «oggi» solo per le strutture che
hanno lì un loro orario fisso, con il loro `fine_giornata`, e il `prossimo` di ognuna è il suo prossimo orario fisso. Lo
storico parte al primo giro del giorno e anche al giro dopo un elenco nuovo, cioè il primo che trova una versione più
alta (chiave cambiata, struttura aggiunta o messa in servizio): così il lucchetto nuovo vale subito anche per settimana
e mese. Il suo `prossimo` è il primo giro del prossimo giorno di invio. Ogni giro fa un solo caricamento con tutti i
file dello spazio: albero nuovo sopra quello di prima (`base_tree`), commit senza genitori (`parents: []`), ramo
spostato con `PATCH` e `force: true`; dopo un elenco nuovo l'albero si rifà da zero, senza `base_tree`, così spariscono
i file dei pubblici tolti. Lo spazio contiene solo l'ultimo invio, ma le buste vecchie possono restare in copie e
archivi (4.2). «Manda adesso» sveglia il lavoro come `invii.sveglia`, al massimo una volta ogni 2 minuti: serve per
l'attivazione e le prove, sapendo che un caricamento fuori orario si vede da fuori.

**Il controllo a ogni giro** (**scelta nostra**). Prima di caricare, ogni PC controlla, con chiamate senza permesso
(sono dati pubblici), quello che sta online:
1. lo spazio `cruscotto`: l'ultimo commit di `main` e, dall'elenco delle attività dello spazio (**scelta nostra**:
   `GET /repos/<org>/cruscotto/activity`, «List repository activities»), il commit `after` di ogni attività arrivata
   dopo l'ultimo controllo buono (l'ultimo commit di quel caricamento, quello che Pages pubblica), di qualsiasi ramo e
   tipo (caricamenti normali e forzati, rami creati e cancellati, unioni), anche se un caricamento forzato l'ha già
   sostituito. Per ognuno: `elenco.json` di quel commit firmato dal timbro del gruppo, versione non più bassa
   dell'ultima vista e albero uguale alla lista `file` (un file in più, in meno o diverso non torna). I file si
   scaricano da `raw` per commit (`…/cruscotto/<sha>/<percorso>`, che non cambia), e solo quelli cambiati dall'ultimo
   albero buono;
2. gli spazi dell'organizzazione (`GET /orgs/<org>/repos`): Pages solo su `cruscotto`, nessuno spazio `<org>.github.io`,
   nessuno spazio che non sia `cruscotto` o un `dati-N` dell'elenco (anche di una struttura `spenta`). Unica eccezione,
   lo spazio del campo `cura` (10.3): fino alla sua data può esserci, con Pages, e si controlla come `cruscotto`. Dal
   suo elenco delle attività (dall'ultima controllata; tutte, la prima volta) ogni `after`, di ogni ramo, deve avere un
   albero con i soli file di `cura`: i file si scaricano da `raw` per commit e si confrontano con lo sha256 di `cura`
   (l'albero di git dà codici SHA-1, non sha256). In più il PC scarica ogni file di `cura` da
   `https://<org>.github.io/<nome del file>`, senza seguire i rinvii, come al punto 3: deve rispondere 200 (o 304) con
   lo sha256 di `cura`, o 404 (spazio vuoto, o Pages non ancora pubblicato); un rinvio o byte diversi non tornano. Uno
   spazio ancora vuoto torna. Dopo la sua data lo spazio non deve più esserci: si toglie la sera dell'ultimo giorno
   (10.3);
3. la pagina come la vede il browser (**scelta nostra**): il PC scarica da `https://<org>.github.io/cruscotto/` la
   pagina (`index.html`) e i file `.js` e `.css` della lista `file`, **senza seguire i rinvii** e con ETag (un'etichetta
   che Pages dà a ogni file: il PC la rimanda con `If-None-Match` e, se il file non è cambiato, Pages risponde 304 senza
   rimandarlo). Ognuno deve rispondere 200 (o 304) con gli stessi byte (sha256) della lista `file` dell'elenco buono; un
   rinvio (3xx), un 404 o byte diversi non tornano. Per 60 minuti da quando il PC trova un elenco nuovo, per ogni file
   valgono i byte della lista nuova o di quella di prima, e un 404 di un file che c'è solo nella lista nuova (per
   esempio un `.js` con un nome nuovo) è un controllo non fatto, non un allarme: GitHub scrive che Pages può metterci
   fino a 10 minuti a pubblicare, e le risposte chiedono di tenerle in cache 10 minuti (`max-age=600`: visto, non
   scritto da GitHub). L'ETag può essere «debole» (`W/"…"`): si rimanda così com'è, e può cambiare anche con gli stessi
   byte, quindi conta solo lo sha256. `github.io` non è l'API: queste richieste non contano nel limite delle chiamate
   (20).

L'elenco delle attività si chiede dalla più nuova (`direction=desc`, `per_page=100`), senza filtri di ramo o di tipo,
perché servono tutti. Non ha numeri di pagina: si scende seguendo l'intestazione `Link` (`rel="next"`) fino all'attività
vista nell'ultimo controllo buono, di cui il PC tiene `id` e ora (12.3). I cursori di `Link` (il segno, dentro
l'indirizzo della pagina dopo, che dice a GitHub da dove continuare) non si tengono da un giro all'altro: ogni giro
riparte dalla prima pagina, perché GitHub non scrive quanto durano. Ogni attività ha `before`, `after`, `ref` (il ramo),
`timestamp`, `activity_type` e `actor` (che può essere vuoto); i tipi sono solo cambi di un ramo (`push`, `force_push`,
`branch_creation`, `branch_deletion`, `pr_merge`, `merge_queue_merge`): non ci sono stelle, copie (fork), segnalazioni e
richieste di modifica, che chiunque può creare. Un `after` fatto di soli zeri (un ramo cancellato, **INCERTO**) non ha
un commit da controllare. **INCERTO**, da provare sul finto e sul vero GitHub: per quanto tempo GitHub tiene le attività
e con quanto ritardo compaiono; su quale campo le ordina e quali `rel` dà `Link`; l'esempio della pagina di GitHub usa
nomi vecchi (`pushed_at`, `push_type`, `pusher`), e vale lo schema. GitHub stesso scrive che questa vista non è completa
come le esportazioni del registro di controllo (audit log). **INCERTO**, da provare sul finto e sul vero GitHub prima
della tappa 4: che senza `ref` arrivino le attività di tutti i rami (la pagina di GitHub non dice cosa dà senza `ref`).
Se arriva solo `main`, per gli altri rami si torna agli eventi pubblici dello spazio
(`GET /repos/<org>/cruscotto/events`, il commit `head` di ogni `PushEvent`): GitHub ne dà al massimo 300, solo degli
ultimi 30 giorni e con un ritardo da 30 secondi a 6 ore, e se non arrivano all'ultimo controllo buono è una storia
incompleta (qui sotto).

**Storia incompleta** (**scelta nostra**). Se il PC non arriva all'attività dell'ultimo controllo buono (l'elenco
finisce prima, GitHub non la tiene più, o il PC arriva prima al massimo di pagine da leggere in un giro), non sa tutto
quello che è cambiato in mezzo. Non è un allarme: una struttura chiusa un mese (agosto) si fermerebbe da sola. Il PC
controlla quello che può: i commit delle attività che ha letto; tutti i commit di `main` dopo l'ultimo controllo buono,
dal più nuovo all'indietro fino a quello (`GET /repos/<org>/cruscotto/commits?sha=main`; non con `since`, perché GitHub
non scrive su quale data lavora); l'albero attuale; la pagina servita (punto 3). Se i commit di `main` finiscono, o
arrivano al massimo di pagine, senza arrivare all'ultimo commit buono, il controllo non torna: in `main` scrive solo lo
strumento, un commit per volta, e la regola sul ramo vieta di riscriverne la storia. Se tutto torna, manda, e crea la
notifica `cruscotto-storia` con un testo suo: «Non si è potuto controllare tutto quello che è cambiato nella pagina del
gruppo: avvisa Giovanni, che apre Controlla». La chiave è diversa da quella dell'allarme (`cruscotto-pagina`), perché
una notifica chiusa resta nascosta, in quella sessione del browser, finché la sua chiave non cambia: chi chiude l'avviso
deve vedere l'allarme che arriva dopo. Poi l'ultima attività controllata diventa la più nuova letta e l'ultimo commit
buono quello attuale di `main`: così il giro dopo non è di nuovo una storia incompleta. «Controlla» dello strumento (14)
lo dice a Giovanni con un testo suo.

**Ripresa dopo un allarme** (**scelta nostra**). Un PC fermato da un controllo che non torna riparte da solo al primo
giro che trova un elenco nuovo, firmato dal timbro del gruppo, con versione più alta di quella dell'allarme, e per cui
tutto il controllo torna; con un elenco nuovo ma un albero che non torna resta fermo. La versione dell'allarme è la più
alta fra gli elenchi firmati che il PC ha visto fino a quel giro, anche quello trovato proprio nel giro dell'allarme:
per far ripartire i PC serve quindi sempre una «Pubblica» fatta dopo l'allarme. Da lì i commit e le attività che vengono
prima del commit di quell'elenco non contano più: il commit sbagliato resta nella storia, ma è prima del rimedio. Il
rimedio di 10.7 finisce sempre con «Pubblica» dallo strumento, quindi sui PC non serve nessun passo. Un allarme può
venire anche da Pages in ritardo oltre i 60 minuti o da un guasto di GitHub: se dopo un allarme «Controlla» dello
strumento dice che ora tutto torna, e fra i caricamenti che mostra non ce n'è nessuno che Giovanni non conosce, Giovanni
fa «Pubblica» anche senza cambi (versione + 1) e i PC ripartono al giro dopo; se no, segue 10.7.

Se un punto non torna, il PC rifà subito il controllo una volta; se ancora non torna, smette di mandare, crea la
notifica `cruscotto-pagina` e Configura lo scrive (11.4). «Non torna» vuol dire che le risposte arrivano e sono diverse
dal dovuto. Un controllo **non fatto** è un'altra cosa: rete che manca o cade a metà, tempo scaduto, errore 5xx, 403 o
429 del limite di GitHub (si riconosce da `x-ratelimit-remaining: 0`), un 422 dell'elenco delle attività, un 429 o un
5xx di Pages, e nei 60 minuti dopo un elenco nuovo un 404 di Pages per un file che c'è solo in quell'elenco (punto 3).
Allora quel giro non manda e riprova come per «Niente internet» (11.4), per il limite aspettando fino a
`x-ratelimit-reset`; niente allarme e niente `cruscotto-pagina`. A ogni giro il PC controlla anche l'orologio, con
l'intestazione `Date` delle risposte di GitHub (11.4). I giri ci sono solo nella finestra. Un cambio con un commit,
anche di notte o nel fine settimana, si scopre al primo giro dopo, dall'elenco delle attività. Uno senza commit si
scopre se è online durante un giro, dalla pagina servita (punto 3): un dominio personalizzato (la pagina rimanda
all'altro dominio, e la chiave dopo il `#` seguirebbe il rinvio), Pages spento o servito da un altro ramo o spazio, la
pagina rifatta. Uno fatto di notte e tolto prima del primo giro non si vede (17, punto 1). Fermare l'invio è un allarme:
non protegge chi ha già aperto una pagina falsa (9.1, 10.7). **INCERTO, da verificare:** se l'elenco delle pubblicazioni
di Pages (deployments) si legge senza permesso; se sì, si usa in più.

**11.4 Errori e riprova**

| Cosa succede | Cosa fa il programma | Cosa si legge in Configura → Cruscotto online |
|---|---|---|
| Niente internet, GitHub lento | ogni chiamata al massimo 30 secondi; riprova dopo 2 e dopo 10 minuti (un caricamento fuori orario dice solo che internet mancava), poi torna agli orari fissi | «ultimo invio riuscito alle …»; dopo un'ora «Non riesco a mandare da un'ora: c'è internet?» |
| Il controllo di 11.3 non si riesce a fare (rete, tempo scaduto, 5xx, 403 o 429 con `x-ratelimit-remaining: 0`, 422 dell'elenco delle attività, 429 o 5xx di Pages; nei 60 minuti dopo un elenco nuovo, un 404 di Pages per un file che c'è solo in quell'elenco) | quel giro non manda; riprova come sopra e, per il limite, aspetta fino a `x-ratelimit-reset`; niente `cruscotto-pagina` | dopo un'ora «Non riesco a controllare la pagina del cruscotto da un'ora: c'è internet?» |
| Permesso rifiutato (401, o 403 che non è il limite) o spazio inesistente (404) | si ferma finché non cambia il permesso in Configura | «GitHub non accetta il permesso: chiedi a Giovanni un permesso nuovo.» |
| Permesso in scadenza (la data viene dall'intestazione `GitHub-Authentication-Token-Expiration` delle risposte; se manca, si chiede in Configura) | continua | da 30 giorni prima: «Il permesso scade il …: chiedi a Giovanni quello nuovo.» |
| GitHub chiede di rallentare (429 o limite secondario) | aspetta quanto dice `Retry-After` o, se manca, fino a `x-ratelimit-reset` | niente |
| Il ramo è cambiato nel frattempo (409, 422) | rilegge e riprova una volta | niente |
| Elenco con firma sbagliata o versione più vecchia | non lo usa, tiene quello buono; è anche un controllo di 11.3 che non torna, quindi smette di mandare (riga sotto) | «L'elenco del gruppo su internet non è valido: avvisa Giovanni.» |
| La struttura non è nell'elenco, o è `spenta` | non manda | «Questa struttura non è nell'elenco del gruppo: avvisa Giovanni.» |
| Il controllo di 11.3 non torna, anche rifatto subito: file in più, in meno o diversi, un commit senza elenco nuovo valido, la storia di `main` riscritta, uno spazio o Pages che non devono esserci, la pagina servita con un rinvio, un 404 o byte diversi | smette di mandare e crea la notifica `cruscotto-pagina`; riparte da solo al primo giro con un elenco nuovo firmato, di versione più alta di quella dell'allarme (cioè dopo una «Pubblica» fatta dopo l'allarme), e un controllo che torna (11.3) | «Il cruscotto online è fermo: su internet c'è qualcosa che Giovanni non ha approvato. Avvisa Giovanni.» |
| Storia incompleta: il PC non arriva all'attività dell'ultimo controllo buono, anche per il massimo di pagine (11.3) | controlla i commit di `main` dopo l'ultimo controllo buono, l'albero e la pagina servita; se tornano, manda e crea la notifica `cruscotto-storia` | «Non si è potuto controllare tutto quello che è cambiato nella pagina del gruppo: avvisa Giovanni, che apre Controlla.» |
| Orologio del PC lontano dall'ora di GitHub (intestazione `Date`) | oltre 5 minuti avvisa; oltre 10 non manda | «L'orologio di questo PC è sbagliato di 12 minuti.» |
| C1–C13 scartano un pacchetto | non manda quel pacchetto | il messaggio di 9.2 |
| Timbro illeggibile, o su Windows un valore senza `dpapi:` | non manda | il messaggio di 10.8 |
| DPAPI non va quando si salva timbro o permesso (su Windows) | si ferma con un errore e non salva niente, nemmeno in `chiaro:` (10.8) | «Windows non riesce a proteggere il timbro su questo PC: il cruscotto resta spento. Avvisa Giovanni.» |

Gli errori che non passano da soli (permesso, elenco, pagina, timbro) diventano anche una notifica con chiave
`cruscotto-…` (in `segreteria.notifiche_di`). Le chiamate con il permesso **non seguono i rinvii** (con `urllib` un
rinvio si porta dietro le intestazioni; il permesso va con `add_unredirected_header`); solo HTTPS con `contesto_tls()`;
User-Agent `GestionaleAgende/<versione> (<variante>)`, come in `aggiornamenti.apri`: da lì si prende **solo** lo
User-Agent, perché `apri` segue i rinvii.

**11.5 Come ci si accorge che una struttura non manda.** La pagina confronta l'ora con `prossimo` e `fine_giornata`
(6.5): niente falsi allarmi a pranzo, la sera o nei giorni di chiusura, e nessun servizio che sorvegli. Sul PC,
Configura mostra lo stato e `autoripara` riavvia il lavoro se si ferma; nello strumento, «Controlla» dà l'ultimo invio.

**11.6 I passi di Giovanni, uno per uno**

*Una volta (circa un'ora e mezza):*
1. **Organizzazione.** Su github.com, con il tuo account e la verifica in due passaggi: foto del profilo → Settings →
   Organizations → «New organization» → piano gratuito («Free»), con un nome neutro (è pubblico). Poi, nelle Settings
   dell'organizzazione: «Authentication security» → «Require two-factor authentication for everyone in your
   organization» → Save → nella finestra che si apre, «Confirm». In «Third-party Access» → «OAuth app policy» l'accesso
   deve restare ristretto (nelle organizzazioni nuove è già così) e in «GitHub Apps» non deve esserci niente: nessuna
   app esterna approvata (niente GitHub CLI, app OAuth o GitHub App). In «Personal access tokens» → «Settings» → scheda
   «Tokens (classic)», sotto «Restrict personal access tokens (classic) from accessing your organizations» scegli di
   bloccarli → Save: se no un permesso classico entra senza approvazione. Infine, nel tuo account (foto del profilo →
   Settings): in «SSH and GPG keys», e in «Developer settings» → «Personal access tokens» → «Tokens (classic)», togli le
   chiavi e i permessi che non usi. Con una chiave SSH rimasta nel tuo utente di tutti i giorni, un programma di
   quell'utente può scrivere in `cruscotto` anche con le app esterne bloccate, e i PC se ne accorgono solo al giro dopo
   (11.3). Cosa c'è oggi sul tuo PC è **INCERTO** (17, punto 10).
2. **Spazio della pagina.** «New repository» con «Owner» l'organizzazione, nome `cruscotto`, «Public», con «Add a
   README». Nell'organizzazione non crei altri spazi oltre a `cruscotto` e ai `dati-N`: i PC smetterebbero di mandare
   (11.3).
3. **Utente di Windows per lo strumento:** sul tuo PC un utente nuovo (per esempio «Cruscotto»), standard (non
   amministratore), con password. Lì non si installano Claude Code, gh e programmi di sviluppo, e non si usa il browser
   di tutti i giorni (10.8, 14). Meglio se anche il tuo utente di tutti i giorni è standard: un amministratore può
   prendersi i file dell'altro utente (com'è oggi: INCERTO, 17, punto 10). Da qui in avanti lavori in «Cruscotto».
4. **Account delle macchine** (circa 15 minuti), dal browser dell'utente «Cruscotto», l'unico dove lo usi: un secondo
   account GitHub, con un nome neutro che non dica chi siamo, una sua email e la verifica in due passaggi. Lo inviti
   nell'organizzazione (People → «Invite member») come membro, non proprietario, e accetti l'invito da quell'account.
   Nelle Settings dell'organizzazione, «Member privileges»: il permesso di base resta «Read» (è già così), quindi da
   solo non scrive in nessuno spazio; in «Repository creation» togli tutte le scelte e in «Pages creation» togli
   «Public» (tu, proprietario, puoi sempre): così, anche rubato, non crea spazi né pagine.
5. **Gestionale in quell'utente:** con il Setup di prova che ti mandiamo (il cruscotto è spento), togliendo la spunta da
   «Avvia il gestionale all'accesso a Windows, in silenzio». In Configura → Aggiornamenti cancelli l'indirizzo e salvi:
   vuoto, non controlla niente, e lo aggiorni tu con un Setup che scegli dopo aver letto le novità (9.1). Configura →
   Cruscotto online → «Questo PC gestisce il cruscotto del gruppo» (ruolo `gruppo`): alla prima apertura lo strumento ti
   fa creare la sua **password**, di almeno 12 caratteri, diversa da quella di Windows e da quella della copia
   (passo 7). Da lì il gestionale di questo utente la chiede per tutte le pagine, Configura compresa, anche da
   127.0.0.1, che è di tutti gli utenti del PC: così un programma dell'altro utente non lo può usare (14). La richiede
   dopo 15 minuti senza attività e ogni volta che rientri in «Cruscotto». Se il gestionale è aperto nell'altro utente,
   questo si apre sulla prima porta libera fra 5001 e 5009. Come igiene, **ogni volta** entri in «Cruscotto» dopo essere
   uscito dal tuo utente (Start → immagine dell'account → «Esci», non «Cambia utente», che lo lascia acceso), e a lavoro
   finito esci da «Cruscotto» allo stesso modo, così si chiude anche il gestionale.
6. **Permesso dello strumento:** lo strumento apre su GitHub la pagina del permesso già compilata (nome,
   organizzazione, un anno, «Contents: Read and write» e «Pages: Read»). Lì controlli che «Resource owner» sia
   l'organizzazione e scegli «Repository access» → «Only select repositories» → solo `cruscotto`; la scadenza è già di
   un anno: la lasci così. Sei il proprietario: non serve approvarlo. Lo copi, lo incolli nello strumento e poi lo
   cancelli dagli appunti di Windows (come, in «Collegamenti» qui sotto).
7. «Crea il timbro del gruppo», poi «Salva una copia» sulla chiavetta: la password la crea lo strumento e la mostra
   una volta sola; la scrivi su un foglio. Chiavetta in cassaforte, foglio in un altro posto (per esempio da chi segue
   la privacy nel gruppo).
8. «Pubblica», con il tuo via: lo strumento carica pagina, definizioni, kit ed elenco in un commit solo.
9. **Pages e regola sul ramo**, nello spazio `cruscotto`: Settings → Pages → «Deploy from a branch», `main`, cartella
   `/ (root)`, Save; nessun dominio personalizzato. Poi Settings → nella barra a sinistra, sotto «Code, planning, and
   automation», «Rules» (o «Rulesets») → «Rulesets» → «New ruleset» → «New branch ruleset» (i nomi dei menu si
   controllano sullo schermo): un nome; «Enforcement status» → «Active»; «Target branches» → «Add a target» → «Include
   default branch»; lasci spuntate «Restrict deletions» e «Block force pushes»; Create. Lo strumento controlla e dice se
   manca qualcosa.
10. Apri il collegamento Prova inquadrando il QR sullo schermo dello strumento: vedrai «nessuna struttura ancora».

*Alla clinica, una volta:* la versione nuova si installa a mano sul PC della clinica, con il Setup scaricato nel
browser dalla pagina delle versioni: la 1.9 animata che c'è non si aggiorna da sola (12). Poi gli aggiornamenti
tornano da soli.

*Per ogni struttura (circa 20 minuti):*
1. Nello strumento «Aggiungi struttura»: codice neutro (`s1`, `s2`…), stato «in prova», pubblici. Lo strumento propone
   il nome dello spazio dati (`dati-1`) e mostra il codice di attivazione: non ha segreti, ma se qualcuno lo cambia lo
   ferma solo il controllo al telefono dei passi 4 e 5.
2. Quando lo strumento dice che l'elenco nuovo è online (prima, al giro dopo i PC si fermerebbero: 11.3), su GitHub,
   con il tuo account: «New repository» con «Owner» l'organizzazione, quel nome, «Public», con «Add a README». Nello
   spazio nuovo: Settings → «Collaborators and teams» → «Add people» → l'account delle macchine, con ruolo «Write».
3. Con l'account delle macchine, nell'utente «Cruscotto» (per esempio in una finestra anonima del browser): il
   permesso per quello spazio, dal collegamento dello strumento, con «Resource owner» l'organizzazione e «Only select
   repositories» → solo quello spazio. Poi, con il tuo account, lo approvi: Settings dell'organizzazione → «Personal
   access tokens» → «Pending requests» → il permesso → «Approve» (finché non lo approvi, legge soltanto). Non salvarlo
   da nessuna parte: lo copi e lo incolli sul PC della struttura con l'assistenza remota, aperta da «Cruscotto», mai
   per email o chat; poi lo cancelli dagli appunti di Windows su tutti e due i PC (come, in «Collegamenti» qui sotto).
4. Sul PC della struttura, Configura → Cruscotto online: codice di attivazione; impronta del gruppo, che chi sta al PC
   legge al telefono e tu confronti, tutti i 20 caratteri, con lo strumento; struttura del programma per ogni codice;
   permesso. Il programma crea il timbro, lo carica e ne mostra l'impronta.
5. Nello strumento «Conferma il timbro»: anche qui legge chi sta al PC e tu confronti tutti i 20 caratteri; senza la
   tua conferma non parte niente. L'elenco nuovo parte da solo e, nella finestra di invio, entro circa 40 minuti la
   struttura compare nel collegamento Prova.
6. Dopo la settimana di prova, se i criteri di 16 tornano, «Metti in servizio»: compare anche per Direzione e Reparto.

**Centro Sud finta** (per la prova, **decisa da Giovanni**, domanda 2) segue gli stessi passi, con il trasmettitore al
posto del gestionale (**scelta nostra**, 18): gira sul tuo PC, nell'utente dello sviluppo (il tuo utente di tutti i
giorni, dove lavora Claude Code; mai in quello dello strumento), come operazione pianificata di Windows, con il Python
installato per Claude Code, se c'è (**INCERTO**: il 1° novembre 2026 sul tuo PC non c'erano né Git né Python; se manca,
lo installa chi costruisce nella tappa 8, che prepara con te anche le operazioni pianificate, 16), il suo spazio
`dati-2`, il suo permesso e il suo timbro (13.4): valgono solo per una struttura finta, nel pubblico Prova. Il PC deve
restare acceso negli orari di apertura; se è spento, il cruscotto la mostra «ferma». Hai scelto il tuo PC, non un altro
PC Windows sempre acceso.

**Collegamenti:** li dai di persona, facendo inquadrare il QR sullo schermo dello strumento; mai per email o chat
(10.5). Il collegamento in testo si può copiare, sapendo che resta negli appunti di Windows: dopo si cancella.
**Appunti, per permessi e collegamenti:** prima di copiare, in Impostazioni → Sistema → Appunti la cronologia condivisa
fra dispositivi va spenta (se no il testo va anche sui server di Microsoft, con il tuo account); dopo, Win+V → «Cancella
tutto», e mai fissare un permesso con la puntina, perché «Cancella tutto» non toglie gli elementi fissati; con
l'assistenza remota gli appunti passano anche sull'altro PC, e si cancellano anche lì. I nomi italiani dei menu sono da
controllare sul PC (**INCERTO**). Per uno schermo in ufficio, un profilo del browser senza sincronizzazione e senza
estensioni.

*Ogni anno:* permessi nuovi quando lo strumento lo ricorda (30 giorni prima; quelli dei PC li crea l'account delle
macchine e li approvi tu, come al passo 3 per ogni struttura; circa 10 minuti per struttura); chiavi dei pubblici
nuove (circa 10 minuti nello strumento), con i collegamenti ridati di persona a ognuno.

## 12 · Cosa cambia nel nostro gestionale

Il lavoro parte da un ramo nuovo, `lavoro-cruscotto`, dal ramo principale (1.12.9), ed esce in una versione 1.12
dopo la 1.12.10 (il numero si decide quando si pubblica), con il cruscotto spento finché Giovanni non lo accende
(**decisa da Giovanni**, domanda 2); quando la 1.13 arriva nel ramo principale, diventa un modulo (12.8). La settimana
di prova usa quella 1.12: prima un Setup di prova sul PC di Giovanni, poi, con il suo via, la versione arriva alla
clinica. La prima volta va installata a mano, con il Setup scaricato nel browser dalla pagina delle versioni: alla
clinica c'è la 1.9 animata, il cui controllo degli aggiornamenti non riesce (così nel passaggio di consegne del
5/12/2026; **INCERTO** se nel frattempo è cambiato). Poi arriva con il solito aggiornamento. Formato, busta, pagina e
kit non dipendono dalle versioni del programma.

**12.1 File nuovi** (comuni alle due cartelle). `cruscotto.py` esiste già (blueprint `cruscotto`: la pagina «Oggi», il
riepilogo del mese per medico `/riepilogo-medici` e le costanti `IN_RITARDO` e `TRA_POCO` che usa `live.py`): non si
tocca. I file nuovi si chiamano `cruscotto_…`, i blueprint nuovi `cruscotto_online` e `cruscotto_gruppo`.

| File | Cosa fa |
|---|---|
| `cruscotto_formato.py` | catalogo, codici, indirizzi canonici, costruzione delle risorse FHIR, controlli C1–C13. Python puro, senza Flask né database: lo usano programma, trasmettitore, prove e kit |
| `cruscotto_busta.py` | chiude (con il riempimento), timbra, verifica, legge l'elenco, calcola le impronte dei timbri e gli sha256 dei file, fa e apre la copia di sicurezza; l'unico che importa `cryptography`, e solo quando serve |
| `cruscotto_pacchetto.py` | costruisce i pacchetti per struttura, pubblico e file con le funzioni che ci sono già (sezione 7) |
| `cruscotto_online.py` | Configura → Cruscotto online, «Vedi cosa viene mandato», il lavoro in sottofondo, il controllo di 11.3 (spazio `cruscotto` e sue attività, spazi dell'organizzazione, pagina servita), il trasporto (GitHub, oppure una cartella per prove e dimostrazione), le notifiche |
| `cruscotto_gruppo.py` | lo strumento di Giovanni (sezione 14) |
| `cruscotto_trasmettitore.py` | il trasmettitore del kit (CSV o FHIR → busta → invio); nella prima versione uno script |
| `templates/cruscotto_online.html`, `templates/cruscotto_gruppo.html` | le due pagine |
| `cruscotto_pagina/` | la pagina (`index.html`, script, stile, caratteri), `controlla.html`, `fhir/`, `kit/`; va nei `datas` di `gestionale.spec`, perché lo strumento la pubblica dal programma installato |
| `prove_cruscotto.py`, `prove_cruscotto_browser.py` | le prove (sezione 15) |
| `strumenti/valida_fhir.py`, `strumenti/cruscotto_finta.py` | lancia il validatore HL7 su esempi e pacchetti della demo; fa i CSV di Centro Sud finta, come un fornitore (13.3) |

Funzioni da usare (viste nel codice): `ambulatori.riepilogo_periodo(ses, st, da, a, adesso, parte)`,
`periodo_da(nome, oggi)`, `mezze_giornate`; `live.riepilogo(s, st, adesso)`;
`servizi.prossimo_giorno_con_appuntamenti`, `elenco_giorno`, `Regole`; `cassa.incassi`, `totali`, `riepilogo_mese`;
`invii.svela` (per salvare, la variante rigorosa di 10.8 al posto di `invii.proteggi`); `comune.contesto_tls`;
`modelli.leggi_impostazione` e `scrivi_impostazione`; `segreteria.notifiche_di`; `autoripara.sorveglia`. Attenzione:
le righe delle stanze di `riepilogo_periodo` non hanno l'id della stanza: si **aggiunge alle righe**, dentro
`riepilogo_periodo`, con una prova (**scelta nostra**): accoppiarle a un altro elenco per ordine sarebbe fragile, e
`stanze_del_periodo` restituisce la coppia `(stanze, fino)`. Alle funzioni `adesso` si passa senza fuso
(`adesso.replace(tzinfo=None)`, sezione 3). Non usare `ambulatori._periodo_chiesto` e `comune.struttura_scelta`, che
leggono la richiesta web (la seconda, senza struttura, ripiega sulla prima).

**12.2 La pagina Configura → Cruscotto online.** Nel menu (`templates/_menu.html`, file comune), gruppo Configura,
dopo «Email e WhatsApp». Dall'alto: 1) **stato in una riga**, a colori («Spento» / «Acceso: ultimo invio alle 10:30,
tutto bene» / «Acceso: non riesco a mandare da un'ora»); 2) **interruttore** Acceso / Spento, spento finché
l'attivazione non è finita; 3) **attivazione** (11.6): codice di attivazione (indirizzo dell'elenco, impronta del
gruppo, spazio dati, codici delle strutture; nessun segreto, ma se qualcuno lo cambia lo ferma solo il controllo al
telefono), «Leggi al telefono a Giovanni l'impronta del gruppo, tutti i 20 caratteri: K7QF-2M4D-…» → «Giovanni dice
che è uguale», struttura del programma per ogni codice, permesso in un campo nascosto (poi solo «salvato il
14/12/2026, scade il …», e l'invito a cancellarlo dagli appunti di Windows), timbro creato e caricato (`timbro.json`)
con l'impronta che chi sta al PC legge a Giovanni; 4) **nomi sul cruscotto**: della struttura (parte dal nome nel
programma) e delle stanze (partono neutri, «Stanza 1», «Stanza 2»…: 9.4); Configura non lascia salvare un nome che
C12 scarterebbe e dice perché, così un nome non ferma mai l'invio; 5) **pulsanti** «Vedi cosa viene mandato» (9.6),
«Manda adesso» (per l'attivazione e le prove: un caricamento fuori orario si vede da fuori), «Crea un timbro nuovo»
(con una conferma che spiega cosa succede dopo), «Togli i dati da internet» (toglie l'ultimo invio, non le copie:
12.7); 6) **gli ultimi 20 invii**, ora ed esito in parole; 7) **«Apri lo strumento del gruppo»**, solo su un PC che
non manda (sezione 14).

**12.3 Codici e impostazioni.** Il database non cambia (`VERSIONE_SCHEMA` resta 12). Tutto sta in `impostazioni`, con
chiavi `cruscotto_…`: acceso o spento; ruolo del PC (`mittente` o `gruppo`, mai tutti e due); codici delle strutture
(JSON `{id della struttura: codice}`); nomi sul cruscotto (da 1 a 40 caratteri, con le regole di C12; per le stanze
«Stanza 1», «Stanza 2»… finché qualcuno non li cambia); elenco verificato e sua versione; ultimo commit e ultimo albero
buoni dello spazio `cruscotto`, ultima attività controllata (`id` e ora) e, durante la cura, quella del suo spazio;
versione dell'allarme, cioè la più alta vista fino al giro dell'allarme (per far ripartire i PC serve una «Pubblica»
fatta dopo); ora in cui il PC ha trovato l'ultimo elenco nuovo e la lista `file` dell'elenco di prima (per i 60 minuti);
per ogni file della pagina servita, ETag e sha256 dell'ultima risposta buona (11.3); impronta del gruppo; spazio dati;
permesso e timbro (solo `dpapi:` su Windows); scadenza del permesso; ultimi invii; sul PC di Giovanni anche l'impronta
della password dello strumento, come quelle di `accessi.py` (14). I codici li assegna Giovanni: unici nel gruppo,
`^[a-z][a-z0-9-]{1,30}$`, mai cambiati. Le strutture senza codice non mandano.

**12.4 L'invio in sottofondo.** Un filo di lavoro come quello di `invii.avvia`, con una sua sessione del database e un
evento per «Manda adesso», avviato in `app.avvia_lavori()` con `autoripara.sorveglia('cruscotto', …)` e la voce
`'cruscotto': "l'invio dei numeri al cruscotto online"` in `autoripara.NOMI_LAVORI`. Un giro, a ogni orario fisso
(11.3): 1) spento o fuori dalla finestra: niente; 2) rilegge l'elenco e fa il controllo di 11.3 (spazio `cruscotto` e
sue attività, spazi dell'organizzazione, pagina servita) e quello dell'orologio; se non torna, si ferma
qui; 3) costruisce i pacchetti di oggi (al primo giro del giorno, e al giro dopo un elenco nuovo, anche lo storico) per
ogni struttura e pubblico, con date da `periodo_da` tagliate a ieri, `adesso` senza fuso e strutture sempre
esplicite; 4) chiude la sessione, poi va in rete (mai una transazione aperta durante una chiamata); 5) controlla
(C1–C13), riempie, chiude, timbra e carica tutto in un solo caricamento (dopo un elenco nuovo, con l'albero rifatto da
zero). Mai dentro una richiesta web. Da misurare sul database della clinica: `riepilogo_periodo` per oggi (sotto il
secondo) e per lo storico (bastano alcuni secondi). Se `cryptography` non si carica, il cruscotto si spegne e lo scrive;
il programma parte come sempre.

**12.5 La libreria nuova e il peso.** In `requirements.txt`: `cryptography>=51.0.1,<52` (con `cffi` e `pycparser`),
cioè la versione con cui HPKE è stato provato (10.4). Il pacchetto `win_amd64` pesa 3,97 MB compresso e 10,85 MB
aperto. Un programma di prova a un file, misurato su Linux, cresce di 5,02 MB con `cryptography` (12,50 → 17,52 MB):
conta la differenza, non il peso, che è di un programma piccolissimo. Su Windows eseguibile e Setup si pesano nella
tappa della versione (16). `prove.yml` installa con `--only-binary=:all:`. `strumenti/prove_installato.py` controlla
in più che l'eseguibile installato chiuda e apra una busta di prova. Le licenze di `cryptography`, `cffi` e
`pycparser` vanno in `static/icone/LICENZE.txt`, accanto alle altre; la licenza OFL dei caratteri Inter e Manrope va
dentro `cruscotto_pagina/`, perché la pagina li pubblica con sé. QR con reportlab, che c'è già: `QrCodeWidget` in SVG
(provato), solo sullo schermo dello strumento: niente foglio PDF nella prima versione (14).

**12.6 Due cartelle, guida, novità.** I file nuovi sono comuni e `allinea_animata.py --copia` li porta, cartelle nuove
comprese; `LEGGIMI.md` è proprio di ogni versione e la parte nuova si scrive a mano nelle due. La guida spiega cosa esce
e cosa no, i nomi sul cruscotto, «Vedi cosa viene mandato», cosa fare per ogni messaggio, password di Windows e
BitLocker, e che il collegamento è una chiave: si dà di persona, con il QR sullo schermo dello strumento, mai per email
o chat; per uno schermo in ufficio serve un profilo del browser senza sincronizzazione e senza estensioni (10.5); un
permesso incollato si cancella subito dagli appunti di Windows, e la guida dice come (11.6, «Collegamenti»). Ogni
articolo nuovo della guida vuole la sua immagine e il suo video (`static/guida/<slug>.png` e `static/video/<slug>.webm`:
li chiede `prove_guida.py`), da rifare in tutte e due le cartelle (`RIGENERATI` di `allinea_animata.py`), e la guida in
PDF si rigenera: è un lavoro che conta nelle stime (16). Una voce in `novita.py`; `comune.VERSIONE` e `installer.iss`
allineati.

**12.7 Accendere e spegnere.** Spento finché qualcuno non attiva: chi aggiorna il programma non manda niente. Spento, il
lavoro si ferma; «Togli i dati da internet» fa un ultimo caricamento che lascia nello spazio solo il README, e la pagina
dice «nessun dato». Toglie l'ultimo invio, non le copie: le buste vecchie possono restare in copie e archivi (4.2), e
chi ha la chiave di quella generazione le apre (10.6). Riacceso, riparte senza rifare l'attivazione. Dallo strumento,
«Spegni il cruscotto» mette tutte le strutture `spenta` (i PC smettono entro circa 40 minuti) e pubblica al posto della
pagina l'avviso «cruscotto spento», in un caricamento solo con l'elenco nuovo (10.3).

**12.8 Con la 1.12.10 (accessi) e la 1.13 (moduli).** Con la 1.12.10:
- le pagine nuove (anche «Vedi cosa viene mandato» e «Scarica il pacchetto») vanno in `CENSIMENTO` come `SISTEMA`,
  cioè solo dal PC principale: senza censimento lo sarebbero già (`area_di`), ma `prove_accessi.py` cade;
- le notifiche `cruscotto-` vanno in `AREA_NOTIFICHE` come `SISTEMA` **e** `'cruscotto'` va fra le eccezioni di
  `prove_accessi.py` (righe 978–987 della 1.12.10, accanto a `'backup'`, `'autoripara'` e `'aggiornament'`), che
  altrimenti le segnala come «notifiche senza area» e cade;
- nel ruolo `gruppo` il gestionale chiede la password dello strumento per **tutte** le pagine, anche da 127.0.0.1,
  Configura compresa (14): riusa di `accessi.py` la password salvata come impronta (werkzeug), il modo di tenere le
  sessioni e il limite ai tentativi; una richiesta senza sessione valida è rifiutata, anche un POST senza `Origin`, che
  oggi `solo_dal_gestionale` in `app.py` lascia passare. Ma le sessioni dello strumento stanno solo in memoria, mai in
  `sessioni-rete.json` (che in `accessi.py` fa restare dentro anche dopo un riavvio del programma, fino a 4 ore senza
  attività e 12 al massimo): durano 15 minuti senza attività e spariscono quando il gestionale si chiude. Il minimo
  della password è 12 caratteri, non `MINIMO_PASSWORD` (10). Troppi tentativi sbagliati da 127.0.0.1 bloccano per un
  quarto d'ora anche Giovanni, perché da lì tutti i programmi del PC hanno lo stesso indirizzo: la pagina lo dice;
- ogni indirizzo nuovo che dà un PDF o un Excel (finisce con `.pdf`, `.xlsx` o `/excel`) va anche in
  `accessi.REGISTRA_LETTURE`: nella prima versione non ce n'è nessuno (niente PDF). «Scarica il pacchetto» non va in
  `REGISTRA_LETTURE`: è `SISTEMA`, quindi mai dalla rete, e la prova non lo chiede; la sua funzione non deve avere
  «excel» nel nome.

La 1.13 non ha una data. Il suo ramo (`ccr-interfaccia`) ha già `agganci.py` (`registra_notifiche`,
`chiavi_notifiche()`, `registra_esportazione`), `menu.py` (`registra_voce`, `registra_linguetta`, `registra_sezioni`) e
`moduli.py` (`TIPI_AGGANCIO = ('menu', 'notifiche', 'esportazioni')`). Quando la 1.13 arriva nel ramo principale, il
cruscotto diventa un modulo suo, acceso e spento come gli altri (circa 2 giornate, 16), e `AREA_NOTIFICHE` della
1.12.10 diventa `agganci.chiavi_notifiche()`. Leggere ambulatori, cassa e sala da un modulo chiede **un tipo di aggancio
nuovo**, che oggi non c'è; con la cassa spenta, niente incassi.

## 13 · Come entra un altro gestionale

**13.1 Il kit**, pubblicato con la pagina in `…/cruscotto/kit/` e come `kit-1.0.0.zip`: `LEGGIMI.md` (cos'è, le porte, i
passi, chi chiamare); `definizioni/` (misure, codici e i quattro profili di 8.2, anche per il validatore HL7 con `-ig` e
`-language it`: il suo «0 errori» non basta, contano C1–C13); `esempi/` e `negativi/` (almeno un negativo per regola,
con la regola e il messaggio attesi in `negativi/attesi.json`); `regole.md` (C1–C13 con esempi, «Come si contano», il
fuso `Europe/Rome`, la tabella degli stati di 13.4); `controlla.html` (si trascina un pacchetto FHIR e dice cosa non va;
senza rete, con `connect-src 'none'`, stesso codice della pagina; il CSV lo controlla il trasmettitore); `csv/` (modello
ed esempio); il trasmettitore. `busta.md` e i vettori per chi chiude da sé arrivano con la porta 3, dopo la prima
versione (13.2).

**13.2 Le porte**

| Porta | Per chi | Cosa fa il fornitore | Cosa facciamo noi |
|---|---|---|---|
| 1. CSV + trasmettitore | chi non parla FHIR | un CSV in una cartella | il trasmettitore fa pacchetto, controlli, busta, invio |
| 2. FHIR + trasmettitore | chi sa scrivere FHIR | il pacchetto in una cartella | il trasmettitore controlla, chiude, manda |
| 3. Busta fatta da sé (più avanti) | chi vuole fare tutto da sé | pacchetto, busta e invio, con `busta.md` e i vettori | solo l'elenco |
| 4. API FHIR (futura) | chi ha già un server FHIR | manda lo stesso pacchetto a un server nostro con SMART Backend Services; oppure il trasmettitore legge dal suo server solo dei totali (`_summary=count`, **INCERTO**) | serve la strada C: niente di questo ora |

Nella prima versione ci sono le porte 1 e 2; la 3 arriva dopo (**scelta nostra**, 16), la 4 con la strada C. Lo stesso
pacchetto vale per le porte 2–4: chi entra oggi non rifà niente domani. **Minimo:** `appuntamenti` (oggi e giorni
passati). **Completo:** tutte le misure. La pagina mostra quello che arriva e scrive «non mandato» per il resto.

**13.3 Il modello CSV** (`cruscotto-csv/1`). Un file al giorno, `cruscotto-<codice>-<AAAA-MM-GG>.csv`; quello di oggi si
riscrive durante la giornata. Ogni giorno il gestionale del fornitore riscrive anche i file dal primo del mese scorso a
ieri, così arrivano le correzioni (per esempio un esito segnato il giorno dopo); da questi il trasmettitore ricava
giorni passati, settimane e mesi. UTF-8, separatore `;`, prima riga esattamente
`struttura;giorno;misura;chiave_stanza;stanza;dettaglio;valore`. `chiave_stanza` è la chiave stabile della stanza
(lettere minuscole, cifre e trattini), che non cambia se la stanza cambia nome: il codice FHIR diventa
`<struttura>.<chiave_stanza>` (`centro-sud.amb-1`), così settimane e mesi non si spezzano. `stanza` è il nome sul
cruscotto, fino a 40 caratteri con le regole di C12; meglio un nome neutro, come «Stanza 1» (9.4).

| `misura` | `chiave_stanza` e `stanza` | `dettaglio` | `valore` |
|---|---|---|---|
| `appuntamenti` | la stanza (vuote: niente misure per stanza) | stato: `fatto`, `non-presentato`, `disdetto`, `da-segnare`, `da-fare` | numero |
| `interventi` | vuote | stato | numero |
| `minuti-turno`, `minuti-occupati` | obbligatorie | vuoto | minuti |
| `mezze-giornate`, `mezze-libere` | obbligatorie | vuoto | numero |
| `mezze-prossime` | vuote | `mezze-giornate` o `mezze-libere` | numero (giorno = oggi) |
| `da-confermare` | vuote | vuoto | numero (giorno = quello a cui si riferisce) |
| `incassi` | vuote | metodo: `contanti`, `pos`, `bonifico`, `assegno`, `altro` | **centesimi**, solo soldi entrati |
| `pagamenti` | vuote | metodo | numero dei pagamenti |

```
struttura;giorno;misura;chiave_stanza;stanza;dettaglio;valore
centro-sud;2026-12-11;appuntamenti;amb-1;Stanza 1;fatto;6
centro-sud;2026-12-11;mezze-giornate;amb-1;Stanza 1;;2
centro-sud;2026-12-11;mezze-libere;amb-1;Stanza 1;;0
centro-sud;2026-12-11;minuti-turno;amb-1;Stanza 1;;480
centro-sud;2026-12-11;minuti-occupati;amb-1;Stanza 1;;390
centro-sud;2026-12-11;incassi;;;pos;48000
centro-sud;2026-12-11;pagamenti;;;pos;3
```

Niente colonna `medico` (**scelta nostra**): nella prima versione niente medici (**decisa da Giovanni**, domanda 6);
torneranno, se servono, con un formato CSV nuovo. Uno stato che manca vale 0. Per i giorni passati il trasmettitore
sposta `da-fare` in `da-segnare`, come fa il nostro programma. Le righe `minuti-turno` e `minuti-occupati` vogliono
anche `mezze-giornate` e `mezze-libere` della stessa stanza e dello stesso giorno: da lì viene il conteggio (mezze −
libere, 8.3). Allo stesso modo `incassi` e `pagamenti` dello stesso giorno e metodo vanno sempre insieme: se ne manca
una, il file si rifiuta, dicendo la riga. Gli incassi sono solo soldi entrati: storni e rimborsi non si sottraggono,
come nel nostro programma. Il file intero si rifiuta, dicendo in quale riga e perché, se ha colonne sconosciute, valori
non numerici o negativi, misure o dettagli sconosciuti, una `chiave_stanza` con altri caratteri, testi oltre 40
caratteri, o celle che sembrano un codice fiscale, un'email, un telefono o un orario.

**13.4 Il trasmettitore e gli stati.** Nella prima versione è uno script (`cruscotto_trasmettitore.py`, stesso codice
del programma) per Centro Sud finta; l'eseguibile per Windows si fa, e si pesa, con il primo fornitore vero. Accanto
ha un file di impostazioni, scritto una volta da chi lo prepara: codice della struttura, orari di apertura per giorno
della settimana, giorni di chiusura, cartella dei file; da lì vengono finestra, orari fissi, `prossimo` e
`fine_giornata`. Si attiva da riga di comando con le stesse tre cose del programma (codice, impronta letta al telefono
da chi sta al PC, permesso); timbro e permesso si salvano con la variante rigorosa di 10.8 (su Windows solo `dpapi:`).
Gira agli stessi orari fissi del programma come operazione pianificata di Windows (la prepara chi costruisce, con
Giovanni, nella tappa 8) e fa tutto il giro di 11.3 e 11.4, con lo stesso codice: spazio `cruscotto` e sue attività,
spazi e campo `cura`, pagina servita, storia incompleta, ripresa dopo un allarme, orologio, storico e albero rifatto
dopo un elenco nuovo. Legge solo i file della sua cartella (mai il database del gestionale) e scrive esito ed errori, in
parole, in `esito.txt`: anche l'avviso della storia incompleta e l'allarme, con gli stessi testi di Configura (11.4),
perché il trasmettitore non ha notifiche. Le ore: con la porta 2 `creato` è il `timestamp` del pacchetto, che il
trasmettitore non cambia; con la porta 1 `date` e `creato` sono l'ora di modifica del file CSV; in tutte e due
`prossimo` è il prossimo giro del trasmettitore. Per «oggi», un file di un altro giorno o più vecchio di circa 40 minuti
non si manda, ed `esito.txt` lo dice. Non si manda nemmeno un `creato` oltre l'ora di GitHub (intestazione `Date`) più 2
minuti: l'orologio di chi fa i file è avanti, ed `esito.txt` lo dice.

| Nel gestionale del fornitore | `Appointment.status` (R4) | Nel cruscotto |
|---|---|---|
| prenotato o confermato, orario finito, nessun esito | `booked`, `pending` | `da-segnare` (conta l'ora di fine) |
| prenotato o confermato, orario non finito | `booked`, `pending` | `da-fare` |
| prenotato, non ancora confermato dal paziente | `pending`, oppure `booked` con il paziente in `participant.status` `needs-action` o `tentative` | conta anche in `da-confermare` |
| arrivato, in visita, visita fatta | `arrived`, `checked-in`, `fulfilled` | `fatto` |
| non presentato | `noshow` | `non-presentato` |
| disdetto | `cancelled` | `disdetto` |
| inserito per errore, lista d'attesa | `entered-in-error`, `waitlist` | non si conta |
| proposta non ancora accettata | `proposed` | non si conta |

Chi non segna le conferme non manda `da-confermare`.

**13.5 I passi per una struttura nuova.** 1) Giovanni decide codice e pubblici. 2) Il fornitore legge il kit, sceglie la
porta e controlla i suoi file finché non ci sono errori: i pacchetti FHIR in `controlla.html`, il CSV con il
trasmettitore (`esito.txt`). 3) Giovanni aggiunge la struttura «in prova» (11.6). 4) Attivazione. 5) Una settimana
nel collegamento Prova, confrontando con il gestionale. 6) «Metti in servizio».

**13.6 Domande al fornitore.** 1) Sapete esportare, senza dati dei pazienti, gli appuntamenti per giorno, stanza e
stato, ogni 30 minuti per oggi? Segnate arrivo e non presentato? Avete per ogni stanza una chiave stabile, che non
cambia se la stanza cambia nome? 2) Avete i minuti di turno per stanza e le mezze giornate senza medico? Gli incassi
per data di pagamento e metodo? Avete storni e rimborsi, e come li segnate (da noi non si sottraggono)? 3) Il
programma gira su un PC della struttura o su internet? 4) FHIR R4 come i nostri esempi, o CSV? 5) Chi segue
l'esportazione da voi, cosa costa, in che fuso salvate le ore?

## 14 · Lo strumento di Giovanni

**Dove gira.** Nel gestionale, installato con il solito Setup sul PC di Giovanni: niente Python, righe di comando o file
a mano. Quel gestionale sta in un utente di Windows solo per lo strumento (per esempio «Cruscotto»), con password, dove
non girano Claude Code, gh, il browser di tutti i giorni e i programmi di sviluppo (**scelta nostra**): DPAPI protegge
dagli altri utenti, non dagli altri programmi dello stesso utente (10.8). Il programma tiene i dati per utente
(`%LOCALAPPDATA%\GestionaleAgende`), quindi quel gestionale è separato da quello dello sviluppo. Si apre da Configura →
Cruscotto online → «Apri lo strumento del gruppo»; la prima volta chiede conferma e mette il PC nel ruolo `gruppo`, che
non manda numeri; un PC che manda non apre lo strumento: **il timbro del gruppo non sta mai su un PC della clinica.**
Con la 1.12.10 lo strumento è `SISTEMA`: solo dal PC principale. Il permesso dello strumento è dell'account di Giovanni,
solo per `cruscotto`; i permessi dei PC li crea l'account delle macchine (10.1). Se il gestionale dell'altro utente è
aperto, quello di «Cruscotto» si apre sulla prima porta libera fra 5001 e 5009 (visto nel codice della 1.12.10). Ma
127.0.0.1 è di tutti gli utenti del PC, e dalla 1.12.10 chi arriva da lì è «il PC principale», senza nome né password:
senza altro, finché lo strumento è aperto, un programma qualsiasi del PC, anche dell'altro utente (un assistente, un
pacchetto npm o pip, un'estensione), potrebbe usarlo, cioè leggere i collegamenti, fare «Salva una copia», firmare
elenchi e pubblicare. L'utente a parte protegge i file e DPAPI, non la porta. Per questo, nel ruolo `gruppo`, il
gestionale chiede una **password propria dello strumento** per tutte le pagine, anche da 127.0.0.1 e anche Configura, da
cui si cambierebbero per esempio gli aggiornamenti (**scelta nostra**). Riusa quello che c'è in `accessi.py` della
1.12.10: password salvata in modo protetto, sessioni, limite ai tentativi (12.8); una richiesta senza sessione valida è
rifiutata, anche un POST senza `Origin`. Le sessioni dello strumento però stanno solo in memoria, mai nel file
`sessioni-rete.json` di `accessi.py`: durano 15 minuti senza attività e spariscono quando si esce da «Cruscotto» (il
gestionale si chiude). La crea Giovanni alla prima apertura dello strumento (11.6, passo 5): almeno 12 caratteri (non i
10 di `accessi.py`), diversa da quella di Windows e da quella della copia. Troppi tentativi sbagliati da 127.0.0.1
bloccano per un quarto d'ora anche Giovanni, perché da lì tutti i programmi del PC hanno lo stesso indirizzo: la pagina
lo dice. Prima delle azioni più delicate («Mostra il collegamento», «Salva una copia», «Crea il timbro», «Cambia la
chiave», «Conferma il timbro», «Pubblica») la password non si chiede di nuovo: basta la sessione di 15 minuti (**scelta
nostra**). Dimenticata, si rifà solo dall'utente «Cruscotto», mai dalla porta (il modo lo sceglie chi costruisce, 20).
Restano, come igiene: niente avvio con Windows, si entra in «Cruscotto» dopo essere usciti dall'altro utente e, a lavoro
finito, si esce (11.6, passo 5). In «Cruscotto» Configura → Aggiornamenti resta vuoto: lo strumento si aggiorna solo con
un Setup che Giovanni sceglie dopo aver letto le novità (9.1).

**Cosa fa** (una pagina, blueprint `cruscotto_gruppo`)
1. **Spazio GitHub:** nome dell'organizzazione; permesso dello strumento (di Giovanni, solo `cruscotto`), con la sua
   scadenza.
2. **Timbro del gruppo:** creato la prima volta. «Salva una copia»: timbro, chiavi dei pubblici, strutture e versione
   dell'elenco in un file con una password creata dallo strumento, mostrata una volta, da scrivere su un foglio che sta
   in un posto diverso dalla chiavetta (10.4). «Riprendi da una copia», su un PC nuovo: la versione dell'elenco riparte
   dalla più alta fra quella della copia e quella online.
3. **Pubblici** (Direzione, Reparto, Prova): «Mostra il collegamento» (QR sullo schermo, da inquadrare di persona; il
   testo si può copiare, con l'avviso sugli appunti di Windows, 11.6), «Cambia la chiave» (mostra il QR nuovo solo
   quando `raw` dà già l'elenco nuovo, 10.6). Niente foglio PDF e niente pubblici per una sola struttura nella prima
   versione (**scelta nostra**, 16).
4. **Strutture:** codice, stato, spazio dati, ultima busta vista; «Aggiungi», «Conferma il timbro» (legge `timbro.json`
   e ne mostra l'impronta, che chi sta al PC della struttura legge al telefono e Giovanni confronta), «Metti in
   servizio», «Togli» (mette la struttura `spenta` e la tiene nell'elenco con il suo spazio dati, così il controllo
   degli spazi dei PC continua a tornare, 11.3).
5. **Pubblica:** pagina (con il `<meta>` del timbro del gruppo e i codici di controllo per `integrity`), definizioni,
   kit ed elenco firmato (versione + 1, con la lista `file` di tutti i file), in un caricamento solo, cioè un commit
   (10.3). Lo fa da solo dopo «Aggiungi», «Conferma», «Togli» e «Cambia la chiave»; la prima pubblicazione e ogni pagina
   nuova chiedono il via esplicito. Un campo nascosto, solo per il rimedio di 10.7 con chi costruisce, scrive
   nell'elenco il campo `cura` (10.3): non è una funzione per la segreteria.
6. **Controlla:** scarica elenco, pagina e buste, le apre e dice per ogni struttura l'ultimo invio e se la busta è
   valida; fa anche i controlli dei PC (11.3): commit e attività di `cruscotto` (e mostra i caricamenti che ha letto,
   con ora e ramo), albero uguale alla lista `file`, spazi dell'organizzazione (con lo spazio della cura, se c'è),
   pagina come la serve Pages, senza seguire i rinvii; legge la regola sul ramo
   (`GET /repos/<org>/cruscotto/rules/branches/main`) e, con «Pages: Read», le impostazioni di Pages
   (`GET /repos/<org>/cruscotto/pages`: sorgente `main` e `/`, nessun dominio), e dice se manca o non torna qualcosa. Se
   la storia è incompleta lo dice con un testo suo: «Una parte della storia della pagina non si è potuta controllare.
   Quello che c'è adesso torna con l'elenco firmato. Se in quei giorni hai pubblicato solo tu, non c'è altro da fare; se
   vedi caricamenti che non conosci, segui i passi per un account violato» (10.7). Dopo un allarme dei PC, se dice che
   ora tutto torna e fra i caricamenti non ce n'è nessuno che Giovanni non conosce (Pages in ritardo, un guasto di
   GitHub), Giovanni fa «Pubblica» anche senza cambi (versione + 1) e i PC ripartono al giro dopo; se no, segue 10.7
   (11.3).
7. **Promemoria:** permessi in scadenza, chiavi con più di 12 mesi. **Spegni il cruscotto** (12.7).

**Come si tiene il timbro del gruppo.** Sul PC di Giovanni, nell'utente «Cruscotto» (solo `dpapi:`), e nella copia con
password sulla chiavetta. PC rotto: PC nuovo, gestionale, «Riprendi da una copia»; senza copia, timbro del gruppo nuovo
(10.6). Sul PC di Giovanni lavora anche Claude Code, ma in un altro utente di Windows: le chiavi vere non entrano mai
nel repository, le prove usano solo chiavi finte.

## 15 · Prove

Tutte nelle due cartelle e nelle liste di `strumenti/tutte_le_prove.py`: `prove_cruscotto.py` in `SENZA_BROWSER`,
`prove_cruscotto_browser.py` in `NEL_BROWSER` prima di `prove_16_browser.py`, che resta l'ultima. Ogni file finisce con
la riga che `giudica` riconosce («N prove, N superate, 0 da sistemare»; nel browser «N prove nel browser, N superate»).
Dati inventati dalla demo (`strumenti/demo.py`); mai internet. I server di prova (pagina e finto GitHub) usano una
porta libera scelta dal sistema (porta 0), come le altre prove, perché le due cartelle si provano insieme; per la
pagina, meglio ancora `page.route` di Playwright, che fa finta di essere `raw.githubusercontent.com`, così la CSP resta
quella vera. Le porte 5811 e 5812 servono solo per le dimostrazioni a mano.

| Prova | Dove | Cosa dimostra |
|---|---|---|
| **Nomi trappola:** pazienti «Trappola Fittizia» con codici fiscali, email e telefoni finti; testi trappola in note, appunti, attività, messaggi, motivi di chiusura; medici Fintini, Esempietti, Provolo; contatti della struttura. Si costruiscono tutti i pacchetti di tutti i pubblici | senza browser | nessun testo trappola esce; ogni testo è uno di quelli permessi; Reparto senza incassi |
| **Numeri:** i pacchetti della demo contro `riepilogo_periodo`, `live.riepilogo` e `cassa.riepilogo_mese` chiamati a parte, a più ore del giorno; due strutture con pagamenti | senza browser | i numeri sono quelli delle pagine Riepilogo; somme giuste; mai gli incassi di un'altra struttura |
| **Controlli C1–C13** sugli esempi buoni e sui negativi del kit (almeno uno per regola), con gli stessi vettori in Python e in JavaScript, compresi un importo scritto `460` e una stanza «Unità operativa» | senza browser e nel browser | ogni negativo scartato con la regola e il messaggio di `attesi.json`; Python e pagina danno lo stesso esito |
| **Busta:** si apre; poi un carattere cambiato, timbro di un'altra struttura, chiave di un altro pubblico, generazione sbagliata, elenco più vecchio o firmato da altri, pacchetto oltre 2 MB | senza browser | tutto rifiutato tranne il primo caso |
| **Riempimento:** «oggi» a multipli di 4096 byte, «storico» di 65.536; chi apre toglie gli spazi in fondo; un pacchetto con un numero che passa da 9 a 10; una busta senza riempimento | senza browser | il JSON aperto è quello di prima; la busta ha la stessa grandezza; quella senza riempimento è rifiutata |
| **Ritmo, con un orologio finto:** finestra, orari fissi (anche con il programma acceso a finestra aperta), `prossimo`, `fine_giornata`, lunedì e primo del mese, cambio dell'ora; storico al primo giro del giorno e al giro dopo un elenco nuovo; due strutture con orari diversi nello stesso programma | senza browser | si manda solo quando e come previsto |
| **Guardia del codice:** in `cruscotto_pacchetto.py` nessun nome vietato (`Paziente`, `note`, `cognome`, `telefono`, `email`, `pagati` fuori dal conteggio); nei file della pagina nessun `innerHTML`, `eval`, `document.write`, `Function(`, `setAttribute('style'`, `cssText` | senza browser | il codice non può nemmeno toccare quei dati |
| **Invio** contro il finto GitHub: 401, 404, 429 con `Retry-After`, 403 del limite (`x-ratelimit-remaining: 0`), 409, tempo scaduto, rinvio verso un altro indirizzo; albero del caricamento con tutti i file, rifatto da zero dopo un elenco nuovo | senza browser | messaggi giusti; il rinvio è rifiutato e il permesso non esce; i file dei pubblici tolti spariscono |
| **Controllo dello spazio `cruscotto` e degli spazi** (11.3) contro il finto GitHub e un finto Pages: un file in più, in meno o cambiato; un elenco vecchio; un commit forzato che ne sostituisce un altro (si vede dall'elenco delle attività); un ramo creato, un ramo cancellato (`after` di soli zeri), un `pr_merge`; attività su più pagine (`Link`); uno spazio `<org>.github.io`; Pages su un altro spazio; uno spazio in più; una struttura tolta («Togli»), con il suo spazio; la pagina servita con byte diversi, con un rinvio a un altro dominio, con un 404, con un 304 e un ETag debole; un elenco nuovo con un `.js` di nome nuovo e Pages ancora vecchio per 30 minuti, poi ancora vecchio dopo 60 minuti; un controllo che torna alla seconda prova; 403 del limite, 422 delle attività, 429 di Pages, 5xx e rete che cade a metà controllo | senza browser | il PC smette di mandare e crea `cruscotto-pagina` solo se il controllo non torna nemmeno rifatto; dopo «Togli» manda come prima; il ramo cancellato non dà errori, il ramo creato e l'unione si controllano come un caricamento; con il 304 conta lo sha256 di prima; con Pages vecchio per 30 minuti dopo un elenco nuovo, anche con il `.js` nuovo in 404, nessun allarme (quel giro non manda), dopo 60 minuti allarme; un controllo non fatto non dà allarme e quel giro non manda |
| **Storia e ripresa** (11.3) contro il finto GitHub: storia incompleta (l'attività dell'ultimo controllo buono non c'è più, o è oltre il massimo di pagine), anche con un commit sbagliato in `main` e con i commit di `main` che non arrivano all'ultimo commit buono; un allarme, poi un elenco nuovo firmato che torna; un allarme, poi un elenco nuovo con un albero che non torna; un allarme, poi un elenco nuovo di versione non più alta; un allarme per Pages vecchio oltre i 60 minuti, poi «Pubblica» senza cambi; l'avviso della storia chiuso, poi un allarme | senza browser | con la storia incompleta manda e crea `cruscotto-storia` con il suo testo, e il giro dopo è normale; con un commit sbagliato o con `main` che non arriva all'ultimo commit buono, allarme; dopo l'allarme riparte da solo con l'elenco nuovo che torna, anche dopo la «Pubblica» senza cambi; con l'albero che non torna o la versione non più alta resta fermo; chiuso l'avviso della storia, l'allarme si vede (chiavi diverse) |
| **Spazio della cura** (campo `cura`, 10.3) contro il finto GitHub e un finto Pages: lo spazio `<org>.github.io` vuoto, poi con solo `sw.js`, prima della data; con un file in più; con un `sw.js` con lo sha256 sbagliato; con un ramo in più che ha un altro file; con Pages che serve un `sw.js` diverso; tolto la sera dell'ultimo giorno; ancora lì dopo la data | senza browser | prima della data, vuoto o con solo `sw.js`, si manda; tolto la sera dell'ultimo giorno, nessun allarme; negli altri casi non torna |
| **DPAPI rigoroso:** su Windows vero (`prove.yml`) andata e ritorno; su Linux si finge di essere su Windows con DPAPI che non va, e un valore salvato senza `dpapi:` | senza browser | non si salva niente; il cruscotto resta spento con il messaggio di 11.4; `chiaro:` solo fuori da Windows |
| **Censimento** delle pagine e delle notifiche nuove (con la 1.12.10) | `prove_accessi.py` | sono `SISTEMA`; le notifiche `cruscotto-` non risultano «senza area» |
| **Vettori incrociati:** buste fatte da Python aperte dalla pagina; elenco firmato dallo strumento verificato dalla pagina; vettori CFRG | nel browser | Python e browser parlano la stessa busta |
| **Pagina** con buste di prova: somme, ogni riga di 6.5, Reparto senza incassi; browser vecchio (si toglie `crypto.subtle`); pagina dentro un riquadro | nel browser | la pagina dice sempre la verità sui dati; il messaggio giusto; dentro un riquadro si ferma |
| **Elenchi e buste vecchi o dal futuro,** in un browser senza dati: un elenco più vecchio di quello citato dalle buste valide o di quello che serve al collegamento; `raw` finto che dà l'elenco vecchio per 5 minuti dopo uno nuovo, all'apertura e a pagina aperta; una busta con `creato` oltre adesso + 10 minuti | nel browser | nei primi minuti «arriva un elenco nuovo, attendi qualche minuto», poi i numeri; l'elenco ancora vecchio dopo circa 10 minuti è rifiutato; la busta dal futuro si mostra con il suo avviso, non si salva come ultima vista e non blocca quelle dopo |
| **Service worker:** la pagina si apre con un service worker dello stesso sito già registrato | nel browser | lo toglie, non usa la chiave e dà il messaggio di 6.5 |
| **Cura di 10.7,** in Chrome e Firefox veri: un service worker finto registrato prima, poi al suo indirizzo il file della cura (`sw.js`), con una scheda del sito rimasta aperta | nel browser | il service worker finto sparisce e la scheda si ricarica |
| **Iniezione:** un nome di stanza «furbo» si vede come testo; un `<img onerror>` è scartato da C12 | nel browser | niente codice dai dati |
| **Rete:** tutte le richieste registrate; solo host permessi; il pezzo dopo `#` mai in un indirizzo o in un Referer; zero violazioni della CSP | nel browser | la chiave non esce |
| **Configura** sulla demo (porta 5001): attivazione, nomi sul cruscotto (partono da «Stanza 1»; «Sala n° 1 & 2» non si salva), «Vedi cosa viene mandato» | nel browser | funziona, dice perché un nome non va e non mostra mai il permesso |
| **Strumento:** copia con la password creata dallo strumento, struttura, cambio di chiave, elenco, password sbagliata; ogni caricamento è un commit solo con file ed elenco; «Pubblica» con il campo nascosto `cura`; «Controlla», anche con la storia incompleta e con la pagina servita diversa | nel browser | l'elenco si verifica, anche con `cura`; la password sbagliata non apre; «Controlla» trova i problemi del controllo di 11.3, mostra i caricamenti letti e dice la storia incompleta con il suo testo (14) |
| **Password dello strumento** (ruolo `gruppo`, 14): da 127.0.0.1 senza sessione, una pagina dello strumento, Configura e un POST senza `Origin`; password sbagliata; troppi tentativi; sessione scaduta dopo 15 minuti senza attività, con l'orologio finto; la sessione di prima dopo un riavvio del gestionale; una password di meno di 12 caratteri; la password dimenticata rifatta da 127.0.0.1 | senza browser | tutto rifiutato; oltre il limite i tentativi si bloccano per un quarto d'ora, come in `accessi.py`, anche con la password giusta, e la pagina lo dice; a sessione scaduta o dopo un riavvio la password si richiede; la password corta non si crea; dalla porta la password non si rifà |
| **Trasmettitore:** da CSV a FHIR a busta; celle sospette; `chiave_stanza` sbagliata; giorni passati con `da-fare`; `minuti-turno` senza le mezze giornate; `incassi` senza `pagamenti`; file di «oggi» vecchio o di un altro giorno; `creato` nel futuro. Con l'orologio finto e il finto GitHub, come il programma: impostazioni, attivazione, giri e controlli di 11.3 e 11.4, anche una storia incompleta e un allarme | senza browser | scarta, o non manda, con il messaggio giusto in `esito.txt`; avviso della storia incompleta e allarme in `esito.txt` con i testi di Configura; nei giorni passati `da-fare` diventa `da-segnare` |
| **Validatore HL7** (`strumenti/valida_fhir.py`, Java): esempi e pacchetti della demo, `-version 4.0.1 -tx n/a -language it`, con `-ig` sulle definizioni | a parte, prima di ogni versione del formato | 0 errori e solo i tipi di avviso attesi (8.10); sui negativi, gli errori attesi per quelli che il validatore vede: somme e strati li prende solo C1–C13 |
| **Eseguibile e Setup** (`CREA_EXE.bat` e `CREA_SETUP.bat`, o `strumenti/wine/`), poi `strumenti/prove_installato.py` | Windows o Wine | `cryptography` c'è; una busta di prova si chiude e si apre; cruscotto spento |

Il ramo `lavoro-cruscotto` si manda su GitHub a ogni passo e prima di ogni pausa (già deciso da Giovanni per i rami
`lavoro-<nome>`). Su Windows vero `prove.yml` parte da solo sui rami `ccr-*`; per `lavoro-cruscotto` si avvia a mano
dopo il push (`workflow_dispatch`, «Run workflow» nella pagina Actions): se una sessione nel cloud non può farlo, lo fa
Giovanni con un clic. Il via di Giovanni serve per pubblicare una versione e per toccare il programma della clinica.
Prima di consegnare, `strumenti/cerca_dati_veri.py` se ci sono file veri.

## 16 · Tappe e stime

Giornate di lavoro di chi costruisce.

| Tappa | Cosa | Giornate | Si consegna | Serve Giovanni? |
|---|---|---|---|---|
| 0 | risposte alla sezione 19 (tappa fatta il 13/12/2026) | 1 ora sua | decisioni | sì |
| 1 | formato: catalogo, definizioni 1.0.0 (dagli esempi di qui, con i profili nuovi), C1–C13 in Python e JavaScript con gli stessi vettori, esempi e un negativo per regola, validatore | 3 | prima parte del kit | no: la base canonica è una costante |
| 2 | busta (con il riempimento), elenco con la lista dei file, strumento del gruppo (timbro, copia con password creata, pubblici, collegamenti, QR, elenco) e la sua password (14), vettori incrociati (buste fatte in Python e aperte dal browser) | 3,5 | strumento che lavora su una cartella | no |
| 3 | pagina: dal prototipo, CSP (la regola che dice alla pagina da dove può leggere), stati di 6.5, somme, controllo dei service worker e file della cura di 10.7, prove nel browser | 3,5 | pagina che gira in locale | no |
| 4 | programma: pacchetti, Configura, invio a orari fissi, controlli dell'albero (l'elenco dei file di uno spazio), degli spazi, della storia dei caricamenti (attività, storia incompleta, ripresa dopo un allarme), della pagina servita da Pages e dello spazio della cura (con il campo `cura` in «Pubblica»), DPAPI rigoroso (i segreti si salvano solo se Windows li protegge), menu, censimento (la lista delle pagine e di chi le può aprire), notifiche, due cartelle | 5 | programma che manda a una cartella o al finto GitHub | no |
| 5 | kit: trasmettitore (script, con le sue impostazioni, l'attivazione e lo stesso giro del programma), CSV, `controlla.html`, Centro Sud finta | 2 | kit | no |
| 6 | guida con immagini e video nelle due cartelle, novità, lista di controllo per il confronto di ogni giorno | 1,5 | guida | no |
| 7 | versione 1.12 di prova: eseguibile e Setup, prove su Windows e con Wine (che fa girare i programmi Windows su Linux), revisione indipendente | 2 | Setup di prova | sì: il via per la versione; il nome dell'organizzazione, se c'è già (8.2) |
| 8 | prova vera: organizzazione, account delle macchine, pubblicazione; la versione messa a mano alla clinica la prima volta (12); sul PC di Giovanni Python, se manca, e le operazioni pianificate di Centro Sud finta; attivazione della clinica e di Centro Sud finta «in prova», una settimana di osservazione, correzioni | 1, più 1 settimana | cruscotto acceso | sì: prima della tappa, il nome dell'organizzazione (8.2); prima dell'accensione, chi segue la privacy nel gruppo; il via per pubblicare; circa un'ora e mezza più 20 minuti per struttura; 5 minuti al giorno per il confronto |
| dopo | modulo della 1.13, quando arriva nel ramo principale | 2 | cruscotto come modulo | il via per la versione |

In tutto circa **22 giornate** fino alla prova (fra 19 e 24), più la settimana di prova, più circa 2 giornate per il
modulo della 1.13: fra 21 e 26 in tutto. **Parte subito, ora che le risposte ci sono:** tutto tranne il caricamento
vero, su una cartella o sul finto GitHub e con un timbro del gruppo finto; gli incassi si costruiscono e restano
(domanda 3).

**Criteri della settimana di prova.** Per 5 giorni di apertura di fila: 1) nel collegamento Prova la clinica e Centro
Sud finta hanno sempre dati di non più di 45 minuti durante la finestra; 2) i numeri sono uguali alle pagine Riepilogo
(la lista di controllo del confronto quotidiano); 3) nessun «dati non validi» e nessun pacchetto scartato da C1–C13;
4) la segreteria non nota rallentamenti; 5) caricamenti solo agli orari fissi, o alle riprove dopo un errore di rete
(11.4); 6) «Controlla» dello strumento tutto a posto. Se va, «Metti in servizio»; se no, si corregge e si rifà la
settimana.

**Dopo la prima versione** (**scelta nostra**): porta 3, controllo del CSV nel browser, pubblici per una sola struttura,
foglio PDF, vista Confronto (circa 2–3 giornate in tutto); trasmettitore eseguibile e primo fornitore vero 2–4 giornate;
medici 1–2 (formato 1.1), se servono (**decisa da Giovanni**, domanda 6); servizio online (strada C) 8–10. Anche:
«Ripara dopo un attacco» nello strumento (10.7), circa mezza giornata: legge commit e attività, trova gli indirizzi
degli script estranei, ci mette il file della cura e mostra a Giovanni cosa ha fatto; nella prima versione questi passi
li fa Giovanni con chi costruisce, con il file della cura pronto e provato. E il controllo degli `id` degli spazi (uno
spazio cancellato e rifatto con lo stesso nome ha un `id` nuovo) e degli eventi dell'organizzazione
(`GET /orgs/<org>/events`): nella prima versione no, perché la pagina servita vede già una pagina diversa, da qualsiasi
spazio venga, mentre gli eventi costano una chiamata in più a giro e non si sa se mostrano gli spazi cancellati
(**INCERTO**).

## 17 · Rischi e cose non verificate

1. **Pagina falsa da chi prende l'account GitHub di Giovanni o lo spazio `cruscotto`:** per poco tempo (di notte, nel
   fine settimana) può servire una pagina falsa e lasciare nei browser che la aprono un service worker che resta anche
   dopo: ruba le chiavi di quei browser, anche quelle nuove, finché non si toglie. Uno spazio `<org>.github.io` con
   Pages può farlo per tutto il sito, quindi anche per `/cruscotto/`. Un cambio con un commit si scopre al primo giro
   dei PC dopo, dall'elenco delle attività dello spazio (11.3). Uno senza commit si scopre se è online durante un giro,
   perché i PC scaricano anche la pagina come la serve Pages, senza seguire i rinvii (11.3): un dominio personalizzato
   impostato su Pages (la pagina rimanda all'altro dominio, e la chiave dopo il `#` seguirebbe il rinvio), Pages spento
   o servito da un altro ramo o spazio, lo spazio `cruscotto` rinominato e rifatto con lo stesso nome. Resta un rischio,
   che teniamo: un cambio senza commit fatto di notte e tolto prima del primo giro non si vede. Non si vede nemmeno uno
   spazio privato: i PC leggono gli spazi senza permesso e della pagina servita controllano solo `/cruscotto/`, quindi
   uno spazio `<org>.github.io` privato con Pages potrebbe mettere un service worker su tutto il sito; nel piano
   gratuito uno spazio privato non dovrebbe poter avere Pages, e per averlo chi ha preso l'account dovrebbe cambiare
   piano (**INCERTO**, da verificare sulla pagina di GitHub). Comunque non si impedisce: fermare l'invio è un allarme,
   non protegge chi legge, e il rimedio va fatto nell'ordine di 10.7. Difese: verifica in due passaggi obbligatoria,
   nessuna app esterna approvata, permessi classici bloccati e niente spazi e Pages creati dai membri
   nell'organizzazione (11.6); strumento in un utente di Windows a parte, con una password sua (14), che però non
   protegge da un programma a cui, nell'altro utente, dai i permessi di amministratore (lì approva solo installazioni
   che conosci); regola sul ramo; lista firmata di tutti i file (10.3).
2. **DPAPI vale quanto la password di Windows**, e molti PC di segreteria entrano senza: guida, e revoca subito in caso
   di furto. **Collegamenti che scappano:** il pezzo dopo il `#` non va al sito, ma resta nella cronologia e nei
   segnalibri del browser, che se sono sincronizzati finiscono sui server di Google, Apple, Microsoft o Mozilla
   (Firefox), e le estensioni possono leggerlo (10.5). Si cambia la chiave, che protegge le buste dopo, non quelle già
   scaricate (10.6).
3. **Regole di GitHub.** Le condizioni di Pages vietano «transazioni sensibili» come password o carte; noi pubblichiamo
   una pagina statica e buste chiuse. È la nostra lettura, da rileggere con Giovanni prima della tappa 8.
4. **Da misurare nella prova:** i limiti di `raw` con molti spettatori; la grandezza degli spazi dopo i caricamenti
   forzati; il tempo di `riepilogo_periodo` sul database vero; il peso dell'eseguibile e del Setup su Windows (già
   nella tappa 7).
5. **Verificati** sulle pagine di GitHub: regole sul ramo e verifica in due passaggi obbligatoria anche nelle
   organizzazioni gratuite; il collegamento che precompila il permesso; i permessi a grana fine creati dal proprietario
   passano senza approvazione, quelli degli altri membri (l'account delle macchine) vanno approvati (11.6); durata fino
   a 366 giorni; un account delle macchine gratuito è permesso (Terms of Service, B.3); l'elenco delle attività di uno
   spazio (`GET /repos/{owner}/{repo}/activity`) esiste, si legge senza permesso per uno spazio pubblico e dà
   caricamenti normali e forzati e rami creati e cancellati, con `before` e `after`, e non stelle, copie, segnalazioni e
   richieste di modifica (11.3); senza permesso l'API dà 60 chiamate l'ora per indirizzo (20); Pages risponde 304 a
   `If-None-Match` e, con un dominio personalizzato, rimanda `<org>.github.io/<spazio>/` all'altro dominio con un 301
   (provati su tre progetti pubblici). I vettori CFRG ci sono e una HPKE in JavaScript sopra WebCrypto li apre tutti
   (10.4). Visto nel codice della 1.12.10: il gestionale di un secondo utente di Windows si apre sulla prima porta
   libera fra 5001 e 5009, e chi arriva da 127.0.0.1 è «il PC principale», senza password (14 e punto 10). **Non
   verificati:** l'intestazione con la scadenza del permesso (`GitHub-Authentication-Token-Expiration`), annunciata da
   GitHub per i permessi personali, non provata con un permesso a grana fine: se manca, la data si chiede in Configura;
   la busta in un browser vero e il controllo dell'albero su GitHub (provati in Node e su una cartella del PC, 10.4); i
   browser dei televisori (per uno schermo meglio un piccolo PC con Chrome o Edge); dell'elenco delle attività, da
   provare sul finto e sul vero GitHub prima della tappa 4: se senza `ref` dà i cambi di tutti i rami (se dà solo
   `main`, per gli altri rami si torna agli eventi pubblici), per quanto tempo GitHub tiene le attività, con quanto
   ritardo compaiono, su quale campo le ordina, quali `rel` dà `Link` e cosa danno `before` e `after` per un ramo creato
   o cancellato (11.3); la cache di 10 minuti di Pages (`max-age=600`, vista, non scritta); se l'elenco delle
   pubblicazioni di Pages si legge senza permesso (allora si usa in più).
6. **Conti verificati solo sulla demo e su Linux:** la settimana di prova confronta il cruscotto con le pagine
   Riepilogo. Il programma conta in due modi (Riepilogo del periodo e Statistiche) e altri gestionali conteranno ancora
   diversamente: per questo «Come si contano» e la tabella degli stati.
7. **Altro:** orologio sbagliato (controllo in 11.4); buste pubbliche che un computer quantistico potrebbe aprire un
   giorno (numeri aggregati: lo accettiamo); Giovanni unico custode del timbro del gruppo (per questo la copia); la
   1.13 non ha una data, e il modulo chiede un tipo di aggancio nuovo (12.8).
8. **Le buste vecchie non spariscono:** lo spazio dati tiene solo l'ultimo invio, ma copie (fork), archivi pubblici
   degli eventi e commit non più collegati possono restare leggibili per chi li cerca (4.2). Chi ha la chiave di una
   generazione apre tutte le sue buste, anche vecchie: con chiavi di 12 mesi (**scelta nostra**), un collegamento che
   scappa all'undicesimo mese apre anche gli undici mesi prima, per chi li ha conservati (solo numeri aggregati, 10.6).
9. **Fuori dal cruscotto, visto nel codice:** `invii.manda_whatsapp()` e `invii.registra_numero()` aprono la
   connessione senza `contesto_tls()`: da sistemare a parte.
10. **Lo strumento sullo stesso PC dello sviluppo.** 127.0.0.1 è di tutti gli utenti del PC e, dalla 1.12.10, chi arriva
    da lì entra come «PC principale», senza password (`accessi.py`; `solo_dal_gestionale` in `app.py` lascia passare
    anche un POST senza `Origin`): senza altro, mentre lo strumento è aperto, un programma dell'utente dello sviluppo
    (un assistente, un pacchetto npm o pip, un'estensione) potrebbe usarlo. Lo chiude la password propria dello
    strumento, che nel ruolo `gruppo` vale per tutte le pagine, anche da 127.0.0.1 (14); i passi di 11.6 (niente avvio
    con Windows, «Esci» invece di «Cambia utente», uscire a lavoro finito) restano come igiene. **INCERTO**, da guardare
    sul PC di Giovanni: se il suo utente di tutti i giorni è amministratore (meglio standard: un amministratore può
    prendersi i file dell'altro utente); se lì ci sono chiavi SSH o permessi classici del suo account GitHub. Le chiavi
    SSH scrivono in `cruscotto` anche con le app esterne bloccate: il passo 1 di 11.6 fa togliere quelle che non usa, e
    un caricamento fatto con una di quelle rimaste i PC lo vedono al giro dopo (11.3); i permessi classici li ferma il
    blocco del passo 1 di 11.6 (non provato con un account proprietario); per Git conviene il gestore delle credenziali,
    che di solito passa da un'app OAuth e quindi resta fuori dall'organizzazione (da controllare). Un secondo account
    proprietario dell'organizzazione, solo per «Cruscotto», non lo usiamo (**scelta nostra**): le condizioni di GitHub
    (Terms of Service, B.3 «Account Requirements», in vigore dal 27 aprile 2026) dicono «One person or legal entity may
    maintain no more than one free Account», e un account delle macchine «is used exclusively for performing automated
    tasks».

## 18 · Le scelte fatte da noi

| Scelta | Perché | Se Giovanni decide diversamente |
|---|---|---|
| Dati su GitHub, organizzazione nuova (**decisa da Giovanni**, domanda 1); uno spazio per PC, letti da `raw` | niente file eseguibili; permesso per un solo spazio; gratis | alternativa scartata da Giovanni: con lo spazio web del gruppo cambiano caricamento (WebDAV o FTPS) e CSP, dopo la prova sui file eseguibili |
| Pagina, definizioni, kit ed elenco nello spazio `cruscotto`, mai nel progetto delle versioni (**decisa da Giovanni**, domanda 1) | lì scrive solo lo strumento | alternativa scartata da Giovanni: con un dominio del gruppo cambiano base canonica e passi di pubblicazione |
| Busta a chiave pubblica e timbri; chiavi di lettura mai sui PC che mandano | un PC rubato non legge; nessuno firma al posto di un altro | con una chiave uguale per tutti si risparmia poco e ogni PC legge tutto |
| Una busta per pubblico | quello che Reparto non deve vedere non c'è nel suo pacchetto | un pacchetto solo, con la pagina che nasconde, sarebbe meno sicuro |
| Due file: «oggi» ogni 30 minuti (**decisa da Giovanni**, domanda 4), «storico» una volta al giorno | la pagina rilegge solo il file piccolo | un file solo farebbe ricaricare centinaia di KB ogni mezz'ora |
| Ritmo fisso, si manda sempre | l'ora dei caricamenti non dice quando succede qualcosa | mandare solo quando cambia farebbe meno caricamenti ma direbbe di più |
| Un modo solo di contare, quello del periodo, anche per oggi | le somme tornano fra giorni, settimane e strutture | con il modo del Riepilogo live «fatti» avrebbe due significati sulla stessa pagina |
| Niente compressione nella 1.0 | pacchetti sotto il MB; meno lavoro per i fornitori; niente requisiti in più per il browser | si aggiunge con un campo nell'intestazione (busta 2) |
| Storia fino al primo del mese scorso | al massimo 61 giorni per chiamata; tempo contenuto | una storia lunga si aggiunge dopo aver misurato i tempi |
| Mezze giornate libere: per stanza su settimane e mesi; prossimi 8 giorni (oggi e i 7 dopo) solo in totale | sono le «stanze libere» promesse, senza orari dei medici | per stanza o per giorno nel futuro direbbero troppo |
| Niente soglie sui numeri piccoli, ma regole di grana (9.4; **decisa da Giovanni**, domanda 5) | una soglia si aggira sottraendo i periodi e svuota il cruscotto | alternativa scartata da Giovanni (soglia 3): circa una giornata e una versione 1.1 |
| Strutture «in prova», «in servizio», «spenta», e il pubblico Prova; «Togli» mette `spenta` e lascia la struttura nell'elenco con il suo spazio | numeri finti o nuovi mai nelle somme della Direzione; i PC non si fermano per lo spazio di una struttura tolta | senza, una struttura nuova si vedrebbe subito da tutti |
| Pubblici iniziali: Direzione, Reparto, Prova, per tutto il gruppo | il caso più semplice | i pubblici per una sola struttura arrivano dopo la prima versione, dallo strumento, senza cambiare il formato |
| Strumento del gruppo dentro il gestionale sul PC di Giovanni | niente passi tecnici; caricamenti automatici | senza il gestionale sul suo PC: file HTML con password e caricamenti da pagina web (+2 giornate) |
| Attivazione senza segreti, permesso incollato a parte, due impronte al telefono | un testo copiato male o intercettato non fa danni | non c'è una via più semplice che sia sicura |
| Permessi con scadenza di un anno e promemoria | un permesso dimenticato smette da solo | senza scadenza, niente promemoria ma un rischio in più |
| Lista firmata di tutti i file di `cruscotto`, un commit solo per caricamento; a ogni giro i PC controllano commit e attività dello spazio, spazi dell'organizzazione e pagina servita e, se non torna, smettono | un cambio con un commit si scopre al primo giro dopo, uno senza commit se è online durante un giro; uno fatto di notte senza commit e tolto prima del giro non si vede (17, punto 1) | con il solo controllo di `index.html` un service worker passerebbe |
| Controllo non fatto (rete, limite di GitHub) diverso da controllo che non torna | un errore di rete non ferma tutti i PC con un allarme falso | — |
| La storia dei caricamenti di `cruscotto` dall'elenco delle attività dello spazio (`…/activity`) | dà solo i cambi dei rami (caricamenti normali e forzati, rami creati e cancellati), con `before` e `after`; stelle, copie e segnalazioni di estranei non ci sono e non la riempiono | — |
| I PC controllano anche la pagina come la serve Pages (`<org>.github.io/cruscotto/`, senza seguire i rinvii); per 60 minuti da quando trovano un elenco nuovo valgono anche i byte di prima, e un file nuovo ancora in 404 è un controllo non fatto | si vedono anche i cambi senza commit (dominio personalizzato, Pages spento o servito da altrove, pagina rifatta), se sono online durante un giro; `github.io` non conta nel limite delle chiamate | senza, quei cambi si vedrebbero solo se lasciano un commit |
| Storia incompleta (il PC non arriva all'ultimo controllo buono) non è un allarme: controlla commit di `main`, albero e pagina servita e, se tornano, manda con la notifica `cruscotto-storia` (chiave diversa da quella dell'allarme) | una struttura chiusa un mese non si ferma da sola; Giovanni lo sa e apre «Controlla» | come allarme fermerebbe i PC dopo una chiusura lunga, senza un attacco |
| Dopo un allarme i PC ripartono da soli, al primo giro con un elenco nuovo firmato, di versione più alta di quella dell'allarme (la più alta vista fino a quel giro), e un controllo che torna | il rimedio di 10.7 finisce sempre con «Pubblica»; dopo un allarme senza attacco (Pages in ritardo, un guasto di GitHub), se «Controlla» dice che tutto torna, basta una «Pubblica» senza cambi: nessun passo sui PC | a mano su ogni PC, con l'assistenza remota |
| DPAPI (la protezione dei segreti di Windows) obbligatorio e rigoroso su Windows: niente ripiego su `chiaro:` (il segreto salvato leggibile) | nessun segreto leggibile salvato, nemmeno per un momento | oggi non conosciamo PC dove DPAPI non va |
| Impronte di 20 caratteri (100 bit) | si leggono al telefono e bastano per anni | più corte sarebbero deboli |
| Codici neutri delle strutture, salvati in `impostazioni` | su GitHub non si vedono i nomi delle strutture (nello spazio `cruscotto` si vede l'account di Giovanni); il database non cambia | con nomi parlanti, chiunque vedrebbe quali strutture ci sono |
| Centro Sud finta dal trasmettitore (script), nel pubblico Prova; sul PC di Giovanni (**decisa da Giovanni**, domanda 2) | prova la strada del kit da capo a fondo | l'eseguibile del trasmettitore arriva con il primo fornitore |
| Codice della pagina e del kit dentro le due cartelle (`cruscotto_pagina/`) | passa da allineamento e prove; lo strumento lo pubblica dal programma installato | fuori dalle cartelle resterebbe senza prove |
| CSV per chi non ha FHIR, tradotto dal trasmettitore del kit | il fornitore scrive solo un CSV; formato e controlli restano i nostri | senza, entra solo chi sa scrivere FHIR |
| Esce su una 1.12 dopo la 1.12.10, spento; modulo con la 1.13 (**decisa da Giovanni**, domanda 2) | la 1.13 non ha data; l'adattamento serve comunque | alternativa scartata da Giovanni: con «dopo la 1.13» aspetta anche la prova (domanda 2) |
| Strumento in un utente di Windows a parte | DPAPI non protegge dagli altri programmi dello stesso utente, dove lavorano Claude Code e gh; l'utente a parte protegge i file e DPAPI, non la porta (14) | nello stesso utente un programma potrebbe leggere timbro del gruppo e chiavi |
| Password propria dello strumento: nel ruolo `gruppo` per tutte le pagine, anche da 127.0.0.1 e Configura compresa; almeno 12 caratteri; sessioni solo in memoria, che finiscono dopo 15 minuti senza attività e uscendo da «Cruscotto»; prima delle azioni delicate non si richiede, basta la sessione; dimenticata, si rifà solo dall'utente «Cruscotto» | 127.0.0.1 è di tutti gli utenti del PC: senza password, un programma dell'altro utente userebbe lo strumento (14; 17, punto 10) | senza, resta solo lo strumento aperto il meno possibile, che accorcia il tempo ma non chiude il buco |
| Come igiene, strumento aperto solo mentre serve: niente avvio con Windows, si entra dopo «Esci» dall'altro utente e si esce a lavoro finito | meno tempo con lo strumento aperto e l'altro utente acceso (11.6, passo 5) | può restare aperto più a lungo: la porta la chiude la password |
| Nell'utente dello strumento niente aggiornamenti automatici | un Setup cambiato nel progetto delle versioni non arriva da solo dove stanno le chiavi (9.1) | con gli aggiornamenti automatici lo strumento si aggiorna senza che Giovanni scelga |
| Account GitHub delle macchine per i permessi dei PC, con un nome neutro, usato solo nell'utente dello strumento | il nome di Giovanni non compare negli invii; un permesso dei PC non scrive mai la pagina | con l'account di Giovanni basta un clic sbagliato |
| Organizzazione con verifica in due passaggi obbligatoria, nessuna app esterna approvata, permessi classici bloccati, niente spazi e Pages creati dai membri | meno modi di prendere lo spazio `cruscotto` o di aprire un `<org>.github.io` | — |
| Niente secondo account proprietario per l'utente «Cruscotto»; nel passo 1 di 11.6 si tolgono le chiavi SSH e i permessi classici che non si usano | le condizioni di GitHub permettono un solo account gratuito a persona, più quello delle macchine solo per lavori automatici (17, punto 10) | — |
| La chiave resta nel collegamento | schermi e segnalibri si riaprono da soli | salvarla nel browser (IndexedDB) si può aggiungere dopo; ogni dispositivo andrebbe attivato a mano |
| Chiavi dei pubblici per 12 mesi | meno collegamenti da ridistribuire | 3 mesi: si apre meno storia con una chiave scappata |
| La pagina non usa service worker e toglie quelli che trova | un service worker resta nel browser anche dopo | — |
| Campo facoltativo `cura` nell'elenco: fino a una data, i PC accettano uno spazio `<org>.github.io` con Pages e solo il file della cura, in ogni ramo e come lo serve Pages; lo spazio si crea dopo la «Pubblica» con il campo e si toglie la sera dell'ultimo giorno (10.3) | durante il rimedio di 10.7 i PC continuano a mandare; senza il timbro del gruppo nessuno scrive l'elenco | senza, i PC restano fermi per le settimane della cura |
| Nomi delle stanze neutri («Stanza 1»…) | il nome può dire il tipo di esame | si cambiano in Configura |
| Invii a orari fissi | l'ora dei caricamenti dice, a mezz'ora, se e da quando il PC è acceso, non il minuto in cui si accende | — |
| Buste riempite a grandezze fisse | la grandezza non dice quando cambia un numero | — |
| Dopo un elenco nuovo, storico rimandato e albero (l'elenco dei file dello spazio) rifatto da zero | il lucchetto nuovo vale subito anche per lo storico | — |
| Elenco più vecchio di quello citato dalle buste: riletto per circa 10 minuti, poi rifiutato | anche un browser nuovo si accorge di un elenco rimesso indietro, senza falsi allarmi mentre `raw` dà ancora quello vecchio | — |
| Password della copia creata dallo strumento | con una password debole i 600.000 giri servono a poco | Giovanni può sceglierla lui, se lunga |
| Al telefono legge chi sta al PC, confronta Giovanni | un «sì» distratto non basta | — |
| Niente foglio PDF nella prima versione; QR sullo schermo | PDF e appunti finiscono in cartelle sincronizzate | il foglio si aggiunge dopo |
| Rimandati: porta 3, controllo del CSV nel browser, pubblici per una sola struttura, foglio PDF, vista Confronto | prima versione più piccola e provata | si aggiungono dopo senza cambiare il formato |
| «Ripara dopo un attacco» dopo la prima versione: nella prima, i passi di 10.7 li fa Giovanni con chi costruisce, con il file della cura pronto e provato | prima versione più piccola; un attacco è raro e il rimedio va seguito con attenzione | circa mezza giornata in più (16) |
| `id` degli spazi ed eventi dell'organizzazione dopo la prima versione | la pagina servita vede già una pagina diversa, da qualsiasi spazio venga; gli eventi costano una chiamata in più a giro (16) | si aggiungono nella prima versione, con le loro prove |
| CSV senza colonna `medico`, con `chiave_stanza` | niente medici nella prima versione; settimane e mesi non si spezzano se una stanza cambia nome | i medici tornano con un CSV nuovo |
| Un solo limite di 40 caratteri per i nomi, lettere anche accentate | Python e pagina danno lo stesso esito | — |
| `id` della stanza aggiunto alle righe di `riepilogo_periodo` (la funzione del Riepilogo del periodo) | accoppiare due elenchi per ordine è fragile | — |
| Profili (le regole che dicono quali campi può avere una risorsa) per `Organization` e `Location`; `measure-population` (la popolazione che R4 chiede) nelle misure con minuti ed euro | il validatore HL7 scarta un telefono o un'email; le misure sono R4 corrette | — |
| Minuti occupati contati sulle mezze giornate con un medico | le somme tornano e il programma dà già il numero | — |
| Storni e rimborsi non si sottraggono | come il nostro programma | — |

## 19 · Domande per Giovanni

Solo quelle che cambiano cosa si costruisce e a cui potevi rispondere solo tu, dalla più importante. Le risposte ci
sono: il 13/12/2026 hai scelto tutte le nostre proposte, che ora sono **decise da Giovanni**. Le domande restano come
erano, perché spiegano le ragioni delle scelte; in fondo a ognuna c'è la risposta.

**1. Dove mettiamo pagina e dati?** Da qui dipende anche l'indirizzo fisso dei formati, che resterà per anni nei
pacchetti degli altri gestionali. (a) Un'organizzazione GitHub nuova e gratuita, solo per il cruscotto; (b) lo spazio
web del gruppo: il programma carica in un altro modo (WebDAV o FTPS), e solo con la conferma scritta di chi lo gestisce
che lì si servono solo file, perché chi ruba un permesso potrebbe caricare file `.php` o `.htaccess` che il server
esegue (4.2); (c) la pagina su un indirizzo del gruppo e i dati su GitHub: cambiano base canonica e passi di
pubblicazione. In nessun caso il progetto delle versioni. **Proposta: (a)**, e ci serve il nome dell'organizzazione (è
pubblico: va bene neutro). Con (a) servono anche un secondo account GitHub per gli invii dei PC (10.1) e un utente di
Windows a parte per lo strumento (14): sono scelte nostre, in 18.

**Risposta di Giovanni (13/12/2026): (a).** Il nome dell'organizzazione lo dà Giovanni prima della prova vera (tappa 8);
fino ad allora nel documento resta `<org>`.

**2. Con quale versione esce, e dove gira la prova?** (a) Dopo la 1.13, come modulo: la 1.13 non ha ancora una data e
anche la settimana di prova aspetterebbe; (b) su una 1.12 dopo la 1.12.10, spento finché non lo accendi; quando arriva
la 1.13 diventa un modulo (circa 2 giornate, che servono in tutti e due i casi); costa circa 1 giornata in più.
**Proposta: (b).** Per la settimana di prova: Centro Sud finta gira sul tuo PC, nell'utente dello sviluppo (il tuo
utente di tutti i giorni, dove lavora Claude Code), come operazione pianificata di Windows, con il Python di Claude
Code o, se manca, uno che installa chi costruisce (11.6, **INCERTO**); quindi il PC deve restare acceso negli orari di
apertura (se è spento, il cruscotto lo mostra «ferma», che è anche una prova); e ogni giorno qualcuno confronta il
collegamento Prova con le pagine Riepilogo del programma (circa 5 minuti, con una lista di controllo): proponiamo te.
Va bene? Se no: Centro Sud finta su un altro PC Windows sempre acceso, e il confronto fatto da una persona della
segreteria con la stessa lista; il lavoro non cambia.

**Risposta di Giovanni (13/12/2026): (b).** Per la settimana di prova, sì: Centro Sud finta sul suo PC, che resta acceso
negli orari di apertura, e il confronto di ogni giorno lo fa lui.

**3. Gli incassi vanno online?** (a) Per Direzione e Prova: per giorno numero e totale dei pagamenti, per metodo solo
settimana e mese, mai quelli di oggi; (b) solo settimana e mese, senza i giorni; (c) niente incassi. Il rischio di (a)
detto giusto: chi ha il collegamento della Direzione e sa chi è venuto in un giorno con pochi pagamenti può ricavare
quanto ha pagato e, dal prezzo, spesso quale prestazione. Con (b) o (c) cambiano le misure degli incassi, il loro
riquadro della pagina e il pacchetto della Direzione: con (b) resta solo `incassi-metodo`, per settimana e mese, senza
costi in più; con (c) un po' meno lavoro. **Proposta: (a)**; se il rischio non va bene, (b).

**Risposta di Giovanni (13/12/2026): (a).**

**4. «Oggi» ogni mezz'ora va bene anche dove c'è un solo medico?** Durante il giorno escono solo i numeri della
struttura per stato (fatti, da fare, da segnare, non presentati, disdetti), da confermare e le mezze giornate senza
medico dei prossimi 8 giorni. Dove lavora un solo medico, questi numeri dicono a chi ha il collegamento come procede la
sua giornata, e le mezze giornate libere sono le sue assenze. (a) Va bene per tutte le strutture; (b) le strutture con
un solo medico mandano solo i periodi fino a ieri: un'impostazione «solo periodi» per struttura, che scegli tu nello
strumento (il programma non decide da solo dove c'è un solo medico), circa mezza giornata in più. Lo stato di ogni
stanza «adesso» non va online in nessun caso: resta sullo schermo live del PC. **Proposta: (a).** È un tema dell'art. 4
dello Statuto dei lavoratori, da far vedere a chi segue il personale.

**Risposta di Giovanni (13/12/2026): (a).**

**5. Numeri piccoli e privacy.** (a) Nessuna soglia, con le regole di 9.4; (b) soglia 3, con i numeri piccoli uniti in
«altri»: circa una giornata, meno utilità in una clinica piccola e poca protezione, perché i numeri nascosti si
ricavano sottraendo giorni e settimane. **Proposta: (a).** E chi segue la privacy nel gruppo, che deve leggere la
sezione 9 prima che accendiamo?

**Risposta di Giovanni (13/12/2026): (a).** Chi segue la privacy nel gruppo lo dice Giovanni prima dell'accensione;
quella persona legge la sezione 9 prima di accendere.

**6. I medici vanno sul cruscotto?** (a) No, nella prima versione; (b) sì, per settimana e mese: una misura e 1–2
giornate. Sono dati di lavoratori (Statuto dei lavoratori, art. 4). **Proposta: (a)**, poi (b) se serve.

**Risposta di Giovanni (13/12/2026): (a).** Poi (b), se serve.

## 20 · Cosa resta al costruttore

- Nomi esatti di funzioni e parametri dentro i file di 12.1.
- La lista chiusa dei campi permessi per risorsa (C3), partendo dalle quattro `StructureDefinition` di
  `esempi/definizioni/` e da `script/controlla.py`, con i profili nuovi di 8.2. Prima di pubblicare la 1.0.0, i
  profili chiudono anche i campi dentro identificativi, riferimenti e codici, che oggi scarta solo C3 (8.1).
- I vettori di prova comuni di C10 e C12 in un file del kit, letto da Python e da JavaScript: oggi stanno dentro
  `script/controlla.py`. Negativi più leggeri per il kit: 14 sono copie dello storico da 634 KB e la cartella dei
  negativi pesa circa 9 MB.
- Il codice HPKE della pagina (circa 40 righe sopra WebCrypto), l'import della chiave come JWK e il riempimento (10.2);
  i vettori incrociati.
- Le chiamate all'API Git di GitHub (blob; albero con `base_tree`, o rifatto da zero dopo un elenco nuovo; commit senza
  genitori e ramo forzato negli spazi dati, un commit normale in `cruscotto`); la mappa degli errori di 11.4; il README
  iniziale di uno spazio vuoto.
- Le chiamate pubbliche del controllo di 11.3 (ultimo commit di `main`, attività, alberi, file da `raw` per commit,
  spazi dell'organizzazione, commit di `main` per la storia incompleta; gli eventi, se servono) e le loro prove contro
  il finto GitHub; quante pagine di attività e di commit leggere al massimo in un giro; da quale attività parte la
  storia alla prima attivazione, dopo una ripresa e dopo una storia incompleta (11.3). Senza permesso GitHub dà 60
  chiamate l'ora per indirizzo internet, divise fra tutti i PC che escono da lì, e anche le risposte 304 contano: un
  giro ne usa circa 4 per PC (commit, attività, albero, spazi), di più con più commit nuovi o più pagine di attività,
  con gli eventi e durante la cura (le attività e gli alberi del suo spazio), il doppio con la riprova. Le richieste
  della pagina servita e dei file della cura vanno a `github.io` e non contano. Se non bastano, le chiamate si fanno con
  il permesso del PC, che legge gli spazi pubblici con un limite più alto.
- Le richieste della pagina servita (11.3) e le loro prove con un finto Pages: rinvio, 404, 304, byte diversi, ETag
  debole, i 60 minuti dopo un elenco nuovo, anche con un `.js` di nome nuovo.
- La finestra di invio, gli orari fissi e il calcolo di `prossimo` (11.3), con le prove sull'orologio finto.
- L'aspetto della pagina dal prototipo: colori, spazi, tastiera, lettori di schermo, «movimenti ridotti».
- Il QR in SVG sullo schermo dello strumento; i passi guidati e i controlli di Pages e della regola sul ramo.
- I testi italiani: messaggi, «Come si contano», guida, novità, con parole semplici per la segreteria.
- Le misure sul database vero e su Windows: tempi di `riepilogo_periodo`, peso delle buste e dell'eseguibile, DPAPI.
- Gli agganci del modulo quando la 1.13 è nel ramo principale, compreso l'aggancio nuovo per leggere i dati.
- Centro Sud finta (11.6): come arriva il suo permesso dall'utente «Cruscotto» all'utente dello sviluppo (gli appunti
  non passano da un utente di Windows all'altro), e l'operazione pianificata deve girare anche mentre Giovanni è uscito
  dal suo utente per entrare in «Cruscotto».
- Come si rifà la password dello strumento dimenticata, solo dall'utente «Cruscotto» e mai dalla porta (14), e i testi
  delle sue pagine.
- Il campo nascosto `cura` di «Pubblica» (10.3, 14).
- Prima di ogni pubblicazione (pagina, definizioni, versione del programma): il via di Giovanni.
