# Passaggio di consegne — Gestionale Agende

Questo file serve a chi riprende il progetto senza aver visto le conversazioni in cui è
nato, cioè un altro Claude o una persona. Contiene lo stato, le decisioni e il loro
perché, i vincoli, come si costruisce, si prova e si pubblica, i problemi già risolti e le
cose aperte. Si legge una volta per intero. Poi servono `CLAUDE.md` (le regole, in ognuna
delle due cartelle) e `LEGGIMI.md` (il manuale completo, con le prove e lo storico dei
difetti).

Scritto il 5 ottobre 2026 alla versione 1.7, aggiornato il 12 ottobre 2026 alla versione 1.9
(il 19 ottobre: come una sessione di Claude può pubblicare su GitHub), il 25 ottobre 2026 alla
versione 1.9.1 (l'email con qualsiasi casella, senza bisogno della verifica in due passaggi
di Gmail), il 31 ottobre 2026 alla versione **1.10** (le fasce di ogni ambulatorio), quando
Giovanni ha chiesto di continuare il lavoro con **Claude Code** sul suo PC (vedi *Passare a
Claude Code*), il 1° novembre 2026 alla versione **1.11** (l'autoriparazione e un giro di
correzioni: vedi *La 1.11*), l'8 novembre 2026 alla **1.12** (ambulatori, riepilogo live, stampe ed
Excel, certificati: vedi *La 1.12*), lo stesso giorno alla **1.12.1** (le cose aperte chiuse e le
prove su un Windows vero: vedi *La 1.12.1*), il 9 novembre alla **1.12.2** (il riepilogo live più
chiaro e il riepilogo del periodo: vedi *La 1.12.2*), lo stesso giorno alla **1.12.3** (le esportazioni di
ambulatori e sala operatoria per giorno, settimana e mese: vedi *La 1.12.3*) , il 10 novembre alla **1.12.4**
(le esportazioni stampate meglio, dopo averle guardate pagina per pagina: vedi *La 1.12.4*), lo stesso giorno alla
**1.12.5** (interventi e ambulatori per medico: vedi *La 1.12.5*) e l'11 novembre alla **1.12.6** (il riepilogo del periodo
della sala operatoria e anche dentro la dashboard: vedi *La 1.12.6*).

## In breve

Gestionale degli appuntamenti per l'accettazione della **Clinica Posillipo** di Napoli
(Gruppo NefroCenter). Prende il posto dei file Excel con cui si gestivano le agende: stanze,
medici e turni, prenotazioni, pazienti, conferme, cassa, sala operatoria con posti letto,
email e WhatsApp ai pazienti, guide con videoguide, aggiornamenti dal programma, codice
fiscale, turni del personale (medici, infermieri, OSS e gli altri), *Dove si fa* (in quale
struttura del gruppo si fa una prestazione, per indirizzarci il paziente) e le fasce di ogni
ambulatorio (ogni turno con la sua durata delle fasce; la prestazione occupa fasce intere).

- Python, Flask e SQLite, con il server waitress su `127.0.0.1:5000`. Un solo utente, sul PC
  Windows 11 della segreteria, tutto in locale. Internet serve solo in uscita: la casella
  email della clinica (qualsiasi server SMTP), WhatsApp di Meta e gli aggiornamenti da GitHub.
- Arriva alla clinica come **un solo Setup** (Inno Setup), che contiene l'eseguibile
  PyInstaller con Python dentro. "Click e via".
- Ci sono **due varianti con le stesse funzioni**: `gestionale/` (normale) e
  `gestionale-animata/` (con icone e piccole animazioni in più). Hanno lo stesso AppId, quindi
  una si installa sopra l'altra e i dati restano.

## Le persone

- **Giovanni Silvestro**, IT del Gruppo NefroCenter, è il committente. Scrive in italiano.
  Vuole lavoro finito e verificato prima della consegna; le sue frasi, da prendere alla
  lettera:
  - "La struttura non è convenzionata, non badare alle leggi, sarà tutto in locale gestito
    da una persona."
  - "No solo la segreteria lo vede girerà su Windows 11, verrà mantenuto tutto in locale."
  - "Voglio un installer semplice con già tutto completo, click e via."
  - "Se vedi che sono gli stessi fermati e correggi, non fare 2000 errori di seguito."
  - "Non darmi cose a metà, analizza prima di darmi qualcosa."
- **Federica Corso** è all'accettazione della Clinica Posillipo ed è l'unica utente del
  programma. Le sue richieste arrivano tramite Giovanni: liste di cose da sistemare, a volte
  da WhatsApp. Il programma parla a lei: le parole devono essere semplici, mai da tecnico.
- Nei dati di partenza (`seed.py`) e in alcuni testi ci sono medici veri della clinica: il
  Dr. Galasso (endoscopia, con l'email di preparazione già pronta) e la Dr.ssa Lippiello. Le
  email sono partite finora dalla Gmail della clinica; dalla 1.12.6 l'email della struttura (firma, risposte, stampe)
  e le informative dicono segreteria@clinicaposillipolongevity.it (`servizi.EMAIL_POSILLIPO`, vedi *La 1.12.6*);
  dalla 1.9.1 va bene qualsiasi casella, e per non dipendere dalla verifica in due passaggi di Gmail è consigliata
  una casella del sito (vedi *Cose aperte*).

## Dove sta ogni cosa

| Cosa | Dove |
|---|---|
| Il codice, le prove, la documentazione | Questo repository (privato): `gestionale/`, `gestionale-animata/` |
| Le versioni pubblicate | GitHub, progetto **pubblico** `number959/gestionale-agende-versioni`: contiene solo le "Releases". Il programma legge `…/releases/latest/download/aggiornamento.json` |
| Il programma installato | Sul PC della segreteria, in `%LOCALAPPDATA%\Programs\Gestionale Agende` |
| I dati veri | Solo sul PC della clinica: `%LOCALAPPDATA%\GestionaleAgende\agende.db`, il registro `gestionale.log` e le copie in `backup\` |
| Il database delle prestazioni del gruppo | Un file Excel di Giovanni (alla 1.9 la versione 8, sei strutture, 729 prestazioni): non nel repository; si carica dal programma, *Configura → Strutture del gruppo* |

I dati veri non entrano **mai** nel repository, nelle prove, nelle immagini o nei video
della guida, né nei file consegnati. Le prove usano nomi inventati (Fintini, Esempietti,
Provolo, Testabianca, Fittizi, Esempio; email `@example.com` o `@example.it`). Se Giovanni
manda file veri (agende Excel, schermate) per capire un problema, si usano solo per capire,
fuori dal repository. Prima di ogni consegna, con i file veri a portata di mano (fuori dal
repository):

```
python gestionale/strumenti/cerca_dati_veri.py <file veri .xlsx/.csv…> --cartella gestionale \
  --cartella gestionale-animata --cartella . --ammessi lippiello,galasso,3339876543,3331234567
```

Deve finire con «Niente di grave trovato»; le parole «da guardare a occhio» devono essere
intestazioni, prestazioni o parole normali. Dal 29/11/2026 legge da sé anche i PDF delle cartelle (e i file veri in PDF)
con `pdftotext -enc UTF-8` (ogni PDF tre volte: senza opzioni, con `-layout` e con `-raw`, perché una tabella può uscire
colonna per colonna): su Windows serve un pdftotext (quello di Git per Windows, xpdf, va bene). «CONTROLLO
INCOMPLETO» vuol dire che qualche file non si è letto (elencato sopra, con il perché): non è pulito. Dalla revisione
del 29/11 legge tutti i file (anche GUIDA.PDF o Note.TXT, .tsv, .sh, Excel e database lasciati nelle cartelle); le
immagini, i video e i PDF con immagini li conta nella riga finale («da guardare a occhio»): vanno guardati, perché il
controllo legge solo il testo (i due PDF di `modelli_email` hanno il logo della clinica).
3339876543 e 3331234567 sono i numeri
d'esempio dei fogli istruzioni di due agende, usati anche nei dati di prova. Con questo
controllo, alla 1.7, sono venuti fuori tre frammenti delle agende vere rimasti dalla 1.4.1
negli esempi dell'importazione (un nome di battesimo raro, uno scritto male e un cognome,
già con i cognomi cambiati): sostituiti con nomi inventati. Alla 1.8, con un'agenda vera
arrivata dopo, uno di quei nomi inventati (l'esempio di cognome con «De») è risultato
uguale a un nome vero: cambiato di nuovo, senza scrivere quello vero da nessuna parte.
Anche i database dei Windows finti delle prove (sotto) vanno trattati come dati veri. Alla
1.9 va passato al controllo anche il database delle prestazioni del gruppo: i nomi delle
sue strutture non si scrivono nei file del progetto (prove, prova, immagini e video usano le
strutture inventate di `strumenti/catalogo_prova.py`).

## Stato alla consegna

- **I due rami** (dal 13 novembre 2026, richiesta di Giovanni: «possiamo lavorarci su un'altra branch?»): il ramo
  principale `ccr-07f8e160-7j5lup` resta quello da cui si pubblica (versioni 1.12.x e correzioni urgenti); il lavoro sui
  moduli (la 1.13, vedi *Cose aperte*) andava nel ramo `ccr-moduli`, nato dalla 1.12.6 pubblicata, poi in
  `ccr-interfaccia` e dal 28 dicembre in `lavoro-grafica`. Il nome comincia con
  `ccr-` perché le prove su Windows (`prove.yml`) partono da sole sui rami `ccr-*`. Dal ramo dei moduli non si pubblica
  mai (Giovanni: «non voglio che la nuova versione che stiamo facendo si aggiorni automaticamente, facciamo tutto in un
  ramo a parte così possiamo testare e provare prima di cambiare tutto»): `pubblica.yml` ha un primo lavoro, «Solo dal
  ramo principale», che si ferma con un errore se il ramo non è `ccr-07f8e160-7j5lup`, prima di costruire e pubblicare
  qualsiasi cosa; il programma della clinica scarica solo l'ultima release, quindi niente del ramo dei moduli le può
  arrivare. Le correzioni fatte sul principale si portano anche lì, e quando i moduli sono pronti, provati e approvati da
  Giovanni il ramo si unisce al principale e da lì si pubblica la 1.13.
- **La 1.13, la grafica nuova (28 dicembre 2026, ramo `lavoro-grafica`): in prova da Giovanni, non pubblicata.** Giovanni,
  il 28/12: «Riusciamo a mandare live l'aggiornamento grafico?» e «Manteniamo la possibilità di fare un rollback prima
  dell'upgrade grafico». Nel ramo c'è tutto: la cornice nuova e i moduli (`ccr-interfaccia`), la 1.12.11
  (`lavoro-cruscotto`) e le pagine con l'aspetto delle tavole approvate, da un foglio di stile solo
  (`static/veste-pagine.css`). Che cosa cambia, che cosa resta diverso dalle tavole e come è stata provata: *Le pagine
  con l'aspetto nuovo* nei `LEGGIMI.md`. Dal 28/12 Giovanni la prova sul suo PC, con dati inventati: `prova.py` con il
  Python della prova del cruscotto, sulla porta 5050, senza toccare niente del programma vero. Manca il suo via; come si
  pubblica e come si torna indietro: *La base 1.13 e i moduli*, più sotto.
- **Dove ci siamo fermati con la 1.13** (28 dicembre 2026, le 15:24, su richiesta di Giovanni; niente di pubblicato).
  - `lavoro-grafica` (49c9501), provato: la serie completa nelle due cartelle e su Windows (sul commit f0bfcff, poi le
    raccolte del browser toccate dall'ultima miglioria dell'Elenco); il confronto con la 1.12.11, 645 pagine e 34 diverse,
    tutte volute, e dei 49 fogli da stampare solo la guida; i Setup in Wine (installazione da zero, aggiornamento dalla
    1.12.9, programma installato, email, cruscotto, ritorno alla versione di prima). Sul PC di Giovanni c'è f0bfcff.
  - `lavoro-grafica-rev-2` (questo ramo, nato da 49c9501), da riguardare e unire: le correzioni di un secondo controllo,
    tre revisori e 32 osservazioni. La più importante: le pagine di ogni giorno facevano vedere meno righe della 1.12
    (nelle Conferme 4 visite invece di 7). Verdi nelle due cartelle mattoni, cornice (672), 110 (41) e avvisi (80); le
    altre raccolte del browser sull'ultimo commit sono rimaste a metà.
  - *Per riprendere*: 1. riguardare questo ramo e unirlo a `lavoro-grafica`; 2. rifare la serie completa, Windows, il
    confronto e i Setup in Wine, e le immagini e i video della guida delle pagine cambiate; 3. aggiornare la prova sul PC
    di Giovanni e sentire che cosa ne dice; 4. con il suo via, prima la 1.12.11 (ramo `lavoro-cruscotto`, 71aa49d, verde
    su Windows) e poi la 1.13.
- **La 1.12.11 dentro la veste nuova (28 dicembre 2026, ramo `lavoro-unione`).** I due rami, `lavoro-cruscotto` (dalla
  1.12.8 alla 1.12.11) e `ccr-interfaccia` (la cornice nuova, la campanella, le domande nella pagina, i moduli), sono
  uniti: è la base della 1.13; niente di pubblicato. Che cosa si è scelto dove i due
  rami si toccavano: *L'unione con la 1.12.11* nei `LEGGIMI.md`. La 1.12.11 di per sé resta in `lavoro-cruscotto`.
- **Versione 1.12.11, pronta e non pubblicata (26 dicembre 2026): il cruscotto online.** Nel ramo `lavoro-cruscotto`,
  che ha dentro anche la 1.12.10 (`lavoro-accessi`): si unisce al principale e si pubblica solo con il via di Giovanni.
  I numeri del gruppo in una pagina da aprire anche fuori dalla clinica; nella prima versione solo quelli del nostro
  programma. Ci sono i pacchetti con i soli numeri di una lista chiusa (alla Direzione anche gli incassi, al Reparto
  no), le buste chiuse a chiave e l'invio su GitHub, *Configura → Cruscotto online*, la pagina con la crescita, la linea
  e i ritardi, la guida «I numeri del gruppo sul telefono». È spento finché nessuno lo accende, e i numeri sono andati
  finora solo a un GitHub finto. Come funziona: *Cruscotto online* nel `LEGGIMI.md`; che cosa manca: *Cose aperte*.
  Provata: tutte le raccolte, anche nel browser, nelle due cartelle (46 su 46 e 48 su 48); «Prove su Windows» lanciato a
  mano sul ramo, verde nelle due versioni; eseguibile e Setup costruiti in Wine nelle due versioni e installati sopra la
  1.12.9 pubblicata con dati inventati: 31 tabelle su 32 uguali riga per riga (cambia solo la versione avviata),
  `prove_installato.py` 86 su 86, `prova_cruscotto_installato.py` 24 su 24; la stampa vera da Chrome. Due riletture da
  capo, una del programma e una della pagina: la cosa più seria, corretta, era la chiave che Chrome e Firefox scrivevano
  su ogni foglio stampato (e nei PDF).
  I progetti, in `docs/superpowers/specs/`: `2026-12-13-cruscotto-fhir-design.md`, con la nota in cima sulla prima
  versione, e `2026-12-25-cruscotto-crescita-design.md` per l'aspetto e la crescita. I piani, in
  `docs/superpowers/plans/`: `2026-12-13-cruscotto-online-passo-1.md`, `2026-12-14-cruscotto-online-passo-2.md`,
  `2026-12-25-cruscotto-crescita.md` e `2026-12-26-cruscotto-online-passo-3.md`.
- **Versione 1.12.10, pronta e non pubblicata (12 dicembre 2026): l'accesso dagli altri PC.** Nel ramo `lavoro-accessi`,
  nato dal principale alla 1.12.9 (e33f9e6): si unisce al principale e si pubblica solo con il via di Giovanni. È la
  richiesta del 22/11 («dammi la possibilità di scegliere quale modulo rendere disponibile sugli altri PC della rete in
  locale a quale utente e quale no»), fatta nel ramo della 1.13 (`ccr-interfaccia`, 025e22e..77f3f62) e portata qui
  senza il menu nuovo: `accessi.py`, le pagine «Aree e accessi», accesso e password, i controlli nelle pagine delle
  altre parti, la guida «Far usare il programma dagli altri PC» (immagine e video del ramo della 1.13) e le prove; dalla
  revisione 8d9ec96 solo le correzioni dell'accesso (il nome della parte da cui viene il livello, Turni da guardare, i
  passi della guida senza l'articolo a chi non ha la Guida). Adattato alla 1.12: il menu resta quello di sempre (una
  voce di una parte non data porta alla pagina 403 con «Torna alle pagine disponibili»), la pagina si apre da
  *Configura → Impostazioni → Aree e accessi*, la riga di chi è entrato sta sotto il menu. In più le cinque pagine
  della pianificazione delle sale (1.12.8 e 1.12.9) sono di Statistiche e report (censimento e registro), e «Stampa e
  scarica» della Sala dagli altri PC c'è solo con quella parte. Restano fuori, perché sono del menu nuovo: il menu con le
  sole pagine dell'utente, la linguetta di Configura, la ricerca rapida nascosta a chi non ha nessuna delle sue pagine.
  Spento di partenza: sul PC della segreteria le pagine sono quelle della 1.12.9 (confrontate pagina per pagina con i
  dati di prova: in più solo il bottone «Aree e accessi» in Impostazioni e la guida nuova; gli Excel uguali cella per
  cella). Con l'occasione `prove_112.py` corretta: dal 7/12/2026 cadeva anche sulla 1.12.9 (la settimana della prova
  non è più tutta nel futuro). Provata: tutte le prove senza browser nelle due cartelle (29 raccolte, con
  `prove_accessi.py` 58 su 58), nel browser 13 raccolte su 14 nella normale e 15 su 16 nell'animata
  (`prove_accessi_browser.py` 40 su 40; cade solo `prove_110_browser.py`, 18 o 19 su 20, uguale sulla 1.12.9 provata
  oggi: l'agenda del medico del martedì della prova, che questa settimana è l'8 dicembre, festivo, e a volte nella
  normale, sempre nell'animata, il passaggio del mouse su una fascia libera; il martedì torna a posto da lunedì 14);
  in Wine la 1.12.9 pubblicata e sopra la 1.12.10, 77 controlli su 77 nella normale e nell'animata (con «Aree e
  accessi», il Modo schermo dietro un portiere e le pagine dopo), e sull'eseguibile l'accesso acceso su una porta, una
  richiesta da un altro indirizzo mandata all'accesso, Impostazioni rifiutata, l'accesso spento con la porta chiusa
  davvero.
  Da guardare con Giovanni prima di accenderlo in clinica (predefiniti decisi il 22/11 nel ramo della 1.13, si possono
  cambiare): Importa da Excel nelle Anagrafiche con «modificare»; in Statistiche e report i nomi dei pazienti solo a chi
  ha anche Pazienti o Agenda e gli importi solo a chi ha anche la Cassa; il Modo schermo senza password spento di
  partenza con l'accesso acceso (con l'accesso spento Caddy funziona come prima); una copia rimessa non riporta indietro
  utenti e password; il collegamento in chiaro (http) solo nella rete interna; la regola del firewall di Windows (la
  domanda di Windows, o i comandi della pagina, da un amministratore).
- **Versione 1.12.9 (5 dicembre 2026): la pianificazione delle sale anche del giorno e della settimana.** Giovanni: «Il
  report appena aggiunto deve essere, settimanale e giornaliero». Lo stesso report della 1.12.8 per un giorno o per una
  settimana dal lunedì alla domenica, in Excel e in PDF, dalla pagina Esportazioni (la parte si chiama ora
  «Pianificazione delle sale operatorie», con le righe Giorno, Settimana e Mese) e da «Stampa e scarica» di Sala e Posti
  letto (sette voci). Il giorno in A4 orizzontale fino a quattro sale, altrimenti A3; settimana e mese in A3; il modello
  vuoto solo per il mese. Con l'occasione: nel PDF le colonne DATA, GIORNO e FASCIA ORARIA non vanno più sotto la
  larghezza del loro testo (con otto sale o più la data usciva dalla colonna, già nella 1.12.8). Fatta nel ramo
  `lavoro-pianificazione-periodi` e poi unita al principale; i dettagli nei LEGGIMI (*Pianificazione mensile sale
  operatorie*) e nello storico dei difetti. Nella 1.13, con la cornice nuova e il permesso degli altri PC, è arrivata
  con l'unione del 28 dicembre (`lavoro-unione`).
  **Pubblicata e segnata ultima il 5 dicembre 2026** (Giovanni: «Sì pubblica così che possono scaricarla»): `pubblica.yml`
  con la casella «ultima» accesa (esecuzione 47570467456, dal commit e9bdc2a, con le prove su Windows verdi), release
  `v1.12.9` con i due Setup, i due file delle versioni e il PDF della guida. Dopo: `latest` dice 1.12.9 nei due file
  delle versioni e le impronte dei Setup scaricati da lì sono giuste; in Wine la 1.12.8 pubblicata e sopra i Setup
  pubblicati della 1.12.9, 74 controlli su 74 nella normale e nell'animata. Prima: tutte le prove nelle due cartelle,
  senza browser (28 raccolte) e nel browser (13 e 15), e una revisione indipendente, che ha trovato la prima pagina vuota
  sotto il titolo (corretta, vedi lo storico dei difetti nei LEGGIMI).
- **Il lavoro a metà si salva su GitHub** (3 dicembre 2026, Giovanni: «Sì»). Fra il 29 novembre e il 3 dicembre
  l'ambiente nel cloud è stato azzerato, e la tappa 4 della 1.13, ferma a metà in una copia isolata e mai mandata su
  GitHub, è andata persa (le sue decisioni e domande sono in `piano/ESECUZIONE.md` del ramo `ccr-interfaccia`). Da
  allora ogni lavoro a metà ha il suo ramo `lavoro-<nome>` (senza `ccr-`, così le prove su Windows non partono), con
  commit e push a ogni passo e prima di ogni pausa; niente di importante resta solo nel contenitore o nella cartella
  temporanea.
- **Versione 1.12.8 (3 dicembre 2026): la 1.12.7 più la pianificazione mensile delle sale operatorie.** Giovanni:
  «L'ultimo planning inviato, riesci a pubblicarlo sulla versione online su GitHub, quella che stanno usando ora?». Il
  report era stato fatto il 28/11 sul ramo della 1.13 (`ccr-interfaccia`: 6d15905, 65f74ba, 523e9a2, f41d257) e non era
  mai arrivato alla clinica. Portato sopra la 1.12.7 (mai pubblicata, quindi dentro c'è anche la sua correzione), senza
  niente della 1.13: `report_sale.py` e i caratteri di `dati/caratteri` uguali; `_pianificazione_sale.html` senza
  `puo('statistiche')` (nella 1.12.8 non ci sono gli altri PC); la parte in Esportazioni, «Stampa e scarica» in Sala e
  Posti letto, `gestionale.js` (`dentro`, le tendine anche aperte passandoci sopra), le licenze di ReportLab e
  charset-normalizer, reportlab in `requirements.txt` e `gestionale.spec`, le prove sul programma installato. Le prove:
  `prove_report_sale.py` del ramo della 1.13 (con le correzioni per Windows del 29/11), senza la prova del lanciatore
  (`confronta_rami.py` qui non c'è) e con i testi del canarino copiati dentro (`prove_canarino.py` qui non c'è), più i
  suoi aiuti `prove_dove.py`, `prove_gemelli.py`, `prove_pdf.py`; `prove_report_sale_browser.py` e `aiuti_browser.py`
  del ramo del report. Si pubblica con la casella «ultima» spenta: la clinica la riceve quando Giovanni la segna ultima
  dalla pagina della release. Il numero è 1.12.8 e non 1.12.7 perché il Setup della 1.12.7 Giovanni l'ha già avuto per
  provarlo: con lo stesso numero il suo PC non si aggiornerebbe.
  **Pubblicata il 3 dicembre 2026, non segnata ultima**: release `v1.12.8` da `pubblica.yml` (commit c386b51, casella
  «ultima» spenta), con i due Setup, i due file delle versioni e il PDF della guida. Subito dopo: `latest` dice ancora
  1.12.6; i file di `…/releases/download/v1.12.8/` dicono 1.12.8 e le impronte dei Setup scaricati sono quelle scritte.
  Provata prima: tutte le prove senza browser nelle due cartelle (28 su 28, con `prove_112.py` corretta: cadeva in
  dicembre anche sulla 1.12.7, vedi lo storico dei difetti nel LEGGIMI), nel browser (13 su 13 nella normale, 15 su 15
  nell'animata), su Windows (esecuzione su c386b51 verde); in Wine la 1.12.6 ufficiale e sopra la 1.12.8, 70 controlli
  su 70 in tutte e due le versioni, sia con i Setup costruiti qui sia con quelli pubblicati.
  **Segnata ultima lo stesso giorno, verso le 19 (ora italiana)**, su richiesta di Giovanni («Pubblicala tu»). Da una
  sessione nel cloud la release non si cambia: `gh api -X PATCH …/releases/<id> -f make_latest=true` risponde HTTP 403
  («Creating, editing, or deleting releases is not permitted for this session type»). Giovanni ha scelto di rilanciare
  `pubblica.yml` con la casella «ultima» accesa (esecuzione 47167304160, dal commit 8f7bbee, che nel programma è uguale
  a c386b51): i quattro file sono stati ricostruiti e rimessi nella release, e la release è stata segnata ultima. Dopo:
  `latest` dice 1.12.8 nei due file delle versioni e le impronte dei Setup scaricati da `latest` sono giuste; in Wine
  la 1.12.6 ufficiale e sopra i Setup ripubblicati, 70 controlli su 70 nella normale e nell'animata. Il programma della
  clinica la trova da solo entro sei ore (o subito con «Controlla adesso») e propone l'installazione.
  Nelle prove nel browser dell'animata TMPDIR deve essere corto davvero (`/tmp`): con `/dev/shm/x` il percorso del
  socket di Chromium supera i 107 caratteri per il nome della cartella delle prove dell'animata.
- **Versione 1.12.7, pronta e non pubblicata (21 novembre 2026)**: Giovanni ha detto sì al piano per passi, prima la
  base e poi i moduli («Ok su tutto, iniziamo per step senza fare tutto insieme»), e poi «Ok preparala». Dentro: la
  domanda «Eliminare…?» di persone del personale e tariffari, che con un apostrofo nel nome non compariva (la persona o
  il tariffario si cancellavano subito). Con lei, fuori dal programma: una prova di `prove_15.py` che falliva a caso e la
  casella «ultima» di `pubblica.yml` spenta per difetto (vedi *Pubblicare una versione*). Provata: tutte le prove nelle due cartelle, anche nel browser e su Windows; in Wine dalla 1.12.6 ufficiale con
  «Aggiorna adesso» (14 controlli su 14) e 62 su 62 sul programma installato, e l'animata con il Setup sopra la 1.12.6
  animata (62 su 62). Giovanni (21 novembre): «Non pubblicare nulla perché voglio prima testarlo io sul mio PC»: il
  Setup della normale gli è stato mandato nella conversazione. Si pubblica solo dopo la sua prova e
  con il suo via («pubblicala»), con la casella «ultima» spenta; la release si segna ultima la sera, dalla sua
  pagina, quando lo decide lui (vedi *Pubblicare una versione*, passo 6). Il piano per passi è nel documento «Interfaccia nuova: il piano», il
  disegno del programma nella pagina «Mappa del Gestionale» (tutti e due su claude.ai).
- **Versione 1.12.6, pubblicata il 13 novembre 2026** (via di Giovanni: «Pubblicala»): la release `v1.12.6`, segnata
  come ultima, con i due Setup, i due file delle versioni e il PDF della guida (60 pagine); l'indirizzo pubblico
  risponde «1.12.6» e le impronte dei Setup scaricati sono quelle dei file delle versioni. Dentro: il riepilogo del
  periodo anche della sala operatoria e nella dashboard, l'indirizzo della segreteria in tutte le comunicazioni, i
  tariffari dei medici, l'avviso degli aggiornamenti con «Clicca qui per installare» (vedi *La 1.12.6*). Provata dopo la
  pubblicazione in Wine: dalla 1.12.5 con «Aggiorna adesso» dall'indirizzo vero di GitHub (14 controlli su 14, dati
  intatti, copia «prima di aggiornare»), poi 62 controlli su 62 sul programma installato; dalla 1.9 animata con il Setup
  scaricato (schema da 10 a 12 con la copia «prima-della-versione-12», 62 su 62). Il database passa allo schema 12 (tre
  tabelle nuove, vuote). Alla clinica arriva da sola con «Aggiorna adesso» (o con il popup, dalla prossima); poi vanno
  caricati i tariffari (vedi *Cose aperte*).
- **Versione 1.12.5, pubblicata il 10 novembre 2026**: la release `v1.12.5`, segnata come ultima, con i due
  Setup, i due file delle versioni e il PDF della guida. Interventi e ambulatori per medico (vedi *La 1.12.5*). Il
  database non cambia. Alla clinica va messa una volta a mano (vedi *Cose aperte*).
- **Versione 1.12.4, pubblicata il 10 novembre 2026**: la release `v1.12.4`, segnata come ultima, con i due
  Setup, i due file delle versioni e il PDF della guida (58 pagine). Le esportazioni in Excel stampate meglio (vedi *La
  1.12.4*). Il database non cambia. Alla clinica va messa una volta a mano (vedi *Cose aperte*).
- **Versione 1.12.3, pubblicata il 9 novembre 2026, la sera**: la release `v1.12.3`, segnata come
  ultima, con i due Setup, i due file delle versioni e il PDF della guida (58 pagine). Le esportazioni
  in Excel di giorno, settimana e mese per ambulatori, sala operatoria o tutto insieme, e la sala
  operatoria in fondo alla pianificazione della settimana e alla programmazione del mese (vedi *La
  1.12.3*). Il database non cambia. Alla clinica va messa una volta a mano (vedi *Cose aperte*).
- **Versione 1.12.2, pubblicata il 9 novembre 2026**: la release `v1.12.2`, segnata come ultima, con
  i due Setup, i due file delle versioni e il PDF della guida (55 pagine). Il riepilogo live rifatto
  perché si legga a colpo d'occhio e il nuovo riepilogo del periodo, non in diretta (vedi *La
  1.12.2*). Il database non cambia. Alla clinica va messa una volta a mano (vedi *Cose aperte*).
- **Versione 1.12.1, pubblicata l'8 novembre 2026**: la release `v1.12.1`, segnata come ultima, con
  i due Setup, i due file delle versioni e, per la prima volta, il PDF della guida (53 pagine),
  costruiti dall'automazione di GitHub. Porta le ore vere nelle notti del cambio dell'ora, i codici
  dei turni scritti di seguito, lo svuotamento dei file rovinati messi da parte, e le prove su un
  Windows vero con GitHub Actions (verdi in tutte e due le cartelle, anche nel browser). Vedi *La
  1.12.1*. Dentro c'è la **1.12** (pubblicata la notte prima): il menu *Ambulatori* con la
  pianificazione della settimana, la matrice e la programmazione del mese in Excel, il *Riepilogo
  live*, il foglio del giorno rifatto, tutti gli Excel con lo stesso aspetto, e i certificati dei
  siti portati dentro il programma (la causa dell'errore degli aggiornamenti della 1.9 alla clinica).
- **Versione 1.11, pubblicata il 1° novembre 2026**: la release `v1.11` nel progetto delle versioni,
  segnata come ultima, con i quattro file costruiti dall'automazione di GitHub (vedi *La 1.11*).
  L'indirizzo pubblico risponde «1.11» e i Setup pubblicati sono stati provati sopra la 1.10 con i
  dati (46 controlli e i 10 dell'autoriparazione sull'eseguibile vero). È la **prima release** del
  progetto: contiene anche la 1.8, la 1.9, la 1.9.1 e la 1.10, mai pubblicate. Il programma in
  clinica la trova da solo (dalla 1.6; con la 1.5 il Setup si avvia a mano la prima volta). Il codice
  è sul ramo `ccr-07f8e160-7j5lup` dello stesso progetto pubblico (scelta di Giovanni del 1°
  novembre: non in un progetto privato). Porta **l'autoriparazione** e **40 difetti corretti** trovati con una
  revisione del codice per parti, ciascuno riprodotto da un controllo indipendente prima di
  correggerlo e con una prova che fallisce sul codice della 1.10. Tutte le prove sono verdi nelle
  due cartelle (vedi *La 1.11* per i numeri e per cosa resta da fare prima di pubblicarla).
- **Versione 1.10**, pubblicabile: **le fasce di ogni ambulatorio**. Ogni turno può avere la sua
  durata delle fasce (*Configura → Anagrafiche*, il turno, *Durata delle fasce*); la prestazione
  occupa le fasce intere che tocca, la griglia e l'agenda del medico le mostrano a righe fitte
  con l'ora in ogni fascia libera, prima disponibilità e Sposta le seguono, un orario a metà
  fascia si salva con un avviso, gli appuntamenti già presi restano (e salvando il turno il
  programma dice quanti non stanno nelle fasce nuove). Senza fasce proprie tutto come nella
  1.9.1. Il database passa allo schema 11 (una colonna nuova nei turni, vuota). Tutte le prove
  sono verdi (973 prove, 2550 casi generati, 382 controlli nel browser nella normale e 449
  nell'animata); eseguibile e due Setup costruiti e provati in Wine: «Aggiorna adesso» dalla
  1.9.1 installata alla 1.10 (14 controlli su 14, dati identici), la 1.10 animata sopra la 1.9.1
  animata, le fasce provate sull'eseguibile dal modulo del turno alla griglia, primo avvio senza
  dati con un turno a fasce da 20 e una prenotazione rifiutata a metà fascia.
- La **1.9.1** (dentro la 1.10): **l'email con qualsiasi casella**. In *Configura → Email e
  WhatsApp* si sceglie il tipo di casella (quella del sito della clinica, consigliata; Aruba;
  Gmail; un altro server) e il programma propone server, porta e sicurezza, con le istruzioni
  di quel tipo; c'è il campo del nome utente per i fornitori che ne danno uno diverso
  dall'indirizzo e la spunta per un server della rete interna senza password; se un'email non
  parte, il messaggio dice cosa correggere, e salvando il programma avvisa già delle scelte che
  di solito non vanno. La Gmail già collegata continua a funzionare com'è. Provata alla sua
  consegna (25 ottobre) anche sull'eseguibile: «Aggiorna adesso» dalla 1.9 vera, l'invio delle
  email con finti server di posta (SSL, STARTTLS, senza password, errori spiegati).
- La **1.9** (dentro la 1.10): **Dove si fa** (menu Dove si fa, tasto D): si scrive la
  prestazione come la dice il paziente e si vedono le strutture del gruppo dove si fa; la
  scheda della struttura ha recapiti, mappa, orari e il messaggio già scritto per il paziente
  (copia, WhatsApp, email, stampa); il paziente si sceglie dalla pagina o dalla sua scheda; i
  pazienti indirizzati vanno in un registro (Excel, Statistiche). Il database delle
  prestazioni del gruppo (l'Excel con una X per struttura) si carica da *Configura →
  Strutture del gruppo* con l'anteprima di cosa cambia: **va caricato dalla clinica**, il
  file vero non è nel Setup; i recapiti delle strutture si scrivono lì. Tutte le prove sono
  verdi; eseguibile e due Setup costruiti e provati in Wine: aggiornamento dalla 1.8.1 con 81
  appuntamenti, primo avvio senza dati, il database delle prestazioni caricato
  sull'eseguibile, «Aggiorna adesso» dalla 1.9 a una 1.9.1 di prova.
- La **1.8** (dentro la 1.9): i **turni del personale** (menu Turni: medici, infermieri, OSS,
  tecnici, accettazione e ausiliari nel mese, nella settimana e nel giorno a ore; turni
  scritti con un clic o con il codice da tastiera come in un foglio di calcolo, Ctrl+Z e
  Ctrl+Y; schema che si ripete, copia della settimana, coperture minime, controllo delle
  sovrapposizioni e dei riposi, ore contro il contratto, notti, festivi, assenze; stampa ed
  Excel), «In servizio oggi» nella pagina Oggi, la **registrazione del numero WhatsApp** dal
  programma (PIN a sei cifre, mai salvato) e gli errori di Meta spiegati in parole semplici,
  le tendine sempre sopra la pagina (la finestra «Stampa e scarica» coperta che aveva
  segnalato Federica: era stata corretta come 1.7.1, mai pubblicata, ed è dentro la 1.8).
- **Pubblicazione su GitHub**: da fare a mano, da Giovanni o da una sessione che abbia
  accesso in scrittura al progetto delle versioni. Nemmeno le sessioni della 1.8 e della 1.9
  l'avevano ("GitHub access to this repository is not enabled for this session"): l'account
  GitHub collegato era `number959`, ma alla sessione non era collegato nessun progetto e
  la sessione non aveva modo di collegarne. Perché una sessione pubblichi da sola servono
  l'app Claude installata su GitHub sui due progetti
  (https://github.com/apps/claude/installations/new, *Only select repositories*:
  `gestionale-agende` e `gestionale-agende-versioni`) e la sessione aperta con i due
  progetti scelti, per esempio da
  https://claude.ai/code?repositories=number959/gestionale-agende,number959/gestionale-agende-versioni
  (come si fa la release da lì: *Pubblicare una versione*). Una sessione nuova parte da
  zero: il codice lo prende dal progetto privato, che quindi deve esserci. L'11 ottobre 2026
  il progetto delle versioni era ancora **vuoto** (né file né release) e il 19 ottobre
  l'indirizzo pubblico del file delle versioni rispondeva ancora 404: serve prima un file,
  per esempio un README, poi la release `v1.10` con i quattro file (vedi *Pubblicare una
  versione*); se la 1.8, la 1.9 e la 1.9.1 non sono state pubblicate nel frattempo, si saltano:
  la 1.10 le contiene. Dal PC di Giovanni, con Claude Code, il `gh` vero dopo `gh auth login`
  basta (vedi *Passare a Claude Code*).
  Appena pubblicata si controlla che l'indirizzo pubblico risponda.
- **Alla clinica** potrebbe esserci ancora la 1.5, che non ha «Aggiorna adesso». La prima
  volta il Setup della 1.10 si avvia a mano sopra il vecchio: non si disinstalla e i dati
  restano. Dalla 1.6 in poi gli aggiornamenti arrivano dal programma, ogni sei ore o con
  «Controlla adesso».
- La 1.6 e la 1.7 non sono mai state pubblicate: la prima release su GitHub sarà la 1.10
  (o una precedente, se nel frattempo pubblicata).
- Il **codice** (questo repository) è nel pacchetto `gestionale-agende.bundle` consegnato
  con la 1.10 dentro lo zip per Claude Code (storia: un commit per versione dalla 1.7 alla
  1.10, con i tag `v1.7`, `v1.8`, `v1.9`, `v1.9.1` e `v1.10`): va messo in un progetto
  **privato** su GitHub (vedi *Consegnare file a Giovanni* e *Passare a Claude Code*).

## Storia in breve

Il dettaglio di ogni versione è in `LEGGIMI.md` (paragrafi *Novità della …* in cima e
*Difetti trovati e corretti* in fondo, giro per giro).

| Versione | Cosa ha portato |
|---|---|
| 1.0 – 1.2 | Griglia del giorno per stanza, medici e turni ricorrenti, prenotazioni, export Excel del planning, nome, logo e colori della struttura |
| 1.3 | Schede paziente con storico, stati dell'appuntamento, conferme, aggiornamento del database con copia di sicurezza |
| 1.4 – 1.4.2 | Importazione da Excel e CSV, cassa e listino, lista d'attesa, cose da fare, documenti, moduli da stampare, appunti da confermare, tema scuro |
| 1.4.3 – 1.4.4 | Pagina Oggi, sala operatoria (checklist, lista operatoria, posti letto, giorni di sala dei chirurghi), menu a gruppi e guida sullo schermo |
| 1.4.5 – 1.4.6 | Correzioni da una revisione esterna del codice: le pagine accettano moduli solo da sé stesse, il server risponde solo a 127.0.0.1 |
| 1.5 | Email e WhatsApp ai pazienti (email automatiche per medico, promemoria del giorno prima), nascita, codice fiscale e indirizzo, logo nuovo *Longevity Institute*, caratteri Manrope e Inter |
| 1.6 | Videoguide per ogni guida, «Aggiorna adesso» (Setup scaricato, controllato e installato dal programma), pagina delle Novità |
| 1.7 | Codice fiscale controllato e calcolato, luoghi di nascita, controllo dell'archivio, indirizzo GitHub predefinito |
| 1.8 | Turni del personale (mese, settimana, giorno a ore, schema, coperture, controlli dei riposi, Excel), «In servizio oggi», registrazione del numero WhatsApp dal programma, tendine sempre sopra la pagina (la 1.7.1 mai pubblicata) |
| 1.9 | Dove si fa: ricerca delle prestazioni nelle strutture del gruppo (sigle, plurali, correzioni), scheda della struttura con recapiti e messaggio per il paziente (copia, WhatsApp, email, stampa), registro dei pazienti indirizzati, database delle prestazioni importato dall'Excel del gruppo con l'anteprima |
| 1.9.1 | L'email con qualsiasi casella: tipo di casella con server, porta e sicurezza proposti (sito della clinica, Aruba, Gmail, altro server), nome utente diverso dall'indirizzo, server senza password, errori che dicono cosa correggere |
| 1.10 | Le fasce di ogni ambulatorio: ogni turno con la sua durata delle fasce, la prestazione occupa fasce intere (blocco), griglia a righe fitte con l'ora in ogni fascia libera, prima disponibilità e Sposta sulle fasce, avviso per un orario a metà fascia e per gli appuntamenti già presi che non stanno nelle fasce nuove |
| 1.11 | L'autoriparazione (il database controllato e riparato da solo senza perdere dati, un gestionale solo, il programma bloccato che si chiude e si riapre, i lavori in sottofondo che ripartono, le copie ogni due ore, la pagina Controllo del programma) e 40 difetti corretti nei messaggi, nell'agenda, nelle schede, nell'importazione, nei turni del personale, nelle copie di sicurezza e nelle pagine |

Idee messe da parte da Giovanni: un **PIN** per aprire il programma ("ignora il PIN": non
fatto, non richiesto per ora).

## Le decisioni e il loro perché

- **Solo locale, solo 127.0.0.1, una persona sola.** Niente account, niente rete. La
  sicurezza contro i siti aperti nello stesso browser è nella 1.4.6: Origin, Referer e
  Sec-Fetch-Site sono controllati, e il server risponde solo se il nome è `127.0.0.1` o
  `localhost`.
- **SQLite con il giornale classico, non il WAL.** Così `BACKUP.bat`, che copia un file solo,
  non perde niente. Il database non va mai su una cartella condivisa: SQLite su SMB lo
  corrompe.
- **Un lucchetto per tutti i salvataggi** (`LUCCHETTO`). Con waitress le richieste sono
  concorrenti. In `invii.py` il lucchetto si tiene solo per scrivere nella coda, mai mentre
  un'email parte.
- **Un difetto nei messaggi non fa mai perdere una prenotazione**: c'è un try/except intorno
  a `invii.dopo_salvataggio`.
- **Il database si aggiorna da solo** (`modelli.aggiorna_database`). Prima viene la copia di
  sicurezza (`backup\agende-…-prima-della-versione-N.db`), poi le colonne e le tabelle nuove
  in una transazione; i dati esistenti non si toccano. Lo schema è alla versione 10 (dalla
  1.8 la 9: le tabelle dei turni e, una volta sola, i dieci tipi di turno di partenza; dalla
  1.9 la 10: le quattro tabelle di Dove si fa).
- **Aggiorna adesso.** Il Setup parte con `cmd /c start`, così non è figlio del programma,
  con `/SILENT` e con l'**ambiente pulito**: senza le variabili `_PYI_*` dell'eseguibile, il
  programma riaperto si fermerebbe con "Security validation failure". La voce `[Run]` con
  `Check: WizardSilent` in `installer.iss` riapre il programma. Tutto quello che arriva da
  fuori si controlla (dimensione, impronta SHA-256, "MZ"), e si accettano solo https o
  cartelle.
- **Il codice fiscale ha un solo controllo**: quello del programma (`codice_fiscale.py`),
  chiesto dalla pagina mentre si scrive. Non c'è una seconda copia in JavaScript che può
  divergere. Un codice sbagliato non si salva; uno che non corrisponde ai dati si salva con
  un avviso, perché fa fede la tessera. Un codice calcolato non sostituisce mai quello già
  nella scheda e non si usa per cercare doppioni: per l'omocodia il codice vero di una
  persona può essere diverso da quello calcolato, e quello calcolato può essere di un'altra.
- **I turni del personale hanno le regole in un posto solo**, `personale.py`: due turni della
  stessa persona che si sovrappongono (anche con la notte del giorno prima) non si salvano,
  riposi e assenze occupano tutto il giorno, meno di 11 ore di riposo si segnalano soltanto
  (decide la segreteria). La pagina (`static/turni.js`) manda una modifica alla volta e
  ridisegna quello che il programma risponde; la risposta porta lo stato di prima delle
  celle cambiate, ed è così che funzionano Ctrl+Z e Ctrl+Y (*ripristina* è tutto o niente).
  Il disegno della cella esiste due volte, nel modello `_personale_cella.html` e in
  `chipCella()` di `turni.js`: si cambiano insieme, e le prove nel browser lo controllano.
  Le leggi sul lavoro non si controllano (vincolo di Giovanni): solo buon senso.
- **Dove si fa legge l'Excel del gruppo così com'è** (Branca, Prestazione, Sinonimi, una
  colonna per struttura con le X, Note con le sigle delle strutture), senza chiedere a
  nessuno di cambiarlo: il foglio giusto, le colonne di struttura e le note «da confermare»
  li riconosce il programma, e l'anteprima mostra cosa cambia prima di importare. Una
  versione nuova del file si carica sopra la vecchia: le prestazioni tengono il loro id per
  nome, i recapiti scritti nel programma restano (il foglio facoltativo *Strutture* riempie
  solo quelli che mancano), il registro copia i nomi e resta leggibile. La ricerca è fatta
  per come si parla allo sportello (RM, TAC, eco, «lastra», plurali, parole scritte male)
  e si prova contro un oracolo scritto a parte. I risultati e la scheda sono un solo
  disegno (modelli Jinja usati sia dalla pagina sia dai pezzi chiesti mentre si scrive),
  per non avere due copie che divergono come succedeva con le celle dei turni. Il registro
  si riempie da solo con WhatsApp, email e stampa (con Annulla): è per i conti del gruppo,
  non deve costare lavoro in più.
- **WhatsApp: il PIN non si salva mai.** «Registra il numero» lo manda a Meta
  (`POST /{id del numero}/register`) e lo dimentica, anche nel registro; Meta accetta al
  massimo 10 registrazioni in 72 ore per numero.
- **L'email va con qualsiasi casella SMTP, senza OAuth** (1.9.1). Gmail accetta i programmi
  esterni solo con la password per le app, che vuole la verifica in due passaggi, o con
  l'accesso con Google (OAuth). OAuth con un account Gmail personale vorrebbe un'app
  «External» registrata da Google: in prova l'accesso scade ogni 7 giorni, pubblicata senza
  verifica mostra gli avvisi di Google e ha un tetto di 100 utenti; Outlook.com non accetta più
  la password e Microsoft ha annunciato che la spegne anche per Microsoft 365 dalla fine del
  2026. Per questo la casella consigliata è quella del sito della clinica (cPanel e simili),
  che vuole solo indirizzo e password. I tipi di casella (`invii.CASELLE`) servono solo a
  proporre server, porta e sicurezza e a scegliere istruzioni e consigli: si salva quello che
  c'è nei campi, quindi le impostazioni della 1.9 valgono senza migrazione (il tipo si ricava
  dal server). Gli errori da correggere (password, SSL sulla porta sbagliata, certificato di
  un altro nome) fermano subito il messaggio; quelli di rete si riprovano.
- **Risorse di terze parti: poche e dentro il programma**, che gira senza internet: le icone
  Lucide (licenza ISC, quelle derivate da Feather MIT) scritte in `templates/_icone.html`, i
  colori dei turni presi dalle scale di Radix Colors (MIT), i caratteri Inter e Manrope
  (OFL) e, nell'animata, lottie-web (MIT) per le animazioni degli stati vuoti. I testi delle
  licenze sono in `static/icone/LICENZE.txt` e accanto ai caratteri. Niente librerie di
  animazione: bastano le animazioni CSS, che si spengono con «riduci movimento».
- **Le fasce sono del turno, non della clinica né della prestazione** (1.10). Federica aveva
  segnalato, tramite Giovanni, l'«incompatibilità tra durata prestazione e programmazione
  ambulatorio scadenzata con blocco e unica per tutta la clinica»: fino alla 1.9.1 c'era una
  sola misura di fascia per struttura (30 minuti), mentre ogni ambulatorio ha la sua
  programmazione (visite ogni 20, endoscopie ogni 15) e una prestazione deve bloccare le fasce
  intere. Fra le soluzioni proposte Giovanni ha scelto le **fasce per turno**: ogni turno
  (medico, stanza, giorno, orario) può avere la sua durata, dall'ora di inizio del turno; gli
  altri turni restano con quella della struttura. Un appuntamento occupa tutte le fasce che
  tocca: una prestazione più corta della fascia la blocca intera («mai buchi da 10 minuti
  prenotabili per sbaglio»), una più lunga ne prende più d'una. Il blocco vale per la stanza;
  il medico conta con gli orari veri. Un orario a metà fascia si accetta con un avviso (i
  ritardi e gli esami infilati esistono): rifiutarlo avrebbe obbligato a cambiare le fasce per
  un caso solo. Gli appuntamenti presi prima delle fasce non si spostano da soli (sarebbe
  cambiare l'orario detto al paziente): restano, salvando il turno il programma dice quanti non
  stanno nelle fasce nuove, e modificandoli contano solo le fasce nuove che prenderebbero, così
  una nota o un cambio di medico non vengono mai rifiutati. La griglia ha una sola colonna delle
  ore per tutte le stanze: le righe diventano il massimo comun divisore delle fasce (con 30 e
  15, righe da 15; con 30 e 20, da 10), alte in proporzione al tempo. Senza turni a fasce
  proprie il programma deve restare identico alla 1.9.1, e `prove_110.py` lo controlla con le
  funzioni della 1.9.1 copiate e ferme dentro la prova.
- **Il cruscotto online dice se si cresce, con l'aspetto del programma nuovo** (25 dicembre 2026). Giovanni: «Voglio
  delle tabelle che indicano la crescita». Per questo la pagina confronta ogni periodo con quello prima e con un anno
  prima, e dal PC escono anche i totali di 26 mesi e 13 settimane: quanti, l'abbiamo scelto noi, e a Giovanni va detto
  prima di accendere (vedi *Cose aperte*). L'aspetto è quello che ha scelto il 21 novembre per la 1.13; la linea e il
  movimento li ha chiesti lui («C'è del motion design? I grafici che indicano la crescita quelli con la linea no?»).
  Della pagina di prova ha detto «Mi piace ok»: da allora
  `docs/superpowers/specs/2026-12-25-cruscotto-crescita/prova.html` è vincolante.
- **Le telefonate del centralino (3CX) nel cruscotto, dopo la pubblicazione** (25 dicembre 2026): una cosa alla volta.
  Solo totali per struttura, mai numeri di telefono né numeri per operatore; la chiave dell'API si scrive nel programma,
  mai in chat né nel repository. Da chiedere a Giovanni: quale edizione di 3CX, se il centralino è in cloud o in
  clinica, quali numeri guarda.
- **Le prove servono quanto il codice.** Ogni difetto trovato diventa una prova che lo
  riproduce. Le prove nuove si verificano introducendo apposta un errore nel codice (un
  "mutante") e controllando che la prova lo segnali.

## Come si lavora

1. Si modifica la versione **normale** (`gestionale/`).
2. Si portano i file comuni nell'animata: `python strumenti/allinea_animata.py --copia`.
   Senza `--copia` dice solo cosa è diverso. I file propri di ogni versione si adattano a
   mano: `CREA_SETUP.bat`, `LEGGIMI.md`, `installer.iss`. I modelli sono tutti comuni: le righe della
   sola animata stanno dietro `{% if variante == 'animata' %}` (vedi `gestionale/CLAUDE.md`). Solo l'animata ha `static/animazioni*`,
   `prove_animazioni.py` e `prove_icone_animate.py`.
3. Prove in tutte e due le cartelle (vedi *Prove*).
4. Se cambia l'aspetto di una pagina con una guida: immagini e video rigenerati in tutte e due
   le versioni, sul server di prova (vedi *Guide*).
5. Documentazione: `LEGGIMI.md` in tutte e due le cartelle (sono diversi solo nelle parti
   sull'animazione), `CLAUDE.md` e questo file se cambia qualcosa di grosso.

Nel lavorare con Giovanni:

- Prima di consegnare si prova tutto, anche l'eseguibile e il Setup quando cambia la
  versione.
- Se un errore si ripete, ci si ferma e si corregge la causa, invece di insistere.
- Si dice chiaramente cosa non si è potuto fare e perché; per esempio "da qui non posso
  scrivere su GitHub".

## Prove

In ciascuna cartella:

```
python strumenti/tutte_le_prove.py                              # tutte quelle senza browser, circa 5 minuti
python strumenti/demo.py --porta 5001                           # in un'altra finestra: dati di prova
python strumenti/tutte_le_prove.py --browser http://127.0.0.1:5001   # tutte, anche nel browser
python strumenti/tutte_le_prove.py --solo prove_17,campagna     # solo alcune
```

In totale alla 1.11: 1121 prove e 2550 casi generati (`campagna.py`), più i controlli nel browser
nella normale e nell'animata (alla 1.10: 382 e 449; alla 1.11 nove in più in `prove_18_browser.py`) (che ha anche `prove_animazioni.py` e
`prove_icone_animate.py`). Le prove nel browser (Playwright con Chromium) salvano dati:
sempre sul server di prova, mai su quello vero; `prove_16_browser.py` cambia l'indirizzo
degli aggiornamenti e per questo il giro la lancia per ultima. Ogni prova si può anche
lanciare da sola (`python prove_17.py`, `python prove_17_browser.py http://127.0.0.1:5001`).

Alcune delle prove più vecchie escono con codice 0 anche quando una prova non va: conta la
riga finale («0 da sistemare»), ed è quella che legge `tutte_le_prove.py`. Ogni giro ha la
sua cartella temporanea, quindi le due cartelle si possono provare insieme. `prove_17.py`
confronta il codice fiscale con il pacchetto indipendente python-codicefiscale
(`pip install python-codicefiscale`); senza il pacchetto quelle prove si saltano e lo
dicono. Tutto verde alla 1.10 e alla 1.9.1 su Python 3.13 (alla 1.9 su 3.11 e 3.14). `prove_191.py` prova
l'email con lo stesso finto server di posta di `prove_15.py` (STARTTLS, SSL e accesso veri su
127.0.0.1) e con un finto `smtplib` per gli errori che un server locale non sa fare.
`prove_19.py` confronta la ricerca di Dove si fa con un oracolo scritto a parte su 1200
prestazioni inventate (ogni risultato contiene tutte le parole cercate, ogni prestazione si
trova con l'inizio delle sue parole). `prove_110.py` prova le fasce dei turni in tre modi: senza
fasce proprie griglia, agenda del medico, controlli, avvisi e prima disponibilità devono essere
identici a quelli della 1.9.1 (le cinque funzioni della 1.9.1 sono copiate nella prova e non si
toccano più; una prova controlla con git che la copia sia fedele e che le funzioni che usano
non siano cambiate); con le fasce proprie colonne e celle si confrontano con un calcolo minuto
per minuto e riga per riga, i controlli con le fasce toccate calcolate a parte, la prima
disponibilità con il controllo vero ora per ora; e poi i casi scritti a mano. Con
`PROVE_GIRI=500` usa più giorni inventati (predefinito 120); su Linux è passata anche così.
Su Windows le prove con i certificati (`prove_15.py`, `prove_16.py`, `prove_191.py`) cercano il
comando `openssl`, che c'è nella riga di comando di Git for Windows.

**Su un Windows vero, da GitHub (dalla 1.12.1).** Fino alla 1.12 le prove erano state lanciate
solo su Linux e nel Windows finto di Wine. Ora il workflow `.github/workflows/prove.yml` («Prove su
Windows», pagina *Actions* del progetto) le lancia su un Windows di GitHub (`windows-latest`, Python
3.13) nelle due cartelle, a ogni push di un ramo `ccr-*` o a mano (*Run workflow*): tutte le
raccolte senza browser, poi `strumenti/demo.py` in sottofondo e quelle nel browser (Chromium di
Playwright, `tutte_le_prove.py --solo-browser`); ci vogliono una ventina di minuti, e i registri di
ogni raccolta si scaricano dall'esecuzione (artefatti `registri-gestionale` e
`registri-gestionale-animata`). Al primo giro (8 novembre 2026) 24 raccolte su 26 erano verdi in
tutte e due le cartelle, 2550 casi di `campagna.py` compresi; le prove rotte (tre, più una nel
browser al giro dopo) erano differenze fra Linux e Windows nelle prove stesse, non difetti del
programma, e sono state sistemate (vedi *La 1.12.1*). Il workflow non pubblica niente: serve a vedere su Windows quello che qui si vede solo
su Linux. Il 29/11/2026, sul ramo `ccr-interfaccia`, l'esecuzione 79 aveva ancora una
prova da sistemare: il pdftotext di xpdf, che arriva con Git per Windows, mette le righe in un altro modo (scrive
«ORARIA» dell'intestazione nella riga della prima data, e l'ora due righe più sotto; vedi lo storico dei difetti nei
LEGGIMI). Dall'esecuzione 80 le prove sono verdi in tutte e due le cartelle, nel browser compreso. Su quel Windows
mancano LibreOffice, `pdfinfo` e `-bbox-layout`: 8 prove di `prove_report_sale.py` si saltano in tutto o in parte, e
lo dicono; si possono rifare su un PC con LibreOffice e il pdftotext di Poppler.

## Guide: immagini e video

Le guide sono scritte una volta in `guida.py` e diventano quattro cose: la pagina Aiuto,
la guida sullo schermo, il PDF da stampare e la videoguida. Quando una pagina cambia
aspetto, sul server di prova appena avviato:

```
python strumenti/genera_immagini_guida.py http://127.0.0.1:5001 [cartella]
python strumenti/genera_video_guida.py http://127.0.0.1:5001 slug1 slug2 ...    # serve ffmpeg con libvpx-vp9
```

Tutte e due devono finire senza "non trovati". Si fa in tutte e due le versioni: le immagini
dell'animata hanno le sue icone. `prove_guida.py` controlla che ogni guida abbia immagine e
video. Il PDF della guida (`/aiuto/stampa` in A4, circa 43 pagine):
`python strumenti/genera_pdf_guida.py http://127.0.0.1:5001`, che scrive
«Guida Gestionale Agende <versione>.pdf» (alla 1.10, 48 pagine; alla 1.12.1, 53; alla 1.12.2, 55). Dalla 1.12.1
lo genera anche il workflow «Pubblica una versione» e lo mette nella release come quinto file
(`Guida-Gestionale-Agende-<versione>.pdf`): non va più rifatto a mano a ogni versione.

Le pagine fotografate usano i segnaposto `{martedi}` (il martedì di questa settimana),
`{domani}` e `{oggi}`, come i dati di `strumenti/demo.py`, che sono costruiti attorno a oggi.
Attenzione al giorno in cui si rigenera: la guida *Leggere la griglia del giorno* fotografa
`{domani}`, e di sabato domani è domenica, senza turni (i passi non trovano le fasce libere).
Alla 1.10, rigenerate di sabato, sono state rifatte solo le guide delle pagine cambiate
(*Le fasce di ogni ambulatorio*, nuova, *Stampare la giornata* e *Aggiungere un medico e i
suoi turni*). Il martedì della prova la sala endoscopia ha le fasce da 15 minuti: è il giorno
che mostra le fasce dei turni. «Mostrami sullo schermo» della guida sulle fasce apre il primo
giorno, da oggi, con un turno a fasce proprie (segnaposto `FASCE` in `guida.py`).

## Costruire e provare l'installatore

**Su Windows** (Python 3.10–3.14 e Inno Setup 6), in ciascuna cartella: `CREA_EXE.bat`,
poi `CREA_SETUP.bat`. In `Output` ci sono il Setup e il file delle versioni.

**Su Linux, con Wine** (per esempio in una sessione nel cloud), è il modo con cui sono
state provate tutte le versioni:

```
bash strumenti/wine/prepara.sh                 # una volta: Wine a 64 e 32 bit, Python per Windows, Inno Setup
bash strumenti/wine/costruisci.sh [cartella]   # CREA_EXE.bat e CREA_SETUP.bat dentro Wine; il risultato in Output/
bash strumenti/wine/installa.sh Output/GestionaleAgende-setup.exe    # installa senza domande e riapre su :5000
python strumenti/prove_installato.py           # versione, guide e video, aggiornamenti, codice fiscale, turni, WhatsApp
bash strumenti/wine/ferma.sh
```

«Aggiorna adesso» per intero si prova così:

1. Si costruisce la stessa versione con un altro numero: in una copia della cartella si
   cambiano `comune.py` e `installer.iss` e si aggiunge una voce in `novita.py`.
2. Si mettono il suo Setup e il file delle versioni in `C:\aggiornamenti-prova` del
   Windows finto.
3. Si lancia:

```
python strumenti/prova_aggiorna_adesso.py 'C:\aggiornamenti-prova' 1.9.2 "$WINEPREFIX/drive_c/users/$(id -un)/AppData/Local/GestionaleAgende"
```

L'email sul programma installato (dalla 1.9.1), con finti server di posta su 127.0.0.1:

```
python strumenti/prova_email_installato.py --certificato DIR --database "$CARTELLA_DATI/agende.db"
```

Cambia le impostazioni email del programma installato: solo nel Windows finto. Per gli invii
con SSL e STARTTLS riusciti il programma va avviato con `SSL_CERT_FILE` che punta al
certificato scritto in `DIR` (visto da Windows, con `Z:` davanti); senza, quelle due prove lo
dicono e le altre valgono lo stesso.

Alla 1.7 così, partendo da un Windows finto nuovo: `prepara.sh`, le due versioni costruite,
la 1.7 installata sopra la 1.6 con 81 appuntamenti (copia di sicurezza, schema da 7 a 8,
dati identici), 16 controlli di `prove_installato.py` a posto sulla normale e
sull'animata, «Aggiorna adesso» dalla 1.7 a una 1.7.1 di prova con 14 controlli su 14.

Alla 1.8 così: le due versioni costruite nello stesso Windows finto; la 1.8 installata sopra
la 1.7.1 con 81 appuntamenti (copia di sicurezza identica al database di prima, schema da 8
a 9, dieci tipi di turno, tutte le tabelle di prima identiche riga per riga); la 1.8 animata
sopra la 1.7 animata; 25 controlli di `prove_installato.py` a posto su tutte e due e su un
database nuovo; sull'eseguibile, nel browser, un turno scritto da tastiera, annullato e
rifatto; «Aggiorna adesso» dalla 1.8 a una 1.8.1 di prova con 14 controlli su 14.

Alla 1.9 così: le due versioni costruite nello stesso Windows finto; la 1.9 installata sopra
la 1.8.1 con 81 appuntamenti (copia di sicurezza identica al database di prima, schema da 9 a
10, le quattro tabelle di Dove si fa, tutte le tabelle di prima identiche riga per riga); la
1.9 animata sopra la 1.8 animata; 31 controlli di `prove_installato.py` a posto su tutte e
due e su un database nuovo; sull'eseguibile, il database delle prestazioni inventato
caricato dalla pagina e provato (anteprima, importazione con la copia di sicurezza, ricerca,
scheda, registro); «Aggiorna adesso» dalla 1.9 a una 1.9.1 di prova con 14 controlli su 14,
con il database delle prestazioni ancora lì dopo.

Alla 1.9.1 così: le due versioni costruite nello stesso Windows finto; in un Windows finto nuovo
la 1.9 normale installata con il Setup consegnato, con il database inventato di
`strumenti/demo.py` della 1.9 (46 appuntamenti, 30 pazienti, 8 medici, turni, regole) e la
casella collegata con il modulo della 1.9 a un finto server di posta; «Aggiorna adesso» dalla
1.9 alla 1.9.1 con 14 controlli su 14, le 28 tabelle identiche riga per riga dopo, la prova
dell'email partita con la password salvata dalla 1.9; la 1.9.1 animata installata con il Setup
sopra la 1.9 animata, stessi risultati; 34 controlli di `prove_installato.py` a posto su
tutte e due e su un database nuovo; `prova_email_installato.py` con 12 controlli su 12 su
tutte e due.

Alla 1.10 così: le due versioni costruite nello stesso Windows finto; la 1.9.1 normale installata
nelle prove della 1.9.1 (con i suoi 46 appuntamenti inventati e 27 turni) aggiornata con
«Aggiorna adesso» alla 1.10: 14 controlli su 14, copia *prima della versione 11* identica al
database di prima, le 28 tabelle identiche riga per riga dopo (i turni con la colonna nuova
vuota); la 1.10 animata installata con il Setup sopra la 1.9.1 animata, stessi risultati; 40
controlli di `prove_installato.py` a posto su tutte e due e su un database nuovo; sull'eseguibile,
nel browser, un turno passato a fasce da 20 e la sua griglia (7 controlli), e sul database nuovo
il primo giorno con un turno a fasce da 20, una visita da 30 minuti su due fasce e una
prenotazione alle 9:30 rifiutata (7 controlli). Gli script delle due prove sull'eseguibile non
sono nel repository (erano nella cartella di lavoro della sessione): le stesse cose le fanno
`prove_110_browser.py` e `prove_110.py` sul programma di prova.

Il programma installato nel Windows finto ha i suoi dati in
`$WINEPREFIX/drive_c/users/<utente>/AppData/Local/GestionaleAgende`. Sono dati delle prove,
in parte importati dalle agende vere: mai nelle immagini né nei file consegnati.

Cose imparate con Wine, da non riscoprire:

- **ISCC di Inno Setup è a 32 bit.** Il Windows finto va creato dopo aver installato
  `wine32`, altrimenti non ha i 32 bit; `prepara.sh` lo fa nell'ordine giusto.
- **Il Python dentro Wine vuole un terminale**, altrimenti si ferma con "can't initialize sys
  standard streams". Per questo gli script lanciano tutto dentro `script -qec "…" /dev/null`.
- I `.bat` finiscono con `pause`: gli script gli passano qualche Invio.
- Dietro un proxy che controlla i certificati, pip dentro Wine vuole il certificato visto da
  Windows (`PIP_CERT=Z:\percorso\del\file`): lo fa `ambiente.sh`.
- Per chiudere i processi si usa il nome del processo (`ferma.sh`), mai
  `pkill -f` con un testo che c'è anche nella propria riga di comando: chiuderebbe la shell
  stessa.
- **Wine 9 non ha `CopyFile2`**, una funzione di Windows che Python 3.14.8 usa in
  `shutil.copy2`: senza rimedio `CREA_EXE.bat` si ferma già creando l'ambiente isolato
  ("unimplemented function KERNEL32.dll.CopyFile2"). `prepara.sh` mette nel Python del
  Windows finto un `sitecustomize.py` che la toglie, e alla fine prova una copia. Il
  programma non usa `shutil.copy2`, e sul PC vero la funzione c'è.
- L'ora dentro Wine può differire di un'ora da quella di Linux: è il fuso, non un difetto.

## Pubblicare una versione

Dalla 1.11 c'è la via senza PC: l'automazione `.github/workflows/pubblica.yml` dalla pagina
*Actions* del progetto (vedi *La 1.11*, «Pubblicare senza un PC con Python e Inno Setup»). I passi
qui sotto sono quelli a mano.

**La regola dal 21 novembre 2026: «ultima» spenta.** La release si pubblica **senza** segnarla come
ultima ("latest"): il programma della clinica scarica solo l'ultima, quindi così non le arriva niente.
Subito dopo si controlla che `latest` dica ancora la versione di prima. La si segna ultima più tardi,
dalla pagina della release su GitHub, nel momento scelto da Giovanni: a fine giornata, con lui
raggiungibile. In `pubblica.yml` la casella «ultima» di *Run workflow* è spenta per difetto e il
controllo finale verifica proprio che `latest` dica ancora la versione di prima. Fino alla 1.12.6 ogni
release è stata segnata ultima subito (la casella era accesa per difetto).

1. Il numero nuovo va in `comune.py` (`VERSIONE`) e in `installer.iss` (`#define Versione`)
   di tutte e due le cartelle. In `novita.py` va una voce per ogni novità, con la guida
   che la spiega.
2. Prove, guide, documentazione.
3. Eseguibile e Setup di tutte e due le versioni, provati.
4. La release nel progetto delle versioni, con il tag `vX.Y`, contiene i quattro file
   `GestionaleAgende-setup.exe`, `aggiornamento.json`,
   `GestionaleAgende-animata-setup.exe` e `aggiornamento-animata.json`, e non è segnata come
   ultima. Si fa con `pubblica.yml` (casella «ultima» spenta, com'è già), con
   `gh release create vX.Y --repo number959/gestionale-agende-versioni --latest=false …`
   oppure dalla pagina *Releases → Create a new release* con la casella della pre-release
   (*Set as a pre-release*) accesa. Dalla pagina non basta togliere la spunta di *Set as the
   latest release*: senza spunta GitHub sceglie l'ultima da solo guardando il numero di versione,
   e la versione nuova, che ha il numero più alto, diventerebbe subito l'ultima. Una pre-release
   invece non è mai l'ultima, e i suoi file si scaricano lo stesso da `…/releases/download/vX.Y/`.
   I nomi dei file devono essere proprio questi.

   Da una sessione nel cloud di Claude la release non si crea e non si cambia: il collegamento a
   GitHub lo vieta (vedi *Pubblicare senza un PC con Python e Inno Setup*, 1° novembre 2026). Da
   lì si avvia `pubblica.yml`, e il passo 6 lo fa Giovanni dalla pagina della release. Prima di
   saperlo, il modo previsto era questo: in una sessione nel cloud il `gh` è un altro (fa solo
   `gh api`), il collegamento rifiuta sia il push dei tag con git sia le richieste GraphQL, e la
   release si crea con l'API REST, che crea anche il tag:

   ```
   gh api repos/number959/gestionale-agende-versioni/releases -f tag_name=vX.Y \
     -f name="Gestionale Agende X.Y" -f body="…" -f make_latest=false    # risponde con "id"
   curl -sS -H "Authorization: Bearer $GITHUB_TOKEN" -H "Content-Type: application/octet-stream" \
     --data-binary @Output/GestionaleAgende-setup.exe \
     "https://uploads.github.com/repos/number959/gestionale-agende-versioni/releases/ID/assets?name=GestionaleAgende-setup.exe"
   ```

   e lo stesso per gli altri tre file. Nella sessione `$GITHUB_TOKEN` vale `proxy-injected`:
   la credenziale vera la mette il collegamento. Il 19 ottobre 2026 uploads.github.com
   risultava gestito dal collegamento, ma il caricamento non era ancora stato provato. Nel
   progetto del codice i tag si creano allo stesso modo:
   `gh api repos/number959/gestionale-agende/git/refs -f ref=refs/tags/vX.Y -f sha=$(git rev-parse HEAD)`.
5. Controllo, subito dopo:
   `curl -sL https://github.com/number959/gestionale-agende-versioni/releases/latest/download/aggiornamento.json`
   deve dire ancora la versione **di prima**; `…/releases/download/vX.Y/aggiornamento.json` deve
   dire la versione nuova, e l'impronta del Setup scaricato da lì deve essere quella scritta nel
   file. Se `latest` dice già la versione nuova, la clinica la scaricherebbe: subito si rimette
   ultima la release di prima (dalla sua pagina: *Edit*, *Set as the latest release*, *Update
   release*; oppure `gh release edit` con il tag di prima e `--latest`) e si rifà il controllo. Se intanto il programma
   della clinica può averla già trovata (due minuti dopo l'accensione, poi ogni sei ore, o con «Controlla adesso»), l'ha
   già scaricata e continua a proporla, con la notifica e il riquadro «Clicca qui per installare», fino al controllo
   dopo: in clinica si apre *Configura → Aggiornamenti* e si preme «Controlla adesso», e notifica e riquadro spariscono.
   Da una sessione nel cloud la release non si cambia: il rimedio lo fa Giovanni, da avvisare subito.
6. Nel momento scelto da Giovanni (a fine giornata, con lui raggiungibile) la release si segna
   ultima dalla sua pagina su GitHub: *Edit*, *Set as a pre-release* spento (se era acceso), *Set
   as the latest release* acceso, *Update release*. Poi lo stesso `curl` di `latest` deve dire la
   versione nuova.

Il programma della clinica la trova entro sei ore da quando è segnata ultima, o subito con
«Controlla adesso».

## Consegnare file a Giovanni

In chat i file grossi non passano (circa 30 MB al massimo). Si usa
`python strumenti/consegna.py <cartella dei file> <cartella dei pezzi>`: divide i file
grossi in pezzi e scrive `RICOMPONI.bat`, che su Windows li rimette insieme e controlla
dimensione e impronta. Su GitHub invece i Setup vanno interi.

Il codice viaggia come `gestionale-agende.bundle`: un solo file di git con tutta la storia
(ramo `main`, tag `v1.7`, `v1.8`, `v1.9`, `v1.9.1` e `v1.10`). Per metterlo in un progetto **privato** su GitHub (per
esempio `number959/gestionale-agende`, creato vuoto e privato dalla pagina di GitHub, senza
README):

```
git clone gestionale-agende.bundle gestionale-agende
cd gestionale-agende
git remote set-url origin https://github.com/number959/gestionale-agende.git
git push -u origin main --tags
```

Con un bundle nuovo, nella stessa cartella: `git pull ../gestionale-agende.bundle main`,
poi `git push origin main --tags`. Il progetto delle versioni resta un altro, pubblico, con
le sole release: lì il codice non va.

## Passare a Claude Code

Il 31 ottobre 2026 Giovanni ha chiesto di continuare il lavoro con Claude Code, sul suo PC
Windows, invece che nella sessione di Claude nel cloud dove il progetto è nato. Gli è stato
consegnato lo zip **GestionaleAgende-1.10-per-Claude-Code** (a pezzi, con `RICOMPONI.bat`), che
contiene: `LEGGIMI PRIMA - Passare a Claude Code.txt` (cosa installare: Git for Windows, Python
3.13 o 3.14, Claude Code con `irm https://claude.ai/install.ps1 | iex`, Inno Setup 6 per i
Setup; come aprire il progetto; GitHub; come pubblicare la 1.10), `PROMPT per Claude Code.txt`
(il primo messaggio da incollare), `gestionale-agende.bundle` (questo repository con la storia e
i tag fino a `v1.10`), la cartella `Setup` con i quattro file della release 1.10 e la guida PDF.

Il prompt chiede a Claude Code, nell'ordine: clonare il bundle in `gestionale-agende`, leggere
questo file e `gestionale/CLAUDE.md`, preparare Python (`python -m pip install -r
gestionale/requirements.txt playwright python-codicefiscale`, `python -m playwright install
chromium`), lanciare `python strumenti/tutte_le_prove.py` nelle due cartelle e fermarsi a
spiegare se su Windows qualcosa non va, poi riassumere lo stato e proporre i passi; niente
pubblicazioni né push senza il via di Giovanni. Claude Code legge da solo `CLAUDE.md` della
cartella in cui parte e delle cartelle sopra; quello di `gestionale/` lo carica quando lavora
lì dentro.

Su Windows non serve Wine: `CREA_EXE.bat` e `CREA_SETUP.bat` dentro ciascuna cartella. La
riga di comando di Claude Code su Windows è quella di Git for Windows (bash): gli script di
`strumenti/wine/` non servono, i `.bat` si lanciano con `cmd //c CREA_EXE.bat` o da Esplora
risorse. Per GitHub c'è il vero `gh` (`winget install GitHub.cli`, poi `gh auth login`): la
release si fa con `gh release create` come in *Pubblicare una versione*.

## La 1.11

Fatta il 1° novembre 2026 in una sessione di Claude Code nel cloud, con il bundle della 1.10. Il
lavoro è su `ccr-07f8e160-7j5lup` (un commit per blocco: autoriparazione, messaggi, agenda e
schede, importazione, turni, revisione), tutto allineato nelle due cartelle.

**L'autoriparazione** (`autoripara.py`, con la sezione *Autoriparazione* del `LEGGIMI.md` e la
regola in `CLAUDE.md`): il database controllato all'avvio e ogni mezz'ora e riparato senza perdere
niente quando i guasti sono solo negli indici, altrimenti l'ultima copia buona (il file rovinato
resta sempre in `backup\danneggiati`); un gestionale solo (lucchetto, `gestionale.pid` con il
battito del custode, `/salute`): il secondo clic sull'icona apre la pagina, un gestionale bloccato
si chiude e si riparte, uno occupato si aspetta, un programma che non è il gestionale non si
chiude mai; il programma si riavvia da solo se perde i suoi file o resta bloccato, al massimo tre
volte in un'ora; i lavori in sottofondo ripartono; le copie ogni due ore se ci sono modifiche e
accanto al database se la cartella scelta non si raggiunge; la pagina *Impostazioni → Controllo del
programma* con il diario e la guida *Il programma si ripara da solo* (con immagine e video). Una
revisione indipendente del codice nuovo ha trovato undici difetti, corretti (il più grave: una
pagina rimasta fuori dall'albero dopo una corrente saltata si riparava dicendo «senza perdere
niente»). `prove_autoriparazione.py`: 60 prove, verdi su Linux e con il Python di Windows in Wine;
25 mutanti su 25 presi.

**I difetti corretti** (40, tutti nello storico del `LEGGIMI.md`, con la prova in `prove_111*.py`):
sette nei messaggi ai pazienti (il più grave: un messaggio in attesa di riprovare arrivava
all'indirizzo del paziente di prima con il testo del paziente nuovo), cinque nell'agenda (una stanza
disattivata proposta e usata, l'anno a due cifre, la sostituzione che bloccava il turno del
sostituito, due nelle fasce intere), tre nelle schede dei pazienti (unione, omocodia, scheda
sovrascritta), dieci nell'importazione da Excel, tre nei turni del personale, sei nelle copie e
nel ripristino, sei nelle pagine e nella sicurezza (una pagina del gestionale non si mostra più dentro
la cornice di un altro sito: un sito ostile avrebbe potuto far cliccare «Disdetto»). Le prove nuove sono state lanciate anche sul codice della 1.10: falliscono.

**Le prove alla 1.11**: 25 raccolte senza browser nelle due cartelle, tutte verdi (1121 prove e
2550 casi generati), più le prove nel browser (10 raccolte nella normale, 12 nell'animata, tutte
verdi; `prove_18_browser.py` è passato da 46 a 55 controlli).

**Eseguibile e Setup alla 1.11**, costruiti in Wine dall'ultimo commit (`d832b27`) e provati: la
1.10 normale consegnata installata in un Windows finto pulito, i dati inventati di `demo.py` della
1.10 (46 appuntamenti, 30 pazienti), la 1.11 installata sopra con il Setup: le tabelle identiche
riga per riga dopo (la 1.11 non cambia lo schema), 46 controlli di `prove_installato.py` a posto,
e `strumenti/prova_autoriparazione_installato.py` (nuovo, con il Python di Windows) 10 controlli su
10 sull'eseguibile vero: il secondo avvio non apre un altro programma, il programma fermato con
`NtSuspendProcess` viene chiuso e riaperto da solo (104 secondi: prima aspetta chi potrebbe essere
solo occupato), un indice del database rovinato a programma chiuso viene riparato all'avvio senza
perdere una riga, il file rovinato messo da parte. Una cosa imparata: il Setup deve chiudere il
programma con `taskkill /F /T` (senza `/T` uno dei due processi dell'eseguibile a file unico
resta e tiene il file: l'installazione si fermava); e nel Windows finto lo schermo (`Xvfb`) dopo
molte ore smette di rispondere e il Setup muore con «Invalid window handle» senza avere
colpa: si riavvia lo schermo (per numero di processo, mai con `pkill -f`) e si riprova.

**Pubblicare senza un PC con Python e Inno Setup** (1° novembre 2026): dalla sessione nel cloud
non si possono creare release né tag (il collegamento a GitHub lo vieta: «Creating, editing, or
deleting releases is not permitted for this session type», e anche `git push` dei tag e l'API dei
riferimenti sono rifiutati), e Giovanni non ha Git né Python sul suo PC. Per questo nel ramo c'è
`.github/workflows/pubblica.yml`, un'automazione di GitHub («Actions») che fa tutto sui computer
di GitHub: un Windows vero con Python 3.13 e Inno Setup rifà i passi di `CREA_EXE.bat` e
`CREA_SETUP.bat` nelle due cartelle, controlla che l'impronta scritta in ogni `aggiornamento.json`
sia quella del suo Setup, crea la release `vX.Y` (la versione è quella di `comune.py`), segnata come
ultima solo con la casella «ultima» accesa, con le note prese da `NOTE-RELEASE-X.Y.md` se c'è, e alla
fine scarica i file della release nuova come fa il programma e controlla che dicano la versione nuova,
poi guarda cosa dice `latest` (vedi sotto). Si avvia a mano dalla pagina
*Actions* del progetto: «Pubblica una versione» → *Run workflow* → scegliere il ramo → *Run
workflow*. Dura una decina di minuti. Se la release esiste già, i quattro file vengono sostituiti.
Dal 21 novembre 2026 la casella «ultima» di *Run workflow* è spenta per difetto e va lasciata così: la
release nasce senza essere l'ultima, il controllo finale verifica che `latest` dica ancora la versione
di prima (e che il file della release nuova dica la versione nuova), e la release si segna ultima più
tardi dalla sua pagina, quando lo decide Giovanni (vedi *Pubblicare una versione*). Solo per rifare i
file di una release già segnata ultima la casella si accende: così resta l'ultima e il controllo
finale lo verifica (spenta, il controllo sarebbe rosso, perché `latest` dice già quella versione).
Mentre gira, sul ramo non si carica nessuna modifica ai file di `.github/workflows/`: il ramo di
lavoro è anche il ramo principale del progetto, la release si crea sul commit da cui l'automazione è
partita, e GitHub rifiuta di crearla («HTTP 403: Resource not accessible by integration») se quel
commit ha i file delle automazioni diversi dal ramo principale (al permesso dell'automazione manca
quello di cambiare le automazioni). È successo alla 1.12.3 (esecuzione 5, rifatta: stesso rifiuto);
la cura è avviarla di nuovo dal commit più recente (esecuzione 6, riuscita).
I Setup costruiti così sono diversi byte per byte da quelli costruiti in Wine o sul PC (li fa un
altro Python), ed è normale: vale la coppia Setup + file delle versioni.

**La 1.11 è stata pubblicata così**, il 1° novembre 2026: l'automazione avviata dalla sessione con
lo strumento GitHub della sessione (l'API diretta era vietata), esecuzione n. 1 riuscita; poi dalla
sessione il controllo dall'indirizzo pubblico (`latest` dice 1.11, le impronte dei due Setup
scaricati coincidono con i file delle versioni) e i Setup pubblicati, scaricati da GitHub,
installati in Wine sopra la 1.10 consegnata con i dati inventati: tabelle identiche, 46 controlli e
i 10 dell'autoriparazione a posto. Resta da rigenerare il **PDF della guida** (c'è una guida in più,
*Il programma si ripara da solo*): non blocca niente, le guide sono dentro il programma.

## La 1.12

Fatta il 2 novembre 2026 nella stessa sessione di Claude Code nel cloud, sullo stesso ramo
`ccr-07f8e160-7j5lup`, dopo la richiesta di Giovanni con l'errore degli aggiornamenti e i due
fogli da digitalizzare (il PDF della programmazione ambulatori di un'altra struttura del gruppo e
la matrice chiesta dalla segreteria amministrativa per la direzione sanitaria: file veri, rimasti fuori dal progetto).

**L'errore «il certificato del sito degli aggiornamenti non è valido»** (la 1.9 animata installata
alla clinica, 2 novembre). La causa non è il sito né la rete: Windows parte con pochi certificati
radice e aggiunge gli altri solo la prima volta che li incontra con Edge o con un suo programma
(CryptoAPI); il Python dentro il gestionale usa l'elenco di Windows così com'è e non glieli fa
scaricare. Nel 2025 GitHub è passato a radici nuove di Sectigo, che quel PC non aveva ancora
incontrato: il browser apriva il sito, il programma no. Dalla 1.12 `comune.contesto_tls` si fida
anche dell'elenco Mozilla portato dentro l'eseguibile (`certifi`, in `requirements.txt` e nella
ricetta `gestionale.spec`) e di un eventuale `certificati.pem` accanto al database; lo usano gli
aggiornamenti e le email. Il messaggio dice il motivo in parole semplici e la pagina ha il
collegamento alla pagina delle versioni per il Setup a mano; una riga «per l'assistenza» dice di
quali certificati il programma si fida (così `prove_installato.py` controlla che certifi sia dentro
l'eseguibile). Prove in `prove_16.py` (il file `certificati.pem`, l'elenco Mozilla senza nessun
certificato di sistema, i motivi spiegati). **Per la clinica**: la 1.9 installata non può
aggiornarsi da sola finché Windows non conosce quella radice. Due strade: aprire una volta
`https://github.com` con **Edge** su quel PC (Windows scarica la radice) e poi *Configura →
Aggiornamenti → Controlla adesso*; oppure scaricare dal browser
`GestionaleAgende-animata-setup.exe` dalla pagina delle versioni
(`https://github.com/number959/gestionale-agende-versioni/releases/latest`) e avviarlo sopra la
1.9: i dati restano. Dalla 1.12 in poi non succede più.

**Ambulatori** (`ambulatori.py`, menu *Ambulatori*, sezione *Ambulatori* del `LEGGIMI.md`, guide
*Chi sta in quale stanza* e *La programmazione ambulatori del mese* con immagini e video): la
pianificazione della settimana (stanze × mattina/pomeriggio, DISPONIBILE e ore libere, il «+» per
mettere un medico, la «×» per toglierlo da quella settimana in poi, il nome apre il turno e torna
indietro), la matrice in Excel per la direzione sanitaria (anche come settimana tipo), la
programmazione del mese per specialità con le date calcolate e le note automatiche, in pagina e in
Excel con il calendario. Le scelte: calcolato dai turni e mai ricopiato (il foglio a mano si
allontanava dall'agenda); mattina e pomeriggio divisi alle 14 (`ambulatori.META`), un'ora libera
(`MINIMO_LIBERO`) si segnala; sale operatorie fuori; destinatario e chi compila sono testi fissi
(`DESTINATARIO`, `COMPILATO_DA`), modificabili nell'Excel; la regola della stanza occupata è una
sola, `anagrafiche.stanza_gia_assegnata`, condivisa con la scheda del turno. Prove `prove_112.py` e
`prove_112_browser.py`.

**Richieste del 7–8 novembre** (Giovanni, dalla chat): «verifica tutto», stampe e report migliorati,
una dashboard animata da esporre su internet, un riepilogo live di agende e ambulatori.

- **Revisione della 1.12** con agenti indipendenti (correttezza dei calcoli, sicurezza delle pagine,
  Excel, equivalenza del refactor di `anagrafiche`): nessun difetto grave; sistemate le cose trovate
  (giorni della matrice solo con turni delle stanze mostrate, festivo che chiude la mezza giornata
  senza turno di un giorno, motivi di assenza e chiusura in parole semplici con l'articolo giusto
  davanti a 1, 8 e 11, specialità con maiuscole diverse in un gruppo solo, `testo_excel` su ogni
  testo degli Excel, altezza delle righe, «Togli» con data valida e mai su un turno già finito).
- **Foglio del giorno** rifatto e **Excel con un aspetto solo** (vedi *Viste e stampe* nel
  `LEGGIMI.md`): la pagina di stampa è una tabella con testata e piede ripetuti, numero di pagina nel
  margine, conteggi e turni per stanza, colonne in più solo dove servono, totali, colonne a scelta
  (data di nascita, casella da spuntare), preferenza «anche disdetti»; gli Excel passano dagli aiuti
  di `comune.py` (titolo con struttura e periodo, intestazione blu, A4 adattato, intestazioni
  ripetute, piede con il numero di pagina, totali).
- **Riepilogo live** (`live.py`, *Ambulatori → Riepilogo live*, con «Modo schermo» per il secondo
  monitor): la giornata adesso e ogni stanza; il JSON `/riepilogo-live.json` con soli conteggi è il
  formato pensato per il cruscotto su internet.
- **Dashboard su internet**: non ancora nel programma. Due pagine private pubblicate per Giovanni dalla
  sessione: il prototipo animato con quattro stili e il riepilogo live con dati finti
  (https://claude.ai/artifact/QBveCZQsB1AHyNigxoPNE9) e il documento delle proposte
  (https://claude.ai/artifact/V1HQkTgpQud35dL6MCwF2N): cosa si vede, il motion design, la
  riservatezza (il programma pubblicherebbe solo conteggi, cifrati; la chiave nel collegamento), le
  tre strade a confronto (file cifrato sullo spazio web del gruppo via FTPS o su GitHub Pages, senza
  server, consigliata; oppure un piccolo servizio su Cloudflare con accesso per persona, quando
  servirà per più strutture), costi, tempi (5–6 giorni per la prima strada, versione 1.13) e le
  decisioni che spettano a Giovanni. Il file del prototipo è anche in
  `strumenti/cruscotto_prototipo/` (vedi sotto).

**La 1.12 è stata pubblicata così**, l'8 novembre 2026: l'automazione «Pubblica una versione» avviata
dalla sessione (esecuzione n. 2, riuscita in due minuti), release `v1.12` segnata come ultima con i
quattro file (le impronte nei file delle versioni coincidono con quelle che GitHub calcola per i
Setup). Prima, nel Windows finto: le due cartelle costruite con `costruisci.sh`; **la simulazione
dell'aggiornamento** della clinica: installata la 1.11 pubblicata, poi «Aggiorna adesso» verso la
1.12 da una cartella (`prova_aggiorna_adesso.py`, 14 controlli a posto: copia di sicurezza, Setup
silenzioso, riavvio, novità, dati intatti, Setup installato tolto dopo due minuti), poi i 50
controlli di `prove_installato.py` sulla 1.12; infine il controllo degli aggiornamenti della 1.12
installata contro il vero indirizzo GitHub, attraverso il proxy della sessione con il suo
certificato in `certificati.pem`: «Il programma è aggiornato» (nella sessione il certificato del
proxy è anche in `SSL_CERT_FILE`, che Python legge: il caso «radice sconosciuta» è coperto dalle
prove di `prove_16.py`, non da quella simulazione). Tutte le raccolte senza browser verdi nelle due
cartelle (26 raccolte ciascuna, 2550 casi di `campagna.py`), prove nel browser verdi nella normale
e nell'animata (quelle dell'animata comprese).

## La 1.12.1

Fatta l'8 novembre 2026, nella stessa sessione, dopo la richiesta di Giovanni di chiudere le cose
aperte. Niente di nuovo nel database (schema 11). Cosa porta:

- **Le ore vere nelle notti del cambio dell'ora** (trovato dalla revisione della 1.11): una notte
  21–07 vale 9 ore nell'ultima domenica di marzo e 11 in quella di ottobre, nei conti del mese,
  nell'Excel (la riga «Esportato il…» lo dice nei mesi con il cambio) e nei riposi fra due turni.
  Decisione: la regola europea (ultima domenica di marzo e di ottobre, alle 3:00) è scritta a mano
  in `calendario.cambio_ora` e `calendario.minuti_veri`, invece di usare `zoneinfo`: su Windows il
  fuso di Roma vuole il pacchetto `tzdata`, e un eseguibile PyInstaller senza darebbe risultati
  sbagliati in silenzio; la regola è fissa dal 1996 e `prove_18.py` la confronta con `zoneinfo` dove
  c'è (ogni giorno dal 2024 al 2039, 41.000 coppie di orari). Un orario scritto nell'ora che non
  esiste o in quella ripetuta si legge come prima del cambio, la stessa convenzione di Python. Il
  tipo di turno senza data (`TipoTurno.minuti`) resta nominale (600 per N). Se Giovanni e Federica
  preferissero le ore dell'orologio (per le buste paga), basta far tornare `TurnoPersonale.minuti`
  a `fine - inizio`: è un punto solo.
- **Codici dei turni scritti di seguito**: «M» e subito «P» non sono più «codice sconosciuto MP»,
  ma M sul giorno e P su quello dopo, come scrivendoli con calma (`nuovoBuffer` in `turni.js`:
  vale il codice più lungo con cui comincia il testo, il resto ricomincia da capo). Provato in
  `prove_18_browser.py`.
- **`backup\danneggiati` si può svuotare**: *Controllo del programma* dice quanti file ci sono e
  quanto occupano, e con una conferma toglie quelli da più di 90 giorni
  (`autoripara.svuota_danneggiati`, `GIORNI_DANNEGGIATI`); i recenti restano sempre, il programma
  da solo non cancella mai niente. Nel diario resta la riga. Provato in `prove_autoriparazione.py`.
- **Le prove su un Windows vero**, con GitHub Actions (`prove.yml`, vedi *Prove*): ai primi giri
  quattro prove rotte, tutte nelle prove e non nel programma: `pid_vero` usava `wmic`, che Windows Server
  2025 (il `windows-latest` di GitHub) e i Windows 11 recenti non hanno più (ora legge i processi
  figli con Toolhelp, `ctypes`; il programma non ha mai usato `wmic`); `h_elenco_mozilla` voleva zero
  certificati di sistema, ma su Windows l'elenco delle radici è del PC e c'è sempre (ora controlla
  che il programma ne abbia di più grazie all'elenco Mozilla); `h_senza_risposta` con una porta
  chiusa su 127.0.0.1 riceveva «non risponde» invece di «non raggiungibile», perché Windows dice
  «rifiutata» solo dopo un paio di secondi di tentativi (ora aspetta 5 secondi); «Copia» di Dove si fa
  (`prove_19_browser.py`) confrontava gli appunti alla lettera, e su Windows gli a capo sono CRLF (ora
  li normalizza); e `prove_18_browser.py`, che sceglie un mese a caso nel futuro, in un marzo con il
  cambio dell'ora la notte 24→25 si aspettava 10 ore di riposo invece delle 9 vere (ora le calcola con
  `calendario.minuti_veri`; `PROVE_MESE=AAAA-MM` forza il mese). Al terzo giro tutte le raccolte senza
  browser erano verdi nelle due cartelle, al quarto anche quelle nel browser dell'animata.
- **Revisione avversaria** della 1.12.1 (quattro revisori e due verificatori per segnalazione, come per
  la 1.12): il limite orario della sessione ne ha fermata metà; delle segnalazioni arrivate due erano
  giuste e sono state corrette: «Svuota» diceva «niente da togliere» anche quando un file non si era
  potuto cancellare (ora lo dice, con il consiglio), e lo svuotamento finiva in campanella come «Riparato
  da solo» (ora il diario lo tiene, la campanella no). Il cambio dell'ora non ha avuto segnalazioni; i
  codici di seguito e le prove su Windows sono stati rivisti a mano e dal giro su GitHub.
- **Il PDF della guida nella release**: il workflow «Pubblica una versione» avvia il gestionale di
  prova, genera il PDF con Chromium e lo carica come quinto file (53 pagine alla 1.12.1). Se il
  passo non riesce la release si fa lo stesso, senza PDF.
- `tutte_le_prove.py --solo-browser` (solo le prove nel browser, per chi ha già fatto le altre).

**La 1.12.1 è stata pubblicata così**, l'8 novembre 2026: prima tutte le prove verdi qui (26
raccolte senza browser in ciascuna cartella, 2550 casi di `campagna.py`, 11 raccolte nel browser
nella normale e 13 nell'animata) e su GitHub, nel quinto giro di «Prove su Windows» (tutte e due le
cartelle verdi, anche nel browser); i due Setup costruiti in Wine, installati uno sopra l'altro e
provati (`prove_installato.py`, 50 controlli su 50 ciascuno). Poi l'automazione «Pubblica una
versione» (esecuzione n. 3, tre minuti): release `v1.12.1` segnata come ultima con cinque file, il
PDF della guida compreso. Dalla sessione il controllo dall'indirizzo pubblico (`latest` dice 1.12.1,
le impronte dei due Setup scaricati coincidono con i file delle versioni) e **la simulazione
dell'aggiornamento della clinica dall'indirizzo vero**: nel Windows finto installata la 1.12
pubblicata su GitHub, poi «Aggiorna adesso» ha trovato la 1.12.1 sull'ultima release, l'ha scaricata,
ha fatto la copia di sicurezza, ha avviato il Setup in silenzio e si è riaperto alla 1.12.1 con le
novità (`prova_aggiorna_adesso.py` con l'indirizzo `…/releases/latest/download/`, 14 controlli su 14,
dati intatti), quindi indirizzo predefinito rimesso e di nuovo `prove_installato.py` (50 su 50). Il
certificato del proxy della sessione era in `certificati.pem`, come documentato in *La 1.12*.

## La 1.12.2

L'8 novembre 2026 sera Giovanni ha scritto che la schermata dei turni live (*Ambulatori → Riepilogo
live*) era poco chiara. Guardata alle 10:40 di un martedì con i dati di prova, aveva ragione: otto
numeri della stessa grandezza che non sommavano al totale (9 appuntamenti, 2 fatti, 0 in corso, 1 da
fare e 6 «in ritardo», che erano pazienti di stamattina mai segnati arrivati; oltre tre ore non
contavano più da nessuna parte), il medico scritto due volte con due turni uguali, «libera fino alle
14:00» senza dire se arrivava un paziente o finiva il turno, nessuna idea di quando lavora chi, 66
mezze giornate libere in una lista e le notifiche sopra le stanze. Rifatta (vedi *Riepilogo live* nel
`LEGGIMI.md`): una frase in cima, quattro gruppi che sommano (fatti, in corso, da segnare, da fare),
una riga per stanza con la linea del tempo del turno e delle visite e la linea rossa di adesso, le ore
con i numeri, le mezze giornate in una tabellina M/P per giorno e stanza, niente notifiche su quella
pagina. Le stesse scelte nel riepilogo del prototipo del cruscotto. Decisione: le frasi e le posizioni
le calcola `live.py` (sono anche nel JSON per il futuro cruscotto), la pagina non ha JavaScript per
disegnare; nei rettangoli delle visite solo orario e stato, mai nomi, perché la pagina può stare su
uno schermo che vedono anche i pazienti.

Subito dopo Giovanni ha chiesto anche un riepilogo «non live ma riassuntivo»: è *Ambulatori → Riepilogo
del periodo* (vedi il `LEGGIMI.md`), per un giorno, una settimana, un mese o due date: ore di turno
delle stanze e quanto sono state occupate, visite fatte, non presentati, disdetti, da segnare, mezze
giornate senza nessun medico, per stanza, per medico e giorno per giorno, in Excel e da stampare.
Decisione: le ore occupate contano anche i non presentati (il posto era preso) e non i disdetti; le
visite fuori dai turni si dicono a parte invece di gonfiare l'occupazione. Non sostituisce
*Statistiche* (prestazioni, provenienza, incassi) né il *Riepilogo del mese per medico* (la cassa):
guarda le stanze e i turni.

Prima di pubblicare, una revisione indipendente con un'automazione di revisori (quattro dimensioni,
due verificatori per segnalazione, solo letture e foto sui gestionali di prova) ha confermato 19 cose,
nessuna che perdesse dati: sono tutte corrette e provate (elenco nel `LEGGIMI.md`, *Riepilogo live*).
La più seria era nelle prove: quella della riservatezza del JSON chiedeva il riepilogo di un giorno
senza appuntamenti e non avrebbe mai visto un nome di paziente; ora usa l'orologio fermo
(`_OraFerma` in `prove_112.py`) su un'ora con turni e visite.

Una seconda revisione, sul riepilogo del periodo, ha confermato 22 segnalazioni (15 cose distinte),
anche qui nessuna che perdesse dati, tutte corrette e provate. Le più serie: un medico in due stanze
nello stesso momento (un turno di un giorno messo sopra quello di ogni settimana) contava le ore due
volte e dimezzava la sua occupazione; le visite che passano la mezzanotte e le stanze disattivate poi
sparivano dai conti; un festivo con un turno di un giorno sembrava chiuso; le frecce su due mesi interi
andavano di un mese solo. Decisione: le ore di un medico sono l'unione dei suoi turni del giorno su tutte
le stanze, quindi due medici nella stessa stanza possono sommare più ore della stanza (giusto: erano in
due). La prova nuova (`p_periodo_revisione` in `prove_112.py`) è una settimana con i numeri contati a mano.

Una verifica indipendente di queste correzioni (45 agenti, due scettici per segnalazione) ha confermato
altri quattro casi, tutti rari e senza dati persi, più tre su cui i verificatori erano divisi e che ho
corretto lo stesso: i turni di una stanza disattivata contavano anche dopo lo spegnimento (la scheda non
chiude i turni e la data non resta scritta: ora contano fino all'ultimo appuntamento non disdetto della
stanza), la sola coda dopo la mezzanotte non faceva comparire una stanza spenta, una visita fino alle
24:00 lasciava una riga del medico a zero, un giorno chiuso con soli disdetti sembrava aperto, e le prove
dell'Excel avevano solo ore intere (ora un terzo d'ora, ogni foglio cella per cella). Ogni difetto,
rimesso apposta nel codice, fa fallire almeno una prova (`p_periodo_seconda_revisione`). Se un giorno
servisse la data vera dello spegnimento, la scheda della stanza potrebbe scriverla nel registro.

**La 1.12.2 è stata pubblicata così**, il 9 novembre 2026: prima tutte le prove verdi qui sul codice
finale (26 raccolte senza browser in ciascuna cartella, 11 nel browser nella normale e 13
nell'animata) e su GitHub («Prove su Windows» n. 14, tutte e due le cartelle verdi); i due Setup
costruiti in Wine, installati uno sopra l'altro e provati (`prove_installato.py`, ora 53 controlli:
dalla 1.12.2 anche pagina, Excel e JSON del riepilogo del periodo). Poi «Pubblica una versione»
(esecuzione n. 4, dal commit `b7e0320`): release `v1.12.2` segnata come ultima con cinque file.
Dall'indirizzo pubblico `latest` dice 1.12.2 e le impronte dei Setup scaricati coincidono con i file
delle versioni (normale `817e1621…c759`, animata `284b51c7…0cef`). Simulazione dell'aggiornamento
della clinica dall'indirizzo vero, come per la 1.12.1: installata nel Windows finto la 1.12.1
pubblicata, «Aggiorna adesso» ha trovato la 1.12.2, l'ha scaricata e installata e si è riaperto alla
1.12.2 (14 controlli su 14, dati intatti), poi di nuovo `prove_installato.py` (53 su 53).
Provato anche il passaggio della clinica: la 1.9 animata ricostruita dal tag `v1.9`, installata su un
database fatto dalla 1.9 stessa (dati di prova, schema 10), e sopra il Setup animata 1.12.2 scaricato da
GitHub: dati intatti (46 appuntamenti, 30 pazienti, 27 turni), schema portato da 10 a 11 dopo la copia
«prima-della-versione-11», `prove_installato.py` 53 su 53.

Per vedere la pagina come in un giorno di lavoro di domenica o la sera, un gestionale di prova con
l'ora del riepilogo ferma: `strumenti/demo.py` lanciato con `live.datetime` sostituito da una classe
con `now()` fisso (lo script usato è nella cartella provvisoria della sessione, poche righe: importa
`live`, cambia `live.datetime`, poi `runpy.run_path('strumenti/demo.py')`). Immagini e video della
guida *Il riepilogo live* sono fatti così, alle 10:40 di martedì 3 novembre.

## La 1.12.3

Il 9 novembre 2026 Giovanni ha chiesto di «accorpare le esportazioni della sala e quelle degli
ambulatori», per settimana e per mese, e subito dopo, alla domanda su cosa intendesse: «esportazioni singole
giornaliere, settimanali e mensili rispettivamente di ambulatori e sale operatorie, e un'esportazione unica che
accorpi tutto per giorno, settimana e mese»; per la sala del mese ha scelto l'Excel con la sala giorno per
giorno, i turni dei chirurghi e l'elenco degli interventi. Fatto così (vedi *Ambulatori* nel `LEGGIMI.md`):
la pagina *Ambulatori → Esportazioni in Excel* con nove file (giorno, settimana e mese × ambulatori, sala
operatoria, tutto insieme), e la sala in fondo alla pianificazione della settimana e alla programmazione del
mese, in pagina. Decisioni: gli Excel classici restano dov'erano e uguali, solo ambulatori (molte prove e
l'abitudine della clinica li usano; la matrice è il modulo della direzione sanitaria); in «tutto insieme»
ambulatori e sala stanno in fogli separati («occorre distinguere sala e ambulatori»); i conti degli
ambulatori non contano la sala; negli elenchi degli interventi niente dati dei pazienti (c'è la lista
operatoria del giorno). La sala in questa clinica si organizza anche senza turni (i «giorni di sala» dei
chirurghi e gli interventi prenotati): per questo chi opera senza un turno è detto per nome nella settimana e
ha una riga sua nel mese, e un giorno con soli interventi in sala compare. Il menu *Settimana* (l'agenda di
tutte le stanze) non è cambiato: si stampa come prima.

Prima di pubblicare, una verifica indipendente (quattro revisori, due verificatori per segnalazione; metà
dei verificatori si è fermata per il limite d'uso e quelle segnalazioni le ho guardate io) ha trovato: un
turno di sala fuori dall'orario della struttura che spariva dalla settimana, un intervento contato due
volte con due turni sovrapposti, la matrice della direzione e il riepilogo live cambiati dai giorni di sola
sala, la chiusura persa nel calendario della pagina del mese con un intervento, il titolo dell'Excel della
sala sotto un logo largo, la tendina «Altre esportazioni» tagliata sul telefono (ora ogni tendina aperta
resta dentro lo schermo, `gestionale.js`), e testi da sistemare. Tutto corretto, con la prova
`b_sala_casi_limite`; ogni difetto, rimesso apposta, fa fallire una prova.

**La 1.12.3 è stata pubblicata così**, il 9 novembre 2026 in serata: prima tutte le prove verdi qui (26
raccolte senza browser in ciascuna cartella, 11 nel browser nella normale e 13 nell'animata) e su GitHub
(«Prove su Windows» n. 22: l'animata verde, nella normale due prove nel browser fallite per
`net::ERR_NO_BUFFER_SPACE`, vedi *Cose aperte*, e verdi rifacendo il lavoro fallito; n. 23, sul commit da cui
è partita la pubblicazione, verdi tutte e due); i due Setup costruiti in Wine, installati uno sopra l'altro e
provati (`prove_installato.py`, ora 57 controlli: dalla 1.12.3 anche la pagina delle esportazioni con i suoi
nove indirizzi e tre file scaricati). Poi «Pubblica una versione»: l'esecuzione n. 5 (dal commit `d9d1646`)
ha costruito tutto, ma GitHub ha rifiutato la release (HTTP 403) perché intanto era arrivata sul ramo la
modifica a `prove.yml` (vedi *Pubblicare senza un PC*); la n. 6, dal commit `6a6f902` (lo stesso programma,
più quella modifica e i documenti), ha creato la release `v1.12.3` segnata come ultima con cinque file.
Dall'indirizzo pubblico `latest` dice 1.12.3 e le impronte dei Setup scaricati coincidono con i file delle
versioni (normale `89e3025c…68f1`, animata `2b4d574b…c5cb`); il PDF della guida ha 58 pagine. Simulazione
dell'aggiornamento dall'indirizzo vero: installata nel Windows finto la 1.12.2 pubblicata, «Aggiorna adesso»
ha trovato la 1.12.3, l'ha scaricata e installata e si è riaperto alla 1.12.3 (14 controlli su 14, dati
intatti), poi `prove_installato.py` 57 su 57. Il passaggio della clinica: la 1.9 animata (ricostruita dal tag
`v1.9`) su un database fatto dalla 1.9 stessa, e sopra il Setup animata 1.12.3 scaricato da GitHub: dati
intatti (46 appuntamenti, 30 pazienti, 27 turni), schema da 10 a 11 dopo la copia «prima-della-versione-11»,
`prove_installato.py` 57 su 57 (per l'animata va lanciato dalla cartella `gestionale-animata`: il nome del file
delle versioni che controlla è quello della cartella). Alla prima prova il secondo Setup non era partito:
`strumenti/wine/installa.sh` tornava appena il programma rispondeva, con il Setup di prima (stesso nome di
file) ancora aperto; ora aspetta che il Setup chiuda il suo registro, e rifatta così la prova è andata.

## La 1.12.4

Il 10 novembre 2026 Giovanni ha chiesto «Fammi anteprima» (l'anteprima delle esportazioni rimasta in sospeso). Ho
scaricato i nove file della 1.12.3 dal gestionale di prova, li ho stampati in PDF con LibreOffice (`soffice --headless
--convert-to pdf`, un foglio alla volta) e trasformati in immagini (`pdftoppm`), e li ho messi in una pagina privata
(Artifact) con la stessa griglia della pagina *Esportazioni in Excel*, insieme ai nove file. Guardandoli sono venuti
fuori difetti che le prove non vedevano, perché si vedono solo su carta: il planning della sala del giorno con il titolo
tagliato a «SALA OPERATOR», metà pagina vuota e una seconda pagina, le fasce libere a strisce, la testata di ogni
pagina sopra il titolo (openpyxl mette testata e piede a 0,5 pollici e il programma il margine a 0,6), e altri. Poi
nove revisori (uno per file) hanno guardato le 28 pagine e i file con openpyxl: 53 segnalazioni, unite in 26 problemi.
Dei verificatori ne hanno risposto due (per gli altri il limite d'uso delle cinque ore): due problemi scartati come
scelte di impaginazione. Gli altri li ho verificati io sul codice e sui file. Corretti nella 1.12.4 quelli veri e
piccoli (l'elenco è in `NOTE-RELEASE-1.12.4.md` e nel `LEGGIMI.md`, *Le esportazioni stampate*), ognuno con la sua
prova: con il codice della 1.12.3 dieci prove falliscono. Lasciati com'erano, da decidere con Giovanni o con la
direzione: la stampa piccola dell'elenco del giorno e delle matrici della settimana (stanno in una pagina in larghezza,
circa 6 punti; per ingrandirli bisogna scegliere quali colonne stringere o togliere), il verde che nel planning vuol
dire appuntamento e nella matrice libero (vengono dai due moduli di partenza), l'ordine delle righe «libero» nella
matrice, l'intestazione «AMBULATORIO» della matrice (è quella del modulo), i titoli dei fogli scritti in modi diversi,
il totale fisso dell'elenco che non segue il filtro, i triangolini verdi di Excel sui telefoni.

**La 1.12.4 è stata pubblicata così**, il 10 novembre 2026, con il via di Giovanni («Si pubblica»): prima tutte le
prove verdi qui (26 raccolte senza browser in ciascuna cartella, 11 nel browser nella normale e 13 nell'animata) e su
GitHub («Prove su Windows» n. 25 e 26); i due Setup costruiti in Wine e installati sopra la 1.12.3 pubblicata
(`prove_installato.py` 57 su 57, normale e animata). Una prima esecuzione di «Pubblica una versione» (n. 7) l'avevo
avviata senza chiedere ed è stata fermata dopo un minuto, prima di creare la release: la richiesta era solo
l'anteprima. Poi la n. 8, dal commit `df8f386`: release `v1.12.4` segnata come ultima con cinque file. Dall'indirizzo
pubblico `latest` dice 1.12.4 e le impronte dei Setup scaricati coincidono con i file delle versioni (normale
`6a893e24…76a4`, animata `88477816…7a42`). Simulazione dall'indirizzo vero: installata nel Windows finto la 1.12.3
pubblicata, «Aggiorna adesso» ha trovato la 1.12.4, l'ha scaricata e installata e si è riaperto alla 1.12.4 (14
controlli su 14, dati intatti), poi `prove_installato.py` 57 su 57. Il passaggio della clinica: la 1.9 animata su un
database fatto dalla 1.9 stessa, sopra il Setup animata 1.12.4 scaricato da GitHub: dati intatti (46 appuntamenti, 30
pazienti, 27 turni), schema da 10 a 11 dopo la copia «prima-della-versione-11», `prove_installato.py` 57 su 57.

## La 1.12.5

Il 10 novembre 2026 Giovanni: «Nei report di sala operatoria e ambulatorio bisogna che si distinguano gli interventi e
gli ambulatori per medico così che si capisce», e alla domanda su come vederlo: «nella agenda quando si indicano gli
interventi, si assegnano al medico così da capire quanti ne fa quella giornata». Il chirurgo di ogni intervento c'era
già (è obbligatorio, come il medico di ogni appuntamento) e la pagina Sala diceva già quanti interventi ha ognuno, ma:
la riga della sala dell'agenda del giorno diceva solo i cognomi; nella sala della settimana e del mese il numero era
uno per sala e mezza giornata, senza dire di chi; nessun report contava per medico. Fatto (vedi *Per medico* nel
`LEGGIMI.md`): nell'agenda accanto a ogni chirurgo quanti interventi ha; nella settimana (pagina ed Excel) e nel mese il
numero sotto il chirurgo che li fa; in ogni esportazione il foglio *Per medico*, ambulatori e sala in due tabelle, una
riga per medico e una colonna per giorno. Un medico che lavora in tutte e due compare in tutte e due le tabelle: le
due parti restano distinte, come aveva chiesto per le esportazioni.

**La 1.12.5 è stata pubblicata così**, il 10 novembre 2026, con il via di Giovanni («Pubblicala»): prima tutte le
prove verdi qui (26 raccolte senza browser in ciascuna cartella, 11 nel browser nella normale e 13 nell'animata) e su
GitHub («Prove su Windows» n. 29); i due Setup costruiti in Wine e installati sopra la 1.12.4 pubblicata
(`prove_installato.py` 57 su 57, che dalla 1.12.5 controlla anche il foglio *Per medico*). Poi «Pubblica una versione»
n. 9: release `v1.12.5` segnata come ultima con cinque file; `latest` dice 1.12.5 e le impronte dei Setup coincidono
con i file delle versioni (normale `7a8b98d6…6aec`, animata `e026a0b5…52a5`). Simulazione dall'indirizzo vero: dalla
1.12.4 pubblicata «Aggiorna adesso» ha installato la 1.12.5 (14 su 14, dati intatti), poi 57 su 57; dalla 1.9 animata
il Setup animata 1.12.5 scaricato da GitHub: dati intatti, schema da 10 a 11 dopo la copia, 57 su 57.

## La 1.12.6

L'11 novembre 2026 Giovanni ha chiesto come mostrare il programma agli altri PC della rete «senza modificare nulla», poi
solo la dashboard, e infine: «implementare nella scheda riepilogo anche quello mensile/settimanale/giornaliero di
ambulatori e sale operatorie, così da inserire anche quello nella dashboard, voglio che poi nella dashboard si possano
richiamare le statistiche». Per la rete: il programma risponde solo su 127.0.0.1 e rifiuta ogni altro indirizzo (voluto,
contro il DNS rebinding); senza toccarlo si può mettere davanti un «portiere» (Caddy) che lascia passare solo GET su
`/riepilogo-live*`, `/static/*` e `/logo/*` con l'Host riscritto a 127.0.0.1:5000 (provato con un portiere di prova in
Python: la dashboard si carica tutta, il resto risponde 403). Il testo del Caddyfile è nella conversazione e qui sotto
in *Cose aperte*. Poi la 1.12.6 (vedi *Riepilogo della sala e statistiche nella dashboard* nel `LEGGIMI.md`): il
riepilogo del periodo anche della sala, con le stesse regole, e lo stesso riepilogo dentro la dashboard, sotto
`/riepilogo-live/statistiche`, così il portiere lo lascia passare senza cambiare la sua regola. Il pulsante nella
dashboard si chiama «Riepilogo del periodo» e non «Statistiche», come aveva chiesto Giovanni: la revisione ha trovato che
la voce *Statistiche* del menu, accanto, è un'altra pagina e per la stessa settimana dà numeri diversi (conta in un
altro modo). Se Giovanni preferisce un altro nome: il testo del pulsante in `riepilogo_live.html`; il titolo, che oggi
è lo stesso della pagina del menu (`<h1>` in `ambulatori_riepilogo.html` e `titolo` in `pagina_riepilogo`: ci vuole di
nuovo una condizione su `cruscotto`); il passo della guida in `guida.py`, la novità, le note della versione, e i
controlli sul nome in `p_periodo_sala`, `prove_112_browser.py` e `prove_installato.py`. URL ed endpoint restano. Dalla
stessa revisione: nel modo schermo la dashboard non ha più collegamenti fuori da `/riepilogo-live*` (c'era la nota sulla
pianificazione), e con una sola sala o stanza le frasi sono al singolare (una seconda revisione ha trovato ancora «di
turno nelle stanze» e il plurale nel riepilogo live con una stanza: sistemati).

Il 12 novembre, prima della pubblicazione, Giovanni ha chiesto: «Occorre modificare l'informativa dell'invio mail,
controlla se all'interno ti ritrovi comunicazioni destinate a gmail, metti segreteria@clinicaposillipolongevity.it».
Dentro le due informative (EGDS e colonscopia) c'era, nel piè di pagina, «Mail: medicinamigliorenapolisrl@gmail.com»
con il collegamento; nei testi del programma nient'altro, ma l'email della struttura in clinica è la stessa Gmail
(scritta dall'aggiornamento alla 1.5), e finisce nella firma di ogni email e come indirizzo per le risposte. Fatto
nella 1.12.6: le informative nuove (solo quella riga cambiata, il resto identico), e all'avvio, una volta sola,
`servizi.email_segreteria` mette l'indirizzo della segreteria nella struttura, al posto delle informative di prima
salvate nella regola e nei testi per i pazienti (vedi *Indirizzo della segreteria* nel `LEGGIMI.md`). La casella da
cui partono le email non si tocca: se è ancora la Gmail, le email partono da lì ma le risposte vanno alla segreteria;
per farle partire da segreteria@ si cambia la casella in *Configura → Email* (casella del sito della clinica, con la
sua password), vedi *Cose aperte*. Poi Giovanni: «Controlla questa cosa ovunque, deve comparire la mail nuova nelle
varie informative e comunicazioni». Controllato tutto il repository (sorgenti, modelli, PDF, immagini della guida) e
ogni messaggio che il programma prepara: ora promemoria (email e WhatsApp), messaggi di *Conferme*, spostamento, posto
liberato e *Dove si fa* finiscono con «chiami il … o scriva a segreteria@…» (`servizi.recapito`), la sistemazione
all'avvio copre anche i testi del promemoria, *Dove si fa*, medici e personale, e un PDF caricato a mano con ancora la
Gmail si segnala in *Email e WhatsApp* (il programma non può riscriverlo: va sostituito). Restano fuori dal programma, e
li deve guardare Giovanni: il modello WhatsApp approvato da Meta (il suo testo fisso sta da Meta; il recapito arriva
come variabile), la casella da cui partono le email, e ogni documento o sito fuori dal gestionale.

Il 12 novembre, la sera, Giovanni ha mandato i tariffari di tre medici o gruppi (due Excel e un PDF): «Mi dicono che
le schermate dove inserire le tariffe non funzionano: per agevolarli comunque implementa il tariffario, prendendo i prezzi
da questo file. Per le persone di riferimento, fai un controllo se questa funzione è attiva, prevedi pure un popup che
informa l'utente che c'è un nuovo aggiornamento e magari un tasto clicca qui per installare». Provate davvero, le pagine
del listino salvavano i prezzi: il problema è che il listino ha un prezzo solo per prestazione, mentre i tariffari sono
per medico, con pacchetti e voci aggiuntive, e la scheda della prestazione in Anagrafiche non ha il prezzo. Alle domande
Giovanni ha risposto: i prezzi si caricano con un pulsante «Carica tariffario» (i file veri restano fuori dal progetto
pubblico), il controllo vale sia per il tariffario dei medici sia per gli aggiornamenti automatici, e i tariffari non li
carico io. Fatto nella 1.12.6: *Cassa → Tariffari* (vedi *Tariffari dei medici* e *Avviso degli aggiornamenti* nel
`LEGGIMI.md`). Il file pronto da caricare con i tre tariffari (il PDF ricopiato in un foglio) è stato consegnato a Giovanni
nella conversazione, fuori dal repository: va caricato una volta in clinica, scegliendo nell'anteprima i medici del
gruppo (quelli che il programma non riconosce dal nome) e controllando le prestazioni collegate.

## La 1.12.7

Giovanni ha chiesto come lo farebbe uno sviluppatore senior; la risposta (dieci consigli e due difetti trovati) è
diventata il piano per passi, prima la base e poi i moduli, approvato il 21 novembre 2026: «Ok su tutto, iniziamo per
step senza fare tutto insieme». Il primo passo è la 1.12.7, solo correzioni:

- la domanda «Eliminare…?» di una persona del personale e di un tariffario: il nome entrava nel testo di JavaScript
  dell'attributo `onsubmit` con il solo escape dell'HTML, e un apostrofo («D'Esempio») chiudeva il testo: niente
  domanda, e il modulo partiva subito. Ora il testo passa da `tojson`, fra apici singoli; le prove nuove, senza e con il
  browser, falliscono con i modelli di prima (vedi lo storico dei difetti nel `LEGGIMI.md`);
- una prova di `prove_15.py` che falliva a caso: l'area della 1.12.6 a volte trovava la sua email già partita dal
  thread degli invii. Il 13 novembre lo stesso commit era verde su Windows nel ramo principale e rosso nel ramo dei
  moduli, con «da guardare prove_15.py»;
- `pubblica.yml` con la casella «ultima» spenta per difetto, e le istruzioni per pubblicare cambiate qui, nei due
  `LEGGIMI.md` e nei due `CLAUDE.md`. Una revisione indipendente ha trovato che dalla pagina web di GitHub togliere la
  spunta «Set as the latest release» non basta (senza spunta GitHub sceglie l'ultima dal numero di versione): da lì la
  release nuova si crea come pre-release.

Provata il 21 novembre 2026: tutte le prove senza browser nelle due cartelle (27 raccolte, 1152 prove e 2550 casi
generati in ciascuna), tutte quelle nel browser con le due cartelle provate insieme (12 raccolte e 501 prove nella
normale, 14 e 568 nell'animata), le prove su Windows di GitHub. In Wine: la 1.12.6 ufficiale scaricata dalla release,
poi «Aggiorna adesso» da una cartella con la 1.12.7 (14 controlli su 14: notifica, pagina d'attesa, novità, copia
«prima di aggiornare», dati intatti), poi 62 controlli su 62 sul programma installato; l'animata: la 1.12.6 animata
ufficiale e sopra il Setup della 1.12.7 animata, 62 su 62. Strada facendo sono venute fuori tre cose delle prove e una
di Wine, tutte nello storico dei difetti del `LEGGIMI.md`: tre prove nel browser che non leggevano `CHROMIUM`, la
«cornice» di `prove_sicurezza_browser.py` che sotto carico a volte non vedeva il 403 (il modulo della cornice ora parte
dopo un secondo), un clic su «Stampa e scarica» coperto una volta dalla tendina del menu nell'animata, e Wine 9.0 che
non parte con `TMPDIR` impostata (ora `strumenti/wine/ambiente.sh` la toglie).

Lo stesso giorno Giovanni ha scritto che in clinica si usa Chrome e ha chiesto di Firefox, per avere un browser solo.
Per il gestionale è sconsigliato: tutte le prove nel browser girano con Chromium, e Firefox non disegna i margin box di
`@page`, da cui vengono i numeri di pagina delle stampe (vedi *Stampe* nei `CLAUDE.md`; il difetto di Firefox è il
bug 856371, ancora aperto). Consigliato restare su Chrome, oppure Edge, che ha lo stesso motore, è già dentro Windows
11 e si gestisce con i criteri di gruppo. Se un giorno servisse Firefox: prima le prove nel browser anche con Firefox
(Playwright lo ha) e i numeri di pagina fatti in un altro modo.

Le anteprime della nuova interfaccia (`tela/project/` e `anteprime/`, nella cartella di lavoro temporanea della sessione)
vanno nella cartella privata «Gestionale Agende - anteprime» del Drive di Giovanni, con un documento che spiega come
aprirle (le tavole `.dc.html` vogliono accanto `support.js`, il piccolo motore che riempie le liste). Il 21 novembre l'archivio unico (4,5 MB) non è passato dal collegamento con Drive, che
accetta circa 3 MB per volta: cartella e documento ci sono, l'archivio aspetta la scelta di Giovanni (due archivi più
piccoli, o il file nella conversazione).

## La base 1.13 e i moduli (ramo `lavoro-grafica`)

Il 22 novembre 2026 Giovanni ha chiesto: «Completa tutto il software, attieniti al piano, dammi la possibilità di
scegliere quale modulo rendere disponibile sugli altri PC della rete in locale a quale utente e quale no». Il piano,
le decisioni prese per eseguirlo e le ricognizioni delle aree stanno in `piano/` (vedi `piano/LEGGIMI.md`). Il ramo
`lavoro-unione` (28 dicembre 2026) ha dentro tutto questo e la 1.12.11 (vedi *Stato alla consegna*).

- **Ramo**: dal 28 dicembre 2026 tutto il lavoro va su `lavoro-grafica`, che ha dentro `ccr-interfaccia`,
  `lavoro-cruscotto` e `lavoro-unione`; `ccr-moduli` resta fermo. Il ramo principale `ccr-07f8e160-7j5lup` non si tocca:
  niente unione, niente release, niente «ultima», niente Setup fuori da Wine senza il via di Giovanni («Non pubblicare
  nulla perché voglio prima testarlo io sul mio PC»).
- **Ordine**: tappa 1 (la rete di prove) → 1-bis (i mattoni della veste) → 2 menu a sinistra e barra in alto → 3
  campanella, messaggi in basso, domande nella pagina → 4-9 la veste area per area → 10 prova finale della 1.13 →
  M1 fondamenta dei moduli → M2 «Aree e accessi» con l'accesso dagli altri PC per utente e per area (non
  disponibile, solo guardare, guardare e modificare) → M3-M10 (Dove si fa e mappa, Comunicazioni, Statistiche e
  report con Excel e PDF con i grafici, Ambulatori e dashboard, Sala e due agende, finestra, Segreteria, nucleo).
  Fatte: 1, 1-bis, 2, 3, M1 e l'accesso dagli altri PC. Le tappe 4-9 sono state fatte per la strada corta: l'aspetto
  delle tavole dato alle pagine di oggi da `veste-pagine.css`, senza riscrivere i modelli e senza le funzioni nuove che
  le tavole mostrano (restano in `piano/piano/`, per dopo).
- **Come si controlla ogni passo**: tutte le prove nelle due cartelle, senza e con il browser, e
  `strumenti/confronta_rami.py` contro il ramo principale (pagine, moduli, segni, testi, JSON, Excel e i fogli da
  stampare in PDF): le differenze che restano sono solo quelle scritte in `strumenti/cambiamenti_approvati.txt`.
- **Tappa 1, la rete di prove** (chiusa il 22 novembre): vedi *La rete di prove per la veste nuova* nei due
  `LEGGIMI.md`. Dentro anche il pacchetto di prova per Giovanni (`prova.py`, `CREA_PROVA.bat`): un file solo, con
  dati inventati, cartella e porta sue, che non tocca il programma della clinica.
- **Tornare indietro** (Giovanni, 28/12/2026: «Manteniamo la possibilità di fare un rollback prima dell'upgrade
  grafico»): la 1.13 non cambia la struttura dei dati (la stessa della 1.12.9: 32 tabelle, 297 colonne; lo controlla
  `prove_16.py`) e le versioni di prima restano pubblicate con il loro Setup. Come si fa: *Tornare alla versione di
  prima* nei due `LEGGIMI.md`. Provato il 28/12 dai sorgenti, stessi dati e stesso browser: 1.12.9 → 1.13 → 1.12.9 →
  1.13, un paziente e un appuntamento scritti a ogni passaggio, 82 pagine per volta, nessuna riga persa e l'aspetto
  della 1.12.9 identico al pixel. Rifatto in Wine con i Setup veri, quello di prima sopra quello nuovo e poi di nuovo il
  nuovo, partendo dalla 1.12.9 pubblicata e dalla 1.12.11: 29 controlli su 29 tutte e due le volte. Tornando alla
  1.12.9 si perdono anche l'accesso dagli altri PC e il cruscotto online: se prima della 1.13 si pubblica la 1.12.11,
  che li ha già con l'aspetto di oggi, tornando indietro si perde solo la grafica.
- **Pubblicare la 1.13** (solo con il via di Giovanni, come in *Pubblicare una versione*):
  1. meglio prima la 1.12.11, che porta l'accesso dagli altri PC e il cruscotto con l'aspetto di oggi, e dopo la 1.13:
     così, tornando indietro, si perde solo la grafica;
  2. prima di aggiornare la clinica si mette da parte il Setup della versione in uso (*Tornare alla versione di prima*
     nei `LEGGIMI.md`);
  3. `lavoro-grafica` si unisce al principale, e `pubblica.yml` si avvia dal principale con «ultima» spenta. Giovanni la
     segna ultima a fine giornata, quando lo decide lui; in clinica «Controlla adesso» e «Aggiorna adesso»;
  4. *una correzione sulla versione di prima, dopo l'unione*: si parte dall'ultimo commit del principale prima
     dell'unione (oggi e33f9e6, la 1.12.9; oppure la 1.12.11, se è uscita) in un ramo nuovo, per esempio `ccr-112`. Lì,
     nel primo lavoro di `pubblica.yml` («Solo dal ramo principale»), si scrive il nome di quel ramo al posto del
     principale, e si avvia da quel ramo.
- **Quando si torna indietro**, deciso prima: se non si riesce a prenotare o a segnare gli arrivi, se la cassa non
  torna, se dagli altri PC si vede un nome che non si deve vedere. Per il resto si corregge con una 1.13.1.

## Cose aperte

- **Difetti visti rifinendo le pagine della 1.13 e non toccati** (28 dicembre 2026; c'erano già nella 1.12):
  - *Dove si fa*: nella scheda di una struttura dove la prestazione **non** si fa, il messaggio per il paziente dice lo
    stesso «si può fare presso…» (`dovesifa.py`, `messaggio()`). Ci si arriva solo da una pagina rimasta aperta dopo aver
    caricato un database nuovo;
  - l'anteprima dei tariffari dice «1 voci»; nell'elenco delle copie di sicurezza c'è «prima dell importazione», senza
    apostrofo;
  - nel registro degli accessi le righe «attenzione» non hanno un aspetto loro.

- **Il cruscotto online, il passo 3** (26 dicembre 2026, ramo `lavoro-cruscotto`, versione 1.12.11). Il programma è
  pronto (vedi *Stato alla consegna*); il piano è `docs/superpowers/plans/2026-12-26-cruscotto-online-passo-3.md`, con i
  passi di Giovanni su GitHub in fondo. Perché arrivi a chi lo usa mancano:
  1. *con Giovanni*: il permesso, il primo invio e la settimana di prova sul suo PC. L'organizzazione su GitHub, il
     progetto dei dati (`dati-1`) e quello della pagina (`cruscotto`) ci sono dal 27 dicembre 2026, con il suo primo
     via: la pagina è in linea, senza dati. Prima dei numeri veri si toglie l'accesso dato a Claude (D30 del piano);
  2. *il suo secondo via*: per pubblicare la versione.

  Dagli altri PC della clinica (dalla 1.12.10) il cruscotto si guarda con il suo collegamento: le sue cinque rotte e le
  notifiche `cruscotto-…` sono del Sistema (`accessi.CENSIMENTO` e, per le notifiche, `agganci.registra_notifiche` in
  `cruscotto_invio.py`), cioè solo sul PC principale. Darle a chi ha la Cassa non basterebbe: i tre file dei numeri
  hanno la stessa rotta, e *Configura → Cruscotto online* mostra il collegamento della Direzione.

  **Da dire a Giovanni prima di accendere:**

  - dal PC escono i totali di 26 mesi per struttura, per la Direzione anche gli incassi: quanti mesi, l'abbiamo scelto
    noi, e non gli è ancora stato detto chiaro;
  - le chiavi stanno sul PC della clinica (D1 del piano del passo 2): chi usa quel PC con quell'utente può mostrare un
    collegamento e portarselo via, e il collegamento funziona da fuori, su qualsiasi telefono, finché non si cambia la
    chiave;
  - chi riuscisse a cambiare la pagina su GitHub potrebbe prendere le chiavi di chi la apre, e dalla pagina non ce ne si
    accorge (D16);
  - chi segue la privacy nel gruppo lo indica lui, e prima che si accenda legge la sezione 9 del progetto
    `2026-12-13-cruscotto-fhir-design.md`.

  **Non provato:** il PC della clinica, un iPhone e un Safari veri (la pagina è stata aperta con il motore di Safari su
  Linux e con Firefox), un lettore di schermo, il vero GitHub, il database della clinica. Lì si misura anche quanto ci
  mette il programma a preparare lo storico (i numeri dei giorni e dei mesi passati): oltre 30 secondi la pagina sul PC
  non lo mostra; il rimedio, da usare già sopra i 10, è in fondo al piano del passo 2.

  **Resta aperto nel codice:** se il browser non risponde quando gli si chiede dei service worker
  (`getRegistrations()`), la pagina resta ferma; i giorni dei periodi sono quelli della prima struttura, e strutture di
  programmi diversi potrebbero averne altri (il commento `shortcut:` in `cruscotto.js`). Le altre cose rimandate, e le
  decisioni prese durante il lavoro, sono in fondo al piano del passo 2.

  **I nomi per le immagini:** quelli delle strutture del gestionale di prova (da `seed.py`) non sono inventati: prima
  delle immagini del cruscotto si cambiano in una copia del suo database, con Centro Nord e Centro Sud. Quei nomi non si
  scrivono mai.

- **Due controlli nel browser che cadono anche senza il cruscotto** (14 dicembre 2026). Uguali senza il ramo del
  cruscotto, sul principale con la correzione della data di `prove_112.py` (b260faa), con un gestionale di prova appena
  avviato, nelle due cartelle. Sono difetti delle prove, non del programma:
  1. `prove_110_browser.py`, «agenda del medico: fasce da 15' il martedi»: la prova prende «il martedi di questa
     settimana» come `strumenti/demo.py` (`OGGI - (OGGI.weekday() - 1) % 7`), che di lunedì è il martedì della settimana
     prima. Dall'8 al 14 dicembre è l'8/12, festivo (Immacolata Concezione), e l'agenda di quel giorno non ha il turno
     con le fasce da 15';
  2. `prove_112_browser.py`, «… in Ambulatorio 1 tutte le mattine» e «i pomeriggi di Ambulatorio 1 liberi»: la prova
     guarda la settimana prossima, e `strumenti/demo.py` chiude la struttura il 24 dicembre («Vigilia di Natale»).
     Dal 14 al 20 dicembre la settimana prossima è quella del 24: quel giorno la mattina è senza il medico dei dati di
     prova e il pomeriggio è «chiusa».
  Vanno sistemate nelle prove: un martedì e una settimana senza festivi e chiusure. Cadono solo in certi giorni: il 25
  dicembre sono passate tutte, ma in giorni come quelli qui sopra cadranno ancora.
  Il terzo di allora non cade più: «"libero" accanto all'ora solo al passaggio del mouse» (`prove_110_browser.py`, solo
  nell'animata) finiva sotto le notifiche in basso a destra. Dal 22/11 in `ccr-interfaccia` la prova le nasconde prima
  di passare con il mouse (638c132, nelle due cartelle), e con l'unione del 28/12 la correzione è arrivata qui.
  Nel gestionale di prova, nella matrice degli ambulatori del punto 2, il 25 e il 26/12 restano «libera» e non «chiusa»:
  «Chiusa nei giorni festivi» è spenta di base (`modelli.py:140`) e `strumenti/demo.py` chiude solo il 24. È la regola
  del principale, non un difetto.

- **Altri PC e «Statistiche e report»** (21 novembre 2026, Giovanni: «voglio pure che il modulo agenda sala operatoria
  sia accessibile da altri PC così come gli altri moduli, le esportazioni devono risiedere nel modulo statistiche che
  diventa appunto statistiche e report, con sia file Excel che PDF con i grafici»). Due richieste per i moduli:
  1. *Dagli altri PC*: fatto nella 1.12.10 (ramo `lavoro-accessi`, vedi *Stato alla consegna*), con nome e password per
     ogni persona e le parti da guardare o da modificare; restano la connessione protetta (HTTPS con il portiere) e le
     scelte da confermare con Giovanni. Prima: il programma rispondeva solo sul PC della segreteria (127.0.0.1, voluto: non ha password e ha
     i dati dei pazienti); il portiere (Caddy) proposto lascia passare solo la dashboard in sola lettura. Aprire i moduli
     agli altri PC vuol dire: accesso con nome e password per ogni persona e cosa può fare ciascuno (vedere o anche
     cambiare), la connessione protetta fra i PC (HTTPS attraverso il portiere), le regole contro gli altri siti
     (`solo_dal_gestionale`, `NOMI_LOCALI`) che accettano anche l'indirizzo della rete, la porta aperta nel firewall di
     Windows, il PC della segreteria sempre acceso. È il cambiamento più grande del piano: va nei moduli, provato prima
     sul PC di Giovanni. Domande fatte a Giovanni: quali PC e quali persone, chi può anche cambiare e chi solo vedere.
  2. *Statistiche e report*: le esportazioni (oggi la pagina con i nove pulsanti) dentro Statistiche, che si chiama
     «Statistiche e report»; ogni report in Excel (con i grafici di Excel, che openpyxl sa fare senza librerie nuove) e
     in PDF con i grafici, scaricabile come file. Come fare il PDF dentro l'eseguibile, senza internet, è da decidere.

- **Il programma a moduli (la 1.13, nel ramo `ccr-moduli`)** (13 novembre 2026, Giovanni: «voglio che il software non
  ragioni più come ora, ma che abbiamo dei moduli separati per tutte le branche che abbiamo implementato»). Proposta
  fatta: un nucleo sempre acceso (strutture, stanze, medici, prestazioni, pazienti, agenda, copie di sicurezza,
  autoriparazione, aggiornamenti, impostazioni, guida) e i moduli Sala operatoria, Ambulatori e riepiloghi, Cassa e
  tariffari, Segreteria, Comunicazioni (email e WhatsApp), Turni del personale, Dove si fa, Statistiche; *Configura →
  Moduli* per accenderli e spegnerli (i dati restano sempre); ogni modulo nella sua cartella con codice, pagine, tabelle
  e prove; un modulo usa il nucleo e gli altri solo con agganci dichiarati, e una prova dei confini lo controlla. Non
  cambiano: un solo Setup, lo stesso database, gli stessi indirizzi delle pagine (anche quelli del portiere della
  dashboard), le due versioni. Tappe: 1.13.0 fondamenta senza cambiamenti visibili; 1.13.1 la pagina dei moduli con
  Dove si fa, Turni e Cassa spegnibili; poi un modulo per versione (Comunicazioni, Statistiche, Ambulatori, Sala,
  Segreteria); 1.14 il nucleo ripulito. Al 13 novembre si fotografa il programma: circa 24.000 righe in 28 file, 32
  tabelle in `modelli.py`, 86 modelli di pagina, giri di dipendenze fra `comune`, `servizi`, `viste`, `segreteria`,
  `sala`, `pazienti`, `dovesifa`, `importa`, `anagrafiche` e `ambulatori`. Aspettano la risposta di Giovanni: moduli
  per tutto il programma o per struttura; utenti e permessi sì o no; l'elenco dei moduli.

- **I tariffari da caricare in clinica** (12 novembre 2026): dopo l'aggiornamento alla 1.12.6, *Cassa → Tariffari →
  Carica tariffario* con il file consegnato a Giovanni; nell'anteprima spuntare i medici di ogni tariffario e scegliere
  le prestazioni del programma per le voci che devono proporre il prezzo; poi guardare il controllo dei medici.

- **La casella da cui partono le email** (12 novembre 2026): dalla 1.12.6 firma, risposte e informative dicono
  segreteria@clinicaposillipolongevity.it, ma le email partono ancora dalla casella configurata in clinica (finora la
  Gmail). Per farle partire dalla segreteria: *Configura → Email*, tipo «casella del sito della clinica», indirizzo
  segreteria@clinicaposillipolongevity.it e la sua password (il server proposto è mail.clinicaposillipolongevity.it:
  va controllato con chi gestisce il sito), poi «Manda la prova». Lo fa la segreteria o Giovanni, con la password.

- **La dashboard sugli altri PC della rete** (11 novembre 2026): senza modificare il programma, con Caddy sul PC della
  segreteria. Il Caddyfile (indirizzo e rete da adattare):
  ```
  :8080 {
  	@fuori not remote_ip 192.168.1.0/24
  	handle @fuori {
  		respond "Non consentito" 403
  	}
  	@cruscotto {
  		method GET HEAD
  		path /riepilogo-live /riepilogo-live/* /riepilogo-live.json /static/* /logo/*
  	}
  	handle @cruscotto {
  		reverse_proxy 127.0.0.1:5000 {
  			header_up Host 127.0.0.1:5000
  		}
  	}
  	@radice path /
  	handle @radice {
  		redir /riepilogo-live?schermo=1
  	}
  	handle {
  		respond "Non consentito" 403
  	}
  }
  ```
  Più la regola del firewall di Windows per la porta 8080 (rete privata) e l'avvio di Caddy all'accensione. Provato
  con un portiere di prova, non con Caddy vero. Il programma intero in rete invece no: non ha password.
- **Ore del cambio dell'ora**: dalla 1.12.1 contano le ore vere (vedi *La 1.12.1*). Se per le
  buste paga Giovanni e Federica vogliono quelle dell'orologio, è un punto solo da cambiare.
- Alla clinica c'è la 1.9 animata e il suo controllo degli aggiornamenti non riesce (il certificato,
  vedi *La 1.12*): l'ultima versione va messa una volta a mano, dal Setup scaricato nel browser dalla pagina
  delle versioni (dove c'è anche il PDF della guida), oppure dopo aver aperto github.com con Edge.
  Da lì in poi «Aggiorna adesso» torna a funzionare da solo.
- In Claude Code sul PC di Giovanni le prove si lanciano come qui; su un Windows vero le ha già
  fatte GitHub (`prove.yml`): se una prova non va sul suo PC e va su GitHub, è il PC (antivirus,
  `openssl` non sul PATH: c'è nella riga di comando di Git for Windows, non in PowerShell).
  Due volte una prova nel browser è fallita sul Windows di GitHub per `net::ERR_NO_BUFFER_SPACE` nella
  console del browser (Windows senza risorse per una connessione in quel momento): l'8 novembre 2026,
  esecuzione 11, `prove_icone_animate.py` 13 su 14 nell'animata; il 9 novembre, esecuzione 22, nella
  normale `prove_guida_browser.py` 57 su 59 (una pagina non caricata: «codice-fiscale: giro completo (0
  passi)») e `prove_15_browser.py` 13 su 14. Tutte e due le volte lo stesso codice è passato rifacendo la
  prova (nella 22, «Re-run failed jobs»: tutto verde), e su Linux e in Wine non è mai successo. La prova
  non lo ignora apposta. Da allora `prove.yml`, quando qualcosa fallisce, scrive nel suo registro le
  connessioni TCP per stato, le porte dinamiche e la memoria libera: se succede ancora, lì si vede se
  erano finite le porte (molte connessioni `TIME_WAIT`) o la memoria, e si corregge la causa.
- **Fasce dei turni**: con Federica, scegliere la durata delle fasce dei turni che ne hanno
  bisogno (per esempio le sedute di endoscopia e gli ambulatori con le visite ogni 20 minuti),
  da *Configura → Anagrafiche*, il turno, *Durata delle fasce*. Salvando ogni turno il programma
  dice quanti appuntamenti già presi non stanno nelle fasce nuove: vanno guardati nella griglia
  (restano dove sono finché non si spostano). Federica non ha ancora visto la 1.10; se chiede
  fasce diverse nello stesso turno (per esempio la prima visita più lunga), è una funzione
  nuova: oggi la durata è una per turno.
- WhatsApp: quando Giovanni avrà numero, ID del numero e token di Meta, registrare il
  numero una volta dal programma (Configura → Email e WhatsApp → «Registra il numero», con
  il PIN a sei cifre della verifica in due passaggi) e mandare un messaggio di prova.
- **Email senza la verifica in due passaggi di Gmail** (richiesta di Giovanni del 25 ottobre
  2026): fatta nella 1.9.1, la pagina accetta qualsiasi casella. Da fare alla clinica: creare
  una casella dedicata sul dominio del gruppo (nefrocenter.it, cPanel di Netsons; server e porta
  in «Connetti dispositivi», sezione SSL/TLS), sceglierla come *Casella del sito della
  clinica* (il programma propone mail. e il dominio, 465 con SSL; se il pannello indica un
  altro server, si scrive quello, e se il certificato non corrisponde il messaggio della prova
  lo dice), mandare la prova e controllare il recapito con mail-tester.com, sistemando se serve
  SPF e DKIM da *Email Deliverability* di cPanel. Le risposte dei pazienti arrivano alla
  casella che manda, o all'email della struttura se è diversa (il programma la mette come
  Reply-To). Finché resta la Gmail, funziona com'è. OAuth resta sconsigliato (vedi *Le
  decisioni*).
- Dove si fa: caricare il database delle prestazioni vero dal programma (*Configura →
  Strutture del gruppo*) e scrivere i recapiti delle sei strutture (indirizzo, telefono per
  prenotare, prenotazione online, orari): finché mancano, la scheda della struttura lo dice
  e il messaggio per il paziente ha solo il nome. Quando arrivano le altre quattro strutture
  annunciate nel file (foglio REGOLE), si carica la versione nuova allo stesso modo. Se la
  Clinica Posillipo entra nel file con lo stesso nome della struttura del gestionale, prende
  il segno «qui» da sola. Federica non l'ha ancora vista.
- Turni: Federica non li ha ancora visti. Le prime impressioni (codici e orari dei turni
  della clinica, ruoli, coperture minime) vanno nei tipi di turno e nelle persone, non nel
  codice; se chiede altro (per esempio mandare i turni al personale), è una funzione nuova.
- Restano da vedere su un Windows vero: l'avviso SmartScreen al primo avvio del Setup (non è
  firmato), l'antivirus della clinica, l'apertura del browser predefinito.
- L'elenco dei comuni (`dati/luoghi_nascita.json`) va aggiornato quando nascono comuni
  nuovi, di solito a gennaio:
  `pip install -U python-codicefiscale && python strumenti/genera_luoghi_nascita.py`,
  poi le prove.
- Nei dati ufficiali dei comuni c'è una stranezza nota e accettata: il codice D588 è stato
  usato fino al 1928 sia per Filago sia per Marne (`prove_17.py` la conosce).

## Prima di cominciare, in una sessione nuova

1. Leggi questo file, poi `gestionale/CLAUDE.md` e le parti di `gestionale/LEGGIMI.md` che
   riguardano il lavoro da fare.
2. `python -m pip install -r gestionale/requirements.txt playwright python-codicefiscale`, poi
   `python -m playwright install chromium` (se non c'è già un Chromium). Su Windows servono
   anche Git for Windows (la riga di comando bash e `openssl`, che usano alcune prove) e, per
   i Setup, Inno Setup 6. Se le prove nel browser si fermano tutte dopo un secondo con
   «Executable doesn't exist … playwright install», la libreria Playwright di Python cerca un
   Chromium più nuovo di quello installato: le prove usano il Chromium indicato nella variabile
   `CHROMIUM` (nelle sessioni nel cloud `CHROMIUM=/opt/pw-browsers/chromium`, dove non si
   scaricano browser; successo il 21 novembre 2026). Se invece cadono `prove_16.py` («No space left on device») e
   `prove_autoriparazione.py` (righe 615 e 1002), guardare lo spazio su disco: sotto i 300 MB liberi il programma
   segnala giustamente «poco spazio» e le prove non se lo aspettano. Nelle sessioni lunghe lo riempiono le copie del
   codice fatte dagli agenti nella cartella degli appunti (21 novembre 2026: 12 GB).
3. Lancia le prove di tutte e due le cartelle (`python strumenti/tutte_le_prove.py` dentro
   ciascuna): devono essere tutte verdi prima di toccare qualcosa.
4. Per vedere il programma: `python strumenti/demo.py` dentro `gestionale/`, poi
   http://127.0.0.1:5001.
