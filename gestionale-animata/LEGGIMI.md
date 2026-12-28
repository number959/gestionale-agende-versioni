# Gestionale agende

Agenda delle stanze per l'accettazione. Nato per la Clinica Posillipo, è uguale per
ogni struttura: nome, logo, società e colori si impostano dal programma. Gira sul PC
della segreteria, con un solo utente; internet serve solo, in uscita, per le email e i
WhatsApp ai pazienti e per scaricare gli aggiornamenti. Il database è un file unico.

**Questa è la versione con le animazioni.** È la versione normale con in più le animazioni (vedi
*Animazioni*): stesse funzioni, stesso database. `GestionaleAgende-animata-setup.exe` si
installa sopra la versione normale e viceversa: si passa dall'una all'altra
reinstallando, i dati restano.

**Novità della 1.11.** **Il programma si ripara da solo.** Se il database si rovina (la
corrente saltata, un disco che sbaglia) il programma se ne accorge all'avvio e ogni mezz'ora: lo
ripara senza perdere niente quando si può (un indice rovinato si rifà dai dati), altrimenti rimette
l'ultima copia di sicurezza buona e dice da che ora ricontrollare; il file rovinato non si cancella
mai, resta in `backup\danneggiati` per l'assistenza. Se il programma si **blocca**, basta cliccare
di nuovo l'icona: quello bloccato si chiude e se ne apre uno nuovo; se una pagina resta ferma troppo
a lungo, o mancano i file del programma, si **riavvia da solo**. I lavori in sottofondo (copie,
email, aggiornamenti) se si fermano ripartono. Le copie di sicurezza sono **più frequenti** (una
ogni due ore se ci sono modifiche, oltre a quella del giorno) e si fanno anche quando la cartella
scelta non si raggiunge. Tutto si vede in *Impostazioni → Controllo del programma*, e la campanella
avvisa (vedi *Autoriparazione*). Corretti anche alcuni difetti trovati studiando i guasti: il
ripristino che si fermava proprio con il database rovinato, l'orologio del PC indietro che faceva
sparire le copie appena fatte, le copie della cartella accanto al database che non si vedevano.

**Novità della 1.10.** **Le fasce di ogni ambulatorio.** Ogni turno può avere la sua **durata
delle fasce** (*Configura → Anagrafiche*, il turno, *Durata delle fasce*): visite ogni 20 minuti
in un ambulatorio, esami ogni 15 nella sala endoscopia, mentre il resto della clinica resta con
le fasce della struttura. La prestazione occupa le **fasce intere** che le servono: una
colonscopia da 45 minuti con fasce da 15 ne occupa tre, una visita da 30 con fasce da 20 ne
occupa due (fino a 40 minuti), un esame più corto della fascia la occupa tutta, così non
restano buchi da 10 minuti prenotabili per sbaglio. La griglia lo mostra (in testa alla colonna
*fasce da 15'*, ogni fascia libera con la sua ora, righe alte in proporzione al tempo), e
**Prima disponibilità** e **Sposta** propongono le ore delle fasce. Un'ora scritta a mano a
metà fascia si salva con un avviso; nella stessa fascia il programma non mette un secondo
appuntamento. Gli appuntamenti già presi restano dove sono: salvando il turno il programma
dice quanti non stanno nelle fasce nuove, e si possono sempre modificare. Senza fasce
proprie nei turni tutto resta come prima (vedi *Fasce dei turni*).

**Novità della 1.9.1.** **L'email con qualsiasi casella, anche senza Gmail.** In *Configura →
Email e WhatsApp* si sceglie il tipo di casella: quella del **sito della clinica** (bastano
indirizzo e password, niente verifica in due passaggi), **Aruba**, **Gmail** o un **altro
server**; server, porta e sicurezza si compilano da soli e le istruzioni sono quelle del
tipo scelto. Per i fornitori che danno un nome utente diverso dall'indirizzo c'è il suo
campo, per un server della rete interna che non chiede la password una spunta. Se un'email
non parte, il messaggio dice cosa correggere (la password, porta e sicurezza che non vanno
insieme, il nome del server). La Gmail già collegata continua a funzionare com'è (vedi
*Email e WhatsApp ai pazienti*).

**Novità della 1.9.** **Dove si fa.** Nuovo menu *Dove si fa* (tasto D): si scrive la
prestazione come la dice il paziente («risonanza ginocchio», «tac torace», «holter») e si
vedono subito le **strutture del gruppo** dove si fa, con le sigle d'uso (RM, TC, RX, ECG,
MOC…), singolari e plurali e le parole scritte male corrette da sole. Un clic sulla struttura
apre la sua **scheda**: indirizzo con la mappa, telefoni, prenotazione online, orari, come si
prenota e il **messaggio già scritto per il paziente**, da copiare, mandare su WhatsApp o
per email, o stampare. Scelto il paziente (anche dalla sua scheda), il messaggio porta il
suo nome e parte verso i suoi recapiti. I pazienti indirizzati restano in un **registro**
(con Excel e nelle Statistiche). Il **database delle prestazioni** del gruppo, il file
Excel con una X per ogni struttura dove si fa una prestazione, si carica da *Configura →
Strutture del gruppo*, dove si scrivono anche i recapiti; per una versione nuova del file
basta caricarla, con l'anteprima di cosa cambia. La ricerca in alto (tasto /) trova anche
le prestazioni (vedi *Dove si fa*).

**Novità della 1.8.** **Turni del personale.** Nuovo menu *Turni*: medici, infermieri, OSS,
tecnici, accettazione e ausiliari, nel **mese** (il foglio dei turni con i codici M, P,
N…), nella **settimana** (con orari, aree e le ore di ciascuno contro quelle del contratto)
e nel **giorno a ore** (chi c'è ora per ora, con gli ambulatori dei medici dall'agenda). I
turni si mettono come in un foglio di calcolo: clic sulla cella oppure il codice scritto da
tastiera, più celle insieme trascinando o con Maiusc e le frecce; Ctrl+Z annulla e Ctrl+Y
rifà. Il programma rifiuta i turni sovrapposti (anche con la notte del giorno prima),
segnala i riposi sotto le 11 ore, conta ore, notti, festivi e assenze e, con le **coperture
minime**, colora i giorni in cui manca qualcuno. Lo **schema a rotazione** ripete una
sequenza (M M P P N SN R R) sfasata persona per persona, con l'anteprima; la settimana si
copia dalla precedente; il mese si stampa o si scarica in Excel; nella pagina *Oggi* c'è
*In servizio oggi* (vedi *Turni del personale*). In *Email e WhatsApp* il numero WhatsApp
**si registra dal programma** con il PIN, e gli errori di Meta si spiegano in parole
semplici. Le tendine del menu e *Stampa e scarica* della giornata restano sempre sopra la
pagina e le notifiche.

**Novità della 1.7.** **Codice fiscale controllato e calcolato.** Nella scheda del paziente e
nella prenotazione il codice fiscale si controlla mentre lo si scrive: se è sbagliato il
programma dice cosa non va (la lunghezza, il carattere al posto sbagliato, una data che non
esiste, l'ultima lettera di controllo) e non lo salva; da un codice giusto si riempiono da
soli data, sesso e luogo di nascita. Senza codice, con cognome, nome, sesso, data e luogo di
nascita, il codice si calcola da solo. Il luogo si sceglie da un elenco con tutti i comuni,
anche quelli soppressi o rinominati, e gli stati esteri. Per i pazienti già in archivio:
aggiornando, sesso, luogo e data di nascita si ricavano dai codici validi, e la pagina
*Pazienti → Controllo dei codici fiscali* mostra quelli non validi, quelli che non
corrispondono ai dati, lo stesso codice su due schede e chi è senza (vedi *Codice fiscale*).
Gli aggiornamenti sono già impostati sulle versioni pubblicate su GitHub.

**Novità della 1.6.** **Videoguide**: ogni guida di *Aiuto → Come fare…* ha il suo video
(*Guarda il video*), la guida sullo schermo registrata sui dati di prova con un puntatore
che va dove si clicca; si apre grande sopra la pagina e parte subito. **Aggiorna adesso**:
il programma si accorge da solo delle versioni nuove (le cerca fra quelle pubblicate su
GitHub, all'indirizzo già impostato), scarica il Setup e lo controlla; compare la notifica
*Aggiornamento disponibile* e da *Configura → Aggiornamenti* un clic fa la copia di
sicurezza, installa e riapre il programma in circa un minuto (vedi *Aggiornamenti dal
programma*). Dopo ogni aggiornamento si apre la pagina delle **Novità**, con il video di
ogni novità; si ritrova in *Aiuto → Novità*.

**Novità della 1.5.** Email e WhatsApp ai pazienti (vedi *Email e WhatsApp ai pazienti*).
Prenotando un esame endoscopico del Dr. Galasso parte da sola la mail di preparazione
dell'accettazione, con le informative di gastroscopia e colonscopia allegate. **Ogni medico
può avere le sue email**, con testi e informative sue: per le sue prestazioni parte la sua
al posto di quella per tutti i medici, e un'email già fatta si duplica per un altro medico.
Dalla pagina dell'appuntamento ogni email si manda anche a comando. Il giorno prima, all'ora scelta, parte il **promemoria**:
su WhatsApp quando è configurata la piattaforma di Meta, altrimenti per email; la pagina
Conferme dice cosa è partito e chi resta da chiamare. Le email partono dalla casella
configurata in *Configura → Email*; l'email della struttura compare nelle stampe, nella firma
delle email e come indirizzo per le risposte: dalla 1.12.6 è segreteria@clinicaposillipolongevity.it
(prima la Gmail della clinica, vedi *Indirizzo della segreteria*). Nel modulo di prenotazione ci
sono **data di nascita**, **codice fiscale** (la data si riempie da sola) e il nuovo
**indirizzo** del paziente, anche nella scheda e nell'importazione. Il **mese** mostra la
sala operatoria: interventi e chirurghi di ogni giorno, e chi opera di solito quel giorno
ed è ancora libero. Il **logo nuovo** della clinica, *Clinica Posillipo · Longevity
Institute*, prende il posto del precedente da solo con l'aggiornamento, e i caratteri sono
quelli del sito della clinica: **Manrope** per i titoli, **Inter** per il testo. **Per
aggiornare non si disinstalla**: si avvia il Setup nuovo, che dice quale versione c'è e
quale arriva; il numero della versione installata è in *Aiuto → Come fare…*.

**Novità della 1.4.6.** La seconda parte della stessa revisione (vedi *Dodicesimo giro*).
Il gestionale accetta moduli solo dalle sue pagine e risponde solo agli indirizzi del PC:
un sito aperto nello stesso browser non può più cambiare o leggere niente. Importando
un'agenda, fra due medici con lo stesso cognome vince quello attivo, e se ne restano due
attivi l'anteprima lo dice. Le email con l'agenda o il riepilogo del medico restano entro
il limite di Outlook e si fermano a una riga intera. I file Excel scaricati non lasciano
più copie nella cartella temporanea di Windows. Eliminando un turno il programma dice
quanti appuntamenti restano fuori turno. Nei testi di moduli e messaggi `{Paziente}`
vale come `{paziente}`.

**Novità della 1.4.5.** Correzioni, da una revisione esterna del codice verificata punto
per punto (vedi *Undicesimo giro*). Nell'importazione tre righe alla stessa ora nella
stessa stanza non passano più come nuove, una stanza occupata dopo l'anteprima diventa un
appunto da confermare, lo stesso medico scritto in due modi viene segnalato se è in due
stanze alla stessa ora, e si leggono i file "Testo Unicode" di Excel e i CSV del Mac. Le
serie copiano la degenza; una stanza con soli appuntamenti disdetti si disattiva; la
settimana del medico non mostra più "libero" dentro un intervento lungo; niente doppioni
del paziente per un accento, un apostrofo o il secondo telefono; un telefono di meno di
sei cifre si ferma già in prenotazione; un importo 0 non è "da incassare"; con più
strutture i pazienti nuovi sono quelli della struttura scelta.

**Novità della 1.4.4.** Più semplice da usare. Il **menu** mostra solo le pagine di tutti i
giorni; le altre stanno in tre gruppi che si aprono passandoci sopra: *Segreteria*
(conferme, da confermare, chiusura, da fare, lista d'attesa, prima disponibilità,
elenco), *Aiuto* e *Configura* (anagrafiche, importazione, impostazioni). Nella giornata
le stampe sono raccolte in *Stampa e scarica*. C'è una **guida**: in **Aiuto → Come
fare…** venti procedure passo per passo, ciascuna con un'immagine numerata, e
**Mostrami sullo schermo** apre la pagina giusta e indica dove cliccare, un fumetto per
volta. La guida si stampa o si salva in PDF.

**Novità della 1.4.3.** All'avvio si apre **Oggi**: chi aspettare adesso, interventi,
cose da fare, appunti, telefonate, cassa. Per la **sala operatoria**: la **checklist
pre-operatoria** di ogni intervento (con il contatore nella griglia e l'avviso il giorno
prima), la **lista operatoria** da stampare, la **degenza** (DH, una notte, ricovero) e i
**posti letto** con l'avviso quando non bastano, i **giorni di sala dei chirurghi** (chi
opera oggi e chi è ancora libero). Da Statistiche, il **riepilogo del mese per medico** da
stampare, scaricare in Excel o mandare per email.

**Novità della 1.4.2.** Il **tema scuro** per lo schermo (chiaro, scuro o come Windows) e
il **foglio del giorno** su misura: quali colonne stampare, A4 orizzontale o verticale,
una tabella per stanza o tutto in ordine di ora. Tutti e due da Impostazioni.

**Novità della 1.4.1.** Gli **appunti da confermare**: le prenotazioni che non si possono
ancora mettere in agenda (stanza da decidere, sala già occupata, paziente da richiamare)
hanno un posto loro, compaiono in cima alla giornata e con *Prenota* diventano
appuntamenti; le importazioni ci mettono le righe in conflitto o incomplete invece di
lasciarle fuori. L'importazione riconosce anche le agende vere dell'accettazione che non
seguono i modelli (vedi *Importare da Excel*).

**Novità della 1.4.** Importazione da Excel e CSV della rubrica e delle agende;
chiusura della giornata; lista d'attesa con chi chiamare quando si libera un posto;
spostare un appuntamento o tutti quelli di un medico; appuntamenti in serie; cassa con
listino, pagamenti e chiusura di cassa; agenda del giorno per ogni medico; moduli da
stampare con le date già calcolate; documenti allegati alla scheda; da dove arrivano i
pazienti; note del giorno; cose da fare con notifiche a scomparsa; ricerca rapida e
tasti rapidi.

**Novità della 1.3.** Schede paziente con cellulare, email, codice fiscale e storico;
stato degli appuntamenti (arrivato, disdetto, non presentato); vista settimanale e
mensile; assenze, ferie, chiusure, festivi e turni di un giorno solo; pagina delle
conferme con WhatsApp ed email già scritti; stampa A4 del giorno; prima disponibilità
di un medico; statistiche di saturazione; orari e fasce per struttura; backup
automatico con ripristino dal programma.

## Installare

Doppio clic su `GestionaleAgende-animata-setup.exe`, poi **Avanti** e **Fine**. Non servono
Python né diritti di amministratore. L'installatore è lo stesso per tutte le sedi.

L'installatore mette il programma nel profilo di chi lo lancia
(`%LOCALAPPDATA%\Programs\Gestionale Agende`), crea l'icona *Agende* sul desktop e la
voce nel menu Start, e registra l'avvio automatico all'accesso a Windows. All'accesso
il gestionale parte in silenzio, senza aprire il browser: la pagina la apre l'icona
*Agende*. Cliccarla con il programma già attivo apre solo il browser.

Va lanciato **dall'utente che userà il programma**, non da un amministratore: con i
diritti di amministratore collegamenti e avvio automatico finirebbero nel profilo di chi
ha digitato la password.

Il file non è firmato digitalmente, quindi al primo avvio Windows può mostrare *"Windows
ha protetto il PC"*: si sceglie **Ulteriori informazioni** e poi **Esegui comunque**.

**Aggiornare a una versione nuova.** Non serve disinstallare la vecchia: si avvia il
Setup nuovo (`GestionaleAgende-animata-setup.exe`) e basta. Se trova il gestionale già installato lo dice nella prima
pagina (*"È installata la versione 1.5 animata: verrà aggiornata alla 1.6 animata"*), lo chiude se è aperto, sostituisce il programma e alla fine lo riapre.
Appuntamenti, pazienti, documenti e impostazioni stanno in `%LOCALAPPDATA%\GestionaleAgende`,
fuori dalla cartella del programma: l'aggiornamento non li tocca. Se la versione nuova
cambia il database, al primo avvio ne fa prima una copia
(`backup\agende-…-prima-della-versione-7.db` accanto ai dati) e poi aggiunge solo le
colonne e le tabelle nuove. Il Setup di una versione più vecchia di quella installata
avvisa prima di tornare indietro. Dalla 1.6 la strada più corta è dentro il programma:
**Aggiorna adesso** (sotto).

**Tornare alla versione di prima.** Se una versione nuova non va bene si rimette quella di prima, e i dati restano
tutti, anche quelli scritti con la nuova. Due passi, in quest'ordine:

1. nella pagina di GitHub della versione di prima: *Edit*, *Set as the latest release*, *Update release* (senza questo
   passo il programma rimesso indietro proporrebbe di nuovo l'aggiornamento);
2. sul PC della clinica si scarica da lì il suo Setup e si avvia: avvisa che è più vecchio di quello installato, si va
   avanti, e alla fine il gestionale si riapre con l'aspetto e le funzioni di prima.

**Prima di aggiornare**, sul PC della clinica, si mette da parte il Setup della versione in uso (dalla sua pagina di
GitHub) in una cartella a sé, per esempio *Per tornare indietro* sul Desktop, o su una chiavetta: così si torna indietro
anche senza internet. Non nella cartella `aggiornamenti` dei dati, che il programma svuota da solo. Dopo essere tornati
indietro si guarda che gli appuntamenti ci siano e che l'avviso di aggiornamento non ricompaia.

Funziona finché la versione nuova non cambia la struttura dei dati. Per la 1.13, la grafica nuova, è una regola: la
controlla `prove_16.py`. Per questo le versioni pubblicate non si cancellano.

Anche la **disinstallazione** lascia i dati al loro posto, e lo dice; reinstallando, il
Setup avvisa che ha trovato appuntamenti salvati e il programma li ritrova tutti. La
cartella dei dati va cancellata a mano, e solo dopo averne messo via una copia.

## Aggiornamenti dal programma

**Per la segreteria.** Quando esce una versione nuova compare la notifica *Aggiornamento
disponibile*. La pagina *Configura → Aggiornamenti* dice quale versione è installata,
quale è pronta e cosa porta di nuovo; **Aggiorna adesso** fa il resto:

1. copia di sicurezza del database, fra i backup come *prima di aggiornare*;
2. se in quel momento sta partendo un'email, la lascia finire;
3. avvia il Setup senza domande: per qualche secondo si vede la sua barra di avanzamento.
   Il Setup chiude il gestionale, lo sostituisce e lo riapre;
4. la pagina rimasta aperta nel browser aspetta che il programma torni e mostra le
   novità, con i loro video.

Circa un minuto, senza disinstallare e senza toccare appuntamenti, pazienti, documenti e
impostazioni. Se qualcosa va storto il programma resta alla versione di prima, con tutti i
dati, e al riavvio lo dice (notifica *Aggiornamento non riuscito*, con il registro del
Setup per l'assistenza). Il Setup si può sempre avviare anche a mano.

**I certificati dei siti (1.12).** Il controllo degli aggiornamenti e l'invio delle email si fidano
dei certificati che conosce Windows, più l'elenco delle autorità riconosciute da Mozilla portato
dentro il programma (il pacchetto `certifi`, `comune.contesto_tls`) e, se c'è, del file
`certificati.pem` accanto al database (per una rete con un proxy o un antivirus che riscrive i
certificati: ci si mette il suo). Perché: Windows parte con pochi certificati e aggiunge una
radice nuova al suo elenco solo la prima volta che la incontra con Edge o con un suo programma; il
gestionale usa l'elenco così com'è, e quando GitHub è passato a radici nuove (2025) la 1.9 sul PC
della clinica diceva *il certificato del sito degli aggiornamenti non è valido* mentre il browser
apriva il sito senza problemi. Dalla 1.12 non dipende più da cosa ha già visto Windows; se un
controllo non riesce lo stesso, la pagina dice il motivo in parole semplici (autorità sconosciuta,
scaduto o data del PC sbagliata, un altro sito in mezzo) e il collegamento alla pagina delle
versioni per scaricare il Setup dal browser. Per la versione installata che ha ancora il difetto:
aprire una volta `https://github.com` con Edge (Windows scarica la radice) e poi *Controlla
adesso*, oppure il Setup nuovo a mano.

**Da dove arrivano.** Dalle versioni pubblicate su GitHub, nel progetto
`https://github.com/number959/gestionale-agende-versioni`: è l'indirizzo predefinito, già
scritto nel programma, e alla clinica non c'è niente da impostare. Il programma prende
sempre la versione segnata come ultima («latest») su GitHub (`…/releases/latest/download/`), non
semplicemente l'ultima pubblicata. In *Configura →
Aggiornamenti → Da dove arrivano* se ne può scrivere un altro:

- l'indirizzo di un altro progetto su GitHub, `https://github.com/<utente>/<progetto>`;
- un altro indirizzo https, o una cartella condivisa (`\\server\aggiornamenti`, la
  cartella di Google Drive sincronizzata sul PC).

Lì il programma cerca `aggiornamento.json` (nella versione animata
`aggiornamento-animata.json`), il file delle versioni che `CREA_SETUP.bat` scrive accanto
al Setup. Lasciato vuoto, gli aggiornamenti automatici sono spenti; *Rimetti l'indirizzo
predefinito* torna a quello di GitHub. Un indirizzo `http://` non si accetta: lungo la
strada qualcuno potrebbe cambiare il file. Finché nel progetto non c'è una versione
pubblicata la pagina lo dice: *"lì non è stata ancora pubblicata nessuna versione"*.

**Quando.** Due minuti dopo l'avvio, poi ogni sei ore, oppure con *Controlla adesso*. Se
c'è una versione più nuova il Setup si scarica in sottofondo, in
`%LOCALAPPDATA%\GestionaleAgende\aggiornamenti`, e si controlla prima di proporlo:
dimensione e impronta SHA-256 uguali a quelle del file delle versioni, intestazione di un
programma Windows. Un file diverso, troncato o non scaricabile non viene mai installato: la
pagina dice perché e il programma riprova al giro dopo. I rimandi del sito (GitHub manda i
file a un altro indirizzo) si seguono solo se restano https. I Setup già installati si
cancellano da soli al riavvio.

**Come funziona dentro.** Il Setup parte con `cmd /c start` e i parametri
`/SILENT /NOCANCEL /SUPPRESSMSGBOXES /NORESTART /LOG=…`: con `start` non è un processo
figlio del gestionale, così il `taskkill /T` con cui il Setup chiude il gestionale non
chiude anche lui. Alla fine il Setup riapre il programma con `--avvio-automatico` (la voce
`[Run]` con `Check: WizardSilent` in `installer.iss`), senza aprire un'altra pagina del
browser: quella rimasta aperta se ne accorge perché a ogni avvio cambia il valore
`avviato` di `/aggiornamenti/stato.json`. Un file `in-corso.json` nella cartella degli
aggiornamenti dice al primo avvio da quale versione si veniva e a quale si andava: così il
programma sa se l'aggiornamento è riuscito. La versione normale e l'animata leggono
ciascuna il suo file delle versioni e installano il loro Setup. Tutto è in
`aggiornamenti.py`.

## Pubblicare un aggiornamento

Per chi sviluppa. Le versioni si pubblicano nel progetto pubblico
`number959/gestionale-agende-versioni`, che contiene solo quelle ("Releases"): il programma
le scarica senza password, e il codice può stare altrove. Il suo indirizzo è
`INDIRIZZO_PREDEFINITO`, in `aggiornamenti.py`: se un giorno cambia, si cambia lì e vale
dalla versione costruita dopo (i PC su cui nessuno ha scritto un altro indirizzo seguono da
soli quello nuovo). GitHub non accetta versioni in un progetto vuoto: la prima volta serve
almeno un file, per esempio un `README.md` (nella pagina del progetto vuoto, *creating a
new file*).

A ogni versione:

1. il numero nuovo in `comune.py` (`VERSIONE`) e in `installer.iss` (`#define Versione`),
   in tutte e due le cartelle; in `novita.py` una voce per ogni novità, in parole semplici,
   con la guida che la spiega;
2. le prove; immagini e video delle guide se le pagine sono cambiate (*Aiuto e guida*);
3. in ciascuna cartella `CREA_EXE.bat` e `CREA_SETUP.bat`: in `Output` ci sono il Setup e
   il file delle versioni (`GestionaleAgende-setup.exe` e `aggiornamento.json`;
   nell'animata `GestionaleAgende-animata-setup.exe` e `aggiornamento-animata.json`);
4. la versione su GitHub con i quattro file, **senza segnarla come ultima** (dal 21/11/2026):
   con l'automazione «Pubblica una versione» (`.github/workflows/pubblica.yml`), che ha la
   casella «ultima» spenta per difetto; oppure dalla pagina del progetto, *Releases → Create
   a new release* (tag `v1.10`, titolo *Gestionale Agende 1.10*, i quattro file trascinati
   nel riquadro dei file, la casella della pre-release, *Set as a pre-release*, accesa, *Publish
   release*: togliere solo la spunta di *Set as the latest release* non basta, perché senza
   spunta GitHub sceglie l'ultima da solo guardando il numero di versione, e la nuova, che ha il
   numero più alto, lo diventerebbe subito; una pre-release invece non è mai l'ultima); oppure
   con la riga di comando `gh`:

   ```
   gh release create v1.10 --repo number959/gestionale-agende-versioni --latest=false ^
     --title "Gestionale Agende 1.10" --notes "Le fasce di ogni ambulatorio" ^
     gestionale\Output\GestionaleAgende-setup.exe gestionale\Output\aggiornamento.json ^
     gestionale-animata\Output\GestionaleAgende-animata-setup.exe gestionale-animata\Output\aggiornamento-animata.json
   ```

5. subito dopo, il controllo: nel browser
   `https://github.com/number959/gestionale-agende-versioni/releases/latest/download/aggiornamento.json`
   deve dire ancora la versione di prima (la clinica non scarica niente di nuovo), e
   `…/releases/download/v1.10/aggiornamento.json` la versione nuova (`pubblica.yml` li
   controlla da solo). Se `latest` dice già la versione nuova, subito si rimette ultima la
   versione di prima dalla sua pagina (*Edit*, *Set as the latest release*, *Update release*) e
   si rifà il controllo; se intanto il programma della clinica può averla già trovata (due minuti
   dopo l'accensione, poi ogni sei ore, o con *Controlla adesso*), la propone ancora fino al
   controllo dopo: in clinica si preme *Controlla adesso* in *Configura → Aggiornamenti*;
6. nel momento scelto da Giovanni, a fine giornata e con lui raggiungibile, la versione si
   segna ultima dalla sua pagina su GitHub (*Edit*, *Set as a pre-release* spento se era
   acceso, *Set as the latest release* acceso, *Update release*); da lì l'indirizzo di
   `latest` deve dire la versione nuova.

Il programma della clinica scarica solo la versione segnata ultima: entro sei ore da quel
momento la trova da solo; con *Controlla adesso*, subito. Il file delle versioni va
pubblicato insieme al suo Setup: se il Setup non corrisponde all'impronta scritta nel file,
il programma non lo installa.

## Primo avvio

Al primo avvio vengono create una struttura chiamata *La mia struttura*, sei stanze e
sei prestazioni. Medici e turni no: si inseriscono da **Anagrafiche** (stanze, medici e turni), e
finché mancano la griglia e il modulo di prenotazione lo dicono e rimandano lì.

L'ordine è: nome e logo della struttura, medici, poi turni. La guida in cima a
**Anagrafiche** segue questi passi e barra quelli fatti. Sono i turni a far
comparire libere le fasce nella griglia; si ripetono ogni settimana nel giorno scelto,
oppure valgono per una data sola (*Ripetizione: un giorno solo*), come il giorno non
fisso del dott. Galasso o una sostituzione. Aprendo una fascia libera, il modulo di
prenotazione propone il medico di turno in quella stanza a quell'ora.

Regole controllate dal programma:

- una stanza ha un medico alla volta: due turni sovrapposti nella stessa stanza sono
  rifiutati, lo stesso medico su due stanze insieme è ammesso (visite su due ambulatori);
- non si elimina un medico, una stanza o una prestazione che ha appuntamenti o turni: si
  disattiva, e resta visibile negli appuntamenti già presi;
- non si disattiva una stanza con prenotazioni da oggi in poi, perché sparirebbero dalla
  griglia.

## Fasce dei turni

Fino alla 1.9.1 le fasce erano una misura sola per tutta la struttura (*Configura →
Anagrafiche*, la struttura, *Fasce*: 10, 15, 20, 30 o 60 minuti). Dalla 1.10 ogni turno può
averne di sue: nel modulo del turno, **Durata delle fasce** (10, 15, 20, 30, 40, 45 o 60
minuti; *Come la struttura* lascia quelle di tutta la clinica). Le fasce di un turno
cominciano dall'ora di inizio del turno: un turno dalle 9 alle 12 con fasce da 20 ha le fasce
delle 9:00, 9:20, 9:40… fino a quella delle 11:40. È la "programmazione" dell'ambulatorio.

- **Fasce intere.** Un appuntamento occupa tutte le fasce che tocca, dall'inizio della prima
  alla fine dell'ultima: una visita da 30 minuti alle 9:00 con fasce da 20 occupa 9:00-9:40, un
  esame da 10 minuti alle 10:20 occupa 10:20-10:40. Nella stessa stanza un altro appuntamento
  non entra in una fascia occupata, anche se gli orari veri non si toccano: il programma lo
  dice («la fascia delle 09:20 è già occupata dall'appuntamento delle 09:00-09:30…») e non
  salva. Il medico invece conta con i suoi orari veri, come prima.
- **Griglia.** In testa alla colonna, *fasce da 15'*. Le righe diventano più fitte (la misura
  comune alle fasce della struttura e a quelle dei turni: con fasce da 30 e da 15, righe da 15
  minuti; con 30 e 20, righe da 10) e sono alte in proporzione al tempo, con l'ora scritta
  sulle fasce della struttura. Ogni fascia libera di un turno con fasce sue dice la sua ora
  («09:40»; *libero* compare passando con il mouse) e un clic apre il modulo a quell'ora, con
  il medico di turno. Le colonne senza fasce proprie restano a fasce della struttura. In una
  fascia corta medico e paziente stanno su una riga sola. Lo stesso nell'agenda della
  settimana del medico (che in testa al giorno dice anche le fasce del turno); nell'Excel del
  giorno le righe sono quelle fitte, con le celle unite.
- **Prima disponibilità e Sposta** propongono gli inizi delle fasce libere. Nei turni senza
  fasce proprie, come prima: il passo della struttura dall'inizio del turno.
- **Orario a mano.** Un'ora che non è l'inizio di una fascia si può scrivere (un paziente in
  ritardo, un esame infilato): si salva, con l'avviso «alle 09:30 non ne comincia una,
  l'appuntamento occupa la fascia intera (09:20-10:00)».
- **Appuntamenti già presi.** Cambiando le fasce di un turno, gli appuntamenti già prenotati
  restano dove sono, nella fascia in cui cominciano. Se qualcuno comincia a metà di una fascia
  o ne divide una con un altro, salvando il turno il programma lo dice («Ci sono 2
  appuntamenti già prenotati in questo turno che non stanno nelle fasce da 20 minuti…», con
  il primo), da controllare nella griglia. Si possono sempre modificare (nota, paziente,
  medico): contano solo le fasce nuove che un appuntamento prenderebbe, non quelle che
  divideva già. Rimettere attivo un disdetto, invece, controlla tutto. L'importazione da
  Excel guarda solo gli orari veri: le prenotazioni già decise nei fogli entrano come sono,
  come quelle prese prima delle fasce.
- Senza turni con fasce proprie tutto è come nella 1.9.1, griglia compresa: le prove lo
  confrontano con le funzioni della 1.9.1 su centinaia di giorni inventati.

Dentro: la colonna `turni.passo` (schema 11; vuota = come la struttura) e
`Turno.passo_proprio`; in `servizi.py` `base_righe` (le righe della tabella), `pezzi_colonna`
(la colonna divisa nelle sue fasce), `celle_colonna` (le celle della griglia e dell'agenda del
medico), `blocco` (le fasce intere di un appuntamento) e `turno_con_fasce`, usate da
`griglia`, `settimana_medico`, `conflitti`, `fuori_turno` e `disponibilita`; nei modelli
`griglia.html` e `settimana.html` la tabella a righe fitte (`tbody.fasce-miste`).

## Nome, logo e colori

Da **Anagrafiche**, tabella *Strutture*, voce **Nome, logo e colori**.

- **Logo**: PNG o JPG (anche GIF, WEBP, BMP), al massimo 3 MB. I margini vuoti vengono
  tolti e lo sfondo bianco attorno al disegno diventa trasparente, così sulle pagine
  grigie non resta un riquadro; il bianco dentro il disegno resta. Senza logo, al suo
  posto compare il nome della struttura. L'SVG non è ammesso: può contenere codice.
- **Colore dell'interfaccia**: caricando un logo, se il colore non è stato toccato, si
  propone quello del logo. Un colore troppo chiaro per il testo bianco di intestazioni e
  pulsanti viene scurito quanto basta (contrasto 4,5:1, il minimo WCAG per il testo) e
  il programma lo dice.
- **Società**: la ragione sociale, in fondo a ogni foglio esportato in Excel. Il foglio
  porta anche logo e nome della struttura nel titolo.

Il logo non viene salvato così com'è: il programma lo decodifica, lo rifila, lo riduce
a 160 pixel di altezza e lo salva come PNG nuovo dentro il database. Nel database non
finisce mai il file originale, con i suoi metadati, e il backup resta un file solo.

**Più strutture.** *Aggiungi struttura* ne crea un'altra, con logo e colore suoi. Le
stanze si assegnano alla struttura dal loro modulo; una struttura appena creata non ne
ha, e la sua griglia lo dice con il collegamento per aggiungerle. Il menu in alto nella
griglia passa da una struttura all'altra, e ogni pagina prende logo e colore di quella
che si sta guardando. Nel modulo di prenotazione le stanze sono raggruppate per
struttura, con quelle della struttura da cui si arriva per prime; dopo il salvataggio
si torna alla giornata della struttura in cui l'appuntamento sta. Non si elimina una
struttura che ha stanze, né l'unica rimasta.

**Recapiti e orari.** Nello stesso modulo: indirizzo, telefono ed email della
struttura (finiscono nei messaggi ai pazienti e sulla stampa), ora di apertura e
chiusura, durata delle fasce (10, 15, 20, 30 o 60 minuti), giorni di apertura, patrono
(gg/mm) e la scelta *Chiusa nei festivi*. Il predefinito è 08:00–20:00 a mezz'ora, dal
lunedì al sabato, come la 1.2.

**Aggiornamento dalla 1.1.** Al primo avvio il database riceve da solo le colonne
nuove, senza toccare i dati, e le strutture con *Posillipo* nel nome ricevono il logo
della clinica che la 1.1 aveva incorporato. Succede una volta sola: un logo tolto a mano
non torna al riavvio.

**Il logo nuovo (1.5).** Aggiornando alla 1.5, le strutture che mostrano ancora il logo
precedente della clinica (*Casa di Cura Clinica Posillipo · Gruppo NefroCenter*) ricevono
quello nuovo, *Clinica Posillipo · Longevity Institute*: a video, nelle stampe, nei fogli
Excel e nella firma delle email. Il programma riconosce il logo vecchio dal disegno, non
dal nome della struttura; un logo diverso caricato a mano resta com'è, una struttura senza
logo resta senza. Anche questo succede una volta sola.

## Pazienti

Menu **Pazienti**. La ricerca accetta cognome, nome, telefono (con o senza +39, spazi,
punti) o codice fiscale, e non bada ad accenti e maiuscole: *de rosa* trova *DE ROSA* e
*De Rosà*. La scheda ha due telefoni, email, sesso, data (con l'età) e luogo di nascita,
codice fiscale, indirizzo, note, il consenso ai promemoria e il canale preferito (WhatsApp, SMS o email),
più lo storico degli appuntamenti con i conteggi di presenze, disdette e mancate presenze.

- **Nel modulo di prenotazione**, in *Cerca in anagrafica*, si scrivono le prime
  lettere del cognome o il telefono e compaiono le schede che corrispondono (si sceglie
  con le frecce e Invio, o con il mouse): i campi si riempiono e l'appuntamento resta
  legato a quella scheda. Un paziente nuovo non va cercato: basta scrivere cognome e
  telefono e la scheda si crea da sola. Cambiando il cognome dopo la scelta il legame si
  scioglie, e il programma cerca o crea la scheda giusta.
- **Nascita, codice fiscale, indirizzo** anche nel modulo di prenotazione: finiscono
  nella scheda (un campo lasciato vuoto non cancella quello che la scheda ha già). Il
  codice fiscale si controlla e si calcola come nella scheda (vedi *Codice fiscale*). Un
  paziente con lo stesso cognome e codice fiscale è
  riconosciuto anche se chiama da un altro numero (che va nel secondo telefono); con lo
  stesso telefono ma un altro codice fiscale, per esempio un figlio, si crea una scheda
  nuova.
- **Controlli**: il codice fiscale (vedi *Codice fiscale*), l'email nella forma, il
  telefono nel numero di cifre (almeno 6). Un valore sbagliato rimanda la scheda con il
  messaggio e i dati già scritti.
- **Doppioni**: creando una scheda con lo stesso cognome e nome, lo stesso telefono, la
  stessa email o lo stesso codice fiscale di un'altra, il programma mostra le schede simili e chiede conferma.
  **Unisci** sposta tutti gli appuntamenti su una scheda sola, completa i campi vuoti con
  quelli dell'altra, accoda le note ed elimina il doppione.
- **Avvisi in prenotazione**: se il paziente ha già un appuntamento quel giorno, o due o
  più mancate presenze nell'ultimo anno, lo dice al salvataggio.
- **Come ci ha conosciuto** e **Inviato da** (il medico o la persona che lo manda): si
  scelgono nella scheda o, per un paziente nuovo, già nel modulo di prenotazione. Le
  statistiche contano i pazienti nuovi per provenienza e chi li manda.
- **Documenti**: in fondo alla scheda si allegano impegnative, referti, consensi
  firmati, in PDF, JPG o PNG fino a 10 MB. Il tipo si riconosce dal contenuto, non dal
  nome: un eseguibile rinominato ".pdf" viene rifiutato. I file stanno nel database,
  quindi finiscono nei backup (che crescono di conseguenza).
- Unendo due schede, appuntamenti, documenti, cose da fare, lista d'attesa e messaggi
  mandati passano alla scheda che resta.
- Una scheda si elimina solo se non ha appuntamenti né documenti.

## Codice fiscale

**Per la segreteria.** Nella scheda del paziente e nel modulo di prenotazione ci sono
*Sesso*, *Data di nascita*, *Luogo di nascita* e *Codice fiscale*.

- Il codice si scrive com'è sulla tessera sanitaria, anche minuscolo o con gli spazi.
  Mentre lo si scrive, sotto il campo compare *Codice fiscale corretto* oppure cosa non
  va: quanti caratteri mancano, quale posto ha una lettera al posto di una cifra, una
  data che non esiste (il 30 febbraio), o che il carattere di controllo, l'ultimo, non
  torna (con la lettera che ci andrebbe: di solito vuol dire un errore di battitura in un
  altro punto). Un codice sbagliato non si salva: il modulo torna con il messaggio e
  tutti i dati scritti.
- Da un codice giusto si riempiono da soli data, sesso e luogo di nascita lasciati vuoti
  (o riempiti prima dal codice: cambiando codice si aggiornano). Quelli scritti a mano
  restano; se non tornano con il codice, sotto il campo e al salvataggio compare un
  avviso (le lettere del cognome o del nome, la data, il sesso, il luogo), perché uno dei
  due è sbagliato. Fa fede la tessera sanitaria.
- **Senza codice**: con cognome, nome, sesso, data e luogo di nascita il codice si
  calcola da solo, e lo dice (*Calcolato dai dati: controllarlo sulla tessera
  sanitaria*): in rari casi, l'omocodia, l'Agenzia delle Entrate assegna un codice
  diverso. Un codice calcolato non prende mai il posto di quello già nella scheda.
- **Il luogo di nascita** si sceglie dall'elenco che compare scrivendo le prime lettere
  (*s giorgio cre* trova *San Giorgio a Cremano (NA)*): tutti i comuni italiani, anche
  quelli soppressi o rinominati con il periodo in cui sono esistiti (per chi è nato
  allora vale il comune di allora), e gli stati esteri, anche quelli che non esistono
  più (Jugoslavia, URSS). Due comuni con lo stesso nome si distinguono dalla provincia;
  un nome scritto per intero senza sceglierlo va bene se è uno solo.
- **Controllo dei codici fiscali** (pulsante nella pagina *Pazienti*): i codici già
  salvati che non sono validi, con il motivo; quelli validi che non corrispondono ai dati
  della scheda; lo stesso codice su più schede (di solito un doppione, con *Unisci*); le
  schede con tutti i dati ma senza codice (*Calcola e salva*, dopo una copia di
  sicurezza); e chi è senza codice e senza i dati per calcolarlo, a partire da chi ha un
  appuntamento in programma, così i dati si chiedono quando viene.
- Aggiornando alla 1.7, dai codici validi già in archivio si ricavano sesso, luogo e data
  di nascita dove mancano (una data già scritta non si tocca), dopo la solita copia di
  sicurezza del database.
- Nei moduli da stampare e nelle email ci sono anche `{luogo_nascita}` e `{sesso}`.

**Come funziona dentro.** Tutto il codice fiscale è in `codice_fiscale.py`, senza Flask e
senza database: controllo (forma, data esistente in uno dei due secoli possibili,
carattere di controllo, con il motivo), lettura (anche dei codici omocodici: le cifre
diventate lettere tornano cifre), calcolo, confronto con i dati, ricerca dei luoghi. La
scheda, la prenotazione, l'importazione, l'unione delle schede e l'aggiornamento dello
schema (versione 8) usano le stesse funzioni; la pagina chiede il controllo al programma
mentre si scrive (`/pazienti/codice-fiscale`, `/pazienti/luoghi`), così il controllo è uno
solo. I luoghi stanno in `dati/luoghi_nascita.json` (circa 15 mila righe: comuni con il
periodo in cui sono esistiti, stati esteri), scritto da
`strumenti/genera_luoghi_nascita.py` dai dati ISTAT e ANPR raccolti nel pacchetto
python-codicefiscale (licenza MIT, Fabio Caccamo); il programma non usa il pacchetto e
funziona senza internet. Per aggiornare l'elenco quando nascono comuni nuovi:
`pip install -U python-codicefiscale`, poi `python strumenti/genera_luoghi_nascita.py` e
le prove. Il calcolo e la lettura sono confrontati in `prove_17.py` con il pacchetto, su
migliaia di casi generati.

## Stato degli appuntamenti

Ogni appuntamento è *Prenotato*, *Confermato*, *Arrivato*, *Non presentato* o
*Disdetto*. I pulsanti sono nell'elenco del giorno e nel modulo; nella griglia un segno
distingue confermati e arrivati. *Arrivato* registra l'ora d'arrivo e l'elenco mostra
l'attesa. Disdetti e non presentati liberano la fascia: escono dalla griglia e restano
in una striscia sotto, da cui si possono riattivare se la fascia è ancora libera. Ogni
cambio di stato finisce nel registro delle modifiche dell'appuntamento.

Nel modulo ci sono anche **Tipo** (prima visita, controllo, prestazione, urgenza),
**Convenzione / assicurazione**, **Importo** (formato italiano, *80* o *1.250,50*) e i
**campi in più della prestazione**: in *Prestazioni* si scrivono separati da virgola,
per esempio `Sedazione?, Anestesista, Preparazione consegnata?`; quelli con il punto
interrogativo diventano un sì/no. Il testo *Preparazione* della prestazione finisce nel
promemoria al paziente.

## Viste e stampe

- **Elenco** (del giorno): gli appuntamenti in ordine d'ora, con telefono, stato e
  pulsanti. È la vista da tenere aperta in accettazione.
- **Settimana**: sette colonne con gli appuntamenti; con *Medico* si vede la settimana di
  un medico solo, fascia per fascia, come le agende Excel per medico (con le fasce dei suoi
  turni e un appuntamento alto quanto le fasce che occupa, come nella griglia).
- **Mese**: per ogni giorno il numero di appuntamenti, i medici, i festivi e la **sala
  operatoria**: quanti interventi e di quali chirurghi (*Sala 3: Borrelli (2), Lippi*) e,
  da oggi in poi, chi opera di solito quel giorno ed è ancora libero (*sala libera*). Con
  il filtro sul medico, solo i suoi. Un clic apre il giorno.
- **Stampa**: il giorno su A4, per ora o per stanza, con recapiti e note, pronto per
  *Ctrl+P*. In testa i recapiti della struttura, email compresa (anche nei moduli e nella
  lista operatoria). Dal modulo, *Promemoria* stampa il foglietto da dare al paziente, con
  indirizzo e preparazione.
- **Disponibilità** (la prima): medico, durata ed eventualmente fascia oraria o stanza;
  dà le prime fasce libere nei prossimi 60 giorni rispettando turni (con le loro fasce, se
  ne hanno di proprie), assenze, chiusure e festivi. Un clic apre il modulo già compilato.
- **Statistiche**: per un periodo, saturazione di ogni stanza (ore prenotate su ore di
  turno), appuntamenti per medico con il tasso di mancate presenze, per prestazione,
  tipo e giorno della settimana, pazienti nuovi. Si scaricano in Excel. L'export del
  giorno ora ha anche un secondo foglio *Elenco* con tutti i campi.


**Il foglio del giorno dalla 1.12.** La pagina di stampa è una tabella con testata (`thead`) e piede
(`tfoot`): il browser li ripete su ogni foglio stampato, e nel margine in basso a destra c'è
«Pagina X di Y» (`@page` con `counter(pages)`, Chrome ed Edge recenti). Ogni stanza dice quanti
appuntamenti ha, chi è di turno e chi è assente; le stanze con un medico di turno ma senza
appuntamenti compaiono lo stesso (non le sale operatorie); le colonne in più (sedazione, anestesista…)
compaiono solo nella tabella della stanza che le usa; sotto ogni tabella il totale degli importi
degli appuntamenti attivi, nel piede quello del giorno; con *anche disdetti e non presentati* la
colonna Stato (con l'ora di arrivo), i disdetti barrati in grigio, i non presentati in marrone e
una legenda. Due colonne in più a scelta: la data di nascita e una casella da spuntare a penna
(arrivato, pagato). In *Impostazioni → Foglio del giorno* si salva anche «anche disdetti e non
presentati» (`tutti`); nell'indirizzo `tutti=0` o `tutti=1` vince per quella stampa. Il pulsante
*Stampa* dell'elenco del giorno segue le preferenze salvate; l'elenco stampato con Ctrl+P perde
pulsanti e collegamenti rapidi, ripete le intestazioni e stampa la nota del giorno.


**Gli Excel dalla 1.12: un aspetto solo.** Tutti i file Excel (planning e elenco del giorno,
statistiche, incassi, riepilogo medici, turni del personale, registro di Dove si fa, matrice e
programmazione degli ambulatori) passano dagli aiuti di `comune.py`: `apri_foglio_excel` (titolo con
la struttura, sottotitolo con il periodo, «Esportato il … dal Gestionale Agende»), `tabella_excel`
(intestazione bianca su blu, bordi, formati di ore, euro e date, righe dei totali, filtri, riquadri
bloccati), `imposta_stampa_excel` (A4 adattato in larghezza, intestazioni ripetute su ogni pagina,
intestazione e piè di pagina con struttura, periodo e «Pagina X di Y»). Il planning del giorno mostra
anche i turni dei medici nell'intestazione di ogni stanza, le fasce libere nel turno in azzurro e
quelle fuori turno in grigio, con la legenda; l'elenco ha i disdetti barrati e la riga dei totali
dei soli attivi. La prova `prove_112_excel.py` riapre ogni file e controlla formato, intestazioni,
piè di pagina e totali.

## Ambulatori

Dalla 1.12. Menu *Ambulatori*: chi sta in quale stanza, calcolato dai turni dei medici (quelli
di *Configura → Anagrafiche*), in due pagine nate da fogli che in due strutture del gruppo si
compilavano a mano. Tutto in `ambulatori.py`; le sale operatorie si programmano in *Sala* e restano
fuori dai conti degli ambulatori, ma dalla 1.12.3 la settimana e il mese le mostrano in una parte loro
(vedi *La sala operatoria nella settimana e nel mese*).

- **Pianificazione della settimana** (`/ambulatori/settimana/<data>`): una riga per stanza attiva,
  una colonna per la mattina (dall'apertura alle 14) e una per il pomeriggio (dalle 14 alla
  chiusura) di ogni giorno di apertura. In ogni cella chi occupa la stanza con l'orario; una cella
  senza nessuno è **DISPONIBILE**, in verde; se dentro una mezza giornata occupata avanza almeno
  un'ora, la cella dice *libero* e da che ora a che ora. Un medico assente lascia la stanza libera
  solo in quella settimana (e lo si legge: *assente: ferie*); un giorno di chiusura, o un festivo
  in cui la struttura chiude, è grigio. È anche la pianificazione: il **+** in alto a destra di
  una cella (solo da oggi in poi) apre un modulo con il medico, le ore (proposte quelle libere) e
  la ripetizione, *ogni settimana da questa in poi* (un turno valido da quel giorno) oppure *quel
  giorno solo* (un turno di un giorno); le regole sono quelle della scheda del turno
  (`anagrafiche.stanza_gia_assegnata`: una stanza ospita un medico alla volta, con le eccezioni
  delle sostituzioni). Il nome apre la scheda del turno, che poi torna qui (`torna`); la **×** lo
  toglie da quella settimana in poi: un turno di un giorno, o che comincia in quella settimana o
  dopo, si elimina; uno che veniva da prima si chiude la domenica precedente (*Fino al*), così le
  settimane già fatte e le statistiche restano com'erano.
- **La matrice in Excel** (*Stampa e scarica → La matrice in Excel*,
  `/ambulatori/settimana/<lunedì>.xlsx`): il foglio *Matrice turni ambulatori e disponibilità
  integrative* chiesto dalla direzione sanitaria, già compilato: nome della struttura, titolo,
  settimana, destinatario e chi lo compila, la tabella stanze × mezze giornate con *DISPONIBILE*
  in verde pieno e le ore libere in verde chiaro, la legenda, la data del calcolo e le righe per
  le firme; una pagina A4 orizzontale. Con `?tipo=1` (*La settimana tipo in Excel*) solo i turni
  che si ripetono, senza assenze, chiusure e turni di un giorno.
- **Programmazione del mese** (`/ambulatori/mese/<aaaa-mm>` e `.xlsx`): il foglio *programmazione
  ambulatori* di un'altra struttura del gruppo, ma calcolato: una riga per turno, raggruppate per
  specialità del medico (dalla sua scheda; senza specialità in fondo), con il giorno della
  settimana, le **date del mese in cui il medico viene davvero** (tolte assenze, chiusure e festivi
  in cui si chiude), l'orario, la stanza e le note che si scrivono da sole: *un giorno solo*,
  *dal 15*, *fino al 20*, *non il 2 e il 9 (assente: ferie)*, *nessuna seduta nel mese*, *fasce
  da 20 minuti*. In fondo alla pagina il calendario del mese; nell'Excel è un secondo foglio.
  Perché così e non ricopiato: il foglio a mano andava riscritto ogni mese e si allontanava
  dall'agenda (le date saltate le scriveva una persona); qui non può dire una cosa diversa.
- **La sala operatoria nella settimana e nel mese** (dalla 1.12.3, richieste di Giovanni del 9 novembre
  2026: «accorpare le esportazioni della sala e quelle degli ambulatori», poi «esportazioni singole
  giornaliere, settimanali e mensili rispettivamente di ambulatori e sale operatorie, e un'esportazione
  unica che accorpi tutto per giorno, settimana e mese»). Le sale operatorie attive
  (`ambulatori.sale_della`) stanno in fondo alla pianificazione della settimana e alla programmazione del
  mese, in una parte loro e solo da guardare (niente + e ×: la sala si programma da *Sala*). Nella
  settimana una riga per sala con, per ogni mattina e pomeriggio, i chirurghi in turno, quanti
  interventi attivi (prenotati, confermati, arrivati: `interventi_attivi`; i disdetti e i non presentati
  no) e, per nome, chi ha interventi senza un turno in quella mezza giornata; «sala libera» solo senza
  turni e senza interventi; un intervento prima dell'apertura sta nella mattina, uno dopo la chiusura nel
  pomeriggio (`intervento_nella_meta`), e allo stesso modo un turno di sala fuori dall'orario della
  struttura si vede con le sue ore vere (in sala la prima mezza giornata comincia a mezzanotte e l'ultima
  finisce a mezzanotte); il testo di una cella è uno solo (`testo_cella_sala`), uguale in pagina e negli
  Excel. Nel mese, dopo le specialità, i turni dei chirurghi con le date e gli interventi
  nelle ore di ciascun turno (ogni intervento conta in un turno solo, il primo per ora di inizio, anche
  con due turni sovrapposti dello stesso chirurgo), una riga per chi ha operato fuori dai suoi turni e la
  frase con gli interventi del mese (`frase_sala_mese`); nel calendario le righe della sala con la colonna
  *Interventi* («fuori turno» per gli interventi fuori dalle ore dei turni) e, nei giorni senza medici
  nelle stanze, prima la riga grigia con il motivo (chiusura, festivo, «solo sala operatoria»). **I conti degli ambulatori non cambiano** (mezze giornate libere e con ore libere restano
  delle stanze); un giorno che c'è solo per la sala (turni o interventi in sala in un giorno in cui la
  struttura non apre) compare nella pagina e nei fogli della sala, con le stanze *chiusa: solo sala
  operatoria* (`GIORNO_SOLO_SALA`), ma non nella matrice per la direzione né nel riepilogo live, che
  restano quelli di prima.
- **Esportazioni in Excel** (dalla 1.12.3; `esportazioni.py`, menu *Ambulatori → Esportazioni in Excel*,
  `/esportazioni?data=` e `/esportazioni/<giorno|settimana|mese>/<ambulatori|sala|tutto>/<data>.xlsx`):
  nove file, una tabella con una riga per il giorno, la settimana e il mese della data scelta e una
  colonna per solo gli ambulatori, solo la sala operatoria o tutto insieme. Giorno: il planning delle
  stanze o delle sale (`servizi.esporta_giorno(..., parte=)`, lo stesso foglio di sempre limitato a
  quelle colonne) con l'elenco degli appuntamenti; tutto: due fogli di planning, *Ambulatori* e *Sala
  operatoria*, più l'elenco di tutto. Settimana: la matrice per la direzione sanitaria (solo ambulatori,
  `foglio_matrice`), oppure il foglio *Sala operatoria* (`foglio_sala_settimana`) e l'elenco degli
  *Interventi* (`foglio_interventi`); tutto: i tre fogli. Mese: la programmazione e il calendario degli
  ambulatori (`fogli_programmazione`), oppure la sala del mese giorno per giorno (`sala_del_mese` e
  `foglio_sala_mese`, fatta con le celle delle matrici delle settimane, così settimana e mese non possono
  dire cose diverse), i *Turni di sala* (`foglio_turni_sala`) e gli *Interventi*; tutto: la
  programmazione, il calendario con la sala e i fogli della sala. In «tutto insieme» ambulatori e sala
  stanno sempre in fogli separati. Gli elenchi degli interventi non hanno i dati dei pazienti (c'è la
  lista operatoria del giorno); il planning del giorno sì, come sempre. Gli Excel classici restano dov'erano
  e uguali: `/esporta/<data>` (il planning di tutte le stanze in un foglio), la matrice
  (`/ambulatori/settimana/<lunedì>.xlsx`) e la programmazione (`/ambulatori/mese/<aaaa-mm>.xlsx`), solo
  ambulatori; le esportazioni di solo ambulatori sono identiche a quelle, cella per cella. Ci si arriva
  anche da «Altre esportazioni» nel giorno, dal menu *Stampa e scarica* della settimana e da *Altre
  esportazioni* nel mese.
- **Pianificazione mensile sale operatorie** (dalla 1.12.8, `report_sale.py`; richiesta di Giovanni del 28/11/2026,
  «inserisci anche questo altro report da poter scaricare»: il suo modello Excel, un foglio per il mese con le fasce di
  ogni giorno, il medico e una colonna per sala). Si scarica per struttura e mese da *Esportazioni in Excel* (la parte
  *Pianificazione delle sale operatorie*, il mese della data scelta) e da *Stampa e scarica* delle pagine della Sala
  (il giorno e i posti letto: `_pianificazione_sale.html`), in tre file sotto
  `/esportazioni/pianificazione-sale/<aaaa-mm>/` (`compilata.xlsx`, `compilata.pdf`, `modello.xlsx`, con `?struttura=`).
  Fatta sul ramo della 1.13 e pubblicata prima nella 1.12.8 (richiesta di Giovanni del 3/12/2026: averla nella versione
  della clinica). Dagli altri PC è di *Statistiche e report*, come le altre esportazioni (censimento e registro in
  `accessi.py`).
  **Dalla 1.12.9 anche del giorno e della settimana** (Giovanni, 5/12/2026: «Il report appena aggiunto deve essere,
  settimanale e giornaliero»): lo stesso report per un giorno o per una settimana dal lunedì alla domenica, con le stesse
  righe. La funzione è una sola, `pianificazione(..., periodo)`, e cambia solo l'intervallo (`intervallo`): le righe di
  un giorno sono le stesse in ogni periodo che lo contiene, e le sale spente entrano se hanno interventi nel periodo. Gli
  indirizzi: `/esportazioni/pianificazione-sale/<giorno|settimana>/<aaaa-mm-gg>/compilata.xlsx` e `compilata.pdf` (la
  settimana è quella che contiene la data; un periodo che non c'è è «non trovato», una data che non si legge è oggi); il
  mese resta com'era. Cambiano solo il titolo (PIANIFICAZIONE GIORNALIERA o SETTIMANALE SALE OPERATORIE), il foglio
  (*Programmazione giornaliera* o *settimanale*), la riga 2 (DATA e GIORNO, o DAL e AL, al posto di MESE e ANNO), la
  testata della stampa, le istruzioni e i nomi dei file (`…-giorno-2026-12-05.xlsx`, `…-settimana-2026-11-30.pdf`, con
  la data del lunedì). La carta: il giorno in A4 orizzontale fino a quattro sale (`SALE_IN_A4`, `in_a3`: con più sale le
  colonne in un A4 sarebbero troppo strette) e altrimenti in A3; la settimana e il mese in A3. Il modello vuoto c'è solo
  per il mese. Nel PDF le colonne DATA, GIORNO e FASCIA ORARIA non vanno mai sotto la larghezza del loro testo
  (`MINIMI_PDF` in `larghezze_pdf`): con otto sale o più in A3 la data usciva dalla sua colonna già nella 1.12.8 (vedi lo
  storico dei difetti); fino a sette sale in A3 e a quattro in A4 le larghezze sono quelle di prima. Il primo giorno
  comincia sempre nella prima pagina, sotto il titolo, anche se lì non ci sta intero (prima andava tutto nella pagina 2 e
  la prima restava vuota: storico dei difetti). Nella pagina
  Esportazioni la parte si chiama *Pianificazione delle sale operatorie*, con le righe Giorno, Settimana e Mese della
  data scelta; in *Stampa e scarica* della Sala le voci sono sette («Pianificazione sale del giorno in Excel» e le altre:
  con «sale» nel nome, perché Ambulatori ha già la linguetta «Pianificazione della settimana»).
  Decisioni prese (Giovanni può cambiarle):
  - **L'Excel compilato** ha l'aspetto del modello: foglio *Programmazione mensile* con il titolo sulla fascia blu, MESE
    e ANNO, la riga che dice com'è fatto, le intestazioni DATA · GIORNO · FASCIA ORARIA · MEDICO e per ogni sala il suo
    nome con «TIPO DI INTERVENTO»; tutti i giorni del mese, domeniche comprese, a blocchi di fasce di un'ora dalle 08:00
    alle 19:00, con il bordo spesso sotto l'ultima fascia del giorno e i giorni a fondo alterno; filtro, riquadri bloccati
    sotto l'intestazione, A3 orizzontale con la riga delle intestazioni ripetuta e «Pagina X di Y» (gli aiuti di
    `comune.py`, poi la carta A3); il foglio *Istruzioni* dice che il file lo fa il programma. Mese e anno nel compilato
    non sono gialli: lì non si cambiano (per un altro mese si scarica di nuovo). Dalla revisione del 28/11, stampato,
    **un giorno non si divide fra due pagine**, come nel PDF (prima il 5, l'8 e il 10 dicembre dell'anteprima finivano a
    metà su due fogli A3): interruzioni di pagina alla fine dei giorni (`scala_e_interruzioni`, con le altezze delle
    righe e l'altezza utile dell'A3, tolta la riga 5 che si ripete) e la scala fissa al posto di «Adatta a 1 pagina di
    larghezza», che Excel usa per gli altri fogli ma con cui ignora le interruzioni: 100% fino a cinque sale, oltre la
    scala che fa stare le colonne (misurate un poco più larghe del vero, perché LibreOffice le fa più larghe di Excel);
    solo un giorno più alto di una pagina continua nella pagina dopo. La riga 3 (com'è fatto il file) è alta quanto il
    suo testo (`altezza_nota`): con una sala sola o nessuna sono tre righe, e con i 26 punti fissi di prima uscivano
    tagliate sopra e sotto. Le righe non vanno oltre i 409 punti, il massimo di Excel.
  - **Cosa c'è in una cella**: le sale sono quelle attive della struttura più quelle spente che nel mese hanno
    interventi (con «(spenta)»). In ogni fascia e sala il tipo di intervento (la prestazione; «tipo non indicato» se
    manca) di ogni intervento attivo che occupa quell'ora anche solo in parte (prenotati, confermati, arrivati: mai
    disdetti e non presentati, come `ambulatori.interventi_attivi`); più interventi nella stessa sala e fascia, i tipi
    separati da « / », nell'ordine in cui cominciano. MEDICO: i chirurghi della fascia, separati da « / », **in ordine
    alfabetico** (senza accenti e maiuscole: «Èsempini» va con le E). Dalla revisione del 28/11: prima erano
    nell'ordine in cui cominciano, e la stessa coppia cambiava ordine da un'ora all'altra («Lippiello / Galasso» alle
    08:00, «Galasso / Lippiello» alle 09:00), così nel filtro della colonna lo stesso gruppo compariva scritto in più
    modi (59 voci per 26 gruppi nel dicembre dell'anteprima); ora ogni gruppo ha una voce sola. *Da far vedere a
    Giovanni*: se preferisce un altro ordine fisso (quello delle sale, o l'ora del primo intervento del giorno) si cambia
    in `report_sale.ordine_dei_nomi` e nell'oracolo di `prove_report_sale.py`. Con più di un chirurgo nella fascia,
    nella cella della sala anche il chirurgo fra parentesi («Colecistectomia (Galasso) / Cataratta (Fintini Ugo)»),
    così si capisce chi opera dove. Mai nomi o dati dei pazienti: c'è la lista operatoria del giorno.
  - **Fasce in più** (la stessa frase del foglio *Istruzioni*, `report_sale.FASCE_IN_PIU`; prima diceva «prima delle
    08:00 o dopo le 20:00», che fa pensare all'inizio): «Un intervento che comincia prima delle 08:00 o finisce dopo le
    20:00 aggiunge a quel giorno le fasce che servono.» Le fasce vanno fino alla sua prima o ultima ora e restano di
    seguito (dalle 06 alle 19, dalle 08 alle 21), così nessun intervento si perde: uno dalle 18:45 alle 20:10 aggiunge
    la fascia delle 20:00, uno che finisce alle 20:00 esatte no. Un
    intervento oltre la mezzanotte occupa le prime fasce del giorno dopo (anche il 1° del mese, se è cominciato il mese
    prima); uno senza durata occupa la fascia in cui comincia. Le fasce sono ore dell'orologio: la notte del cambio
    dell'ora di ottobre la fascia 02:00 vale per tutte e due le ore 02:00-03:00 (una riga sola), a marzo la 02:00 c'è
    anche se quell'ora non esiste.
  - **Il modello vuoto** è quello di Giovanni, da compilare a mano: mese e anno nelle celle gialle (proposti dal mese
    scelto), 31 blocchi di 12 fasce con le sue formule per data e fascia (`EOMONTH`; i giorni che il mese non ha restano
    vuoti), il file che si ricalcola all'apertura; le colonne sono le sale attive della struttura, o le sue quattro
    «SALA OPERATORIA 1-4» se non ce ne sono. Una sola differenza voluta: il giorno della settimana non è
    `TEXT(A6;"dddd")` (il codice «dddd» lo capisce solo un Excel in inglese, in italiano sarebbe «gggg») ma la data con il
    formato `[$-410]dddd`, che scrive «martedì» in ogni Excel e in LibreOffice. La testata di stampa non dice il mese
    («Clinica … · pianificazione sale operatorie», `TESTATA_MODELLO`), nemmeno nelle *Istruzioni*: il modello si usa per
    ogni mese e la testata di Excel non legge le celle gialle (revisione del 28/11: un febbraio 2028 diceva «dicembre
    2026» in cima a ogni pagina). Il modello resta «Adatta a 1 pagina di larghezza», come quello di Giovanni.
  - **Il PDF** è lo stesso report (A3 orizzontale, la riga delle intestazioni ripetuta, un giorno non diviso fra due
    pagine quando ci sta in una, in testa struttura e mese, in fondo la società e «Pagina X di Y»), con **reportlab** (in
    `requirements.txt` e nelle due ricette di PyInstaller; licenza BSD, che chiede l'avviso di copyright accanto al
    programma compilato: è in `static/icone/LICENZE.txt`, con charset-normalizer, MIT, che arriva con reportlab).
    Perché reportlab e non fpdf2: è Python puro dalla 4.0, va senza rete e dentro l'eseguibile, e ha i grafici
    (`reportlab.graphics.charts`: barre, linee, torte, legende) disegnati direttamente nel
    PDF senza matplotlib, quello che servirà a *Statistiche e report* (M5, i PDF con i grafici); fpdf2 i grafici non li
    ha. I caratteri sono quelli delle pagine, Inter e Manrope: reportlab vuole un TrueType per peso, quindi
    `strumenti/genera_caratteri_pdf.py` (con fontTools e brotli, che al programma non servono) li scrive da
    `static/fonts` in `dati/caratteri/` (Inter normale e grassetto, Manrope grassetto, con le licenze OFL), dentro
    l'eseguibile con la cartella `dati`. Se un file mancasse il PDF si fa lo stesso con l'Helvetica del PDF, e il
    registro lo dice.
  - **Revisione del 28/11, il PDF**: un giorno più alto di una pagina A3 (una normale lista di cataratte da 20 minuti in
    quattro sale con il nome lungo della prestazione, otto sale con otto chirurghi, interventi da 10 minuti) fermava
    reportlab (LayoutError: il giorno «mai diviso» non ci stava) e chi scaricava vedeva «Qualcosa non è andato», mentre
    l'Excel si scaricava. Ora ogni giorno si misura (le sue righe con gli stessi caratteri e margini della tabella) e
    resta intero solo se ci sta, tolta la riga delle intestazioni (`giorno_in_una_pagina`); uno più alto si divide fra
    due pagine, con le intestazioni ripetute e la data in ogni riga (niente «segue»: le celle del PDF restano quelle
    dell'Excel). Una riga sola più alta di una pagina (sessanta interventi nella stessa ora e sala) si divide anche lei
    (`splitInRow`). Le lettere che Inter e Manrope non hanno (hanno solo le lettere latine: niente →, ≥, ≤, μ, ₂, ✓, Ω,
    greco, cirillico, emoji) reportlab le lasciava come un buco, senza dirlo («Laser CO -chirurgia 2 cm» per «Laser CO₂
    → μ-chirurgia ≥ 2 cm»): ora passano da `lettere_pdf`, che mette un segno simile che c'è (→ ›, ≥ >=, ≤ <=, μ µ, i
    pedici e gli apici come numeri, le lettere con accenti strani senza accento) o «?», e scrive una volta nel registro
    le lettere perse. Così «Configura → Anagrafiche» della struttura senza sale nel PDF è «Configura › Anagrafiche».
    L'Excel ha sempre il testo intero.
  - Struttura senza sale: l'Excel e il PDF dicono «Nessuna sala operatoria in …» (niente file rotti); un mese scritto
    male nell'indirizzo è il mese di oggi.


**Riepilogo live** (`live.py`, menu *Ambulatori → Riepilogo live*, `/riepilogo-live` e
`/riepilogo-live.json`): la giornata adesso. Dalla 1.12.2 la pagina è rifatta perché si legga a colpo
d'occhio (alla 1.12 era una fila di otto numeri che non tornavano, «in ritardo» contava solo le
ultime tre ore e chi era arrivato stamattina senza essere segnato non stava da nessuna parte).

- **Le esportazioni stampate** (1.12.4, dall'anteprima delle nove esportazioni stampate su A4 e guardate
  pagina per pagina): il planning del giorno con una tabella stretta (le due sale della sala operatoria, una
  stanza sola) va su un A4 verticale, le altre in orizzontale (`servizi._larghezza_pixel` contro
  `PIXEL_A4_VERTICALE`, contando solo la tabella); titolo e legenda vanno a capo e la riga cresce
  (`_righe_testo`; in una cella unita Excel non fa uscire il testo); oltre la tabella il titolo prende colonne
  vuote larghe 9 per stare in due righe. Il foglio della sala ha le righe delle fasce delle sale
  (`griglia(..., solo=di_sala)`; senza `solo` la griglia è quella di sempre), non quelle da 15 minuti di un
  ambulatorio, e le parole della sala (intervento, chirurgo, sala; nell'elenco le colonne SALA e CHIRURGO).
  Ogni fascia libera o chiusa più lunga di una riga è un blocco solo (celle unite, colorate tutte); il
  grigio «fuori turno» è D6DADF (prima ECEEF0, uguale all'azzurro su carta); sotto la legenda quanti
  appuntamenti sono disdetti o non presentati (la loro fascia resta libera). La testata di ogni pagina dice
  anche cosa c'è nel foglio (ambulatori o sala operatoria). In tutti gli Excel `imposta_stampa_excel` mette
  testata e piede a 0,25 pollici (con gli 0,5 di partenza di openpyxl restava un decimo di pollice e la testata
  copriva il titolo), e `una_pagina_se_manca_poco` fa stare in una pagina un foglio alto al massimo un quarto
  più di una pagina (il planning, la sala del mese). In `tabella_excel` date e orari al centro e l'etichetta
  dei totali unita alle celle vuote che la seguono (prima ne usciva sotto i bordi). Nei fogli di `ambulatori.py`
  ogni carattere ha il nome (`_carattere`, Calibri 11 come le celle senza stile); le settimane con gli articoli
  giusti (`servizi.dal_giorno`, `al_giorno`: dall'8, all'11); nel calendario del mese la data e il giorno in
  ogni riga (in grigio dalla seconda del giorno) e quando è stato calcolato; una data sola è testo; nella sala
  della settimana l'orario va sotto il nome quando non ci sta; la legenda della sala dice «arrivati».
- **Per medico** (1.12.5, richiesta di Giovanni del 10 novembre 2026: «si distinguano gli interventi e gli
  ambulatori per medico, così si capisce quanti ne fa quella giornata»): in ogni esportazione, in fondo, il foglio
  *Per medico* (`ambulatori.attivita_per_medico` e `foglio_per_medico`, aggiunto da `esportazioni.libro`; nel giorno
  con `servizi.esporta_giorno(..., in_piu=)`): una tabella per gli ambulatori (appuntamenti) e una per la sala
  operatoria (interventi), una riga per medico, una colonna per ogni giorno di apertura o con qualcosa, e i totali;
  nel giorno, invece dei giorni, le stanze o le sale e l'orario dal primo all'ultimo. Contano gli attivi
  (`STATI_ATTIVI`), in tutte le stanze della struttura anche spente; un intervento conta per il chirurgo scritto
  nell'intervento; niente dati dei pazienti. Nella matrice ogni mezza giornata della sala ha `per_chirurgo`
  ({id del chirurgo: interventi}): `testo_cella_sala` e la pagina della settimana mettono il numero sotto il
  chirurgo che li fa (con un chirurgo solo il testo è quello di prima). Nella riga della sala dell'agenda del
  giorno (`griglia.html`) accanto a ogni chirurgo quanti interventi ha (`sala.chirurghi_del_giorno`).
- **Riepilogo della sala e statistiche nella dashboard** (1.12.6, richiesta di Giovanni dell'11 novembre 2026: il
  riepilogo giornaliero, settimanale e mensile di ambulatori e sale operatorie, da richiamare nella dashboard):
  `ambulatori.riepilogo_periodo(..., parte=)` con `parte='sala'` fa lo stesso conto sulle sale operatorie
  (`stanze_del_periodo(..., parte)`: le sale attive e quelle spente con interventi nel periodo), con le stesse regole
  degli ambulatori: ore di turno dei chirurghi in sala, ore occupate dagli interventi in `STATI_OCCUPANO`, i cinque
  gruppi che sommano al totale, chirurghi, giorni, e le mezze giornate con la sala libera dalla parte della sala della
  matrice. Le parole cambiano con `PAROLE_RIEPILOGO`; senza `parte` (o con `ambulatori`) i numeri sono identici alla 1.12.2 (cambiano
  solo le parole con una sola stanza, vedi sotto, e «c'è 1 ora» dopo la mezzanotte).
  La pagina `/ambulatori/riepilogo` ha le schede *Ambulatori* e *Sala operatoria* (`?parte=`), anche per l'Excel
  (`riepilogo-sala-operatoria-….xlsx`, fogli *Sale* e *Chirurghi*) e il JSON. Nella dashboard il pulsante
  *Riepilogo del periodo* del riepilogo live apre `/riepilogo-live/statistiche` (e `.json`): la stessa pagina
  (`pagina_riepilogo(..., cruscotto=True)`) con «Torna al riepilogo live», con la classe `pagina-live` (niente
  notifiche, che avrebbero dei nomi); con `?schermo=1` senza menu, senza Excel né stampa e con i soli collegamenti della
  dashboard, così passa dal «portiere» della rete locale (regola `path /riepilogo-live*`); senza schermo, sul PC della
  clinica, restano il menu, l'Excel e la stampa. Il pulsante si chiama come la pagina del menu Ambulatori, che ha gli
  stessi numeri, e non «Statistiche»: quella è un'altra pagina, che conta in un altro modo (dalla revisione: i due
  «Statistiche» uno accanto all'altro davano numeri diversi). Con una sola stanza o sala nel periodo le frasi, i titoli,
  le ore «di turno nella stanza» e la nota in fondo vanno al singolare (`PAROLE_UNA`: «La sala è stata occupata», «nella
  sala»); lo stesso nel riepilogo live («1 di 1 stanza», «La stanza adesso»). Mai dati dei pazienti: `prove_112.py` (`p_periodo_sala`) lo controlla con un
  paziente inventato e confronta i numeri della sala con un conto fatto a parte, minuto per minuto; il singolare con
  `p_periodo_parole_una_sala` e `p_periodo_parole_una_stanza`.
- **Tariffari dei medici** (1.12.6, richiesta di Giovanni del 12 novembre 2026: «le schermate dove inserire le
  tariffe non funzionano, per agevolarli implementa il tariffario prendendo i prezzi da questo file», con i tariffari
  di tre medici o gruppi in Excel e in PDF). Il listino ha un prezzo solo per prestazione; i tariffari della clinica sono
  per medico, con pacchetti e voci aggiuntive. Tutto in `tariffari.py`, tabelle `tariffari`, `tariffari_medici` e
  `voci_tariffario` (schema 12, `VERSIONE_SCHEMA`). `leggi_tariffari` legge un Excel (un tariffario per foglio): la riga
  delle intestazioni ha una colonna di prezzo («Prezzo», «Tariffa», «Importo», «€»), il titolo sopra è il nome
  («TARIFFARIO DOTT. X» -> «Dott. X»), più coppie voce-prezzo nello stesso foglio diventano sezioni (l'istologico accanto
  alle prestazioni), colonne Sezione, Modalità, Dettagli, righe di sezione senza prezzo, la riga senza nome che continua
  la voce di sopra (singola e pacchetto), righe «Nota: …»; un PDF non si legge (si ricopia in Excel). Giovanni ha
  scelto che i file veri restino fuori dal programma: si caricano dalla pagina (*Cassa → Tariffari → Carica tariffario*),
  con un'anteprima che propone i medici (`medici_proposti`: il cognome nel nome del tariffario) e la prestazione di ogni
  voce (`prestazione_proposta`: stesso nome senza articoli, i sinonimi EGDS/gastroscopia, o la sola prestazione con tutte
  le parole nella voce; mai i pacchetti), e si può creare la prestazione che manca. Un tariffario con lo stesso nome si
  sostituisce. Il file caricato aspetta nella cartella di lavoro (`importa.percorso_caricato`) e si rilegge alla
  conferma. Nella prenotazione il prezzo si propone da solo (`prezzi_dei_medici` in `cassa.mappa_tariffe`, chiave
  `medico:<id>`, e `gestionale.js` lo usa cambiando medico o prestazione): prima la convenzione, poi il tariffario del
  medico, poi il listino; un importo scritto a mano non si tocca. `controllo_medici` (richiesta: «per le persone di
  riferimento fai un controllo se questa funzione è attiva») dice per ogni medico attivo se il tariffario è attivo,
  senza prestazioni collegate, spento o assente, i doppi prezzi e i tariffari senza medici; lo stesso riquadro nella
  scheda del medico (`del_medico`). Il prezzo di listino si scrive anche nella scheda della prestazione in Anagrafiche
  (campo `tariffa`, letto con `tariffari.leggi_importo`; senza il campo resta com'era), dove la segreteria lo cercava.
  Medici e prestazioni usati da un tariffario non si eliminano. Stampa
  (`/cassa/tariffari/<id>/stampa`). Prove: `prove_tariffari.py` e `prove_tariffari_browser.py`, con nomi e prezzi
  inventati.
- **Avviso degli aggiornamenti** (1.12.6, stessa richiesta: «prevedi un popup che informa che c'è un nuovo
  aggiornamento e un tasto clicca qui per installare»): `aggiornamenti.popup_aggiornamento`, in
  `_popup_aggiornamento.html` incluso in `base.html`. Solo nel programma installato (`installato()`: altrove
  «Aggiorna adesso» non si può, e così la demo e le immagini della guida restano senza), con la versione nuova già
  scaricata e integra, non mentre parte, mai nella dashboard (anche quella vista dagli altri PC), nelle stampe, nella
  guida e nella pagina degli aggiornamenti. «Clicca qui per installare» è il POST di «Aggiorna adesso»; «Più tardi»
  (`/aggiornamenti/piu-tardi`) lo rimanda di `ORE_RIMANDO` ore per quella versione. La pagina degli aggiornamenti dice
  se il controllo automatico è acceso (`controllo_automatico`); nel programma installato, se è spento, una notifica.
  Prove in `prove_16.py` (`a_popup`, `a_controllo_automatico`) e in `strumenti/prove_installato.py`.
- **Indirizzo della segreteria** (1.12.6, richiesta di Giovanni del 12 novembre 2026: «controlla se ti ritrovi
  comunicazioni destinate a gmail, metti segreteria@clinicaposillipolongevity.it»). Le due informative della regola
  già pronta (`modelli_email/`) avevano nel piè di pagina «Mail: medicinamigliorenapolisrl@gmail.com», con il
  collegamento: ora c'è segreteria@clinicaposillipolongevity.it, nella stessa riga, centrata, con il collegamento
  `mailto:` e il segnalibro cambiati; il resto delle pagine è identico (confrontato pixel per pixel). Fatte con
  PyMuPDF: tolta la riga vecchia, scritta la nuova (EGDS in Liberation Sans, le misure di Arial; colonscopia in
  DejaVu Serif al 92%, perché il Georgia dentro il file ha solo le lettere già usate e non la «v» e la «y»), riusato
  l'oggetto del collegamento (la struttura del PDF lo indica), caratteri ridotti alle lettere usate; in nessun oggetto
  né flusso resta «gmail». Il database della clinica ha una copia delle informative in ogni regola (`AllegatoRegola`,
  copiate da `crea_regola_pronta`): all'avvio, una volta sola (impostazione `email_segreteria_fatta`),
  `servizi.email_segreteria` mette quelle nuove dove ci sono ancora quelle di prima (riconosciute dall'impronta,
  `INFORMATIVE_PRIMA`, anche con un altro nome; una cambiata a mano resta), l'indirizzo della segreteria nelle
  strutture che hanno la Gmail (firma, risposte, stampe) e nei testi per i pazienti dove c'è scritto proprio quello
  (oggetto e testo delle regole, testo e oggetto del promemoria, preparazioni, moduli da stampare, note di *Dove si
  fa*), e l'email di strutture del gruppo, medici e personale che avevano proprio la Gmail. La casella da cui partono
  le email e il registro degli invii non si toccano: per far partire le email da segreteria@ servono password e server
  della casella nuova (*Configura → Email*, casella del sito). Poi Giovanni: «deve comparire la mail nuova nelle varie
  informative e comunicazioni»: il recapito alla fine dei messaggi è uno solo, `servizi.recapito` («chiami il … o
  scriva a …», telefono ed email della struttura; uno solo se manca l'altro; «ci contatti» senza nessuno), in
  promemoria (email e WhatsApp, `{recapito}`), messaggi di *Conferme*, spostamento e posto liberato (`segreteria.py`);
  il messaggio di *Dove si fa* è firmato con nome, telefono ed email della struttura; c'è il segnaposto
  `{email_struttura}` (messaggi, WhatsApp, moduli: nei moduli `{recapito}` resta sconosciuto, come deciso al difetto
  14). Un allegato caricato a mano che ha ancora la Gmail si segnala nelle pagine delle email (`invii.ha_la_gmail`:
  cerca nel file, nei pezzi compressi dei PDF e nei documenti Word/Excel; il testo dei PDF scritto con i codici dei
  caratteri non si legge, quindi segnala solo quando è sicuro). Prove: `prove_15.py` (`a_email_segreteria`,
  `j_segreteria_ovunque` con l'email e il promemoria partiti davvero, `j_allegato_con_la_gmail`).
- **In cima** una frase in parole semplici (`riassunto`): quante visite sono in corso, quante stanze
  hanno un medico adesso, quanti pazienti hanno l'orario passato senza l'arrivo segnato e il prossimo
  appuntamento. Sotto, una barra a quattro colori e i quattro numeri, che sommano agli appuntamenti
  attivi di oggi: **fatti** (arrivati, visita finita), **in corso** (l'orario è adesso), **da
  segnare** (orario passato, arrivo non segnato: si sistemano in *Oggi*) e **da fare** (più tardi).
  Ogni appuntamento sta in un gruppo solo (`live.stato_visita`). Una riga più piccola dice le stanze
  con un medico, i pazienti in struttura, disdetti e non presentati, e quanti sono da confermare per
  il prossimo giorno, con la data.
- **Le stanze adesso**: una riga per stanza (senza le sale operatorie). A sinistra la frase della
  stanza (*Visita in corso fino alle…*, *Libera, prossimo paziente alle…*, *Libera fino a fine turno
  (…)*, *Nessun medico fino alle…, poi …*, *Turni finiti per oggi*, *Nessun medico oggi*, *Chiusa
  oggi*), il medico di turno (una volta sola anche con due turni uguali) e i conti della stanza. A
  destra la linea del tempo dall'apertura alla chiusura (allargata se un turno o una visita escono):
  la fascia azzurra è il turno del medico, i rettangoli le visite colorate per gruppo, la linea rossa
  l'ora di adesso. Le posizioni le calcola `live.py` in percento (`linea`, `asse`); la pagina non
  ha bisogno di JavaScript per disegnarle. Nei rettangoli non c'è nessun nome: solo orario e stato.
- **Visite ora per ora**: il numero sopra ogni colonna, in scuro gli arrivati, le ore passate più
  chiare e quella di adesso bordata di rosso.
- **Mezze giornate libere**: una tabellina con una riga per giorno (i prossimi sette, senza i giorni
  in cui tutto è chiuso) e una colonna per stanza; M e P in verde sono mattina e pomeriggio senza
  nessun medico, dalla matrice degli ambulatori (`libere_tabella`; restano anche la lista `libere` e
  `libere_giorni` nel JSON).
- Su questa pagina le notifiche a comparsa non si chiedono nemmeno (`gestionale.js`): coprivano le
  stanze, e nascoste sarebbero risultate già viste nelle altre pagine; restano nelle altre pagine.
- Dopo una revisione indipendente (quattro revisori e due verificatori per segnalazione, 19 cose vere
  trovate e corrette prima di pubblicare): i conti sono solo delle stanze della pagina (gli interventi
  in sala operatoria si vedono in *Oggi* e in *Sala*), in un festivo con un turno di un giorno la sua
  stanza è aperta e la frase lo dice («chiusa, ma ci sono turni o appuntamenti»), una chiusura senza
  motivo dice solo «chiusa», con turni più tardi non dice «nessun turno», due turni attaccati sono uno
  solo per «libera fino a…», le visite fuori orario entrano nelle ore, dopo la mezzanotte la pagina si
  ricarica tutta, l'etichetta dell'ora non copre le tacche, l'ora di adesso resta bordata anche piena,
  in stampa le stanze non si spezzano e la legenda ha i suoi colori, nel tema scuro «in corso» e «da
  fare» si distinguono. Le prove ora guardano la pagina e il JSON a un'ora con turni e visite (prima la
  prova della riservatezza chiedeva il JSON di un giorno vuoto e non poteva fallire).

La pagina si rinnova da sola ogni minuto (ricarica il proprio contenuto con `fetch`, senza
sfarfallio); con `?schermo=1` («Modo schermo») niente menu e caratteri grandi, per il secondo
monitor. Il JSON ha gli stessi numeri: solo conteggi, orari, nomi di stanze e medici, mai un paziente
(una prova lo controlla con i nomi inventati). Per vedere la pagina com'è in un giorno di lavoro mentre è
domenica o sera, il riepilogo prende l'ora da `live.riepilogo(..., adesso=)`: le prove la passano, e per le
immagini della guida si è usato un gestionale di prova con `live.datetime` fermo a un martedì alle 10:40.

**Riepilogo del periodo** (dalla 1.12.2; `ambulatori.riepilogo_periodo`, menu *Ambulatori → Riepilogo
del periodo*, `/ambulatori/riepilogo`, `.xlsx` e `.json`): il riepilogo «non live», com'è andato un
periodo. Si sceglie oggi, ieri, questa settimana, la settimana scorsa, questo mese, il mese scorso
(`?periodo=`) o due date (`?da=&a=`, girate se al contrario, al massimo `MASSIMO_GIORNI_RIEPILOGO` = 93
giorni); di partenza la settimana in corso; le frecce vanno alla settimana o al mese accanto, o allo
stesso numero di giorni prima e dopo. In cima una frase e i cinque gruppi che sommano al totale degli
appuntamenti delle stanze (fatti, non presentati, disdetti, da segnare, da fare: `gruppo_periodo`),
poi le ore di turno e quelle occupate. **Ore di turno**: i turni effettivi di ogni stanza giorno per
giorno (`servizi.Regole.turni_effettivi`: tolte assenze e chiusure), uniti, così due turni uguali non
contano doppio. **Ore occupate**: le ore dentro i turni coperte da un appuntamento che tiene il posto
(prenotato, confermato, arrivato e anche non presentato; il disdetto lo libera); le ore prenotate fuori
dai turni sono a parte. Tabelle: per stanza (medici, ore, occupazione, conti, mezze giornate senza
nessun medico dalla matrice degli ambulatori), per medico (giorni e ore di turno, occupazione nei suoi
turni, conti, percentuale dei non presentati su chi doveva venire) e giorno per giorno (i giorni chiusi
in grigio, il giorno apre la giornata). L'Excel ha i fogli Riepilogo, Stanze, Medici e, per più di un
giorno, Giorni, con gli aiuti di `comune.py`; «Stampa» stampa la pagina. Nel JSON e nell'Excel solo
conteggi, ore, stanze e medici.

Regole fissate dalla revisione della 1.12.2. **Medici**: le ore di un medico sono l'unione dei suoi
turni del giorno su tutte le stanze (con due stanze nello stesso momento non contano doppio) e le ore
occupate sono i suoi appuntamenti dentro quell'unione; per questo due medici nella stessa stanza
possono sommare più ore della stanza. **Mezzanotte**: una visita che passa la mezzanotte conta come
appuntamento nel giorno in cui comincia, ma i minuti dopo la mezzanotte vanno nel giorno dopo (anche se
il periodo comincia proprio quel giorno). **Festivi e domeniche**: un giorno con turni o appuntamenti
non è «chiuso» anche se la struttura chiude (la riga dice «Immacolata Concezione, ma con turni o
appuntamenti»), ma un giorno chiuso con soli appuntamenti disdetti resta chiuso; nei giorni che non sono
di apertura contano solo le mezze giornate con un medico, non tutte le stanze libere; una visita che
finisce alle 24:00 in punto non ha coda. **Stanze disattivate**: compaiono, con «(non più attiva)», nei
periodi in cui avevano appuntamenti (anche solo la coda dopo la mezzanotte di una visita della sera
prima). Disattivando una stanza i suoi turni non si chiudono e la data non resta scritta: per questo i
turni di una stanza disattivata contano solo fino al giorno del suo ultimo appuntamento non disdetto,
che viene per forza prima dello spegnimento (la scheda non lascia disattivare una stanza con
appuntamenti da oggi in poi). **Frecce**: uno o più mesi interi vanno allo stesso numero di mesi prima e dopo.
**Excel**: le ore non arrotondate (i totali tornano con il foglio Riepilogo), i «Giorni di turno» dei
medici senza totale, «giorno di chiusura» nei giorni in cui la struttura non apre, e nella colonna
«Chiusa» la stessa nota della pagina («Immacolata Concezione, ma con turni o appuntamenti»). **Parole**: «lo 0%»,
«45 minuti», «nessun appuntamento» invece di «0 appuntamenti, 0 fatti», «1 mezza giornata».

Le prove sono `prove_112.py` (le celle della matrice contro un calcolo minuto per minuto fatto a
parte, la programmazione, i due Excel riaperti, mettere e togliere, le protezioni, il foglio del
giorno, dalla 1.12.3 la sala operatoria nella settimana e nel mese contro un calcolo a parte (due sale e
una spenta, interventi prima dell'apertura e dopo la chiusura, nel festivo, disdetti e non presentati,
una domenica di sola sala e una di soli interventi, chi opera fuori dai turni, gli ambulatori con gli
stessi conti di prima) e le nove esportazioni (fogli e nomi dei file, solo ambulatori uguali cella per
cella agli Excel classici, la sala del mese uguale alle settimane, niente pazienti negli Excel di
settimana e mese, la pagina anche senza sale), il riepilogo del periodo contro gli insiemi di minuti di Python su tre periodi, con un non
presentato, una visita fuori turno e una a cavallo della fine del turno, e una settimana contata a mano
con i casi della revisione (stesso medico in due stanze, sovrapposizioni, mezzanotte, festivo e domenica
con un turno, stanza disattivata, frasi parola per parola, l'Excel uguale alla pagina) e due settimane
della seconda revisione (stanza spenta con i turni fino all'ultimo appuntamento e con la sola coda,
visita fino alle 24:00, chiusura con soli disdetti, ogni foglio dell'Excel confrontato cella per cella,
con ore non intere); ognuno dei difetti trovati, rimesso apposta nel codice, fa fallire almeno una
prova, il riepilogo live: dalla 1.12.2 i quattro gruppi che sommano al totale a dieci ore diverse,
anche stanza per stanza, le frasi, la linea del tempo, le ore e la tabella delle mezze giornate) e
`prove_112_browser.py` (anche la pagina del riepilogo, a qualsiasi ora giri: conti, righe, turni e
visite come nel JSON, linea di adesso, notifiche nascoste, telefono senza scorrimento laterale).

## Conferme

Menu **Segreteria → Conferme** (tasto C): gli appuntamenti del prossimo giorno che ne ha (o del giorno scelto),
ciascuno con i pulsanti **WhatsApp**, **Email** e **Chiama**. WhatsApp ed email si
aprono con il messaggio già scritto: nome, data, ora, struttura, indirizzo,
prestazione, medico, preparazione e numero da chiamare per disdire. Si invia con un
clic, poi *Confermato* sull'appuntamento. WhatsApp compare per i cellulari (e i numeri
esteri), non per i fissi; chi ha tolto il consenso ai promemoria è segnalato in riga.

Il testo si cambia in **Impostazioni** con i segnaposto fra graffe (`{paziente}`,
`{giorno}`, `{ora}`, `{struttura}`, `{indirizzo}`, `{prestazione}`, `{medico}`,
`{stanza}`, `{preparazione}`, `{recapito}`, `{data}`, `{telefono_struttura}`); *Rimetti il
testo predefinito* torna all'originale.

Con i promemoria automatici accesi (vedi *Email e WhatsApp ai pazienti*) la colonna
**Promemoria** dice cosa è partito da solo e quando; **Manda** lo manda adesso a chi non
l'ha ricevuto; *da chiamare* sono quelli senza cellulare né email, o che non vogliono
promemoria.

## Email e WhatsApp ai pazienti

Menu **Configura → Email e WhatsApp**. In alto quattro spie dicono cosa è pronto; sotto, le
email automatiche, l'account, il promemoria, WhatsApp e il registro.

**L'account email.** Le email partono da una casella della clinica e le risposte dei
pazienti arrivano lì. Dalla 1.9.1 va bene **qualsiasi casella** con un server di posta in
uscita (SMTP): si sceglie il **tipo di casella** e il programma propone server, porta e
sicurezza, con le istruzioni di quel tipo.

- **Casella del sito della clinica** (consigliata): una casella con il dominio del sito,
  per esempio *segreteria@* e il dominio, creata nel pannello di chi ospita il sito (in
  cPanel *Email → Account email → Crea*). Bastano indirizzo e password della casella,
  **senza verifica in due passaggi**. Il server proposto è *mail.* seguito dal dominio,
  porta 465 con SSL, come in quasi tutti gli hosting; se il pannello ne indica un altro (in
  cPanel *Connetti dispositivi*) lo si scrive in *Server e accesso*. Perché le email non
  finiscano nello spam, nel pannello SPF e DKIM devono risultare a posto (in cPanel *Email
  Deliverability*).
- **Aruba**: server smtps.aruba.it, porta 465 con SSL, l'indirizzo completo e la password
  della casella (la stessa della webmail). Non una casella PEC.
- **Gmail**: Gmail non accetta la password normale da un programma, vuole una *password per
  le app*, che Google dà solo con la verifica in due passaggi attiva.
  1. Accedere a Gmail con l'account della clinica.
  2. In **myaccount.google.com → Sicurezza** attivare la **Verifica in due passaggi**, se
     non c'è già (serve un cellulare).
  3. Aprire **myaccount.google.com/apppasswords**, scrivere un nome (*Gestionale*) e
     premere **Crea**: Google mostra 16 lettere.
  4. Nel gestionale, *Password per le app*: incollarle (gli spazi non contano) e salvare.

  Cambiando la password dell'account Google, la password per le app smette di funzionare:
  se ne crea un'altra. Gmail permette circa 500 email al giorno.
- **Altro server**: server, porta e sicurezza li indica il fornitore o chi gestisce la posta
  (di solito 465 con SSL, oppure 587 con STARTTLS). In *Server e accesso* ci sono anche il
  **nome utente**, da scrivere solo se il fornitore ne dà uno diverso dall'indirizzo (i
  servizi di invio come Brevo o Mailjet), e la spunta **Il server non chiede la password**,
  per un server della rete interna che manda senza accesso. Outlook.com e Hotmail non vanno
  (Microsoft non accetta più la password da un programma); con Microsoft 365 l'invio con
  password (SMTP AUTH) deve permetterlo l'amministratore, e Microsoft ha annunciato che lo
  spegne dalla fine del 2026.

L'indirizzo è già proposto, preso dalla struttura; il tipo si propone da solo (una casella
@gmail.com è Gmail, le altre la casella del sito). Poi **Manda la prova** al proprio
indirizzo: se arriva, le email ai pazienti partono. Se non parte, il messaggio dice cosa
correggere: password non accettata (con il consiglio giusto per Gmail e per Microsoft, e la
risposta del server), SSL scelto su una porta che vuole STARTTLS, certificato del server
fatto per un altro nome (va scritto il nome esatto del server), server che non si trova, che
rifiuta il collegamento o che non risponde (con la porta 465 la sicurezza è SSL), mittente
diverso dalla casella, invio a indirizzi di fuori non permesso senza accesso. Salvando, il
programma avvisa già delle combinazioni che di solito non vanno (porta 465 senza SSL, 587
con SSL, password senza sicurezza) e di una password di Gmail che non sembra una password
per le app. Gli errori da correggere fermano subito il messaggio (*non partito*, poi
*Riprova* quando è corretto); quelli di rete si riprovano da soli.

La password resta nel database cifrata con la protezione dati di Windows (DPAPI): la
legge solo lo stesso utente sullo stesso PC. Un backup portato su un altro computer non
la contiene in chiaro e lì va riscritta. La casella collegata con la 1.9 (Gmail) continua a
funzionare com'è: il tipo si ricava dal server salvato.

**Email automatiche.** Una *regola* dice per quale medico e quali prestazioni parte
un'email, con oggetto, testo e PDF allegati (fino a 10 MB ciascuno). Nella pagina le email
sono raggruppate per medico, in ordine di cognome, con per ultime quelle *per tutti i
medici*; sotto ogni gruppo **Nuova email per…** ne aggiunge una con il medico già scelto, e
in fondo si sceglie il medico (o tutti) e **Crea**. Per il Dr. Galasso
c'è **Crea la regola già pronta**: la mail di preparazione che l'accettazione manda oggi a
mano, con lo stesso oggetto e lo stesso testo, e le due informative (gastroscopia e
colonscopia) allegate; parte per le sue prestazioni con EGDS, gastroscopia o colonscopia
nel nome (non per le visite). In fondo all'email il programma aggiunge il logo e la firma
della struttura: società, indirizzo, telefono, email (da *Anagrafiche → Strutture*). Nel
testo di una regola si possono usare i dati dell'appuntamento (`{giorno}`, `{ora}`,
`{data-3}`, `{medico}`…, come nei moduli); *Prova* la manda al proprio indirizzo con un
appuntamento finto.

Quando si salva un appuntamento che corrisponde a una regola, il messaggio verde dice
"Email … in partenza per …" e l'email parte subito, senza far aspettare. Se il paziente
non ha l'email, o l'invio non è configurato, il messaggio è giallo e lo dice: si aggiunge
l'email e la si manda dalla pagina dell'appuntamento. Regole precise:

- una volta per appuntamento e paziente: modificare l'appuntamento non la rimanda;
  cambiare il paziente sì, al nuovo;
- gastroscopia e colonscopia dello stesso paziente lo stesso giorno, prenotate a parte:
  un'email sola (il testo parla già di tutte e due);
- una serie: un'email sola; un appuntamento già passato (chi ricopia l'agenda): nessuna;
- gli appuntamenti importati da Excel non mandano niente;
- un appuntamento disdetto o eliminato prima della partenza: l'email non parte; se
  valeva anche per un altro appuntamento del paziente quel giorno (l'email unica di
  gastroscopia e colonscopia), parte per quello.

**Un'email per ogni medico.** Ogni medico può avere informative diverse, e quindi email
sue. Per lo stesso appuntamento vale questo:

- l'email di un medico per una prestazione prende il posto di quella *per tutti i medici*
  per la stessa prestazione: se la Dr.ssa Lippiello ha la sua *Preparazione colonscopia*,
  ai suoi pazienti parte la sua, con i suoi PDF, e agli altri quella per tutti;
- l'email di un medico senza prestazioni spuntate (vale per tutte le sue) si aggiunge alle
  altre e non toglie niente: un'email di benvenuto non fa sparire una preparazione;
- due email dello stesso medico per la stessa prestazione partono tutte e due: salvando, il
  programma lo dice (*"Attenzione: insieme a questa parte anche…"*); a volte è voluto,
  altrimenti se ne spegne una o si tolgono le prestazioni in comune.

Nella pagina di ogni email, il riquadro *Con le altre email* dice dove sostituisce quella
per tutti, dove è sostituita da quella di un medico e con quali altre parte; lo stesso,
in breve, sotto ogni email nella pagina generale. **Duplica per un altro medico**, in fondo
alla pagina di un'email, ne fa una copia per un altro medico (o per tutti), con oggetto,
testo, prestazioni e una copia dei PDF: nasce spenta, si mettono testo e informative di
quel medico, si spunta *Attiva* e si salva. Anche la scheda del medico (*Anagrafiche*) elenca
le sue email, con **Nuova email per questo medico**. Nella pagina dell'appuntamento,
l'elenco delle email da mandare a comando dice perché le altre non partono da sole (*per
questo medico c'è la sua*, *è di Lippiello*, *non è per questa prestazione*).

Se un appuntamento cambia medico o prestazione, l'email del medico nuovo parte al
salvataggio; quella del medico di prima, se non è ancora partita (per esempio mentre
manca la rete), non parte più: il registro la segna *non vale più per questo
appuntamento*. Lo stesso quando la segreteria passa gli appuntamenti di un medico in ferie
a un sostituto (*Sposta gli appuntamenti di un medico*, da Impostazioni o dall'assenza in
Anagrafiche): ai pazienti parte l'email del sostituto, se ne ha una.

**A comando.** Nella pagina dell'appuntamento, il riquadro **Email e WhatsApp al
paziente** elenca cosa è partito per quell'appuntamento e ha **Manda l'email** (qualunque
regola, anche di nuovo) e **Manda il promemoria adesso**. Partono subito e il risultato si
vede appena la pagina torna.

**Il promemoria del giorno prima.** Spuntato *Manda i promemoria da solo*, ogni giorno
dall'ora scelta (10:00 se non si cambia) il programma manda il promemoria agli
appuntamenti fino al prossimo giorno di lavoro di ogni struttura: il martedì quelli di
mercoledì; il venerdì, con il sabato chiuso, quelli di sabato, domenica e lunedì; prima di
un ponte o di un festivo in cui la struttura chiude, anche quelli del giorno dopo.
Prenotati e confermati sì, disdetti no. Il canale: **WhatsApp** al cellulare (il primo
fra i due telefoni, anche estero) se WhatsApp automatico è configurato e il paziente non
preferisce l'email; altrimenti **email**, se ce l'ha. Chi ha tolto il consenso ai
promemoria non riceve niente. Il testo dell'email è quello di *Impostazioni → Messaggi ai
pazienti*; quello di WhatsApp è il modello approvato da Meta. Il PC deve essere acceso: il
gestionale parte da solo all'accesso a Windows e manda anche con il browser chiuso; se
all'ora scelta il PC è spento, il giro parte appena si accende. Un promemoria non parte
due volte, nemmeno dopo un riavvio; se l'appuntamento viene spostato a un altro giorno
prima della partenza, non parte. La pagina mostra in anteprima quanti partiranno nel
prossimo giro, e con quale canale.

**WhatsApp automatico.** L'app WhatsApp del telefono non permette invii da un programma:
serve la **WhatsApp Business Platform** di Meta.

1. Un account **Meta Business** della società e un'app in developers.facebook.com con il
   caso d'uso WhatsApp (*Connect with customers through WhatsApp*).
2. Un **numero di telefono dedicato**, aggiunto in *WhatsApp → Configurazione API* e
   verificato con un SMS o una chiamata. Non può essere un numero in uso in quel momento con
   l'app WhatsApp o WhatsApp Business del telefono: se lo è, prima si cancella l'account
   WhatsApp da quel telefono. Il **nome visualizzato** (quello che vedono i pazienti) lo
   approva Meta.
3. Un **modello di messaggio** approvato da Meta, categoria *Utilità*, lingua *Italiano*,
   nome `promemoria_appuntamento`, con questo testo:

   `Gentile {{1}}, le ricordiamo l'appuntamento di {{2}} alle ore {{3}} presso {{4}}. Per disdire o spostare l'appuntamento {{5}}. Grazie.`

   Il programma riempie {{1}}…{{5}} con nome del paziente, giorno, ora, struttura e
   "chiami il …" (il telefono della struttura). Se il modello approvato è diverso, si
   cambiano nome e variabili nella pagina, nello stesso ordine.
4. Un **token permanente**: in *Impostazioni dell'azienda → Utenti di sistema* un utente di
   sistema con l'app e l'account WhatsApp assegnati, poi *Genera token* con i permessi
   *whatsapp_business_messaging* e *whatsapp_business_management* e scadenza «mai»; e
   l'**ID del numero di telefono** (WhatsApp → Configurazione API). Si copiano nella pagina;
   il token è cifrato come la password.
5. **Registra il numero** (dalla 1.8, nella pagina): una volta sola, con un PIN di 6 cifre.
   Se il numero ha già la verifica in due passaggi il PIN è quello; altrimenti questo
   diventa il suo PIN. Il programma manda a Meta `POST /{ID del numero}/register` e non
   salva il PIN; Meta accetta al massimo 10 registrazioni in 72 ore. Senza questo passaggio
   Meta rifiuta i messaggi (codice 133010). Se Meta dice di no, la pagina spiega perché in
   parole semplici (PIN sbagliato, troppi tentativi, numero da verificare di nuovo, token
   scaduto o senza permessi); un altro ID del numero va registrato di nuovo.
6. Un metodo di pagamento: in Italia un messaggio di utilità costa circa 2,5 centesimi
   (listino Meta da ottobre 2026), cioè circa 2,50 € ogni 100 promemoria.

Meta conferma di aver preso in carico il messaggio (il registro ne tiene l'identificativo),
non che il paziente l'abbia letto: le spunte blu e le risposte restano sul telefono di quel
numero. Leggerle dal gestionale richiederebbe un indirizzo pubblico raggiungibile da Meta,
contro la scelta del tutto in locale. Finché WhatsApp automatico non è configurato, i
promemoria vanno per email e i pulsanti WhatsApp delle Conferme funzionano come prima.

**Il registro.** In fondo alla pagina gli ultimi 80 messaggi: quando, cosa, a chi, per
quale appuntamento, com'è andata. Se manca la rete o il server è occupato, il messaggio
riprova da solo dopo 2, 10, 30 minuti, 2 e 6 ore, poi si ferma. Per un errore da
correggere (password, indirizzo del paziente sbagliato) non riprova: lo dice con parole
chiare, si corregge e si preme **Riprova**. I messaggi non partiti degli ultimi sette
giorni fanno anche una notifica rossa. Un messaggio in coda si può **annullare**.

## Assenze, chiusure e festivi

Da **Anagrafiche**:

- **Assenze** di un medico (ferie, malattia, congresso), dal giorno al giorno: i suoi
  turni spariscono dalla griglia in quei giorni e la prima disponibilità li salta. Un
  turno di un giorno solo può coprire la stanza di un medico assente: è la
  sostituzione.
- **Chiusure** della struttura (ponti, lavori, ferie d'agosto): la griglia di quei
  giorni lo dice e non offre fasce.
- In entrambi i casi, se nel periodo ci sono già appuntamenti, il programma li elenca
  con il telefono, da spostare: non li cancella.
- **Festivi**: calcolati dal programma, Pasqua e Pasquetta comprese, e San Francesco il
  4 ottobre dal 2026, più il patrono della struttura se indicato. Di norma sono solo
  segnalati in griglia e al salvataggio; con *Chiusa nei festivi* restano aperti
  solo i turni di un giorno solo.

Prenotare in un giorno di assenza, chiusura o festivo resta possibile (serve per le
eccezioni), ma il modulo lo segnala.

## La giornata

- **Chiusura** (menu): gli appuntamenti già finiti e ancora *prenotati* o *confermati*.
  Tutti spuntati: un clic per segnarli arrivati, oppure si tolgono le spunte a chi non è
  venuto e lo si segna non presentato. Per un giorno passato l'ora di arrivo resta vuota
  (quella vera non si sa). Sotto, gli arrivati con un importo non ancora incassato e gli
  altri giorni degli ultimi 30 rimasti aperti. Senza questo passaggio le mancate
  presenze nelle statistiche non tornano.
- **Lista d'attesa**: il paziente che vuole un posto prima, con medico, prestazione,
  struttura, "disponibile dal", "entro il" e mattina o pomeriggio, tutti facoltativi.
  Quando un appuntamento futuro viene disdetto, il programma dice quanti in lista vanno
  bene per quella fascia e apre l'elenco di chi chiamare, dal primo arrivato, con
  WhatsApp già scritto ("si è liberato un posto…") e il pulsante *Prenota*. Prenotato
  così, il paziente esce dalla lista da solo.
- **Sposta** (dal modulo dell'appuntamento): i primi posti liberi dello stesso medico,
  un clic per spostare; oppure data, ora e stanza a mano. Durata e dati restano, un
  confermato torna prenotato (la data nuova va confermata), lo spostamento resta nello
  storico.
- **Sposta gli appuntamenti di un medico** (Impostazioni, o dalla pagina dell'assenza):
  per un periodo di ferie o malattia. Due modi: stesso medico, primo posto libero dopo il
  periodo; oppure stesso giorno e ora con un sostituto. Il programma propone una
  collocazione per ciascuno, senza metterne due nella stessa fascia; si conferma solo
  quello che si spunta, poi si apre l'elenco dei pazienti da avvisare con il messaggio
  pronto.
- **Ripeti** (modulo di un appuntamento nuovo): ogni N giorni, settimane o mesi, da 2 a
  52 volte in tutto. Le date in conflitto non si prenotano e vengono elencate; per i
  mesi, il 31 diventa l'ultimo giorno dei mesi più corti. Dall'appuntamento si apre la
  serie intera e si disdice "da qui in poi".
- **Nota del giorno**: in cima alla griglia e all'elenco, e sulla stampa ("Lippiello
  arriva alle 10", "ambulatorio 3 chiuso"). Una per struttura e giorno; svuotandola si
  toglie.
- **Agenda dei medici** (dalla griglia): un foglio per medico con i suoi appuntamenti
  del giorno in tutte le strutture, da stampare; con l'email del medico scritta in
  *Anagrafiche*, il pulsante la manda già compilata.

## Cassa e listino

- **Listino** (dalla Cassa o da Impostazioni): il prezzo di ciascuna prestazione e, se
  diverso, quello per convenzione o assicurazione. Nel modulo di prenotazione il prezzo
  si propone da solo scegliendo prestazione e convenzione; un importo scritto a mano non
  viene toccato.
- **Incasso** (in fondo all'appuntamento): importo, metodo (contanti, POS, bonifico,
  assegno) e ora. Si annulla se sbagliato. Pagato senza un prezzo scritto, il prezzo
  diventa quello pagato.
- **Cassa** (menu): gli incassi del giorno per metodo, da confrontare con cassetto e POS,
  e gli appuntamenti del giorno ancora da incassare, con i pulsanti *Contanti* e *POS*.
  Si stampa come chiusura di cassa. **Mese**: totali per giorno e metodo, scaricabili in
  Excel con l'elenco dei pagamenti. La cassa somma per data di pagamento, non di
  appuntamento.
- Il gestionale non emette fatture né ricevute: registra gli incassi.

## Moduli da stampare

Impostazioni → **Moduli da stampare**. Un modulo è un testo con i segnaposto
(`{paziente}`, `{codice_fiscale}`, `{data_nascita}`, `{giorno}`, `{ora}`, `{medico}`,
`{prestazione}`, `{struttura}`, `{indirizzo}`, `{telefono_struttura}`, `{oggi}`…) e le
date relative all'appuntamento: `{data-3}` è la data tre giorni prima ("03/10/2026"),
`{giorno-1}` il giorno prima per esteso ("lunedì 5 ottobre"), `{data+7}` una settimana
dopo. Può valere per una prestazione o per tutte, con o senza righe per le firme.
Dall'appuntamento si stampa già compilato. *Crea un modulo di esempio* ne fa uno da
adattare; i testi clinici vanno fatti verificare dal medico.

## Importare da Excel

Impostazioni → **Importa pazienti o agende da Excel**. File .xlsx o .csv (il vecchio
.xls va risalvato come .xlsx da Excel), fino a 10 MB. Vanno bene anche il .txt salvato da
Excel come "Testo Unicode" e i CSV del Mac.

**Dalla 1.11**: si leggono al massimo 20.030 righe per foglio; se il file ne ha di più
(contate solo quelle scritte) l'anteprima e la pagina finale lo dicono, e il file va diviso.
Un orario scritto come numero in una cella normale (9,30 diventa il numero 9,3) si legge
9:30: le cifre dopo la virgola sono i minuti, quindi 9,5 è 9:50 e non le nove e mezza. La
data di nascita con l'anno a due cifre («12/03/65») vale la data più recente non nel futuro
(1965), e dal 2000 in poi la riga si segnala da controllare. Nella colonna del medico «Dott.»,
«Dott.ssa», «D.ssa», «Dr.», «Prof.» non fanno un medico nuovo. La durata si legge anche
come orario (0:45, 1:30); quella che non si legge, o fuori misura, si segnala. La stessa
sala scritta con maiuscole diverse è una sala sola. Una riga disdetta non occupa la stanza.
Reimportando lo stesso file, i da confermare non si aggiungono di nuovo, e quelli delle
righe che ora entrano in agenda si chiudono.

Il programma riconosce da solo:

1. **la riga dei nomi delle colonne**, anche se sopra c'è un titolo o una riga "SALA A";
2. **le colonne**, dal nome (Tel., Cellulare, Recapito, Nominativo, Operatore,
   Intervento, Assicurazione…, confrontati senza accenti né punteggiatura) e dal
   contenuto (date, orari, telefoni, email, codici fiscali verificati, nomi di persona).
   Il contenuto può smentire il nome: una colonna TELEFONO con sempre lo stesso numero per
   lo stesso medico, accanto a pazienti diversi, è **il telefono del medico** e non
   finisce sui pazienti (va sulla scheda del medico, se vuota);
3. **le agende a blocchi**, con più sale affiancate e le stesse colonne ripetute: la sala
   è il nome scritto sopra il blocco; giorno e data scritti una volta per blocco, anche in
   celle unite, valgono per le righe sotto;
4. **cognome e nome insieme** ("DE FITTIZI TERESA", "ANNA VITALE", "DE LUCA CIRO"), con
   un elenco di nomi propri e le particelle (De, Di, Della…) attaccate al cognome. Se non
   si capisce ("MARIA ROSA"), la riga è segnata da controllare;
5. **la durata**, se non scritta: quella della prestazione se esiste, altrimenti il passo
   più frequente fra una riga e l'altra dell'agenda (un'ora per riga, un'ora di
   intervento), mai oltre l'appuntamento successivo della stessa sala;
6. **il medico e la stanza scritti nel titolo**, per le agende di un medico solo senza
   colonna del medico ("AGENDA AMBULATORI DOTT.SSA LIPPIELLO"): il medico del titolo vale
   per tutto il file (si cambia dal menu *Medico di tutto il file*); se non è ancora fra i
   medici, come appena installato, si crea dal nome scritto dopo "Dott.", "Dott.ssa", "Dr."
   o "Prof.". Così anche la stanza
   ("ENDOSCOPIA" → Sala endoscopia) se non c'è una colonna o un blocco a dirla. La riga
   delle etichette sopra le colonne ("STANZA 1", "STANZA 2"…) non viene scambiata per
   quella delle intestazioni.
7. **il foglio giusto**: il foglio ISTRUZIONI in testa (anche con una tabella d'esempio) e
   il RIEPILOGO in fondo si saltano, si parte dal primo mese. Dopo l'importazione, un
   pulsante porta all'anteprima del mese dopo, con le colonne già impostate; se un foglio
   non ha appuntamenti, l'anteprima lo dice;
8. **i file che non seguono i modelli**, provati sulle agende vere dell'accettazione:
   - sale affiancate con una colonna diversa (RECAPITO PZ in una, ASSICURAZIONE MEDICO
     nell'altra): la colonna vale solo per la sua sala;
   - TELEFONO accanto all'OPERATORE e RECAPITO PZ più avanti: il primo è del medico anche
     quando i numeri sono troppo pochi per capirlo dal contenuto;
   - il registro di una giornata sola: la data scritta sopra la tabella ("Data: 25/09/2026",
     "Venerdì 25 Settembre 2026"), la tabellina di riepilogo accanto ignorata, i posti vuoti
     con il solo tipo di visita saltati, "Nome e Cognome" nell'intestazione usato nei casi
     dubbi;
   - al posto del paziente una nota ("?D.SSA LIPPIELLO BLOCCA", "IL DOTTORE ANNULLA A
     D.D.D."): appuntamento senza paziente con la nota; "annulla" e "DISDICE" nelle note
     lo fanno disdetto;
   - un nome con il punto interrogativo ("SERAFINI?") è una prenotazione da confermare:
     va fra i da confermare, non in agenda;
   - fra parentesi ("LINA(BIANCHI)", "3470000000(FIGLIO)"): nelle note, non nel nome;
   - "DI NARDO" è un cognome, "ANTONYO D'ANDREA" ha il cognome in fondo, "JENNYFER
     SERAFINI" il nome straniero davanti (segnato da controllare);
   - "ROSSETTI" e "MARCO ROSSETTI" nello stesso file sono un medico solo; "BIANCARDI X
     ROSSETTI" è il dott. Biancardi, con la nota "per conto di Rossetti";
   - "Sost, protesi +pessi", "SOST. PROTESI CON PESSI" e "Sostituzione protesi con pessi"
     sono la stessa prestazione.

Un **planning** senza pazienti (solo medici per stanza e fascia) si riconosce: l'anteprima
avverte che diventerebbero appuntamenti senza paziente, e per i turni dei medici conviene
inserirli dalle anagrafiche.

L'**anteprima** mostra per ogni colonna cosa diventa (si cambia dal menu), le sale e a
quale stanza vanno, i medici, le prestazioni e le stanze da creare, i nomi quasi uguali
riuniti ("MASTOPALSTICA ADDITIVA" → Mastoplastica additiva, scegliendo la grafia con le
parole mediche riconoscibili), e le righe: prima quelle da controllare, con il motivo.
Le scelte fatte restano: un file con le stesse colonne, il mese dopo, è già impostato.

All'importazione:

- prima si fa un **backup** (*prima dell'importazione*, fra le copie in Impostazioni);
- un paziente già in anagrafica (stesso codice fiscale, o stesso nome con lo stesso
  telefono) si **completa** senza sovrascrivere; due righe della stessa persona fanno una
  scheda sola;
- un appuntamento già in agenda non si duplica: il file si può reimportare;
- una sala occupata alla stessa ora è un **conflitto**: la riga non entra in agenda ma va
  fra i **da confermare**, con il paziente, il medico e il motivo; così anche le righe con
  giorno e ora a cui manca la stanza o il medico (casella nell'anteprima);
- lo stesso medico in due sale alla stessa ora si importa com'è nel file, ma si segnala;
- "?" al posto del paziente dà un appuntamento senza paziente, con la nota "paziente da
  definire"; il punto interrogativo dopo la prestazione è un "da confermare";
- le colonne in più (anestesista, degenza…) diventano campi in più della prestazione,
  così restano visibili e modificabili nel modulo;
- una cella di solo testo in un blocco vuoto ("NESSUNA SECONDA SALA…") diventa la **nota
  del giorno**;
- gli appuntamenti già passati si importano come avvenuti (scelta modificabile: come
  prenotati, o non importarli);
- alla fine, il numero di righe importate e, per quelle rimaste fuori, un Excel con riga
  e motivo.

Anche l'Excel scaricato dal gestionale (foglio *Elenco*) si reimporta: la data la prende
dal nome del primo foglio.

## Aspetto e foglio del giorno

**Impostazioni → Aspetto**: tema dello schermo *chiaro*, *scuro* o *come Windows* (segue
Impostazioni → Personalizzazione → Colori → Modalità, anche mentre il programma è
aperto). La scelta vale per il PC. I fogli da stampare (giornata, promemoria, agenda
dei medici, moduli) restano chiari anche a schermo, perché sono l'anteprima della carta,
e in stampa tutto esce chiaro.

Il tema scuro è in `static/tema-scuro.css`, **generato** da `stile.css` con
`python strumenti/genera_tema_scuro.py`: ogni colore di stile.css viene girato per il
fondo scuro tenendo la tinta (il verde degli arrivati resta verde), con le correzioni a
mano in `strumenti/tema-scuro-correzioni.css`. Dopo una modifica ai colori di
`stile.css` va rilanciato; la prova `prove_14.py` se ne accorge se non lo si fa.

**Caratteri.** Gli stessi del sito della clinica (casadicuraposillipo.it): **Manrope** per
titoli, date, stanze e numeri grandi, **Inter** per tutto il resto, anche nelle stampe.
Sono dentro il programma (`static/fonts`, licenza libera SIL OFL 1.1, testo della licenza
nella stessa cartella): non servono internet né installazioni, e sono uguali su ogni PC.
Se per qualche motivo non si caricassero, il browser usa Segoe UI di Windows. Nelle email
ai pazienti si chiede Inter e, se il PC del paziente non ce l'ha, il carattere di sistema.

**Impostazioni → Foglio del giorno**: cosa esce con *Stampa* dalla giornata.

- Colonne: telefono, prestazione, medico, tipo di visita e convenzione, importo, campi in
  più della prestazione (sedazione, anestesista…), note. Ora e paziente ci sono sempre, la
  stanza quando il foglio è in ordine di ora.
- Foglio A4 orizzontale o verticale; in verticale la data va sotto il logo.
- Una tabella per stanza o tutto in ordine di ora.

Sulla pagina di stampa i pulsanti cambiano ordine e orientamento al volo, solo per quella
stampa; *Colonne…* porta alle impostazioni.

## Da confermare

Menu **Segreteria → Da confermare** (il numero di quelli aperti è anche accanto a *Segreteria*). Un appunto è una prenotazione non
ancora in agenda: giorno e ora se si sanno, medico, stanza (o "da assegnare"),
prestazione, paziente (in anagrafica, o solo cognome e telefono) e cosa c'è da
confermare.

- Si scrivono a mano dal riquadro *Nuovo appunto*, o li crea l'importazione con le righe
  che non entrano: in conflitto con un'altra alla stessa ora, senza stanza, senza medico.
  Di quelli importati si vede il file e la riga.
- Compaiono in cima alla giornata, sotto la nota del giorno, e fra le notifiche quando
  sono di oggi o di domani.
- **Prenota** apre il modulo dell'appuntamento già compilato; salvando, l'appunto si
  chiude e resta collegato all'appuntamento.
- **Prenota i selezionati**: più appunti in agenda insieme, nella stanza scelta. È il caso
  della giornata della dott.ssa arrivata senza stanza: appena si sa quale, un clic. Quelli
  che trovano la stanza occupata restano aperti e il programma dice perché.
- *Chiudi* quando non serve più (resta fra i chiusi, si riapre); *Elimina* lo cancella.

## Animazioni

Solo in questa versione. Le pagine entrano scorrendo; gli appuntamenti della griglia
compaiono uno dopo l'altro, dall'alto; il giorno dopo arriva da destra e quello prima
da sinistra (anche con le frecce della tastiera). Nella giornata di oggi una **linea
rossa** segna l'ora attuale e scende da sola. Altre animazioni:

- una barra sottile in cima quando si cambia pagina o si salva;
- un'onda sul pulsante premuto;
- i messaggi di conferma con una spunta verde;
- le notifiche che entrano da destra, con una barra che mostra quanto manca prima che
  spariscano (si ferma passandoci sopra);
- nelle statistiche e nell'anteprima dell'importazione i numeri contano fino al valore
  e le barre crescono;
- il numero dei *Da confermare* nel menu che rimbalza.
- nella pagina *Oggi* le schede entrano una dopo l'altra; spuntando la checklist il
  contatore rimbalza, con un alone verde quando è completa; nei *Posti letto* le barre crescono;
  in *In servizio oggi* le persone entrano una dopo l'altra e il punto di chi è al lavoro
  adesso pulsa;
- nei **turni** (dalla 1.8) i giorni del mese e della settimana scendono uno dopo l'altro;
  la scelta del turno si apre dalla cella con un piccolo ingrandimento; il turno appena
  messo entra con un rimbalzo; il codice che si sta scrivendo compare sopra la cella; nel
  giorno a ore le barre dei turni si allungano dall'inizio e quelle delle presenze crescono
  dal basso; gli avvisi in basso salgono; lo schema a rotazione si apre come una scheda.

Tutto dura meno di mezzo secondo e si muovono solo opacità e posizione, quindi non
rallenta nemmeno un PC modesto. **Impostazioni → Animazioni → spente** le toglie (la
scelta vale per quel PC), e restano ferme da sole se in Windows sono spenti gli effetti
animazione (*Accessibilità → Effetti visivi*); la linea dell'ora rimane comunque. In
stampa non c'è nessuna animazione e nessuna linea.

**Icone animate e attesa.** Nelle parti vuote delle pagine ("Nessun intervento", "Niente in
scadenza") compare un'icona che si disegna: il calendario, la casella spuntata o la
cartella, secondo cosa dice il testo. Quando la checklist di un intervento diventa
completa, accanto al contatore si disegna una spunta verde che poi sparisce; il titolo
"Importazione completata" ha la sua spunta; le notifiche rosse (per esempio i letti che
non bastano) hanno l'icona di avviso. Se un caricamento di file, un'importazione,
un'anteprima o un backup tardano più di mezzo secondo, compare il riquadro *Un momento…*
con la rotellina, che dice cosa sta facendo; le risposte veloci non lo mostrano mai.

Le icone sono animazioni Lottie: il lettore (`static/animazioni/lottie_light.min.js`,
lottie-web 5.13) e le icone (`static/animazioni/icone-animate.js`, dal pacchetto
useAnimations, più la rotellina di SVG Spinners) stanno dentro il programma, niente
internet, e si caricano solo nelle pagine che le usano. Tutti e tre hanno licenza MIT: i
testi sono in `static/animazioni/LICENZE.txt`, che viaggia con il programma. Con le
animazioni spente o il movimento ridotto di Windows non si carica niente; in stampa non
compaiono. I colori seguono il tema chiaro o scuro.

File: `static/animazioni.css` e `static/animazioni.js`; nei modelli, che sono gli stessi della
versione normale, tre righe in `base.html`, l'attributo `data-giorno` della griglia e il riquadro
in Impostazioni, dietro `{% if variante == 'animata' %}` (la variante la passa `app.py` a ogni
pagina, da `aggiornamenti.VARIANTE`). Tutto il resto è identico alla versione normale. `prove_animazioni.py` le prova nel browser (51
controlli: linea dell'ora al minuto giusto, numeri finali uguali a quelli senza
animazioni, pagina completa senza JavaScript, interruttore, movimento ridotto, stampa). `prove_icone_animate.py` prova le icone e il riquadro di attesa (14 controlli: lettore
caricato solo quando serve e solo dal programma, spunta della checklist che compare e
sparisce, riquadro solo con le risposte lente, niente icone con animazioni spente,
movimento ridotto e in stampa).

## Aiuto e guida

- **Aiuto → Come fare…**: le guide, divise in *Primi passi*, *Tutti i giorni*, *Dove si fa*,
  *Turni del personale*, *Sala operatoria*, *Cassa e fogli*, *Email e WhatsApp*,
  *Configurazione*, con una casella per
  cercare ("spostare", "backup", "WhatsApp"). Ogni guida ha i passi numerati e un'immagine con gli stessi
  numeri (fatta con dati di prova inventati).
- **Guarda il video**, in ogni guida: la stessa guida in un video di un minuto o due,
  registrato sui dati di prova, con un puntatore rosso che va sul punto illuminato e preme
  *Avanti*. Si apre grande sopra la pagina e parte subito; *Esc*, *Chiudi* o un clic fuori
  lo chiudono. Nell'indice ogni guida dice quanto dura il suo video.
- **Mostrami sullo schermo**, in ogni guida, apre la pagina e la percorre: la pagina si
  oscura, il punto da usare resta illuminato, un fumetto spiega. *Avanti*, *Indietro*
  (anche con le frecce o Invio), *Esc* o la × per chiudere. Durante la guida le frecce non
  cambiano giorno.
- **Aiuto → Guida di questa pagina** fa lo stesso sulla pagina che si ha davanti; dove le
  guide sono più d'una si sceglie quale.
- La prima volta che si apre il programma, in basso a sinistra compare l'invito a un
  giro di un minuto; la prima volta su una pagina che ha una guida, l'invito "Mostrami come
  funziona". Chiuso una volta, non torna (vale per quel PC).
- **Stampa la guida** (dalla pagina Come fare…) dà tutte le guide di seguito, su A4
  verticale, da stampare o salvare in PDF.
- **Aiuto → Novità**: cosa c'è di nuovo in questa versione, ogni novità con il suo
  video e la sua guida; le versioni precedenti sotto. Dopo un aggiornamento si apre da
  sola, e per due settimane una notifica la ricorda finché non la si apre. Le novità sono
  scritte in `novita.py`.
- In fondo a **Come fare…** c'è il numero della versione installata (*Gestionale Agende,
  versione 1.9*), con i collegamenti a *Configura → Aggiornamenti* e alla guida
  *Aggiornare a una versione nuova*.

Le guide sono scritte una volta sola in `guida.py`: gli stessi passi fanno la pagina, la
guida sullo schermo e la stampa. Le immagini si rifanno con
`python strumenti/genera_immagini_guida.py http://127.0.0.1:5000` sul programma avviato
con i dati di prova (mai con quelli veri): fotografa le pagine, contorna i punti dei passi e
ci scrive il numero; se un punto non si trova più lo dice. I video si rifanno con
`python strumenti/genera_video_guida.py http://127.0.0.1:5000` (serve anche ffmpeg), sempre
sui dati di prova: per ogni guida apre la pagina con la guida sullo schermo, fotografa ogni
passo e monta il video (cartello con il titolo, puntatore, tempo per leggere ogni fumetto,
cartello finale), in WebM VP9 da 1366×768, senza audio, meno di un megabyte al minuto;
scrive anche `static/video/durate.json`. Anche lui dice se un passo non si trova più.

## Oggi

È la pagina che si apre all'avvio (menu **Oggi**). Per la struttura scelta:

- **Adesso e nelle prossime due ore**: chi è in ritardo (cominciato da poco, non ancora
  arrivato) e chi arriva, con i pulsanti *Arrivato*, *Confermato*, *Non presentato*; sotto,
  chi è in struttura in quel momento.
- **Sala operatoria**: gli interventi di oggi con la checklist, il prossimo giorno di sala
  e quanti hanno la checklist da completare, i chirurghi liberi, i letti di stanotte.
- **Da fare** (con *Fatto*), **Da confermare** di oggi e domani, **Telefonate** (conferme
  del prossimo giorno di lavoro, giornate da chiudere), **Cassa di oggi**.

*Apri la giornata* porta alla griglia di sempre.

## Turni del personale

Menu **Turni** (dalla 1.8). Tre viste dello stesso planning, con le schede *Giorno*,
*Settimana* e *Mese* in alto a sinistra:

- **Mese**: il foglio dei turni, una riga per persona (divise per ruolo: medici,
  infermieri, OSS, tecnici, accettazione e amministrazione, ausiliari, altro) e una colonna
  per giorno, con il codice del turno nella cella. A 1366 pixel entra tutto il mese, con i
  totali; sugli schermi più larghi le colonne si allargano.
- **Settimana**: le stesse celle più larghe, con orario e area; la colonna *Ore* confronta
  le ore lavorate con quelle del contratto (sotto, sopra o ✓).
- **Giorno**: a ore, una riga per chi ha un turno quel giorno; per ogni ruolo quante persone
  sono al lavoro ora per ora, e per i medici collegati all'agenda i loro ambulatori,
  tratteggiati (in una striscia sotto il turno, se c'è anche quello).

**Mettere i turni.** Come in un foglio di calcolo. Un clic sulla cella apre la scelta del
turno: i tipi divisi per categoria, *Orario diverso, area, nota* (un orario scritto a mano,
l'area, una nota, un secondo turno nello stesso giorno) e *Togli*. Con una cella scelta
basta scrivere il codice: il turno si mette e si passa al giorno dopo; un codice che può
continuare (M e MA) aspetta un attimo, oppure Invio. Dalla 1.12.1 i codici scritti uno dopo
l'altro senza aspettare (M e subito P) si separano come farebbe una persona: vale il codice più
lungo con cui comincia quello che si è scritto (MA, PE e RE restano un codice solo), le lettere
dopo ricominciano da capo sul giorno seguente. Le frecce si spostano; Maiusc+frecce
o trascinando si scelgono più celle, anche di più persone, Ctrl+clic ne aggiunge una; Canc
toglie; Invio apre la scelta, Esc la chiude. **Ctrl+Z** annulla l'ultima modifica e
**Ctrl+Y** la rifà, anche con *Annulla* nell'avviso in basso: le celle tornano esattamente
com'erano, con orari, aree e note. Sostituire o svuotare 8 o più celle già piene chiede
conferma. Cambiando turno dalla tastiera, o su più celle, l'area che c'era resta. Nella
vista del giorno: clic (o Invio) sulla riga della persona, e *Turno a…* per chi quel
giorno non ha ancora un turno.

**Regole**, controllate dal programma e non dalla pagina:

- due turni della stessa persona non si sovrappongono, nemmeno con la notte del giorno
  prima (una notte 21–7 conta nel giorno in cui comincia); due turni che si toccano (la
  notte finisce alle 7, la mattina comincia alle 7) vanno bene;
- riposi e assenze (R, SN, F, MA, PE) valgono tutto il giorno e non stanno insieme ad altri
  turni dello stesso giorno; due turni con orario nello stesso giorno (spezzato) sì;
- meno di 11 ore di riposo fra due turni si possono tenere, ma il salvataggio lo dice e la
  cella ha un triangolino arancione;
- chi non è più in servizio non riceve turni nuovi, ma resta in quelli passati.

**Conti.** In fondo alla riga: ore di lavoro (la durata meno la pausa del tipo; la
reperibilità a parte), notti (turni che finiscono il giorno dopo), festivi (domeniche,
festività del calendario e patrono della struttura) e giorni di assenza, con il dettaglio
passandoci sopra. Le ore del contratto del periodo sono le ore a settimana × giorni ÷ 7.
Nelle due notti del cambio dell'ora (dalla 1.12.1) le ore di un turno sono quelle passate
davvero, non quelle che dice l'orologio: la notte dell'ultima domenica di marzo dura un'ora in
meno (alle 2:00 si passa alle 3:00), quella dell'ultima domenica di ottobre un'ora in più (alle
3:00 si torna alle 2:00). Così una notte 21–07 vale 9 ore a marzo e 11 a ottobre, e anche il
riposo fra due turni si misura con le ore vere. L'Excel del mese lo ricorda nella riga
«Esportato il…» quando il mese contiene il cambio. La regola europea (dal 1996) è scritta nel
programma, `calendario.cambio_ora` e `calendario.minuti_veri`, senza dipendere dal fuso orario
di Windows; `prove_18.py` la confronta con il fuso di Roma di Python.
Sotto ogni ruolo la riga **Copertura** dice quanti per turno quel giorno (M2 P2 N1), in
rosso dove una copertura minima non è raggiunta.

**Persone** (*Turni → Persone*): cognome, nome, ruolo, qualifica, ore a settimana (36,
37:30 o 37,5), telefono, email, struttura (o tutte), note e *In servizio*. **Aggiungi i
medici dell'agenda** crea una persona per ogni medico attivo che non ce l'ha, già
collegata all'agenda. Una persona con turni non si elimina: si toglie *In servizio*.

**Tipi di turno** (*Turni → Tipi di turno*): codice (da una a quattro lettere o cifre),
nome, categoria (lavoro, reperibilità, riposo, assenza), orario, pausa e colore; il colore
del testo, blu scuro o bianco, lo sceglie il programma per il contrasto. Si comincia con
M 7–14, P 14–21, N 21–7, G 8–17 con un'ora di pausa, RE 20–8, SN, R, F, MA e PE. Cambiando
l'orario di un tipo i turni già messi tengono il loro; un tipo già usato non si elimina,
smette di comparire fra quelli da mettere. **Coperture minime**: per ruolo, tipo di turno,
giorni della settimana ed eventualmente area, quante persone servono almeno.

**Strumenti**, in alto a destra:

- *Schema a rotazione…*: una sequenza come M M P P N SN R R (un trattino è un giorno vuoto)
  ripetuta nel periodo per le persone scelte, ognuna sfasata di qualche giorno; l'anteprima
  mostra i primi 14 giorni delle prime sei persone; le celle già piene restano, a meno di
  *Sostituisci*; al massimo 120 giorni alla volta. Scelto prima un gruppo di celle nella
  griglia, lo schema si apre con quelle persone e quei giorni.
- *Copia la settimana prima*: gli stessi turni, nelle celle ancora vuote.
- *Stampa*: A4 orizzontale, con la legenda dei codici.
- *Scarica in Excel*: il mese con i colori e i totali, e un foglio *Elenco* con un turno
  per riga, per le paghe.

I filtri *ruolo* e *area* valgono per le tre viste e per l'Excel (riposi e assenze restano
sempre). Con più strutture, una persona di una struttura compare solo lì; senza struttura,
in tutte.

**Oggi.** Se il personale è stato inserito, la pagina Oggi ha **In servizio oggi**: per
ruolo chi lavora oggi, anche chi fa la notte cominciata ieri (*da ieri*), con un punto
verde per chi è al lavoro in quel momento.

Dentro: `personale.py` (regole, conti, pagine, Excel), le tabelle `personale`,
`tipi_turno`, `turni_personale` e `coperture_minime` (schema 9), le pagine
`templates/personale_*.html` e `static/turni.js`. Ogni modifica dalla pagina è una
richiesta `POST /personale/turni/cambia` in JSON (*metti*, *aggiungi*, *togli*,
*ripristina*) che risponde con le celle, i totali e la copertura da ridisegnare e con lo
stato di prima delle celle cambiate: è quello che *Annulla* rimanda indietro (*ripristina*
è tutto o niente: se un turno di prima non sta più, non cambia niente e lo dice). Le
richieste della pagina passano da una coda, una alla volta, così le risposte arrivano in
ordine. Le icone delle pagine dei turni sono di Lucide (licenza ISC), scritte dentro la
pagina, senza niente da internet (`templates/_icone.html`, licenze in
`static/icone/LICENZE.txt`).

## Dove si fa

Menu **Dove si fa** (tasto **D**, dalla 1.9): in quale struttura del gruppo si fa una
prestazione, per indirizzarci il paziente quando qui non si fa (o non c'è posto).

**La ricerca.** Si scrive la prestazione come la dice il paziente: «risonanza ginocchio»,
«tac torace», «eco addome», «holter», «cardiologo». I risultati arrivano mentre si scrive,
senza ricaricare la pagina. Ogni parola scritta deve trovarsi all'inizio di una parola del
nome, dei sinonimi del database o della branca, senza badare a maiuscole e accenti; le
parole come «di», «con», «la» non contano. Valgono anche:

- le sigle d'uso: RM o RMN e risonanza, TC e TAC, RX, lastra e radiografia, eco ed
  ecografia, ECG, EEG, EMG, MOC e densitometria, EGDS e gastroscopia, mdc e contrasto,
  doppler; colonna e schiena (rachide), lombare (lombo-sacrale), testa (cranio, encefalo);
- singolare e plurale: «ginocchio» e «ginocchia», «mano» e «mani», «rene» e «reni»;
- le parole con il trattino anche unite: «lombo-sacrale» e «lombosacrale»;
- gli specialisti: «dentista», «oculista», «nutrizionista», «otorino»; chi scrive il nome
  di uno specialista («cardiologo», «ortopedico») trova per prima la visita;
- una parola scritta male si corregge da sola: *Nessuna prestazione con «ecocardiogrma»:
  ecco quelle con «ecocardiogramma»*.

*Tutte le branche* restringe la ricerca a una branca. Senza ricerca la pagina mostra
l'elenco delle branche (un clic per vederne le prestazioni), le strutture con città e
numero di prestazioni, e gli ultimi pazienti indirizzati. Le frecce passano dal campo alle
strutture dei risultati e da una struttura all'altra; Esc nel campo lo svuota.

**I risultati.** Per ogni prestazione: nome, branca, sinonimi e le strutture dove si fa,
ognuna con il suo colore e la città. *qui* è questa struttura; *da confermare* (bordo
tratteggiato) vuol dire che il database non ne è sicuro (nella nota di quella struttura c'è
«da confermare» o «da verificare»): passandoci sopra si legge la nota. Se la prestazione è
anche nel listino di questo gestionale, sopra i risultati c'è **Si fa anche qui**, con il
collegamento per prenotarla (con il paziente, se è stato scelto). Al massimo 60 risultati:
una parola in più restringe la ricerca.

**La scheda della struttura.** Un clic (o Invio) sulla struttura apre la sua scheda, a
destra; la pagina si stringe per lasciarle posto, Esc o la × la chiudono e si torna al
risultato. Dentro: la prestazione (con l'avviso se è da confermare o se lì non si fa),
indirizzo con *mappa* (Google Maps: serve internet), telefoni ed email con *copia*,
prenotazione online, orari, come si prenota, le note per la segreteria; se mancano i
recapiti, il collegamento per scriverli. Sotto, il **messaggio per il paziente**, già
scritto con la prestazione e i recapiti e firmato con il nome della struttura, che si può
cambiare: *Copia* (negli appunti, si incolla con Ctrl+V), *WhatsApp* (WhatsApp Web o
l'app, con il testo già scritto), *Email* (il programma della posta, con oggetto e testo),
*Stampa* (un foglio A4 da dare allo sportello). WhatsApp ed email mandano il testo com'è
nella casella in quel momento. L'indirizzo della pagina segue la ricerca e la scheda
aperta: ricaricando si ritrova tutto.

**Per un paziente.** Scegliendo il paziente nella pagina (*Per un paziente in
anagrafica?*) o arrivando dalla sua scheda (*Dove si fa una prestazione*), il messaggio
comincia con il suo nome, WhatsApp va al suo cellulare (anche se è il secondo numero) e
l'email al suo indirizzo. Senza cellulare o senza email si sceglie a chi mandarlo.

**Il registro dei pazienti indirizzati.** *Segna come indirizzato* (al telefono o a voce,
allo sportello) lo scrive nel registro; WhatsApp, Email e Stampa si segnano da sole, una
volta per scheda aperta, e l'avviso in basso ha *Annulla* se non serviva. *Pazienti
indirizzati* (in alto nella pagina) mostra un mese per volta, con i conti per struttura,
*Togli* e lo scaricamento in Excel; le **Statistiche** hanno *Indirizzati alle altre
strutture*, anche nel loro Excel. Nel registro nomi del paziente, della prestazione e della
struttura sono copiati: resta leggibile anche dopo una versione nuova del database o una
scheda eliminata; unendo due schede dello stesso paziente le righe passano a quella che
resta.

**Il database delle prestazioni** (*Configura → Strutture del gruppo*) è il file Excel del
gruppo. Un foglio con l'intestazione **Branca** e **Prestazione** e, se ci sono,
**Sinonimi** (le altre parole con cui si chiede, separate da virgole) e **Note**; poi una
colonna per ogni struttura, con il suo nome in intestazione e una **X** dove la prestazione
si fa (valgono anche x, Sì, 1, ✓). L'intestazione può stare sotto qualche riga di titolo.
Se i fogli sono più d'uno vale quello con «database» nel nome, altrimenti il primo con
Branca e Prestazione: gli altri (riepiloghi, fogli per struttura, regole) si saltano. Una
colonna con altro oltre alle X si salta con un avviso (Codice, Tariffa e simili senza
avviso); le righe vuote o senza nome si saltano, una prestazione scritta due volte diventa
una. Nelle **note**, un pezzo che comincia con il nome o la sigla di una struttura (le
iniziali: «CN: …» per *Centro Nord*) va a quella struttura, se la prestazione lì si fa; più
pezzi si separano con il punto e virgola; con «da confermare» o «da verificare» la
prestazione in quella struttura è *da confermare*. Il resto della nota resta sulla
prestazione e si vede nei risultati. Facoltativo: un foglio **Strutture** con la colonna
**Struttura** (lo stesso nome delle colonne) e i recapiti (Indirizzo, Città, Telefono,
Altro telefono, Email, Prenotazione online, Orari, Come si prenota, Note), che riempie i
recapiti che nel programma mancano.

Caricando il file si vede prima **cosa cambia**: quante prestazioni, branche e strutture,
le prestazioni nuove, quelle tolte e quelle cambiate di branca, le strutture nuove o
sparite, gli avvisi. *Importa* fa una copia di sicurezza (*prima del database
prestazioni*) e porta tutto nel programma; se la copia non riesce, non cambia niente. Per
una **versione nuova** del database si carica il file nuovo allo stesso modo: le
prestazioni con lo stesso nome restano le stesse (anche per il registro), quelle tolte
spariscono dalla ricerca, i recapiti scritti nel programma restano. Una struttura che non
c'è più nel file resta, con i suoi recapiti ma senza prestazioni, finché non torna. Se nel
file una struttura cambia nome, per il programma è una struttura nuova: i recapiti si
riscrivono.

**Recapiti** di ogni struttura: indirizzo e città, telefono (quello per prenotare) e altro
telefono, email, prenotazione online (un indirizzo web completo, https://…), orari, come
si prenota (va nel messaggio al paziente), note per la segreteria (non vanno nel messaggio)
e un nome breve per le etichette. *È una struttura di questo gestionale?*: una struttura
del database con lo stesso nome di una del gestionale lo è da sola alla prima importazione;
altrimenti si sceglie qui, e nei risultati porta il segno *qui*. Togliendo *Compare nelle
ricerche di Dove si fa* la struttura non viene più proposta, senza cancellare niente.

Il file vero del gruppo non è dentro il programma: si carica dalla pagina, una volta, e di
nuovo a ogni versione.

Dentro: `dovesifa.py` (lettura del file, importazione, ricerca con il suo indice, scheda
della struttura e messaggio, registro, pagine), le tabelle `strutture_gruppo`, `catalogo`,
`catalogo_sedi` e `indirizzati` (schema 10), le pagine `templates/dove*.html`,
`templates/_dove_risultati.html` e `templates/_dove_scheda.html` e `static/dove.js`. I
risultati e la scheda sono gli stessi modelli per la pagina intera e per i pezzi che la
pagina chiede mentre si scrive (`/dove-si-fa/risultati` e `/dove-si-fa/scheda/<id>`): il
disegno è uno solo, e i dati vi arrivano già codificati. La ricerca prepara una volta
l'indice delle prestazioni e lo rifà solo quando il catalogo cambia (importazione o
recapiti: impostazione `catalogo_versione`); su 1200 prestazioni risponde in pochi
millesimi di secondo. `strumenti/catalogo_prova.py` scrive un database inventato, fatto
come quello vero, per la prova (`strumenti/demo.py`) e per le prove automatiche.

## Sala operatoria

Un **intervento** è un appuntamento in una stanza di tipo *Sala operatoria* (il tipo si
sceglie nella scheda della stanza). Il menu **Sala** compare quando ce n'è almeno una.

- **Degenza**: nel modulo dell'appuntamento, per le sale, *Day hospital*, *Una notte* o
  *Ricovero* con il numero di notti. L'importazione legge la colonna DEGENZA (DH, NOTTE,
  RO, "2 notti"); un valore che non si capisce, come "?", va nelle note.
- **Checklist pre-operatoria**: nell'appuntamento e nella pagina *Sala*, caselle che si
  salvano da sole con data e ora. Voci predefinite: esami pre-operatori, consenso firmato,
  anestesista confermato, preparazione consegnata, acconto versato; si cambiano in
  *Impostazioni → Checklist pre-operatoria* (al massimo dieci, vuoto = nessuna). Nella
  griglia ogni intervento mostra quante ne mancano (passandoci sopra, quali); il giorno
  prima arriva la notifica degli interventi con la checklist da completare.
- **Pagina Sala**: gli interventi del giorno o dei prossimi sette, con sala, paziente,
  chirurgo, anestesista (dal campo in più *Anestesista* della prestazione), degenza e
  checklist; in testa chi è in sala, chi opera di solito quel giorno ed è libero, chi è
  assente.
- **Lista operatoria**: il foglio da stampare, una tabella per sala, con età e telefono
  del paziente, chirurgo, anestesista, degenza, note e cosa manca della checklist. Anche
  dalla riga *Sala operatoria* in cima alla giornata.
- **Posti letto**: nella scheda della struttura (*Nome, logo e colori*) si scrive quanti
  sono. La pagina conta, notte per notte per quattro settimane, gli interventi con una
  notte o un ricovero (la notte del 10 è quella fra il 10 e l'11), disdetti esclusi.
  Salvando un intervento che non trova letto compare un avviso; nelle due settimane
  seguenti una notte senza letti fa una notifica rossa.
- **Giorni dei chirurghi** (dalla pagina Sala): per ogni chirurgo i giorni della
  settimana in cui opera di solito, con accanto quante volte ha operato in quel giorno
  nelle ultime dodici settimane e nelle prossime otto. *Proponi dagli interventi* spunta
  i giorni con almeno due interventi; si controlla e si salva. Salvando un intervento in
  un altro giorno, il programma lo fa notare.
- **Stampa e scarica** (dalla 1.12.8, nella pagina Sala e nei posti letto): la pianificazione delle sale operatorie
  del mese di quella data, in Excel compilato, in PDF e il modello vuoto; dalla 1.12.9 anche del giorno e della
  settimana, in Excel e in PDF (vedi *Ambulatori*, *Pianificazione mensile sale operatorie*). A 1280, 1200, 1100 e
  1024 px il bottone va a capo, all'inizio della riga, e la tendina, allineata al suo bordo destro, finiva per metà
  sotto il menu a sinistra (revisione del 28/11): ora `gestionale.js` (`dentro`, anche quando la tendina si apre
  passandoci sopra o con il fuoco) sposta ogni tendina dei comandi della pagina a destra del menu, se il menu sta a
  sinistra (sotto i 600 px è una riga in alto e conta il bordo dello schermo, come nella 1.12.8, che ha il menu in
  alto). Con sette voci larghe 260 px la tendina era alta 630 px e a 1366×657 le ultime uscivano dallo schermo: ora è
  larga quanto il testo più lungo (`.tendina.larga` in `stile.css`), due righe per voce, 376 px in tutto.
  `prove_tendine_browser.py` la apre a 1280×657 e a 1024×657, nella Sala e nei Posti letto. Con la sola tastiera: Tab
  fino al bottone, Invio (o la freccia giù) apre, la freccia giù va sulla prima voce, Esc chiude e rimette il fuoco sul
  bottone, Invio su una voce scarica; dalla revisione del 29/11 la freccia giù riapre la tendina anche subito dopo Esc
  (prima restava chiusa). Il pannello degli avvisi non le si apre sopra da solo (vedi *Cose da fare, notifiche e
  tasti*).

## Riepilogo del mese per medico

Da **Statistiche → Riepilogo del mese per medico**: un foglio per medico con gli
appuntamenti del mese, quanti arrivati, prenotati, non presentati e disdetti, per
prestazione, importi previsti e incassati. Si stampa (un medico per pagina), si scarica
in Excel (un foglio di riepilogo e uno per medico) o, se il medico ha l'email, si manda
con il messaggio già scritto. Si può scegliere un medico solo e, con più sedi, la
struttura.

## Cruscotto online

Dalla 1.12.11. I numeri del gruppo, struttura per struttura, in una pagina da aprire anche fuori dalla clinica: vanno
su GitHub, un sito di fuori, chiusi a chiave, e li apre solo chi ha il collegamento. Si accende da *Configura →
Cruscotto online*: finché nessuno lo accende, dal PC non esce niente. Per chi lo usa c'è la guida «I numeri del gruppo
sul telefono».

**Che cosa c'è nella pagina.** Cinque viste, per tutte le strutture insieme o per una sola:

- **Oggi**: gli appuntamenti per stato, quelli da confermare del prossimo giorno, le mezze giornate senza medico da oggi
  a 7 giorni dopo e, giorno per giorno, le visite delle ultime settimane;
- **Settimana** e **Mese**, fino a ieri, **Settimana scorsa** e **Mese scorso**: si preme uno dei numeri in alto e sotto
  si vede la sua linea, gli ultimi 13 mesi e, più chiari, quelli di un anno prima (in *Settimana* e *Settimana scorsa*,
  e finché ci sono meno di 6 mesi di numeri, le ultime 13 settimane da sole). Poi la crescita struttura per struttura,
  mese per mese, giorno per giorno, gli altri numeri, come hanno pagato e le stanze.

Chi ha il collegamento del Reparto non vede gli incassi. L'aspetto, chiaro o scuro, è quello del dispositivo; sul PC si
cambia in fondo al menu. «Come si contano», in fondo alla pagina, spiega ogni numero.

**Come si legge la crescita.** Si confrontano gli stessi giorni. *Oggi*: con lo stesso giorno della settimana prima.
*Settimana* e *Settimana scorsa*: con la settimana prima e con 52 settimane prima. *Mese*: con il mese prima e con un
anno prima. *Mese scorso*, che è finito: con tutto il mese prima e con lo stesso mese di un anno prima.

Verde è meglio, rosso è peggio, grigio cambia poco. Il colore guarda la media per giorno aperto: un mese con meno giorni
di lavoro può avere un −7% in grigio, e la frase in alto dice «con meno giorni aperti cala Centro Nord».

- **«—»**: manca un confronto giusto. Nei giorni con cui si confronta la struttura non lavorava ancora con il programma,
  o aveva cominciato a metà mese, o era chiusa; oppure quel numero era zero. Tutte le strutture insieme si confrontano
  solo se nei due periodi hanno lavorato le stesse: una riga dice chi manca.
- **Gli incassi di tutte insieme** sono la somma delle sole strutture che segnano i pagamenti; accanto alle altre c'è
  «—», non zero. Se ne ha una che in quel periodo non ha aperto (un bonifico arrivato dopo), sono nel totale ma non si
  confrontano, e una riga lo dice.
- **Le visite** sono gli appuntamenti con l'arrivo segnato: se quelli passati non si segnano, sembrano calare. Si
  segnano da *Chiusura* (vedi *La giornata*).

**Quando i dati non arrivano.** Da acceso il programma manda i numeri ogni mezz'ora, nei giorni in cui la struttura è
aperta o ha appuntamenti, da mezz'ora prima dell'apertura a mezz'ora dopo la chiusura. Se mancano, la pagina su internet
lo dice, in *Oggi* con un'etichetta sotto il nome della struttura, o con una nota in alto:

- **«in ritardo: dati delle 10:30»** (giallo chiaro): i dati attesi mancano da più di un quarto d'ora. I numeri restano
  nei totali di tutte le strutture insieme. Si aspetta: il programma riprova da solo.
- **«ferma dalle 10:30»** (rosso, e in alto «Centro Nord non manda dalle 10:30»): i dati attesi mancano da più di due
  ore. I numeri delle 10:30 si vedono, ma non sono nei totali. Si guarda che il PC del programma (uno solo, per tutte le
  strutture) sia acceso e il programma aperto. Poi, su quel PC, si apre *Configura → Cruscotto online*: in alto c'è
  scritto se è spento o che cosa ferma gli invii; il perché degli altri errori è in fondo, in *Ultimi invii*. Sistemato
  quello, o se non c'è nessun errore, si preme *Manda adesso* e, nella pagina, *Aggiorna*: può volerci qualche minuto.
- **«dati non validi: non li mostro»** (rosso): i numeri della struttura non passano i controlli della pagina. Non si
  vedono e non sono nei totali. Si avvisa Giovanni.
- **«giornata finita · ultimi dati delle 20:30»** (grigio): per oggi la struttura non manda più. Se l'ora è mezz'ora
  dopo la chiusura va bene così. Se è prima, il PC è stato spento presto o gli ultimi invii non sono riusciti: quei
  numeri arrivano con il primo invio del prossimo giorno di lavoro, fra i giorni passati.
- **«nessun dato di oggi»**: oggi non è ancora arrivato niente, e la struttura non è nei totali. La notte, la domenica e
  nei giorni chiusi è normale. Con «primo invio atteso alle 7:30» o «in ritardo» si aspetta; con «ferma dalle 20:30 del
  10/12» (il giorno dell'ultimo invio) si fa come per «ferma».
- **«non riesco a leggere i dati: riprovo tra poco»** (rosso): non risponde internet, di solito quello di chi guarda. La
  pagina riprova da sola e intanto lascia gli ultimi numeri letti. Se la struttura manda non può saperlo: al posto di
  «ferma» c'è «dati delle 10:30».
- **«carico i dati…»** al posto dei numeri, quando si riprende in mano il telefono dopo qualche ora: la pagina legge
  quelli nuovi, e non mostra i vecchi come se fossero buoni.
- **«settimana e mese fermi a 10/12»**: mancano i numeri dei giorni passati, che partono una volta al giorno. Si fa come
  per «ferma».
- **«in attesa di dati più nuovi di quelli delle 10:30»**: internet ha dato una copia vecchia. Si aspetta qualche
  minuto.
- **«l'ora di questi dati è nel futuro…»**: è sbagliato l'orologio di chi guarda, o del PC che manda. Si corregge l'ora.

**Che cosa esce dal PC.** Solo i numeri di una lista chiusa, con il nome della struttura:

- ogni mezz'ora: gli appuntamenti di oggi per stato, quelli da confermare, le mezze giornate senza medico, e tre orari:
  quando sono stati fatti i numeri, quando parte il prossimo invio, quando finisce la giornata della struttura;
- una volta al giorno:
  - di ogni giorno, dal primo del mese scorso a ieri: gli appuntamenti per stato;
  - di ogni mese (gli ultimi 26, con quello in corso) e di ogni settimana (le ultime 13): gli appuntamenti per stato, i
    giorni aperti, i minuti di turno e quelli occupati;
  - dei quattro periodi, e degli stessi giorni del periodo prima e di un anno prima: le stesse cose e le mezze giornate,
    anche stanza per stanza, e gli interventi di sala;
  - solo per la Direzione: quanto è stato incassato e in quanti pagamenti, **giorno per giorno** e per ogni settimana,
    mese e periodo; nei quattro periodi anche con quale modo di pagamento.

Non escono mai nomi e dati dei pazienti, nomi dei medici, nomi veri delle stanze (sono «Stanza 1», «Stanza 2»…), testi
liberi, orari delle singole visite, incassi di oggi. Un numero piccolo può però dire qualcosa a chi sa già chi è venuto:
un solo pagamento in un giorno è quanto ha pagato quella persona. Per questo i collegamenti si danno a pochi (i rischi
sono nella sezione 9 del progetto `2026-12-13-cruscotto-fhir-design.md`).

**Configura → Cruscotto online:**

- **Accendere**: si scrivono il nome dell'organizzazione GitHub (lo spazio su internet dove vanno i numeri) e il
  permesso (il codice che lascia scrivere lì): li dà Giovanni. Poi *Salva* e *Accendi*; il primo invio parte al prossimo
  orario, o subito con *Manda adesso*. «Vedi cosa viene mandato» mostra tutto quello che esce.
- **Mostra il collegamento**, dopo il primo invio riuscito, dà l'indirizzo con la chiave dentro e il suo QR. I
  collegamenti sono due, ognuno con il suo pulsante: quello della **Direzione** mostra anche gli incassi, quello del
  **Reparto** no. Chi ne ha uno vede i numeri: si dà solo di persona, mai per email o chat; anche la foto del QR è una
  chiave. Su un foglio stampato dalla pagina la chiave non c'è.
- **Cambia la chiave**, se un collegamento è in mano a chi non deve averlo: quello di prima non apre più i dati nuovi
  (chi ha tenuto una copia di quelli vecchi li apre ancora). A chi lo usava e può vedere i numeri si dà quello nuovo, di
  persona.
- **Spegni** ferma gli invii, ma i dati già mandati restano su internet: chi ha un collegamento li vede ancora. Per
  toglierli c'è **Togli i dati da internet**: li toglie da GitHub, che per un po' può tenerne una copia chiusa a chiave,
  e spegne. Si fa anche **prima di cambiare organizzazione**, e si aspetta che in *Ultimi invii*, in fondo alla pagina,
  ci sia «dati tolti da internet»: se no restano in quella di prima.
- Il permesso e le chiavi si leggono solo su quel PC e con quell'utente di Windows: altrove si incolla un permesso nuovo
  e si cambiano le chiavi.
- Una **copia di sicurezza rimessa** (dalla 1.12.11) non cambia il cruscotto: chiavi, permesso e accensione restano quelli
  di adesso, se no una chiave appena cambiata tornerebbe a funzionare e i dati tolti da internet ripartirebbero. Dopo
  una riparazione del database, o su un PC dove il cruscotto non c'era ancora, com'era non si sa: si spegne e lo dice.
- Un errore che ferma gli invii e, da acceso, il permesso che scade entro 30 giorni si vedono anche nelle notifiche.

**Sul PC del programma**, e solo lì, la stessa pagina si apre anche a cruscotto spento:
`http://127.0.0.1:5000/cruscotto-online/` per la Direzione, con in fondo `?pubblico=reparto` per il Reparto, o con
`dati/oggi.json`, `dati/storico-direzione.json` e `dati/storico-reparto.json` per i numeri da soli.

**Le prove**: `prove_cruscotto_online.py` (i numeri), `prove_cruscotto_invio.py` (chiavi, invio a un GitHub finto e
*Configura*) e, nel browser, `prove_cruscotto_online_browser.py` (la pagina). Questa vuole il gestionale di prova in ora
italiana: su Windows basta il PC in ora italiana, su Linux si avvia con
`TZ=Europe/Rome python strumenti/demo.py --porta N`. Gli esempi su cui programma e pagina devono dare la stessa risposta
(`strumenti/cruscotto_vettori.json`) non si cambiano a mano: si cambia il generatore e si rilancia
`python strumenti/genera_cruscotto_vettori.py strumenti/cruscotto_vettori.json`.

Sull'eseguibile, con il Python di Windows: `strumenti/prova_cruscotto_installato.py` (spento e acceso, un invio senza
internet, permesso e chiavi protetti da Windows, niente di segreto nel registro, le chiavi di un altro PC).

**La pagina su internet** è fatta con gli stessi file di quella del programma: `python strumenti/pagina_cruscotto.py
CARTELLA` li copia in una cartella nuova, con le licenze. Non pubblica niente: su GitHub li carica a mano chi pubblica.

## Cose da fare, notifiche e tasti

- **Da fare** (menu, e "Ricordami di…" nella scheda paziente e nell'appuntamento):
  richiamare, sollecitare, ordinare, con il giorno.
- **Avvisi** (fino alla tappa 3 della 1.13 le notifiche a scomparsa in basso a destra; ora la
  campanella nella barra in alto, con il numero degli avvisi, rosso se fra loro ce n'è uno
  rosso): le cose da fare di oggi e quelle rimaste indietro (con *Fatto* e *Domani*), le
  conferme del prossimo giorno di lavoro, le giornate da chiudere, dopo le 18 la giornata di
  oggi, un backup che non va, i messaggi ai pazienti non partiti. Il pannello «Avvisi» si
  apre con un clic sulla campanella, o da solo quando c'è un avviso nuovo (per quelli già
  visti al più una volta ogni due ore), e allora si richiude da solo dopo 15 secondi (resta
  se ci si passa sopra). Non si apre da solo sopra una tendina dei comandi aperta (per
  esempio «Stampa e scarica»): aspetta che si chiuda; e aperto da solo lascia il posto a una
  tendina che si apre (revisione del 29/11). Chiuso con la ×, *Fatto* o *Domani*, un avviso
  non torna finché la scheda del browser resta aperta. Le notifiche sono per la segreteria: ai pazienti
  scrivono solo le email e i promemoria di *Email e WhatsApp ai pazienti*, se accesi.
- **Ricerca rapida** nel menu: un paziente per cognome o telefono, un medico (apre la sua
  settimana), un giorno ("oggi", "domani", "lunedì", "24/9", "24 settembre") o, dalla 1.9,
  una prestazione con le strutture dove si fa (apre *Dove si fa*).
- **Tasti** (fuori dai campi di testo): `/` cerca, `←` `→` giorno prima e dopo, `T`
  oggi, `N` nuovo appuntamento, `G` `E` `C` griglia, elenco e conferme, `D` Dove si fa, `?`
  l'elenco dei tasti. In un modulo, **Ctrl+Invio** salva.

## Autoriparazione

Dalla 1.11 il programma si accorge da solo dei guasti più comuni e li ripara, senza perdere dati e
dicendo cosa ha fatto. Chi lo usa non è un tecnico: quando qualcosa si blocca può solo cliccare di
nuovo l'icona, e quel clic deve bastare. Tutto sta in `autoripara.py` (senza Flask: lo usa l'avvio,
prima che il server esista); le prove sono `prove_autoriparazione.py`.

**Un gestionale solo.** Il primo che parte tiene un lucchetto sul file `gestionale.lock` (lo toglie
Windows quando il programma si chiude, anche se si chiude male) e scrive in `gestionale.pid` il suo
processo, la porta e la fase (`avvio`, poi `in servizio`). Il secondo clic chiede a `/salute` del
primo se risponde (due tentativi da 15 secondi): se sì apre solo la pagina; se il primo sta ancora
partendo (fase `avvio`) o riparando (fase `riparazione`), da meno di 10 minuti, aspetta e apre la
pagina. Il custode scrive un battito in `gestionale.pid` a ogni giro (30 secondi): un gestionale che
non risponde alle pagine ma batte è occupato (salvataggi in coda, una riparazione lunga), non
bloccato, e il secondo clic lo aspetta fino a due minuti e mezzo; uno che non batte da 90 secondi, o
che risponde ma ha tutti i fili fermi su una pagina da più di due minuti, si chiude (`taskkill /F`,
senza `/T`: il browser aperto dal gestionale è un suo «figlio» e si chiuderebbe anche lui) e il
nuovo parte al suo posto. Un processo si chiude solo se è lo stesso eseguibile, con il percorso intero, ed è
partito prima che il file fosse scritto (un numero di processo riusato da un programma nato dopo
non è il gestionale): un programma che non è il gestionale non si chiude mai. Se la porta 5000 è presa da un altro programma, o Windows non la
lascia usare (Hyper-V e WSL si riservano intere fasce di porte), il gestionale si apre su una delle
porte 5001-5009 e lo scrive nel diario. Il server lega da sé la porta, senza `SO_REUSEADDR` su
Windows: con quell'opzione (che waitress mette sempre) Windows lascia legare una porta già usata da
un altro programma, e la porta occupata non darebbe errore. Prima di aprire il browser il server è
già in ascolto. Se il programma non parte proprio, apre nel browser la pagina
`avvio-non-riuscito.html` (accanto al database) che lo dice in parole semplici.

**Il database, all'avvio.** Prima di aprirlo si controlla (`PRAGMA quick_check`, il file che
comincia con «SQLite format 3»):
- integro, o con il giornale di un salvataggio interrotto: niente da fare (il giornale lo rimette
  SQLite aprendolo, anche con la testa del file scritta a metà);
- occupato da un altro programma (`BACKUP.bat`, un antivirus): non è un guasto, non si tocca;
- mancante o vuoto (zero byte) ma con copie di sicurezza: si rimette la più recente che passa il
  controllo completo (le «prima del ripristino» per ultime: sono lo stato che qualcuno ha scelto di
  lasciare), e si dice da che ora ricontrollare. Senza copie è il primo avvio: database nuovo;
- danneggiato: il file (con il suo giornale) si copia così com'è in `backup\danneggiati`, poi si
  prova a rifarlo senza perdere niente: `VACUUM INTO`, poi `REINDEX` su una copia, poi la copia
  tabella per tabella con gli indici rifatti dai dati. «Senza perdere niente» si dice solo se il
  controllo di SQLite trovava guasti solo negli indici: una pagina «mai usata» che contiene delle
  righe (una scrittura persa quando è saltata la corrente: la pagina interna torna com'era e le
  righe più recenti restano fuori dall'albero) sono righe perse, anche se la ricostruzione riesce.
  Allora si rimette l'ultima copia buona (il recupero parziale resta da parte) e si dice da che ora
  ricontrollare; senza copie si tiene il recupero parziale (avviso rosso: chiamare l'assistenza).
  `VACUUM INTO` da solo non basta per un indice rovinato: copia gli indici così come sono
  (l'ottimizzazione «xfer» di SQLite) e si ferma anche lui. Le copie si aprono in sola lettura e si
  controllano prima di rimetterle: una copia sparita nel frattempo non si crea vuota.

Le copie si cercano nella cartella scelta nelle impostazioni e in quella accanto al database; la
cartella scelta è scritta anche nel diario, per trovarla quando il database non si legge. Dopo una
riparazione `aggiorna_database` porta la copia alla versione del programma, come dopo un
ripristino. All'avvio si tolgono anche gli avanzi di lavori interrotti (copie `.parziale`, cartelle
`riparazione-…`).

**Il custode**, un thread che si sveglia ogni minuto:
- i lavori in sottofondo (copie di sicurezza, email e WhatsApp, controllo degli aggiornamenti), se
  si sono fermati, li fa ripartire;
- ogni mezz'ora, e subito dopo un errore «malformed» in una pagina (allora con il controllo
  completo: quello veloce non vede un indice che non corrisponde più ai dati), controlla il
  database; se è danneggiato lo ripara con i salvataggi fermi (`LUCCHETTO`): la copia buona si scrive dentro il
  file aperto con l'API di backup di SQLite (su Windows un file aperto non si sostituisce), e solo se
  il file è troppo rovinato per riceverla si sostituisce il file;
- controlla lo spazio sul disco: sotto i 300 MB lo dice;
- **riavvia il programma** se mancano i suoi file (l'eseguibile si apre in una cartella temporanea
  di Windows, che la pulizia del disco può cancellare) o se è bloccato (tre pagine ferme da più di
  cinque minuti, o una da mezz'ora): lascia il lucchetto, fa ripartire l'eseguibile fra due secondi
  con l'ambiente pulito (come per il Setup di «Aggiorna adesso») e si chiude. Mai durante un
  aggiornamento e mai più di tre volte in un'ora: alla quarta lo dice e lascia fare a chi c'è.

**Le copie di sicurezza** (in `backup.py`): oltre a quella del giorno, una copia «recente» ogni
due ore se il database è cambiato (se ne tengono le ultime tre): rimettendo una copia si perdono al
massimo due ore. Se la cartella scelta non si raggiunge (la chiavetta tolta, il NAS spento) la copia
del giorno si fa nella cartella accanto al database, e si riprova la cartella scelta a ogni giro. La
pagina delle impostazioni mostra e rimette le copie di tutte e due le cartelle. Una copia che non si
scrive non lascia il suo `.parziale`. Con l'orologio del PC indietro la copia appena fatta non si
cancella più (prima la rotazione la toglieva subito, ogni ora) e la pagina lo dice, insieme agli
altri avvisi; una copia con la data nel futuro non conta come l'ultima e si rimette per ultima. Il
ripristino dalle impostazioni funziona anche quando il database attuale è rovinato: la sua copia di
sicurezza non passerebbe il controllo, quindi si copia così com'è fra i danneggiati e si va avanti.
Il ripristino e «Aggiorna adesso» fanno la loro copia accanto al database se la cartella scelta non
si raggiunge. All'avvio si guarda solo la cartella accanto al database: una cartella di rete spenta
farebbe aspettare.

**La versione dello schema.** Se la riga `versione_schema` manca (un recupero che l'ha persa), la
versione si ricava da tabelle e colonne (la colonna `turni.passo` → 11, le tabelle di Dove si fa →
10, i tipi di turno → 9…) e la riga si riscrive. Prima diceva 1 o 2 guardando solo il logo, e
`_migra_a_3` avrebbe cambiato ogni «Confermato» in «Prenotato».

**Il registro** `gestionale.log` oltre i 5 MB diventa `gestionale.log.1` (fino al `.3`).

**Il diario** `autoriparazione.json`, accanto al database e non dentro (il database è proprio la
cosa che si ripara): le ultime 100 riparazioni, con quando, cosa e il dettaglio per l'assistenza.
Lo mostra *Impostazioni → Controllo del programma* (`/autoriparazione`: com'è adesso il database, le
copie, i lavori in sottofondo, lo spazio, la porta; *Controlla adesso* fa il controllo completo,
`integrity_check`), e la campanella avvisa per tre giorni (*Riparato da solo*, o in rosso se serve
l'assistenza).

**I file rovinati messi da parte** (dalla 1.12.1). La pagina dice quanti file ci sono in
`backup\danneggiati` e quanto occupano, e quanti sono da più di 90 giorni. Il bottone *Svuota i
file rovinati più vecchi di 90 giorni* (solo se ce ne sono, con una conferma) cancella quelli,
`autoripara.svuota_danneggiati`, e lo annota nel diario (senza campanella: l'ha chiesto chi usa il
programma, non è una riparazione); quelli più recenti restano sempre, perché possono servire
all'assistenza. Se un file non si lascia cancellare (aperto da un altro programma) la pagina lo dice,
invece di «niente da togliere». Il programma da solo non cancella mai niente lì dentro: la cartella
cresce finché qualcuno non la svuota da qui. La data di un file è quella nel suo nome
(`danneggiato-AAAA-MM-GG_HHMMSS.db`), per un file con un altro nome quella del file. Una pagina che si rompe mostra una spiegazione in parole semplici al posto
dell'errore del server (il disco pieno e il database occupato con il loro messaggio).

Per le prove: `GESTIONALE_PORTA` cambia la porta del programma (al PC della clinica non c'è: le
prove non toccano mai la 5000).

## Accesso dagli altri PC della rete

Dalla 1.12.10, richiesta di Giovanni del 22/11/2026: «dammi la possibilità di scegliere quale modulo rendere disponibile
sugli altri PC della rete in locale a quale utente e quale no». Tutto sta in `accessi.py`; la guida è *Far usare il
programma dagli altri PC* (gruppo Configurazione). Fatto sul ramo della 1.13 (22/11) e portato nella 1.12.10 senza il
menu nuovo: lì la pagina si apre solo dal bottone di *Impostazioni*, la riga di chi è entrato sta sotto il menu e il
menu resta intero (una voce di una parte non data porta alla pagina che dice a chi chiedere). Qui sotto com'è con la
cornice nuova.

**Per chi lo usa.** È spento di partenza: il PC della segreteria apre il programma da http://127.0.0.1:5000 come
sempre, senza password e con tutte le pagine, e con l'accesso spento le sue pagine sono quelle di prima, byte per byte.
Si accende dal PC della segreteria, *Configura → Aree e accessi* (l'ultima linguetta di Configura; c'è anche il
bottone in *Impostazioni*): la spunta «Gli altri PC della rete possono aprire il programma», la porta (5080 di partenza) e Salva. Da
quel momento il programma ascolta anche su tutte le schede di rete del PC, su quella porta, e la pagina dice
l'indirizzo da aprire negli altri PC (`http://NOME-DEL-PC:5080/`, o con i numeri del PC). La prima volta Windows chiede se
il programma può usare la rete: «Reti private» sì, «Reti pubbliche» no, «Consenti accesso» (serve un amministratore);
la rete della clinica deve essere segnata «Privata» in Windows. Se la domanda non compare, la pagina dà il comando da
scrivere nel Prompt dei comandi come amministratore:

```
netsh advfirewall firewall add rule name="Gestionale Agende (rete della clinica)" dir=in action=allow protocol=TCP localport=5080 profile=private
netsh advfirewall firewall delete rule name="Gestionale Agende (rete della clinica)"
```

Poi gli utenti: uno per persona, con un nome e una password per il primo accesso (al primo accesso la persona ne
sceglie una sua: almeno 10 caratteri, non fra quelle che si indovinano subito, meglio una frase di tre o quattro
parole). Per ogni parte del programma (Agenda, Pazienti, Segreteria, Cassa, Sala operatoria, Turni, Ambulatori e
dashboard, Statistiche e report, Dove si fa, Email e WhatsApp, Anagrafiche, Guida e aiuto): «non disponibile», «solo
guardare» (si aprono le pagine e si scaricano i file, non si salva niente) o «guardare e modificare». Il Sistema
(aggiornamenti, copie e ripristino, controllo del programma, impostazioni, la casella email e WhatsApp, la pagina degli
accessi) resta sempre e solo sul PC della segreteria. Dall'altro PC si entra con nome e password; nella barra in alto
si vede con quale nome si è entrati, con «La mia password» ed «Esci», e il menu e le linguette mostrano solo le pagine
che quell'utente può aprire. Una parte non data risponde con una pagina in italiano che
dice a chi chiedere. Nel riquadro di ogni utente: le parti, «Può entrare» (togliendo la spunta esce subito da tutti i
PC), la password nuova se l'ha dimenticata, «Fai uscire», «Togli» (con la domanda). Chi sbaglia la password 5 volte da un
PC aspetta un quarto d'ora; un PC che sbaglia 30 volte con nomi qualsiasi aspetta un quarto d'ora per tutti i nomi;
«Sblocca» in *Tentativi sbagliati* (anche il PC). In fondo gli ultimi accessi e salvataggi dagli altri PC degli ultimi 7
giorni. Un utente ha al massimo 5 sessioni aperte (entrando la sesta, si chiude la più vecchia) e la sessione vale solo
dal PC da cui si è entrati: da un altro PC si rientra con nome e password. Dentro le parti, quello che è di un'altra
parte resta di quella: senza la Cassa niente importi, convenzioni e incassi (stampa e Excel del giorno, elenco,
chiusura); senza l'Agenda, in un'assenza o una chiusura solo il numero degli appuntamenti da spostare, senza nomi; la
ricerca dei pazienti (con telefono, email, codice fiscale) a chi ha i Pazienti o può prenotare (Agenda, Segreteria o Dove
si fa da modificare); con la sola Cassa si incassa anche con bonifico o con un importo scritto, dalla cassa del giorno;
con la Segreteria da modificare, nelle Conferme, «Confermato», «Disdetto» e «Manda» il promemoria. In *Statistiche e
report* ci sono anche nomi e telefoni dei pazienti, importi e incassi (riepilogo dei medici ed esportazioni): la pagina
lo dice accanto alla parte.

Il collegamento è in chiaro (http, non https): nome, password e dati passano senza protezione nella rete della clinica.
Va bene solo nella rete interna del personale, mai in una Wi-Fi aperta ai pazienti o da fuori; la protezione https,
con il portiere Caddy, è un passo successivo. Gli schermi della dashboard: con la spunta «Il Modo schermo… si apre senza
password» aprono `http://NOME-DEL-PC:5080/riepilogo-live?schermo=1` senza Caddy; se Caddy resta, nel suo Caddyfile
`127.0.0.1:5000` diventa `127.0.0.1:5080` (con l'accesso spento Caddy funziona come prima, verso la 5000).

**Come funziona dentro.**
- *Dalla rete* è una richiesta arrivata dalla presa della rete (`AscoltoRete`, un secondo server di waitress con fili
  suoi, acceso e spento a programma aperto: `MarcaRete` segna ogni richiesta), con un'intestazione di un portiere
  (X-Forwarded-For, Forwarded, X-Real-Ip, X-Forwarded-Host) o da un indirizzo non del PC. Per le intestazioni il server
  principale non le toglie più (`clear_untrusted_proxy_headers=False`). I limiti di waitress: moduli fino a 13 MB (oltre
  413 da waitress) su tutti e due i server; sul PC principale (`LIMITI_SERVER`) 20 collegamenti e un collegamento fermo
  da 30 secondi si chiude (mai uno con una richiesta in corso); sulla presa della rete (`LIMITI_RETE`) 100 collegamenti,
  10 secondi, e al massimo 12 aperti insieme dallo stesso indirizzo (`COLLEGAMENTI_PER_PC`, `canale_con_limite`: il
  tredicesimo si chiude subito; gli indirizzi del PC stesso, cioè un portiere, non contano). Così un PC solo, senza
  password, non tiene più occupati tutti i collegamenti con richieste mai finite.
- *La guardia* (`controlla_accesso`, prima di ogni richiesta): ogni pagina ha la sua area in `CENSIMENTO` (una che manca è
  rifiutata come il Sistema, e la prova cade); il Sistema mai; le parti del Sistema dentro le pagine di un'area
  (`SISTEMA_DENTRO`: i moduli della casella email e di WhatsApp di `/invii`) rispondono 403, e la pagina le nasconde
  (`{% if puo('sistema') %}`); «solo guardare» lascia passare solo GET e HEAD. Un modulo di una pagina può valere anche
  per un'altra area (`ANCHE_PER`: «Manda» il promemoria di `/invii/appuntamento` anche per la Segreteria, solo quello), e
  cambiare lo stato di un appuntamento vale per Agenda o Segreteria. La pianificazione delle sale (mese, settimana e
  giorno) è di Statistiche e report, e la sua tendina nella Sala c'è solo con quella parte; il cruscotto online è del
  Sistema. La ricerca dei pazienti (`RICERCA_PAZIENTI`) senza i
  Pazienti vuole Agenda, Segreteria o Dove si fa da modificare (`livello_ricerca_pazienti`); le pagine di chi guarda non
  hanno il campo (`puo_cercare_pazienti()` nei modelli), e Dove si fa non mostra il paziente dell'indirizzo. Il nome con
  cui si chiama il PC (Host):
  uno dei suoi nomi (`nomi_del_pc`, rifatti ogni minuto), uno scritto in «Altri nomi», o un indirizzo in numeri sulla
  porta della rete (il DNS rebinding passa sempre da un nome); l'origine dei moduli come sul PC.
- *Utenti e sessioni*: fra le impostazioni (`rete_utenti`, JSON con l'impronta della password di werkzeug: nessuna
  tabella nuova, lo schema resta il 12); le sessioni sul server (`sessioni-rete.json` accanto a `chiave-sessione`), così
  «Esci», «Fai uscire», la password cambiata e l'utente spento chiudono davvero, e dopo un riavvio chi era entrato
  resta dentro. Al massimo 5 sessioni per utente (`MASSIMO_SESSIONI`), il file riscritto al più ogni 3 secondi entrando
  (`SALVA_SESSIONI_OGNI`, poi un filo a parte lo scrive); la sessione ricorda da quale PC si è entrati e da un altro si
  chiude (nel registro «sessione usata da un altro PC»). La chiave dei cookie è casuale, una per installazione; la presa
  della rete non si accende con una chiave corta o con quella fissa di prima.
- *I tentativi* (`Tentativi`): 5 sbagliati per PC e nome, 30 per PC con nomi qualsiasi (`TENTATIVI_PC`), 20 per nome da
  qualsiasi PC con l'attesa che raddoppia. Il tentativo si conta prima di provare la password, sotto un lucchetto
  (`prenota`: tanti mandati insieme non ne fanno provare di più), le voci hanno un tetto e si sfoltiscono al più una volta
  al minuto, `bloccati()` fa un passaggio solo; a un PC bloccato si risponde subito, senza leggere il database.
- *Accendere e spegnere*: la porta si salva solo se l'ascolto parte (una porta occupata lascia quella di prima e lo
  dice: «già usata da un altro programma», o per Windows «riservata»); mai la 5000 né le 5001-5009. Dopo un ripristino
  e dopo una riparazione gli accessi restano quelli di prima (sotto, «Una copia rimessa…») e `applica` rimette l'ascolto
  come dicono. All'avvio (`all_avvio`, da
  `app.principale` dopo che il PC principale è in ascolto, dentro un try) con la porta ancora occupata si riprova ogni
  mezzo minuto per cinque minuti in un filo a parte, poi lo scrive in *Controllo del programma*: la rete non ferma mai
  l'avvio del PC principale.
- *La casella email*: la password salvata vale solo per il server, la porta, la sicurezza e il nome utente per cui è
  stata scritta; cambiato uno di questi senza riscriverla, si toglie con l'avviso (`invii.casella_cambiata`). Così
  nessuno, nemmeno dal PC, la può mandare a un altro server cambiando solo il server.
- *Il registro*: `accessi/accessi-AAAA-MM-GG.log` accanto al database, un file per giorno (più vecchi di 400 giorni si
  cancellano all'avvio), senza caratteri di controllo e senza « | » nei nomi; entrate, uscite, errori di password,
  ogni salvataggio, ogni rifiuto, e le schede, i documenti e gli Excel aperti. I tentativi sbagliati dallo stesso PC: al
  massimo una riga al minuto, con quanti erano (`annota_sbagliato`); la pagina legge solo la coda dei file
  (`coda_del_file`).
- *I file Excel caricati* (Importa da Excel, tariffari, strutture del gruppo): prima di aprirli si guarda quanto diventano
  scompattati (`comune.controlla_excel_compresso`: oltre 60 MB, o un pezzo grande compresso più di 100 volte, «file
  troppo grande» o «non sembra un foglio normale»); Importa da Excel legge in sola lettura, tenendo solo le righe che
  servono (`importa._leggi_foglio`, con il lettore dei fogli di openpyxl anche per le celle unite: dà le stesse righe di
  prima, e `prove_accessi.py` le confronta con la lettura di prima, copiata nella prova). Prima un file di 189 KB con
  milioni di celle portava il programma, uno solo anche per il PC della segreteria, oltre 1 GB di memoria.
- *Nella prova* (`prova.py`) l'accesso dagli altri PC si prova sulla 5085, mai sulla 5080 della clinica né sulle porte
  del programma vero e della prova, con un cookie suo; non si accende da solo all'avvio.
- *Mai «import app» da un modulo del programma* (revisione del 22/11, grave): nell'eseguibile, e con «python app.py»,
  app.py gira come «__main__». Il primo «from app import …» dentro accessi.py caricava una seconda copia di app.py, che
  rifaceva tutti i collega() con Sessione=None: da quel momento ogni pagina rispondeva 500, anche sul PC della
  segreteria (dopo la pagina «Aree e accessi», una richiesta del portiere o una da un altro PC). Le prove non lo vedevano
  perché avviavano il programma con «import app». Ora `accessi.installa(app, ses, LUCCHETTO, lambda: Sessione)` riceve
  quello che serve, come `viste.collega`; in più app.py, se gira come «__main__», si registra anche come «app»
  (`sys.modules`). `prove_accessi.py` controlla i sorgenti (`a_nessun_modulo_importa_app`: nessun modulo raggiunto
  dagli import di app.py, o di prova.py, importa il suo programma) e avvia il programma vero come «__main__»
  (`y_come_l_eseguibile`, e `AVVIO_VERO` con `runpy.run_path(..., run_name='__main__')`).
- *Una copia rimessa non riporta indietro gli accessi* (decisione del 22/11, piano/ESECUZIONE.md): utenti, password,
  parti, accensione e porta sono impostazioni di sicurezza, non dati della clinica. Dopo il ripristino dalle
  Impostazioni restano quelle di prima (`accessi.istantanea` prima, `accessi.rimetti` dopo, e il messaggio lo dice);
  dopo una riparazione (il custode, *Controllo del programma*, l'avvio) quelle del file `accessi-rete.json` accanto al
  database, fuori dalle copie, riscritto a ogni cambio (`accessi.ricorda`); senza il file la rete resta spenta finché la
  segreteria non controlla. In ogni altro momento vale il database (all'avvio il file si riscrive da lì).
- *Il firewall*: con «Annulla» o «No» alla domanda di Windows (e sempre se chi usa il PC non è amministratore) Windows
  crea regole che bloccano il programma, e una regola che blocca vince su quelle che permettono (documentazione di
  Microsoft): il solo «add rule … action=allow» non apriva niente. La pagina lo spiega e, in «Per l'assistenza», dà
  `netsh advfirewall firewall delete rule name=all program="<percorso del programma>"` (toglie tutte le sue regole, anche
  quelle che bloccano) e la regola per programma e porta, `profile=private,domain` (`accessi.comandi_firewall`, il
  percorso da `sys.executable`). Sotto «Acceso» la pagina dice l'ultima richiesta arrivata da un altro PC, o che non ne è
  arrivata nessuna (`AscoltoRete.ultimo_da_fuori`): con il firewall che blocca, prima diceva solo «Acceso». Il bottone che
  fa la regola con il consenso di Windows (UAC) non c'è ancora: si fa quando si può provare su un Windows vero.
- *Solo guardare*: nelle pagine che vanno alla rete ogni `<form method="post">` che l'utente non può salvare prende
  `data-solo-guardare` (`accessi.segna_moduli`, in `dopo_la_risposta`), e `gestionale.js` ne spegne campi e bottoni con
  la spiegazione e una riga in cima alla pagina; la guardia resta. Le caselle della checklist della Sala sono spente
  con `not puo_cambiare('sala')`, e un 403 di uno script mostra il motivo che dà il programma.
- *Le altre parti dentro le pagine (secondo giro)*: nella scheda del paziente cose da fare e lista d'attesa solo con la
  Segreteria; la ricerca dei pazienti dà l'anagrafica intera solo a chi ha Pazienti o Agenda (agli altri nome, nascita
  e telefono); prezzo di listino nella scheda della prestazione solo a chi può cambiare la Cassa, il tariffario del
  medico solo con la Cassa; gli appunti da confermare nella griglia e nell'elenco del giorno solo con la Segreteria; nelle
  tendine degli Ambulatori le esportazioni di Statistiche e report solo con quella parte. *Statistiche e report*
  (predefinito deciso, Giovanni può cambiarlo): nomi, telefoni ed email dei pazienti solo a chi ha anche Pazienti o
  Agenda, importi e incassi solo con la Cassa, nelle pagine e negli Excel (statistiche, riepilogo dei medici con la sua
  email già scritta, esportazione del giorno: `servizi.esporta_giorno(con_pazienti=)`, `cruscotto.togli_colonne`), con
  le colonne tolte e non vuote; sul PC tutto come prima.
- *La pagina*: spegnere l'accesso fa uscire tutti (le sessioni restano solo nei riavvii); il riquadro rosso di una porta
  solo se la rete deve essere accesa e non è in ascolto (l'errore della volta va nel messaggio); un nuovo utente
  rifiutato torna con quello che si era scritto, tranne la password, e il motivo accanto al modulo; le password date
  dalla segreteria si vedono mentre si scrivono; il rifiuto manda a *Configura → Aree e accessi* (`PERCORSO_PAGINA`:
  dall'unione con la tappa 2 è la linguetta; prima diceva *Configura → Impostazioni → Aree e accessi*); Caddy, i comandi del firewall e gli altri nomi
  del PC stanno in riquadri chiusi «Per l'assistenza»; gli utenti sono chiusi, con le parti in una riga; la barra
  «Entrato da un altro PC» ha il suo stile (`.v-utente-rete` in `veste.css`; dall'unione con la tappa 2 sta nella barra
  in alto).
- *Menu e accessi insieme* (dall'unione con la tappa 2, 22/11): `accessi.py` registra «Aree e accessi» come ultima
  linguetta di Configura (l'ottava, dopo l'unione con il cruscotto online; `menu.registra_sezioni` le dà la sezione
  «accessi», `menu.registra_linguetta` con la
  condizione `sul_pc_principale`), e `app.py` dà al menu la condizione per pagina `accessi.si_apre`
  (`menu.condizione_per_pagina`): dalla rete voci, linguette, voci della tendina Aiuto e collegamenti nascosti dei tasti
  ci sono solo se la loro pagina si apre per l'utente, con l'area presa dal censimento (`accessi.area_della_pagina`; il
  Sistema mai). Una funzione sola, nessuna lista a mano: una pagina nuova basta scriverla nel censimento. Una voce la
  cui pagina non si apre porta alla prima delle sue linguette che si apre, senza il suo tasto (Configura, a chi ha
  solo Email e WhatsApp, porta lì; Ambulatori, a chi ha solo Statistiche e report, alle Esportazioni in Excel), e senza
  linguette che si aprono non c'è. «Ambulatori → Esportazioni in Excel» sparisce a chi non ha Statistiche e report. Sul
  PC principale la condizione è sempre vera e il menu è quello della tappa 2, byte per byte.

## Dove stanno i dati

`%LOCALAPPDATA%\GestionaleAgende\agende.db`, insieme a `gestionale.log`. Il programma
gira senza finestra, quindi il registro è l'unico posto in cui compaiono gli errori.

**Backup automatico.** Il gestionale copia da solo il database una volta al giorno
(il primo controllo un minuto e mezzo dopo l'avvio, poi ogni ora), nella cartella
`backup` accanto al database oppure in quella scritta in **Impostazioni**, per esempio
il NAS o la cartella di Drive. La copia si fa con il programma aperto, senza fermarlo, e
viene verificata (`integrity_check`) prima di prendere il nome definitivo: una copia a
metà non sostituisce mai una buona. Si tengono le ultime 30 copie giornaliere più una
per ciascuno degli ultimi 12 mesi. Se una copia fallisce, o l'ultima riuscita ha più di
tre giorni, la griglia lo dice in cima.

Da **Impostazioni**: *Fai un backup adesso*, l'elenco delle copie con data e dimensione, lo
scaricamento di ciascuna e il **ripristino**. Prima di ripristinare, il database attuale
viene salvato fra le copie come *prima del ripristino*, quindi anche un ripristino
sbagliato si annulla. `BACKUP.bat` resta installato per chi preferisce l'Utilità di
pianificazione, ma non serve più.

In più il pulsante *Scarica in Excel* rigenera il planning del giorno nel formato che
l'accettazione usa già.

**Accanto al database (dalla 1.11)**: `autoriparazione.json` (il diario delle riparazioni),
`gestionale.lock` e `gestionale.pid` (il gestionale aperto), `gestionale.log.1`… (i registri
vecchi), `backup\danneggiati` (i file rovinati messi da parte, che si tolgono solo da *Controllo del
programma*, quelli da più di 90 giorni) e, solo se il
programma non è partito, `avvio-non-riuscito.html`. Vedi *Autoriparazione*.

**Aggiornamento alla 1.11.** Il database non cambia (resta allo schema 11): niente copia di
sicurezza in più e nessuna tabella nuova.

**Aggiornamento alla 1.10.** Al primo avvio della 1.10 il programma copia il database in
`backup\agende-…-prima-della-versione-11.db`, poi aggiunge ai turni la colonna della durata
delle fasce, vuota: tutti i turni restano con le fasce della struttura finché non se ne sceglie
una. Niente di quello che c'era viene toccato.

**Aggiornamento alla 1.9.1.** Il database non cambia (resta allo schema 10): niente copia di
sicurezza in più e nessuna tabella nuova. Le impostazioni dell'email salvate con la 1.9
valgono come prima (il tipo di casella si ricava dal server salvato, Gmail resta Gmail); le
tre impostazioni nuove (tipo, nome utente, server senza password) si scrivono la prima
volta che si salva la casella.

**Aggiornamento alla 1.9.** Al primo avvio della 1.9 il programma copia il database in
`backup\agende-…-prima-della-versione-10.db`, poi aggiunge le quattro tabelle di *Dove si
fa* (strutture del gruppo, prestazioni del database, dove si fanno, pazienti indirizzati),
vuote finché non si carica il database delle prestazioni. Niente di quello che c'era viene
toccato.

**Aggiornamento alla 1.8.** Al primo avvio della 1.8 il programma copia il database in
`backup\agende-…-prima-della-versione-9.db`, poi aggiunge le quattro tabelle dei turni del
personale e i dieci tipi di turno di partenza (una volta sola: se poi si tolgono tutti, non
tornano). Niente di quello che c'era viene toccato.

**Aggiornamento alla 1.7.** Al primo avvio della 1.7 il programma copia il database in
`backup\agende-…-prima-della-versione-8.db`, poi aggiunge alla scheda dei pazienti sesso e
luogo di nascita e li ricava, con la data di nascita dove manca, dai codici fiscali validi
già salvati. I codici fiscali non vengono cambiati: quelli che non vanno si vedono in
*Pazienti → Controllo dei codici fiscali*.

**Aggiornamento dalla 1.4.x.** Al primo avvio della 1.5 il programma copia il database
in `backup\agende-…-prima-della-versione-7.db`, poi aggiunge le tabelle delle regole, degli
allegati e dei messaggi e la colonna dell'indirizzo del paziente. Nelle strutture che si
chiamano *Posillipo* e non hanno ancora un'email scrive quella della clinica (`servizi.EMAIL_POSILLIPO`:
fino alla 1.12.5 la Gmail, dalla 1.12.6 segreteria@clinicaposillipolongevity.it), una volta sola: se poi la si cambia o la si toglie, resta così. Niente di quello che c'era
viene toccato, e niente parte verso i pazienti finché non si configura l'account email.

**Aggiornamento dalla 1.3.** Al primo avvio della 1.4 il programma copia il database
in `backup\agende-…-prima-della-versione-4.db`, poi aggiunge le tabelle nuove (lista
d'attesa, cose da fare, note del giorno, documenti, moduli, tariffe) e le colonne nuove
(pagamenti, serie, provenienza, email e telefono dei medici, prezzo di listino). Niente
di quello che c'era viene toccato. Da una 1.1 o 1.2 si passa direttamente alla 1.4: il
programma fa anche i passaggi della 1.3 descritti sotto.

**Aggiornamento dalla 1.2.** Al primo avvio della 1.3, prima di toccare qualunque cosa,
il programma copia il database in `backup\agende-…-prima-della-versione-3.db`. Poi, in
una transazione sola: aggiunge le colonne nuove, ricostruisce la tabella degli
appuntamenti per sostituire il vecchio vincolo "una stanza, un orario" con uno che vale
solo per gli appuntamenti attivi (altrimenti un disdetto bloccherebbe la fascia per
sempre), e porta tutti gli appuntamenti esistenti a *Prenotato*. Se qualcosa va storto
la transazione si annulla e il database resta com'era. Il registro riporta ogni passo.

## Cosa c'è dentro

| File | A cosa serve |
|---|---|
| `app.py` | Avvio, griglia del giorno, modulo di prenotazione, export, logo |
| `anagrafiche.py` | Medici, turni, stanze, prestazioni e strutture, assenze e chiusure |
| `pazienti.py` | Ricerca, scheda, doppioni, unione, controlli su telefono, email e codice fiscale, pagina Controllo dei codici fiscali |
| `codice_fiscale.py` | Il codice fiscale: controllo con il motivo, lettura, calcolo, omocodia, confronto con i dati, luoghi di nascita |
| `dati/luoghi_nascita.json` | Comuni (anche soppressi, con il loro periodo) e stati esteri con il codice del codice fiscale |
| `viste.py` | Elenco, settimana, mese, conferme, stampa, prima disponibilità, statistiche, impostazioni |
| `backup.py` | Backup automatico, rotazione delle copie, ripristino |
| `calendario.py` | Festivi, Pasqua, settimane del mese |
| `segreteria.py` | Chiusura della giornata, lista d'attesa, sposta, serie, note del giorno, cose da fare, notifiche, ricerca rapida, agenda dei medici |
| `cassa.py` | Listino, tariffe per convenzione, pagamenti, cassa del giorno e del mese |
| `documenti.py` | Documenti allegati alla scheda, moduli da stampare |
| `invii.py` | Email e WhatsApp ai pazienti: regole, coda con i nuovi tentativi, promemoria del giorno prima, la casella della struttura (tipi di casella, invio SMTP, errori spiegati), WhatsApp Business Platform, registro |
| `modelli_email/` | Le due informative della regola già pronta (gastroscopia e colonscopia) |
| `guida.py` | Le guide: testi, passi, pagine Aiuto, versione da stampare, videoguide |
| `static/guida.js`, `static/guida/` | La guida sullo schermo, la finestra dei video, le immagini delle guide |
| `static/video/` | Le videoguide (una per guida) e la loro durata |
| `aggiornamenti.py` | Aggiorna adesso: controllo delle versioni, scaricamento e controllo del Setup, installazione, esito al riavvio, pagina Aggiornamenti e Novità |
| `novita.py` | Le novità di ogni versione (pagina Novità, notifica, file delle versioni) |
| `sala.py` | Checklist pre-operatoria, pagina Sala, lista operatoria, posti letto, giorni di sala dei chirurghi |
| `report_sale.py` | La pianificazione delle sale operatorie (il mese dalla 1.12.8, il giorno e la settimana dalla 1.12.9): Excel compilato, PDF e modello vuoto del mese |
| `accessi.py` | L'accesso dagli altri PC della rete (dalla 1.12.10): aree e livelli, censimento delle pagine, guardia, utenti, sessioni, tentativi, registro, secondo ascolto sulla rete, pagina «Aree e accessi», accesso e password (`templates/accessi.html`, `accesso.html`, `accesso_password.html`, `_utente_rete.html`) |
| `dati/caratteri/` | I caratteri dei PDF (Inter e Manrope in TrueType, con le licenze), scritti da `strumenti/genera_caratteri_pdf.py` |
| `cruscotto.py` | La pagina Oggi e il riepilogo del mese per medico |
| `cruscotto_online.py`, `static/cruscotto_online/` | Il cruscotto online (dalla 1.12.11): i numeri che escono dal PC, con i loro controlli, e la pagina, la stessa sul PC e su internet |
| `cruscotto_busta.py`, `cruscotto_invio.py`, `cruscotto_configura.py` | Del cruscotto online: le chiavi e le buste chiuse a chiave; quando e come si manda a GitHub; la pagina *Configura → Cruscotto online* (`templates/cruscotto_online.html`) |
| `personale.py` | Turni del personale: regole (sovrapposizioni, riposi), conti, coperture, schema a rotazione, copia della settimana, pagine, Excel del mese |
| `static/turni.js` | La griglia dei turni come un foglio di calcolo, la scelta del turno, annulla e rifai, la vista del giorno, lo schema a rotazione |
| `dovesifa.py` | Dove si fa: lettura del database delle prestazioni (Excel), importazione con l'anteprima, ricerca, scheda della struttura con il messaggio per il paziente, registro dei pazienti indirizzati, recapiti |
| `static/dove.js` | La ricerca mentre si scrive, la scheda della struttura, copia, WhatsApp, email e stampa, il registro con Annulla, il paziente scelto |
| `strumenti/catalogo_prova.py` | Un database delle prestazioni inventato, fatto come quello vero, per la prova e per le prove |
| `templates/_icone.html`, `static/icone/LICENZE.txt` | Le icone (Lucide, licenza ISC) scritte dentro le pagine, con le licenze (anche Radix Colors, MIT, per i colori dei turni; dalla 1.12.8 ReportLab, BSD, e charset-normalizer, MIT, le librerie dei PDF dentro l'eseguibile; dalla 1.12.11 cryptography, con OpenSSL e le altre parti che porta con sé) |
| `importa.py` | Importazione da Excel e CSV: riconoscimento, anteprima, esecuzione |
| `marchio.py` | Controllo e pulizia del logo, colore proposto, contrasto |
| `menu.py` | Il menu in un elenco (dalla tappa 2 della base): voci, linguette, tendina Aiuto e collegamento nascosto del tasto E, ognuno con la sua pagina, gli argomenti che porta (struttura, giorno, mese), parola, icona, sezioni che lo accendono, condizione, tasto e guida; `registra_voce`, `registra_linguetta` e `registra_sezioni` per i moduli; la condizione per pagina (`condizione_per_pagina`, da `app.py`: `accessi.si_apre`) che dalla rete toglie quello che l'utente non può aprire. Lo disegna la cornice: `templates/_menu.html` (il menu a sinistra), `_barra.html` (la barra in alto) e `_linguette.html` (le linguette, con il pezzo di `_pezzi.html`), messi da `base.html` in contenitori con `data-cornice` |
| `servizi.py` | Griglia (con le fasce dei turni), turni effettivi (assenze, chiusure, festivi), conflitti (fasce intere), disponibilità, statistiche, export in Excel |
| `modelli.py` | Le tabelle del database e il suo aggiornamento da una versione all'altra |
| `comune.py` | Le funzioni di servizio di tutte le pagine: numeri e date dall'indirizzo, ritorno sicuro, struttura scelta, JSON, Excel da scaricare, collegamenti email |
| `templates/`, `static/` | Interfaccia; `static/tema-scuro.css` è generato |
| `static/fonts/` | I caratteri del sito della clinica (Manrope, Inter) con la loro licenza |
| `static/logo-posillipo.png` | Il logo della clinica (*Longevity Institute*); `logo-posillipo-precedente.png` serve a riconoscere e sostituire quello di prima |
| `strumenti/` | Il generatore del tema scuro e le sue correzioni a mano; i generatori delle immagini, dei video e del PDF della guida; `prepara_aggiornamento.py` (il file delle versioni accanto al Setup); `genera_luoghi_nascita.py` (l'elenco dei luoghi di nascita); `genera_icone.py` (le icone di Lucide nella macro delle pagine) |
| `strumenti/demo.py` | Il gestionale con i dati di prova intorno a oggi: per le prove nel browser, le immagini e i video della guida, le dimostrazioni |
| `strumenti/tutte_le_prove.py` | Tutte le prove in fila con il riepilogo, anche quelle nel browser (`--browser`) |
| `strumenti/allinea_animata.py` | Porta i file comuni nella versione animata e controlla che siano uguali |
| `strumenti/cerca_dati_veri.py` | Prima di consegnare: niente dei file veri della clinica deve essere finito nel progetto (tutti i file, con l'estensione in maiuscolo o in minuscolo: testi, PDF letti con `pdftotext -enc UTF-8` tre volte, senza opzioni, con `-layout` e con `-raw`, perché una tabella scritta colonna per colonna in un modo ha le righe intere in un altro, Excel e database; immagini, video e PDF con immagini vanno guardati a occhio e sono contati nella riga finale; un file che non si legge bene, o una cartella dove non si è letto niente, dà «CONTROLLO INCOMPLETO», mai «Niente di grave trovato») |
| `strumenti/wine/` | Costruire, installare e provare eseguibile e Setup su Linux, in un Windows finto (Wine) |
| `strumenti/prove_installato.py`, `strumenti/prova_aggiorna_adesso.py` | Prove sul programma installato e su «Aggiorna adesso» per intero |
| `strumenti/prova_cruscotto_installato.py`, `strumenti/pagina_cruscotto.py`, `strumenti/prepara_prova_cruscotto.py`, `strumenti/genera_cruscotto_vettori.py` | Del cruscotto online: le prove sull'eseguibile, i file della pagina da mettere su internet, la cartella con i dati inventati per la settimana di prova, gli esempi su cui programma e pagina danno la stessa risposta |
| `strumenti/consegna.py` | Divide i file grandi in pezzi da mandare in una chat, con `RICOMPONI.bat` |
| `seed.py` | Dati finti per le prove e le dimostrazioni |
| `gestionale.spec` | Ricetta PyInstaller per l'eseguibile |
| `installer.iss`, `installatore/` | Ricetta Inno Setup per l'installatore e le sue immagini |
| `requirements.txt` | Librerie del programma |
| `requirements-build.txt` | Librerie in più per costruire l'eseguibile |
| `CLAUDE.md` | Le regole del progetto per chi continua il lavoro con Claude Code; lo stato, le decisioni e le cose aperte sono in `PASSAGGIO_DI_CONSEGNE.md`, nella cartella sopra (la radice del repository) |

## Ricostruire l'installatore

Serve un PC Windows con Python dalla 3.10 alla 3.14, e Inno Setup 6
(gratuito, jrsoftware.org/isdl.php).

1. `CREA_EXE.bat` produce `dist\Gestionale.exe` (circa 40 MB, con le videoguide: dentro
   c'è tutto, Python compreso).
2. `CREA_SETUP.bat` produce `Output\GestionaleAgende-animata-setup.exe` e, accanto,
   `Output\aggiornamento-animata.json`, il file delle versioni per *Aggiorna adesso* (vedi
   *Pubblicare un aggiornamento*).

Le librerie sono indicate con intervalli e non con versioni fisse, e gli script le
installano con `--only-binary`: pip sceglie la versione più recente che esiste già
compilata per il Python presente e non prova mai a compilare da sorgente. Con versioni
fisse un Python più nuovo del previsto faceva fallire tutto: è successo con Pillow 11.1.0
su Python 3.14. Se manca un pacchetto pronto l'errore arriva subito, con un messaggio che
spiega cosa fare.

Se l'ambiente isolato `.venv` è stato creato con un Python diverso da quello attuale,
gli script lo rifanno da soli.

PyInstaller non compila per un sistema diverso da quello su cui gira: l'eseguibile
Windows si costruisce su Windows, oppure su Linux in un Windows finto (Wine), con gli
stessi due file .bat:

```
bash strumenti/wine/prepara.sh          # una volta sola: Wine, Python e Inno Setup
bash strumenti/wine/costruisci.sh .     # Setup e file delle versioni in Output
bash strumenti/wine/installa.sh Output/GestionaleAgende-animata-setup.exe
python strumenti/prove_installato.py    # prove sul programma installato
bash strumenti/wine/ferma.sh
```

Così sono state costruite e provate le versioni consegnate (sotto).

La strada senza eseguibile resta `INSTALLA.bat`, che richiede Python sul PC di
destinazione.

## Come è stato verificato

Eseguibile e installatore sono stati costruiti e collaudati con Wine 9, con
Python 3.14.7 per Windows e Inno Setup 6.7.3, partendo dagli stessi file del pacchetto.

- `CREA_EXE.bat` eseguito per intero dal `cmd.exe` di Wine, in una cartella con le
  parentesi nel nome come `Download\gestionale-appuntamenti (2)\gestionale`.
- Installazione senza diritti di amministratore: file, tre collegamenti, parametro di
  avvio silenzioso sul collegamento di avvio automatico.
- Avvio all'accesso: il gestionale risponde e non apre il browser. Clic sull'icona con il
  programma attivo: si apre il browser, la seconda copia esce senza errori.
- Primo giorno dall'interfaccia sull'eseguibile installato: guida iniziale, medico,
  turno, medico proposto nella fascia libera, prenotazione, Excel con logo.
- Aggiornamento con il programma aperto: processi chiusi, file sostituito, medico,
  turno e appuntamento conservati, struttura non duplicata.
- Disinstallazione con il programma aperto: processi chiusi, cartella e collegamenti
  rimossi, database e registro conservati.
- Le due schermate dell'installatore, in italiano.

Versione 1.2, con lo stesso metodo:

- Aggiornamento dalla 1.1 installata e aperta, con due medici, due turni e due
  appuntamenti, passando per le schermate dell'installatore: la 1.1 viene chiusa, al
  riavvio il registro riporta le quattro colonne aggiunte e il logo copiato; dati,
  griglia ed Excel sono intatti.
- Seconda struttura creata caricando un logo JPG: colore preso dal logo, griglia vuota
  con il collegamento alle stanze, stanza e turno inseriti, prenotazione dalla sua
  griglia con le sue stanze proposte per prime.
- Installazione nuova: struttura *La mia struttura* senza logo, colori neutri; un logo
  giallo porta a un colore scurito e all'avviso.

Versione 1.3, con lo stesso metodo:

- Aggiornamento dalla 1.2 installata e aperta, passando per le schermate
  dell'installatore: la 1.2 viene chiusa; al riavvio il registro riporta la copia di
  sicurezza, le 23 colonne aggiunte, la tabella degli appuntamenti ricostruita e i tre
  appuntamenti portati a *Prenotato*. La copia *prima della versione 3* è identica al
  database di partenza, con il vecchio vincolo; il database aggiornato passa
  `integrity_check` e `foreign_key_check` e ha il vincolo nuovo sui soli attivi.
- Backup automatico fatto 90 secondi dopo l'avvio, *Fai un backup adesso* dalle
  Impostazioni.
- Sull'eseguibile installato, da browser: scheda paziente con secondo numero, email e
  codice fiscale; prenotazione scegliendo il paziente dai suggerimenti con la tastiera,
  con tipo e importo; Conferme con WhatsApp ed email già scritti; *Disdetto* dall'elenco,
  stessa fascia riprenotata a un altro paziente senza doppione della scheda,
  riattivazione del disdetto rifiutata perché la fascia è occupata; settimana, settimana
  del medico, mese, stampa, statistiche, prima disponibilità, impostazioni; nessun
  errore JavaScript.
- Reinstallazione della stessa versione con il programma aperto: nessun aggiornamento
  ripetuto, dati intatti.

Versione 1.4, con lo stesso metodo:

- Aggiornamento dalla 1.3 installata e aperta, dalle schermate dell'installatore: la 1.3
  viene chiusa; al riavvio il registro riporta la copia di sicurezza, le colonne
  aggiunte e il passaggio dello schema da 3 a 4. Appuntamenti, pazienti, medici, stanze,
  prestazioni, turni e strutture sono identici a prima, riga per riga; il database passa
  `integrity_check`; la copia *prima della versione 4* è la 1.3.
- Sull'eseguibile installato, da browser: tutte le pagine nuove; importazione dell'agenda
  di prova (10 appuntamenti) e dell'agenda vera degli interventi di settembre (34
  appuntamenti, 2 sale, telefono del chirurgo riconosciuto, "Mastopalstica" riunita),
  ciascuna preceduta dal suo backup; documento allegato; pagamento registrato; notifiche.
- Nel browser, sul programma: notifiche a scomparsa (comparsa, chiusura, *Fatto*),
  tasti rapidi, ricerca rapida con la tastiera, prezzo proposto dal listino e dalla
  convenzione, ripetizione, Ctrl+Invio, chiusura della giornata, importazione con
  caricamento del file; nessun errore JavaScript (37 controlli).

Versione 1.5, con lo stesso metodo (Wine 9, Python 3.14.7, PyInstaller 6.22, Inno Setup 6.7.3):

- Aggiornamento dalla 1.4.6 installata e aperta, passando per le schermate del Setup: la
  prima pagina dice *"È installata la versione 1.4.6 animata: verrà aggiornata alla 1.5"*,
  la 1.4.6 viene chiusa, l'ultima pagina dice che appuntamenti, pazienti e impostazioni
  sono rimasti dove erano, e il gestionale riparte. Al riavvio il registro riporta la copia
  di sicurezza *prima della versione 7*, la colonna aggiunta, lo schema da 6 a 7, l'email
  della clinica e il **logo nuovo** nella struttura Clinica Posillipo (identico, pixel per
  pixel, a quello del programma). Tutte le tabelle sono identiche a prima sulle colonne di
  prima; `integrity_check` a posto.
- Sull'eseguibile installato, con un finto Gmail (STARTTLS con certificato controllato) e
  una finta Meta: 31 controlli sulle funzioni della 1.5 (email automatica con le due
  informative intere, password e token cifrati con DPAPI, WhatsApp con il token giusto),
  24 sulla 1.4.6 e 21 sulle novità: versione in Aiuto, guide e immagini nuove, caratteri
  serviti dal programma, email per medico (parte quella del medico al posto di quella per
  tutti, all'altro medico quella per tutti, ciascuna con il suo oggetto), duplica, scheda
  del medico, motivo nella pagina dell'appuntamento.
- Versione animata installata sopra la normale (*"verrà sostituita dalla 1.5 animata"*):
  dati identici, nessun aggiornamento ripetuto, stessi controlli tutti a posto.
- Disinstallazione: programma, collegamenti e voce di Windows tolti, database intatto.
  Reinstallando, la prima pagina dice *"Su questo PC ci sono già appuntamenti salvati"* e
  il programma li ritrova tutti (81 appuntamenti su 81).
- Setup di una versione più vecchia di quella installata: la prima pagina avvisa prima di
  tornare indietro; annullando, il gestionale aperto non viene toccato.

Versione 1.6, con lo stesso metodo (Wine 9, Python 3.14.7, PyInstaller 6.22, Inno Setup 6.7.3):

- `CREA_EXE.bat` e `CREA_SETUP.bat` eseguiti per intero, per le due versioni: in `Output` il
  Setup e il suo file delle versioni, con dimensione e impronta giuste, accettato dal
  programma.
- Aggiornamento dalla 1.5 installata e aperta, dalle schermate del Setup (*"È installata la
  versione 1.5: verrà aggiornata alla 1.6"*): alla fine si riapre un solo gestionale (la
  voce per il Setup silenzioso non parte quando il Setup ha le sue schermate), al primo
  avvio c'è la notifica *Novità della versione 1.6*, che sparisce aperta la pagina, e i
  dati sono quelli di prima (81 appuntamenti su 81).
- Sull'eseguibile installato, normale e animato: 14 controlli sulle novità (versione,
  pagina Novità, i 27 video serviti come `video/webm` e scorribili, pagina Aggiornamenti
  con la sua variante, tipi dei file).
- **Aggiorna adesso per intero.** Una 1.6.1 di prova (lo stesso programma con un altro
  numero) pubblicata in una cartella con il suo file delle versioni: indirizzo scritto nella
  pagina, controllo e scaricamento in 2 secondi, notifica *Aggiornamento disponibile*, clic
  su *Aggiorna adesso* nel browser. Copia di sicurezza, Setup silenzioso con la sua barra di
  avanzamento, gestionale chiuso, sostituito e riaperto; la pagina rimasta aperta è passata
  da sola alle *Novità della versione 1.6.1* in una decina di secondi. Registro: *"aggiornamento dalla
  1.6 alla 1.6.1 riuscito"*; dati identici; il Setup installato tolto dalla cartella al primo
  giro del controllo; un Setup rimasto da una versione precedente, con un'impronta diversa,
  riscaricato.
- La stessa cosa su https, come da GitHub, con il programma animato: il file delle versioni
  e il Setup da 42 MB seguiti attraverso il rimando a un altro indirizzo e controllati in 2
  secondi; con un certificato non fidato, *"il certificato del sito degli aggiornamenti non è
  valido"* e niente scaricato.
- Il primo giro di questa prova ha trovato il difetto del gestionale riaperto dal Setup
  (vedi *Tredicesimo giro*) e ha mostrato sull'eseguibile anche il caso *non riuscito*: al
  riavvio con la versione di prima, riga nel registro e notifica *Aggiornamento non
  riuscito*.
- Versione animata installata sopra la normale 1.6.1, senza domande: *"1.6 animata"* in
  Windows, stessi 14 controlli a posto.
- L'indirizzo predefinito contro il progetto vero su GitHub, quando era ancora vuoto: il
  programma lo raggiunge, e la pagina dice *"lì non è stata ancora pubblicata nessuna
  versione"*; *Rimetti l'indirizzo predefinito* provato nel browser.

Versione 1.7, con gli script di `strumenti/wine` (Wine 9, Python 3.14.8, PyInstaller 6.22,
Inno Setup 6.7.3), partendo da un Windows finto nuovo:

- `prepara.sh` su un Windows finto vuoto: Python e Inno Setup scaricati e pronti. Il primo
  `CREA_EXE.bat` si fermava creando l'ambiente isolato (vedi *Quattordicesimo giro*):
  corretto `prepara.sh`, che ora alla fine prova anche una copia di file.
- `costruisci.sh` per le due versioni: `CREA_EXE.bat` e `CREA_SETUP.bat` per intero, Setup e
  file delle versioni in `Output`.
- Aggiornamento dalla 1.6 animata installata, con 81 appuntamenti: copia di sicurezza
  *prima della versione 8*, schema da 7 a 8, sesso e luogo di nascita aggiunti, dati
  identici (81 appuntamenti, 81 pazienti, 14 medici), *"versione 1.7 avviata la prima volta
  (prima c'era la 1.6)"*.
- Sull'eseguibile installato, normale e animato, `prove_installato.py`: 16 controlli a posto
  (versione, Novità, i 29 video, pagina Aggiornamenti con l'indirizzo predefinito, tipi dei
  file, codice fiscale controllato, letto e calcolato dall'eseguibile con il file dei luoghi
  al suo interno, pagina Controllo dei codici fiscali). L'eseguibile raggiunge il progetto
  vero su GitHub, ancora senza versioni: *"lì non è stata ancora pubblicata nessuna
  versione"*.
- **Aggiorna adesso per intero** (`prova_aggiorna_adesso.py`), dalla 1.7 a una 1.7.1 di prova
  in una cartella: pronta in 2 secondi, notifica, clic nel browser, Setup silenzioso,
  gestionale riaperto e pagina passata da sola alle *Novità della versione 1.7.1* in 9
  secondi, registro *"aggiornamento dalla 1.7 alla 1.7.1 riuscito"*, copia di sicurezza,
  Setup installato tolto al primo giro del controllo, dati identici: 14 controlli su 14.
- Installazione nuova della 1.7 normale (database nuovo, già allo schema 8), una scheda con
  il codice fiscale scritto (data, sesso e luogo riempiti dal codice), poi la 1.7 animata
  sopra: scheda intatta, stessi 16 controlli a posto.

Versione 1.8, con gli stessi script (Wine 9, Python 3.14.8, PyInstaller 6.22.3, Inno Setup 6.7.3):

- `costruisci.sh` per le due versioni: `CREA_EXE.bat` e `CREA_SETUP.bat` per intero, Setup
  (circa 54 MB, con i 35 video) e file delle versioni in `Output`.
- Aggiornamento dalla 1.7.1 installata, con 81 appuntamenti, 81 pazienti e 14 medici: copia
  di sicurezza *prima della versione 9* identica al database di partenza, schema da 8 a 9, le
  quattro tabelle dei turni e i dieci tipi di turno di partenza, *"versione 1.8 avviata la
  prima volta (prima c'era la 1.7.1)"*. Tutte le tabelle di prima sono identiche riga per
  riga; nelle impostazioni cambiano solo le voci della versione; `integrity_check` e
  `foreign_key_check` a posto.
- Sull'eseguibile installato, normale e animato, `prove_installato.py`: 25 controlli a posto
  (in più rispetto alla 1.7: le pagine dei turni, i dieci tipi di partenza, il mese in Excel,
  `turni.js`, le licenze delle icone, «Registra il numero» di WhatsApp).
- **Aggiorna adesso per intero** dalla 1.8 a una 1.8.1 di prova in una cartella: pronta in 2
  secondi, notifica, clic nel browser, Setup silenzioso, gestionale riaperto e pagina passata
  da sola alle *Novità della versione 1.8.1* in 11 secondi, registro *"aggiornamento dalla
  1.8 alla 1.8.1 riuscito"*, copia di sicurezza, Setup installato tolto al primo giro del
  controllo, dati identici: 14 controlli su 14.
- La 1.8 animata installata sopra la 1.7 animata (con una scheda): stessa copia di sicurezza
  e stesso aggiornamento dello schema, dati identici, 25 controlli a posto.
- Primo avvio senza dati, come dopo un'installazione nuova: database creato già allo schema
  9 con i dieci tipi di turno, 25 controlli a posto; sull'eseguibile, nel browser, due
  persone aggiunte, un turno scritto con il tasto M nella griglia del mese, Ctrl+Z e Ctrl+Y,
  il turno ancora lì dopo aver ricaricato la pagina, nessun errore JavaScript.

Versione 1.9, con gli stessi script (Wine 9, Python 3.14.8, PyInstaller 6.22.3, Inno Setup 6.7.3):

- `costruisci.sh` per le due versioni: Setup di circa 56 MB (con i 37 video) e file delle
  versioni in `Output`.
- Aggiornamento dalla 1.8.1 installata, con 81 appuntamenti, 81 pazienti e 14 medici: copia di
  sicurezza *prima della versione 10* identica al database di partenza, schema da 9 a 10, le
  quattro tabelle di Dove si fa (vuote), *"versione 1.9 avviata la prima volta (prima c'era la
  1.8.1)"*; tutte le tabelle di prima identiche riga per riga, `integrity_check` e
  `foreign_key_check` a posto.
- Sull'eseguibile installato, normale e animato, `prove_installato.py`: 31 controlli a posto
  (in più rispetto alla 1.8: le pagine di Dove si fa, il tasto D nel menu, `dove.js`, la
  ricerca rapida con le prestazioni). Poi, sull'eseguibile, il database delle prestazioni
  inventato caricato dalla pagina, con l'anteprima, l'importazione (56 prestazioni in 6
  strutture) e la sua copia di sicurezza, la ricerca, una parola scritta male, la scheda
  della struttura, un paziente segnato e tolto dal registro, la ricerca rapida: 11 controlli
  su 11; nel browser la ricerca mentre si scrive, la scheda, Esc, nessun errore JavaScript.
- **Aggiorna adesso per intero** dalla 1.9 a una 1.9.1 di prova in una cartella: pronta in 2
  secondi, notifica, clic nel browser, Setup silenzioso, gestionale riaperto e pagina passata
  da sola alle *Novità della versione 1.9.1*, registro *"aggiornamento dalla 1.9 alla 1.9.1
  riuscito"*, copia di sicurezza, Setup installato tolto al primo giro del controllo, dati
  identici e il database delle prestazioni ancora lì: 14 controlli su 14.
- La 1.9 animata installata sopra la 1.8 animata: stessa copia di sicurezza e stesso
  aggiornamento dello schema, dati identici, gli stessi 31, 11 e 5 controlli a posto.
- Primo avvio senza dati, come dopo un'installazione nuova: database creato già allo schema
  10, gli stessi controlli a posto.

Versione 1.9.1, con gli stessi script (Wine 9, Python 3.14.8, PyInstaller 6.22.3, Inno Setup 6.7.3):

- `costruisci.sh` per le due versioni: Setup di circa 57 MB e file delle versioni in `Output`.
- **Aggiorna adesso per intero dalla 1.9 vera alla 1.9.1.** La 1.9 normale installata con il
  Setup consegnato il 12 ottobre, con dati inventati (46 appuntamenti, 30 pazienti, 8 medici,
  turni, email automatiche e messaggi) e la casella collegata con il modulo della 1.9; la
  1.9.1 in una cartella: pronta in 2 secondi, notifica, clic nel browser, Setup silenzioso,
  programma riaperto e pagina passata da sola alle *Novità della versione 1.9.1* in 9 secondi,
  registro *"aggiornamento dalla 1.9 alla 1.9.1 riuscito"*, copia di sicurezza *prima di
  aggiornare*, Setup installato tolto al primo giro del controllo: 14 controlli su 14. Dopo,
  le 28 tabelle identiche riga per riga e cambiate solo le impostazioni della versione
  (nessuna copia *prima della versione*: lo schema resta 10), `integrity_check` e
  `foreign_key_check` a posto; la prova dell'email parte subito con la casella e la password
  salvate dalla 1.9 (cifrate con DPAPI), senza toccare niente.
- La 1.9.1 animata installata con il Setup sopra la 1.9 animata, con gli stessi dati: tabelle
  identiche, cambiate solo le impostazioni della versione, la casella della 1.9 che manda.
- Sull'eseguibile installato, normale e animato, `prove_installato.py`: 34 controlli a posto
  (in più rispetto alla 1.9: la pagina dell'email con i tipi di casella, `gestionale.js`, il
  vecchio indirizzo della guida che porta al nuovo). `prova_email_installato.py`, con finti
  server di posta: 12 controlli su 12 su tutte e due (modulo e avvisi, password cifrata con
  DPAPI, prova arrivata con il nome utente e il mittente giusti, password sbagliata spiegata
  con la risposta del server, nome utente diverso dall'indirizzo, server senza password, SSL
  sulla porta che non lo usa, certificato sconosciuto, invii riusciti con SSL diretto e con
  STARTTLS).
- Primo avvio senza dati: 34 controlli a posto; nella pagina dell'email il tipo proposto è la
  casella del sito, con il server che arriva appena si scrive l'indirizzo.
- Le stesse prove hanno mostrato dal vero il difetto della 1.9 sulle password con gli spazi:
  salvata con il modulo della 1.9, una password con uno spazio non entrava (la 1.9 toglieva
  gli spazi); salvata con la 1.9.1, entra.

Versione 1.10, con gli stessi script (Wine 9, Python 3.14.8, PyInstaller 6.22.3, Inno Setup 6.7.3):

- `costruisci.sh` per le due versioni: Setup di circa 57 MB e file delle versioni in `Output`.
- **Aggiorna adesso per intero dalla 1.9.1 alla 1.10.** La 1.9.1 normale installata nelle prove
  della 1.9.1, con i dati inventati (46 appuntamenti, 30 pazienti, 8 medici, 27 turni); la 1.10
  in una cartella: pronta in 2 secondi, notifica, clic nel browser, Setup silenzioso, programma
  riaperto e pagina passata da sola alle *Novità della versione 1.10* in 16 secondi, registro
  *"aggiornamento dalla 1.9.1 alla 1.10 riuscito"*, Setup installato tolto al primo giro del
  controllo: 14 controlli su 14. Nel registro del programma: *"colonne aggiunte: turni.passo"*,
  *"versione dello schema: da 10 a 11"*. La copia *prima della versione 11* è identica al
  database di prima; dopo, le 28 tabelle identiche riga per riga (i turni con la colonna nuova,
  vuota), cambiate solo le impostazioni della versione, `integrity_check` e
  `foreign_key_check` a posto.
- Sull'eseguibile aggiornato, nel browser: un turno passato a fasce da 20 dal modulo, la sua
  griglia a righe fitte con *fasce da 20'* in testa e l'ora in ogni fascia libera, il clic che
  apre il modulo a quell'ora, il turno rimesso come la struttura e la griglia di sempre: 7
  controlli su 7.
- La 1.10 animata installata con il Setup sopra la 1.9.1 animata, con i suoi dati: tabelle
  identiche, cambiate solo le impostazioni della versione, la colonna nuova; le stesse 7 prove
  delle fasce.
- Sull'eseguibile installato, normale e animato, `prove_installato.py`: 40 controlli a posto (in
  più rispetto alla 1.9.1: giorno, settimana e mese con il database allo schema 11, la durata
  delle fasce nel modulo del turno, lo stile della griglia a righe fitte, la guida).
- Primo avvio senza dati: database creato già allo schema 11, 40 controlli a posto; poi
  dall'interfaccia un medico, un turno con fasce da 20 (fasce libere 9:00, 9:20, 9:40…), una
  visita da 30 minuti alle 9 che occupa due fasce (la prima libera diventa 9:40) e una seconda
  prenotazione alle 9:30 rifiutata con *«la fascia delle 09:20 è già occupata»*: 7 controlli su 7.
- L'invio delle email non è cambiato dalla 1.9.1: `prova_email_installato.py` non è stata
  rilanciata.

Restano fuori, perché si vedono solo su un Windows vero: l'avviso SmartScreen, il
comportamento dell'antivirus del PC e l'apertura del browser predefinito; per gli
aggiornamenti, una versione più nuova pubblicata davvero su GitHub (il percorso è lo stesso provato su
https, con l'indirizzo vero al posto di quello di prova).

**Su un Windows vero (dalla 1.12.1).** Il workflow `.github/workflows/prove.yml` («Prove su
Windows», nella pagina *Actions* del progetto) lancia `tutte_le_prove.py` nelle due cartelle su un
Windows di GitHub (`windows-latest`, Python 3.13, Chromium di Playwright, `openssl` di Git for
Windows), prima le raccolte senza browser e poi quelle nel browser contro `strumenti/demo.py`
(`--solo-browser`), a ogni push del ramo di lavoro o a mano; i registri delle prove si scaricano
dall'esecuzione. Ai primi giri erano rotte quattro prove, tutte per differenze fra Linux e Windows,
mai per il programma: `pid_vero` di `prove_autoriparazione.py` usava `wmic`, che i Windows recenti non
hanno più (ora legge i processi con Toolhelp, `ctypes`); una prova di `prove_16.py` voleva zero
certificati di sistema, ma su Windows l'elenco delle radici è del PC e c'è sempre (ora conta che il
programma ne abbia di più, con l'elenco Mozilla); e una porta chiusa su 127.0.0.1 su Windows viene
detta «rifiutata» solo dopo un paio di secondi di tentativi, con un solo secondo di attesa sembrava
un sito che non risponde (ora la prova aspetta 5 secondi); e negli appunti di Windows gli a capo
diventano CRLF, per cui il confronto di «Copia» in `prove_19_browser.py` ora li normalizza. Un
quinto caso non era Windows ma il caso: `prove_18_browser.py` sceglie un mese a caso nel futuro, e
in un marzo in cui il 25 è l'ultima domenica il riposo fra il pomeriggio del 24 e la mattina del 25
vale 9 ore vere, non 10 (dalla 1.12.1): ora la prova calcola le ore attese con `calendario.minuti_veri`
(`PROVE_MESE=AAAA-MM` sceglie il mese, per rifare il caso). Il 29/11/2026 `prove_report_sale.py` dava 7 da
sistemare in tutte e due le cartelle: il pdftotext di quel Windows è quello di xpdf (arriva con Git per Windows, senza
pdfinfo), che senza `-enc UTF-8` scrive in Latin-1 e non ha `-bbox-layout`. Ora pdftotext e pdfinfo hanno sempre
`-enc UTF-8` e le prove delle celle del PDF lì dicono «saltata:» con il nome e la versione del pdftotext; il workflow
scrive quale pdftotext e pdfinfo ha trovato (passo «Quale pdftotext c'è»). Su Linux il pdftotext di xpdf si imita con
`prove_pdf.finto_xpdf` (le prove lo usano da sole). Nell'esecuzione 79 (29/11) ne restava una: «un giorno più alto
di una pagina» non vedeva diviso il 14/01/2027, perché cercava data, giorno e ora di seguito nel testo di pdftotext, e
xpdf mette le righe in un altro modo. Da allora le prove che leggono il testo di un PDF non dipendono da
come pdftotext mette righe e spazi: i giorni divisi si leggono dalle date, ovunque stiano nella pagina, e se il modo di
prima vede altre pagine la riga della prova lo dice, con il pezzo di testo scritto da quel pdftotext. Dalla revisione
del 29/11 (win-pdf2) il pezzo ha le righe sopra e sotto la data nelle stesse colonne (si vede dove sta l'ora, anche se
va nella riga delle intestazioni); `-layout`, `-raw` e senza opzioni si controllano insieme e, se la prova cade, la riga
dice cosa vede ogni modo, pagina per pagina, con i pezzi di testo: così il registro dice se è il PDF a essere diverso o
come quel pdftotext lo scrive. Nessun controllo vuole più che il Poppler di questo PC metta le righe in un certo modo.
L'esecuzione 80 (29/11) è verde in tutte e due le cartelle, anche nel browser, e il suo registro dice cosa fa xpdf:
con `-layout` scrive nella riga della prima data di una pagina anche «ORARIA» dell'intestazione, e l'ora due righe
più sotto (il 14/01/2027 a pagina 7 e il 21/01/2027 a pagina 12). Il registro di `prove_cerca_dati_veri.py` dice anche
che con il solo modo di prima (senza opzioni) la tabella Cognome | Nome in un PDF non si trovava mai, né con le righe
fitte né con quelle rade: i tre modi di `MODI_PDF` servono davvero. Su quel Windows mancano LibreOffice, `pdfinfo` e
`-bbox-layout`: 8 prove di `prove_report_sale.py` si saltano in tutto o in parte, e ognuna lo dice nella sua riga.

## Email e WhatsApp: come funzionano dentro

Ogni messaggio passa da una **coda** nel database (tabella `invii`), che è anche il
registro. La prenotazione mette l'email in coda nella stessa transazione
dell'appuntamento e risponde subito; un thread del programma la manda e scrive l'esito. Se
la prenotazione non si salva (fascia presa), non resta nemmeno l'email.

- Il lucchetto dei salvataggi si tiene solo per scrivere nella coda, mai durante l'invio,
  e mentre si spedisce il database non resta bloccato: un server lento non ferma le
  prenotazioni (una prova lo misura con un invio di 2 secondi).
- Un messaggio "in partenza" quando il programma si chiude torna in coda al riavvio
  (meglio un doppione che una preparazione mai arrivata); uno fermo da più di 15 minuti
  anche senza riavvio.
- Testo e allegati si compongono al momento dell'invio: se l'appuntamento è stato
  spostato nello stesso giorno, l'email ha l'ora giusta.
- Si controlla il certificato del server (posta, Meta) con i certificati di Windows. Un
  certificato fatto per un altro nome è un errore da correggere (il nome del server); uno
  scaduto o sconosciuto si riprova, perché può sistemarlo il fornitore.
- Gli errori si dividono in due: da correggere (password, indirizzo rifiutato, SSL sulla
  porta che vuole STARTTLS, modello WhatsApp sbagliato: niente nuovi tentativi) e
  momentanei (rete, server che non si trova o non risponde, server occupato, 4xx SMTP, 429
  e 5xx di Meta: nuovi tentativi). Il testo dice cosa correggere e, per chi ne sa, riporta
  la risposta del server (`spiega_accesso_rifiutato`, `manda_email`).
- Il tipo di casella (`CASELLE`, `tipo_casella`, `server_proposto`) serve solo a proporre
  server, porta e sicurezza e a scegliere le istruzioni e i consigli: si salva quello che
  c'è nei campi. Le impostazioni salvate con la 1.9, senza tipo, valgono come prima: il
  tipo si ricava dal server. Nessun server di partenza (prima era quello di Gmail). Il
  nome utente per l'accesso (`email_accesso`) vuoto vuol dire l'indirizzo;
  `email_senza_password` fa mandare senza accesso.
- Un messaggio mandato a comando non riprova da solo: chi l'ha mandato vede subito
  l'esito.
- Le email hanno testo semplice e HTML, il logo della struttura come immagine interna
  (nessun collegamento esterno da caricare) e `Reply-To` sull'email della struttura se è
  diversa dall'account che manda.

Non c'è: la lettura delle risposte (vedi sopra), gli SMS (servirebbe un fornitore con API,
circa 5–7 centesimi a messaggio), l'invio da una seconda postazione (c'è un solo
programma che manda, quello sul PC dell'accettazione).

## Tre scelte volute

**Solo 127.0.0.1.** Il gestionale non è raggiungibile dalla rete, nemmeno dalle altre
postazioni. Con un utente solo è la scelta giusta, e Windows Firewall non chiede
autorizzazioni al primo avvio. Dalla 1.4.6 risponde solo se l'indirizzo è `127.0.0.1` o
`localhost` (contro il "DNS rebinding", un nome di un altro sito che punta al PC) e
accetta un modulo solo se arriva da una sua pagina: `Origin`, `Referer` e
`Sec-Fetch-Site` devono dirlo, e "null" non basta. Un programma che manda richieste senza
queste intestazioni (le prove, `curl`) passa: un browser le mette sempre. Le email e i
WhatsApp della 1.5 sono collegamenti in uscita verso il server di posta e Meta: il gestionale non apre
porte e nessuno lo raggiunge da fuori.

**Il giornale classico di SQLite, non il WAL.** Con il WAL le ultime modifiche restano in
un file a parte (`agende.db-wal`) finché SQLite non le riversa nel database: `BACKUP.bat`,
che copia il solo `agende.db`, le perderebbe senza dire niente. Il WAL serve quando molte
persone scrivono insieme; qui scrive una persona, e l'attesa di 5 secondi di SQLite (quella
di Python) basta.

**Niente `.db` su cartella condivisa.** SQLite su SMB ha il locking rotto: non dà errore,
corrompe il file. Se un domani servono due postazioni, il server resta su una macchina
sola e le altre ci arrivano via browser, oppure si passa a MySQL cambiando la sola
stringa di connessione (per questo si usa SQLAlchemy e non SQL scritto a mano).

## Prove

Tutte insieme, con il riepilogo: `python strumenti/tutte_le_prove.py`; con `--browser
http://127.0.0.1:5001` anche quelle nel browser, su un gestionale di prova avviato con
`python strumenti/demo.py --porta 5001` (mai su quello vero: salvano dati). Una per una:

```
python prove.py              # casi limite: orari, durate, conflitti
python prove2.py             # modifica, eliminazione, celle impilate, concorrenza
python prove100.py           # 139 prove su dieci aree
python prove200.py           # 281 prove, comprese quelle a matrice e i giri casuali
python prove_anagrafiche.py  # 78 prove su medici, turni, stanze, prestazioni
python prove_personalizzazione.py  # 51 prove su logo, colori, strutture, aggiornamento
python prove_funzioni.py     # 68 prove sulle funzioni della 1.3
python prove_14.py           # 39 prove (con centinaia di controlli) sulle funzioni della 1.4, 1.4.1 e 1.4.2
python prove_143.py          # 19 prove sulle funzioni della 1.4.3
python prove_145.py          # 21 prove: le segnalazioni della revisione esterna, confermate e respinte
python prove_146.py          # 11 prove: la seconda parte della revisione
python prove_guida.py        # 4 prove (con centinaia di controlli) sulla guida e sul menu a gruppi
python prove_15.py           # 72 prove sulla 1.5: campi del paziente, email automatiche e per medico, invio con un
                             # finto Gmail (STARTTLS vero), WhatsApp con una finta Meta, promemoria, logo nuovo, versione
python prove_17.py           # 33 prove sulla 1.7: codice fiscale (controllo, omocodia, calcolo e lettura confrontati
                             # con python-codicefiscale su migliaia di casi), luoghi, scheda, prenotazione,
                             # aggiornamento dello schema, Controllo dei codici fiscali, importazione, unione
python prove_18.py           # 35 prove sulla 1.8: turni del personale (regole contro oracoli scritti a parte, conti,
                             # schema, copia, annulla e rifai, protezioni, 260 modifiche a caso con invarianti,
                             # aggiornamento dalla 8), registrazione del numero WhatsApp con una finta Meta e, dalla
                             # 1.12.1, le notti del cambio dell'ora (le date e i minuti veri confrontati con il fuso
                             # di Roma di Python su ogni giorno dal 2024 al 2039 e su 41.000 coppie di orari) e,
                             # dal 21/11/2026, la domanda «Eliminare…?» con l'apostrofo nel nome
python prove_19.py           # 27 prove sulla 1.9: Dove si fa (lettura del file in tanti modi e con i suoi errori,
                             # importazione e versioni nuove, ricerca contro un oracolo su 1200 prestazioni
                             # inventate, pagine, registro, statistiche, protezioni, aggiornamento dalla 9)
python prove_191.py          # 22 prove sulla 1.9.1: l'email con qualsiasi casella (tipi, server proposti, modulo con
                             # errori e avvisi, anche quello della 1.9 senza tipo, pagina, nome utente diverso, server
                             # senza password, password con spazi, ogni errore con il suo consiglio e se riprovare,
                             # certificati, impostazioni della 1.9 che restano), con lo stesso finto server di prove_15
                             # e, dal 28/12/2026, strumenti/prova_email_installato.py fatto girare sui sorgenti
python prove_110.py          # 22 prove sulla 1.10: le fasce dei turni. Senza fasce proprie griglia, agenda del medico,
                             # controlli, avvisi e prima disponibilità identici alle funzioni della 1.9.1 (copiate e
                             # ferme) su centinaia di giorni inventati; con le fasce proprie colonne e celle contro un
                             # calcolo minuto per minuto e riga per riga, controlli contro le fasce toccate calcolate a
                             # parte, prima disponibilità contro il controllo vero ora per ora; casi scritti a mano,
                             # appuntamenti presi prima delle fasce, pagine, modulo, Excel, aggiornamento dalla 10
python prove_autoriparazione.py  # 61 prove sulla 1.11: l'autoriparazione. Ogni guasto creato apposta: database
                             # mancante, vuoto, con la testa rovinata, un indice o una pagina dei dati rovinati, il
                             # giornale di un salvataggio interrotto, occupato; riparazione all'avvio e a programma
                             # aperto; un gestionale bloccato (finti gestionali in processi a parte), uno che sta
                             # partendo, un programma che non è il nostro (mai chiuso), la porta occupata; lavori
                             # fermi, poco spazio, copie con la cartella irraggiungibile, l'orologio indietro, il
                             # ripristino sopra un database rovinato; e il programma vero (app.principale) avviato,
                             # bloccato, sostituito, riparato e riavviato da solo; dalla 1.12.1 i file rovinati messi
                             # da parte (quanto occupano, «Svuota» quelli da più di 90 giorni, i recenti restano)
python prove_111.py          # le correzioni della 1.11, una prova per difetto (messaggi, agenda, schede,
                             # importazione), ognuna fallisce con il codice della 1.10
python prove_report_sale.py  # 41 prove sulla pianificazione delle sale operatorie (1.12.8 e 1.12.9): l'Excel
                             # compilato contro un oracolo minuto per minuto in ogni riga di ottobre (cambio
                             # dell'ora), novembre, dicembre 2026 e febbraio 2027, con i casi scritti a mano (stessa
                             # sala e ora, due chirurghi, fasce in più prima delle 08 e dopo le 19, mezzanotte, sale
                             # spente, disdetti e non presentati) e i gemelli dell'oracolo; l'aspetto del modello;
                             # struttura senza sale; nessun dato del canarino (gemello: lista operatoria e scheda);
                             # il modello vuoto con le sue formule, calcolato da LibreOffice se c'è (gemello: febbraio
                             # 2028); il PDF in A3 orizzontale con le celle dell'Excel lette con pdftotext dalla
                             # posizione delle parole (gemello: una cella cambiata), i caratteri dentro (gemello:
                             # senza i file, Helvetica);
                             # la pagina Esportazioni e la tendina della Sala. Dalla revisione del 28/11: giorni più
                             # alti di una pagina (Clinica Piena, otto sale: il PDF si fa con le celle dell'Excel;
                             # gemello: con il giorno sempre intero reportlab si ferma) e una riga più alta di una
                             # pagina; MEDICO in ordine alfabetico (gemello: l'ordine d'inizio); la frase delle fasce
                             # in più; l'Excel stampato con i giorni interi, anche in LibreOffice (gemello: il modello
                             # vuoto li divide); la riga 3 misurata con Calibri o Carlito; la testata del modello senza
                             # mese; le lettere che i caratteri del PDF non hanno; le licenze di ReportLab. Dalla
                             # 1.12.9 il giorno e la settimana: ogni settimana dei quattro mesi e ogni giorno di
                             # dicembre contro l'oracolo; le righe di ogni giorno uguali nel giorno, nella settimana e
                             # nel mese (gemello: la sala spenta solo dove opera); titolo, riga 2, foglio, carta,
                             # testata, istruzioni, nomi dei file e indirizzi sbagliati; i PDF (il giorno in A4, la
                             # settimana in A3) con le celle uguali all'Excel; il canarino; senza sale; il giorno con
                             # otto sale in A3; le colonne minime del PDF; la prima pagina mai vuota sotto il titolo.
                             # Senza LibreOffice o pdftotext (Windows) quelle parti si saltano e lo dicono. Dalle
                             # prove su Windows del 29/11: il PDF si legge solo da prove_pdf.py, sempre con -enc UTF-8
                             # e da un file; all'inizio prove_pdf.scopri() prova su un PDF piccolo se il pdftotext
                             # legge il testo e sa fare -bbox-layout (xpdf, quello di Git per Windows, no: le prove
                             # delle celle del PDF dicono «saltata:» con nome e versione del pdftotext); gemelli: con
                             # Poppler la scoperta deve dire sì, un pdftotext e un pdfinfo come quelli di xpdf
                             # (finti, sopra i veri) leggono lo stesso testo, e il canarino scritto in un PDF si
                             # trova. Dalla revisione del 29/11 ogni prova chiede pdftotext, pdfinfo e LibreOffice
                             # solo a c_e(): senza, la sua riga dice «saltato» e conta fra le saltate;
                             # z_senza_strumenti rifà senza nessuno dei tre ogni prova che li guarda (gemello: con,
                             # nessuna li dà per mancanti).
                             # Dalle prove su Windows del 29/11 (esecuzione 79): i giorni divisi letti dalle date,
                             # ovunque stiano nella pagina, tolta quella della riga «compilato» (l'orologio del
                             # report fermo al 20 del mese), uguali anche con -raw e senza opzioni; se il modo di
                             # prima (data, giorno e ora di seguito) vede altre pagine la riga lo dice; gemelli
                             # scritti a mano, senza pdftotext; il modello in LibreOffice contato parola per parola.
                             # Dalla revisione del 29/11 (win-pdf2): nella diagnosi le righe intorno alla data nelle
                             # stesse colonne (gemello scritto a mano: l'ora nella riga delle intestazioni); i tre modi
                             # controllati insieme, e se cadono la riga dice cosa vede ognuno (_divisi_in_ogni_modo,
                             # provato sulle pagine scritte a mano); niente più gemello «con Poppler nessuna diagnosi»
python prove_cerca_dati_veri.py  # 12 prove su strumenti/cerca_dati_veri.py (29/11): un PDF nella cartella si legge
                             # (pdftotext -enc UTF-8, anche come xpdf) e il nome accentato del file vero si trova;
                             # un PDF che non si legge bene, una cartella che non c'è o un file vero di un tipo che
                             # non si legge danno «CONTROLLO INCOMPLETO» (uscita 2), mai «Niente di grave trovato»;
                             # testi in Latin-1 (con un avviso) e UTF-16 letti giusti. Dalla revisione del 29/11:
                             # un testo UTF-8 con una riga in Latin-1; estensioni in maiuscolo; un PDF con una pagina
                             # rovinata (incompleto); lettere che non sono in Latin-1 (ă, ł); un PDF con immagini (da
                             # guardare a occhio); .tsv, .sh, .yml, Excel e database (anche il -wal) letti, .xls,
                             # cartelle vuote o di sole immagini incomplete. Dalla revisione del 29/11 (win-pdf2):
                             # una tabella Cognome | Nome in un PDF, con le righe fitte (Poppler senza opzioni la
                             # scrive colonna per colonna) e rade, si trova; con un pdftotext finto che la scrive riga
                             # per riga in un modo solo, si trova in ognuno dei tre; un modo che non va: incompleto.
                             # Ognuna con il suo gemello
python prove_16.py           # 50 prove sulla 1.6: Aggiorna adesso da una cartella e da un finto GitHub su https
                             # (rimandi, errori del sito, certificati anche con certificati.pem e senza quelli di
                             # sistema, file delle versioni storpiati, Setup rovinati),
                             # installazione, esito al riavvio, novità, videoguide, installer e file delle versioni,
                             # indirizzo predefinito su GitHub e Rimetti (senza rete)
python prove_indirizzi.py    # 163 prove: l'elenco degli indirizzi (indirizzi.txt) e come risponde ogni pagina
python prove_accessi.py      # 62 prove sull'accesso dagli altri PC (1.12.10), con il programma vero in un processo a
                             # parte; le pagine del report delle sale solo con Statistiche e report, anche nel registro
python prove_canarino.py     # 5 prove: il Modo schermo non mostra mai i dati del paziente «canarino»
python prove_pagine.py       # 14 prove: moduli dentro moduli, id ripetuti, niente da internet, le righe dell'animata
python prove_mattoni.py      # 26 prove sui mattoni della veste (tappa 1-bis), ognuna con il suo mutante
python prove_senza_menu.py   # 16 prove sulle 13 pagine senza menu (tappa 2)
python prove_menu.py         # 12 prove sul menu di menu.py e sulla cornice che lo disegna (tappa 2)
python prove_confini.py      # 24 prove sui confini fra i moduli (M1): chi usa chi, letto dai sorgenti, contro
                             # moduli.py e confini.txt (123 legami da sciogliere, ognuno con il suo passo), e gli
                             # agganci (menu, campanella, esportazioni); dall'unione con la tappa 3 anche i suoi
                             # pezzi della cornice nel nucleo (_campanella.html, _domanda.html, _tasti.html)
python prove_agganci.py      # 12 prove: con gli agganci della M1 il programma fa lo stesso di prima (le notifiche
                             # e /notifiche.json, le loro aree, le nove esportazioni) contro copie ferme di d3fc35f
python prove_domande.py      # 43 prove sulle domande nella pagina (tappa 3): grep di confirm( e alert(, l'elenco,
                             # i 31 casi senza e con risposta=si, i controlli del segno letti dal codice, la
                             # checklist, la campanella e /notifiche.json
python prove_cruscotto_online.py  # 51 prove sui numeri del cruscotto online (1.12.11): i pacchetti contro il riepilogo
                             # del periodo e la cassa, la lista chiusa, nessun dato personale, gli orari di invio
python prove_cruscotto_invio.py  # 60 prove: chiavi e buste, l'invio a un GitHub finto, Configura → Cruscotto online
                             # e strumenti/prova_cruscotto_installato.py fatto girare sui sorgenti
python prove_live_json.py    # 4 prove: i due JSON del riepilogo live, chiave per chiave
python prove_dati_prova.py   # 7 prove: i dati di prova di demo.py, con l'orologio fermo
python prove_prova.py        # 13 prove sul pacchetto di prova (prova.py)
python prove_111_importa.py  # 10 prove sull'importazione da Excel (correzioni della 1.11)
python prove_111_turni.py    # 10 prove sui turni (correzioni della 1.11)
python prove_112.py          # 42 prove sugli ambulatori (1.12): matrice contro un oracolo, Excel, Metti e Togli
python prove_112_excel.py    # 8 prove sulle esportazioni in Excel
python prove_tariffari.py    # 10 prove sui tariffari dei medici (1.12.6)
python prove_15_browser.py http://127.0.0.1:5001   # 15 controlli nel browser sulle pagine della 1.5 e sui caratteri
python prove_16_browser.py http://127.0.0.1:5001   # 21 controlli: finestra dei video, pagina Aggiornamenti che si
                             # ricarica da sola, pagina d'attesa, notifica, Rimetti l'indirizzo predefinito (cambia
                             # l'indirizzo degli aggiornamenti: su un gestionale di prova a parte)
python prove_17_browser.py http://127.0.0.1:5001   # 18 controlli: codice fiscale mentre si scrive, calcolo,
                             # suggerimenti del luogo, prenotazione, pagina di controllo (salva pazienti di prova)
python prove_tendine_browser.py http://127.0.0.1:5001   # 735 controlli: le tendine sopra la pagina, a 1366x657;
                             # dalla tappa 2 anche menu, barra e linguette che non coprono niente; dalla tappa 3 i
                             # riquadri nuovi (campanella e pannello, messaggi in basso, domanda) a 1366x657, 1024 e
                             # 683, in chiaro e in scuro; dalla revisione gli errori di un modulo (un messaggio solo,
                             # nessun campo con il fuoco sotto i messaggi) e l'invito della guida sopra i messaggi;
                             # dalla pianificazione delle sale «Stampa e scarica» della Sala e dei Posti letto a
                             # 1280 e 1024, fuori dal menu; dalla revisione dell'unione con la tappa 3 i Posti letto
                             # dal loro indirizzo, ogni pagina controllata dal titolo, e i tasti rapidi al centro e
                             # per intero a 1366, 1024 e 683 su cinque pagine
python prove_cornice_browser.py http://127.0.0.1:5001   # 672 controlli: la cornice nuova (tappa 2) sulle 58
                             # pagine senza parametri a 1366x657 e su una pagina per ogni forma con parametri (circa
                             # 200), ogni pagina raggiunta con soli clic dalla home, una voce e una linguetta accese
                             # (la voce sempre in vista), i tasti G E C D e il tasto Tab, la stampa, il menu che scorre
                             # per conto suo, il menu a sole icone sotto 1200 px, la barra su una riga, il riquadro
                             # dei Turni dentro la finestra; dall'unione con la 1.12.11 /cruscotto-online/ è la sola
                             # pagina intera senza cornice, oltre al foglio della guida; il pannello degli avvisi
                             # dentro la finestra sul telefono, tutte le voci in vista anche con un nome della
                             # struttura su più righe (non salva niente)
python prove_18_browser.py http://127.0.0.1:5001   # 75 controlli sui turni: griglia, tastiera (anche due codici scritti
                             # di seguito senza aspettare), annulla e rifai, scelta del turno (dove si apre, mai
                             # coperta), schema (applicato con Ctrl+Invio), giorno a ore, schermo stretto, movimento
                             # ridotto, la domanda prima di eliminare una persona con l'apostrofo nel nome («Annulla»
                             # la lascia); dalla revisione della tappa 3 il codice sbagliato a 1366x657: un messaggio
                             # solo, il riquadro sopra i messaggi, la cella con il fuoco mai coperta; dalla verifica
                             # finale della tappa 3 la scelta con «Altro» aperto a 1366x657 (tutta nella finestra,
                             # ferma quando scorre dentro di sé). Il mese è a caso e non si svuota: lanciata più volte
                             # sullo stesso gestionale di prova, va dato un mese diverso a ogni giro (PROVE_MESE=2035-01)
python prove_19_browser.py http://127.0.0.1:5001   # 42 controlli su Dove si fa: ricerca mentre si scrive, frecce, scheda della
                             # struttura, messaggio cambiato, Copia, WhatsApp e Stampa, registro con Annulla, paziente,
                             # ricerca rapida, schermo stretto, tema scuro (segna pazienti indirizzati di prova)
python prove_191_browser.py http://127.0.0.1:5001   # 23 controlli sull'email della 1.9.1: tipo di casella con server,
                             # porta, sicurezza e istruzioni proposti, server che segue l'indirizzo, @gmail.com che passa
                             # a Gmail, tendina del tipo salvata con il modulo, schermo stretto (salva le impostazioni
                             # email della prova e poi rimette quelle di partenza)
python prove_110_browser.py http://127.0.0.1:5001   # 41 controlli sulle fasce dei turni (il martedi della prova):
                             # righe e celle alte quanto le loro fasce, ore nelle fasce libere, clic che apre il modulo
                             # a quell'ora, guida sullo schermo, agenda del medico, modulo del turno, tema scuro; e
                             # sulla giornata della segreteria a 1366x657: dove cominciano e quanto sono alte le
                             # righe di otto pagine, la freccia › sempre allo stesso posto, i nomi lunghi, il segno
                             # accanto al cognome nella stampa del Giorno
python prove_112_browser.py http://127.0.0.1:5001   # 81 controlli sugli ambulatori: matrice, «+» e «×» (mette e
                             # toglie un turno di prova), i due Excel, programmazione, esportazioni, riepilogo live e
                             # del periodo, la dashboard nel modo schermo
python prove_tariffari_browser.py http://127.0.0.1:5001   # 16 controlli: il prezzo del tariffario nella
                             # prenotazione, carica ed elimina un tariffario di prova
python prove_mattoni_browser.py http://127.0.0.1:5001   # 7 prove sui mattoni della veste, sul catalogo dei pezzi
                             # (lo avvia da sé su una porta libera: l'indirizzo non lo usa)
python prove_guida_browser.py http://127.0.0.1:5001   # 66 controlli nel browser, sui dati di prova
python prove_avvisi_browser.py http://127.0.0.1:5001   # 80 controlli sulla campanella e sui messaggi in basso (tappa
                             # 3): il numero, il nome e gli avvisi di /notifiche.json, il pannello che si apre da
                             # solo (dalla revisione: solo i nuovi, al più 4; un avviso mai visto lo apre subito; la
                             # richiesta ogni 5 minuti, con l'orologio della pagina), clic, ×, title, «Fatto» e
                             # «Domani» fermati dalla prova, anche con la tastiera; gli «ok» che spariscono (6 secondi,
                             # di più se lunghi o con «Annulla»), gli errori che restano anche oltre i 4, i doppioni, Esc
                             # della domanda con il pannello aperto da solo (non salva niente)
python prove_domande_browser.py http://127.0.0.1:5001   # 189 controlli sulle domande nella pagina (tappa 3): ogni
                             # domanda del codice con no, Esc e il sì vero su quello che la prova prepara da sé, le
                             # due di Turni, la checklist rossa (alla fine i dati di prova sono come prima, tranne una
                             # chiave del Reparto e le righe negli «Ultimi invii» del cruscotto online)
python prove_accessi_browser.py http://127.0.0.1:5001   # 51 controlli sull'accesso dagli altri PC, nel browser
python prove_report_sale_browser.py http://127.0.0.1:5001   # 70 controlli sulla pianificazione delle sale: i file
                             # del giorno, della settimana e del mese e il modello vuoto, dalle Esportazioni e da
                             # «Stampa e scarica» della Sala e dei Posti letto; dall'unione con la tappa 3, a
                             # 1366x657, la campanella, la domanda e i messaggi in basso su quelle pagine; dalla
                             # revisione dell'unione il pannello degli avvisi che si apre da solo con la
                             # tendina aperta (e al contrario), a 1366 e a 683, e la tendina con la sola tastiera; con
                             # i loro gemelli (non salva niente)
python prove_cruscotto_online_browser.py http://127.0.0.1:5001   # 1448 controlli sulla pagina del cruscotto
                             # online (1.12.11), sui pacchetti del gestionale di prova (in ora italiana) e su pacchetti
                             # inventati (non salva niente)
python prove_sicurezza_browser.py http://127.0.0.1:5001   # 10 controlli: moduli mandati da un altro sito
python prove_animazioni.py http://127.0.0.1:5001   # 55 controlli sulle animazioni
python prove_icone_animate.py http://127.0.0.1:5001   # 15 controlli sulle icone animate
python campagna.py           # 2550 casi generati, anche sulle pagine della 1.4, circa due minuti
```

In tutto 1721 prove (43 raccolte) più 2550 casi generati e 3730 controlli nel browser (21 raccolte), su Python 3.13
(alla 1.9 anche su 3.11 e 3.14). Dopo l'unione con la 1.12.11 (28/12/2026) sono state rilanciate tutte, nelle due
cartelle: tutte verdi, su Linux; dopo le correzioni della sua revisione, lo stesso giorno, quelle senza browser.
Vanno rilanciate dopo ogni modifica; ognuna crea un database usa e getta. Alcune delle più
vecchie escono con codice 0 anche se una prova non va: conta la riga finale («0 da
sistemare»), che è quella che legge `tutte_le_prove.py`.

`prove_14.py` parte, per l'aggiornamento, dallo schema esatto della 1.3. Per
l'importazione usa un'agenda costruita come quella degli interventi dell'accettazione
(sale affiancate, celle unite, telefono del chirurgo, errori di battitura, punti
interrogativi), senza dati di pazienti veri, e una rubrica CSV in codifica Windows con
titolo, due telefoni, doppioni e valori sbagliati; poi esporta un planning e lo
reimporta in un database vuoto, confrontando appuntamento per appuntamento. Le altre
aree: chiusura della giornata, lista d'attesa (300 combinazioni contro una regola scritta
a parte), spostamenti singoli e in blocco (proposte mai sovrapposte, fuori dal periodo,
nei turni), serie, cassa (pagamenti casuali contro una somma fatta a parte, Excel del
mese), documenti (tipi riconosciuti dal contenuto), moduli (date relative calcolate a
parte), provenienza, note del giorno, notifiche, ricerca rapida, agenda dei medici, e
400 moduli a caso sulle pagine nuove senza mai un errore del server.

`prove_funzioni.py` copre dodici aree: aggiornamento dallo schema esatto della 1.2
(anche con doppioni e con transazione interrotta), stati e fascia liberata, controlli e
ricerca dei pazienti, prenotazione con i campi nuovi, festivi (Pasqua confrontata con 33
date note, dal 2000 al 2285), assenze, chiusure e turni di un giorno, settimana, mese e
prima disponibilità, statistiche (ricalcolate a parte sugli stessi dati), elenco,
conferme e messaggi, orari della struttura, backup e ripristino, robustezza. La
campagna ora comprende anche le pagine nuove, con 600 indirizzi sporchi.

`prove_anagrafiche.py` è diversa dalle altre: ogni scenario parte dal database vuoto del
primo avvio, lo stesso che trova la segreteria dopo l'installazione. Le altre partono da
`seed.py`, che inserisce i medici direttamente nel database, ed è per questo che non si
erano accorte che dall'interfaccia medici e turni non si potevano inserire.

`campagna.py` genera i casi e li confronta con un oracolo indipendente o con un
invariante; raggruppa i guasti per causa e riporta la semenza che li riproduce.

`prove_personalizzazione.py` parte, per l'aggiornamento, dallo schema esatto della
tabella *strutture* della 1.1, preso dal database che quella versione creava. Con
`DETTAGLIO=1` stampa anche le note delle prove superate, e la campagna i motivi dei
moduli rifiutati.

### La rete di prove per la veste nuova (tappa 1 della base)

La veste nuova cambia classi, colori e posti delle cose, ma non deve cambiare quello che il programma fa. Prima di
toccare l'aspetto, le prove sono state rese indipendenti dall'aspetto, e ogni controllo nuovo ha un gemello che lo
vede cadere su un programma rotto apposta (un «mutante», fatto sempre su una copia):

- **i messaggi** (`flash()`) in `prove_14.py` e `prove_funzioni.py` si prendono da Flask quando il programma li fa
  (`prove_messaggi.py`); dove si vedono lo controlla `prove_sicurezza_browser.py`;
- **i controlli «non c'è»** hanno il loro gemello (`prove_gemelli.py`: `manca`, `protetto`, `sparisce`,
  `manca_nel_browser`): un controllo che dice «la parola X non c'è» passa anche se la pagina è vuota, il gemello
  guarda che X ci sia dove deve esserci;
- **le pagine senza menu** (stampe, Modo schermo, pezzi chiesti dalla pagina) restano senza menu: `prove_senza_menu.py`;
- **i tre modelli comuni** (`base.html`, `griglia.html`, `impostazioni.html`) sono uguali nelle due cartelle, e
  `prove_pagine.py` controlla che ogni pagina abbia un solo `<main id="principale">` e che le righe della sola animata
  stiano solo lì;
- **le variabili dei modelli** sono rigide nelle prove (`GESTIONALE_PROVE_RIGIDE=1`, messo da `tutte_le_prove.py`,
  `prove_dove.py` e `demo.py`): una variabile che manca ferma la pagina invece di scrivere niente;
- **i passi della guida** indicano un punto della pagina solo con `[data-guida="…"]` o con un id (`prove_guida.py`);
- **le prove nel browser** cercano menu, tendine, ricerca rapida, messaggi e domande per ruolo e nome, come un
  lettore di schermo (`aiuti_browser.py`); prima di togliere un selettore vecchio, `strumenti/equivalenza_selettori.py`
  ha visto che quello nuovo trova lo stesso elemento (413 confronti, tutti uguali, il 22/11/2026). Ogni pagina aperta
  registra le domande del browser (`prepara_domande`), quelle volute passano da `rispondi`, e una domanda che nessuno
  aspettava fa cadere la prova. L'indirizzo arriva solo da `indirizzo_di_prova`, che si ferma senza indirizzo o con
  la porta 5000; `tutte_le_prove.py` non lancia una raccolta nel browser che non passa da lì;
- **il confronto con il ramo principale** (`strumenti/confronta_rami.py`): stesse pagine, moduli, collegamenti, segni
  (`data-tasto`, `data-guida`, `role`, `aria-*`, `data-prova`), testi, JSON ed Excel, più i 9 fogli da stampare in PDF
  pixel per pixel (`strumenti/fogli_pdf.py`). I cambiamenti voluti stanno, uno per uno con il perché, in
  `strumenti/cambiamenti_approvati.txt`. Dalla tappa 2: collegamenti, segni, testi e campi dei moduli si confrontano
  senza ordine, come insiemi con le quantità (`--con-ordine` per vedere anche le cose spostate); la cornice (menu,
  barra in alto, linguette, campanella, messaggi, tasti rapidi: i contenitori con `data-cornice`, e nel programma di
  oggi `nav.menu`, `#notifiche`, `#aiuto-tasti`, `.avvisi`) si toglie da ogni pagina e si confronta una volta a parte,
  voce per voce, con la voce accesa di ogni pagina e gli indirizzi interi; le 8 pagine che si stampano con Ctrl+P
  (mese, settimana, cassa, cassa del mese, settimana, mese e riepilogo degli ambulatori, mese dei turni) si
  confrontano in PDF come i 9 fogli: 17 in tutto.

```
python strumenti/demo.py --porta 5001                      # in un'altra finestra
python strumenti/equivalenza_selettori.py http://127.0.0.1:5001   # i selettori vecchi e nuovi trovano lo stesso elemento
python strumenti/confronta_rami.py                         # alla fine: «0 diverse» e «0 diversi o mancanti»
```

Il 22/11/2026, a tappa 1 chiusa: tutte le prove senza browser e nel browser verdi nelle due cartelle, e il confronto
con il ramo principale con 607 pagine e 20 fogli da stampare, nessuno diverso oltre ai cambiamenti approvati.
Il 22/11/2026, primo passo della tappa 2 (il lanciatore pronto per la cornice nuova), dalle due cartelle: 607 pagine,
nessuna diversa; la cornice, confrontata una volta su 454 pagine, senza differenze; 49 fogli e pagine che si stampano
(i 17 tipi) in PDF, nessuno diverso. I tre mutanti, fatti su copie, sono presi: una voce del menu tolta solo dentro
`data-cornice` (6 differenze della cornice, pagine uguali), un collegamento tolto (6 pagine diverse anche senza
ordine), un colore cambiato solo in stampa su /mese (4 fogli diversi). I gemelli passano: la cornice di oggi segnata
con `data-cornice` senza togliere niente, due collegamenti scambiati di posto (diversi solo con `--con-ordine`), lo
stesso colore cambiato solo a schermo.

### Il menu in un elenco: `menu.py` (tappa 2 della base)

Dalla tappa 2 le voci del menu non sono più scritte a mano in `templates/_menu.html`: stanno in `menu.py`, con la
pagina dove portano (la funzione per `url_for`), gli argomenti che portano dalla pagina aperta (struttura, giorno e
mese, come prima), la parola, l'icona, le sezioni che le accendono, la condizione (la Sala solo se c'è una sala
operatoria), `data-tasto` e `data-guida`. Con le voci ci sono le linguette di ogni area (Agenda: Giorno, Settimana,
Mese, Elenco; Segreteria; Ambulatori; Configura) con la riga piccola di oggi, la tendina Aiuto e il collegamento
nascosto del tasto E. I moduli aggiungeranno le loro voci con `registra_voce`, senza toccare i modelli: rifiuta una
sezione, una chiave o un tasto già presi, così ogni pagina accende sempre una voce sola. Il primo passo non cambia niente
di quello che si vede: il modello disegna il menu di oggi con le stesse voci (`menu.disegno_di_oggi`: Giorno, Settimana
e Mese in fila, le altre nelle tendine, ogni tasto sul collegamento che porta alla stessa pagina), uguale byte per byte. Il terzo passo (qui sotto) lo ha tolto: le stesse voci, disegnate nella cornice nuova.

`prove_menu.py` (nel giro senza browser) prova che ogni voce, linguetta e collegamento si costruisce con `url_for`; che
ogni pagina senza parametri accende una voce sola e al più una linguetta, nell'elenco e nel menu disegnato (classe
`attivo` e `aria-current` insieme); che da una pagina della seconda struttura, in un giorno che non è oggi, ogni voce e
linguetta porta ancora struttura e giorno (un difetto così c'è stato: vedi «"Nuovo appuntamento" dalla seconda
struttura» fra i difetti); che parole, indirizzi, tasti e guide sono quelli di oggi, voce per voce, contro il menu del
ramo principale disegnato sulla stessa pagina (`prove_menu_principale.html`, la copia ferma del suo `_menu.html`); e che
la voce di un modulo, aggiunta con `registra_voce`, compare da sola nel menu. Le sole parole nuove («Agenda» per la voce
e «Elenco» per la quarta linguetta, dal piano e dalle tavole) sono scritte nella prova con il perché. `prove_guida.py`
legge i `data-guida` delle voci anche da `menu.py`.

Il 22/11/2026, secondo passo della tappa 2 (`menu.py`, senza cambiare l'aspetto), dalle due cartelle: tutte le prove
senza browser (36 raccolte, `prove_menu.py` compresa) e nel browser (13 nella normale, 15 nell'animata) verdi; il
confronto con il ramo principale con 607 pagine, nessuna diversa oltre ai cambiamenti approvati, anche con
`--con-ordine`, la cornice senza differenze e 49 fogli e pagine che si stampano in PDF, nessuno diverso; le foto di 35
pagine (172 foto) identiche a quelle del principale (nell'animata una sola diversa, uguale al rumore fra due foto del
principale: `/riepilogo-live?schermo=1` in scuro, che il menu non lo ha); l'HTML di 447 pagine del giro uguale byte per
byte a quello di prima. I 16 mutanti, fatti su copie, sono presi: una linguetta con l'argomento sbagliato, gli indirizzi
scritti a mano invece che da `url_for`, due voci accese (nell'elenco e nel disegno), una linguetta «fuori» accesa, la
classe `attivo` senza `aria-current`, Turni senza la struttura, il giorno che torna a oggi, la ricerca rapida senza la
struttura, una parola, una riga piccola, i tasti C ed E tolti, un `data-guida` tolto da `menu.py` (lo prende
`prove_guida.py`), la copia ferma del principale cambiata, `registra_voce` che accetta una sezione già presa.

### La cornice nuova: menu a sinistra, barra in alto, linguette (tappa 2 della base)

Dal terzo passo della tappa 2 le pagine di oggi stanno dentro la cornice delle tavole Nefro-*: il menu a sinistra, la
barra in alto e le linguette dell'area in cima al contenuto. Le pagine non cambiano: stessi indirizzi, moduli, campi,
bottoni e dati; cambia solo quello che hanno intorno.

- **Il menu** (`templates/_menu.html`, da `menu.py`): largo 248 px, con il logo della struttura (o il suo nome se non
  ha logo) e sotto «Agende» con il nome; le voci con la loro icona di Lucide (nove nuove in `_icone.html`, da
  `strumenti/genera_icone.py`; una, `bell`, è già lì per la campanella della tappa 3 e nessuna pagina la usa), alte 40 px, in tre gruppi: «Agende» (Oggi, Agenda, Sala), «Aree» (Pazienti, Turni,
  Ambulatori, Dove si fa, Segreteria con il numero da confermare, Cassa, Statistiche) e in fondo Aiuto (che resta una
  tendina, con le quattro voci di prima, e si apre a destra del menu) e Configura. Resta fermo mentre la pagina scorre;
  a 1366×657 si vedono tutte le voci (dalla 1.13 sono un poco più basse, 36 px, quando la finestra è bassa); in una
  finestra ancora più bassa si stringono fino a 28 px, e solo sotto i 555 px circa scorre per conto suo la parte delle
  voci, mentre Aiuto e Configura restano in fondo, e
  la voce della pagina aperta è sempre in vista (`gestionale.js` sposta la parte delle voci, mai la pagina). Sotto
  1200 px solo le icone (72 px; il nome resta per i lettori di schermo e compare sotto il mouse) e al posto del
  logo le iniziali della struttura (il nome resta per i lettori di schermo); sotto 600 px (il telefono) il menu torna
  in alto, su una riga di icone. Resta un solo `<nav class="menu" aria-label="Pagine">`, che serve alla guida; il
  menu intero, con il logo (`alt=""`: il nome è scritto sotto), è un `<aside aria-label="Menu">`. Il logo
  tiene le sue proporzioni dentro 216×36 px (`align-self: flex-start`: nella colonna del marchio si sarebbe allargato
  fino a 216 px).
- **La barra in alto** (`_barra.html`, alta 62 px): il percorso (struttura › voce › linguetta; la struttura solo per
  le aree che ne hanno una; i segni › li disegna il foglio di stile), la ricerca rapida di prima (stesso campo, stessi
  pezzi chiesti mentre si scrive, stesso tasto /) e il posto della campanella, che arriva nella tappa 3: fino ad allora
  le notifiche restano quelle di prima, in basso a destra (nella pagina vengono dopo il contenuto, `_notifiche.html`:
  con il tasto Tab si passa dal menu alla ricerca, alle linguette e alla pagina, e solo dopo alle notifiche). Dai 600 px
  in su la barra resta su una riga: il percorso va a capo dentro il suo spazio.
- **Le linguette** (`_linguette.html`, con il pezzo linguette di `_pezzi.html`): Agenda (Giorno · Settimana · Mese ·
  Elenco), Segreteria, Ambulatori e Configura passano dalle tendine alle linguette, con gli stessi indirizzi; la riga
  piccola di prima è il suggerimento sotto il mouse. Nella Segreteria l'Elenco del giorno ha la freccina: si apre
  nell'Agenda (e lì accende l'Agenda, non più la Segreteria). Per ora `base.html` le mette in cima al contenuto, nel
  blocco `linguette`, sopra il titolo della pagina; nelle tappe 4-9 ogni area le sposta sotto il suo titolo, come
  nelle tavole. È uno scostamento voluto dalla decisione «Cornice (2-3)» («le linguette stanno sotto l'h1»), rinviato
  alle tappe 4-9 e scritto in `piano/DECISIONI-VESTE.md`: le teste delle pagine cambiano lì, area per area.
- **I tasti**: G sull'Agenda, C sulla Segreteria (porta alle Conferme), D su Dove si fa, E su un collegamento nascosto
  della cornice (l'Elenco del giorno); gli altri restano nelle pagine.
- **Colori**: quelli della struttura con le varianti di `marchio.tema` (la voce accesa sul suo fondo tenue si legge
  con ogni colore: `prove_mattoni.py` lo prova su 444 colori, in chiaro e in scuro); nessun colore scritto a mano nei
  file nuovi; tema scuro dai gettoni. Il logo della pagina (in cima a 34 pagine) a schermo si nasconde, perché c'è già
  nel menu; in stampa resta. «Prima volta qui?» della guida si sposta accanto al menu.
- **In stampa** la cornice sparisce e la pagina comincia dal bordo, come prima (la griglia della cornice vale solo a
  schermo).
- **Dove si fa**: la scheda della struttura comincia sotto la barra in alto (prima sotto il menu, che ora è alto quanto
  la finestra: sarebbe finita fuori dallo schermo); scorrendo la pagina sale in cima.
- **Animata**: la riga bianca sotto le voci del menu in alto non c'è più (nel menu chiaro a sinistra non si vedrebbe);
  restano il fondo che cambia piano, la tendina che scende e il numero che rimbalza.

Le regole del menu di prima (`.menu` di `stile.css` e `tema-scuro.css`) arrivano ancora sul nav, che tiene la classe
`menu`: `veste.css` le riscrive tutte, proprietà per proprietà; la tendina Aiuto si apre ancora con le loro regole.

Le prove: `prove_menu.py` legge anche la cornice disegnata (le voci e le linguette accese sono le stesse di `menu.py`,
ogni collegamento è una voce di `menu.py`, le icone ci sono, il primo `data-tasto` di G, E, C e D porta dove deve);
`prove_tendine_browser.py` controlla che menu, barra e linguette non coprano niente della pagina e che niente copra le
loro voci, a 1366×657, 1024 e 683, in cima e in fondo alla pagina, su tutte le pagine del menu e delle linguette, che
i quattro tasti portino alla pagina giusta e che in stampa la cornice sparisca; `prove_19_browser.py` che la scheda di
Dove si fa sia dentro la finestra; `prove_guida_browser.py` la tendina Aiuto e il tasto C. Ognuna con il suo gemello.
Le prove nel browser trovano menu, voci e linguette con gli aiuti di `aiuti_browser.py` (`vai_dal_menu` passa dalla voce
e dalla linguetta), quelle senza browser con `prove_cornice.py`. In `strumenti/equivalenza_selettori.py` le coppie della
cornice di prima (le tendine Segreteria, Ambulatori e Configura, la classe `attivo`) non hanno più senso: con la cornice
nuova lo strumento le salta da sé, lo dice, e resta verde sulle parti di pagina. Il lanciatore confronta la cornice a
parte: i cambiamenti voluti (le voci che diventano linguette, la ricerca nella barra, «Agende», «Aree», il percorso, le
voci accese) sono in `strumenti/cambiamenti_approvati.txt`, con il perché; dalla tappa 2 una regola può valere solo per
la cornice (`chiave@cornice`) o solo per un tipo di pagina (`accese@/giorno/N-N-N/elenco?struttura`).

Il 22/11/2026, terzo passo della tappa 2 (la cornice nuova), dalle due cartelle: tutte le prove senza browser (36
raccolte) verdi; nel browser 13 raccolte nella normale e 15 nell'animata, tutte verdi (`prove_tendine_browser.py` 283
controlli, `prove_guida_browser.py` 62, `prove_112_browser.py` 81, `prove_19_browser.py` 42); il confronto con il ramo
principale dalle due cartelle con 607 pagine e nessuna diversa (anche con `--con-ordine`), la cornice senza differenze fuori dai cambiamenti
approvati (457 parti approvate, 30 regole di cui 24 solo per la cornice) e 49 fogli e pagine che si stampano in PDF,
nessuno diverso; `strumenti/equivalenza_selettori.py` 215 confronti, 215 uguali; le foto di 31 pagine (tutte quelle
del menu e delle linguette) a 1366×657, 1024 e 683, in chiaro e in scuro, nelle due varianti (372 foto), senza errori
JavaScript. Le prove senza browser che leggevano il menu di prima nell'HTML (`prove_14.py`, `prove_143.py`,
`prove_15.py`, `prove_16.py`, `prove_19.py`, `prove_112.py`, `prove_guida.py`, `strumenti/prove_installato.py`) ora lo
leggono con `prove_cornice.py`: due controlli «non c'è» sarebbero passati da soli (cercavano `<nav class="menu">` e
`>Sala</a>`, che la cornice nuova non scrive più), e i loro gemelli se ne sono accorti. I 13 mutanti, fatti su copie,
sono presi: il collegamento nascosto del tasto E tolto, una linguetta accesa anche in un'altra pagina (`registra_linguetta`
la rifiuta), le linguette senza `aria-current` o fuori da `data-cornice`, una voce che torna a oggi, la voce accesa senza
`aria-current`, il contatore senza numero, un'icona che non c'è, il logo della pagina nascosto fuori dalla cornice, un
colore scritto a mano nella barra; nel browser la scheda di Dove si fa sotto il menu (come faceva `dove.js`), la cornice
che resta in stampa, la barra in alto ferma sopra la pagina.

Il quarto passo della tappa 2 sono le prove della cornice nuova, ognuna con il suo mutante preso.
`prove_cornice_browser.py` (nel browser, subito dopo `prove_tendine_browser.py`; non salva niente) apre a 1366×657 tutte
le pagine senza parametri di `indirizzi.txt` che rispondono con una pagina intera (53; i pezzi chiesti dalle pagine, i
JSON e gli Excel li salta e li conta). Per ognuna controlla:

- la cornice nuova al suo posto: il menu a sinistra, largo 248 px e alto quanto la finestra; la barra in alto, alta 62
  px, con la ricerca; la pagina accanto e sotto. Solo la guida da stampare (`/aiuto/stampa`) resta senza cornice;
- nessun errore JavaScript e nessun errore nella console;
- una voce accesa e, se la pagina ha le linguette, una linguetta sola (e le linguette ci sono in tutte le pagine di
  Agenda, Segreteria, Ambulatori e Configura);
- il menu che scorre per conto suo: scorrendolo la pagina non si muove, l'ultima voce si raggiunge, Aiuto e Configura
  restano in fondo; scorrendo la pagina il menu resta fermo; niente della cornice esce dal bordo destro e la pagina non
  viene spinta di lato (dalla rifinitura dei Turni del 28/12/2026 nemmeno la scheda di una persona, che scorreva di 805
  px per le radio larghe);
- in stampa la cornice non si vede e la pagina comincia dal bordo, larga quanto il foglio.

Poi, partendo dalla home e solo con clic, raggiunge ogni pagina: le 30 che stavano nel menu di prima (una lista scritta
nella prova, non presa da `menu.py`) dal menu e dalle linguette, e dopo ogni clic controlla che nella pagina nuova sia
accesa proprio la voce o la linguetta cliccata; le altre 28 con un clic in più dentro una di quelle pagine. Solo
`/sposta/avvisi` si apre soltanto dopo uno spostamento, che salva: la prova la apre direttamente. I tasti G, E, C e D,
premuti da cinque pagine (tre della seconda struttura, in un giorno che non è oggi), portano alla pagina giusta e lì
accendono la voce e la linguetta giuste; dalla seconda struttura ogni voce e linguetta che porta la struttura la porta
ancora. A 1199, 1024 e 683 px il menu è a sole icone (largo al più 80 px; i nomi non si vedono, ma si trovano per ruolo e
nome e stanno nel title; al posto del logo le iniziali); a 1200 px è largo, con i nomi. Ogni pagina registra le domande
del browser, e nessuna è attesa. I 18 gemelli guastano apposta la pagina (il menu tolto, due voci o due linguette accese,
il menu in stampa, la colonna del menu vuota in stampa, il menu che non scorre o non resta fermo, l'ultima voce che non
si raggiunge, un pezzo largo nel menu, la pagina spinta di lato, un errore JavaScript, una linguetta che porta altrove, il
tasto G tolto, una voce senza la struttura, i nomi visibili nel menu stretto, una domanda inattesa, una pagina della
Segreteria senza linguette) e il controllo lo vede. Nell'animata le misure si prendono quando la pagina ha finito di
entrare: mentre entra, un pezzo spostato in giù allunga la pagina e in fondo il menu salirebbe di 10 px; il modo stampa fa
ripartire le animazioni, per questo la stampa si guarda per ultima.

`prove_menu.py` ora vuole una linguetta accesa (non più «al più una») in ogni pagina di una voce che ha le linguette, e
legge la struttura anche solo dal disegno, senza `menu.py` (tranne Pazienti e Configura, scritti nella prova).

Il 22/11/2026, quarto passo della tappa 2 (le prove), dalle due cartelle: tutte le prove senza browser verdi (36 raccolte,
1384 prove e 2550 casi della campagna); nel browser 14 raccolte nella normale (1045 controlli) e 16 nell'animata (1110),
tutte verdi (`prove_cornice_browser.py` 385 controlli in tutte e due; nell'animata `prove_110_browser.py` è caduta una
volta, con il confronto fra i rami acceso insieme, sul «libero» che compare passando il mouse, ed è passata nei tre giri
rifatti da sola); il confronto con il ramo principale dalle due cartelle con 607 pagine e nessuna diversa (196 solo per i
cambiamenti approvati), la cornice senza differenze (457 parti approvate) e 49 fogli e pagine che si stampano in PDF,
nessuno diverso. I sei mutanti, fatti su copie, sono presi (prima tutte verdi): Turni senza la struttura in `menu.py`
(`prove_menu.py` 2 prove su 7, `prove_cornice_browser.py` 3 controlli), Statistiche sempre accesa in `_menu.html` (3 su 7;
107 controlli), il tasto G tolto in `menu.py` (3 su 7; 5, e `prove_tendine_browser.py` 1), il menu rimesso in stampa in
`veste.css` (52; `prove_tendine_browser.py` 4), il menu stretto solo sotto 1024 px invece che sotto 1200 (6, a 1199 e a
1024 px), Lista d'attesa che porta alla Prima disponibilità (2 su 7; 3). Rifatti anche tre mutanti delle raccolte della
tappa 1, che con la cornice nuova prendono ancora il difetto: il clic su una tendina che non la apre, ora Aiuto e
«Stampa e scarica» (`prove_tendine_browser.py` 124 controlli, `prove_guida_browser.py` 3), Esc che non chiude la tendina
Aiuto (`prove_guida_browser.py` 1), il menu nel modo schermo del riepilogo live (`prove_112_browser.py` 2).

### La revisione della tappa 2: correzioni e cose rimandate

Tre revisori (equivalenza con il ramo principale, uso, piano) hanno guardato la tappa 2; ogni problema è stato
riprodotto prima di toccarlo. Corretti, ognuno con la sua prova e il suo gemello o mutante:

- **il lanciatore** confronta gli indirizzi della cornice di ogni pagina per forma (`indirizzi_per_forma`), non più
  per voce: le voci che hanno cambiato nome (Giorno → Agenda, le voci delle tendine che diventano linguette e perdono
  la riga piccola) non si appaiavano mai, e un errore di struttura o di giorno su di loro passava. In più, su ogni
  pagina con il menu nuovo, una sola voce accesa e al più una linguetta (`accese_fuori_posto`), senza regole che lo
  approvino (la regola «aggiunto accese@cornice menu «Agenda»» da sola accettava l'Agenda accesa ovunque);
- **il percorso della barra in alto** ha la sua prova (`prove_menu.py`): la struttura della pagina letta dal database,
  la voce e la linguetta accese lette dal disegno;
- **la voce accesa** del menu sempre in vista a 1366×657 (Statistiche stava tutta sotto il bordo, Cassa a metà);
- **i Turni**: il riquadro che scorre finisce dentro la finestra (prima 70 px sotto il bordo, con la sua barra di
  scorrimento di lato fuori vista);
- **la barra in alto** resta su una riga dai 600 px in su (fra 683 e 760 px il posto della campanella andava a capo:
  118 px invece di 62);
- **il contorno del fuoco** della tastiera nel menu e sulle linguette è il colore della struttura come testo
  (`--v-fuoco`): con un verde o un azzurro scendeva sotto 3:1; `prove_mattoni.py` lo prova su 444 colori;
- **tasto Tab e lettori di schermo**: le notifiche vengono dopo la pagina (`_notifiche.html`), il menu è un
  `<aside aria-label="Menu">` con il logo `alt=""`, e nel menu stretto il nome della struttura resta per i lettori;
- **la linguetta Elenco** dell'Agenda ha il suo title («tutti gli appuntamenti in ordine di ora»), e `prove_menu.py`
  controlla che ogni linguetta porti la riga piccola del menu di prima;
- **`menu.py` per i moduli**: una linguetta si può accendere per pagina (`pagine=`, per le quattro linguette della
  Cassa nella tappa 6, tutte sulla sezione «cassa»); la condizione vale anche per linguette, voci della tendina e
  collegamenti nascosti (con il loro tasto); `registra_voce` rifiuta una voce senza icona o con un'icona che non c'è
  in `_icone.html`; le notizie su come era il menu di prima (servivano solo alle prove) stanno in `prove_menu.py`;
- **`prove_cornice_browser.py`** apre anche una pagina per ogni forma d'indirizzo con parametri (la scheda del
  paziente, l'appuntamento, Sposta, le guide, i giorni e le strutture…), presa dai collegamenti: cornice, voce accesa,
  nessun errore JavaScript, niente che scorre di lato per colpa della cornice.

Rimandati, con il motivo (da dire a Giovanni):

- **le linguette sotto il titolo della pagina** (decisione «Cornice (2-3)»): nella 1.13 restano sopra il titolo, nello
  stesso punto in tutte le aree. Scritto in `piano/DECISIONI-VESTE.md`;
- **le colonne dei Turni a 1366**: fatto nella 1.13, il mese ci sta tutto (sotto 1360 px la griglia scorre nel suo
  riquadro);
- **le mezz'ore del Giorno**: fatto nella 1.13, a 1366×657 se ne vedono intere quante nella 1.12.9 (con gli stessi dati,
  9 righe nei giorni a mezz'ore e 10 in quelli con le fasce da 15 minuti);
- **l'Elenco del giorno** scorreva di lato sotto 1250 px: fatto nella 1.13, non scorre più neanche a 1024; la soglia del
  menu stretto (1200 px) è una decisione presa;
- **Riepilogo live** (la linea del tempo usciva di 66 px a 1366) e **la griglia del Giorno** (8 px): fatto nella 1.13;
- **le frasi della guida** (fatto nella 1.13) che descrivono la cornice di prima («Menu Mese» due volte, «la casella Cerca nel menu», «il
  numero arancione» della Segreteria, il passo «Il giorno» che illumina la voce Agenda): nella tappa 10, con le
  immagini e i video della guida. La guida da stampare (`/aiuto/stampa`) è uno dei 9 fogli che il lanciatore confronta
  in PDF pixel per pixel, e in questa tappa deve restare identica; i passi trovano tutti il loro punto;
- **la zona delle notifiche** è una regione «Notifiche» anche quando è vuota: la campanella della tappa 3 la sostituisce
  (le prove nel browser la cercano proprio per ruolo e nome);
- **un modulo con una linguetta in Configura** (M2, «Aree e accessi») ha bisogno di una sua sezione dentro la voce
  Configura: `registra_linguetta` rifiuta una linguetta che si accende fuori dalla sua voce, e oggi non c'è un modo di
  aggiungere una sezione a una voce già registrata (da fare in M1-M2).. Fatto all'unione con l'accesso dagli altri PC
  (22/11): `menu.registra_sezioni` dà a una voce una sezione per la linguetta di un modulo, e «Aree e accessi» si accende
  sulla sezione «accessi» (sotto, «L'unione della tappa 2 con l'accesso dagli altri PC»)

Il 22/11/2026, dopo le correzioni, dalle due cartelle: tutte le prove senza browser verdi (36 raccolte, in 717 e 711 s;
`prove_menu.py` 11 prove, `prove_mattoni.py` 22); nel browser 14 raccolte nella normale (1285 controlli,
`prove_cornice_browser.py` 625, con 202 pagine con parametri) e 16 nell'animata (1350), tutte verdi (nell'animata, con
le due cartelle provate insieme, `prove_cornice_browser.py` è caduta una volta sul menu che in fondo alla pagina dei
turni del giorno sale di 10 px mentre la pagina entra, il caso già scritto qui sopra, ed è passata da sola: 625 su 625);
il confronto con il ramo principale dalle due cartelle con 607 pagine e nessuna diversa (196 solo per i cambiamenti
approvati), la cornice senza differenze (457 parti approvate, 31 regole di cui 25 solo per la cornice) e 49 fogli e
pagine che si stampano in PDF, nessuno diverso. I mutanti della revisione, fatti su copie, sono presi: le linguette
delle tendine che portano alla struttura 1 (M1) e l'Agenda accesa anche nelle pagine di Pazienti (M3) dal lanciatore
(71 differenze della cornice, prima 0) e da `prove_menu.py` (6 prove su 11); il percorso con la struttura della prima
pagina (M2) da `prove_menu.py` (1 su 11); nel browser, su un gestionale di prova fatto da una copia, la voce accesa non
portata in vista, il riquadro dei Turni alto come prima, la barra che va a capo e le notifiche prima della pagina
(`prove_cornice_browser.py`, 23 controlli).

La verifica finale della tappa 2 (22/11/2026), fatta da capo senza guardare i resoconti, ha trovato un difetto che
nessuna prova vedeva: **il logo della struttura nel menu era tirato in largo**. Il marchio è una colonna flex, e il
logo (largo «auto», al più 216×36 px) si allungava fino alla larghezza della colonna mentre l'altezza restava al più
36 px: il logo dei dati di prova (6 a 1) usciva largo il 13% in più, uno quadrato (come quello inventato del pacchetto
di prova) diventava un'ellisse piatta. Corretto con `align-self: flex-start` su `.v-marchio-logo` (`veste.css`).
`prove_cornice_browser.py` (4-bis) misura il logo a 1366 e a 1200 px: quello dei dati di prova e, sostituiti solo nel
browser con `page.route` (non si salva niente), uno quadrato, uno alto e uno larghissimo devono avere le proporzioni
del file e stare in 216×36 px; il gemello rimette il difetto (`align-self: stretch`) e lo vede. Il mutante, su una
copia senza la correzione, rompe 6 controlli su 634 (tutti i loghi tranne il larghissimo, che il difetto non tocca).

### L'unione della tappa 2 con l'accesso dagli altri PC (22/11/2026)

I due lavori erano partiti dallo stesso punto (b52870b): la tappa 2 (la cornice nuova, `menu.py`) e l'accesso dagli
altri PC (`accessi.py`, ramo `ccr-interfaccia`). L'unione tiene tutte e due le parti, file per file (`app.py`:
`menu.collega` e `accessi.installa`; `gestionale.js`: la voce accesa in vista e i moduli da solo guardare; il lanciatore:
la cornice senza ordine e le regole «nuova» e «foglio», con la cornice di una pagina nuova solo nel catalogo di qui;
tutte le regole approvate e tutte le raccolte nuove dei due lati), e poi le fa lavorare insieme:

- **«Aree e accessi» è la settima linguetta di Configura** (dal 28/12, con «Cruscotto online», l'ottava), registrata da
  `accessi.py` con `menu.registra_linguetta` su una sezione sua («accessi», data alla voce Configura con
  `menu.registra_sezioni`, la funzione che mancava ai moduli, qui sopra fra i rimandati) e con la condizione
  `sul_pc_principale`. Il bottone in *Impostazioni* resta. Il rifiuto e
  la pagina d'attesa dicono `PERCORSO_PAGINA`, «Configura → Aree e accessi», e così la guida «Far usare il programma
  dagli altri PC» (il riassunto e il primo passo; il passo indica la voce Configura con `data-guida`). L'immagine e il
  video di quella guida mostrano ancora il bottone di Impostazioni: si rifanno nella tappa 10 con le altre (nessuna
  prova li vuole uguali al testo).
- **Dalla rete il menu mostra solo le pagine dell'utente**: la condizione per pagina di `menu.py`
  (`menu.condizione_per_pagina`, data da `app.py`: `accessi.si_apre`) vale per voci, linguette, voci della tendina Aiuto
  e collegamenti nascosti dei tasti, con l'area della pagina presa dal censimento (`accessi.area_della_pagina`: il Modo
  schermo con il menu vuole Ambulatori e dashboard, il Sistema mai). Una funzione sola, nessuna lista a mano. Una voce la
  cui pagina non si apre porta alla prima delle sue linguette che si apre, senza il suo tasto (Configura a chi ha solo
  Email e WhatsApp, Ambulatori a chi ha solo Statistiche e report, Segreteria a chi ha solo l'Agenda: Prima
  disponibilità), e senza linguette che si aprono non c'è. «Ambulatori → Esportazioni in Excel» sparisce a chi non ha
  Statistiche e report. Sul PC principale la condizione è sempre vera: il menu è quello della tappa 2, byte per byte
  (`z_menu_per_area` lo confronta con il menu senza condizione).
- **La cornice dalla rete**: il nome, «La mia password» ed «Esci» stanno nella barra in alto, dopo la ricerca
  (`_utente_rete.html` dentro `_barra.html`, `data-cornice="barra"`), non più sopra la pagina; si vedono l'icona e il
  nome, «Entrato da un altro PC come» resta per i lettori di schermo e nel title (scritto per intero, a 1366 px il
  percorso andava a capo). L'accesso, la propria password, il rifiuto (una pagina a sé) e il Modo schermo non hanno la
  cornice, e nemmeno quella riga. Sotto 1024 px la barra dalla rete va su più righe dentro di sé (a 683 px 114 px: il
  percorso a capo), senza far scorrere la pagina di lato.

Le prove: in `prove_accessi.py` `z_menu_per_area` (per ognuna delle 12 aree un utente che ha solo quella, dalla sua
prima pagina, segue ogni voce e linguetta della cornice: tutte 200, almeno una della sua area, niente tolto che per lui
si apre; sul PC il menu identico a quello senza condizione, con le 7 linguette di Configura (8 dal 28/12);
gemello: senza la condizione le voci delle altre aree portano al 403), `z_menu_voce_al_posto` e
`z_cornice_dalla_rete`; in `prove_menu.py` `m_condizione_per_pagina` (la condizione su un menu costruito, e
`registra_sezioni` con i suoi rifiuti);
in `prove_accessi_browser.py` la linguetta dal menu, la riga dell'utente nella barra su una riga a 1366 e 1024 px (il
gemello la sposta sopra la pagina), il menu dalla rete seguito tutto, le pagine senza cornice. I mutanti, fatti su una
copia in /dev/shm, sono presi tutti: la condizione per pagina tolta alle linguette, alla tendina Aiuto, ai collegamenti
nascosti o alle voci, la voce al posto con il suo tasto, `app.py` che non la dà al menu, la condizione propria di «Aree
e accessi» tolta, la riga dell'utente sopra la pagina, il percorso di prima nel rifiuto.

Il 22/11/2026, dopo l'unione e l'integrazione, dalle due cartelle: tutte le prove senza browser verdi (37 raccolte, in
765 e 762 s; `prove_accessi.py` 57 prove, `prove_menu.py` 12); nel browser, con le due cartelle provate insieme (porte
5501 e 5502), 15 raccolte nella normale (1366 controlli; `prove_cornice_browser.py` 652, `prove_accessi_browser.py` 46)
e 17 nell'animata (1431), tutte verdi; il confronto con il ramo principale dalle due cartelle con 610 pagine e nessuna
diversa (206 solo per i cambiamenti approvati, 43 regole di cui 26 solo per la cornice), la cornice senza differenze
(457 parti approvate) e 49 fogli e pagine che si stampano in PDF, nessuno diverso (la guida da stampare con le 2 pagine
della guida nuova, approvata dalla sua regola «foglio»); `allinea_animata.py`: 262 file comuni, tutti uguali.

### La revisione dell'unione: correzioni e cose rimandate (22/11/2026)

Due revisori hanno guardato l'unione (niente perso dai due lati; l'accesso dagli altri PC con la cornice nuova) e hanno
trovato 8 problemi. Ognuno è stato riprodotto prima di toccarlo (sul gestionale di prova, con utenti inventati e
le pagine aperte dall'indirizzo di questo PC fuori da 127.*, come da un altro PC). Corretti, ognuno con la sua prova e
il suo gemello o mutante:

- **il commento di `base.html` e `CLAUDE.md`** dicevano «le 11 pagine senza menu»: sono 13 (i 9 fogli da stampare, le 2
  della dashboard nel Modo schermo, l'accesso e la propria password dagli altri PC). `prove_senza_menu.py` vuole lo
  stesso numero dei modelli in tutti e due (il gemello: con 11 cade);
- **il lanciatore lancia ogni raccolta della cartella**: nessuno controllava `SENZA_BROWSER` e `NEL_BROWSER`, e togliere
  `prove_accessi.py` dall'elenco (proprio la riga del conflitto) lasciava «36 prove lanciate: tutte andate».
  `tutte_le_prove.fuori_elenco()` vuole in un elenco ogni `prove*.py` che non è un aiuto (`AIUTI`: `prove_cornice.py`,
  `prove_dove.py`, `prove_gemelli.py`, `prove_messaggi.py`) e ogni file che scrive la riga finale di una raccolta; lo
  dice all'inizio di ogni giro completo (riga «elenco delle raccolte», KO se non torna) e lo prova `prove_mattoni.py`
  (il gemello toglie una riga per volta dai due elenchi, un aiuto dal suo, scrive un nome in due elenchi, e in una
  cartella finta una raccolta con un altro nome e un aiuto con la riga finale);
- **il giro della guida sullo schermo** (Aiuto → «Guida di questa pagina», l'invito «Fai il giro» in Oggi) finiva con
  «La guida con le immagini», verso `/aiuto/<guida>`, che è dell'area «Guida e aiuto»: chi non l'aveva finiva su un 403.
  `guida.passi_json` ora dà l'articolo vuoto se `guida.articolo` non si apre, e `guida.js` mostra il collegamento solo
  se c'è (`z_rv_guida_con_le_immagini_solo_con_la_guida`, per tutte le 46 guide; gemelli: con la Guida e sul PC
  l'articolo c'è, e aperto a mano senza la Guida è un 403);
- **i Turni da guardare**: la riga diceva «I campi e i bottoni per salvare sono spenti», ma la griglia restava attiva (il
  clic apriva la scelta, una lettera mandava il salvataggio, rifiutato con un 403) e c'erano «Aggiungi» e gli Strumenti
  che cambiano. Ora la griglia della settimana e del mese e la vista del giorno hanno `data-solo-guardare` con il motivo
  (`accessi.solo_guardare('turni')`, vuoto sul PC e per chi può salvare): `turni.js` non apre la scelta e non ascolta i
  tasti («Turno a…» spento), `gestionale.js` mette il motivo nel title e nella riga in cima; «Aggiungi», «Schema a
  rotazione…», «Copia la settimana prima» e la riga «Clic su una cella…» non ci sono (Stampa e Scarica in Excel sì).
  Prove: `z_rv_turni_solo_guardare` (gemelli: con «modificare» e sul PC tutto c'è, e sul PC l'HTML è identico) e, nel
  browser, `prove_accessi_browser.py`: clic su una cella e tasto M, nessuna scelta e nessun POST; il gemello dal PC
  salva il turno e Ctrl+Z lo toglie;
- **il nome della parte per le pagine di più aree**: il cambio di stato vale per Agenda o Segreteria, e la riga «solo
  guardare», il title dei bottoni e il rifiuto dicevano sempre «Agenda», anche a chi ha solo la Segreteria. Ora
  `accessi.nome_della_parte` dice la parte da cui viene il livello, in `livello_modulo` e in `controlla_accesso`
  (`z_rv_nome_della_parte_doppia`; gemello: con la sola Agenda si dice ancora «Agenda»);
- **la ricerca rapida dalla rete**: a chi non ha Agenda, Pazienti né Dove si fa rispondeva sempre «Nessun risultato.»,
  anche per un paziente che c'è (i risultati si tolgono dopo, nel filtro). Ora nella barra c'è solo se almeno una delle
  pagine dei suoi risultati si apre (`accessi.ricerca_utile`, `PAGINE_RICERCA_RAPIDA`); l'«if» sta dentro le righe di
  `_barra.html`, e sul PC l'HTML è quello di prima. `z_rv_ricerca_solo_se_serve` prende le pagine dagli `url_for` di
  `cerca_tutto` e di `dovesifa.per_ricerca_rapida` e dai risultati veri sul PC; tre utenti senza quelle aree non hanno
  la ricerca, tre con una sola sì;
- **la barra in alto dalla rete** andava su due righe (66 px invece di 62) anche a 1280 e a 1200 px sulle pagine con il
  percorso lungo (Ambulatori › Pianificazione della settimana, Segreteria › Chiusura della giornata…), e con un nome
  lungo anche Segreteria › Conferme. Ora, solo con la riga dell'utente: la ricerca larga 240 px (almeno 160), il nome al
  più 9em, e il percorso su una riga, dove si accorcia con i puntini solo il nome della struttura. Sul PC niente cambia.
  `prove_accessi_browser.py` misura la barra (62 px) a 1366, 1280, 1200, 1199 e 1024 px su sei pagine, con un utente
  dal nome di 38 lettere; il gemello rimette lo stile di prima e a 1280 la vede andare a capo.

Rimandato, da decidere con Giovanni (scritto in `piano/DECISIONI-VESTE.md`, Configura):

- **le linguette di Configura su due righe** sul PC principale: il 22/11 erano 7, e a 1200 e a 1024 px «Aree e accessi»
  andava da sola sulla seconda riga (le pagine di Configura scendono di 38 px); lo stesso alle 7 della Segreteria. Con
  «Cruscotto online» sono 8, e succedeva anche a 1366 e a 1280 px. Risolto il 28/12 in `veste-pagine.css`: dai 1200 px in
  su, quando sono tante, c'è meno spazio ai lati di ognuna. Una riga da 1264 px in su per Configura, da 1108 per la
  Segreteria; a 1024 px restano due.

Resta com'era, da sapere: chi ha l'Agenda senza i Pazienti ha la ricerca rapida (trova giorni e medici), ma cercando
il nome di un paziente legge «Nessun risultato.».

Le verifiche, il 22/11/2026, dalle due cartelle: tutte le prove senza browser verdi (37 raccolte, in 789 e 780 s, con la
riga nuova «elenco delle raccolte» OK; `prove_accessi.py` 61 prove, `prove_mattoni.py` 24, `prove_senza_menu.py` 16); nel
browser 15 raccolte nella normale (1370 controlli; `prove_accessi_browser.py` 50) e 17 nell'animata (1435), tutte verdi
(nell'animata le stesse raccolte, nello stesso ordine e con lo stesso giudizio della riga finale, lanciate una per una
con un TMPDIR corto: sotto la cartella del giro del lanciatore il percorso del socket di Chromium passa i 107
caratteri); il confronto con il ramo principale dalle due cartelle con 610 pagine e nessuna diversa (206 solo per i
cambiamenti approvati, le stesse 43 regole: sul PC principale niente è cambiato), la cornice senza differenze (457 parti
approvate) e 49 fogli e pagine che si stampano in PDF, nessuno diverso (1 approvato, la guida da stampare);
`allinea_animata.py`: 262 file comuni, tutti uguali. I mutanti, ognuno su una copia in /dev/shm, sono presi tutti:
«11 pagine» nel commento (`prove_senza_menu.py`); `prove_accessi.py` tolto da `SENZA_BROWSER` (`prove_mattoni.py`, e la
riga «elenco delle raccolte» KO in testa al giro); l'articolo della guida sempre dato, la griglia dei Turni senza segno,
«Schema a rotazione…» a chi guarda, il nome sempre della prima area, la ricerca sempre, `PAGINE_RICERCA_RAPIDA` senza
Dove si fa (`prove_accessi.py`, una prova ciascuno); nel browser, su gestionali di prova fatti dalle copie, `turni.js`
senza il ritorno per «solo guardare» (il clic e la M mandano il salvataggio: 3 controlli su 50) e `veste.css` senza le
regole nuove (la barra a 66 px, con il nome lungo già a 1366: 1 su 50).

La verifica finale dell'unione (22/11/2026, indipendente: ogni numero rifatto da capo, senza fidarsi dei resoconti). Il
ramo pulito e `allinea_animata.py` con 262 file comuni, tutti uguali. Riga per riga, ogni riga aggiunta da uno dei due
lati (dal commit di partenza comune) c'è ancora, o è stata riscritta apposta (la riga dell'utente spostata nella barra in
alto, il percorso «Configura → Aree e accessi», il conto delle pagine senza menu). Tutte le prove senza browser verdi
nelle due cartelle (37 raccolte, in 792 e 796 s); nel browser tutte le raccolte con il lanciatore, 15 nella normale (1370
controlli) e 17 nell'animata (1435), su un gestionale di prova per cartella; `prove_accessi_browser.py` (50) e
`prove_cornice_browser.py` (652) due volte di fila sullo stesso gestionale di prova, dopo tutte le altre, verdi;
`confronta_rami.py` dalle due cartelle: 610 pagine, nessuna diversa (206 solo per i cambiamenti approvati), la cornice
senza differenze, 49 fogli e pagine che si stampano in PDF, nessuno diverso. Nell'animata il lanciatore va con il TMPDIR
di sistema (`/tmp`): con uno più lungo, anche `/dev/shm/u1`, la cartella del giro porta il socket di Chromium oltre i
107 caratteri (solo su Linux; su Windows Chromium non usa quel socket).

Un giro a mano con le prese vere, nelle due cartelle: il gestionale di prova su 127.0.0.1, l'accesso acceso dalla
linguetta *Configura → Aree e accessi*, due utenti inventati (Agenda da modificare e Pazienti da guardare; Turni e Sala da
guardare e Cassa da modificare), ognuno con il suo browser e tutti e due insieme, dall'indirizzo della scheda di rete
del PC (come da un altro PC). La porta del PC principale da lì non si apre; accesso e password nuova senza cornice; menu,
linguette, tendina Aiuto e collegamenti dei tasti con le sole pagine che si aprono, seguiti tutti (tutti 200); la ricerca
rapida solo a chi serve; i rifiuti in italiano, senza cornice, con «Torna alle pagine disponibili» verso la sua prima
pagina; la scheda di un paziente in «solo guardare» (moduli spenti, il POST mandato a mano rifiutato); i Turni da
guardare senza salvataggi; la nota del giorno salvata e vista dal PC; «Fai uscire» dal PC mentre l'altro resta dentro;
Esci; il registro con i due nomi e l'indirizzo; spegnendo, la porta chiusa davvero. 47 controlli, tutti andati.

Una prova caduta, e corretta: nell'animata, con il computer carico, `prove_110_browser.py` cadeva ogni tanto («"libero"
accanto all'ora solo al passaggio del mouse»; riprodotto 1 volta su 12, mentre girava `confronta_rami.py`). La causa:
le notifiche in basso a destra arrivano dopo la pagina (`gestionale.js` le chiede dopo 800 ms; nell'animata entrano da
destra) e, con il menu a sinistra, la cella della prova (la prima fascia libera della sala endoscopia) sta anche sotto
di loro: una notifica arrivata mentre il mouse era sulla cella la copriva e le toglieva il :hover (il browser diceva il
mouse sulla notifica). Il programma non cambia (le notifiche vanno nella campanella con la tappa 3): la prova nasconde
le notifiche prima del passaggio del mouse. Gemello: la prova di prima con una notifica messa sopra la cella subito dopo
il passaggio del mouse cade sempre, quella nuova no; il mutante (il :hover della cella tolto) la fa cadere. Dopo la
correzione 16 giri su 16 verdi mentre girava `confronta_rami.py`.

### La prova dei confini fra i moduli (M1, primo passo, 28/11/2026)

Il primo passo della M1, «Fondamenta dei moduli» (`piano/piano/s4.md`): l'elenco dei moduli e la prova che dice chi
usa chi. Il programma non cambia: nessuno importa ancora `moduli.py`, niente si spegne (è la M2).

- **`moduli.py`**: il nucleo (strutture, stanze, medici, prestazioni, pazienti, agenda, copie di sicurezza,
  autoriparazione, aggiornamenti, impostazioni, guida, accessi, e la cornice) e gli otto moduli: Turni e Cassa (M2), Dove
  si fa (M3), Comunicazioni (M4), Statistiche e report (M5), Ambulatori e dashboard (M6), Sala (M7), Segreteria (M9). Per
  ognuno: i file Python, i modelli di pagina, i file statici suoi (`turni.js`, `dove.js`; gli altri sono del nucleo), le
  aree di `accessi.py`, il passo in cui va nella sua cartella e si può spegnere, e gli agganci (le voci del menu, le
  notifiche, le parti delle esportazioni), vuoti per ora: nascono nel secondo passo.
- **La regola dei confini**: un modulo usa il nucleo come vuole; un altro modulo solo con un aggancio dichiarato; il
  nucleo nessun modulo.
- **`prove_confini.py`** (nel giro senza browser, circa 7 secondi) legge i sorgenti senza far girare le pagine: nei file
  Python gli import (anche dentro le funzioni, `from … import`, `importlib`) con i nomi usati, e ogni testo che è il nome
  di una pagina (`url_for`, le voci del menu, gli articoli della guida, i confronti con `request.endpoint`), di un
  modello (`render_template`), di un file statico di un modulo o di una funzione dei modelli (la condizione di una voce
  del menu); nei modelli, con l'albero di Jinja, `include`, `extends`, `import`, `url_for` e le funzioni e i filtri dati
  da un altro modulo (`ci_sono_sale` e `checklist_di` della Sala). Una variabile di una funzione con lo stesso nome di un
  file importato (`cassa=True` in `cruscotto.py`) non conta. Non sono legami le tabelle che descrivono aree e moduli
  (`TABELLE`: il censimento di `accessi.py` e le sue compagne, e `moduli.MODULI`). Dove un nome è calcolato (`url_for`
  con una variabile: 9 punti in 5 file) la prova non lo vede lì ma dove è scritto, e conta quei punti
  (`PUNTI_CALCOLATI`): uno nuovo la fa cadere.
- **`confini.txt`** (uguale nelle due cartelle): i legami di oggi che la regola non permette, una riga ognuno, con il
  passo in cui si sciolgono. Un legame nuovo non scritto fa cadere la prova, e così una riga che non trova più il suo
  legame (va tolta) o un nome usato in più o in meno; un passo oltre quello del primo dei due moduli che si spegne è
  «troppo tardi» (Segreteria → Sala entro M7). `python prove_confini.py --resoconto` dice i numeri, `--proponi` scrive le
  righe per i legami nuovi (il passo si decide a mano, con il perché nel commit).
- **Aree di `accessi.py` e moduli** (la scelta: una prova che le confronta, non una fonte sola). Le aree sono dodici,
  con nomi e descrizioni per la pagina *Aree e accessi*, e il censimento dà l'area di ogni pagina; i moduli sono nove.
  `moduli.py` dice solo di quale modulo è ogni area (al nucleo Agenda, Pazienti, Anagrafiche, Guida e le categorie
  libero, utente, sistema, trasversale; ad Ambulatori e dashboard anche il Modo schermo), e la prova vuole: ogni area e
  categoria in un modulo solo, nessuna area inventata, e ogni pagina del censimento in un file del modulo della sua area.
  Le 13 che oggi non ci stanno sono righe «area» dell'elenco.

I legami di oggi, il 28/11/2026: **144 righe** (143 legami; l'import di Comunicazioni dalla Segreteria è diviso in due
righe, le notifiche nella M1 e il resto nella M4). Per passo: M1 20, M2 19, M3 8, M4 12, M5 14, M6 10, M7 17, M9 44. Per
tipo: 95 pagine, 30 import, 3 modelli, 2 funzioni dei modelli, 13 pagine fuori posto, 1 giro. Chi usa chi: il nucleo usa
la Segreteria 39 volte, la Sala 18, Ambulatori 11, Cassa 11, Comunicazioni 10, Turni 9, Dove si fa 8, Statistiche 6
(app.py registra i moduli; menu, guida, griglia, prenotazione, Oggi, Impostazioni e scheda del paziente li collegano);
fra moduli: Ambulatori → Statistiche 4 (le esportazioni dalle pagine degli Ambulatori), Segreteria → Comunicazioni 4,
Ambulatori → Sala 3, e una volta ciascuno Sala → Segreteria, Segreteria → Cassa, Dove si fa e Sala, Statistiche →
Ambulatori, Dove si fa e Sala. Pagine fuori posto: 8 pagine dell'Agenda e della cornice in `segreteria.py` (spostare,
serie, note del giorno, agenda del medico, notifiche, ricerca rapida), 4 di Statistiche e report nel nucleo
(`viste.statistiche`, il riepilogo dei medici in `cruscotto.py`), le Conferme in `viste.py`. Un giro di 12 file che si
chiamano a vicenda (accessi, aggiornamenti, comune, documenti, dovesifa, importa, invii, pazienti, sala, segreteria,
servizi, viste), dentro il quale si importano direttamente l'uno con l'altro comune ↔ servizi, comune ↔ viste, dovesifa
↔ viste, invii ↔ viste, pazienti ↔ viste, sala ↔ segreteria, sala ↔ servizi.

Nella M1 (secondo passo) si sciolgono: il giro; le voci e le linguette dei moduli che oggi stanno in `menu.py` (16 pagine
e `ci_sono_sale`: ogni modulo le registrerà da sé; nel secondo passo sono rimaste in `menu.py`, con il loro modulo, e
dalla revisione un modulo le può registrare anche dal suo file); le notifiche della Sala e di Comunicazioni chiamate da
`segreteria.notifiche_di`; le parti delle esportazioni che `esportazioni.py` prende da `ambulatori.py`. La pagina
`/notifiche.json` (`segreteria.notifiche`) e la ricerca rapida restano dove sono fino alla M9: spostarle cambierebbe i
modelli della cornice, che intanto la tappa 3 rifà. Il resto si scioglie nel passo del suo modulo.

Le 13 prove, ognuna con il suo gemello, che cambia i sorgenti solo in memoria e guarda solo i problemi nuovi (così un
gemello non cade anche lui quando l'elenco di oggi ha già un problema: quello lo dice la prova dei confini): un import
finto fra due moduli in cinque forme (`import`, `as`, `from … import`, dentro una funzione, `importlib`), `url_for` finti
in un modello e in Python, un file statico, `render_template`, `include`, `extends` e una funzione dei modelli di un
altro modulo, il nucleo che usa un modulo con il giro nuovo che ne viene, l'elenco con una voce in più, un nome in più,
una voce in meno, un passo troppo tardi, una riga doppia o scritta male, il giro tolto, un aggancio che permette il suo
legame e solo con i suoi nomi, un aggancio che non c'è o di un altro modulo, una pagina fuori posto nuova e una di più
aree al suo posto, un file, un modello, un'area di nessuno, un passo sbagliato, un nome calcolato nuovo; il lettore vede
usi di ogni tipo e trova i giri su un grafo finto. I gemelli prendono le righe da cambiare dall'elenco di oggi,
qualunque siano: restano buoni mentre la M1 e i passi dopo lo accorciano.

I mutanti, fatti su una copia in /dev/shm, sono presi tutti, 30 su 30: 16 sui sorgenti e sugli elenchi (un import finto
fra due moduli e uno dentro una funzione, un `url_for` finto in un modello, un `render_template` della Sala dalla Cassa, il
nucleo che usa i Turni, l'elenco con una voce in più, senza una voce, con un nome in più, con un passo troppo tardi, senza
il giro, un modello, un'area e un file di nessun modulo, una pagina fuori posto nuova nel censimento, un `url_for` con il
nome calcolato, un aggancio che non c'è) e 14 sulla prova stessa (il lettore senza `from … import`, senza i nomi delle
pagine, senza le funzioni o i testi dei modelli, senza le variabili delle funzioni o le tabelle delle aree; la regola
che conta anche il nucleo, senza giri o senza pagine fuori posto; l'elenco senza «non c'è più», «troppo tardi» o i nomi;
l'aggancio che permette tutti i nomi; i punti calcolati non contati).

Trovato facendo le prove del 28/11 (non viene da questo passo: cade uguale sul commit di partenza d3fc35f):
`prove_menu.py` voleva dalla pagina del Mese della seconda struttura il giorno scelto (`ALTRO`, oggi più 9 giorni),
mentre il Mese dà al menu il primo del mese (`viste.mese`, `data_menu`). Passava solo quando `ALTRO` cadeva il primo del
mese, come il 22/11 (1/12); dal 23/11 cadevano tre prove. Ora la prova vuole dal Mese il primo del mese
(`giorno_della_pagina`), da ogni altra pagina il giorno scelto; il 22/11 sarebbe stata identica. Il mutante (il Mese che
dà oggi al menu) la fa cadere.

Il 28/11/2026, dalle due cartelle: tutte le prove senza browser verdi (38 raccolte, in 797 e 796 s; `prove_confini.py` 13 prove in 7
secondi, `prove_menu.py` 12 dopo la correzione qui sopra); nel browser, con le due cartelle provate insieme (porte 5701 e
5702), 15 raccolte nella normale (1370 controlli) e 17 nell'animata (1435), tutte verdi; `/notifiche.json` con
l'orologio fermo uguale a quella del commit di partenza d3fc35f (36 risposte, 136 notifiche, nelle due cartelle); il
confronto con il ramo principale dalle due cartelle con 610 pagine e nessuna diversa (206 solo per i cambiamenti
approvati), la cornice senza differenze (457 parti approvate) e 49 fogli e pagine che si stampano in PDF, nessuno
diverso; `allinea_animata.py`: 265 file comuni, tutti uguali. I file del programma sono quelli di d3fc35f: in più solo
`moduli.py`, che il programma non importa.

### Gli agganci dei moduli (M1, secondo passo, 28/11/2026)

Il secondo passo della M1: il codice, finché nell'elenco dei legami da sciogliere (`confini.txt`) restano solo quelli dei
passi dopo. Il programma fa le stesse cose di prima (nessun modulo si spegne: è la M2); cambia solo dove stanno le
cose. Dentro c'è un file nuovo del nucleo, `agganci.py`, che non importa niente del programma: lì i moduli registrano
le loro parti, e chi le usa le prende da lì senza importare il modulo.

- **Le notifiche della campanella.** Ogni modulo registra la sua parte con `agganci.registra_notifiche`: la funzione che
  dà le sue notifiche, le chiavi che fa (l'inizio di ogni chiave, con l'area di `accessi.py` e la pagina a cui porta se
  la sua non si apre) e il suo posto. Sono sei: Segreteria (cose da fare, appunti, conferme, giornate da chiudere, fine
  giornata), Sala (checklist e posti letto), Comunicazioni (messaggi non partiti), e nel nucleo aggiornamenti e novità,
  copie di sicurezza (da `viste.py`, che ha le Impostazioni) e autoriparazione (da `app.py`, che ha la sua pagina; un suo
  errore non ferma le altre, come prima). `agganci.notifiche` le raccoglie nello stesso ordine di prima: è la pagina
  `/notifiche.json` (`segreteria.notifiche_di` resta con il suo nome e passa da lì). Le aree delle notifiche per gli altri
  PC (`accessi.area_notifica`, `pagina_notifica`) arrivano dalle parti registrate: la tabella `AREA_NOTIFICHE` non c'è
  più, e l'area di una notifica la dice chi la fa. La forma di `/notifiche.json` non cambia.
- **Le esportazioni in Excel.** `ambulatori.py` registra tre parti con `agganci.registra_esportazione`: «ambulatori»
  (la matrice della settimana, la programmazione e il calendario del mese), «sala» (chirurghi e interventi della
  settimana, la sala giorno per giorno e i turni dei chirurghi del mese, l'elenco degli interventi) e «per medico» (in
  fondo a ogni file, anche quello del giorno). `esportazioni.libro` le chiama per nome nell'ordine di prima e non importa
  più `ambulatori.py`. La parte della sala la scrive `ambulatori.py` (è lì che stavano i fogli): passa alla Sala nel
  primo dei passi M6 e M7 che si fa (revisione della M1: con Ambulatori spento le esportazioni della Sala resterebbero
  vuote; `piano/piano/s4.md`).
- **Il menu.** Le voci restano in `menu.py`, ma ognuna (voci, linguette, voci della tendina Aiuto, collegamenti nascosti,
  e la linguetta «Aree e accessi» di `accessi.py`) dice il suo modulo con `modulo=…`: quello dell'area della sua pagina,
  anche sotto la voce di un altro modulo (le Esportazioni in Excel sono di Statistiche e report, sotto Ambulatori; Prima
  disponibilità ed Elenco del giorno sono dell'Agenda, sotto Segreteria). Nella M2 le voci e le linguette di un modulo
  spento spariranno da sole. La riga piccola delle Esportazioni («ambulatori, sala operatoria o tutto insieme») guarda la
  condizione della voce della Sala, invece di chiamare da sé la funzione della Sala: oggi dice lo stesso, e con la Sala
  spenta dirà «degli ambulatori».
- **In `moduli.py`** ogni modulo scrive i suoi agganci (le pagine delle sue voci, i nomi delle sue parti della
  campanella e delle esportazioni); `prove_confini.py` li confronta con `menu.py` e `agganci.py`.
- **I giri.** Sciolti quelli fra file di moduli diversi e fra un modulo e il nucleo che si chiamavano direttamente e non
  avevano bisogno di spostare pagine: Sala ↔ Segreteria (le notifiche ora sono un aggancio; `sala.py` prendeva
  `json_sicuro` da `segreteria.py`, ora da `comune.py`, dove sta), Sala ↔ servizi.py (gli interventi e le sale, che usa
  anche il calendario del mese, ora in `servizi.py`: `servizi.ha_sale` e `interventi_in_sala`), Impostazioni → Sala (le
  voci della checklist ora in `modelli.py`, accanto a quelle predefinite), Statistiche → Ambulatori (le parti delle
  esportazioni; `sale_della`, `interventi_periodo` e `titolo_periodo` ora in `servizi.py`, perché li usa anche
  `esportazioni.py`); e la Segreteria non importa più aggiornamenti, copie e autoriparazione (sono parti della
  campanella per conto loro). Le funzioni spostate sono le stesse di prima (la prova lo controlla con git) e i loro nomi
  di sempre in `sala.py` e `ambulatori.py` portano lì. Nessun import pigro nuovo; tolti gli import in testa di
  `sala` e `backup` in `segreteria.py` e di `sala` in `viste.py`, e quelli pigri di `invii`, `aggiornamenti` e `autoripara`
  in `notifiche_di`, di `sala` in `servizi.sala_del_mese` e di `segreteria` in `sala.checklist`.
- **Il giro che resta**: 10 file (accessi, comune, documenti, dovesifa, importa, invii, pazienti, segreteria, servizi,
  viste), non più 12 (sono usciti `sala.py` e `aggiornamenti.py`). Ci sono dentro Dove si fa, Comunicazioni e Segreteria
  perché `viste.py` (nucleo) li importa ancora per pagine che stanno lì e sono loro (le Statistiche usano i conteggi di
  Dove si fa, M3; le Conferme usano Comunicazioni, M4, e sono della Segreteria, M9) e per l'Elenco e la stampa del giorno
  (note, appunti e lista d'attesa della Segreteria, M9), e perché `importa.py` chiude gli appunti della Segreteria (M9).
  Nel nucleo si chiamano a vicenda comune ↔ servizi, comune ↔ viste e pazienti ↔ viste: il nodo è
  `viste.percorso_database`, che le prove cambiano su `viste._sessionmaker` (una ventina di raccolte), da mettere in
  ordine nella M10 (il nucleo ripulito). La regola nuova di `prove_confini.py`: un giro resta al più fino al passo del
  primo dei suoi moduli (qui M3, quando Dove si fa va nella sua cartella e il nucleo non lo importa più: la riga si
  riscrive con il giro che resta), uno di soli file del nucleo fino alla M10.
- **Le prove.** `prove_confini.py` ha quattro prove in più (17): ogni voce del menu ha il suo modulo, quello dell'area
  della sua pagina, e la sua condizione è del suo modulo; ogni pagina del censimento ha un modulo; le voci e le parti di
  `moduli.py` sono quelle di `menu.py` e di `agganci.py`, ognuna registrata da un file del suo modulo, con le aree e le
  pagine delle sue notifiche del suo modulo; il programma non importa `moduli.py`; menu.py nomina la pagina o la
  condizione di un modulo solo in una voce di quel modulo. Ognuna con i suoi gemelli. `prove_agganci.py`, nuova, nel giro
  senza browser: le copie ferme delle funzioni del commit d3fc35f (la raccolta delle notifiche, la tabella delle loro aree,
  il libro delle esportazioni con i suoi aiuti) confrontate con il programma di oggi.

I legami che restano, il 28/11/2026, dopo il secondo passo: **122 righe** (122 legami), nessuna della M1. Per passo: M2
19 (Turni e Cassa usati da app.py, Oggi, la prenotazione, la guida, Configura e i tariffari), M3 9 (Dove si fa dalla
ricerca rapida, dalle statistiche, dalla scheda del paziente, dalle anagrafiche, e il giro), M4 12 (email e WhatsApp
dalla prenotazione, dalle conferme, dalle anagrafiche, dalla prova), M5 14 (le pagine delle statistiche e del riepilogo
dei medici scritte nel nucleo, i collegamenti alle esportazioni dalle pagine degli Ambulatori e dalla griglia), M6 10 (il
Modo schermo in `accessi.py`, la guida, app.py), M7 14 (la Sala usata da Agenda, Oggi, Impostazioni, cruscotto e dagli
Ambulatori), M9 44 (le pagine dell'Agenda in `segreteria.py`, la ricerca rapida e la pagina delle notifiche, le Conferme
in `viste.py`, i collegamenti alla Segreteria da griglia, prenotazione, Oggi, scheda del paziente, guida). Per tipo: 80
pagine, 24 import, 3 modelli, 1 funzione dei modelli (`checklist_di` nella griglia), 13 pagine fuori posto, 1 giro. Gli
agganci: 19 voci del menu dei moduli (permettono 16 legami di `menu.py`, prima righe della M1), 6 parti della campanella,
3 delle esportazioni.

Restano da decidere (fra i tipi di aggancio della M1 non ci sono): la guida (`guida.py` nomina 24 pagine dei moduli), i
riquadri di Oggi (`cruscotto.py`), i controlli prima di eliminare (`anagrafiche.py` → tariffari, invii, dovesifa), le
parti delle Impostazioni (la checklist della Sala) e dell'Elenco del giorno (gli appunti e la lista d'attesa della
Segreteria): sono righe dei loro passi, e il passo che spegne il modulo sceglie se farne un aggancio nuovo.

Le verifiche del 28/11/2026, dalle due cartelle: tutte le prove senza browser verdi (39 raccolte, in 828 s ognuna, le due
cartelle insieme; `prove_confini.py` 17 prove, `prove_agganci.py` 9: 792 risposte della campanella con 4854 notifiche,
tutte uguali e di tutti i 13 tipi, 12 risposte di `/notifiche.json`, 47 chiavi con le stesse aree, 117 esportazioni con
384 fogli e 61447 celle uguali, anche con le sale spente; `prove_112.py` e `prove_112_excel.py` verdi senza toccarle);
nel browser, con le due cartelle provate insieme (demo sulle porte 5721 e 5722), 15 raccolte nella normale (1370 controlli) e 17 nell'animata (1435), tutte verdi; il confronto con il ramo
principale dalle due cartelle con 610 pagine e nessuna diversa (206 solo per i cambiamenti approvati, 43 regole), la
cornice senza differenze (457 parti approvate) e 49 fogli e pagine che si stampano in PDF, nessuno diverso (1 approvato
dalla regola «foglio»): gli stessi numeri di prima del passo; `/notifiche.json` con l'orologio fermo uguale a quella del
commit di partenza d3fc35f (36 risposte, 136 notifiche); `allinea_animata.py`: 267 file comuni, tutti uguali.

I mutanti, ognuno su una copia nuova in /dev/shm, sono presi tutti, 32 su 32. Quattordici sul programma, presi da
`prove_agganci.py`: la campanella raccolta al contrario, la Sala dopo Comunicazioni, la fine giornata alle 19, la chiave
del backup con l'ora, l'autoriparazione senza il try, l'area dei posti letto cambiata; nelle esportazioni la sala prima
degli ambulatori, il foglio «Ambulatori» senza nome, la sala solo con le sale accese (senza gli interventi in quelle
spente), la programmazione senza la sala in «tutto insieme», il foglio per medico senza la sala; e tre funzioni spostate
cambiate (gli interventi senza il filtro degli stati, la checklist con 9 voci, il titolo del periodo con uno spazio in
più). Nove sul programma, presi da `prove_confini.py`: la voce della Sala del nucleo, la linguetta delle Esportazioni
degli Ambulatori, una voce senza modulo, `moduli.py` senza una voce o senza una parte della campanella, una parte
registrata con il modulo sbagliato, la riga piccola delle Esportazioni che chiama di nuovo `ci_sono_sale`, il nucleo che
importa di nuovo la Sala, le esportazioni che importano di nuovo gli Ambulatori. Nove sulle prove stesse: il confronto
delle notifiche solo nel numero, la foto dei fogli senza i caratteri, il menu senza il controllo del modulo, l'aggancio
che permette ogni voce o la condizione di un altro modulo, il giro sempre nella M10, le parti senza il controllo del file
o delle aree, menu.py fuori dalle voci non controllato. Al primo giro tre non erano presi (la sala solo con le sale
accese, la riga piccola, i caratteri): la prova ora spegne anche le sale, conta le righe in cui menu.py nomina una pagina
o una condizione («fuori dalle voci»), e ferma l'orologio nei fogli (la riga «Esportato il» di un foglio senza l'ora la
prendeva da `datetime.now()`: fra il libro di prima e quello di oggi poteva scattare un minuto, ed è così che il gemello
dei caratteri sembrava vedere la differenza).

### La revisione della M1 (28/11/2026)

Tre revisori hanno guardato i due passi della M1 e hanno trovato 18 problemi. Ognuno è stato prima riprodotto su una
copia, poi corretto con la sua prova e il suo mutante (o, per uno, rimandato con il perché scritto nel piano). Il
programma fa sempre le stesse cose della 1.13 (il commit d3fc35f): cambia solo dove stanno alcune cose.

Nel programma:
- **Le parti della campanella si chiamano per nome.** Sala e Segreteria registravano in `agganci.py` la loro funzione
  stessa, fissata quando il file si carica: chi sostituiva `sala.notifiche` (una prova, il lavoro della M2) non cambiava
  più la campanella, e nessuno se ne accorgeva. Ora tutte e sei le parti si registrano con una lambda che chiama per nome
  la funzione del loro file, come quando le chiamava tutte `segreteria.notifiche_di`.
- **`sala.py` non importa più `leggi_impostazione`**, che serviva alle voci della checklist (ora in `modelli.py`).
- **Il popup dell'aggiornamento** riconosce la dashboard dalle pagine del Modo schermo del censimento di `accessi.py`
  (`accessi.area_di`), non più dal nome delle pagine («live.»): così il nucleo non conosce più i nomi delle pagine di
  Ambulatori e dashboard. Le pagine sono le stesse quattro, e `prove_agganci.py` confronta il popup con quello di prima su
  tutte le 139 pagine del programma.
- **Il giro del nucleo è sciolto.** Dentro il giro di 10 file ce n'era uno di soli file del nucleo (accessi, comune,
  pazienti, servizi e viste), che la riga del giro (passo M3) nascondeva, e la prova aveva una regola sua («un giro del
  nucleo resta fino alla M10») che il piano non dice: la M1 i giri li scioglie. Ora i nomi dei giorni e dei mesi stanno in
  `calendario.py`, che non importa niente (`servizi.GIORNI` e `servizi.MESI` sono le stesse liste), e il database lo
  dice `viste.py` a `comune.py` quando si carica (`comune.registra_database`, con due funzioni che chiamano per nome
  `viste.percorso_database` e `viste.cartella_effettiva`, così le prove che cambiano `viste._sessionmaker` vanno come
  prima): `comune.cartella_dati` e la pagina dei codici fiscali di `pazienti.py` non importano più `viste.py`. Resta un
  giro di 5 file (`dovesifa`, `importa`, `invii`, `segreteria`, `viste`), che passa da Dove si fa, Comunicazioni e
  Segreteria: si scioglie con i loro passi (M3 il primo). Nel nucleo non c'è più nessun giro.
- **Le parti delle esportazioni stanno nei posti della pagina.** `agganci.registra_esportazione` accettava una parte con
  un nome nuovo, che poi non compariva mai. Ora i posti della pagina sono scritti in `agganci.POSTI_ESPORTAZIONI`
  («ambulatori», «sala»: gli stessi di `esportazioni.PARTI`, le prove li confrontano) e una parte con un altro nome è
  rifiutata, a meno che vada in fondo a ogni file (come «per medico»).

Nella prova dei confini (`prove_confini.py`, da 17 a 24 prove):
- **Legge anche il JavaScript** (`static/*.js`, senza i commenti) e gli script e l'HTML dei modelli, e **gli indirizzi
  scritti a mano**, in Python (non nelle docstring), nei modelli e nel JavaScript: `redirect('/personale/turni')`,
  `href="/dove-si-fa/"`, `fetch('/cassa/listino')`, `'/personale/turni/giorno/' + iso`, `f'…{iso}'`, `'…/%s' % iso`,
  `` `…/${iso}` ``, `href="…/{{ iso }}"`. Un indirizzo vale se il programma lo riconosce (`url_map`, in GET o in POST);
  una parte variabile vale un pezzo qualsiasi. Oggi questa lettura non trova legami nuovi.
- **Vede un modulo riconosciuto dal nome delle sue pagine**: un testo come `'sala.'` (tutte le pagine della Sala, «sala.*»
  in `confini.txt`), `request.blueprint == 'sala'` (anche nei modelli e con una tupla), un nome fatto di pezzi scritti
  (`'sala.' + 'giornata'`, `'personale.' ~ 'giorno'`). L'unico di oggi era il popup, ora sciolto.
- **Vede un modulo usato passando da un file del nucleo** che lo importa: `cruscotto.cassa.incassi`, `importa.segreteria`,
  `from cruscotto import cassa`, un nome che il file del nucleo prende da un modulo. È un uso «via» quel file: conta come
  legame, ma non fa giri.
- **I nomi calcolati** si cercano anche dati per parola chiave (`url_for(endpoint=…)`, `import_module(name=…)`,
  `render_template(template_name_or_list=…)`), con un altro nome (`from flask import url_for as _u`, `{% set _u = url_for
  %}`, `from importlib import import_module as _carica`), passati senza chiamarli e in `sys.modules[…]`; un
  `sys.modules['personale']` scritto è un import. Uno fatto solo di pezzi scritti il lettore lo vede, e non conta.
- **Un argomento con per valore predefinito un file importato** (`def f(cassa=cassa)`, `lambda sala=sala`, `def f(c=cassa)`)
  resta quel file: i nomi che usa contano. Un valore predefinito e i decoratori si leggono fuori dalla funzione.
- **Una pagina conta per il modulo della sua area**, come i modelli e le voci del menu (prima per il file che la scrive).
  Le 13 pagine fuori posto restano righe «area»; i collegamenti alle pagine dell'Agenda e della cornice scritte in
  `segreteria.py` non sono più legami (11 righe in meno: la prenotazione, la griglia, la barra, le note del giorno,
  l'agenda del medico, spostare un blocco…), quelli alle Conferme (della Segreteria, scritte in `viste.py`) e alle
  Statistiche sì (4 righe nuove: la guida alle Conferme, M9, e alle Statistiche, M5; Oggi alle Conferme, M9; la pagina di
  Email e WhatsApp alle Conferme, M4). Un file che nomina le sue pagine (le sue route, i suoi `url_for`) non fa legami.
- **Le voci del menu di un modulo possono stare anche nel suo file.** I documenti dicevano che un modulo aggiunge le sue
  voci con `registra_voce`, ma la prova le voleva in `menu.py`: chi faceva la M2 ci sarebbe caduto. Ora una voce
  registrata da un file del suo modulo va bene, senza legami; da un file di un altro modulo è un legame nuovo; una voce
  che non sta scritta né in `menu.py` né nel suo modulo è un aggancio che non c'è. Oggi stanno ancora tutte in `menu.py`.
- **I giri di soli file del nucleo** si cercano da soli, anche dentro un giro più grande, e si sciolgono nella M1; e
  nessuna riga di `confini.txt` può avere il passo di un passo finito (`PASSO_FATTO`, oggi la M1: «GIÀ FATTO»).
- **Ogni nome importato da un file del programma serve**, a lui o a chi passa da lui (le prove comprese): un import
  inutile è un legame finto, e fra due moduli una riga in più. I 4 di prima della M1 sono scritti in `NON_USATI_DI_PRIMA`
  (si tolgono nella M10).
- **Ogni parte delle esportazioni non in fondo è un posto della pagina** (e `agganci.POSTI_ESPORTAZIONI` è uguale a
  `esportazioni.PARTI`).

Nelle prove degli agganci (`prove_agganci.py`, da 9 a 12 prove): ogni parte della campanella chiama per nome la sua
funzione (con il gemello di una parte fissata); il popup dell'aggiornamento uguale a quello di prima, copiato fermo da
d3fc35f; il database da `viste.py` a `comune.py`, anche cambiando `viste._sessionmaker` o le sue funzioni; i nomi dei
giorni e dei mesi uguali a quelli di prima. Le copie ferme non si cambiano per far passare la prova (prima la
documentazione diceva «mai più da cambiare», ma la M6 cambia le notifiche apposta): un campo nuovo di una notifica si
scrive in `CAMPI_NUOVI`, con il passo e il perché, e il confronto lo toglie (controllando che nelle copie ferme non ci
sia); un campo di prima o un foglio che cambia apposta chiude il confronto con d3fc35f, e quel passo lo rifà dal suo
commit di partenza scrivendolo in `piano/ESECUZIONE.md`.

Restano da decidere, perché la prova non li vede (scritti anche come commento in `confini.txt`): il JavaScript che non
scrive indirizzi. Oggi in `static/gestionale.js`, del nucleo, ci sono il salvataggio della checklist della Sala
(`form.checklist[data-auto]`, nelle pagine della Sala e della prenotazione: con la Sala nella sua cartella, nella M7, va
in un `sala.js` fra i suoi file statici) e la classe `pagina-live` della dashboard (lì le notifiche non si chiedono: M6).

Rimandato, con il perché nel piano: la parte «sala» delle esportazioni (e «per medico») la registra ancora
`ambulatori.py`, perché i fogli usano la sua matrice e la sua programmazione; spostarla adesso vorrebbe dire spostare
anche quelle. Con Ambulatori spento e la Sala accesa le esportazioni della Sala resterebbero vuote: va fatto nel primo dei
due passi, M6 o M7, che si fa (`piano/piano/s4.md`, M6 e M7).

I legami che restano, dopo la revisione: **115 righe** (115 legami), nessuna della M1. Per passo: M2 19, M3 9, M4 13, M5
15, M6 10, M7 14, M9 35. Per tipo: 73 pagine, 24 import, 3 modelli, 1 funzione dei modelli, 13 pagine fuori posto, 1 giro
(5 file). Gli agganci: 19 voci del menu dei moduli (permettono 18 legami di `menu.py`), 6 parti della campanella, 3 delle
esportazioni.

Le verifiche del 28/11/2026, dalle due cartelle, sullo stato della revisione (prima dell'unione con il report delle
sale): tutte le prove senza browser verdi (39 raccolte, 810 e 805 s, le due cartelle insieme; `prove_confini.py` 24 prove,
`prove_agganci.py` 12: 792 risposte della campanella con 4854 notifiche uguali, 12 di `/notifiche.json`, 47 chiavi, 117
esportazioni con 384 fogli e 61447 celle, il popup su 139 pagine); e il confronto chiesto dal piano, direttamente con la
1.13 (`python strumenti/confronta_rami.py --principale d3fc35f --senza-approvati --con-ordine`, cioè senza nessuna regola di
cambiamenti approvati e guardando anche l'ordine): 603 pagine, nessuna diversa; la cornice senza differenze (barra 2,
campanella 2, linguette 23, menu 27, su 452 pagine); 48 fogli e pagine che si stampano in PDF, nessuno diverso, in tutte e
due le cartelle. Prima la M1 si era confrontata solo con il ramo principale (la 1.12.x), con 43 regole approvate: un
controllo più debole, perché una regola approvata può coprire un cambiamento nuovo. `allinea_animata.py`: 267 file
comuni, tutti uguali.

I mutanti, ognuno su una copia nuova in /dev/shm, sono presi tutti: i 23 dei revisori (JavaScript, script e href nei
modelli, indirizzi in Python, prefissi e request.blueprint, il passaggio dal nucleo, i nomi calcolati con la parola chiave
o con un altro nome e sys.modules, gli argomenti con il file per valore predefinito), che prima davano 17 prove su 17;
14 sul programma (Sala e Segreteria che registrano di nuovo la funzione fissata, l'import inutile di nuovo in `sala.py`,
il popup senza la regola del Modo schermo o di nuovo con «live.», `comune.py` che importa di nuovo `viste.py` o
`servizi.py`, `viste.py` che registra il database con le funzioni fissate, `servizi.GIORNI` una lista sua, il controllo
dei posti delle esportazioni tolto, un posto in più, il campo della M6 nelle notifiche della Segreteria, la Cassa che
collega le Conferme o registra una linguetta dei Turni); 18 sulle prove stesse (il lettore senza JavaScript, senza gli
indirizzi in Python o nei modelli, senza prefissi, senza usi indiretti, con i valori predefiniti che coprono o senza gli
argomenti presi dal file, la pagina per file, senza giri del nucleo, senza «già fatto», il giro del nucleo nella M10, le
voci scritte non lette, i posti non controllati, gli import non usati non letti, i punti calcolati senza parole chiave, i
campi nuovi non tolti, la campanella «per nome» sempre vera, il popup di prima uguale a quello di oggi). Al primo giro due
non erano presi: `servizi.GIORNI` una lista sua (il controllo stava dopo quello con git, che sulla copia non c'è: ora
viene prima) e i valori predefiniti che coprono (il gemello aveva solo forme che passavano da un'altra strada: ora c'è
anche `def f(cassa=cassa.cassa_mese)`).

### L'unione con la pianificazione delle sale (28/11/2026)

Giovanni ha chiesto di inserire anche un altro report da scaricare: è la *Pianificazione mensile sale operatorie*
(`report_sale.py`, ramo `report-sale`, con le sue correzioni e la sua verifica finale), unita alla M1 il 28/11. L'unione
non ha conflitti, tranne `prove_menu.py`, che i due lavori avevano corretto allo stesso modo per la stessa data: resta una
correzione sola, quella della M1. Il programma unito è quello del ramo `report-sale`: la M1 non cambia niente di quello
che fa.

Nei moduli (la prova dei confini cadeva, 22 prove su 24: due file di nessun modulo e tre pagine dell'area statistiche in
un file di nessun modulo):
- `report_sale.py` è di **Statistiche e report**, accanto alle esportazioni (le sue tre pagine, l'Excel compilato, il PDF
  e il modello vuoto, sono dell'area statistiche del censimento), e così il suo pezzo di pagina `_pianificazione_sale.html`
  (i comandi di «Stampa e scarica»): è un pezzo del report, anche se lo mostrano le pagine della Sala;
- restano tre legami, scritti in `confini.txt` con il passo M5, quando Statistiche e report si potrà spegnere: `app.py`
  che registra il report (come le altre esportazioni) e le due pagine della Sala (la giornata e i posti letto) che
  includono il pezzo del report. Sono legami nuovi, e CLAUDE.md vuole che un legame nuovo si scriva solo se serve
  davvero: serve, perché Giovanni vuole il report anche dalla pagina della Sala. Con Statistiche spenta le pagine della
  Sala non dovranno mostrarlo: fra gli agganci della M1 (menu, notifiche, esportazioni) non ce n'è uno per «i comandi di un
  modulo nelle pagine di un altro», che servirà anche per i riquadri di Oggi. **Da dire a Giovanni**: la M5 lo dovrà
  decidere (un aggancio nuovo, o il pezzo che si nasconde da solo con il modulo spento).

Le verifiche dopo l'unione (28-29/11/2026), dalle due cartelle: tutte le prove senza browser verdi (40 raccolte, 870 e 869
s, le due cartelle insieme; `prove_confini.py` 24 prove, `prove_agganci.py` 12, `prove_report_sale.py` 27); nel browser,
con un demo per cartella (porte 5771 e 5772), 16 raccolte nella normale (1399 controlli, con `prove_report_sale_browser`
19) e 18 nell'animata (1464, con `prove_animazioni` 51 e `prove_icone_animate` 14), tutte verdi; il confronto con il ramo
del report (`confronta_rami.py --principale f41d257 --senza-approvati --con-ordine`): 609 pagine, 2 diverse, la cornice
senza differenze, 48 fogli e pagine in PDF, nessuno diverso, in tutte e due le cartelle. Le 2 pagine diverse sono i due PDF
della pianificazione (novembre e dicembre), e solo per la data in cui il file è fatto e il suo identificativo, che
reportlab scrive nel PDF: anche due richieste di fila allo stesso programma danno PDF diversi in quei byte. Tolti data e
identificativo, i PDF dei due programmi sono uguali byte per byte (12 PDF, 4 mesi × 3 strutture, sui dati di prova).
I mutanti dell'unione, su una copia, sono presi tutti, 5 su 5: il report o il suo pezzo di nessun modulo, la riga della Sala
che include il report tolta o con il passo della Sala (M7, troppo tardi), un collegamento nuovo al PDF del report scritto a
mano nella Cassa. `allinea_animata.py`: 277 file comuni, tutti uguali.

### La verifica finale della M1 (29/11/2026)

Una verifica indipendente, sull'ultimo commit della M1 unita al report (be3571d), con ogni numero rifatto da capo e
senza fidarsi dei resoconti. Il ramo pulito; `allinea_animata.py`: 277 file comuni, tutti uguali. Tutte le prove senza
browser verdi nelle due cartelle (40 raccolte, in 972 e 976 s, le due cartelle insieme; `prove_agganci.py` 12 prove,
con il popup su 142 pagine); nel browser, con un gestionale di prova per cartella (porte 5781 e 5782), 16 raccolte nella
normale (1399 controlli) e 18 nell'animata (1464), tutte verdi. `prove_confini.py` due volte per cartella: 24 prove su
24, con la stessa uscita riga per riga (fra le due cartelle cambia solo quanti indirizzi legge nei file `.js`: l'animata
ha in più `animazioni.js`, con le stesse 118 righe e gli stessi legami).

Un controllo in più, fatto solo per questa verifica (non è fra le prove): il programma di oggi (f41d257, il ramo
`ccr-interfaccia` con il report) e la M1, ognuno sulla sua copia dello stesso database di prova, con l'orologio fermo
(freezegun, anche dentro reportlab e openpyxl) in quattro momenti; 3076 richieste GET, cioè tutte le pagine di
`indirizzi.txt` con i parametri riempiti (giorni, mesi, periodi, parti), per ogni struttura e senza. Tutte le pagine,
i PDF (anche quelli della pianificazione), le immagini e i JSON sono uguali byte per byte, tranne `/salute` (il numero del
processo); le 16 risposte di `/notifiche.json` (100 notifiche) uguali byte per byte; i 660 Excel uguali cella per cella
(valore, formato, carattere, fondo, allineamento, bordi, celle unite, larghezze e stampa: 706396 celle), e quando i byte
cambiano è solo per l'ora dei fogli dentro il file (openpyxl li scrive passando da file temporanei).

Il confronto con il ramo di oggi cadeva per colpa del lanciatore, non della M1: `confronta_rami.py --principale f41d257`
dava 2 pagine diverse, i due PDF della pianificazione, perché reportlab scrive nel PDF la data in cui è fatto (due volte)
e un identificativo nuovo a ogni richiesta, e lo stesso programma, chiesto due volte di fila, dà due PDF diversi
(riprodotto su una copia, con il lanciatore di be3571d e due PDF di f41d257 chiesti a un secondo di distanza). Così il
confronto non poteva mai dare 0. Corretto nel lanciatore: i PDF si confrontano senza quelle tre cose, scritte come le
scrive reportlab (`DATA_DEL_PDF`), e il resto del file byte per byte. La prova nuova è in `prove_report_sale.py`
(`p_confronta_rami`): lo stesso PDF un secondo dopo è uguale per il confronto (gemello: i suoi byte sono diversi); un
altro mese, e lo stesso PDF con l'autore cambiato, restano diversi. I mutanti, su copie, presi tutti: il lanciatore che
non toglie niente, che toglie tutto, che toglie anche l'autore (la prova cade ognuno al suo punto); e il lanciatore
corretto contro una copia della M1 con il piede del PDF cambiato («Pagina 1 / 9» invece di «Pagina 1 di 9»): le due
pagine del PDF diverse, nient'altro.

Dopo la correzione, `confronta_rami.py --principale f41d257 --senza-approvati --con-ordine` dalle due cartelle: 609
pagine, nessuna diversa; la cornice senza differenze (barra 2, campanella 2, linguette 23, menu 27, su 452 pagine); 48
fogli e pagine che si stampano in PDF, nessuno diverso. In più, dalla normale, con tutti i collegamenti seguiti
(`--per-forma 0`, senza i PDF dei fogli): 3000 pagine (il massimo), nessuna diversa, e la cornice senza differenze su
2732 pagine.

I legami che restano sono quelli dell'unione: **118 righe** (M2 19, M3 9, M4 13, M5 18, M6 10, M7 14, M9 35; 73 pagine,
25 import, 5 modelli, 1 funzione dei modelli, 13 pagine fuori posto, 1 giro di 5 file). Non fatti, perché non è una
versione nuova: eseguibile, Setup e Wine; e `cerca_dati_veri.py`, perché qui non ci sono file veri della clinica.

### Le domande nella pagina (tappa 3 della base, primo passo, 28/11/2026)

Fino alla 1.12 le domande «Eliminare…?», «Annullare il pagamento?», «Togliere…?» erano le finestrelle del browser
(`confirm`, e un `alert` per la checklist non salvata). Dalla tappa 3 stanno nella pagina, con lo stesso testo
(piano, tappa 3; `piano/DECISIONI-VESTE.md`, Cornice):

- **Una sola finestra**: `<dialog id="domanda" data-cornice="domanda" role="alertdialog">` (`templates/_domanda.html`),
  messa da `base.html` nel blocco `domanda`, dentro la cornice: le 13 pagine senza menu non l'hanno (nessuna ha una
  domanda; `prove_domande.py` lo controlla). Al centro, larga al più 480 px, con il velo dietro; il bottone del sì dice
  il verbo, rosso se cancella o rimette una copia («Elimina», «Togli», «Cancella i file», «Disdici», «Ripristina»), nel
  colore del bottone principale gli altri («Annulla il pagamento», «Annulla il messaggio», «Sposta», «Importa», e in
  Turni «Sostituisci» e «Copia»); il no dice «No, torna indietro», così non si confonde con i bottoni che si chiamano
  «Annulla».
- **Un solo controllo** (`static/domande.js`, nella testa di `base.html`, prima degli script della pagina): ascolta
  «submit» su `window` nella fase di cattura, quindi prima di tutti. Un bottone o un modulo con `data-conferma="<testo>"`
  (e `data-conferma-si="<verbo>"`; senza, il verbo è il testo del bottone) non parte: la domanda si apre con il fuoco sul
  no; il no, Esc o la finestra chiusa non mandano niente e rimettono il fuoco sul bottone; il sì rimanda il modulo con
  `requestSubmit(bottone)`, cioè come se si premesse proprio quel bottone (con `form.submit()` «Elimina» di un
  appuntamento diventerebbe «Salva appuntamento»: il nome e il valore del bottone si perderebbero), con un campo
  nascosto `risposta=si` messo in quel momento e tolto subito dopo, e un segno che fa passare quell'invio senza
  domanda. I moduli «solo guardare» degli accessi (`data-solo-guardare`) non chiedono niente: i loro bottoni sono spenti.
  Con la domanda aperta i tasti rapidi di `gestionale.js` non valgono (le frecce fra «Sì» e «No» non cambiano giorno;
  resta Ctrl+Invio dentro una finestra con un modulo, lo schema dei Turni: dalla revisione `prove_18_browser.py` lo
  applica proprio con Ctrl+Invio), né Ctrl+Z e Ctrl+Y di `turni.js`.
- **Nell'animata** la barra che scorre in cima e il velo «Un momento…» (`animazioni.js`, all'invio dei moduli)
  partono solo con l'invio dopo il sì: il primo invio, fermato dalla domanda, non arriva a nessun altro ascoltatore (prima
  li fermava il `return confirm()` falso). La finestra non ha animazioni sue.
- **Turni** (`static/turni.js`): le due domande (sostituire o togliere i turni di 8 o più celle piene; copiare la
  settimana prima) usano `chiedi(testo, {si: 'verbo'})`, una promessa: `cambia()` va avanti solo dopo il sì
  (`esegui`), la copia fa `f.submit()` dopo il sì come prima. Restano senza segno nel programma: c'è Ctrl+Z.
- **La checklist non salvata** (`gestionale.js`) è un messaggio rosso in basso, con la ×, che resta finché si chiude.
  Nel primo passo lo faceva una funzione provvisoria di `domande.js`; dal secondo passo è `avvisa` di `static/avvisi.js`,
  la funzione unica dei messaggi in basso (vedi la sezione dopo).

**Le domande, una per una** (26 nei modelli, 2 in `turni.js`, l'alert della checklist; negli script il punto si dice per
nome, non per riga: le righe si spostano, e la revisione della tappa 3 ha trovato qui tre numeri vecchi; dal 28/12
quelle dei modelli le controlla `prove_domande.py`):

| Dove | Testo | Il sì | Cosa fa | Nel programma |
|---|---|---|---|---|
| `autoriparazione.html:42` | Cancellare N file rovinati messi da parte da più di 90 giorni (…)? … | Cancella i file | cancella i file rovinati vecchi | `app.autoriparazione` |
| `cassa.html:39`, `appuntamento.html:277` | Annullare il pagamento? | Annulla il pagamento | toglie il pagamento | `cassa.pagamento` |
| `cose_da_fare.html:15` | Eliminare? | Elimina | cancella la cosa da fare | `segreteria.cosa_fatta` |
| `regola_email.html:38` | Togliere questo allegato dall'email? | Togli | cancella l'allegato | `invii.regola` |
| `regola_email.html:45` | Eliminare questa regola? … | Elimina | cancella la regola, annulla i suoi invii in coda | `invii.regola` |
| `attesa_scheda.html:50` | Togliere la richiesta dalla lista? | Togli | cancella la richiesta | `segreteria.attesa_scheda` |
| `dove_registro.html:32` | Togliere questa riga dal registro? | Togli | cancella la riga | `dovesifa.togli` |
| `importa_anteprima.html:136` | Importare adesso? Prima viene fatto un backup del database. | Importa | importa, dopo la copia | (fuori: fa prima la copia) |
| `personale_tipi.html:56` | Eliminare il tipo CODICE? | Elimina | cancella il tipo (o lo spegne se è usato) | `personale.tipi_turno` |
| `impostazioni.html:105` | Rimettere la copia del GG/MM/AAAA HH:MM? … | Ripristina | rimette una copia (resta la spunta «confermo», `conferma=1`) | `viste.ripristina` |
| `serie.html:15` | Disdire questo e tutti i successivi della serie? | Disdici | disdice i successivi | `segreteria.serie` |
| `invii.html:241` | Annullare questo messaggio? | Annulla il messaggio | il messaggio in coda passa ad annullato | `invii.pagina` |
| `appuntamento.html:253` | Eliminare questo appuntamento? … | Elimina | cancella l'appuntamento | `app.appuntamento` |
| `paziente.html:84` | Eliminare questa scheda? | Elimina | cancella il paziente | `pazienti.scheda` |
| `paziente.html:141` | Eliminare il documento? | Elimina | cancella il documento | `documenti.elimina_documento` |
| `personale_persona.html:59` | Eliminare NOME? | Elimina | cancella la persona (se non ha turni) | `personale.persona` |
| `sposta_blocco.html:45` | Spostare gli appuntamenti selezionati? | Sposta | sposta e avvisa | `segreteria.sposta_blocco` |
| `modulo.html:21` | Eliminare il modulo? | Elimina | cancella il modulo da stampare | `documenti.modulo` |
| `ambulatori_settimana.html:71` | Togliere MEDICO da STANZA il GIORNO, da questa settimana in poi? … | Togli | toglie il turno (o lo chiude) | `ambulatori.togli` |
| `tariffario.html:46` | Eliminare il tariffario «NOME»? … | Elimina | cancella il tariffario | `tariffari.scheda` |
| `da_confermare.html:23` | Eliminare l'appunto? | Elimina | cancella l'appunto | `segreteria.appunto_azione` |
| `scheda.html:78` | Eliminare questo medico? / questa stanza? / questa prestazione? / questo turno? / questa struttura? / questa assenza? / questa chiusura? | Elimina | cancella (con i controlli di ogni scheda) | `anagrafiche`, sette rami |
| `accessi.html:88` | Togliere l'utente NOME? Non potrà più entrare dagli altri PC. | Togli | toglie l'utente degli altri PC (arrivato con `accessi.py`, in più del piano) | `accessi.pagina` |
| `cruscotto_online.html:55` | Cambiare la chiave della Direzione / del Reparto? … | Cambia la chiave | fa una chiave nuova: il collegamento di prima non apre più i dati nuovi (arrivato con il cruscotto online, in più del piano) | `cruscotto_configura.pagina` |
| `cruscotto_online.html:83` | Togliere i dati da internet? … | Togli i dati | spegne il cruscotto e toglie i dati da GitHub (come sopra) | `cruscotto_configura.pagina` |
| `turni.js`, `cambia` (Canc o un codice su molte celle) | Togliere i turni di N celle? / Sostituire i turni già messi in N celle? (Ctrl+Z annulla) | Togli / Sostituisci | mette o toglie turni in molte celle | (fuori: c'è Ctrl+Z) |
| `turni.js`, «Copia la settimana prima» | Copiare qui i turni della settimana prima? … | Copia | copia la settimana prima | (fuori: c'è Ctrl+Z) |
| `gestionale.js`, la checklist della Sala | Checklist non salvata: … | — | (non è una domanda) | messaggio rosso in basso |

**Nel programma, il segno `risposta=si`** (`comune.senza_risposta`, `comune.risposto_si`, `comune.NON_CAMBIATO`): per
le 25 domande della tabella che cancellano o cambiano dati (le 22 del piano, il «Togli» di un utente e, dal 28/12, le
due del cruscotto online) il programma, in 29 punti (sette per le anagrafiche, uno per le due del cruscotto), senza
`risposta=si` non tocca niente, torna alla pagina e dice in rosso «Non è stato cambiato niente: per farlo, usa il
bottone e rispondi sì alla domanda.». Il controllo sta prima di ogni scrittura
(per Ripristina dopo la spunta «confermo», che resta com'è con il suo nome `conferma=1`; lo stesso per Unisci). Il nome
non è `conferma`, così il programma distingue la spunta dalla risposta. Restano fuori: l'importazione (fa prima la copia
di sicurezza), le due di Turni (Ctrl+Z), il «Togli» di Dove si fa chiesto in JSON da `dove.js` (l'«Annulla» subito dopo
«Segna», senza domanda), le notifiche (Fatto e Domani; «Elimina» chiesto come notifica risponde nel JSON con
`NON_CAMBIATO`, senza un messaggio in sospeso). La forma di `/notifiche.json` non cambia.

**Il segno non è nei moduli** (scelta di questo passo): lo mette `domande.js` al sì, solo per quell'invio. Così i
moduli delle pagine restano quelli di oggi per `strumenti/confronta_rami.py` (stessi campi), e un modulo mandato senza
passare dalla domanda (uno script, un'estensione del browser, un doppio invio) non cancella niente. Approvati in
`strumenti/cambiamenti_approvati.txt`: la finestra nella cornice (`cornici@cornice domanda`), i suoi due bottoni
(`voci@cornice`, «Sì» e «No, torna indietro», che senza domanda aperta non si vedono) e `role=alertdialog`.

**Le prove.** `prove_domande.py` (nuova, senza browser): nessun `confirm(` né `alert(` nei modelli e negli script
(gemello: le forme di prima si vedono); l'elenco delle domande (`ELENCO`, come la tabella qui sopra): ogni
`data-conferma` dei modelli è dell'elenco con il suo verbo, ognuna c'è, ogni modello con una domanda ha la finestra
(gemello: una tolta, una in più, un verbo cambiato, un modello senza menu); per ognuna delle 25 domande, in 31 casi (i
sette rami delle anagrafiche, la cassa dalle due pagine) sui dati di `strumenti/demo.py` (`CASI`), la pagina con la
finestra e la domanda di sempre, il modulo letto dalla pagina e mandato come lo manda il browser senza
`risposta=si`: il database (riga per riga, `iterdump`) e i file rovinati restano uguali e il messaggio è rosso; lo
stesso modulo con il segno fa quello che faceva prima del sì (è il gemello); l'importazione e il JSON di `dove.js`
fuori dal segno; la notifica; ogni file del programma con il controllo è
nell'elenco. `prove_domande_browser.py` (nuova, nel browser, sul
gestionale di prova): per 19 domande che i dati di prova mostrano, il clic non manda niente e apre la domanda con il
testo e il verbo dei suoi attributi; no ed Esc non mandano niente e rimettono il fuoco sul bottone; all'apertura il
fuoco è sul no; con il sì parte un invio solo, con i campi del bottone premuto (`FormData` con il bottone) più
`risposta=si` (fermato nella pagina, così i dati di prova non cambiano), poi il segno non resta e un altro clic chiede
di nuovo; «Elimina» dell'appuntamento manda `azione=elimina`; un modulo «solo guardare» non chiede; la domanda nello
schermo e scoperta a 1366×657, 1024, 683 e 390 px; con la domanda aperta frecce, G, E, D, N, T e ? fermi; una cosa da fare
aggiunta ed eliminata davvero con il sì (la richiesta vera ha `risposta=si`); in Turni, in un mese lontano, le due
domande di `chiedi()` su nove celle (no, Esc, sì, Ctrl+Z dopo, e il mese torna vuoto); la checklist rifiutata rossa in
basso, ancora lì dopo 6 secondi, chiusa con la ×; nessuna finestrella del browser e nessun errore JavaScript.
`aiuti_browser.rispondi()` risponde alla finestra nuova (stessa firma; `esc=True` per Esc; `d.verbo`,
`d.nella_pagina`; il sì non aspetta la pagina dopo, come accettare una finestrella: chi la vuole ha
`pg.expect_navigation()` fuori), e `prepara_domande` continua a prendere le finestrelle del browser rimaste, che devono
essere zero; `messaggio_in_basso(pg)` legge il messaggio rosso (lo usano `prove_accessi_browser.py` per la checklist e la
prova nuova). Tutte le richieste delle prove senza browser che cancellano o cambiano dati mandano `risposta=si`
(`prove2`, `prove200`, `prove_14`, `prove_15`, `prove_18`, `prove_19`, `prove_111`, `prove_111_turni`, `prove_112`,
`prove_145`, `prove_146`, `prove_accessi`, `prove_anagrafiche`, `prove_autoriparazione`, `prove_funzioni`,
`prove_personalizzazione`, `prove_tariffari`, `campagna.py`): trovate facendo girare tutte le raccolte su una copia con
un registro dentro `comune.risposto_si`, finché nessuna richiesta è arrivata senza il segno (fuori da
`prove_domande.py`, che lo fa apposta). `prove_18.py` e `prove_tariffari.py` leggono la domanda dall'attributo
`data-conferma` (l'apostrofo nel nome), `prove_autoriparazione.py` cerca `data-conferma` invece di `confirm(`,
`prove_mattoni.py` conta `_domanda.html` e `domande.js` fra i file nuovi.

Corretto, da sapere: `prove_menu.py` («dalla seconda struttura, in un giorno che non è oggi») cadeva dal 23/11 anche
sul ramo senza la tappa 3: il giorno della prova è oggi più 9 giorni, e il Mese ha come giorno il primo del mese; passava
solo quando quel giorno era il primo di un mese (il 22/11). Ora per il Mese la prova vuole il primo del mese.

Fatti nel passo dopo della tappa 3 (sezione qui sotto): la campanella e i messaggi in basso con la funzione unica (al
posto di `avvisa` e delle due copie di `turni.js` e `dove.js`), e `prove_tendine_browser.py` con i riquadri nuovi,
domanda compresa. Resta del browser l'avviso «Lasciare la pagina?» di
`turni.js` (`beforeunload`, mentre un salvataggio è in corso): non è una domanda del programma e la pagina non lo può
disegnare.

Fatto nel terzo passo (sezione «Le prove della tappa 3 e i loro mutanti»): `prove_domande_browser.py` fa ogni domanda
con il sì vero, e prende l'elenco dal codice; `prove_domande.py` prende dal codice anche i controlli del segno.

Le verifiche, il 28/11/2026, dalle due cartelle: tutte le prove senza browser verdi (38 raccolte, in 861 e 829 s;
`prove_domande.py` 36 prove); nel browser tutte le raccolte, su un gestionale di prova per cartella (porte 5604 e 5605):
16 nella normale (1467 controlli; `prove_domande_browser.py` 97) e 18 nell'animata (1532), tutte verdi (nell'animata
lanciate una per una, nell'ordine del lanciatore, con un TMPDIR corto: sotto la cartella del giro il socket di Chromium
passa i 107 caratteri); `strumenti/equivalenza_selettori.py` su un gestionale di prova appena avviato: 215 confronti,
215 uguali; `confronta_rami.py` dalle due cartelle: 610 pagine, nessuna diversa (206 solo per i cambiamenti approvati,
46 regole di cui 29 solo per la cornice), la cornice senza differenze (457 parti approvate), 49 fogli e pagine che si
stampano in PDF, nessuno diverso (1 approvato, la guida da stampare); `allinea_animata.py`: 266 file comuni, tutti
uguali; `grep -rn 'confirm(\|alert(' templates static/*.js`: niente, nelle due cartelle. I mutanti, ognuno su una copia
in /dev/shm, presi tutti: senza browser 32 su 32 (il controllo tolto da ognuno dei 28 punti del programma, la domanda
tolta da un modello, il segno scritto nel modulo, la finestra tolta da `base.html`, un `confirm(` tornato); nel browser
10 su 10, ognuno con il suo gestionale di prova (il sì con `form.submit()`, nessuna domanda, il fuoco non sul no, il
segno che resta nel modulo, i tasti rapidi con la domanda aperta, la domanda nei moduli «solo guardare», Turni senza
`chiedi`, la checklist non rossa, il fuoco che non torna al bottone, Esc che vale sì). Due mutanti del primo giro erano
equivalenti e sono stati rifatti: togliere solo `no.focus()` (c'è anche `autofocus` sul no) e togliere solo il fuoco
rimesso al bottone (la `<dialog>` lo rimette da sé, chiudendosi): ora il primo li toglie tutti e due, il secondo sposta il
fuoco altrove.

### La campanella e i messaggi in basso (tappa 3 della base, secondo passo, 28/11/2026)

Fino alla tappa 2 le notifiche (cose da fare, conferme, giornate da chiudere, backup, aggiornamenti, letti, messaggi non
partiti, riparazioni) comparivano da sole in basso a destra, al più quattro, e coprivano la griglia per 15 secondi; i
messaggi dopo un'azione stavano in cima alla pagina; Turni e Dove si fa avevano ognuno la sua copia dei messaggi in basso.
Dalla tappa 3 (piano, tappa 3; `piano/DECISIONI-VESTE.md`, Cornice; tavole Nefro-* e Avvisi):

- **La campanella** (`templates/_campanella.html`, nel posto che la barra in alto le teneva, `data-cornice="campanella"`;
  il comportamento in `static/avvisi.js`, nella testa di `base.html`): un bottone 44×44 con l'icona della campanella e il
  numero degli avvisi non chiusi, nel colore della struttura, **rosso se fra loro c'è un avviso rosso**; il nome del
  bottone lo dice ai lettori di schermo («Avvisi: 9, di cui 2 urgenti», «Avvisi: nessuno»), e dalla revisione anche il
  suo title, che si vede passandoci sopra con il mouse (DECISIONI-VESTE: le icone senza testo hanno il nome nel title).
  Gli stessi dati di prima:
  `/notifiche.json` della struttura della pagina, la cui forma non cambia (dagli altri PC `accessi.py` la filtra per area
  come prima); il pannello ha l'id e l'indirizzo delle notifiche di prima (`id="notifiche"`, `data-indirizzo`). Si
  chiedono 0,8 secondi dopo la pagina e poi ogni 5 minuti, come prima.
- **Il pannello «Avvisi»** (largo 380 px, sotto la campanella, allineato a destra): prima i rossi, poi gli altri; ognuno
  con il titolo, il testo (il collegamento di prima), «Fatto» e «Domani» se li ha (le richieste di prima: POST con
  `X-Richiesta: notifica`) e la × «Chiudi l'avviso «titolo»»; «Nessun avviso.» se non ce n'è. Si apre con un clic (il
  fuoco va nel pannello) e si chiude con Esc (il fuoco torna alla campanella), con un clic fuori, con la campanella
  (dalla revisione anche quando si è aperto da solo: prima il primo clic lo faceva diventare «aperto con il clic» e ne
  serviva un secondo), con la × «Chiudi gli avvisi» accanto al titolo (come nella tavola Avvisi; la fa lo script) o
  uscendo con il tasto Tab. Con Esc e una domanda aperta, Esc è della domanda (vale no). Scorre per conto suo e finisce
  sopra i messaggi in basso: nessuno dei due copre l'altro. «Fatto» e «Domani», mentre la richiesta parte, hanno
  `aria-disabled` e non `disabled` (un bottone spento perde il fuoco, che Chromium porta sul body: con la tastiera non si
  sapeva più dove si era); un secondo clic intanto non conta, e fatto il fuoco va all'avviso dopo, come con la ×.
- **Si apre da solo come la notifica di prima**: quando c'è un avviso non visto nelle ultime 2 ore (`notifiche-viste`,
  come prima). Dalla revisione: **un avviso mai visto in questa scheda lo apre subito**, anche se si era aperto da poco
  (prima un avviso nuovo arrivato dopo l'apertura da sola passava inosservato: il numero, già rosso tutto il giorno per
  i posti letto, passava da 8 a 9); per gli avvisi già visti più di 2 ore fa si apre **al più una volta ogni 2 ore**
  (`campanella-da-sola` in sessionStorage). Aperto da solo **mostra solo gli avvisi nuovi, al più 4, prima i rossi**,
  come le notifiche di prima (gli altri nuovi alle pagine dopo, 4 alla volta; prima mostrava tutto l'elenco, alto
  quanto la finestra, e copriva i comandi in alto a destra), più «Tutti gli avvisi (N)», che apre l'elenco intero con il
  fuoco nel pannello; sono «visti» solo quelli che si sono visti. Non prende il fuoco, lo annuncia ai lettori di schermo
  («3 avvisi nuovi nella campanella, in alto a destra.», in una zona `aria-live` nascosta) e si richiude dopo 15 secondi
  (non con il mouse sopra: uscito il mouse, dopo 6), come le notifiche di prima. Chiuso, non copre niente: le notifiche
  di prima coprivano la griglia, la campanella no.
- **Un avviso chiuso** (×, «Fatto», «Domani») resta chiuso finché la scheda del browser è aperta (`notifiche-chiuse` in
  sessionStorage, come prima; in una scheda nuova torna). Il numero conta quelli non chiusi (scelta di questo passo: la
  ricognizione lasciava da decidere fra non chiusi e non visti; con i non chiusi la campanella ricorda le cose da fare
  finché non si fanno o si chiudono). Se «Fatto» o «Domani» non si salvano (dagli altri PC «solo guardare», o il programma
  che non risponde) l'avviso resta e il motivo va in un messaggio rosso in basso; prima la notifica si chiudeva lo stesso.
- **Nel riepilogo live** (`body.pagina-live`, anche senza il Modo schermo) la campanella c'è ma nascosta (`pagina_live`,
  letto in `base.html` dal blocco `classe_body`) e gli avvisi non si chiedono, come prima: hanno dei nomi, e non visti
  risulterebbero visti nelle altre pagine. Nel Modo schermo, nei fogli da stampare, nell'accesso e nella propria password
  dagli altri PC non c'è (sono le pagine senza menu). Il pannello lo riempie solo lo script, mai il programma
  (`prove_canarino.py`).
- **I messaggi in basso**: una funzione sola, `avvisa(righe, livello, azione)` di `static/avvisi.js` (livello «ok»,
  «avviso» giallo o «errore»; azione `{etichetta, fai}` per «Annulla» e «Rifai»), per i messaggi del programma dopo
  un'azione (i `flash`, che `base.html` scrive come prima nella zona «Messaggi» in cima a `<main>` e che lo script
  prepara), per Turni (`turni.js`), Dove si fa (`dove.js`: tolto `#avvisi-dove` da `dove.html`) e la checklist della Sala:
  le due copie e la funzione provvisoria del primo passo non ci sono più. Nelle pagine con la cornice la zona sta in
  basso, al centro della colonna della pagina (non sopra il menu), e c'è sempre, anche vuota, perché i lettori di schermo
  la conoscano prima del primo messaggio; ogni messaggio ha «Chiudi il messaggio». **Gli errori e gli avvisi gialli
  restano finché si chiudono; gli «ok» spariscono dopo 6 secondi** (non con il mouse sopra o il fuoco dentro) ma restano
  nella zona per i lettori di schermo, senza bottoni, fino al cambio pagina. Dalla revisione un «ok» lungo resta di più
  (1 secondo ogni 15 caratteri oltre gli 80: i 188 caratteri del codice fiscale calcolato, con il nome della copia,
  14 secondi) e uno con un bottone almeno 9 secondi («Annulla» dopo «Segna» in Dove si fa restava 9 secondi; in Turni gli
  «ok» con «Annulla» restavano 7). Al più 4 sullo schermo: **escono prima gli «ok»** (i più vecchi, mai quello appena
  arrivato), **mai gli errori e gli avvisi gialli**, che restano finché si chiudono (prima usciva il più vecchio anche se
  era rosso: contro la decisione); un messaggio uguale a uno sullo schermo (stesso livello e testo) ne prende il posto, in
  fondo, invece di aggiungersi, e così uno con lo stesso `posto` (`avvisa(…, {posto: 'codice'})`: in Turni il codice
  scritto che non c'è, uno solo alla volta; prima ogni tasto sbagliato aggiungeva un messaggio rosso). Un «ok» nuovo di
  uno script toglie dallo schermo l'«ok» di prima (in Turni il suo «Annulla» non varrebbe più). Più errori del programma
  arrivati insieme (dopo un salvataggio con più cose da correggere) sono un messaggio rosso solo, una riga per errore,
  con una × sola (lo stesso per gli avvisi gialli): la pila di tre riquadri copriva il 28% della finestra, proprio sopra
  i campi da correggere. Un campo che prende il fuoco (tasto Tab, clic sull'etichetta) resta sopra i messaggi:
  `scroll-padding-bottom` della pagina uguale al loro spazio (prima, con tre errori, sette campi prendevano il fuoco
  sotto di loro). In Turni il riquadro che scorre finisce sopra i messaggi (prima il suo fondo stava sotto, e la cella
  che si scriveva ci finiva sotto). L'invito della guida («Prima volta su questa pagina?», in basso a sinistra) sale
  sopra i messaggi: prima ne copriva l'inizio.
  Blu i messaggi fatti, rossi gli errori, gialli gli avvisi; il testo va a capo, largo al più 640 px. La pagina sotto
  prende in fondo lo spazio dei messaggi (`--v-spazio-messaggi`), così, scorsa fino in fondo, niente resta sotto di loro.
  Con la scheda di Dove si fa aperta i messaggi stanno al centro di quello che resta (sotto 900 px le stanno sopra, e la
  scheda prende in fondo il loro spazio). Il testo sta direttamente nel messaggio, con la classe `errore` se è rosso:
  `prove_sicurezza_browser.py` e `aiuti_browser.nella_zona` li trovano come prima (una volta sola, rossi solo gli errori,
  non tornano ricaricando). Nelle pagine senza menu i messaggi restano in cima, fermi, come prima.
- **I piani**: la barra in alto a 42 (con il pannello), i messaggi a 44, sopra la pagina e sotto quello che si apre per
  lavorarci (la tendina Aiuto del menu, la scheda di Dove si fa e la scelta del turno, a 45). Un primo tentativo con la
  barra e il menu sopra i messaggi copriva la scelta del turno (`prove_18_browser.py` l'ha visto).
- **Il riquadro dei tasti rapidi** resta com'è: `_notifiche.html` è diventato `_tasti.html` (solo `#aiuto-tasti`).
- **Nell'animata** le animazioni delle notifiche di prima passano alla campanella (`animazioni.css`, `animazioni.js`, che
  la cercano per id e attributi, mai per classi `v-`): il pannello scende, gli avvisi entrano da destra uno dopo l'altro
  (`a-notifica`, sfalsati), l'avviso rosso ha l'icona di avviso nel titolo, il numero rimbalza, e il pannello aperto da
  solo ha in fondo la barra del tempo che resta (15 secondi, ferma con il mouse sopra, 6 dopo; aperto con un clic no). I
  messaggi in basso salgono invece di scendere (`a-sale`), e la spunta dei messaggi fatti prende il colore del testo, sul
  blu; nel messaggio sparito dallo schermo (`data-andato`) lo spazio per la spunta non c'è (largo un pixel, per i lettori
  di schermo). Le regole della sola animata sui messaggi dei Turni (`.avviso-turni`) non servono più. Prove:
  `prove_animazioni.py` (il messaggio che sale e la spunta del colore del testo; il pannello che scende, gli avvisi
  sfalsati, la barra del tempo solo aperto da solo) e `prove_icone_animate.py` (l'icona nell'avviso rosso del pannello,
  non negli altri).

**Scelte da far vedere a Giovanni** (predefinite qui, si cambiano in `static/avvisi.js`, `static/domande.js`,
`templates/_domanda.html` e `static/veste.css`):
- il numero conta gli avvisi non chiusi (non quelli non visti);
- il pannello si apre da solo subito con un avviso mai visto in questa scheda, e per gli avvisi già visti più di 2 ore
  fa al più una volta ogni 2 ore (revisione: prima anche un avviso nuovo aspettava le 2 ore, e passava inosservato);
  aperto da solo mostra al più 4 avvisi nuovi, prima i rossi, e gli altri nuovi alle pagine dopo, come le notifiche di
  prima (con 10 avvisi in una scheda nuova si apre da solo tre pagine di fila: 4, 4 e 2); si richiude dopo 15 secondi,
  come le notifiche di prima;
- nella domanda il fuoco è sul no: **Invio dopo la domanda vuol dire no** (prima, nella finestrella del browser, il fuoco
  era su OK e «Invio, Invio» su «Elimina» cancellava; ora non cancella niente e la pagina non dice niente). È la scelta
  più sicura; il codice si cambia (`autofocus` e `no.focus()` sul sì) solo se Giovanni vuole il fuoco sul sì;
- quanto restano gli «ok»: 6 secondi (la decisione), di più se sono lunghi (1 secondo ogni 15 caratteri oltre gli 80:
  la decisione dei 6 secondi non pensava ai messaggi con istruzioni o nomi di file, fino a 190 caratteri, che prima
  restavano in cima fino alla pagina dopo), almeno 9 secondi con un bottone («Annulla» dopo «Segna» in Dove si fa: era
  9 secondi; in Turni gli «ok» con «Annulla» erano 7, e c'è anche Ctrl+Z; gli «ok» senza bottone di Dove si fa erano 5);
- gli errori e gli avvisi gialli dei messaggi in basso (per esempio il riposo breve nei Turni) restano finché si
  chiudono, come dice la decisione per gli errori, anche quando sono più di 4: sullo schermo escono solo gli «ok» (prima
  usciva il più vecchio, anche rosso); lo stesso messaggio due volte e il codice sbagliato dei Turni non si accumulano;
- più errori del programma dopo un salvataggio sono un messaggio rosso solo, una riga ciascuno, con una × sola (prima
  della tappa 3 erano riquadri separati in cima alla pagina; in basso, separati, coprivano i campi da correggere);
- l'invito della guida («Prima volta su questa pagina?») sale sopra i messaggi in basso, quando ce ne sono;
- aperto, il pannello copre la parte della pagina sotto di lui, linguette comprese, come una tendina; sotto 900 px i
  messaggi stanno sopra la scheda di Dove si fa; la frase della guida sulle notifiche cambia nella tappa 10.

**Il segno nel confronto con il principale.** La campanella sta nel suo `data-cornice`, dentro la barra: la sua voce
«notifiche» → `/notifiche.json` è quella di prima; approvati in `strumenti/cambiamenti_approvati.txt`, con il perché, il
bottone (`voci@cornice` «Avvisi»), il suo nome (`aria-label=Avvisi`), il titolo e la riga vuota del pannello («Avvisi»,
«Nessun avviso.») e la frase delle Cose da fare che descriveva le notifiche in basso a destra («compaiono fra gli avvisi
della campanella, in alto a destra»). La frase della guida (`guida.py`, «Le notifiche») resta per la tappa 10, con le
immagini, i video e il PDF della guida: cambiarla ora cambierebbe una pagina del PDF della guida a metà, che il confronto
in PDF non può approvare. I messaggi in basso non cambiano l'HTML che il programma manda (le classi `v-` e `data-livello`
in più non sono nel confronto). Contro quale principale (revisione): il confronto predefinito è con la 1.12.7 (`origin/ccr-07f8e160-7j5lup`), e le
verifiche di questa tappa sono contro di lei. Contro il programma della base senza la tappa 3 (`ccr-interfaccia`,
`d3fc35f`) la cornice aveva in più `role=region` e `aria-label=Notifiche` sulla zona delle notifiche (li aveva messi la
tappa 1): la tappa 3 li toglie, perché il pannello della campanella è una `<section>` con il nome «Avvisi» dal suo titolo
(`aria-labelledby`), una regione con un nome anche per i lettori di schermo. La regola della tappa 1 che li approvava come
aggiunti non approvava più niente ed è tolta; al suo posto una «sostituisci» (`segni@cornice`) li toglie dal principale,
con il perché: contro tutti e due i principali il confronto finisce con 0 differenze nella cornice.

**Le prove.** `prove_avvisi_browser.py` (nuova, nel browser, non salva niente; 53 controlli): il numero e il nome della
campanella dagli avvisi di `/notifiche.json`, rosso con gli avvisi rossi (gemelli: senza rossi, e senza avvisi con «Nessun
avviso.», con la risposta del programma cambiata dalla prova); il pannello che si apre da solo nella prima pagina della
scheda senza prendere il fuoco, con l'annuncio, gli avvisi visti, e con l'orologio della pagina mandato avanti la
chiusura dopo 15 secondi, il mouse sopra che lo tiene aperto e i 6 secondi dopo, la regola delle 2 ore (gemelli: due ore
dopo sì, con gli avvisi già visti no); clic, Esc con il fuoco di nuovo sulla campanella, clic fuori, tasto Tab; la × che
resta ricaricando e torna in una scheda nuova; «Fatto» e «Domani» fermati dalla prova (la richiesta di prima; rifiutati e
senza risposta: l'avviso resta, il motivo in rosso in basso); riepilogo live, Modo schermo e il gemello di una pagina
normale; i messaggi del programma in basso al centro della colonna, l'«ok» sparito dopo 6 secondi ma nella zona e senza
bottoni, l'errore che resta e si chiude, nessuno che torna ricaricando; i messaggi degli script (errori e gialli che
restano, al più 4, l'«ok» nuovo che toglie quello di prima, il mouse sopra, «Annulla»); la zona «Messaggi» che c'è
anche vuota (gemello: nel Modo schermo no); nelle pagine senza menu i messaggi in cima.
`prove_tendine_browser.py`: i riquadri nuovi (`riquadri_nuovi`) a 1366×657, 1024 e 683, in chiaro e in scuro, su
quattro pagine (giorno con la sala, Turni, Conferme, Oggi): la campanella scoperta; il pannello aperto con ogni avviso,
collegamento e bottone scoperto e dentro la finestra, che non copre barra e menu (sta sopra la pagina come una tendina,
anche sopra le linguette, finché si chiude), Esc; tre messaggi scoperti, nella colonna, che non coprono menu, barra e
linguette, e con la pagina scorsa in fondo niente della pagina sotto (contando solo la parte che si vede: una cella dei
Turni fuori dal suo riquadro che scorre non si vede comunque); il pannello aperto con i messaggi; la domanda; Dove si fa
con la scheda aperta (scoperta in cima e in fondo da 900 px, in fondo sotto). Gemelli: un riquadro sopra i messaggi, la
pagina senza lo spazio in fondo, il pannello lungo fino in fondo (finisce sotto i messaggi), il pannello spostato sopra
il menu, i messaggi non spostati sotto la scheda di Dove si fa. Il pannello aperto da solo con «Oggi»: i suoi avvisi
scoperti, e non prende il fuoco. `prove_cornice_browser.py`: il tasto Tab dal menu alla ricerca e poi alla campanella,
con il pannello chiuso fuori dal giro (gemelli: la campanella spostata dopo il menu, il pannello che resta nel giro);
la barra su una riga con la campanella. Riscritte con gli aiuti nuovi (`aiuti_browser.py`: `campanella`,
`pannello_avvisi`, `avvisi_della_campanella`, `apri_la_campanella`, `aspetta_la_campanella`, `messaggi_scritti`,
`ultimo_messaggio`, `azione_del_messaggio`, `togli_i_messaggi`, `messaggio_in_basso` sulla zona unica):
`prove_16_browser.py` (la notifica «Aggiornamento disponibile» dal pannello), `prove_112_browser.py` (nel riepilogo live
la campanella nascosta e nessuna richiesta, il gemello nel riepilogo del periodo), `prove_18_browser.py` e
`prove_19_browser.py` (gli avvisi di Turni e Dove si fa sono i messaggi in basso di tutti), `prove_domande_browser.py`
(la checklist), `prove_sicurezza_browser.py` (ricaricando, la zona c'è ma è vuota). `prepara_domande` ferma il pannello
che si apre da solo (`ferma_la_campanella`): coprirebbe la pagina in alto a destra per 15 secondi nelle raccolte che non
provano la campanella. `strumenti/equivalenza_selettori.py` ha le coppie nuove (con la campanella: `#campanella`,
`#notifiche`, `#notifiche li`, i collegamenti, la ×; i messaggi dei Turni con `data-livello`); `genera_immagini_guida.py`,
`genera_video_guida.py` e `foto_pagine.py` nascondono anche il numero della campanella, che cambia ogni giorno;
`prove_installato.py` chiede anche `domande.js` e `avvisi.js`; `prove_mattoni.py` conta `_campanella.html` e `avvisi.js`
fra i file nuovi, e le coppie di colori nuove (numero, avvisi rossi, messaggi) stanno in `strumenti/leggi_gettoni.py`.

Le verifiche, il 28/11/2026, dalle due cartelle: tutte le prove senza browser verdi (38 raccolte, in 764 e 943 s); nel
browser tutte le raccolte, ognuna su un gestionale di prova appena avviato per cartella: 17 nella normale (1884
controlli; `prove_avvisi_browser.py` 53, `prove_tendine_browser.py` 653, `prove_cornice_browser.py` 653) e 19 nell'animata
(1954; nell'animata lanciate una per una con un TMPDIR corto), tutte verdi; `strumenti/equivalenza_selettori.py` su un
gestionale di prova appena avviato: 218 confronti, 218 uguali; `confronta_rami.py` dalle due cartelle: 610 pagine,
nessuna diversa (206 solo per i cambiamenti approvati, 50 regole di cui 32 solo per la cornice), la cornice senza
differenze (457 parti approvate), 49 fogli e pagine che si stampano in PDF, nessuno diverso (1 approvato, la guida da
stampare); `allinea_animata.py`: 269 file comuni, tutti uguali; `grep -rn 'confirm(\|alert(' templates static/*.js`:
niente, nelle due cartelle. I mutanti, ognuno su una copia in /dev/shm con il suo gestionale di prova, presi tutti, 24 su
24: nel browser il numero che conta anche gli avvisi chiusi, il numero mai rosso, il pannello aperto da solo a ogni
pagina, che prende il fuoco o non si richiude, il fuoco che non torna alla campanella, il riepilogo live che chiede gli
avvisi, gli «ok» che non spariscono, gli errori che spariscono, «Fatto» rifiutato che toglie l'avviso, l'«ok» sparito
con i bottoni, la zona dei messaggi fatta solo al primo messaggio, Dove si fa e Turni con la loro copia dei messaggi, la
pagina senza lo spazio dei messaggi in fondo, il pannello lungo fin sotto i messaggi, i messaggi sopra il menu, i
messaggi sotto la scheda di Dove si fa; senza browser un colore scritto a mano, una classe di oggi da sola in
`veste.css`, un colore di testo senza la sua coppia; nell'animata la barra del tempo tolta, l'icona dell'avviso rosso
tolta, i messaggi che scendono. Trovato e corretto provando: nell'animata «Stampa e scarica», aperta mentre il pannello si
apriva da solo, lo chiudeva (un clic fuori): la prova ora guarda il pannello prima di toccare altro.

### Le prove della tappa 3 e i loro mutanti (tappa 3 della base, terzo passo, 28/11/2026)

Il terzo passo non cambia il programma: cambia le prove della tappa 3, ognuna con un mutante che la fa cadere, e
controlla che le prove di prima prendano ancora i loro difetti. Ogni mutante è stato fatto su una copia
(`/dev/shm/t3m/<nome>/`), con il suo gestionale di prova quando servivano le prove nel browser, mai sui file del ramo.

- **`prove_domande_browser.py`, riscritta: il sì vero per ogni domanda.** Fino al passo prima il sì si fermava nella
  pagina (i dati non cambiavano) e le domande erano solo quelle che i dati di prova mostrano (19). Ora l'elenco la prova
  lo prende dal codice: ogni `data-conferma` dei modelli (`templates/*.html`; per `scheda.html` i sette testi di
  `anagrafiche.py`), 34 in tutto, e le due `chiedi()` di `static/turni.js` con le loro tre frasi. Ognuna si fa con il sì
  vero, su qualcosa che la prova prepara da sé con le richieste di sempre: una cosa da fare, un appunto, una richiesta
  della lista d'attesa, una riga del registro di Dove si fa, un turno messo con il «+» in una settimana lontana, un tipo
  di turno, una persona con l'apostrofo, una regola email spenta con il suo allegato, un modulo, un tariffario con
  l'apostrofo, un appuntamento lontano di Galasso (la sua email va in coda; pagato e poi annullato dalla Cassa e
  dall'appuntamento), una serie di tre, uno spostamento a blocchi, un medico con un turno e un'assenza, una stanza, una
  prestazione, una struttura, una chiusura, un utente degli altri PC, una rubrica importata da Excel con un documento
  nella scheda, una copia del database fatta con «Fai un backup adesso». Per ognuna: il no ed Esc non mandano niente e
  il dato è ancora com'era (lo si chiede al programma); il sì manda una richiesta sola, all'indirizzo del modulo, con i
  campi del bottone premuto (anche nei moduli con i file) più `risposta=si`; la pagina dopo dice quello di sempre
  («Persona eliminata», «Pagamento annullato», «Importazione completata»…), senza messaggi rossi e senza «Non è stato
  cambiato niente», e il dato è cambiato. Alla fine: ogni domanda del codice fatta con il sì che ha cambiato i dati,
  nessuna fuori dall'elenco, e ogni frase delle `chiedi()` di Turni (sostituire e togliere più di 8 celle, e «Copia la
  settimana prima», nuova qui, con no, Esc e sì, in un anno lontano che alla fine torna vuoto). Restano le prove di
  prima: il fuoco sul no e di nuovo sul bottone, il segno che non resta (su un invio fermato dalla prova), «solo
  guardare», la domanda dentro lo schermo a quattro larghezze, i tasti fermi, la checklist rossa, nessuna finestrella del
  browser, nessun errore JavaScript. I file rovinati la prova li mette nella cartella del gestionale di prova solo se è
  su questo PC (il percorso lo dice la pagina Controllo del programma); altrimenti lo scrive, e quella domanda la fa solo
  `prove_domande.py`. I dati di prova restano come erano (la prova cancella quello che crea; la copia rimessa è quella
  fatta un momento prima): restano le copie del database (la sua, quella «prima del ripristino» e quella
  dell'importazione) e un messaggio annullato nel registro di Email e WhatsApp.
- **`prove_domande.py`**: `grep -rn 'confirm(\|alert(' templates static/*.js` vuoto è una prova, sugli stessi file del
  grep (tutto `templates`, anche nelle sottocartelle e non solo `.html`, e i `.js` di `static`; gemelli: le forme di
  prima si vedono, `role="alert"` no, e in una cartella finta un file in una sottocartella di `templates` e uno script
  sì, un `.js` dentro una cartella di `static` no). L'elenco dei controlli del segno preso dal codice, non scritto a mano
  due volte: le chiamate a `senza_risposta()` e `risposto_si()` lette con `ast` (30 chiamate in 14 file: i 29 punti, uno
  ne ha due) devono avere fermato tutte almeno una delle richieste senza segno dei casi (la prova cambia le due funzioni
  con una spia che segna file, riga e pagina del programma), e ogni domanda dell'elenco con il segno deve essere stata
  fermata dalla pagina scritta nell'elenco (`request.endpoint`); una chiamata nuova senza il suo caso fa cadere la prova.
  Gemelli: le chiamate scritte `comune.x()`, una chiamata nuova senza caso, una domanda senza fermata, una fermata da
  un'altra pagina. La checklist non salvata: il pezzo di `gestionale.js` manda `avvisa(…, 'errore')` con il motivo del
  programma o «il programma non risponde» e rimette la casella com'era; il programma risponde il conto in JSON a una
  voce che c'è, 400 senza JSON a una che non c'è (gemelli: la forma della 1.12 con la finestrella, il messaggio non
  rosso). La campanella e `/notifiche.json`: in una pagina di ogni struttura c'è la campanella con il pannello vuoto (lo
  riempie lo script) e l'indirizzo degli avvisi di quella struttura; ogni avviso ha i campi che `avvisi.js` scrive, e
  solo quelli (chiave, titolo, testo, collegamento, livello, azioni con etichetta e indirizzo), e «Fatto» e «Domani»
  rispondono `{"ok": true}` alla richiesta della campanella (gemelli: un avviso senza titolo, con un livello che non c'è,
  con un'azione senza indirizzo).
- **`prove_avvisi_browser.py`**: in più, aperto, il pannello mostra proprio gli avvisi di `/notifiche.json`, uno per
  uno (titolo, testo, collegamento, bottoni), prima i rossi e poi gli altri, nell'ordine del programma.
- **Più robuste**: `prove_domande_browser.py` prova ogni parte per conto suo (una parte che si ferma con un errore fa
  cadere la prova e le altre vanno avanti; un pezzo che manca la fa cadere dopo 10 secondi, non 30) ed esce con il
  codice 1 se una prova cade; la × del messaggio rosso in `prove_avvisi_browser.py` si cerca prima di premerla. Il primo
  giro dei mutanti fermava a metà le due raccolte (la riga finale non arrivava: il lanciatore le contava cadute, ma senza
  dire perché).

**I mutanti, prima e dopo** (ognuno su una copia, `/dev/shm/t3m/<nome>/`, con il suo gestionale di prova appena
avviato per le prove nel browser, porte 5641-5659; prima, sulla copia senza mutante: `prove_domande.py` 41/41,
`prove_domande_browser.py` 177/177, `prove_avvisi_browser.py` 54/54, `prove_18.py` 35/35, `prove_18_browser.py` 61/61,
`prove_112_browser.py` 81/81, `prove_tariffari_browser.py` 16/16, `prove_19_browser.py` 42/42,
`prove_sicurezza_browser.py` 10/10, `prove_accessi_browser.py` 50/50, `prove_accessi.py` 61/61, `prove_16_browser.py`
21/21). Presi tutti, 28 su 28:

| Mutante | Dopo |
|---|---|
| un modulo che perde `data-conferma` («Elimina» delle Cose da fare: la domanda saltata) | `prove_domande.py` 37/41 (la domanda sparita dall'elenco, il caso senza domanda, i controlli di `segreteria.py` non provati); `prove_domande_browser.py` 165/169 (la domanda non c'è) |
| il programma che non controlla `risposta=si` su un «Elimina» (il documento del paziente) | `prove_domande.py` 39/41 (senza il segno il documento sparisce; la domanda non è fermata dalla sua pagina) |
| il sì con `form.submit()` invece di `requestSubmit(bottone)` | `prove_domande_browser.py` 135/164 (Importa, Togli della lista d'attesa, Elimina del modulo, dell'appuntamento e delle anagrafiche: il bottone premuto non parte, «Elimina» diventa «Salva», il dato resta; il sì fermato cambia pagina) |
| un «ok» che non sparisce | `prove_avvisi_browser.py` 53/54 |
| un errore che sparisce dopo 6 secondi | `prove_avvisi_browser.py` 51/54; `prove_domande_browser.py` 175/177 (la checklist) |
| la campanella senza il numero rosso | `prove_avvisi_browser.py` 53/54 |
| un `confirm(` tornato in `serie.html` | `prove_domande.py` 40/41 (il grep) |
| una chiamata nuova a `senza_risposta()` senza il suo caso (per «riapri» delle Cose da fare) | `prove_domande.py` 40/41 («segreteria.py:659 controlla il segno, ma nessun caso lo prova») |
| il messaggio della checklist non rosso | `prove_domande.py` 40/41; `prove_domande_browser.py` 175/177 |
| gli avvisi del pannello senza il loro collegamento | `prove_avvisi_browser.py` 53/54 (il pannello non mostra `/notifiche.json`); `prove_16_browser.py` 20/21 |
| «Elimina» del documento che con il sì non cancella | `prove_domande.py` 40/41; `prove_domande_browser.py` 174/177 |
| «No, torna indietro» che vale sì | `prove_domande_browser.py` 19/46 (il giro si ferma presto) |
| il controllo delle domande spento (nessuna domanda) | `prove_domande_browser.py` 46/156 |
| il fuoco non sul no (senza `no.focus()` e senza `autofocus`) | `prove_domande_browser.py` 147/177 |
| il segno `risposta=si` che resta nel modulo | `prove_domande_browser.py` 176/177 |
| i tasti rapidi con la domanda aperta | `prove_domande_browser.py` 173/175 |
| la domanda anche nei moduli «solo guardare» | `prove_domande_browser.py` 176/177 |
| Turni senza `chiedi()` (sì senza chiedere) | `prove_domande_browser.py` 169/177 |
| il fuoco che non torna al bottone (va altrove) | `prove_domande_browser.py` 121/177 |
| Esc che vale sì | `prove_domande_browser.py` 33/93 |
| **di prima**: l'apostrofo che rompe la domanda di una persona (il difetto della 1.12.7: testo fra apici semplici, senza escape) | `prove_18.py` 33/35; `prove_18_browser.py` 60/61; `prove_domande.py` 38/41; `prove_domande_browser.py` 174/177 |
| **di prima**: la «×» della pianificazione senza domanda | `prove_112_browser.py` 77/81 |
| **di prima**: «Elimina il tariffario» senza domanda | `prove_tariffari_browser.py` 13/16 |
| **di prima**: il messaggio di Dove si fa senza «Annulla» | `prove_19_browser.py` si ferma (aspetta il bottone «Annulla»: niente riga finale, il lanciatore la conta caduta) |
| **di prima**: il messaggio dei Turni senza «Annulla» | `prove_18_browser.py` 60/61 |
| **di prima**: un «ok» del programma rosso | `prove_sicurezza_browser.py` 8/10 |
| **di prima**: la checklist rifiutata senza il motivo («solo guardare») | `prove_accessi_browser.py` 49/50 |
| **revisione** (mutante B dei revisori): Ctrl+Invio spento in ogni finestra aperta (`if (finestraAperta) { return; }`) | prima tutte le prove verdi; dalla revisione `prove_18_browser.py` 65/66 (lo schema non si applica con Ctrl+Invio) |
| **revisione** (mutante C dei revisori): l'Esc del pannello senza la guardia della domanda aperta | prima tutte le prove verdi; dalla revisione `prove_avvisi_browser.py` 79/80 (la domanda resta aperta dopo Esc) |
| **di prima**: `/notifiche.json` non filtrata per area dagli altri PC | `prove_accessi.py` 59/61 |

Trovato con i mutanti e corretto nelle prove: al primo giro l'apostrofo nella domanda della persona non lo vedeva
`prove_domande_browser.py` (177/177): il testo letto dal modello era tutto Jinja, `{{ (…)|safe }}`, e diventava «.+».
Ora un testo tutto Jinja in una forma che la prova non sa leggere fa cadere l'elenco («illeggibile»), e per le domande
con i nomi scelti dalla prova (persona, tariffario, tipo di turno, utente, la «×» di Galasso) la prova vuole il testo
intero.

Le verifiche, il 29/11/2026, dalle due cartelle: tutte le prove senza browser verdi (38 raccolte, in 718 e 752 s;
`prove_domande.py` 41 prove); nel browser tutte le raccolte, su un gestionale di prova appena avviato per cartella (porte
5641 e 5642): 17 nella normale (1965 controlli; `prove_domande_browser.py` 177, `prove_avvisi_browser.py` 54) e 19
nell'animata (2035; lanciate una per una, nell'ordine del lanciatore, con un TMPDIR corto: con il lanciatore il socket di
Chromium sotto la cartella del giro passa i 107 caratteri e tutte si fermano subito), tutte verdi; `confronta_rami.py`
dalle due cartelle: 610 pagine, nessuna diversa (203 solo per i cambiamenti approvati, 50 regole di cui 32 solo per la
cornice: nessuna regola nuova, il passo non cambia il programma), la cornice senza differenze (457 parti approvate), 49
fogli e pagine che si stampano in PDF, nessuno diverso (1 approvato, la guida da stampare); `allinea_animata.py`: 269
file comuni, tutti uguali; `grep -rn 'confirm(\|alert(' templates static/*.js`: niente, nelle due cartelle. I mutanti
sono nella tabella qui sopra, 28 su 28 presi. Le prove sono girate solo su Linux.

### La revisione della tappa 3 (29/11/2026)

Tre revisori (equivalenza con il programma di prima, uso da segreteria, rispetto del piano) hanno trovato 18 problemi.
Ognuno è stato riprodotto su una copia (`/dev/shm/t3r`, gestionale di prova sulla porta 5691) prima di correggerlo; ogni
correzione ha la sua prova, con il gemello, e il suo mutante, fatto su una copia (`/dev/shm/t3m/<nome>/`, porte
5693-5694), mai sui file del ramo. `/notifiche.json` e il codice del server delle notifiche non cambiano (il lavoro dei
moduli, M1, li può spostare di file).

| # | Problema | Cosa è cambiato | La prova (e il mutante preso) |
|---|---|---|---|
| 1 | Ctrl+Invio nello schema dei Turni non provato (mutante B: l'eccezione tolta, tutte le prove verdi) | niente nel programma | `prove_18_browser.py`: lo schema si applica con Ctrl+Invio dalla sequenza (una richiesta a `/personale/turni/schema`, «Schema applicato…»); mutante B: 65/66 |
| 2 | Esc con il pannello aperto da solo e una domanda aperta non provato (mutante C) | niente nel programma | `prove_avvisi_browser.py`: in Cose da fare, con il pannello aperto da solo, «Elimina» con la tastiera, Invio, Esc: la domanda si chiude, niente parte, il fuoco torna su «Elimina»; mutante C: 79/80 |
| 3 | il fuoco sul no cambia «Invio, Invio» rispetto alla finestrella del browser | niente nel programma: scritto fra le scelte da far vedere a Giovanni | (la prova del fuoco sul no c'era già, con il suo mutante) |
| 4 | in Dove si fa l'«Annulla» dopo «Segna» restava 9 secondi, ora 6 | gli «ok» con un bottone restano almeno 9 secondi | `prove_avvisi_browser.py`, con l'orologio della pagina: 6 secondi un «ok» corto, 9 uno con «Annulla»; mutante «durata fissa»: 78/80 |
| 5 | grave: i messaggi rossi coprivano i campi da correggere, e il campo con il fuoco | gli errori del programma arrivati insieme in un messaggio solo, una riga ciascuno; `scroll-padding-bottom` della pagina uguale allo spazio dei messaggi | `prove_tendine_browser.py` a 1366, 1024 e 683: tre errori dopo «Salva appuntamento» in un messaggio solo, nessun campo con il fuoco sotto i messaggi con il tasto Tab (gemello senza scroll-padding: due campi sotto i messaggi); mutanti: senza scroll-padding `prove_tendine_browser.py` 670/673 (a ogni larghezza `email_paziente` e un campo in più sotto i messaggi), errori non insieme 670/673 (tre messaggi rossi) |
| 6 | Turni: un codice sbagliato lasciava messaggi rossi sopra la griglia, sopra la cella scritta | il riquadro che scorre finisce sopra i messaggi (`max-height` meno `--v-spazio-messaggi`); il codice sbagliato con `{posto: 'codice'}`, uno solo alla volta | `prove_18_browser.py` a 1366×657: due tasti sbagliati, un messaggio solo; il fondo del riquadro sopra i messaggi; giù con le frecce la cella con il fuoco mai coperta (gemelli: il riquadro di prima, e senza scroll-padding; con più messaggi il riquadro non scende sotto i suoi 260 px, e lì la cella con il fuoco la tiene sopra lo scroll-padding della pagina); mutanti: riquadro di prima `prove_18_browser.py` 65/66, senza `posto` `prove_18_browser.py` 64/66 e `prove_avvisi_browser.py` 78/80 |
| 7 | l'invito della guida copriva l'inizio dei messaggi | l'invito sale sopra i messaggi (`bottom: max(16px, --v-spazio-messaggi)`) | `prove_tendine_browser.py` a 1366, 1024 e 683, con l'invito aperto: messaggi e invito scoperti (gemello: l'invito al suo posto di prima li copre); mutante: `prove_tendine_browser.py` 670/673 (a ogni larghezza il messaggio sotto l'invito) |
| 8 | «Fatto» e «Domani» con la tastiera: il fuoco finiva sul body | `aria-disabled` invece di `disabled`, un secondo clic non conta | `prove_avvisi_browser.py`: Invio su «Fatto» e su «Domani», il fuoco all'avviso dopo nel pannello aperto, Tab resta lì, Esc rimette il fuoco sulla campanella (gemello: la ×); mutante `disabled`: 76/80 (il fuoco sul body) |
| 9 | il clic sulla campanella non chiudeva il pannello aperto da solo; niente ×, niente title | il clic chiude sempre; la × «Chiudi gli avvisi» accanto al titolo; il title uguale al nome | `prove_avvisi_browser.py`; mutanti: il clic di prima 78/80, senza title 79/80, senza la × 78/80 |
| 10 | aperto da solo, il pannello mostrava tutto l'elenco e copriva i comandi | aperto da solo, solo i nuovi, al più 4, prima i rossi, più «Tutti gli avvisi (N)» | `prove_avvisi_browser.py`: i 4 nuovi e la riga, gli altri alle pagine dopo, «Tutti gli avvisi» apre l'elenco con il fuoco nel pannello; mutante «tutti»: 75/80 |
| 11 | un avviso nuovo arrivato dopo l'apertura da sola passava inosservato | un avviso mai visto apre il pannello subito; le 2 ore valgono per quelli già visti | `prove_avvisi_browser.py`, con l'orologio: l'avviso rosso arrivato dopo apre il pannello con lui solo (gemello: con gli avvisi visti no); mutante «2 ore per tutti»: 76/80 |
| 12 | gli «ok» lunghi sparivano prima di finire di leggerli | 1 secondo in più ogni 15 caratteri oltre gli 80 | `prove_avvisi_browser.py`: i 188 caratteri del codice fiscale calcolato restano 14 secondi; mutante «durata fissa» (lo stesso del 4) |
| 13 | (piano) l'invito della guida sopra i messaggi | lo stesso del 7 | come il 7 |
| 14 | (piano) il fuoco sul body dopo «Fatto» e «Domani», e il commento di `togli()` che prometteva l'avviso dopo | lo stesso dell'8: `togli()` trova il fuoco ancora sul bottone | come l'8 |
| 15 | con più di 4 messaggi sullo schermo usciva il più vecchio, anche se rosso, contro la decisione | escono prima gli «ok» (mai quello appena arrivato), mai gli errori e gli avvisi gialli; i doppioni prendono il posto di quello di prima | `prove_avvisi_browser.py`: 5 errori restano tutti, l'«ok» esce, lo stesso errore non si aggiunge, un «ok» nuovo si vede lo stesso; mutanti: il più vecchio esce 76/80, doppioni 78/80 |
| 16 | la richiesta ogni 5 minuti non era provata | niente nel programma | `prove_avvisi_browser.py`, con l'orologio: prima dei 5 minuti il numero non cambia, dopo cresce ed è rosso; mutante senza `setInterval`: 77/80 |
| 17 | la tabella delle domande citava righe vecchie di `turni.js` e `gestionale.js` | i punti per nome | (documenti) |
| 18 | contro `d3fc35f` `confronta_rami.py` usciva con 1 (`role=region`, `aria-label=Notifiche` tolti) | la regola della tappa 1 tolta, una «sostituisci» con il perché; scritto contro quale principale | `confronta_rami.py` contro tutti e due i principali: contro `d3fc35f` 603 pagine, 0 diverse, cornice 0 differenze (uscita 0); mutante, le regole di prima: cornice 2 differenze (`aria-label=Notifiche`, `role=region` solo nel principale), uscita 1 |

Rifatti dopo le correzioni gli script dei revisori sul gestionale di prova della copia isolata: con tre errori dopo
«Salva appuntamento» un messaggio solo alto 80 px (prima tre, 186 px) e nessun campo con il fuoco sotto (prima 7); cinque
errori di fila tutti sullo schermo (prima il primo spariva); l'invito della guida sopra i messaggi (a 1366 passa da
[264,582,684,641], sopra l'inizio del messaggio, a [264,512,684,571], senza toccarlo); l'«Annulla» di Dove si fa ancora lì a 6,5
secondi; «Fatto» e «Domani» con Invio che lasciano il fuoco sull'avviso dopo, ed Esc che lo rimette sulla campanella;
«Invio, Invio» su «Elimina» che non cancella niente (la scelta del fuoco sul no, fra quelle da far vedere a Giovanni). Lo
script di un revisore per «Fatto» con la tastiera, rifatto così com'è, ora prende un «Fatto» della pagina: la sua prima
pressione di Invio sulla campanella chiude il pannello aperto da solo (correzione 9); con un Invio in più per riaprirlo,
il fuoco va all'avviso dopo.

Le verifiche, il 29/11/2026, dalle due cartelle: tutte le prove senza browser verdi (38 raccolte, in 662 e 686 s); nel
browser tutte le raccolte, una per una con un TMPDIR corto, su un gestionale di prova appena avviato per cartella (porte
5695 e 5696): 17 nella normale (2016 controlli: `prove_tendine_browser.py` 673, `prove_cornice_browser.py` 653,
`prove_avvisi_browser.py` 80, `prove_18_browser.py` 66, `prove_domande_browser.py` 177) e 19 nell'animata (2086), tutte
verdi; `strumenti/equivalenza_selettori.py` su un gestionale di prova appena avviato: 218 confronti, 218 uguali;
`confronta_rami.py` dalle due cartelle contro la 1.12.7: 610 pagine, nessuna diversa (203 solo per i cambiamenti
approvati, 50 regole di cui 33 solo per la cornice), la cornice senza differenze (457 parti approvate), 49 fogli e pagine
in PDF, nessuno diverso (1 approvato, la guida da stampare); dalla normale contro `d3fc35f`: 603 pagine, nessuna diversa,
cornice senza differenze, 48 fogli in PDF, nessuno diverso; `allinea_animata.py`: 269 file comuni, tutti uguali;
`grep -rn 'confirm(\|alert(' templates static/*.js`: niente, nelle due cartelle. Le prove sono girate solo su Linux.

Le prove che aiutano: `aiuti_browser.ferma_la_campanella` ora sta davanti alla richiesta degli avvisi (segna come visti
quelli che arrivano, prima che `avvisi.js` li legga: un avviso mai visto riaprirebbe il pannello) e
`campanella_libera(pg)` (e `campanella_libera(pg, False)`) prende il posto di «togliere `campanella-da-sola`» in
`prove_tendine_browser.py` e `prove_112_browser.py`; `apri_la_campanella` sa che il clic chiude anche il pannello
aperto da solo. Nel gemello del pannello lungo di `prove_tendine_browser.py` c'è anche lo scroll-padding tolto (con lui la
pagina scorre perché ogni avviso resti sopra i messaggi).

Nell'animata: `prove_animazioni.py` sa che il primo clic sulla campanella chiude il pannello aperto da solo e il
secondo lo apre con il clic (prima il primo clic lo faceva diventare «aperto con il clic»): aperto con il clic, niente
barra del tempo. Le animazioni del pannello (`animazioni.css`, `animazioni.js`) non cambiano: aperto da solo gli
avvisi nascosti (`hidden`) non si vedono, e la barra del tempo resta sul bordo in fondo al pannello.

### La verifica finale della tappa 3 (29/11/2026)

Una verifica da capo, senza fidarsi dei resoconti di prima: tutte le prove nelle due cartelle; nel browser tutte le
raccolte, su un gestionale di prova appena avviato per cartella (porte 5591 e 5592, con un TMPDIR corto); `confronta_rami.py`
dalle due cartelle; `prove_domande_browser.py` due volte di fila sullo stesso gestionale di prova; il grep di `confirm(` e
`alert(`; tre mutanti nuovi, ognuno su una copia (`/dev/shm/t3vm/`), mai sui file del ramo.

**Una prova caduta, e la sua causa nel programma.** Al primo giro `prove_18_browser.py` nell'animata ha dato 65/66
(«orario a metà: la scelta lo dice e resta aperta»), con le altre prove che giravano insieme. Rifatta su una copia, con
sei processi che tengono occupati i processori e un registro di quello che succede nella pagina, è caduta di nuovo (1
volta su 13): il clic su «Metti l'orario» comincia sul bottone, il bottone prende il fuoco, la scelta scorre dentro di sé
di 50 px per mostrarlo e, siccome scorre, `turni.js` la rimette a posto: da [1006, 11] a [685, 16], cioè 321 px più a
sinistra. Il clic finisce sulla pagina e la scelta non dice niente. Il difetto è di prima (dalla 1.8: c'è uguale in
`d3fc35f`): la scelta si rimetteva a posto solo quando qualcosa scorreva o la finestra cambiava, non quando cambiava
altezza. A 1366x657, come in clinica, con «Altro» aperto la scelta è alta 633 px (il massimo) e scorre dentro di sé;
aperta sopra o accanto a una cella in basso, il suo fondo con «Metti l'orario» restava sotto il bordo della finestra
(da 42 a 110 px, secondo la cella) finché non si scorreva dentro di lei, e allora saltava, anche di lato.

- **La correzione** (`static/turni.js`, una riga con il suo commento): la scelta si rimette a posto anche quando cambia
  altezza («Altro» aperto, un errore), con un `ResizeObserver`. Con «Altro» aperto sta subito tutta nella finestra (a
  1366x657 in [685, 16], alta 633 px) e, scorrendo dentro di sé, non si sposta più: è già al suo posto.
- **La prova** (`prove_18_browser.py`, 3 controlli in più: 69): a 1366x657, «Altro» aperto su una cella in fondo al
  riquadro: la scelta scorre dentro di sé e sta tutta nella finestra; scorsa fino in fondo resta ferma, e «Metti
  l'orario» con l'orario a metà si preme e lo dice; gemello: la griglia che scorre di lato sposta ancora la scelta con la
  sua cella. Non salva niente. Mutante (il programma senza la riga nuova): 67/69 (con «Altro» aperto il fondo della
  scelta a 699 px, sotto i 657 della finestra; scorrendo dentro di sé passa da [755, 66] a [793, 16]). Con la
  correzione, con sei processi che tengono occupati i processori e un mese diverso per giro: 14 giri su 14 nella normale
  e 12 su 12 nell'animata.
- **Un inciampo delle ripetizioni, non del programma**: `prove_18_browser.py` sceglie un mese a caso, fra 3 e 30 mesi
  avanti, e alla fine non lo svuota. Lanciata più volte sullo stesso gestionale di prova, due giri nello stesso mese
  trovano i turni del giro di prima e cadono in 6 controlli (sulla versione di prima come su questa). Il lanciatore la fa
  girare una volta sola, su un gestionale appena avviato: lì non succede. Per i giri ripetuti: `PROVE_MESE=2035-01`, un
  mese diverso a ogni giro.

**Tre mutanti nuovi, presi tutti**: «Annulla» del messaggio in coda (`invii.html`) senza `data-conferma`:
`prove_domande.py` 38/41 (la domanda sparita dall'elenco, il suo caso senza domanda, il controllo di `invii.py` non
provato); Ripristina che non guarda più `risposta=si` (`viste.py`, `if False and senza_risposta()`): `prove_domande.py`
39/41 (senza il segno la copia si rimette davvero); il sì della domanda senza il suo verbo (`domande.js`, senza
`data-conferma-si`: il sì dice il testo del bottone o «Sì»): `prove_domande_browser.py` 168/177 («Togli», «Annulla il
pagamento», «Annulla il messaggio», «Disdici», «Sposta»…).

Le verifiche, il 29/11/2026, dopo la correzione e dalle due cartelle: tutte le prove senza browser verdi (38 raccolte:
1503 prove e 2550 casi generati, in 811 e 806 s); nel browser tutte le raccolte con il lanciatore (con la cartella dei
file temporanei corta), su un gestionale di prova appena avviato per cartella (porte 5591 e 5592): 17 nella normale
(2019 controlli: `prove_tendine_browser.py` 673, `prove_cornice_browser.py` 653, `prove_domande_browser.py` 177,
`prove_avvisi_browser.py` 80, `prove_18_browser.py` 69) e 19 nell'animata (2089), tutte verdi; `prove_domande_browser.py`
ancora due volte di fila sullo stesso gestionale di prova, in tutte e due le cartelle: 177/177 ogni volta (nessuna
instabilità); `strumenti/equivalenza_selettori.py` su un gestionale di prova appena avviato: 218 confronti, 218 uguali (su
uno già usato dalle raccolte 214: «Aggiornamento disponibile» non c'è più, lo toglie `prove_16_browser.py`);
`confronta_rami.py` dalle due cartelle contro la 1.12.7: 610 pagine, nessuna diversa (203 solo per i cambiamenti
approvati, 50 regole di cui 33 solo per la cornice), la cornice senza differenze (457 parti approvate), 49 fogli e pagine
in PDF, nessuno diverso (1 approvato, la guida da stampare), uscita 0; dalle due cartelle contro `d3fc35f`: 603 pagine,
nessuna diversa (4 solo per i cambiamenti approvati), cornice senza differenze (453 parti approvate), 48 fogli in PDF,
nessuno diverso, uscita 0; `allinea_animata.py`: 269 file comuni, tutti uguali; `grep -rn 'confirm(\|alert('
templates static/*.js`: niente, nelle due cartelle. Le prove sono girate solo su Linux.

### Unione della tappa 3 con il report e la M1 (29/11/2026)

Il ramo `tappa3` (`b54f202`: campanella, messaggi in basso, domande nella pagina) unito al ramo di lavoro
`ccr-interfaccia` (`dbc399f`), che dalla stessa base `d3fc35f` aveva il report «Pianificazione mensile sale operatorie»,
la M1 (le fondamenta dei moduli) e le prove per il pdftotext di xpdf. L'unione è nella copia isolata `unione-t3`, con un
commit di unione (`git merge --no-ff tappa3`) e un commit di correzione sopra; niente è stato mandato su GitHub. Niente
di un ramo è sparito: ogni riga che uno dei due aveva aggiunto dalla base c'è ancora, file per file (lo ha controllato
uno script, contando anche le righe ripetute), tranne 12 righe dei conflitti riscritte apposta (gli elenchi degli
import e delle raccolte con i nomi di tutti e due, e la correzione della data fatta due volte) e quelle cambiate apposta
per i punti di contatto e per i numeri delle prove, tutte scritte qui sotto (`moduli.py`, `confini.txt`, `CLAUDE.md`,
l'elenco delle prove di questo LEGGIMI).

I conflitti erano 9 file per cartella. Li ho sistemati nella normale e portati nell'animata con
`allinea_animata.py --copia`; i due LEGGIMI a mano:

- `ambulatori.py`, `invii.py`, `pazienti.py`, `viste.py`: solo righe di import. Restano tutte e due: `agganci`, `comune`
  e `nuovo_foglio` della M1, `senza_risposta` della tappa 3.
- `prove_menu.py`: i due rami avevano corretto lo stesso difetto della data del Mese, nello stesso modo. Resta la
  funzione `giorno_della_pagina` della M1; il commento della tappa 3 rimanda a lei.
- `prove_tendine_browser.py`: la tendina «Stampa e scarica» della Sala a 1280 e 1024 (dal report) e i riquadri nuovi
  della tappa 3, uno dopo l'altro; in testa le due spiegazioni; gli import di tutte e due.
- `strumenti/tutte_le_prove.py`: tutte le raccolte nuove. Senza browser `prove_confini.py`, `prove_agganci.py` e
  `prove_domande.py`; nel browser `prove_domande_browser.py` e `prove_report_sale_browser.py`, prima di
  `prove_16_browser.py`, che resta l'ultima. Sono 42 raccolte senza browser e 20 nel browser (nella normale 18: le due
  delle animazioni sono solo dell'animata).
- `strumenti/cambiamenti_approvati.txt`: le approvazioni dei due rami, una dopo l'altra, ognuna con il suo perché: 7
  regole del report (più la riga della guida da stampare, che il report aveva cambiato) e 8 della tappa 3 (una prende il
  posto della regola della tappa 1 sulla zona delle notifiche, che la tappa 3 aveva tolto).
- `LEGGIMI.md`: le prove del report con il numero nuovo di `prove_16.py` (49, dalla tappa 3); le parti della M1 e del
  report prima di quelle della tappa 3.

Riletti, uniti da soli: `CLAUDE.md`, `accessi.py`, `app.py`, `comune.py`, `segreteria.py`, `static/gestionale.js`,
`prove_accessi.py`, `strumenti/prove_installato.py`. I due rami toccano parti diverse: per esempio in `segreteria.py` la
M1 toglie gli import di `backup` e `sala`, che la tappa 3 non usa; in `gestionale.js` la M1 tiene le tendine fuori dal
menu e la tappa 3 toglie le notifiche a scomparsa e l'`alert` della checklist.

I punti di contatto:

- **I moduli.** `moduli.py` aveva `_notifiche.html`, che la tappa 3 ha chiamato `_tasti.html`, e non conosceva
  `_campanella.html` e `_domanda.html`: `prove_confini.py` cadeva («modello … di nessun modulo»). Ora i tre sono nel
  nucleo, con la cornice. `static/avvisi.js` e `static/domande.js` sono del nucleo come ogni file di `static/` che
  nessun modulo nomina. Nessun legame nuovo fra moduli:
  - i due script non scrivono indirizzi (`/notifiche.json` lo prendono da `data-indirizzo`, le azioni dagli avvisi);
  - `senza_risposta` sta in `comune.py`, nel nucleo, che ogni modulo può usare;
  - la campanella apre la pagina `segreteria.notifiche`, che è trasversale (del nucleo), come faceva `_notifiche.html`.

  `confini.txt` resta di 118 righe. Cambia solo la nota sul JavaScript che la prova non vede: la dashboard ora sta anche
  in `avvisi.js`. `prove_confini.py`: 24 prove su 24, senza togliere controlli.
- **Il «sì» (`risposta=si`).** Le prove della M1 e del report (`prove_confini.py`, `prove_agganci.py`,
  `prove_report_sale.py`, `prove_report_sale_browser.py`, `prove_cerca_dati_veri.py`) non cancellano e non cambiano
  niente attraverso il programma: fanno solo richieste GET, o scrivono i dati direttamente nel database di prova. Per
  questo non devono mandare `risposta=si`. Il report scarica soltanto, e nessuna sua pagina fa domande.
- **Le pagine del report con la cornice della tappa 3.** `prove_report_sale_browser.py` ha 15 controlli nuovi, a
  1366x657:
  - Esportazioni, Sala e Posti letto hanno la campanella, la finestra delle domande chiusa e la zona dei messaggi;
  - i comandi del report non fanno domande (gemello: nelle Cose da fare le domande ci sono, e il controllo le vede);
  - con un messaggio rosso in basso restano scoperti i tre pulsanti e la nota in fondo alle Esportazioni (con la pagina
    scorsa fino in fondo) e le voci di «Stampa e scarica» (gemello: il messaggio messo sopra il primo si vede);
  - con il pannello degli avvisi aperto, un clic fuori lo chiude e la tendina si apre.

  Quattro mutanti, ognuno su una copia in `/dev/shm` con il suo gestionale di prova, presi tutti:
  - senza lo spazio dei messaggi in fondo alla pagina (`veste.css`), la nota resta sotto il messaggio;
  - senza la finestra delle domande (`base.html`), le tre pagine cadono;
  - con un `data-conferma` sulla prima voce di «Stampa e scarica», Sala e Posti letto cadono;
  - senza il clic fuori (`avvisi.js`), il pannello resta aperto.
- **Le notifiche nella campanella.** Le parti registrate in `agganci.py` arrivano a `/notifiche.json` come prima
  (`prove_agganci.py`, 12 prove: uguali a quelle di `d3fc35f`). La campanella le legge da lì (`prove_avvisi_browser.py`,
  80 controlli; `prove_domande.py` controlla i campi che `avvisi.js` scrive). Dagli altri PC `accessi.py` le filtra con le
  aree di `agganci.chiavi_notifiche()` (`prove_accessi.py`, 61 prove: ogni notifica con la sua area, nessuna senza area).
- **I cambiamenti approvati.** `cambiamenti_approvati.txt` è l'unione dei due rami. Il confronto con la 1.12.7 e con
  `d3fc35f` qui sotto non trova pagine diverse oltre a quelle approvate.

Le prove, il 29/11/2026, dalle due cartelle (solo su Linux):

- senza browser: 42 raccolte, tutte verdi in tutte e due le cartelle (1565 prove e 2550 casi generati; 895 e 896 s, le
  due cartelle insieme). `prove_confini.py` 24, `prove_agganci.py` 12, `prove_domande.py` 41, `prove_report_sale.py`
  31, `prove_cerca_dati_veri.py` 10, `prove_16.py` 49;
- nel browser, su un gestionale di prova appena avviato per cartella (porte 5701 e 5702): 18 raccolte nella normale
  (2063 controlli) e 20 nell'animata (2133), tutte verdi. `prove_tendine_browser.py` 683 (673 della tappa 3 più i 10
  della tendina della Sala), `prove_cornice_browser.py` 653, `prove_avvisi_browser.py` 80, `prove_domande_browser.py`
  177, `prove_report_sale_browser.py` 34, `prove_accessi_browser.py` 50. Il lanciatore nella normale con
  `TMPDIR=/dev/shm`, nell'animata con `/tmp`: con una cartella più lunga il socket di Chromium passa i 107 caratteri e
  tutte le raccolte si fermano subito (successo al primo giro, rifatto da capo su gestionali di prova nuovi);
- `strumenti/confronta_rami.py` dalle due cartelle contro la 1.12.7: 610 pagine, nessuna diversa (217 diverse solo per i
  cambiamenti approvati, 57 regole di cui 33 solo per la cornice), la cornice senza differenze (457 parti approvate), 49
  fogli e pagine che si stampano in PDF, nessuno diverso (1 approvato: la guida da stampare); uscita 0;
- dalle due cartelle contro `d3fc35f` (`--principale d3fc35f`): 603 pagine, nessuna diversa (30 solo per i cambiamenti
  approvati), la cornice senza differenze (453 parti approvate). Dei 48 fogli in PDF ne è diverso uno solo, la guida da
  stampare: ha 63 pagine invece di 62 per il passo nuovo della guida delle esportazioni, che è del report. Fino alla
  pagina 29 cambia solo il piede («Pagina N di 63»); dalla 30 il contenuto scorre di una pagina. La regola «foglio» di
  quella guida è scritta contro la 1.12.7 (3 pagine in più) e lo strumento ne tiene una sola per foglio: per questo contro
  `d3fc35f` esce con 1. Contro il ramo del report (qui sotto) la guida è uguale;
- dalle due cartelle contro `ccr-interfaccia` (`--principale dbc399f`, il ramo di lavoro prima dell'unione): 609 pagine,
  nessuna diversa (4 solo per i cambiamenti approvati della tappa 3), la cornice senza differenze (453 parti approvate),
  48 fogli in PDF, nessuno diverso; uscita 0;
- `strumenti/equivalenza_selettori.py` su un gestionale di prova appena avviato per cartella (porte 5703 e 5704): 218
  confronti, 218 uguali;
- `strumenti/allinea_animata.py`: 286 file comuni, tutti uguali;
- `grep -rn 'confirm(\|alert(' templates static/*.js`: niente, nelle due cartelle.

Non fatti, perché non è una versione nuova: eseguibile, Setup e Wine. `cerca_dati_veri.py` non serve: qui non ci sono
file veri della clinica.

Da sapere (non sono difetti dell'unione, il programma non cambia):

- il pannello degli avvisi aperto copre la parte in alto a destra della pagina, e a volte anche «Stampa e scarica»
  (a 1366 nella Sala; a 1024 e 683 nei Posti letto). Si chiude con un clic fuori, con Esc o da solo dopo 15 secondi:
  è il disegno della tappa 3 (dalla revisione dell'unione, qui sotto, non si apre più da solo sopra la tendina aperta);
- un messaggio che arriva da uno script (per esempio la checklist della Sala non salvata) quando la pagina è già scorsa
  fino in fondo copre l'ultima riga finché non si scorre ancora un poco: lo spazio in fondo cresce, ma la pagina non si
  sposta da sola. Le prove guardano prima il messaggio e poi la pagina scorsa, come quelle della tappa 3. È da decidere
  in una delle tappe dopo;
- un commento di `templates/_menu.html` nomina ancora `_notifiche.html`, che ora si chiama `_tasti.html` (rimasto dalla
  tappa 3; è solo un commento);
- dopo `dbc399f` il ramo `ccr-interfaccia` ha avuto tre commit nuovi (`c9f3088`, `cff5523`, `1fea22d`: le prove per il
  pdftotext di Windows in `prove_report_sale.py`, `prove_pdf.py`, `prove_cerca_dati_veri.py` e
  `strumenti/cerca_dati_veri.py`, con i loro documenti). Non sono in questa unione, che parte da `dbc399f`: vanno uniti
  dopo (`git merge-tree` dice conflitti solo nei due LEGGIMI). Uniti nella verifica finale: vedi *L'unione con le
  prove per Windows*, qui sotto.

### La revisione dell'unione con la tappa 3 (29/11/2026)

Tre revisori hanno guardato l'unione qui sopra con la stessa lente (il report delle sale con la cornice della tappa 3) e
hanno segnalato sei problemi. Li ho riprodotti uno per uno, prima di correggerli, su una copia in `/dev/shm` con un
gestionale di prova per cartella (porte 5770-5773), con gli script dei revisori: tutti e sei veri. Tre sono del
programma (l'1 viene dalla tappa 3, il 5 c'era già nella base comune `d3fc35f`, il 6 c'è nell'animata dalla 1.7), uno è
un difetto di una prova (il 2), gli altri due sono cose che nessuna prova guardava (il 3 e il 4). Ogni correzione ha la sua prova, con il gemello, e il suo
mutante, fatto su una copia (`/dev/shm/u3m-<nome>/`, porte 5774-5776), mai sui file del ramo. Le pagine che il programma
scrive non cambiano: cambiano solo `static/avvisi.js`, `static/gestionale.js` e, nell'animata, `static/animazioni.css`.

| # | Problema | Cosa è cambiato | La prova (e il mutante preso) |
|---|---|---|---|
| 1 | medio: il pannello degli avvisi si apriva da solo (0,8 secondi dopo la prima pagina di una scheda, o con un avviso nuovo, ogni 5 minuti) anche sopra «Stampa e scarica» già aperta, e il clic sulla voce finiva sull'avviso. Nella Sala a 1366×657 «Pianificazione delle sale in PDF» portava a `/invii#registro` senza scaricare niente; a 683, vicino al bordo sinistro di «Modello vuoto in Excel», premeva «Domani» su una cosa da fare (`POST /cose-da-fare/2/rimanda`: rimandata senza volerlo, la campanella da 10 a 9); nei Posti letto lo stesso a 1024 | `avvisi.js`: il pannello non si apre da solo mentre si vede una tendina dei comandi della pagina (aperta con il clic, passandoci sopra o con il fuoco) o i suggerimenti di un campo (`inUso`, `IN_USO`): aspetta, riguarda ogni mezzo secondo e si apre appena si chiudono, con gli stessi avvisi nuovi. Aperto da solo, se poi se ne apre una (per esempio con il tasto Tab: a queste larghezze il bottone sta sotto il pannello) si richiude, e gli avvisi restano visti. La tendina Aiuto del menu e i risultati della ricerca rapida stanno sopra il pannello e non contano | `prove_report_sale_browser.py`, nella Sala e nei Posti letto a 1366×657 e nella Sala a 683 (il punto vicino al bordo sinistro di «Modello vuoto in Excel»): con la tendina aperta subito il pannello non le si apre sopra, nemmeno per un attimo (la prova registra ogni volta che il pannello si mostra, e se in quel momento si vedeva una tendina), e nel punto della voce c'è la voce, il clic scarica il file, la pagina resta e nessuna richiesta POST, e chiusa la tendina il pannello si apre da solo; gemello: senza la tendina, nello stesso tempo, il pannello si apre, copre proprio quel punto e l'apertura è registrata. Al contrario: aperto da solo, con il fuoco su «Stampa e scarica» si richiude e le tre voci sono scoperte; gemello: il pannello rimesso le copre. Sul programma di prima 10 di questi controlli cadono (a 683 la prova vede la richiesta `POST /cose-da-fare/1/rimanda`). Mutanti: senza l'attesa 55/61 (il pannello si apre sopra la tendina per un attimo, la chiusura lo richiude, e chiusa la tendina non torna più), senza la chiusura 58/61 |
| 2 | medio: in `prove_tendine_browser.py` la prova dei Posti letto apriva `/sala/posti-letto?dal=…`, che è la Sala di oggi: a 1280 e 1024 la tendina dei Posti letto non era mai provata. Con la tendina dei Posti letto spenta sotto i 1300 px (mutante del revisore in `posti_letto.html`) la raccolta faceva 683 su 683 | `/posti-letto`, e ogni pagina controllata dal titolo in cima («Sala operatoria · …», «Posti letto · …»); gemello: con l'indirizzo di prima la pagina è la Sala, e il controllo lo vede. Lo stesso indirizzo sbagliato era in `prove_accessi_browser.py` (`PAGINE_BARRA`, la barra in alto dagli altri PC): ora `/posti-letto` (la barra è la stessa, «Clinica Posillipo › Sala», ma la pagina provata è quella giusta) | mutante del revisore: `prove_tendine_browser.py` 715/719 (a 1280 e a 1024, nei Posti letto, la tendina non si apre né con il clic né passandoci sopra) |
| 3 | piccolo: nessuna prova apriva «Stampa e scarica» del report con la tastiera, né guardava dove va il fuoco con Esc: con il bottone diventato `<span role="button">` (non si raggiunge con il tasto Tab), o senza la freccia giù e senza il fuoco rimesso da Esc, `prove_report_sale_browser.py` e `prove_tendine_browser.py` restavano verdi | niente nel programma (tranne il 5) | `prove_report_sale_browser.py`, nella Sala e nei Posti letto a 1366: con il tasto Tab dal primo comando della pagina (‹) si arriva al bottone (gemello: tolto dal giro del Tab, non ci si arriva); Invio apre (aria-expanded) e il fuoco resta lì; la freccia giù va sulla prima voce, Tab sulla seconda; Esc chiude e rimette il fuoco sul bottone; di nuovo la freccia giù riapre (il 5); Tab e Invio sulla voce del PDF lo scaricano e la tendina si chiude. Mutanti: il bottone diventato `<span role="button">` 45/61, senza la freccia giù 55/61, Esc senza il fuoco sul bottone 55/61 |
| 4 | piccolo: dagli altri PC chi ha la Sala ma non «Statistiche e report» non vede le tre voci in «Stampa e scarica» (giusto), ma nessuna prova lo guardava nella pagina: con `{% if true %}` al posto di `{% if puo('statistiche') %}` restavano verdi `prove_accessi.py` (61), `prove_report_sale.py` (31) e `prove_accessi_browser.py` (50) | niente nel programma | `prove_accessi.py`, `z_ut_pianificazione_nella_sala`: Sala e Posti letto dalla rete per chi ha la Sala senza «Statistiche e report» (niente gruppo, niente voci, i tre file 403), con tutte e due (il gruppo con le tre voci, i file 200), con solo «Statistiche e report» (la Sala 403, i file 200); gemello: sul PC il gruppo e le voci ci sono, con gli stessi indirizzi. Mutante `{% if true %}`: la prova cade |
| 5 | piccolo, c'era già in `d3fc35f`, in tutte le tendine dei comandi: con la tastiera, Invio, freccia giù, Esc (giusto), poi di nuovo la freccia giù: la tendina non si apriva (restava la classe «chiuso» di Esc, che vince su «aperto») e il fuoco restava sul bottone; l'Invio dopo la chiudeva e il fuoco finiva sul body | `gestionale.js`: la freccia giù sul bottone chiude le altre tendine, toglie «chiuso», mette «aperto», la tiene dentro lo schermo e fuori dal menu (`dentro`) e mette aria-expanded a true (prima restava false anche aperta) | `prove_report_sale_browser.py`, «dopo Esc, di nuovo la freccia giù riapre la tendina e va sulla prima voce»; mutante (la freccia giù che non toglie «chiuso», com'era prima) 57/61 |
| 6 | piccolo, solo nell'animata, dalla 1.7: il riquadro dei tasti rapidi («?») non stava al centro: `a-pop` finisce con `transform: none` e, con «both», l'ultimo fotogramma resta e cancella il `translateX(-50%)` di `stile.css`. A 683 il riquadro andava da 342 a 862 px in una finestra di 683 (tutte e 10 le righe tagliate a destra), in ogni pagina; a 1366 stava a destra (683-1203) | `animazioni.css` dell'animata: `a-pop-al-centro`, lo stesso «pop» con il `translateX(-50%)` in tutti e due i fotogrammi | `prove_tendine_browser.py` (le due cartelle): il riquadro al centro della finestra e per intero, con le righe scoperte, a 1366, 1024 e 683 su cinque pagine (Sala, Posti letto, Esportazioni, Pazienti, Agenda del giorno); gemello: senza lo spostamento il controllo lo vede fuori posto. Mutante (`a-pop` rimesso, cioè il programma di prima) nell'animata: 20 controlli cadono (il riquadro fuori dal centro in tutte e 15 le pagine provate e, a 683, le righe fuori dallo schermo); nella normale il riquadro era già al centro |

Le prove nuove sono state provate anche sul programma di prima (`86cacd3`, la copia del ramo prima di queste correzioni):
`prove_report_sale_browser.py` dà 47 su 61 (le 14 cadute sono quelle del pannello, 10, e della freccia giù dopo Esc,
4); per `prove_tendine_browser.py` il mutante del 6 è il programma di prima dell'animata (il 2 era un difetto della
prova: il programma andava).

Visto mentre provavo e non cambiato (da decidere):

- con la tastiera, una tendina aperta con Invio o con la freccia giù resta aperta quando con il tasto Tab si esce
  dall'ultima voce (la classe «aperto» resta fino a un clic fuori o a Esc), e può coprire quello che prende il fuoco dopo
  (nei Posti letto a 683 il collegamento del primo giorno). Chiuderla quando il fuoco esce dal gruppo è facile, ma va
  provato con le voci che aprono una domanda o una finestra (nei Turni «Schema a rotazione…» e «Copia la settimana
  prima»), dove il fuoco esce dal gruppo di proposito. C'era già in `d3fc35f`, in tutte le tendine dei comandi;
- il pannello degli avvisi che si apre da solo copre ancora, per 15 secondi, quello che c'è in alto a destra della pagina
  (anche il bottone «Stampa e scarica», chiuso, a 1366 nella Sala): un clic proprio mentre si apre, senza nessuna tendina
  aperta, va ancora sull'avviso. Una proposta: per il primo secondo dopo l'apertura da sola il pannello lascia passare i
  clic alla pagina (e si chiude). Cambia il disegno della tappa 3 e le sue prove (alcune cliccano nel pannello appena
  aperto, con l'orologio della pagina): da decidere con Giovanni. Dalla 1.13 in Oggi, da 1000 px in su, si apre più a
  sinistra e lascia liberi «Arrivato» e «Non presentato».

Le prove dopo la revisione, il 29/11/2026, dalle due cartelle (solo su Linux):

- senza browser: 42 raccolte, tutte verdi in tutte e due le cartelle (1566 prove e 2550 casi generati; 858 e 849 s, le
  due cartelle insieme). `prove_accessi.py` 62;
- nel browser, su un gestionale di prova appena avviato per cartella (porte 5780 e 5781, le due cartelle insieme): 18
  raccolte nella normale (2126 controlli, 840 s) e 20 nell'animata (2196, 1179 s), tutte verdi.
  `prove_tendine_browser.py` 719, `prove_report_sale_browser.py` 61, `prove_avvisi_browser.py` 80,
  `prove_cornice_browser.py` 653, `prove_domande_browser.py` 177, `prove_accessi_browser.py` 50, nell'animata
  `prove_animazioni.py` 55. Il lanciatore nella normale con `TMPDIR=/dev/shm`, nell'animata con `/tmp`, come
  nell'unione; nessuna raccolta è caduta;
- `strumenti/confronta_rami.py --principale 86cacd3` (la copia del ramo prima di queste correzioni) dalle due cartelle:
  609 pagine, nessuna diversa (nessuna nemmeno solo per i cambiamenti approvati), la cornice senza differenze, 48 fogli e
  pagine che si stampano in PDF, nessuno diverso; uscita 0. Le pagine che il programma scrive sono le stesse: sono
  cambiati solo due script e, nell'animata, un foglio delle animazioni (`confronta_rami.py` non segue `/static/`);
- `strumenti/allinea_animata.py`: 286 file comuni, tutti uguali;
- `grep -rn 'confirm(\|alert(' templates static/*.js`: niente, nelle due cartelle.

Non fatti, perché non è una versione nuova: eseguibile, Setup e Wine; le prove sono girate solo su Linux.

### L'unione con le prove per Windows (29/11/2026, verifica finale)

Alla verifica finale dell'unione con la tappa 3 il ramo `ccr-interfaccia` era andato avanti dopo `dbc399f` con tre
commit, tutti delle prove per il pdftotext di Windows: `c9f3088` (i giorni divisi del PDF letti dalle date), `cff5523`
(la revisione di win-pdf2) e `1fea22d` (un commento in `prove_pdf.py`). Toccano `prove_report_sale.py`, `prove_pdf.py`,
`prove_cerca_dati_veri.py`, lo strumento `strumenti/cerca_dati_veri.py`, `CLAUDE.md`, `PASSAGGIO_DI_CONSEGNE.md` e i due
LEGGIMI. Si sono uniti nel ramo dell'unione con `git merge --no-ff ccr-interfaccia`. Il programma non cambia: sono prove,
uno strumento e documenti, e l'unione con la tappa 3 di quei file aveva cambiato solo i LEGGIMI e `CLAUDE.md`.

- Conflitti solo nei due LEGGIMI, risolti tenendo tutti e due i lati: la riga di `prove_cerca_dati_veri.py` con le prove
  nuove di win-pdf2, e subito dopo `prove_16.py` con il numero della tappa 3 (49 prove, non 47); fra i difetti le due
  righe di win-pdf2 (il 14 gennaio «non diviso» e la revisione di win-pdf2) e poi quella della revisione dell'unione.
- Uniti da soli, in parti diverse: `CLAUDE.md` (le regole sui PDF letti con pdftotext) e `PASSAGGIO_DI_CONSEGNE.md`.
- Controllo riga per riga dei due LEGGIMI: ogni riga aggiunta o tolta da uno dei due rami è aggiunta o tolta anche
  nell'unione, e non ce n'è nessuna in più.
- La riga «In tutto» conta 1569 prove: `prove_report_sale.py` passa da 31 a 32 e `prove_cerca_dati_veri.py` da 10 a 12
  (provate nelle due cartelle prima del commit, tutte verdi). Le prove nel browser non cambiano.

### L'unione con la 1.12.11 (28/12/2026)

I rami `ccr-interfaccia` (91a3858: la cornice nuova, i mattoni, i moduli, la campanella, le domande nella pagina) e
`lavoro-cruscotto` (6543b69: dalla 1.12.8 alla 1.12.11) si erano separati alla 1.12.7 (7a9aeee). Si sono uniti nel ramo
`lavoro-unione`: il programma è quello della 1.12.11 dentro la cornice nuova. Il numero è diventato 1.13 lo stesso giorno,
con le pagine nuove (qui sotto).

- *Accesso dagli altri PC*: vale la versione di `ccr-interfaccia`, che è l'originale (il menu con le sole pagine
  dell'utente, la linguetta in Configura, la ricerca rapida nascosta a chi non la può usare). Dalla 1.12 sono venuti gli
  indirizzi della pianificazione del giorno e della settimana, che sono di Statistiche e report e si scrivono nel
  registro, e quelli del cruscotto online, che sono del Sistema: dagli altri PC non si aprono mai.
- *Pianificazione delle sale*: vale la 1.12.9 (mese, settimana e giorno, la prima pagina che comincia dal primo giorno),
  dentro la cornice nuova: tre righe nelle Esportazioni, sette voci in «Stampa e scarica» di Sala e Posti letto.
- *Cruscotto online*: c'è tutto. *Configura → Cruscotto online* è la linguetta dopo «Email e WhatsApp», solo sul PC
  principale; «Cambia la chiave» e «Togli i dati da internet» chiedono nella pagina, e senza il sì non fanno niente
  (`comune.senza_risposta`); le sue notifiche arrivano alla campanella da `agganci.registra_notifiche`, fra quelle degli
  aggiornamenti e quelle delle copie (ordine 45); i passi della guida cercano i `data-guida` della pagina. Fra i moduli
  sta nel nucleo, con cinque legami nuovi in `confini.txt`: gli incassi della Cassa, i numeri degli ambulatori e della
  dashboard, e da `invii.py` la protezione dei segreti e il registro degli errori. `viste.py` non importa
  `cruscotto_invio.py`, sarebbe un giro di file: glielo passa `app.py` (`viste.collega(…, cruscotto=…)`).
- *Linguette di Configura*: con «Cruscotto online» sono 8, e a 1366 e a 1280 px andavano su due righe. Nella grafica
  nuova stanno su una riga da 1264 px in su (`piano/DECISIONI-VESTE.md`, Configura).
- *Versione di prova* (`prova.py`): il cruscotto non manda niente su internet (`cruscotto_invio.carica` e `avvia`), e
  *Configura → Cruscotto online* lo dice nella riga dello stato e nei messaggi dei bottoni: quelli del programma vero
  («parte entro un minuto», «il primo invio parte al prossimo orario») lì promettevano un invio che non parte mai. Lo
  dice anche `LEGGIMI-PROVA.txt`. Pure `/cruscotto-online/`, servita come file, dice «Versione di prova»: lì la
  scritta è in cima e senza colori, perché la pagina non lascia passare l'aspetto scritto dentro gli elementi (la sua
  Content-Security-Policy).
- *Riepilogo in JSON* (`/riepilogo-live/statistiche.json`): ogni stanza ha in più il suo numero (`id`), che dalla
  1.12.11 serve ai nomi neutri del cruscotto. `riepilogo_live_atteso.json` è stato riscritto: 56 righe in più, nessuna
  cambiata.
- *Due riquadri che finivano coperti o fuori*, visti dalle prove nel browser. «Stampa e scarica» della Sala, con sette
  voci, usciva dallo schermo a 1366×657 (vedi *Sala operatoria*), e a sinistra con la pagina spostata di lato (una
  tabella larga su uno schermo stretto): si regolava sul menu, uscito anche lui. Nella *Pianificazione della settimana*
  il «+» del lunedì apriva il modulo sotto il menu a sinistra, con «Metti» coperto (c'era già in `ccr-interfaccia`: la
  prova apre la settimana di oggi, e se ne accorge solo di lunedì). Ora nei primi due giorni il modulo si apre verso
  destra, e la cella con il modulo aperto passa sopra le altre (nell'animata quelle dopo lo coprivano).
- *Prove*: ci sono tutte le raccolte dei due rami, 44 senza browser e 19 nel browser (21 nell'animata). Quelle della
  1.12 che guardavano il menu in alto guardano le linguette; `prove_cruscotto_online_browser.py` prende l'indirizzo da
  `aiuti_browser.indirizzo_di_prova`, come le altre: senza indirizzo andava sulla porta 5000. `prove_cornice_browser.py`
  sa che `/cruscotto-online/` non ha la cornice; `prove_domande_browser.py` fa anche le due domande del cruscotto.
  L'icona che il Chromium intero chiede da sé a quella pagina, che non ne ha una, non conta come errore.
  I due strumenti per il programma installato (`strumenti/prova_cruscotto_installato.py` e `prova_email_installato.py`)
  seguivano le pagine di prima: corretti, e ora due raccolte li fanno girare sui sorgenti (`prove_cruscotto_invio.py` e
  `prove_191.py`), così una pagina che cambia non li lascia più indietro senza che si veda.
- *Confronto con la 1.12.11* (`strumenti/confronta_rami.py --principale origin/lavoro-cruscotto`, nella normale): 645
  pagine, nessuna con differenze non volute; dei 49 fogli in PDF uno, la guida, per una frase voluta («Configura → Aree
  e accessi»). Le regole nuove di `cambiamenti_approvati.txt` sono la linguetta «Cruscotto online» e quella frase.

### Le pagine con l'aspetto nuovo (1.13, 28/12/2026)

Le tavole approvate da Giovanni sono diventate l'aspetto di tutte le pagine del programma. Prima della 1.13 erano nuovi
solo il menu, la barra in alto, la campanella e le domande; ora lo sono anche le pagine, dal Giorno alla Cassa. È cambiato
l'aspetto e non quello che le pagine fanno: stessi indirizzi, testi, campi, bottoni e dati, e gli stessi fogli stampati.

- *Dove sta*: quasi tutto in `static/veste-pagine.css` (vedi *I mattoni della veste nuova*), prima le parti comuni e poi
  una parte per area: Oggi e Agenda, Sala e Ambulatori, Pazienti e Statistiche, Segreteria e Cassa, Turni, Dove si fa,
  Configura con Aiuto e accessi. I modelli toccati sono pochi, per un riquadro o una classe che mancava:
  `ambulatori_settimana.html`, `paziente.html`, `pazienti.html`, `personale_tipi.html`, `statistiche.html`,
  `unisci.html`, `aggiornamenti.html`. Le pagine che stanno da sole (pagina non trovata, errore, «Da un altro PC si entra
  solo con il proprio nome», l'attesa) prendono l'aspetto da `comune.STILE_PAGINA_SOLA`, perché i fogli di stile lì
  possono mancare.
- *Che cosa resta diverso dalle tavole, e perché*: non ci sono i pezzi che le tavole mostrano e il programma non ha (la
  striscia dei numeri di Oggi, le stanze adesso, le linguette della Cassa, la mappa di Dove si fa, i gruppi negli avvisi:
  sarebbero funzioni nuove); i testi e i comandi sono quelli di prima, quindi niente riga piccola con il nome dell'area e
  niente icone nei bottoni; le linguette stanno sopra il titolo, nello stesso punto in tutte le aree; righe e testate sono
  più basse delle tavole, perché a 1366×657 si vedano più righe possibile; il modulo dell'appuntamento resta una pagina.
- *Una giornata piena sta nella finestra*: la griglia del Giorno si stringe solo quando serve. Prima la targhetta
  «arrivato 10:21» perde l'ora, poi i nomi finiscono con i puntini; nome intero, ora di arrivo e telefono restano nel
  titolo dell'appuntamento. Con 8 stanze e 53 appuntamenti non resta fuori niente a 1366, 1280 e 1024 px: prima uscivano
  a destra le due sale operatorie. Lo controlla `prove_110_browser.py`. Resta un caso: a 1024 px, con la barra di
  scorrimento del browser, un giorno molto pieno esce ancora di 15 px.
- *La giornata della segreteria*, rifatta con 42 appuntamenti nella 1.12 e nella 1.13: la testa delle pagine (titolo,
  comandi, il primo spazio) è stretta e uguale dappertutto, e le righe delle tabelle sono basse. A 1366×657 si vedono
  quante righe si vedevano nella 1.12: 7 visite nelle Conferme e nell'Elenco, 9 in Oggi, 6 stanze nella Settimana, 3
  nella Pianificazione degli ambulatori, 7 cose da fare; «Salva appuntamento» è all'altezza di prima. Nella
  Pianificazione la spiegazione sta sotto la tabella e il titolo è più piccolo sotto i 1460 px, così sta su una riga e la
  freccia › non cambia posto da una settimana all'altra. In Oggi una scheda con tante righe non allunga vuote quelle
  accanto. Lo controlla `prove_110_browser.py`: chi cambia gli spazi comuni guardi lì. Resta un clic in più, venendo da
  un'altra area, per Settimana, Mese, Elenco, Da fare, Prima disponibilità ed Esportazioni: il menu porta alla prima
  linguetta. È il disegno del menu a sinistra: da decidere con Giovanni.
- *I nomi lunghi*: nel Giorno il nome di una stanza oltre le 16 lettere va a capo (la classe `nome-lungo` di
  `griglia.html`), così la griglia resta nella finestra; con tutte le stanze dal nome lungo e la giornata piena finisce
  con i puntini qualche paziente in più (il nome intero è nel titolo). Vanno a capo anche la sala in Sala, la
  specialità nella Programmazione, il ruolo e le ore nei Turni del mese, prestazione e stanza nell'agenda del medico
  quando sotto c'è posto. Con un nome della struttura su più righe le voci del menu si stringono e si vedono tutte.
- *Le finestre basse e strette* (Windows ingrandito, un altro PC, il telefono): sotto i 657 px di altezza le voci del
  menu si stringono fino a 28 px, e scorrono per conto loro solo sotto i 555 px circa; una tabella più larga della
  finestra scorre dentro la pagina, non insieme al menu; quello che si apre in basso (il «+» degli Ambulatori, i luoghi
  di nascita, il motivo del codice fiscale sbagliato) fa scorrere la pagina quanto basta (`gestionale.js`). Nell'Elenco
  del giorno, dai 1360 px in su, i tre bottoni di una visita stanno su una riga: a 1366×657 se ne vedono 7 intere.
- *Il percorso in alto* (Clinica › Agenda › Giorno) sta su una riga da 600 px in su: se manca il posto si stringe la
  ricerca, poi il nome della struttura prende i puntini.
- *Il giro di un minuto* si propone una volta anche a chi l'aveva già visto («Il programma ha un aspetto nuovo.»): il
  valore `2` di `guida-benvenuto`, nel browser, vuol dire «visto con l'aspetto nuovo» (`guida.js`). Tornando alla 1.12
  vale come già visto.
- *I contrasti*: oltre alle coppie controllate da `prove_mattoni.py`, si sono misurati i testi di 82 pagine a 1366×657, in
  chiaro e in scuro. Restano sotto 4,5:1 solo casi voluti: i fogli da stampare, le ore «libero» quasi trasparenti finché
  non ci si passa sopra, «adesso» sulla linea rossa.
- *Tornare indietro*: l'aspetto non ha lasciato niente nei dati, quindi basta rimettere la versione di prima (vedi
  *Tornare alla versione di prima*).

### Il pacchetto di prova (dalla tappa 1 della base)

Il gestionale di oggi, da provare sul PC di Giovanni prima che arrivi in clinica, senza toccare il programma della
clinica: un file solo, `GestionaleProva-tappa1-<commit>-<giorno>.exe`, con accanto `LEGGIMI-PROVA.txt` (la mezza pagina
su SmartScreen, come si riconosce, come si chiude). Il punto di partenza è `prova.py`, con una ricetta sua
(`gestionale-prova.spec`): le pagine sono quelle del programma, con in più una cornice arancione «Versione di prova ·
numero · commit · giorno · dati inventati · Chiudi la prova» e «PROVA» davanti al titolo. I dati sono quelli di
`strumenti/demo.py`, che ora stanno in `strumenti/dati_prova.py` (`fai_dati`), con nomi, indirizzo e logo della clinica
e i due medici inventati (`nomi_inventati`: Clinica Esempio, Dr. Provetti e Dr. Saggiatori); si rifanno al primo avvio
del giorno, con un pacchetto nuovo o se il database non è integro. La prova ha la sua cartella
(`%LOCALAPPDATA%\GestionaleAgendeProva`, mai `...\GestionaleAgende`), la porta 5050 (5051-5059; la 5000-5009 si
rifiuta), chiave e cookie suoi e un nome suo per `/salute`; email, WhatsApp, registrazione del numero, cruscotto
online, aggiornamenti, Setup, copie, ripristino, cartella dei backup, riavvio e custode dicono di no
(`chiudi_le_porte`), e le importazioni lavorano nella sua cartella.

```
python prove_dati_prova.py        # i dati di prova con l'orologio fermo in quattro momenti, contro dati_prova_atteso.txt
python prove_prova.py             # ogni sostituzione, la guardia sui sorgenti, le pagine identiche tolta la cornice, e la
                                  # prova avviata davvero: nessuna connessione verso fuori, la cartella vera finta intatta
CREA_PROVA.bat                    # nella cartella gestionale-animata: dist\GestionaleProva-…exe e LEGGIMI-PROVA.txt
bash strumenti/wine/costruisci.sh --prova ../gestionale-animata          # lo stesso nel Windows finto, in dist/windows
python3 strumenti/wine/prova_isolamento.py ../gestionale-animata/dist/windows/GestionaleProva-….exe
                                  # accanto al programma installato: la sua cartella identica, niente invii, porte diverse
```

`demo.py` senza opzioni fa gli stessi dati di prima (confrontati riga per riga con l'orologio fermo in 11 momenti, il
22/11/2026); con `--nomi-inventati` anche i nomi della prova. Un cambio voluto dei dati si scrive con
`python prove_dati_prova.py --scrivi`, nello stesso commit. Una funzione nuova che va su internet o lancia un programma fa
cadere `prove_prova.py` finché non la si sostituisce in `prova.chiudi_le_porte` (o la si ammette in `prove_prova.py` con
il perché). Mai un Setup per la prova (`installer.iss` ha lo stesso AppId del programma della clinica e lo sostituirebbe)
e mai il nome `Gestionale.exe` (`FERMA.bat` e il Setup chiudono per nome). Il primo giro in Wine ha trovato un difetto
che su Linux non si vedeva: Python 3.14, quello di `CREA_PROVA.bat`, controlla gli aiuti delle opzioni già all'avvio, e
il % di «%LOCALAPPDATA%» fermava il doppio clic con una finestra d'errore; ora `prove_prova.py` legge l'aiuto.

### La veste nuova: i mattoni (dalla tappa 1-bis)

Prima delle pagine nuove, i pezzi con cui si faranno, senza cambiare di un pixel le pagine di oggi.

- **Lo strato.** In `base.html` i fogli di oggi (`stile.css`, nell'animata `animazioni.css`, `tema-scuro.css`) arrivano
  con `@import url(…) layer(vecchio)` dentro un `<style>`, nell'ordine di ogni variante, e anche il `:root` con il colore
  della struttura sta nello strato. Dopo vengono `gettoni.css` e `veste.css`, fuori dallo strato: una regola fuori vince
  sempre su una dentro, qualunque sia il suo peso, così in scuro un campo nuovo non prende il fondo di `html.scuro
  input`. Il piano diceva un file `static/vecchio.css`; gli `@import` in `base.html` tengono l'ordine dell'animata con un
  modello solo (un `vecchio.css` uguale nelle due cartelle non potrebbe) e lasciano `tema-scuro.css` scritto nella pagina
  (`prove_14.py`). Il `:root` fuori dallo strato vincerebbe su `html.scuro { --primario-scuro }` di `tema-scuro.css`: in
  scuro i collegamenti di oggi diventerebbero blu scuro (provato: 12 pagine su 18 cambiano, fino a 17.003 pixel). I
  fogli da stampare restano con i link di oggi, senza strato e senza fogli nuovi. `@import` con `layer()` vuole Chrome o
  Edge 99 o più nuovi (ce l'hanno anche i 109, gli ultimi per Windows 7); il programma usa già `color-mix()`, che vuole
  il 111.
- **I gettoni** (`static/gettoni.css`): variabili con un nome di ruolo (`--v-fondo`, `--v-superficie`, `--v-testo`,
  `--v-testo-tenue`, `--v-riga`, gli stati, l'errore…) dalla tavola dei colori del gruppo, con il valore scuro sotto
  `@media screen { html.scuro }`, e le scale: 9 spazi, 4 raggi e il tondo, 9 grandezze di carattere (il corpo resta
  14 px), 3 altezze dei comandi. Il colore della struttura non è scritto: `marchio.tema` calcola, accanto alle cinque
  varianti di sempre, `tinta`, `bordo`, `profondo` e `testo` (il colore scurito finché si legge 4,5:1 sulla tinta e sui
  fondi chiari), e `base.html` le scrive nello strato. Il bordo dei campi è #B3BDCB (1,9:1, come oggi; la tavola ha
  #D8DFEB, 1,34:1). Tre stati cambiano aspetto rispetto a oggi, come nella tavola approvata: Non presentato rosso (oggi
  marrone), Confermato azzurro (oggi verde), Disdetto grigio-blu leggibile (oggi 2,9:1).
- **I pezzi** (`templates/_pezzi.html`, aspetto in `static/veste.css`, classi con il prefisso `v-`): intestazione,
  scheda, tabella, pillola dello stato, contatore, striscia dei numeri (un `ul.numeri`, anche con più numeri in una voce,
  perché l'animata li fa contare), barra dei comandi, frecce, tendina con la freccia `chevron-down`, linguette (con
  `title` e icona), «Stampa e scarica» (voci in un elenco o scritte nella pagina, come gli Strumenti dei Turni) e
  l'importo in euro (`euro()`, lo stesso testo dei tre modi di oggi). Bottone piccolo (`v-bottone-piccolo`) e riga
  piccola di testo (`v-testo-piccolo`) hanno nomi diversi; i pezzi che tengono una classe di oggi ne azzerano i margini.
  Icone nuove: `chevron-down` e `id-card` (`strumenti/genera_icone.py`, Lucide 1.55.0).
- **Le pagine** (`static/veste-pagine.css`, 1.13): l'aspetto delle tavole approvate dato alle classi che le pagine usano
  già, in un foglio solo, senza riscrivere i modelli uno per uno: stessi testi, moduli, campi, bottoni e indirizzi, e le
  stampe di prima (tutto sta dentro `@media screen`). Viene per ultimo, fuori dallo strato, e vince su `stile.css`
  qualunque sia il peso della regola; prima le parti comuni (testata, bottoni, campi, tabelle, schede, avvisi), poi una
  parte per area. Che cosa si può scrivere e dove lo dice `CLAUDE.md`, e lo controlla `prove_mattoni.py`. Le tavole
  volevano anche modelli nuovi per ogni area (il piano delle tappe 4-9): questa strada dà lo stesso aspetto senza
  toccare quello che le pagine fanno, e si torna indietro mettendo la versione di prima.
- **Il catalogo** (`python strumenti/catalogo_pezzi.py`, `http://127.0.0.1:5141/catalogo-pezzi`; `?colore=1C4184` con
  il blu delle tavole): ogni pezzo negli stati che ha, i gettoni con i loro contrasti e le scale, su dati, nomi e logo
  inventati. Sta in `strumenti/` e non entra nell'eseguibile; `--foto CARTELLA` fa le foto a 1366, 1024 e 683 px in
  chiaro e in scuro, e dice se la pagina scorre di lato o ha errori.
- **Le prove.** `prove_mattoni.py` (26 prove, molte con il loro mutante): contrasti di 76 coppie testo/fondo su 444 colori
  della struttura, in chiaro e in scuro (la più bassa 4,50, il testo bianco sul primario che `marchio.leggibile` porta
  proprio a 4,5); valori scuri; nessun colore scritto a mano nei file nuovi (anche con uno dei 148 nomi del CSS, come
  `teal`); lo strato; il prefisso (un `.v-` solo dentro `:not()`, o in una sola scelta di `:where()`, non basta: lo ha
  trovato la revisione della tappa); i pezzi con le
  variabili rigide; le icone; `euro()` su 3009 importi; `marchio.tema`; l'autoriparazione (`risorse_presenti` controlla
  anche `gettoni.css`, `veste.css` e `veste-pagine.css`, e `prove_installato.py` li chiede). `prove_mattoni_browser.py` (nel giro nel
  browser) avvia da sé il catalogo e vuole i colori dei gettoni su campo, tendina, bottoni e collegamenti in chiaro e in
  scuro, i margini delle classi di oggi tenute dai pezzi azzerati (`elenco`, `vuoto`, `ricerca`, `numeri`), niente
  scorrimento di lato e la tendina «Stampa e scarica» mai coperta, anche da una seconda barra (il primo giro di foto del
  catalogo l'aveva trovata coperta); i suoi gemelli tolgono lo strato, il margine zero della barra e la regola che porta
  sopra la barra aperta. `prove_pagine.py` legge i fogli anche negli `@import`. `prove_guida.py`
  accetta i nomi passati ai pezzi (`guida='nome'`).
- **Le foto prima e dopo**: `python strumenti/foto_pagine.py --principale <ramo o commit>`: il database di `demo.py` del
  principale, poi i due programmi uno alla volta sulla stessa cartella, con l'orologio fermo (nel programma e nel
  browser), 35 pagine a 1366×657 e intere, in chiaro e in scuro, più tendine aperte, fuoco della tastiera, messaggi a
  scomparsa e stampa; le foto diverse si rifanno sul principale per misurare il rumore.
- **Nell'animata** lo strato tiene l'ordine di oggi, stile → animazioni → tema scuro (provato anche in
  movimento: stessi stili calcolati delle animazioni su 11 pagine). Le animazioni agganciate a `.bottone`,
  `.passo`, `table.elenco`, `ul.numeri b` e `.pagina h1` non toccano ancora i pezzi `v-` (la striscia sì, perché resta
  un `ul.numeri`): si allargano ai pezzi nuovi nella tappa di ogni area, insieme alle pagine.

### L'accesso dagli altri PC (dalla 1.12.10)

`prove_accessi.py` (senza browser): il censimento con una pagina finta senza area; la matrice area × livello × pagina ×
metodo, dalla rete e dal PC; le pagine di ogni area e tutti gli indirizzi chiesti dai loro script; i cinque modi di
arrivare dalla rete; Sistema, Modo schermo, sessioni, tentativi, messaggi e registro, password, scritture e letture fra
aree; le prese vere (portiere, ascolto acceso, spento, riacceso, porta occupata, chiave fissa); i limiti dei due server
(un modulo di 14 MB: 413 da waitress); la casella email e WhatsApp nel Sistema e la password tolta cambiando server; gli
indirizzi in numeri; la pagina con il registro letto dai file; e il programma vero (`app.principale`) in un processo a
parte, con `GESTIONALE_PORTA`: la rete accesa dalla pagina, le richieste dall'indirizzo di questo PC fuori da 127.* (come
un altro PC) e da 127.0.0.1, la porta principale che dall'altro indirizzo non si raggiunge, l'accesso con la password da
cambiare, Agenda che salva, Cassa «solo guardare» che no, Pazienti e Sistema negati, la rete spenta che chiude davvero
la porta, il riavvio con la porta della rete occupata (il PC principale parte, la rete appena la porta si libera, chi
era entrato è ancora dentro). Ogni prova ha il suo gemello, e ogni controllo nuovo è stato provato con un mutante su
una copia del programma.

Le prove del secondo giro della revisione (22/11, i 14 problemi che il primo giro non aveva visto): `y_come_l_eseguibile`
(il programma vero come «__main__»: dopo la pagina Aree e accessi, il portiere con la rete spenta e le richieste da un
altro PC, Oggi, Pazienti, Cassa e Impostazioni rispondono 200; e la pagina dice l'ultima richiesta da un altro PC),
`a_nessun_modulo_importa_app` e le `z_nv_…`: la scheda del paziente senza la Segreteria, la ricerca ridotta per ogni area
e livello, prezzo e tariffario con la Cassa, la checklist spenta, le tendine degli Ambulatori, i moduli segnati
confrontati con la guardia su tutte le pagine di ogni area, gli appunti del giorno, la copia rimessa (ripristino,
riparazione, avvio), il firewall, lo spegnimento che fa uscire, il riquadro della porta, il nuovo utente rifiutato, il
rifiuto e la pagina, e Statistiche e report (pagine ed Excel per quattro utenti e il PC).

`prove_accessi_browser.py` (nel browser, sul gestionale di prova): il giro della segreteria, da Impostazioni ad *Aree e
accessi*, l'accesso acceso su una porta libera, un utente con Agenda da modificare e Cassa da guardare; da un'altra
scheda sull'indirizzo della rete: password sbagliata, primo accesso, password nuova, la nota del giorno salvata, «Salva il
listino» spento con la riga «Solo guardare», le caselle della checklist della Sala spente, Pazienti negata con «Torna alle
pagine disponibili», «Esci»; dal PC il registro, «Togli» con la domanda, l'accesso spento e la porta chiusa; prima, un
utente rifiutato che torna con il nome e le parti scritte, e il motivo di un 403 della checklist nel messaggio. Alla fine il
gestionale di prova torna com'era.

## Difetti trovati e corretti

Primo giro:

| Difetto | Effetto | Correzione |
|---|---|---|
| Sessione condivisa fra i thread | SQLite in errore con più richieste insieme | `scoped_session`, una per thread |
| Orari non multipli di 30' | Appuntamento salvato ma invisibile | La fascia accoglie l'orario contenuto, con l'ora esatta a video |
| Appuntamenti fuori 08:00–19:30 | Stessa sparizione | La tabella si allarga da sola quanto serve |
| Appuntamento oltre l'ultima fascia | Tabella e merge Excel sballati | Estensione limitata alle fasce disponibili |
| Durata zero o non numerica | Appuntamento di durata nulla accettato | Minimo 5 minuti, controllato sul server |
| Conflitto in salvataggio | Il modulo si riapriva vuoto | Torna compilato con quanto già scritto |
| Due omonimi | Fusi in una sola scheda paziente | Si riusa la scheda solo se coincide anche il telefono |
| Colore del medico | Finiva grezzo dentro `style` | Accettato solo `#rrggbb` |
| Due appuntamenti brevi nella stessa fascia | Uno spariva | Impilati nella stessa cella |

Secondo giro:

| Difetto | Effetto | Correzione |
|---|---|---|
| `?struttura=abc` nella barra indirizzi | Errore 500 | Conversione dei parametri con valore di ripiego |
| `?risorsa=abc` sul modulo | Errore 500 | Stessa cosa |
| Ora `25:99` inviata dal modulo | Errore 500 | Data e ora convalidate, messaggio all'utente |
| Data `32/13/2026` inviata dal modulo | Errore 500 | Stessa cosa |
| Id di stanza inesistente | Appuntamento orfano, poi griglia in errore | Stanza, medico e prestazione verificati prima di salvare |
| Due salvataggi contemporanei | Doppia prenotazione sulla stessa fascia | Lucchetto sul salvataggio più vincolo di unicità su stanza e orario |

Terzo giro, dalla campagna generativa:

| Difetto | Effetto | Correzione |
|---|---|---|
| `/esporta/` con byte nullo nell'indirizzo | Errore 500 | Il nome del file nasce dalla data convalidata |
| `/esporta/` con 500 caratteri | Errore 500, nome file troppo lungo | Stessa correzione |
| Durata enorme nel modulo | Errore 500 per straripamento sulla data | Durata ammessa fra 5 minuti e 24 ore |

Quarto giro, installazione e primo avvio:

| Difetto | Effetto | Correzione |
|---|---|---|
| Pillow bloccato a 11.1.0 | `CREA_EXE.bat` falliva su Python 3.14 | Intervalli di versione e `--only-binary` |
| `.bat` con fine riga Unix | Salti alle etichette a rischio in `cmd.exe` | Fine riga Windows |
| `if errorlevel 1` | Un crash ha codice negativo: lo script proseguiva | Controllo del risultato, non del codice |
| Avvisi di PyInstaller su driver non usati | La compilazione sembrava fallita | Driver esclusi nello `spec` |
| Anagrafiche di sola lettura | Appena installato non si potevano inserire medici e turni | Pagine di inserimento e modifica, guida al primo avvio |
| Modifica di un appuntamento con medico disattivato | Salvando passava al primo medico dell'elenco | Medico e stanza correnti restano in elenco |
| Campi affiancati nei moduli | Dal terzo in poi sfalsati | Griglia a due colonne |
| Fascia libera | Proponeva il primo medico in ordine alfabetico | Propone il medico di turno |
| Installatore con diritti di amministratore | Collegamenti nel profilo sbagliato | Installazione per utente |
| Controllo "programma aperto" su un segnale mai creato | Aggiornamento con file in uso | Chiusura esplicita del processo |

Quinto giro, personalizzazione e più strutture:

| Difetto | Effetto | Correzione |
|---|---|---|
| Versione del logo al secondo | Due caricamenti nello stesso secondo: il browser mostrava il logo vecchio | Versione in millisecondi |
| "Nuovo appuntamento" dalla seconda struttura | Proponeva la prima stanza della prima sede: prenotazione nella sede sbagliata | Stanze raggruppate, quelle della struttura corrente per prime |
| Salvataggio da una stanza di un'altra sede | Si tornava alla griglia della sede di partenza | Si torna alla struttura della stanza |
| Struttura senza stanze | Griglia vuota senza spiegazione | Messaggio e collegamento, struttura già scelta nel modulo |
| Numero di 25 cifre nell'indirizzo | Errore 500 su dodici pagine | Oltre il limite di SQLite l'indirizzo non esiste (404) |
| Modulo struttura senza il campo colore | Rifiutato come colore non valido | Colore non inviato: resta com'era |
| Colore non valido rimandato al modulo | Il browser lo avrebbe mostrato nero | Si ripropone il colore precedente |

Sesto giro, funzioni della 1.3:

| Difetto | Effetto | Correzione |
|---|---|---|
| Prima disponibilità con due turni nello stesso giorno | Proponeva le fasce del turno trovato per primo, non le più presto | Si raccoglie il giorno intero, si ordina, poi si taglia |
| Cellulare scritto `3931234567` | Il "39" iniziale scambiato per il prefisso e tolto: WhatsApp al numero sbagliato | Prefisso tolto solo con `+39`, `0039` o da 11 cifre in su |
| Importo `1e3`, `nan`, `inf` | Accettati come numeri | Solo cifre, con al massimo due decimali, fra 0 e 100.000 |
| Ricerca pazienti in JSON | Un cognome con `<script>` tornava così com'era | Caratteri `< > &` codificati, `nosniff` |
| Mancate presenze nelle statistiche | Il totale e la tabella per medico contavano in modo diverso | Stesso conteggio, controllato dall'oracolo |
| Fasce con apertura non allineata | Un `max` di troppo spostava le fasce all'ora piena | Fasce allineate all'apertura |
| Pulsante *Disdetto* | Compariva barrato come gli appuntamenti disdetti | Barrato solo sulle righe |
| Arrivo registrato in anticipo | Attesa negativa a video | Attesa mostrata solo da quando è passata l'ora d'arrivo |
| Giorni passati | Fasce libere offerte anche ieri | Nascoste |
| Modulo del testo dei messaggi | Due campi `azione`: il pulsante non contava | Il valore lo porta il pulsante |
| Fisso come primo numero, cellulare come secondo | Niente WhatsApp per quel paziente (trovato provando l'eseguibile installato) | WhatsApp va al primo cellulare dei due; conferme, elenco e stampa mostrano entrambi i numeri |
| Intestazione dell'elenco del giorno | "2 appuntamenti · 1 disdetto" con un solo appuntamento in piedi | Si contano gli attivi; disdetti e non presentati a parte |
| Ore nelle statistiche | 75 minuti mostrati come 1,2 (arrotondamento all'estremo pari) | Arrotondamento a metà per eccesso: 1,3; l'Excel riporta le ore con due decimali |

Anche qui metà dei rossi era della prova: avvisi già consumati dalla pagina mostrata,
date della 1.2 senza microsecondi, due prove che si passavano il database, la rotazione
calcolata su un insieme di copie sbagliato, un controllo di `prove200.py` che cercava
"49" nell'HTML e ogni tanto lo trovava nella versione in millisecondi del logo.

Settimo giro, funzioni della 1.4 (quasi tutti trovati provando l'importazione
sull'agenda vera degli interventi):

| Difetto | Effetto | Correzione |
|---|---|---|
| Cella unita "SALA A" su otto colonne | Contata come otto intestazioni: la riga dei nomi delle colonne diventava quella della sala | Si contano i testi distinti |
| Colonna vuota fra una sala e l'altra | Blocchi non riconosciuti: le due sale diventavano una | I blocchi si confrontano senza le colonne vuote in fondo |
| Qualche riga alle 8:30 in un'agenda a righe di un'ora | Interventi importati da mezz'ora | Durata dal passo più frequente fra le righe, non dal più piccolo |
| Errore di battitura più frequente della grafia giusta | "Mastopalstica additiva" diventava il nome della prestazione | Vince la grafia con le parole mediche riconoscibili |
| Telefono del chirurgo in un file piccolo | Non riconosciuto: il numero del medico finiva su tutti i suoi pazienti | Criterio: stesso numero accanto a pazienti diversi |
| Colonne "Tel." e "Cell" | La seconda veniva scartata | Diventa l'altro telefono |
| Due righe della stessa persona nel file | L'anteprima diceva due pazienti nuovi, l'importazione ne faceva uno | Anche l'anteprima le riconosce |
| "DE LUCA CIRO" | Segnato come dubbio, perché Luca è anche un nome | Con una particella la testa è un cognome |
| Colonne senza nome (Colonna1, Colonna2) | Riga delle intestazioni non trovata | Conta anche una riga di testi con i dati sotto |
| Casella con il campo nascosto "0" davanti | Le opzioni dell'anteprima risultavano sempre spente | Si leggono tutti i valori |
| Scelta della stanza per ogni sala | Il menu segnava la stanza sbagliata | Indice del blocco, non della stanza |
| Riga scartata con l'ora ma senza fine | Anteprima in errore | Fine mostrata solo se c'è |
| Reimportando un'agenda, gli interventi senza paziente | "In conflitto" con se stessi invece che "già in agenda" (trovato sull'eseguibile, con il file vero) | Stessa ora e stesso medico, entrambi senza paziente: è lo stesso appuntamento |
| Agenda di un medico solo, senza colonna del medico (modelli Lippiello, Galasso) | Righe scartate: medico mancante | Medico e stanza dal titolo del foglio, modificabili nell'anteprima |
| Modello con il foglio ISTRUZIONI in testa | L'anteprima partiva dalle istruzioni: nessun appuntamento, righe "manca il cognome" | Si parte dal primo foglio con una tabella, istruzioni e riepilogo per ultimi; dopo l'importazione, il mese dopo |
| Medico del titolo non ancora inserito (appena installato) | Tutte le righe scartate: "manca il medico" | Il nome dopo Dott./Dr./Prof. diventa un medico nuovo |
| Nome del file letto in minuscolo | Medico del titolo proposto come "ferrante" | Il nome del file resta com'è; minuscole solo per l'estensione |
| Data in una colonna senza intestazione, accanto a GIORNO non unita | Colonna ignorata: "manca la data" su ogni riga | Conta anche una colonna senza nome, se è piena |
| Riga "STANZA 1, STANZA 2…" sopra le intestazioni del planning | Presa per la riga dei nomi delle colonne | Una riga di etichette numerate conta meno |
| Pazienti senza provenienza | Nelle statistiche come "—" | "Non indicata" |
| Ricerca rapida da una pagina senza struttura | Indirizzo sbagliato, nessun risultato | Separatore giusto nell'indirizzo |
| Scheda con documenti eliminata o unita | Documenti, cose da fare e lista d'attesa orfani | L'unione li sposta; con documenti la scheda non si elimina |
| Limite del server a 4 MB | Un documento da 10 MB non sarebbe arrivato | 12 MB; il logo resta a 3 |
| Nota del giorno | Uno spazio vuoto sopra il testo | Tolto il `pre-line` dal riquadro |
| Menu a 1366 pixel | Andava a capo | Spaziature ridotte |

Ottavo giro, 1.4.1, dalle agende vere di settembre e ottobre (interventi, endoscopia,
registro di una giornata):

| Difetto | Effetto | Correzione |
|---|---|---|
| Sale con una colonna diversa (RECAPITO PZ / ASSICURAZIONE MEDICO) | Sale non riconosciute: 0 interventi importati su 21 | Blocchi quasi uguali: la colonna diversa vale per la sua sala |
| Telefono del chirurgo con pochi numeri | Finiva sui pazienti | TELEFONO accanto all'OPERATORE, con RECAPITO PZ più avanti, è del medico |
| Titolo "DR. GALASSO/VISITE OGNI ORA…" | Medico "Galasso Visite Ogni" | Il nome finisce al primo separatore |
| "…A PARTIRE DALLE 9" nel titolo | La "a" faceva trovare anche la Sala A: stanza non scelta | Vince la parola che distingue la stanza |
| Registro di una giornata | Data non letta; il riepilogo accanto preso per dati | Data sopra la tabella; tabellina oltre una colonna vuota ignorata |
| "?D.SSA … BLOCCA", "IL DOTTORE ANNULLA" | Diventavano pazienti | Note al posto del paziente; "annulla", "disdice" fanno disdetto |
| "DI NARDO", nomi fra parentesi, email con uno spazio | Cognome "Di", nome "Nardo"; parentesi nel nome; email tolta | Particella con il cognome; parentesi nelle note; spazio tolto |
| "ROSSETTI" e "MARCO ROSSETTI" | Due medici | Stesso cognome, un nome solo: un medico |
| "Sost, protesi +pessi" e "Sostituzione protesi con pessi" | Due prestazioni | Abbreviazioni sciolte prima del confronto |
| Sala occupata alla stessa ora, stanza non indicata | La riga restava fuori, solo nell'Excel degli scarti | Va fra i da confermare, con i suoi dati |
| Nome del file e riepilogo nel titolo uniti | "Lippiello Data" preso per un medico | Le celle del titolo restano separate |
| Menu con la voce nuova | Andava a capo a 1366 pixel | Spaziature e ricerca più strette |

Diciottesimo giro, 1.10, le fasce di ogni turno (trovati provando con i calcoli a parte e
guardando la griglia nel browser):

| Difetto | Effetto | Correzione |
|---|---|---|
| Durata delle fasce come elenco obbligatorio con la prima scelta vuota | Il browser non avrebbe lasciato salvare il turno con *Come la struttura* | La prima scelta vale «0» |
| Righe fitte solo quando la misura delle righe cambia | Con un turno a fasce da 60 in una struttura da 30 le celle libere non coprivano le loro righe e la tabella si sfasava | La griglia a righe fitte vale per ogni turno con fasce proprie; ogni cella libera copre le sue righe |
| Appuntamenti presi prima delle fasce | Cambiare una nota a una visita che divideva una fascia con un'altra veniva rifiutato («fascia già occupata») | Modificando contano solo le fasce nuove; salvando il turno arriva l'avviso con quanti non stanno nelle fasce |
| Avviso dell'orario a metà fascia | Mancava se il medico scelto era assente quel giorno | Le fasce sono della stanza: l'avviso c'è sempre |
| Nome della prestazione nelle celle alte due righe | Con righe da 15 minuti ogni visita da 30 lo mostrava e allungava le righe: la griglia non era più in proporzione | Il nome compare solo dove c'è spazio (come prima); in una fascia corta medico e paziente su una riga |

Delle prove, non del programma: i giorni inventati mettevano due appuntamenti attivi alla
stessa ora nella stessa stanza, che il database non accetta (ora si saltano); nell'agenda del
medico della 1.9.1 «copre» poteva valere anche in una fascia dove comincia un altro
appuntamento, e lì la pagina mostrava comunque l'appuntamento (il confronto lo guarda solo
dove non comincia niente); la guida sullo schermo si leggeva dalla prima riga del fumetto,
che è il pulsante per chiudere (ora dal titolo).

Diciassettesimo giro, 1.9.1, l'email con qualsiasi casella (trovati rileggendo l'invio
della 1.9 per le caselle che non sono Gmail):

| Difetto | Effetto | Correzione |
|---|---|---|
| Spazi tolti da tutte le password | Gli spazi contano solo nella password per le app di Gmail: una password di casella con uno spazio dentro non sarebbe mai stata accettata | Spazi tolti solo per Gmail; per le altre solo quelli copiati prima e dopo |
| Server vuoto | Diventava da solo smtp.gmail.com, anche per una casella di un altro fornitore | Il server si propone secondo il tipo di casella; per un altro server senza nome, errore che lo chiede |
| Password non accettata | Il messaggio parlava sempre della password per le app di Gmail | Il consiglio giusto per Gmail, Microsoft e le altre caselle, con la risposta del server |
| SSL sulla porta 587, porta 465 senza SSL, certificato di un altro nome | Errori tecnici («WRONG_VERSION_NUMBER», «timed out»), riprovati per ore | Il messaggio dice cosa scegliere; quelli da correggere si fermano subito; salvando, un avviso |
| Server della rete interna senza password | «Email: da configurare» e la prova spenta finché non si scriveva una password | La spunta *Il server non chiede la password* |
| Nome utente diverso dall'indirizzo (servizi di invio) | Non si poteva entrare: si usava sempre l'indirizzo | Il campo *Nome utente per entrare nel server* |

Delle prove, non del programma: `prove_icone_animate.py` nella versione animata può non
trovare le icone se gira mentre la stessa macchina fa anche le prove nel browser dell'altra
versione (il lettore delle animazioni non fa in tempo a partire): da sola, o dopo le altre,
passa.

Sedicesimo giro, 1.9, Dove si fa (trovati provando la ricerca sul database vero, letto senza
copiarlo, e sulla pagina nel browser):

| Difetto | Effetto | Correzione |
|---|---|---|
| «nei» (le macchie della pelle) è anche una preposizione | La ricerca «nei» non trovava la mappatura dei nei | Se restano solo parole vuote, si cercano quelle |
| Parole di quattro lettere al plurale | «rx mani» non trovava *Radiografia mano*, «eco reni» non trovava *Ecografia renale* | Per le parole di quattro lettere vale anche il singolare o il plurale; reni e rene anche come renale |
| Nomi con il trattino nel database | «rm lombare» e «lombosacrale» non trovavano *RM rachide lombo-sacrale* | Le parole con il trattino valgono anche unite; lombare vale anche lombo |
| «cardiologo» | Prima *Riabilitazione cardiologica*, poi la visita | Chi scrive uno specialista trova per prima la visita |
| Recapiti nel foglio *Strutture* di una versione nuova del file | Avrebbero preso il posto di quelli corretti a mano nel programma | Il foglio riempie solo i recapiti che mancano |
| Tema scuro generato da `stile.css` | La riga colorata a sinistra delle strutture e il bordo tratteggiato di «da confermare» sparivano (il tema scuro riscrive il bordo intero) | Il colore della struttura è un'ombra interna, il bordo si scrive per parti |
| Avviso «Segnato…» al centro dello schermo | Con la scheda aperta finiva sotto la scheda | Al centro della parte libera della pagina |
| Testo con il paziente scelto | «WhatsApp ed email vanno a lui» anche per una paziente | «partono verso i suoi recapiti» |
| Guida sullo schermo della pagina | Sul gestionale vero la scheda della struttura non è aperta: i passi della scheda finivano al centro | La guida apre da sola la scheda della prima struttura |
| «Cosa si fa qui» nella scheda di una struttura | Un clic su una branca mostrava le prestazioni di tutte le strutture | Le prestazioni di quella struttura (filtro *Solo le prestazioni di…*, che si toglie) |

Delle prove, non del programma: una cercava il testo della correzione dove il programma
mette in grassetto la parola corretta; un'altra leggeva come una riga sola il testo di un
riquadro a colonne flessibili (il browser lo dà a righe); nella versione animata una misura
della scheda veniva presa mentre la scheda stava ancora entrando da destra (ora si aspetta
la fine del movimento).

Quindicesimo giro, 1.8, turni del personale e tendine (trovati provando, nel browser e con
le prove nuove):

| Difetto | Effetto | Correzione |
|---|---|---|
| Nella versione animata le animazioni con `fill-mode: both` creano contesti di sovrapposizione | La tendina *Stampa e scarica* restava in parte sotto la nota del giorno e la griglia | La barra ha il suo piano (`z-index` 40), le notifiche scendono a 30; una prova controlla con `elementFromPoint` |
| Il periodo della richiesta letto con `data_da(x, None)` | Senza periodo valeva *oggi*: la risposta ridisegnava le celle del giorno sbagliato | Lettura propria, che senza data dà «nessun periodo» |
| Classi degli avvisi dei turni con nomi già usati (`avviso`, `testo-avviso`) | Testo degli avvisi color ambra su fondo scuro | Nomi propri (`livello-…`, `parole-avviso`) |
| Il punto «al lavoro adesso» chiamato `adesso` | Nell'animata prendeva lo stile della linea rossa dell'agenda | `al-lavoro` |
| Ore del contratto «37,5» | Lette come 37 ore e 5 minuti | Decimali e ore:minuti distinti |
| Tutto il mese a 1366 pixel | Le colonne si allargavano sul contenuto e i totali uscivano a destra | Larghezze fisse delle colonne; lo spazio in più va diviso solo sugli schermi larghi |
| Copertura del mese «M2 N1 P2» su una riga | Tagliata nelle colonne strette, e in ordine alfabetico | Una riga per turno, nell'ordine dei tipi (M, P, N) |
| Orario scritto a mano nella cella stretta del mese | «8–12:30» usciva dalla cella | Su due righe, inizio e fine |
| Riposi e assenze nella vista del giorno sopra la riga delle ore | Coprivano la notte cominciata il giorno prima | Accanto al nome |
| Medico con turno e ambulatorio alla stessa ora | La barra del turno nascondeva l'ambulatorio | Ambulatorio in una striscia sotto il turno |
| L'esempio di cognome con «De» dell'importazione, scritto alla 1.7 al posto dei frammenti veri | Coincideva con un nome di un'agenda vera arrivata dopo | «DE FITTIZI TERESA»; il controllo dei dati veri prima della consegna legge anche quell'agenda |

Due rossi erano delle prove: una nuova prova dei festivi non sapeva che San Francesco
(4 ottobre) è di nuovo festa nazionale dal 2026, e un'altra cercava `<b>` in una pagina
dove `<b>` c'è per davvero (i codici della legenda).

Altri due, sempre delle prove e non del programma: `prove2.py` usava una porta fissa (5099),
e con le due cartelle provate insieme ogni tanto una trovava la porta già presa (ora la
sceglie il sistema); `prove_guida_browser.py`, nell'animata, quando Playwright rifaceva un
clic su un pulsante che entrava muovendosi lo portava in cima alla finestra e lasciava lì
il mouse, sopra il menu: dalla 1.8 in quel punto c'è *Segreteria*, la tendina si apriva e
copriva il pulsante della guida successiva (ora il mouse si sposta lontano dal menu prima
di ogni guida).

Quattordicesimo giro, 1.7, codice fiscale e passaggio di consegne:

| Difetto | Effetto | Correzione |
|---|---|---|
| Risposta del controllo del codice fiscale arrivata dopo un'altra modifica | Cancellato il codice e scritta subito la data, la risposta ancora in viaggio la riscriveva con quella del codice | Vale solo la risposta all'ultima modifica; data, sesso e luogo messi dal codice si aggiornano solo se nessuno li ha cambiati |
| Suggerimenti del luogo per «nap» | Anche Arena Po: le lettere si cercavano anche a cavallo di due parole | Si cerca l'inizio delle parole del nome; la provincia solo se il nome non dà niente |
| Nomi dei comuni dall'elenco ufficiale | «San Giorgio A Cremano», numeri romani minuscoli | Articoli e preposizioni minuscoli, numeri romani maiuscoli, come nei documenti |
| Prova d'invio di un'email automatica | Con il paziente finto della prova si fermava: gli mancavano sesso e luogo di nascita | Il paziente finto ha tutti i campi, e i segnaposto li leggono con prudenza |
| Esempi presi dalle agende vere nei commenti e nelle prove dell'importazione (dalla 1.4.1) | Un nome di battesimo raro, uno scritto male e un cognome dei file veri, anche se con i cognomi cambiati | Nomi inventati al loro posto; `strumenti/cerca_dati_veri.py` confronta i file veri con tutto il progetto prima di consegnare |
| Costruzione in un Windows finto nuovo | Con Python 3.14.8 `CREA_EXE.bat` si fermava creando l'ambiente isolato: Wine 9 non ha la funzione `CopyFile2`, che Python usa per copiare i file | `strumenti/wine/prepara.sh` la toglie al Python del Windows finto (sul PC della clinica non cambia niente) |

Della prova, non del programma: `prove_funzioni.py` generava codici fiscali con giorni
che non esistono, che ora giustamente non passano; `prove_15.py` voleva lo schema 7; le
prove nel browser, dopo un clic su *Salva*, leggevano la pagina senza aspettare quella
nuova (a volte trovavano la vecchia: ora aspettano la navigazione); le prove più vecchie
scrivevano in `/tmp`, che su Windows non c'è (ora nella cartella temporanea del sistema,
diversa per ogni giro di `tutte_le_prove.py`: le due versioni si provano anche insieme).

Tredicesimo giro, 1.6, provando «Aggiorna adesso» per intero sull'eseguibile:

| Difetto | Effetto | Correzione |
|---|---|---|
| Gestionale riaperto dal Setup di «Aggiorna adesso» | Ereditava le variabili interne dell'eseguibile a file unico (PyInstaller) e si fermava con *"Security validation failure: invalid originating onefile parent process"*: aggiornato, ma da riaprire a mano. Le prove senza eseguibile non potevano vederlo | Il Setup parte con l'ambiente pulito (`ambiente_pulito`), come da un doppio clic sull'icona; prova in `prove_16.py` e aggiornamento rifatto per intero |
| Setup appena installato | All'avvio della versione nuova era ancora aperto e non si poteva cancellare: restava nella cartella degli aggiornamenti | Si riprova a ogni giro del controllo |
| Indirizzo cambiato mentre un controllo è in corso | Il controllo del nuovo indirizzo non partiva: restava il risultato del vecchio | Il controllo chiesto dalla pagina aspetta quello in corso e poi parte |
| Pagina Aggiornamenti composta proprio mentre il controllo finisce | Visto una volta nel browser: la versione nuova risultava «non ancora scaricata» quando era già pronta, e la pagina non si aggiornava più | La pagina, la notifica e `stato.json` leggono lo stato una volta sola; una prova riproduce il momento esatto |
| Indirizzo `https://github.com/../x` | Accettato, diventava un indirizzo senza senso | Utente e progetto devono cominciare con una lettera o una cifra |
| *Controlla adesso*, o un indirizzo nuovo, mentre gira il controllo delle sei ore (con l'indirizzo predefinito succede davvero) | Fra i due controlli la pagina vedeva per un attimo «finito»: si ricaricava con il risultato del primo e non seguiva più il secondo | *Controllo in corso* resta acceso finché un controllo aspetta il suo turno; una prova ferma il secondo proprio in quel momento |
| Progetto GitHub senza versioni pubblicate | La pagina diceva solo «pubblicata senza quel file, oppure l'indirizzo è sbagliato» | Dice anche che lì non è stata ancora pubblicata nessuna versione |

Della prova, non del programma: lo script che allinea le due cartelle, rilanciato, aveva
scritto due volte la riga `[Run]` nuova nell'`installer.iss` dell'animata (il gestionale
sarebbe ripartito due volte: ora una prova conta le righe), e il Setup finto delle prove,
generato un byte alla volta, rendeva la prova lunga minuti.

Dodicesimo giro, 1.4.6, la seconda parte della stessa revisione: sette segnalazioni, il
modulo comune e il WAL. Anche qui ognuna riprodotta prima di toccare il codice, in
`prove_146.py`.

| Difetto | Effetto | Correzione |
|---|---|---|
| Moduli mandati da un'altra pagina aperta nello stesso browser | Un sito qualsiasi poteva cambiare le impostazioni o eliminare appuntamenti (gli indirizzi sono numeri in fila); provato in Chromium con un modulo, con `fetch` e con una cornice isolata. Con il DNS rebinding poteva anche leggere le pagine | Solo indirizzi `127.0.0.1` e `localhost`; moduli solo dalle pagine del gestionale. La correzione proposta lasciava passare "Origin: null" e ogni porta del PC |
| Importazione, medici con lo stesso cognome | Un medico non più attivo si prendeva gli appuntamenti dell'omonimo attivo; con due attivi se ne sceglieva uno in silenzio | Prima il nome intero, poi cognome e iniziale, poi il cognome; gli attivi prima; due attivi: si sceglie il primo e l'anteprima lo dice. La correzione proposta, con due attivi, creava un terzo medico |
| Email dell'agenda e del riepilogo del medico | Il limite di 1800 caratteri era sul testo prima della codifica: l'indirizzo arrivava a 3000 caratteri, oltre quello che Outlook apre; l'agenda si tagliava a metà riga | Limite sull'indirizzo codificato (`MASSIMO_MAILTO`), taglio all'ultima riga intera, una funzione sola per le due email |
| File Excel scaricati | Planning, incassi e riepiloghi, con nomi e telefoni, restavano nella cartella temporanea di Windows | Nascono in memoria |
| Suggerimenti dei pazienti mentre si scrive | Senza "no-store": nomi e telefoni restavano nella cache del browser. Le funzioni di servizio erano copiate in dieci file e questa copia si era allontanata dalle altre | `comune.py`, una copia sola |
| Chirurghi assenti | In ordine di inserimento, e compariva anche chi non è più attivo | In ordine di cognome, solo gli attivi |
| Eliminazione di un turno | Nessun avviso degli appuntamenti già presi in quel turno, che restano fuori turno; eliminare invece di chiudere cambia le ore di turno dei mesi passati | Avviso con il numero; la pagina del turno e la guida indicano "Fino al" |
| `{Paziente}` o `{DATA}` nei moduli e nei messaggi | Restavano scritti così (Word mette la maiuscola a inizio frase) | Maiuscole o minuscole, vale lo stesso segnaposto |

Non vere: la data di un modulo non può uscire dal calendario (le date degli appuntamenti
stanno fra il 1900 e il 2100); i nomi nelle istruzioni di aggiornamento del database sono
costanti del programma; il tempo d'attesa di SQLite non è basso ma di 5 secondi, e il WAL
avrebbe tolto le ultime modifiche alle copie di `BACKUP.bat` (vedi *Tre scelte volute*).
`{recapito}` e il nome in maiuscolo nei moduli erano già stati valutati al giro prima.

Undicesimo giro, 1.4.5, da una revisione esterna del codice (27/09/2026). Venti
segnalazioni, ognuna riprodotta con una prova prima di toccare il codice: dodici vere, tre
vere in parte, cinque non vere; della sesta è vera solo la seconda metà (un limite a 26
colonne nell'Excel delle statistiche, che ne ha al massimo sette: sistemato comunque).
`prove_145.py` le contiene tutte.

| Difetto | Effetto | Correzione |
|---|---|---|
| Importazione, tre righe alla stessa ora nella stessa stanza | La terza risultava nuova in anteprima e al momento di scrivere finiva fra gli scartati, senza diventare un appunto | Ogni riga si confronta con l'ultima entrata, non con la riga prima |
| Importazione, stanza occupata fra anteprima e importazione | La riga finiva fra gli scartati anche con "le righe in conflitto diventano appunti" | Diventa un appunto, come i conflitti visti in anteprima |
| Importazione, "ROSSETTI" e "MARCO ROSSETTI" | Un medico solo, ma se era in due stanze alla stessa ora l'avviso non compariva | Le righe dei nomi riuniti puntano al medico che resta |
| Importazione, importi | Accettati fino a un milione, il modulo fino a centomila: l'appuntamento importato non si salvava più | Un limite solo per tutti (`MASSIMO_IMPORTO`) |
| Importazione, "Testo Unicode" di Excel e CSV del Mac | Errore 500 al caricamento | UTF-16 riconosciuto dal BOM; gli a capo li legge il modulo csv; un file illeggibile dà un messaggio |
| Serie di appuntamenti | Degenza e notti non copiate (dalla 1.4.3 non stanno più fra i campi in più): letti contati solo per il primo | Copiate; la checklist no, ogni intervento ha la sua |
| Stanza con appuntamenti futuri tutti disdetti | Non si poteva disattivare | Contano solo gli attivi |
| Assenza o chiusura da oggi | L'elenco da spostare contava anche gli appuntamenti di stamattina già passati, lo spostamento in blocco no | Tutti e due da adesso in poi; quelli passati restano nella chiusura della giornata |
| Settimana del medico | Le mezz'ore dentro un intervento lungo comparivano "libero", con il link per prenotare | Occupate, come nella griglia del giorno |
| Prenotazione senza scegliere dall'elenco | Accenti, apostrofo curvo del telefonino o il secondo telefono creavano un doppione del paziente; un "telefono" senza cifre ("non ha") agganciava la scheda di un altro paziente con lo stesso cognome e senza telefono | Stesso confronto della ricerca, su tutti e due i telefoni; conta solo un numero di almeno sei cifre |
| Telefono di due cifre in prenotazione e in lista d'attesa | Accettato, poi la scheda del paziente non si salvava più | Almeno sei cifre, come nella scheda |
| Importo 0 (gratuito) | "Da incassare" in Oggi e in Cassa | Escluso; senza importo resta, finché non si sa |
| Statistiche con più strutture | Pazienti nuovi e provenienza erano di tutte le strutture | Quelli con un appuntamento nelle stanze della struttura; con una sola, tutti |
| Eliminazione di un appuntamento, impostazioni | Scrivevano senza il lucchetto dei salvataggi | Sotto il lucchetto, come il resto |
| Più appunti messi in agenda insieme | Se scattava il vincolo del database, errore 500 | Messaggio, e nessun appuntamento a metà |

Quelle non vere sono fissate da prove, perché nessuno le "corregga": il ritorno dopo un
paziente nuovo è già sempre interno; nel testo dei messaggi la sostituzione "a vuoto"
segnalata non esiste, e la lista proposta al suo posto lascerebbe " ." e ".." nei testi
personalizzati; la degenza fuori dalle sale operatorie è voluta (endoscopia, e il letto è
della struttura, non della stanza): toglierla perderebbe un dato visibile e farebbe
risultare liberi dei letti occupati; `{recapito}` non fa parte dei segnaposto dei moduli
e, come ogni segnaposto sconosciuto, resta visibile; un orario rovinato il modulo non lo
accetta e la griglia lo regge; l'ultima fascia finisce entro mezzanotte, e la modifica
proposta ne aggiungerebbe una che la supera. Le correzioni proposte per messaggi, degenza
e ultima fascia, applicate a una copia, fanno fallire tre prove su sei.

Decimo giro, 1.4.4, menu e guida:

| Difetto | Effetto | Correzione |
|---|---|---|
| La guida "stampa" aveva lo stesso indirizzo della guida da stampare | L'articolo non si apriva | Rinominata; una prova impedisce che ricapiti |
| Tendina chiusa con Esc | Spostando il mouse si riapriva | Resta chiusa finché mouse e tastiera non escono dal gruppo |
| Durante la guida | Le notifiche restavano sopra l'ombra | Nascoste finché la guida è aperta |
| Pagine della guida | Prendevano il bordo giallo di un riquadro con lo stesso nome | Nome proprio |

Nono giro, 1.4.3, sala operatoria e pagina Oggi:

| Difetto | Effetto | Correzione |
|---|---|---|
| Degenza fra i campi in più della prestazione | Non si potevano contare i letti | Campo vero dell'appuntamento; l'aggiornamento sposta i valori già importati |
| Notifiche: si guardavano solo le prime quattro | Chiuse quelle, le altre non comparivano più | Prima si tolgono le già chiuse, poi le quattro, errori per primi |
| Opzioni della stanza con un attributo in più | La prova sulla stanza disattivata non la trovava più (era la prova) | Confronto che ammette altri attributi |
| Menu con Oggi e Sala | Andava a capo a 1366 pixel | "Lista d'attesa" diventa *Attesa*, "Stanze, medici e turni" *Anagrafiche* (il nome intero resta passandoci sopra) |
| Incasso di oggi nel tema scuro | Cifra blu su fondo scuro, poco leggibile | Aggiunta alle correzioni del tema |

Anche qui una parte dei rossi era della prova: un conteggio atteso sbagliato (un
pagamento annullato torna da incassare), la parola "arriva" cercata nella pagina dove
compare nel testo d'esempio del campo, un conflitto messo su un appuntamento già
spostato, nel browser l'attesa di una pagina che non aveva ancora cominciato a caricarsi,
il database dimostrativo con lo stato del giro precedente, e nella campagna un'invariante
"nessuna sovrapposizione" violata apposta da un'altra parte della campagna stessa.

In una campagna generativa, e in generale nelle prove, una parte dei rossi è della prova e
non del programma: in questi giri è successo più volte, e va sempre isolato prima di
toccare il codice. Nel quinto giro tre rossi su cinque erano della prova: un apostrofo
cercato nell'HTML dove compare come `&#39;`, la misura del logo letta dall'immagine invece
che dall'ancoraggio nel foglio, i bordi sfumati del JPG.

Giro della 1.11 (novembre 2026, con Claude Code): una revisione del codice per parti
(agenda, pazienti, importazione, messaggi, turni del personale), uno studio dei guasti per
l'autoriparazione e, per ogni difetto, una riproduzione fatta da un controllo indipendente
prima di correggerlo. Ogni correzione ha la sua prova in `prove_111.py` (o in
`prove_autoriparazione.py`), e le prove sono state lanciate anche sul codice della 1.10:
falliscono, cioè il difetto c'era davvero.

| Difetto | Effetto | Correzione |
|---|---|---|
| Ripristino dalle impostazioni con il database rovinato | Si fermava: la copia di sicurezza del database attuale non passava il controllo, proprio quando serviva ripristinare | Il database rovinato si copia così com'è fra i danneggiati e il ripristino va avanti |
| Riga `versione_schema` mancante | Le migrazioni vecchie si rifacevano e ogni *Confermato* tornava *Prenotato* | La versione si ricava da tabelle e colonne, e la riga si riscrive |
| Orologio del PC indietro | La copia appena fatta era la più vecchia e la rotazione la cancellava subito, ogni ora, senza dire niente | La copia appena fatta non si cancella mai; la pagina dice che l'orologio è indietro |
| Copia che non si scrive (disco pieno, chiavetta tolta) | Restava il suo `.parziale`, uno in più a ogni tentativo | Il `.parziale` si toglie sempre; all'avvio si tolgono quelli rimasti |
| Copie della cartella accanto al database | Con un'altra cartella scelta non si vedevano (le *prima della versione*, per esempio) | La pagina mostra e rimette le copie di tutte e due le cartelle |
| Porta 5000 occupata, o riservata da Windows | Il browser si apriva su una pagina morta; due copie del programma potevano servire la stessa porta | Un gestionale solo (lucchetto), il server lega la porta prima di aprire il browser, porta di riserva |
| Messaggio in attesa di riprovare, paziente cambiato | L'indirizzo di prima riceveva la preparazione con il nome e la prestazione del paziente nuovo | Il messaggio si annulla e si rimette in coda per il paziente e il recapito di adesso (anche i promemoria) |
| Promemoria per il giorno di prima | Spostato l'appuntamento, Conferme diceva «inviato» e toglieva *Manda* | Conta solo il promemoria del giorno dell'appuntamento |
| Disdetto rimesso in agenda con un clic | L'email annullata quando era disdetto non ripartiva più | Rimesso attivo, riprende le sue email automatiche |
| Password della casella con lettere accentate o € | Ogni email si fermava con «errore inatteso: ascii codec» | Accesso in UTF-8 (AUTH PLAIN); se il server non lo offre, l'errore dice cosa correggere |
| Email di un appuntamento poi eliminato | Non contava più: la stessa email partiva una seconda volta | Conta anche senza appuntamento |
| Modifica di un appuntamento di una serie | Ripartiva l'email automatica, che per la serie deve essere una | Una per regola e paziente in tutta la serie |
| Indirizzo del paziente con una lettera accentata | La colpa andava alle impostazioni dell'accesso | L'errore dice che l'indirizzo va corretto nella scheda del paziente |
| Stanza disattivata con i suoi turni | Prima disponibilità, Sposta, spostamento in blocco e agenda del medico la proponevano: l'appuntamento spariva dalla griglia | Non si propone e non si sceglie; i turni restano per le statistiche |
| Anno fuori calendario nel modulo | 0026 (anno a due cifre) si salvava invisibile; 31/12/9999 dava un errore del server | Accettati solo dal 2000 al 2100, anche nel campo della data |
| Sostituzione di un giorno | Il turno del medico sostituito non si salvava più (fasce, *Fino al*) | La sovrapposizione con la sostituzione nel giorno della sua assenza non conta |
| Fasce intere, modificando | Si perdonavano tutte le fasce dell'altro appuntamento, non solo quelle già divise | Solo le fasce già divise |
| Fasce intere, prima del turno | Un appuntamento iniziato prima del turno e finito in una fascia occupata passava o no secondo l'ordine | Conta il turno a fasce che l'appuntamento tocca |
| Unione di due schede | Il cellulare dell'altra scheda si perdeva | I numeri in ordine, senza doppioni; quelli in più nelle note |
| Codice fiscale calcolato e omocodia | La scheda giusta veniva scartata e nasceva un doppione | Confronto senza le lettere dell'omocodia |
| Paziente scelto e poi cambiato | Con nome e data di nascita di un altro, la scheda scelta veniva sovrascritta | È un'altra persona: la scheda scelta resta |
| Importazione: orari scritti come numeri (9,30 = 9,3) | Righe scartate per «manca l'ora»; un'agenda ogni 20 minuti non si importava | Le cifre dopo la virgola sono i minuti |
| Importazione: anno di nascita a due cifre | Nati dal 1927 al 1969 diventavano del 2065 e la data si toglieva | La data più recente non nel futuro, con un avviso dal 2000 |
| Importazione: stanza nuova con il nome lungo | Dalla seconda importazione, errore e niente importato | Il nome tagliato a 60 caratteri si ritrova; nessuna stanza doppia |
| Importazione: la stessa sala con maiuscole diverse | Due stanze, e due appuntamenti alla stessa ora entravano tutti e due | Una stanza sola, con il conflitto |
| Importazione: una riga disdetta | Occupava la stanza: la prenotazione vera alla stessa ora finiva fra i da confermare | Le righe disdette non occupano e non si duplicano reimportando |
| Importazione: oltre 20.030 righe | Il file si troncava senza dirlo | L'anteprima e la pagina finale lo dicono |
| Importazione: «Dott. Galasso» nella colonna del medico | Nasceva un medico nuovo «Galasso Dott.» | Il titolo si toglie (anche «D.SSA») |
| Importazione: durata come orario, o «INF» | 0:45 non si leggeva; «INF» dava un errore del server | Si legge come ore e minuti; quello che non si legge si segnala |
| Importazione rifatta | Le stesse righe in conflitto diventavano ogni volta un da confermare nuovo | Non si aggiungono di nuovo; quelle entrate in agenda chiudono il loro |
| Importazione della rubrica: la stessa persona su due righe | I dati della seconda riga si perdevano | La seconda riga completa la scheda |
| Turni: Annulla dopo aver tolto i turni di chi non è più in servizio | Annulla si rifiutava, e in un blocco misto non tornava niente (anche i turni dei colleghi in servizio) | Annulla rimette i turni com'erano; le sovrapposizioni restano rifiutate |
| Turni: filtro per area | Una cella che sembrava vuota sostituiva il turno nascosto di un'altra area (con la sua nota); il turno nuovo restava invisibile | Si cambia solo quello che si vede; il turno nuovo prende l'area del filtro |
| Turni: Ctrl+Z mentre si scrive un codice, o mentre si salva | Annullava la modifica di prima e il codice scritto si salvava lo stesso | Ctrl+Z lascia perdere il codice in scrittura; la modifica da annullare si sceglie in coda |
| Autoriparazione: pagina di una tabella rimasta fuori dall'albero (corrente saltata) | Si riparava dicendo «senza perdere niente», e le righe più recenti sparivano | Una pagina «mai usata» con delle righe sono righe perse: si rimette la copia e si dice da che ora ricontrollare |
| Autoriparazione: copia da rimettere sparita nel frattempo | Si creava vuota e andava al posto del database | Le copie si aprono in sola lettura e si controllano prima; una copia che non c'è ferma tutto |
| Autoriparazione: errore «malformed» di un indice che non corrisponde ai dati | Il controllo veloce diceva «integro» e non si riparava | Dopo un errore «malformed» il custode fa il controllo completo |
| Autoriparazione: programma occupato (salvataggi in coda, riparazione lunga) | Il secondo clic lo chiudeva dopo mezzo minuto come se fosse bloccato | Il custode batte in gestionale.pid: chi batte si aspetta (2 minuti e mezzo), chi non batte da 90 secondi si chiude |
| Autoriparazione: chiusura con taskkill /T | Avrebbe chiuso anche il browser aperto dal gestionale (suo figlio) | Si chiude solo il processo (anche nel Setup e in FERMA.bat) |
| FERMA.bat chiudeva chi ascolta sulla porta 5000 | Con il gestionale su una porta di riserva chiudeva un altro programma | Chiude Gestionale.exe per nome |
| Copia di sicurezza con la data nel futuro (orologio avanti) | Fermava le copie recenti, veniva rimessa al posto di una buona, l'avviso dell'orologio nascondeva «Backup non riuscito» | Per ultima nella scelta, non conta come l'ultima, gli avvisi si sommano |
| Ripristino con la cartella scelta irraggiungibile | Rifiutato, anche delle copie accanto al database | La copia di prima del ripristino va accanto al database |
| Avvio con la cartella delle copie su un NAS spento | L'avvio aspettava la risposta della rete | All'avvio si guarda solo la cartella accanto al database |
| Riavvio da solo non riuscito | Il programma restava aperto senza il lucchetto: un secondo clic apriva un altro gestionale sullo stesso database | Il lucchetto torna al programma |
| Processo riconosciuto dal solo nome | «Gestionale.exe» può essere un altro programma; un numero di processo riusato | Percorso intero e ora di avvio del processo |
| Pagine dentro la cornice di un altro sito | Un sito ostile con la cornice trasparente sopra un pulsante esca faceva cliccare «Disdetto» | Nessuna pagina si mostra in una cornice (`X-Frame-Options`, `frame-ancestors`) |
| Dove si fa con più strutture | Ogni paziente indirizzato finiva nel registro della prima struttura | La struttura della pagina va nella richiesta |
| Nota con un carattere di controllo (incollata da Word) | L'Excel del planning e il riepilogo del mese davano un errore del server finché nessuno trovava la nota | La nota si pulisce al salvataggio; le celle di tutti gli Excel ripuliscono anche le note vecchie |
| Documento oltre il massimo | Rispondeva «405 Method Not Allowed» invece del messaggio | Si torna alla scheda del paziente con il messaggio |
| Dove si fa: «ecografia dell'addome», «rx dell'anca» | Zero risultati: «dell'» non era fra le parole vuote | Aggiunte le parole con l'apostrofo |
| Richieste JSON di forma inattesa | Errore del server (solo a mano) | Un JSON che non è un dizionario non ha campi |
| Controllo degli aggiornamenti: «il certificato del sito degli aggiornamenti non è valido» (1.9 alla clinica) | Windows non aveva ancora la radice nuova di GitHub (la aggiunge solo quando la incontra con Edge); Python usa l'elenco di Windows così com'è | L'elenco Mozilla (certifi) dentro il programma, più il file `certificati.pem` accanto al database; il motivo spiegato e il collegamento per il Setup a mano |
| Turni di notte nelle notti del cambio dell'ora (trovato dalla revisione della 1.11) | Contavano 10 ore sia a marzo sia a ottobre, anche nell'Excel e nei riposi | Dalla 1.12.1 contano le ore passate davvero (9 e 11): `calendario.minuti_veri`, con la regola europea scritta nel programma |
| Due codici dei turni scritti di seguito senza aspettare («M» e subito «P») | «Nessun turno ha il codice MP» | Dalla 1.12.1 si separano: vale il codice più lungo con cui comincia il testo, le lettere dopo ricominciano sul giorno seguente |
| `backup\danneggiati` cresceva senza limite | I file rovinati messi da parte non si toglievano mai, nemmeno dopo anni | Dalla 1.12.1 *Controllo del programma* dice quanto occupano e li svuota su richiesta, solo quelli da più di 90 giorni |
| Prove sul Windows di GitHub (1.12.1) | `pid_vero` usava `wmic`, che non c'è più; una prova voleva zero certificati di sistema; una porta chiusa sembrava un sito che non risponde; gli appunti con a capo CRLF | Processi letti con Toolhelp (`ctypes`); la prova conta che il programma abbia più certificati del sistema; 5 secondi di attesa per la porta chiusa; a capo normalizzati nel confronto |
| Riepilogo live poco chiaro (segnalato da Giovanni l'8 novembre 2026) | Otto numeri che non sommavano al totale, «in ritardo» solo per tre ore, il medico scritto due volte, «libera fino alle» senza dire perché, sessanta mezze giornate in una lista, le notifiche sopra le stanze | Dalla 1.12.2: quattro gruppi che sommano, una frase in cima, la linea del tempo con turni e visite, le mezze giornate in una tabellina, niente notifiche su quella pagina |
| Nessun riepilogo «non live» (richiesta di Giovanni dell'8 novembre 2026) | Per sapere com'era andata una settimana o un mese bisognava mettere insieme statistiche, pianificazione e agende | Dalla 1.12.2 *Ambulatori → Riepilogo del periodo*: ore di turno e occupate, conti e mezze giornate libere per stanza, medico e giorno, in Excel e da stampare |
| Riepilogo del periodo, prima della pubblicazione (revisione della 1.12.2) | Un medico in due stanze nello stesso momento contava le ore doppie; le visite dopo la mezzanotte e le stanze disattivate sparivano; un festivo con un turno sembrava chiuso; due mesi interi con le frecce diventavano uno; «il 0%» | Ore del medico unite su tutte le stanze, la coda dopo la mezzanotte nel giorno dopo, le stanze disattivate con i loro appuntamenti, il festivo aperto se ha turni, le frecce sullo stesso numero di mesi, «lo 0%»; una prova contata a mano |
| Verifica indipendente della 1.12.3, prima della pubblicazione | Un turno di sala prima delle 8 o dopo le 20 spariva dalla settimana (il chirurgo «senza turno»); con due turni sovrapposti un intervento contava due volte; un giorno di sola sala aggiungeva una colonna alla matrice della direzione e una riga al riepilogo live; nella pagina del mese una chiusura con un intervento perdeva il motivo; altri testi e il telefono | Mezze giornate della sala da mezzanotte a mezzanotte; un intervento, un turno; la matrice e il live come prima; il motivo per primo; prova con tutti i casi limite, e ogni difetto rimesso apposta fa fallire una prova |
| Esportazioni della sala separate da quelle degli ambulatori (richieste di Giovanni, 9 novembre 2026) | La matrice della settimana e la programmazione del mese lasciavano fuori la sala operatoria, la sala non aveva un Excel e non c'era un file unico per giorno, settimana e mese | Dalla 1.12.3 la sala nella settimana e nel mese in pagina, e *Esportazioni in Excel*: giorno, settimana e mese per ambulatori, sala operatoria o tutto insieme in fogli separati; i conti e gli Excel classici degli ambulatori uguali a prima |
| Anteprima delle esportazioni della 1.12.3, stampate su A4 e guardate da nove revisori (10 novembre 2026) | Il planning della sala del giorno con titolo e legenda tagliati, su due pagine e con le righe da 15 minuti dell'endoscopia; fasce libere a strisce; grigio e azzurro uguali su carta; la testata di ogni pagina sopra il titolo (0,1 pollici di spazio); caratteri senza nome nei fogli di settimana e mese; «al 8» senza apostrofo; nel calendario righe senza data dopo un salto pagina; la sala del mese su due pagine; il totale tagliato dai bordi; orari attaccati al testo accanto; una data sola scritta come numero | 1.12.4: ognuna corretta con la sua prova in `prove_112.py` o `prove_112_excel.py`, che con il codice della 1.12.3 falliscono (dieci). Lasciati com'erano, da decidere: la stampa piccola dell'elenco del giorno e delle matrici (stanno in una pagina in larghezza) e il verde, che vuol dire appuntamento nel planning e libero nella matrice |
| Interventi e ambulatori per medico (richiesta di Giovanni, 10 novembre 2026) | Nei report la sala aveva un numero di interventi per mezza giornata, senza dire di quale chirurgo; non c'era un conto per medico degli appuntamenti e degli interventi; nell'agenda del giorno i chirurghi in sala senza il loro numero | 1.12.5: il foglio *Per medico* in ogni esportazione, il numero sotto ogni chirurgo nella sala della settimana e del mese, e nell'agenda; `b_per_medico` confronta il foglio con un conto fatto a parte sul database |
| Riepilogo del periodo della sala e statistiche nella dashboard (richiesta di Giovanni, 11 novembre 2026) | Il riepilogo del periodo contava solo gli ambulatori, e dalla dashboard non si arrivava alle statistiche | 1.12.6: `riepilogo_periodo(parte='sala')` con le stesse regole, la scheda *Sala operatoria* (pagina, Excel, JSON), il *Riepilogo del periodo* sotto `/riepilogo-live`, senza pazienti e senza uscite dalla dashboard; `p_periodo_sala` e le prove nel browser |
| Due «Statistiche» diverse (revisione della 1.12.6) | Il pulsante nuovo della dashboard si chiamava come la voce del menu *Statistiche*, che conta in un altro modo: per la stessa settimana numeri diversi | Il pulsante e la pagina si chiamano *Riepilogo del periodo*, come la pagina del menu Ambulatori con gli stessi numeri; un solo pulsante con quel nome; `p_periodo_sala` |
| Un collegamento fuori dalla dashboard nel modo schermo (revisione della 1.12.6) | La nota sotto le mezze giornate libere portava alla pianificazione anche con `?schermo=1`: dagli altri PC della rete il portiere la blocca | La nota c'è solo fuori dal modo schermo; `p_periodo_sala` e `prove_112_browser.py` controllano tutti i collegamenti della dashboard nel modo schermo |
| Frasi al plurale con una sala sola (revisione della 1.12.6) | «2 interventi in 1 sala», ma «Le sale sono state occupate», «nelle sale», titolo «Le sale»; e «ci sono 1 ora di interventi» dopo la mezzanotte | `PAROLE_UNA` al singolare con una sola stanza o sala; «c'è 1 ora», «c'è 1 minuto»; `p_periodo_parole_una_sala` |
| La Gmail nelle email ai pazienti (richiesta di Giovanni, 12 novembre 2026) | Le informative allegate e la firma delle email dicevano medicinamigliorenapolisrl@gmail.com, e le risposte dei pazienti andavano lì | 1.12.6: informative nuove con segreteria@clinicaposillipolongevity.it; all'avvio, una volta sola, `servizi.email_segreteria` cambia struttura, informative di prima (dall'impronta) e testi; `a_email_segreteria` |
| Plurale rimasto con una stanza sola (seconda revisione della 1.12.6) | «La stanza è stata occupata», ma «6 h di turno nelle stanze» e la nota «i turni dei medici nelle stanze»; nel riepilogo live «1 di 1 stanze», «Le stanze adesso», «nelle stanze» (questo già da prima) | `di_turno` in `PAROLE_UNA`, la nota con le parole della parte, il riepilogo live al singolare con una stanza; `p_periodo_parole_una_stanza`; `prove_installato.py` accetta «La sala» e «La stanza» |
| Riepilogo del periodo, seconda revisione (1.12.2) | I turni di una stanza disattivata contavano anche dopo lo spegnimento; la sola coda dopo la mezzanotte non la faceva comparire; una visita fino alle 24:00 lasciava una riga del medico a zero; un giorno chiuso con soli disdetti sembrava aperto; le prove dell'Excel avevano solo ore intere | Turni della stanza spenta fino al suo ultimo appuntamento; la coda la fa comparire; niente coda alle 24:00; i disdetti non aprono il giorno; Excel provato cella per cella con un terzo d'ora |
| La domanda «Eliminare…?» con l'apostrofo nel nome (1.12.7, 21/11/2026) | Con una persona del personale o un tariffario dal nome come «D'Esempio» la domanda non compariva e il modulo partiva lo stesso: la persona (se non aveva turni) o il tariffario si cancellavano subito. La causa: il nome entrava nel testo di JavaScript dentro l'attributo `onsubmit` con l'escape dell'HTML (`&#39;`), il browser rimetteva l'apostrofo e l'apostrofo chiudeva il testo. Lo stesso con una barra rovesciata o un a capo nel nome | Il testo della domanda passa da `tojson`, con l'attributo fra apici singoli, come già nella scheda di Anagrafiche; per i nomi normali la domanda è quella di prima. Le altre domande con valori dentro non possono rompersi (numeri, date, codici dei turni con sole lettere e cifre, testi fissi). Prove: `p_domanda_elimina` in `prove_18.py` e `e_domanda_elimina` in `prove_tariffari.py` (l'attributo letto come fa il browser deve essere `return confirm(<JSON>)` con il testo atteso, anche con nomi come «Esempio\uZ»), e nel browser `prove_18_browser.py` e `prove_tariffari_browser.py` («Elimina» fa la domanda, «Annulla» lascia la persona e il tariffario, «OK» li toglie); con i modelli di prima falliscono |
| Una prova di `prove_15.py` che falliva a caso (21/11/2026) | `i_thread` accende il thread degli invii, che resta acceso fino alla fine delle prove; l'area dell'indirizzo della segreteria (1.12.6), aggiunta dopo, a volte trovava la sua email già partita dal thread e `j_segreteria_ovunque` falliva. Un difetto della prova, non del programma | L'area della 1.12.6 spostata prima di quella del thread, che resta l'ultima (lo dice una nota nel file); le prove sono le stesse, 72. Dieci giri di fila tutti verdi; con mezzo secondo di attesa dopo la prenotazione l'ordine di prima fallisce, quello nuovo no |
| Tre prove nel browser senza `CHROMIUM` (21/11/2026) | `prove_sicurezza_browser.py`, `prove_animazioni.py` (solo nell'animata) e `strumenti/prova_aggiorna_adesso.py` aprivano Chromium senza `executable_path=os.environ.get('CHROMIUM')`, a differenza di tutte le altre prove e degli strumenti delle guide: in una sessione nel cloud dove la libreria Playwright di Python cerca un Chromium più nuovo di quello installato si fermavano dopo un secondo | Aprono Chromium come le altre; senza `CHROMIUM` (su Windows e in `prove.yml`) tutto resta come prima |
| La «cornice» di `prove_sicurezza_browser.py` che falliva a caso (21/11/2026) | Con le due cartelle provate insieme la prova a volte non vedeva la risposta 403 alla richiesta della cornice da un altro sito: il testo restava giusto, ma Playwright non vedeva né la richiesta né la risposta (6 giri su 14 sotto carico, con una copia della prova che registrava anche le richieste fallite). Chrome fa girare la cornice chiusa in una sandbox in un processo suo, e il modulo partiva appena la cornice era pronta, prima che Playwright la seguisse. Aspettare di più non bastava; e il primo modo di riprovare non serviva, perché riapriva lo stesso indirizzo con la stessa ancora e il browser restava nella stessa pagina, senza rifare l'attacco (lo ha trovato la revisione della 1.12.7). Un difetto della prova, non del programma | Il modulo della cornice parte dopo un secondo (14 giri su 14 sotto lo stesso carico), e senza il 403 visto la prova riprova fino a tre volte, ogni volta da un indirizzo nuovo, con lo stesso criterio di prima (testo uguale e risposta 403; se il testo cambia fallisce subito): con il primo tentativo perso apposta, il secondo rifà l'attacco e vede il 403. Con il controllo della provenienza tolto dal gestionale la prova è rossa, cornice compresa |
| La prova del thread di `prove_15.py` che falliva a caso (22/11/2026) | `i_thread` aspettava che l'email arrivasse al finto server di posta e subito controllava che nel database fosse «INVIATO»; il thread scrive lo stato un attimo dopo l'invio, e con il computer carico (le due cartelle provate insieme, più altri lavori) l'ha trovata ancora «IN_CORSO» una volta. Un difetto della prova, non del programma | La prova aspetta, fino a 10 secondi, sia l'email sia lo stato scritto; 5 giri di fila con sei processi che occupano il computer, tutti verdi |
| Accesso dagli altri PC, revisione dei tre revisori (22/11/2026, prima di consegnarlo) | Riprodotti uno per uno, prima di correggerli. Con le sole Anagrafiche, un'assenza o una chiusura mostravano nomi e telefoni degli appuntamenti da spostare (con una chiusura di un anno, tutti); con Agenda, Segreteria o Dove si fa anche solo da guardare la ricerca dei pazienti dava tutta l'anagrafica; senza la Cassa la stampa e l'Excel del giorno, l'elenco e la chiusura mostravano importi e convenzioni; dalla lista d'attesa e dagli appunti la Segreteria cambiava la scheda di un paziente; le Conferme davano 403 alla Segreteria; con la sola Cassa non si incassava con bonifico; chiunque sulla rete, provando nomi sempre nuovi, rendeva lenta per minuti la pagina «Aree e accessi» e riempiva il registro; un .xlsx di 189 KB portava il programma oltre 1 GB di memoria; un PC solo teneva occupati tutti i collegamenti della rete; il cookie valeva da qualsiasi PC; passavano password come «1234567890a» o «clinicaposillipo1»; 40 tentativi insieme ne facevano provare 8; le sessioni di un utente non avevano limite | Ognuna con la sua prova e il suo gemello in `prove_accessi.py` (le prove `z_…`) e un mutante che la fa cadere: lista solo con l'Agenda; ricerca senza i Pazienti solo a chi può prenotare (`RICERCA_PAZIENTI`); importi e convenzioni solo con la Cassa (`con_cassa` nell'Excel del giorno); `aggiorna=puo_cambiare('pazienti')` anche in lista d'attesa e appunti; stato per Agenda o Segreteria, promemoria anche per la Segreteria (`ANCHE_PER`); il modulo di incasso nella cassa del giorno; `Tentativi` con il limite per PC, il tetto alle voci, `bloccati()` in un passaggio, `prenota` sotto il lucchetto, la risposta subito a un PC bloccato; registro raggruppato e letto dal fondo; `controlla_excel_compresso` e Importa da Excel in sola lettura; 12 collegamenti per PC sulla rete; sessione legata al PC, al massimo 5 per utente; password con almeno 6 lettere, 4 diverse, non fatte solo di parole vietate. Statistiche e report: deciso nel secondo giro (riga sotto) |
| Accesso dagli altri PC, secondo giro della revisione (22/11/2026, i 14 problemi che il primo giro non aveva visto) | Nell'eseguibile, e con «python app.py», dopo la pagina «Aree e accessi», una richiesta del portiere o una da un altro PC ogni pagina rispondeva 500, anche sul PC della segreteria (il primo «from app import» di accessi.py caricava una seconda copia di app.py). Poi: la copia di ieri rimessa riportava indietro utenti, password e rete senza dirlo; le istruzioni del firewall dopo «Annulla» non aprivano niente (Windows crea regole di blocco); chi aveva solo i Pazienti vedeva cose da fare e lista d'attesa; da Dove si fa la ricerca dava l'anagrafica intera; con le sole Anagrafiche si cambiava il prezzo di listino; la checklist si spuntava in «solo guardare» con un messaggio falso; voci di «Scarica» e bottoni per salvare che portavano al 403 perdendo quello che si era scritto; gli appunti della Segreteria nella griglia di chi ha solo l'Agenda; spegnere la rete non faceva uscire; l'errore rosso della porta occupata restava per sempre; un utente rifiutato faceva rifare tutto il modulo; il rifiuto mandava a un percorso che nel menu non c'è | `accessi.installa(app, ses, LUCCHETTO, fabbrica)` e app.py registrato come «app» quando gira come «__main__»; prova sui sorgenti e programma vero come «__main__»; gli accessi non tornano indietro con una copia (`accessi-rete.json`, `rimetti`); comandi del firewall per programma (togli tutte le sue regole, poi la regola per la porta) e l'ultima richiesta da un altro PC; ogni pezzo di un'altra parte dietro la sua (`puo`, `puo_cambiare`, ricerca ridotta); i moduli che non si possono salvare segnati e spenti (`segna_moduli`, `gestionale.js`); spegnere = tutti fuori; pagina con quello che si era scritto, «Per l'assistenza», utenti chiusi. Statistiche e report: pazienti con Pazienti o Agenda, importi con la Cassa (predefinito deciso). Ognuna con la sua prova `z_nv_…` (o `y_come_l_eseguibile`) e il suo gemello, e un mutante su una copia |
| Il clic su «Stampa e scarica» coperto dalla tendina del menu (21/11/2026) | In `prove_112_browser.py`, nell'animata, una volta sola in tutti i giri del 21 novembre, la tendina «Ambulatori» del menu era aperta sopra il pulsante e il clic non arrivava (30 secondi e poi rosso). La causa l'ha trovata la revisione della 1.12.7, ed è della prova: nell'animata la tendina «Stampa e scarica» entra con un'animazione di 0,18 secondi, Playwright vede la voce «non ferma», fa scorrere la pagina per mostrarla e lascia il mouse in cima alla finestra; al clic dopo riporta la pagina in cima, il gruppo «Ambulatori» del menu finisce sotto il mouse fermo e apre la sua tendina sopra il pulsante. Nella normale, senza animazione, non succede | Prima di aprire «Stampa e scarica» la prova porta il mouse in un punto neutro della pagina, dove il menu non può finire, e controlla che nessuna tendina del menu sia aperta; se lo è, lo dice, con la tendina e il perché (mouse sopra, focus dentro o classe «aperto») |
| Wine non partiva più nelle sessioni nel cloud (21/11/2026) | Wine 9.0 di Ubuntu si chiudeva appena partito, con «free(): invalid pointer», se la variabile `TMPDIR` era impostata, anche a `/tmp`: nella sessione del 21 novembre lo era, il 1° novembre no. `strumenti/wine/costruisci.sh` finiva con un `crea_exe.log` vuoto | `strumenti/wine/ambiente.sh` toglie `TMPDIR` prima di usare Wine, che allora usa `/tmp` da solo |
| Pianificazione delle sale, revisione dei tre revisori (28/11/2026, prima di consegnarla) | Riprodotti uno per uno su una copia. Un giorno più alto di una pagina A3 (cataratte da 20 minuti in quattro sale, otto sale con otto chirurghi, interventi da 10 minuti) fermava il PDF del mese (LayoutError, «Qualcosa non è andato», anche nell'eseguibile e nel programma installato); la tendina «Stampa e scarica» della Sala e dei Posti letto finiva per metà sotto il menu a 1280 e 1024 px; nel modello vuoto la testata diceva il mese scaricato anche cambiando mese e anno; nel PDF le lettere che i caratteri non hanno (→ ≥ μ ₂) erano buchi; con una sala sola la riga 3 dell'Excel era tagliata; l'Excel stampato divideva i giorni fra due pagine; MEDICO cambiava ordine da un'ora all'altra (59 voci nel filtro per 26 gruppi); le Istruzioni dicevano «dopo le 20:00» per un intervento che finisce dopo; la licenza di ReportLab non c'era | Il giorno intero solo se ci sta (misurato), altrimenti diviso, e la riga più alta di una pagina divisa anche lei; la tendina spostata a destra del menu da `gestionale.js`; la testata del modello senza mese; `lettere_pdf` (un segno simile o «?», e il registro); la riga 3 alta quanto il testo; interruzioni di pagina alla fine dei giorni con la scala fissa; MEDICO in ordine alfabetico (da far vedere a Giovanni); la frase giusta, la stessa nel LEGGIMI; ReportLab e charset-normalizer in `static/icone/LICENZE.txt` e in `prove_installato.py`. Ogni correzione con la sua prova in `prove_report_sale.py` o `prove_tendine_browser.py` e il suo gemello, e ogni difetto rimesso apposta su una copia fa cadere la sua prova (18 mutanti, tutti presi). L'eseguibile costruito in Wine scarica il PDF di un mese con due giorni pieni (10 pagine A3, prima 500) e `prove_installato.py` controlla anche le licenze (76 su 76) |
| `prove_menu.py` che cadeva per la data (28/11/2026) | Nella verifica finale della pianificazione delle sale `prove_menu.py` dava 3 prove su 12 da sistemare, in tutte e due le cartelle e anche sul ramo `ccr-interfaccia` senza la pianificazione (d3fc35f). La prova apre le pagine della seconda struttura in un giorno che non è oggi (oggi più 9 giorni) e voleva quel giorno nel menu di ogni pagina, anche in quella del mese, che invece ha sempre per giorno il primo del mese (`viste.mese`): passava solo quando oggi più 9 era il 1° del mese, come il 22/11 (il 1° dicembre), il giorno in cui la prova è nata; gli altri giorni cadeva. Un difetto della prova, non del programma | `giorno_della_pagina`: per la pagina del mese la prova vuole il primo del mese, per le altre il giorno scelto, e controlla le voci con quel giorno. Provata con la data di oggi e con le date finte (freezegun) del 18, 22 e 30 novembre, del 25 dicembre 2026 e del 20 febbraio 2027: 12 su 12. I due guasti messi apposta su una copia (la pagina del mese con il giorno di oggi nel menu; la prova che vuole il 2 del mese) la fanno cadere. All'unione con la M1, che l'aveva corretta allo stesso modo lo stesso giorno, è rimasta una correzione sola, quella della M1 |
| Il pdftotext di xpdf nelle prove su Windows e in `cerca_dati_veri.py` (29/11/2026) | Nelle «Prove su Windows» `prove_report_sale.py` dava 7 da sistemare in tutte e due le cartelle: 4 ERRORE «UnicodeDecodeError … 0xb7» e 3 ROTTO con tutte le righe del PDF «(manca)». Il pdftotext di quel Windows è quello di xpdf (arriva con Git per Windows): senza `-enc` scrive in Latin-1 (il «·» diventa il byte 0xb7) e non ha `-bbox-layout` (esce con l'uso e niente su stdout). Un difetto delle prove, non del programma, che pdftotext non lo usa. Più grave in `strumenti/cerca_dati_veri.py`: un PDF nella cartella non si leggeva affatto, e il testo del PDF fatto come diceva il controllo («pdftotext Guida.pdf») con xpdf era in Latin-1, letto in UTF-8 buttando via le lettere che non capiva: «Fintinò» diventava «Fintin», e con un nome vero accentato dentro il controllo diceva «Niente di grave trovato». Riprodotti tutti e due su Linux con un pdftotext finto come quello di xpdf in testa al PATH: gli stessi 7 di Windows, e il falso «Niente di grave» | pdftotext e pdfinfo sempre con `-enc UTF-8` (Poppler e xpdf lo capiscono tutti e due) e da un file, solo da `prove_pdf.py`; `prove_pdf.scopri()`, una volta sola all'inizio, prova su un PDF piccolo se il testo si legge e se c'è `-bbox-layout`, e senza le prove delle celle del PDF dicono «saltata:» con nome e versione del pdftotext; i controlli su più parole non dipendono dagli spazi di `-layout`; le misure da pdfinfo si leggono dai numeri. Gemelli: con Poppler la scoperta deve dire sì; un pdftotext e un pdfinfo come quelli di xpdf (`finto_xpdf`, sopra i veri) leggono lo stesso testo, pagina per pagina, e senza `-enc` scrivono in Latin-1; il canarino che non c'è nel PDF ha il suo gemello in un PDF dove è scritto (prima il gemello erano le pagine HTML: una lettura che perdeva le cifre passava da sola). `cerca_dati_veri.py` legge i PDF delle cartelle (e i file veri in PDF) con `pdftotext -enc UTF-8`; un PDF che non si legge bene (manca pdftotext, errore, testo non UTF-8, nessuna parola), una cartella che non c'è o un file vero di un tipo che non sa leggere vanno fra i file NON controllati, con «CONTROLLO INCOMPLETO» e uscita 2; un testo non UTF-8 si legge come Windows-1252, con un avviso. `prove_cerca_dati_veri.py` (4 prove, cadono tutte con il codice di prima). Mutanti, ognuno su una copia sua, tutti presi: senza `-enc UTF-8` per pdftotext e per il solo pdfinfo; la scoperta che dice sempre sì (con Poppler e con il finto xpdf) e sempre no (con Poppler); `cerca_dati_veri` senza `-enc`, con la lettura di prima, senza i PDF, con il verdetto che non guarda i file non letti, con la cartella mancante taciuta, con i file veri di ogni tipo; la lettura del PDF che perde le cifre (presa dal gemello del canarino, che con il gemello di prima passava) |
| `p_confronta_rami` di `prove_report_sale.py` che cadeva a caso (29/11/2026) | Nella verifica della correzione qui sopra, una volta, in una cartella sola: «lo stesso PDF un secondo dopo è diverso per il confronto». Il PDF scrive «compilato … alle HH:MM» con l'ora di quando si chiede, e la prova chiede lo stesso PDF due volte a 1,1 secondi di distanza: se il minuto scatta in mezzo (circa una volta su 50) i due PDF sono diversi davvero. Un difetto della prova, non del programma né del lanciatore, che una pagina diversa la chiede già di nuovo una volta | Se il minuto, letto dallo stesso orologio del report (`report_sale.datetime`), è cambiato fra le due richieste, le due si rifanno. Riprodotto con un orologio finto che parte alle 12:59:59: la prova di prima cade con lo stesso messaggio, la nuova passa; con il lanciatore che non toglie più le date cade ancora |
| `cerca_dati_veri.py` e il conto delle prove saltate, revisione dei due revisori (29/11/2026) | Otto problemi (uno detto due volte), riprodotti uno per uno su una copia, tutti veri. In `strumenti/cerca_dati_veri.py`, ognuno con un «Niente di grave trovato» (uscita 0) e un nome vero inventato dentro: (1) un testo quasi tutto UTF-8 con una riga in Latin-1 (incollata da un testo fatto con xpdf) si leggeva tutto come Windows-1252, e «Fintinò» diventava «FintinÃ²»: un passo indietro rispetto a prima della correzione di xpdf, che la trovava; (2) le estensioni si guardavano con le maiuscole: «GUIDA.PDF», «Note.TXT» si saltavano in silenzio (normali su Windows); (3) un PDF con una pagina rovinata: pdftotext scrive «Syntax Error … flate stream» ed esce con 0 con il testo delle sole pagine buone, e il PDF contava fra i letti; (4) le lettere che non sono in Latin-1 (ă ș ł č ő) spezzavano la parola: «Fintinăscu» diventava «Fintin» e «scu», la coppia non si formava (c'era già); (5) un PDF con testo e immagini contava come letto, senza un avviso; (6) i file con un'estensione fuori da un elenco (.tsv, .sh, .yml, .diff, .xlsx, i database) si saltavano senza dirlo, e una cartella vuota o di sole immagini era «pulita» (c'era già). In `prove_report_sale.py` (7): senza LibreOffice la stampa dell'Excel e il suo gemello si saltavano senza dirlo, e tre prove senza pdftotext scrivevano «senza pdftotext» invece di «saltata»: il conto «N prove saltate» era più basso del vero (7 invece di 8 come su Git per Windows, 8 invece di 12 senza pdftotext) | `cerca_dati_veri.py`: i pezzi che non sono UTF-8 si leggono come Windows-1252 uno per uno e il resto resta UTF-8 (`_pezzi_1252`), con l'avviso; le estensioni in minuscolo; un PDF con una riga «Error» o «Unimplemented» su stderr è un file non letto bene («Config Error» e «Syntax Warning» solo avvisi); `PAROLA` prende le lettere di ogni lingua e i segni staccati; un PDF con immagini (`/Subtype /Image`) è fra i «File letti con un avviso»; si guardano tutti i file: testo riconosciuto dal contenuto, PDF, Excel (.xlsx .xlsm) e database SQLite (anche con il -wal); immagini, video e caratteri non si leggono e si contano («Non letti perché non sono testo», e nella riga finale «da guardare a occhio»); un file che non è testo e che non sa leggere (.xls, .docx, .zip) o una cartella dove non si è letto niente danno «CONTROLLO INCOMPLETO». La riga finale conta i file del progetto letti (PDF, Excel, database) e quelli da guardare a occhio. `prove_cerca_dati_veri.py`: sei prove nuove (10 in tutto), ognuna con il suo gemello, cadono tutte con il codice di 9353d34. `prove_report_sale.py`: ogni prova chiede gli strumenti solo a `c_e()`, che ricorda quelli che mancano: la riga dice «saltato: senza …» e conta fra le saltate anche se il testo non lo dice; `z_senza_strumenti` rifà senza pdftotext, pdfinfo e LibreOffice ogni prova che li guarda (dal suo sorgente) e una finta che salta in silenzio: nessuna cade e ognuna dice «saltat…» (gemello: dove gli strumenti ci sono nessuna li dà per mancanti). Mutanti, ognuno su una copia sua, tutti presi: tutto il file come Windows-1252; estensione del PDF e delle immagini senza minuscolo; errori di pdftotext ignorati; `PAROLA` di prima e senza i segni staccati; immagini non contate; Excel e database non letti; database senza il -wal; cartella vuota taciuta; solo le estensioni dell'elenco; un file binario letto come testo; la stampa, la struttura senza sale, la riga più alta e il canarino come prima; `c_e` che dice sempre «manca»; `_esegui` senza la rete del «saltato» |
| Il 14 gennaio «non diviso» nelle Prove su Windows (29/11/2026, esecuzione 79) | In `prove_report_sale.py` una prova su 31 da sistemare, in tutte e due le cartelle: «un giorno più alto di una pagina» trovava divisi fra due pagine solo il 13 e il 21 gennaio 2027 della Clinica Piena, non il 14. Il 14 ha a pagina 7 una riga sola, la prima dopo le intestazioni, e il controllo cercava data, giorno e ora di seguito nel testo di `pdftotext -layout`. Era un'ipotesi (xpdf su Linux non c'è), confermata dal registro dell'esecuzione 80: il pdftotext di xpdf scrive nella riga della data anche «ORARIA» dell'intestazione, e l'ora due righe più sotto. Su Linux, spostando l'ora di quella riga sulla riga dopo, il controllo di prima dà proprio «13 e 21»; e anche con Poppler senza `-layout` perdeva il 21 nella stampa di LibreOffice. In più c'era un difetto nascosto: la riga «compilato … il <data> alle <ora>» ha anche lei data, una parola e ora di seguito, e con la data di oggi in un giorno del mese lontano da pagina 1 quel giorno sembrava diviso. Provato con l'orologio fermo al 20/12/2026 e al 20/01/2027; dalle pagine si vede che sarebbe successo dal 3 dicembre 2026 (dove c'è LibreOffice) e quasi ogni giorno di gennaio 2027: una o due prove cadute da sole | Un difetto delle prove, non del programma. I giorni divisi si leggono dalle date, ovunque stiano nella pagina; a pagina 1 la data della riga «compilato» si conta una volta di meno (e deve esserci). Le prove fermano l'orologio del report al 20 del mese, così il caso peggiore c'è ogni giorno. Il risultato è lo stesso anche con `-raw` e senza opzioni. Se il modo di prima vede altre pagine, la riga della prova lo dice senza cadere (il giorno, la pagina e il pezzo di testo come lo scrive quel pdftotext): il prossimo registro di Windows dirà cosa fa xpdf. Il modello aperto con LibreOffice si conta parola per parola (date, fasce, nomi dei giorni). Prova nuova senza pdftotext, `r_giorni_divisi_a_mano`: pagine scritte a mano con la prima riga in cinque modi (di seguito, l'ora sotto, la data da sola, la data in fondo alla riga, le colonne una dopo l'altra), il modo di prima cade su quattro; gemelli: una pagina senza la data, la data di «compilato», un giorno con una riga sola a pagina 1. Mutanti, ognuno su una copia sua, tutti presi: il controllo di prima rimesso; la riga «compilato» non tolta, tolta tutta, o che manca senza dirlo; la data cercata solo a inizio riga; la risposta sempre giusta e sempre vuota; la diagnosi sempre vuota; `-raw` e senza opzioni ignorati; nel modello il nome del giorno spostato di uno e una fascia in meno |
| Prove su Windows: la diagnosi, i tre modi di pdftotext e le tabelle nei PDF di `cerca_dati_veri.py`, revisione dei due revisori (29/11/2026, win-pdf2) | Quattro problemi, riprodotti uno per uno su una copia, tutti veri. (1) La diagnosi della prova «un giorno più alto di una pagina» della riga sopra la data mostrava solo la fine, cioè le intestazioni dell'ultima sala: con un pdftotext che mette l'ora nella riga delle intestazioni (quella con «ORARIA») il codice di dbc399f cade come nell'esecuzione 79, quello nuovo passa, ma la diagnosi non aveva «19:00» da nessuna parte. (2) In `cerca_dati_veri.py` (c'era già prima) una tabella Cognome | Nome in un PDF del progetto, con le righe fitte, Poppler senza opzioni la scrive colonna per colonna: la coppia non si formava e il controllo diceva «Niente di grave trovato» con il paziente vero nel PDF (con le righe rade, o la stessa tabella in un Excel, «DA SISTEMARE»). (3) Il gemello «con Poppler `-layout` nessuna diagnosi» provava solo come il Poppler di questo PC mette le righe: con un Poppler che scrive l'ora sotto la prova cadeva, anche con il 13, il 14 e il 21 visti giusti. (4) Se cadeva anche il modo nuovo, la riga diceva solo le pagine di `-layout`: niente testo della pagina, niente su `-raw` e senza opzioni, che si guardavano dopo | Le pagine intorno alla data si prendono nelle stesse colonne della data, due righe sopra e quelle sotto (`_pezzo`); nelle pagine scritte a mano un sesto modo, «l'ora sopra», con la riga delle intestazioni lunga come nel PDF vero, e per ogni modo la riga dell'ora contata da quella della data. `cerca_dati_veri.py` legge ogni PDF senza opzioni, con `-layout` e con `-raw` (`MODI_PDF`) e cerca le coppie in tutti e tre; un modo che non va fa il PDF non letto bene. Tolto il gemello di Poppler: la diagnosi si scrive con ogni pdftotext, e una diagnosi sempre piena la prende già la pagina «di seguito». `-layout`, `-raw` e senza opzioni si controllano insieme (`_divisi_in_ogni_modo`): se cadono, la riga dice i giorni divisi e le pagine di ogni modo, il pezzo di chi vede il giorno e l'inizio della tabella di chi no (`_spiega`), o che tutti i modi vedono le stesse pagine (allora è il PDF). Lo stesso nella stampa dell'Excel con LibreOffice, se un giorno sembra diviso. Prove nuove: in `prove_cerca_dati_veri.py` la tabella con le righe fitte e rade, con il pdftotext vero e come xpdf (gemello: senza il paziente pulito), e un pdftotext finto che la scrive riga per riga in un modo solo (gemello: colonna per colonna in tutti, pulito); in `prove_report_sale.py` `_divisi_in_ogni_modo` sulle pagine scritte a mano (-layout senza il 14 e gli altri sì, il contrario, tutti d'accordo e sbagliati, tutti giusti, con la diagnosi). Mutanti, ognuno su una copia sua, tutti presi: `_pezzo` senza le righe sopra e come prima (la fine della riga sopra), le pagine a mano senza l'ora nelle intestazioni, solo `-layout` guardato, le pagine di un modo solo, senza le pagine diverse, senza «tutti i modi», senza la diagnosi; `MODI_PDF` senza `-layout` e `-raw`, senza `-raw`, senza il modo senza opzioni, solo il testo del primo modo, un modo che non va lasciato passare. Cambiate solo le prove e lo strumento `cerca_dati_veri.py`, il programma no |
| Unione della tappa 3, revisione dei tre revisori (29/11/2026, prima di consegnarla) | Sei problemi, riprodotti uno per uno su una copia, tutti veri. Il pannello degli avvisi si apriva da solo anche sopra «Stampa e scarica» già aperta, e il clic sulla voce finiva sull'avviso: un'altra pagina, o a 683 px «Domani» su una cosa da fare (rimandata senza volerlo). `prove_tendine_browser.py` provava la Sala due volte invece dei Posti letto (`/sala/posti-letto` è la Sala di oggi; lo stesso indirizzo in `prove_accessi_browser.py`). Nessuna prova apriva la tendina del report con la tastiera, né guardava le sue voci dagli altri PC senza «Statistiche e report». Con la tastiera, dopo Esc, la freccia giù non riapriva la tendina (c'era già in `d3fc35f`). Nell'animata il riquadro dei tasti rapidi stava a destra di mezza larghezza, e a 683 px usciva dallo schermo (dalla 1.7) | `avvisi.js`: aperto da solo il pannello aspetta che si chiudano le tendine dei comandi e i suggerimenti (`inUso`), e lascia il posto a una tendina che si apre; `gestionale.js`: la freccia giù toglie «chiuso»; `animazioni.css`: `a-pop-al-centro`; le prove con l'indirizzo giusto e il titolo della pagina controllato. Prove nuove in `prove_report_sale_browser.py` (27), `prove_tendine_browser.py` (36) e `prove_accessi.py` (1), ognuna con il gemello; 9 mutanti, tutti presi (vedi *La revisione dell'unione con la tappa 3*) |
| `prove_112.py` che cadeva in dicembre (3/12/2026, 1.12.8) | Due prove della sala del mese («le nove esportazioni» e «dalla verifica») contavano 28 giorni di dicembre invece di 27, anche sulla 1.12.7 senza modifiche: prendevano ogni riga del foglio con «/12», e quando le prove girano in dicembre anche la nota in fondo («Calcolata … il 03/12/2026») ce l'ha. Un difetto della prova, non del programma | Contano solo le righe dei giorni («Lunedì 7/12»), con la stessa regola che la prova usava già per novembre: 42 su 42 |
| La data fuori dalla sua colonna nel PDF con otto sale o più (5/12/2026, 1.12.9) | Facendo il PDF del giorno in A4 con le otto sale di Clinica Piena, la data «14/01/2027» entrava nella colonna GIORNO: le colonne del PDF avevano solo le proporzioni dell'Excel, e con tante sale in una pagina stretta DATA era più stretta della data (46 punti di testo più 6 di margine in 33). Succedeva già nella 1.12.8 nel mese in A3 con otto sale o più (48 punti, al limite), che in clinica non ci sono | `larghezze_pdf` dà a DATA, GIORNO e FASCIA ORARIA almeno `MINIMI_PDF` (misurati con Inter e con l'Helvetica di riserva) e il resto alle altre colonne, nelle stesse proporzioni; fino a sette sale in A3 e a quattro in A4 non cambia niente. Il giorno va in A4 solo fino a quattro sale (`in_a3`). Prove: `d_larghezze` (gemello: con le proporzioni sole otto sale in A3 e cinque in A4 non ci stanno) e `d_giorno_pieno`; mutanti: senza i minimi, il giorno sempre in A4 |
| La prima pagina vuota sotto il titolo (5/12/2026, 1.12.9, dalla revisione indipendente) | Un giorno più alto del posto che resta nella prima pagina sotto il titolo, la riga 2 e la legenda, ma non di una pagina intera, andava tutto nella pagina 2, per la regola «un giorno non si divide fra due pagine»: nell'Excel un'interruzione subito dopo la riga 5, nel PDF il NOSPLIT. La prima pagina restava con il solo titolo. Nel file del giorno il giorno è uno solo (un giorno pieno di Clinica Piena, o un giorno di tre sale con molti interventi in A4); nel mese capitava al 1° del mese, già nella 1.12.8 | Il primo giorno comincia sempre nella prima pagina: in `scala_e_interruzioni` nessuna interruzione prima del primo giorno, nel PDF il primo giorno resta intero solo se ci sta sotto il titolo (`posto_primo`, con 12 punti di margine). Gli altri giorni come prima. Prova: `d_prima_pagina` (i tre giorni pieni nell'Excel del giorno, della settimana e del mese; un giorno che cresce di una riga di testo alla volta, in A4: la prima pagina del PDF ha sempre delle righe). La prima versione della prova era cieca: cercava la data nella prima pagina, che c'è anche nella riga 2 («DATA 09/12/2026»); il mutante del PDF la passava. Ora la data deve esserci almeno due volte, e i mutanti dell'Excel e del PDF la fanno cadere |
| Unione con la 1.12.11, revisione dei due revisori (28/12/2026, prima di consegnarla) | Sette problemi, tutti veri. `strumenti/prova_cruscotto_installato.py` dava 19 su 24: premeva «Cambia la chiave» senza il sì alla domanda nella pagina, e per il QR cercava `<svg`, che c'è sempre (le icone della cornice). `strumenti/prova_email_installato.py` dava 2 su 11, già dal 28/11: non trovava più i messaggi della pagina, che hanno anche `data-livello`. Le novità della 1.12.10 mandavano a «Configura → Impostazioni → Aree e accessi». Nella versione di prova «Manda adesso» prometteva un invio che non parte mai. Nei documenti mancavano le linguette di Configura su due righe a 1366 e a 1280 px e le due domande del cruscotto, e restavano una tabella che non c'è più (`AREA_NOTIFICHE`) e un controllo già sistemato | I due strumenti leggono le pagine di adesso: dai sorgenti, su Linux, 23 su 24 (manca solo la protezione di Windows) e 11 su 11. Li fanno girare `prove_cruscotto_invio.py` e `prove_191.py`. `novita.py` corretto: `prove_guida.py` guarda i percorsi scritti nella guida e nelle novità. `prova.py` cambia lo stato e i messaggi di quella pagina (`prove_prova.py`). `prove_domande.py` controlla la tabella delle domande qui nel LEGGIMI. Ogni prova nuova ha il suo gemello. I documenti detti qui, `PASSAGGIO_DI_CONSEGNE.md` e `piano/DECISIONI-VESTE.md` |

Nota sullo schema: `create_all` crea le tabelle mancanti ma non modifica quelle già
esistenti. Le colonne nuove le aggiunge `aggiorna_database` con `ALTER TABLE`, al primo
avvio. I vincoli invece così non si cambiano: per questo la 1.3 ricostruisce la tabella
degli appuntamenti (vedi *Aggiornamento dalla 1.2*). Da questa versione il database porta
il numero di versione dello schema nella tabella `impostazioni`, e ogni passaggio parte
da quello. Se su un database vecchio ci fossero già due appuntamenti attivi sulla stessa
stanza e ora, il vincolo nuovo non si crea, il registro lo dice e resta il lucchetto
applicativo.
