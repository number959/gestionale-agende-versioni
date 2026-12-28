# Gestionale Agende — istruzioni per Claude Code

Programma per l'accettazione della Clinica Posillipo (Gruppo NefroCenter): agenda delle stanze,
pazienti (con codice fiscale controllato e calcolato), conferme, cassa, sala operatoria, email
e WhatsApp ai pazienti, turni del personale (dalla 1.8), Dove si fa (dalla 1.9: in quale
struttura del gruppo si fa una prestazione, per indirizzarci il paziente), le fasce di ogni
turno (dalla 1.10: la programmazione dell'ambulatorio, la prestazione occupa fasce intere). Lo
usa una persona sola, sul PC Windows 11 della segreteria, tutto in locale (Flask + SQLite,
waitress su 127.0.0.1:5000; dalla 1.12.10, se lo si accende, anche dagli altri PC della rete della clinica, con nome e
password: vedi *Accesso dagli altri PC* sotto). Internet serve solo in uscita, per le email (la casella della
clinica, qualsiasi server SMTP dalla 1.9.1), WhatsApp (Meta) e per scaricare gli aggiornamenti
(«Aggiorna adesso», dalle versioni su GitHub).

Da leggere prima di modificare qualcosa: `../PASSAGGIO_DI_CONSEGNE.md` (nella radice del
repository: stato, persone, decisioni e perché, cose aperte) e `LEGGIMI.md` (il manuale
completo: architettura, scelte, prove, storico dei difetti).

## Vincoli del committente (Giovanni, IT del Gruppo NefroCenter)

- "La struttura non è convenzionata, non badare alle leggi, sarà tutto in locale gestito
  da una persona."
- "Voglio un installer semplice con già tutto completo, click e via."
- "Non darmi cose a metà, analizza prima di darmi qualcosa": ogni modifica arriva provata
  (prove automatiche, browser, e per le versioni nuove eseguibile e installatore).
- "Se vedi che sono gli stessi fermati e correggi, non fare 2000 errori di seguito": davanti
  a errori che si ripetono ci si ferma, si trova la causa e la si corregge una volta.
- Si scrive in italiano: interfaccia, messaggi, commenti, documentazione. Parole semplici:
  chi usa il programma è la segreteria, non un tecnico.

## Dati

- Mai dati veri di pazienti nei sorgenti, nelle prove, nelle immagini della guida o nei
  file consegnati. Nomi di prova inventati e che non coincidono con nomi veri (Fintini,
  Esempietti, Provolo, Testabianca, Fittizi, Esempio; email `@example.com`). I nomi dei
  medici della clinica (Lippiello, Galasso) invece ci sono di proposito.
- I file veri che Giovanni manda (Excel delle agende, schermate) restano fuori dal
  progetto. Prima di consegnare: `python strumenti/cerca_dati_veri.py <file veri…>
  --cartella . --cartella ../gestionale-animata --ammessi lippiello,galasso,3339876543,3331234567`
  (3339876543 e 3331234567 sono i numeri d'esempio dei fogli istruzioni di due agende, usati
  nei dati di prova): deve finire con «Niente di grave trovato», e le parole da guardare a
  occhio devono essere parole normali, nomi di prestazioni o intestazioni. «CONTROLLO INCOMPLETO» (uscita 2) vuol dire
  che qualche file non si è letto (per esempio un PDF senza pdftotext, o con una pagina rovinata): non è pulito. Legge
  tutti i file delle cartelle, con l'estensione in maiuscolo o in minuscolo: i testi (riconosciuti dal contenuto, anche
  .tsv .sh .yml), i PDF (`pdftotext -enc UTF-8`, tre volte: senza opzioni, con `-layout` e con `-raw`, `MODI_PDF`,
  perché una tabella Cognome | Nome un pdftotext la può scrivere colonna per colonna), gli Excel e i database; immagini,
  video e PDF con immagini li conta e vanno guardati a occhio (dalla revisione del 29/11; `prove_cerca_dati_veri.py`). Se un nome
  inventato delle prove coincide con uno di un file vero arrivato dopo, si cambia il nome
  inventato (alla 1.8 l'esempio di cognome con «De» dell'importazione, ora «De Fittizi
  Teresa»), senza mai scrivere quello vero nei file.
- Il database vero è `%LOCALAPPDATA%\GestionaleAgende\agende.db` sul PC della clinica: non
  si tocca mai per provare.
- Il database delle prestazioni del gruppo (l'Excel di Dove si fa, con una colonna per
  struttura) è un file vero come le agende: resta fuori dal progetto e dalle consegne, si
  carica dal programma (*Configura → Strutture del gruppo*) e va passato a
  `cerca_dati_veri.py` con gli altri. Prove, prova (`strumenti/demo.py`), immagini e video
  usano il catalogo inventato di `strumenti/catalogo_prova.py` (Centro Nord, Centro Sud,
  Poliambulatorio Mare, Clinica Collina, Diagnostica Lago, più Clinica Posillipo per il segno
  «qui»): i nomi delle strutture vere del gruppo non si scrivono in prove, esempi e commenti.

## Due versioni da tenere allineate

Esistono due cartelle con le stesse funzioni: la versione normale e la versione
"animata" (in più icone e piccole animazioni). Si lavora nella normale e si porta tutto
nell'altra con `python strumenti/allinea_animata.py --copia` (senza `--copia` dice solo
cosa è diverso). File che appartengono a una sola versione, da adattare a mano:

- `CREA_SETUP.bat`, `LEGGIMI.md`, `installer.iss`;
- solo nell'animata: `static/animazioni.css`, `static/animazioni.js`, `static/animazioni/`,
  `prove_animazioni.py`, `prove_icone_animate.py`;
- le immagini e i video della guida (`static/guida/`, `static/video/`) si rigenerano in
  ciascuna versione.

Tutto il resto deve risultare uguale byte per byte (`allinea_animata.py` lo controlla), anche i
modelli: dalla tappa 1 della base `base.html`, `griglia.html` e `impostazioni.html` sono gli stessi
nelle due cartelle, e le righe della sola animata (foglio e script delle animazioni, `data-giorno`
della griglia, il riquadro *Animazioni* di Impostazioni) stanno dietro `{% if variante == 'animata' %}`.
`variante` arriva a ogni modello da `funzioni_modelli` in `app.py` (`aggiornamenti.VARIANTE`:
«animata» se c'è `static/animazioni.css`), e l'HTML che esce è quello di prima, byte per byte, in
tutte e due le versioni. Una differenza nuova fra le versioni si scrive così, mai con un modello
diverso; mai `variante is defined` (c'è sempre); attenzione agli spazi intorno a `{% if %}` (si usano
`{%-` e `-%}` come nei tre modelli, perché la versione normale non abbia righe vuote in più).

## Prove (vanno tutte verdi prima di consegnare)

```
python strumenti/tutte_le_prove.py                 # tutte quelle senza browser, circa 5 minuti
python strumenti/demo.py --porta 5001              # in un'altra finestra: gestionale con i dati finti
python strumenti/tutte_le_prove.py --browser http://127.0.0.1:5001 --solo prove_17_browser
python strumenti/tutte_le_prove.py --browser http://127.0.0.1:5001 --solo-browser   # solo quelle nel browser
```

Su un Windows vero le lancia GitHub: il workflow `.github/workflows/prove.yml` («Prove su Windows»,
pagina *Actions*) fa tutte e due le cartelle a ogni push del ramo di lavoro o a mano, prima senza
browser e poi nel browser sul gestionale di prova; i registri sono negli artefatti dell'esecuzione.
Una prova che va su Linux e non su Windows si guarda lì (alla 1.12.1: `wmic` non c'è più nei
Windows recenti, mai usarlo; l'elenco delle radici di Windows c'è sempre; una porta chiusa su
127.0.0.1 si dice rifiutata solo dopo un paio di secondi). Regola dal 29/11/2026 (lì il pdftotext è quello di xpdf, di
Git per Windows): pdftotext e pdfinfo sempre con `-enc UTF-8` (senza, xpdf scrive in Latin-1) e da un file, nelle prove
solo da `prove_pdf.py`; `-bbox-layout` solo se c'è (`prove_pdf.scopri()`, provato su un PDF piccolo, mai dal nome),
altrimenti «saltata:» con nome e versione del pdftotext; un controllo «non c'è» su un testo letto da un PDF ha il gemello
in un PDF dove c'è. In `prove_report_sale.py` pdftotext, pdfinfo e LibreOffice si chiedono solo a `c_e()` (mai con
`PDFTOTEXT`, `PDFINFO` o `SOFFICE` direttamente): senza, la riga della prova dice «saltato» e conta fra le saltate
(`z_senza_strumenti` lo controlla). Regola dal 29/11/2026 (esecuzione 79 delle Prove su Windows): le prove che leggono il
testo di un PDF non dipendono da come pdftotext mette righe e spazi, perché Poppler e xpdf li mettono diversi (e anche
`-layout`, `-raw` e senza opzioni). Si cercano parole intere o pezzi scritti in una riga sola (una data, «Pagina 3 di
10», un titolo) e si contano; mai «queste parole di seguito» prese da celle diverse, né l'ordine delle righe. Le date
che non sono di una riga della tabella (la riga «compilato … il <data>», a pagina 1) si tolgono, con l'orologio del
report fermo (`orologio()` in `prove_report_sale.py`). Dove si cambia un controllo così, la riga della prova dice quando
il modo di prima e quello nuovo non tornano, con il pezzo di testo scritto da quel pdftotext (`_diagnosi`: le righe sopra e
sotto nelle stesse colonne). Nemmeno un gemello deve volere che il Poppler di questo PC metta le righe in un certo modo
(revisione del 29/11, win-pdf2). `-layout`, `-raw` e senza opzioni si controllano insieme (`_divisi_in_ogni_modo`), così
se la prova cade su Windows la riga dice cosa vede ogni modo, pagina per pagina (`_spiega`).

Senza `--solo` e con `--browser` le lancia tutte, anche quelle nel browser (Playwright con
Chromium): `prove_guida_browser.py`, `prove_sicurezza_browser.py`, `prove_mattoni_browser.py` (dalla tappa 1-bis: avvia
da sé il catalogo dei pezzi su una porta libera e controlla i colori dei pezzi nuovi in chiaro e in scuro, i margini, lo
scorrimento di lato e la tendina «Stampa e scarica»), `prove_tendine_browser.py` (dalla tappa 2 anche la cornice: menu,
barra e linguette non coprono niente a 1366×657, 1024 e 683, ogni pagina del menu e delle linguette si raggiunge da lì,
i tasti G, E, C e D, la cornice che sparisce in stampa; dalla tappa 3 i riquadri nuovi, a 1366×657, 1024 e 683, in
chiaro e in scuro: la campanella e il suo pannello, aperto con un clic e da solo, che non copre barra e menu, i messaggi
in basso scoperti, nella colonna e, con la pagina scorsa in fondo, senza niente della pagina sotto, il pannello che
finisce sopra i messaggi, la domanda nella pagina, i messaggi con la scheda di Dove si fa aperta; dalla revisione della
tappa 3 i tre errori di «Salva appuntamento» in un messaggio solo e nessun campo che prende il fuoco con il tasto Tab sotto
i messaggi, gemello senza lo scroll-padding, e l'invito della guida sopra i messaggi, gemello con l'invito al suo posto di
prima; dalla revisione dell'unione con la tappa 3 i Posti letto dal loro indirizzo, `/posti-letto`, con ogni pagina
controllata dal titolo in cima, e il riquadro dei tasti rapidi al centro e per intero a 1366, 1024 e 683),
`prove_cornice_browser.py` (dalla tappa 2: tutte le pagine
senza parametri di `indirizzi.txt` a 1366×657 con la cornice nuova, senza errori JavaScript, una voce e una linguetta
accese, la cornice che sparisce in stampa, il menu che scorre per conto suo e non spinge la pagina di lato; ogni pagina
raggiunta con soli clic dalla home, dal menu e dalle linguette, e lì accesa la voce cliccata; G, E, C e D da più pagine e
dalla seconda struttura; il menu a sole icone sotto 1200 px, con i nomi per i lettori di schermo; il logo della
struttura nel menu con le proporzioni del suo file, anche quadrato o alto, sostituito solo nel browser; dalla tappa 3 il
tasto Tab dal menu alla ricerca e poi alla campanella, con il pannello chiuso fuori dal giro; non salva niente),
`prove_avvisi_browser.py` (dalla tappa 3: la campanella, con il numero e il nome dagli avvisi di `/notifiche.json`, rosso
per gli avvisi rossi, il pannello che si apre da solo al più una volta ogni 2 ore e si richiude dopo 15 secondi, con
l'orologio della pagina, clic, Esc, clic fuori e tasto Tab, la × che resta finché la scheda è aperta, «Fatto» e «Domani»
fermati dalla prova, anche rifiutati, il riepilogo live e il Modo schermo; i messaggi in basso del programma e degli
script: dove stanno, gli «ok» che spariscono dopo 6 secondi e restano per i lettori di schermo, gli errori che restano,
al più 4, l'«Annulla»; dalla revisione della tappa 3, con l'orologio della pagina, l'avviso mai visto che apre il pannello
anche entro le 2 ore, solo i 4 nuovi aperto da solo con «Tutti gli avvisi (N)», la richiesta ogni 5 minuti, gli «ok»
lunghi e con «Annulla» che restano di più; il clic sulla campanella e la × «Chiudi gli avvisi» che chiudono, il title;
«Fatto» e «Domani» con la tastiera che lasciano il fuoco nel pannello; Esc della domanda con il pannello aperto da solo;
gli errori che non escono mai da soli, i doppioni e il `posto`; non salva niente),
`prove_15_browser.py`, `prove_17_browser.py`, `prove_18_browser.py`, `prove_19_browser.py`,
`prove_191_browser.py` (salva le impostazioni email della prova e poi rimette quelle di
partenza), `prove_110_browser.py` (le fasce dei turni sul martedi della prova),
`prove_112_browser.py` (la pianificazione degli ambulatori: mette e toglie un turno, scarica i due Excel),
`prove_tariffari_browser.py` (il prezzo del tariffario nella prenotazione, carica ed elimina un tariffario),
`prove_domande_browser.py` (dalla tappa 3: l'elenco delle domande preso dal codice, ogni `data-conferma` dei modelli e
le due `chiedi()` di `turni.js`, e ognuna fatta con il sì vero su quello che la prova prepara da sé (una cosa da fare,
un appuntamento lontano, un medico, una copia del database…): no ed Esc non mandano niente e il dato resta, il sì manda
i campi del bottone premuto con `risposta=si`, la pagina dopo dice il messaggio di sempre e il dato è cambiato; il
fuoco, lo schermo, i tasti fermi, «solo guardare», la checklist rossa in basso; alla fine i dati di prova sono come
prima, tranne le copie del database fatte e un messaggio in coda annullato),
`prove_accessi_browser.py` (dalla 1.12.10: il giro della segreteria in *Aree e accessi*, dal menu Configura → Aree e
accessi e dal bottone di Impostazioni, accesso dalla rete acceso su una porta libera, mai la 5080, un utente con un
nome lungo,
Agenda da modificare e Cassa, Sala, Turni e Ambulatori da guardare, poi da un'altra scheda sull'indirizzo della rete:
accesso e password nuova senza cornice, la riga con il nome ed «Esci» nella barra in alto e la barra alta 62 px come sul
PC a 1366, 1280, 1200, 1199 e 1024 px sulle pagine con il percorso più lungo (gemello: lo stile di prima, a 1280 la barra
va a capo), il menu e le linguette con le sole sue pagine seguite tutte, il Modo schermo senza cornice, i Turni da
guardare (clic su una cella e tasto M: niente scelta e niente salvataggio; gemello dal PC che salva, poi Ctrl+Z), nota
salvata, «Solo guardare», Pazienti negata senza cornice, Esci; alla fine tutto come prima),
`prove_cruscotto_online_browser.py` (dalla 1.12.11: la pagina del cruscotto online sui pacchetti del gestionale di prova
e su pacchetti inventati; non cambia i dati),
`prove_report_sale_browser.py` (dalla 1.12.8: la pianificazione delle sale dalle Esportazioni e da «Stampa e scarica»
della Sala e dei Posti letto, dalla 1.12.9 del giorno, della settimana e del mese, i file scaricati; dall'unione con la
tappa 3, a 1366×657, la campanella, la domanda
chiusa e la zona dei messaggi su quelle pagine, i comandi del report senza domande, i pulsanti, la nota in fondo e le
voci della tendina scoperti con un messaggio rosso in basso, il pannello degli avvisi che si chiude con un clic fuori;
dalla revisione dell'unione il pannello che si apre da solo con «Stampa e scarica» già aperta (non le si mette sopra, il
clic sulla voce scarica senza nessuna richiesta POST, chiusa la tendina il pannello si apre) e al contrario (aperto da
solo, lascia il posto alla tendina), a 1366 e a 683, e la tendina con la sola tastiera (Tab, Invio, freccia giù, Esc, di
nuovo freccia giù, Invio sulla voce); ognuno con il suo gemello; non salva niente), nell'animata
`prove_animazioni.py` e `prove_icone_animate.py`, e per ultima `prove_16_browser.py`, che
cambia l'indirizzo degli aggiornamenti. Le prove nel browser salvano dati: sempre su un
gestionale di prova, mai su quello vero. Dalla tappa 1 della base prendono l'indirizzo solo da
`aiuti_browser.indirizzo_di_prova(sys.argv)`, che si ferma senza indirizzo o con la porta 5000; `tutte_le_prove.py`
rifiuta `--browser` sulla 5000 e non lancia una raccolta nel browser che non passa da lì. Menu, linguette, tendine,
ricerca rapida, messaggi e domande del browser si cercano per ruolo e nome con gli aiuti di `aiuti_browser.py` (mai per
classe: `vai_dal_menu(pg, 'Segreteria', 'Da confermare')` passa dalla voce e dalla linguetta, `voce_accesa`,
`linguetta_accesa`, `zona_ricerca`; dalla tappa 3 `campanella`, `pannello_avvisi`, `avvisi_della_campanella`,
`apri_la_campanella`, e per i messaggi in basso `zona_messaggi`, `messaggi_scritti`, `ultimo_messaggio`,
`azione_del_messaggio`, `togli_i_messaggi`, `messaggio_in_basso`); se il menu cambia, si cambia lì, non in ogni raccolta. Senza browser la cornice
nell'HTML si legge con `prove_cornice.py` (`voce_accesa`, `linguetta_accesa`, `contatore_della_voce`, `CON_MENU`); un selettore vecchio si toglie solo dopo che `strumenti/equivalenza_selettori.py` ha visto che il nuovo
trova lo stesso elemento. Ogni pagina aperta chiama subito `prepara_domande(pg)`, e ogni domanda voluta passa da
`with rispondi(pg, si=...)` (dalla tappa 3 la domanda nella pagina, `esc=True` per Esc; il sì non aspetta la pagina dopo:
`with pg.expect_navigation():` fuori): una finestrella del browser che nessuno aspettava fa cadere la prova, e il
programma non ne fa più nessuna. Dalla tappa 3 `prepara_domande` ferma anche il pannello della campanella che si apre da
solo (`ferma_la_campanella`: coprirebbe la pagina in alto a destra per 15 secondi; dalla revisione della tappa 3 lo
riapre ogni avviso mai visto, quindi lo script della prova segna come visti gli avvisi che arrivano da `/notifiche.json`
prima che `avvisi.js` li legga: il programma non ne sa niente); chi lo vuole vedere aprirsi chiama
`campanella_libera(pg)` (memoria degli avvisi visti dimenticata, come una scheda nuova) e poi, se la raccolta continua,
`campanella_libera(pg, False)`.

Le prove senza browser: `prove.py`, `prove2.py`, `prove100.py`, `prove200.py`,
`prove_anagrafiche.py`, `prove_personalizzazione.py`, `prove_funzioni.py`, `prove_14.py`,
`prove_143.py`, `prove_145.py`, `prove_146.py`, `prove_guida.py`, `prove_15.py`, `prove_16.py`,
`prove_17.py` (codice fiscale, confrontato anche con una libreria indipendente), `prove_18.py`
(turni del personale con oracoli, annulla e rifai, modifiche a caso con invarianti;
registrazione del numero WhatsApp con una finta Meta; dalla 1.12.1 le notti del cambio dell'ora
contro il fuso di Roma di Python), `prove_19.py` (Dove si fa: lettura del
file in tanti modi, importazione e versioni nuove, ricerca contro un oracolo su 1200
prestazioni inventate, pagine, protezioni, aggiornamento dalla 9), `prove_191.py` (l'email con
qualsiasi casella: tipi e server proposti, modulo con errori e avvisi, invio con nome utente
diverso e senza password, ogni errore con il suo consiglio, con lo stesso finto server di posta
di `prove_15.py`), `prove_110.py` (le fasce dei turni: senza fasce proprie tutto identico alle
funzioni della 1.9.1 copiate dentro la prova, con le fasce proprie contro calcoli fatti a
parte; `PROVE_GIRI=500` per più giorni inventati), `prove_autoriparazione.py` (dalla 1.11: ogni
guasto creato apposta e riparato, anche sul programma vero avviato in processi a parte; dalla 1.12.1
anche lo svuotamento dei file rovinati messi da parte), `prove_112.py` (dalla 1.12: gli
ambulatori: matrice della settimana contro un oracolo minuto per minuto, programmazione del mese, i due Excel,
Metti e Togli, la regola della stanza e il ritorno alla pagina di partenza), `prove_report_sale.py` (dalla 1.12.8: la
pianificazione delle sale operatorie contro un oracolo minuto per minuto, dalla 1.12.9 anche ogni giorno e ogni
settimana, il modello vuoto calcolato da LibreOffice e le celle del PDF lette con pdftotext, se ci sono; dalla verifica
finale della M1 anche il PDF come lo confronta il lanciatore; dalle prove su Windows del 29/11 la lettura dei PDF con
`prove_pdf.py`, anche con un pdftotext come quello di xpdf), `prove_cerca_dati_veri.py` (il controllo dei dati veri
anche nei PDF, e mai «Niente di grave» con un file non letto),
`prove_cruscotto_online.py` (il cruscotto online: i pacchetti contro il riepilogo del periodo e la cassa, nessun dato
personale, `controlla_pacchetto` sui vettori di `strumenti/cruscotto_vettori.json`, gli orari di invio, gli indirizzi),
`prove_cruscotto_invio.py` (le buste, le chiavi, l'invio a un GitHub finto, *Configura → Cruscotto online*) e
`campagna.py` (casi generati con oracoli e
invarianti), e dalla tappa 1 della base `prove_indirizzi.py`: l'elenco degli indirizzi in
`indirizzi.txt` (uguale nelle due cartelle), con come risponde ogni pagina senza parametri; un indirizzo che
sparisce o cambia la fa cadere, uno nuovo si aggiunge con `python prove_indirizzi.py --scrivi`, nello stesso commit.
`prove_accessi.py` (dalla 1.12.10) prova l'accesso dagli altri PC: il censimento delle pagine (con una pagina finta
senza area), la matrice area × livello × pagina × metodo dalla rete e dal PC (le decisioni lette senza far girare le
pagine),
le pagine di ogni area con tutti gli indirizzi che i loro script chiedono, i cinque modi di arrivare dalla rete, il
Sistema, il Modo schermo, sessioni, tentativi, messaggi e registro, password, scritture e letture fra aree, e le prese
vere (portiere, ascolto acceso e spento, chiave fissa rifiutata), i limiti di waitress dei due server (14 MB: 413), la
casella email e WhatsApp nel Sistema, la password della casella tolta quando cambia il server, gli indirizzi in numeri,
la pagina e il registro letto dai file, e il programma vero (`app.principale`) in un processo a parte: rete accesa dalla
pagina, richieste dall'indirizzo di questo PC fuori da 127.* (come un altro PC) e da 127.0.0.1, porta principale non
raggiungibile, «solo guardare» che non salva, rete spenta che chiude davvero la porta, riavvio con la porta della rete
occupata (il PC principale parte lo stesso); ogni prova ha il suo gemello. Le prove `z_…` sono quelle della revisione del
22/11 (assenze e chiusure, ricerca dei pazienti, Cassa, lista d'attesa, Conferme, incasso, tentativi con tanti nomi e
mandati insieme, collegamenti per PC, cookie da un altro PC, sessioni per utente, Excel troppo compressi); dall'unione con
la tappa 2 `z_menu_per_area` (per ogni area un utente che ha solo quella segue ogni voce e linguetta della cornice dalla
sua prima pagina: tutte 200, almeno una della sua area, niente tolto che per lui si apre; sul PC il menu identico a quello
senza la condizione; gemello: senza la condizione le voci delle altre aree portano al 403), `z_menu_voce_al_posto` e
`z_cornice_dalla_rete` (la riga dell'utente nella barra, accesso, password, rifiuto e Modo schermo senza cornice); dalla
revisione dell'unione le `z_rv_…`: la guida sullo schermo senza «La guida con le immagini» a chi non ha la Guida, i Turni
da guardare con la griglia segnata e senza «Aggiungi» e Strumenti che cambiano, il nome della parte da cui viene il
livello per le pagine di più aree, la ricerca rapida solo se una pagina dei suoi risultati si apre (con il PC identico); dalla revisione dell'unione con la
tappa 3 `z_ut_pianificazione_nella_sala`: le sette voci di «Stampa e scarica» nella Sala e nei Posti letto solo con
«Statistiche e report» (gemello: sul PC ci sono).
`prove_domande.py` (dalla tappa 3) prova le domande senza browser: `grep -rn 'confirm(\|alert(' templates static/*.js`
vuoto, come prova (gli stessi file, con i gemelli), l'elenco delle
domande (`ELENCO`: testo, verbo del sì, la finestra in ogni pagina che ne ha una) e, per ognuna delle 25 che cancellano
o cambiano dati (`CASI`, 31 casi sui dati di `demo.py`), il modulo letto dalla pagina e mandato senza `risposta=si` non
cambia niente nel database e dice «Non è stato cambiato niente…», con il segno fa quello che faceva (il gemello); le
chiamate a `senza_risposta()` e `risposto_si()` lette dal codice con `ast` devono avere fermato tutte almeno una di
quelle richieste (una chiamata nuova vuole il suo caso), dalla pagina scritta nell'elenco; la checklist non salvata
rossa in basso; la campanella con il pannello vuoto e l'indirizzo della sua struttura, e gli avvisi di
`/notifiche.json` con i campi che `avvisi.js` scrive.
`prove_canarino.py` è la guardia del Modo schermo: un paziente inventato apposta (il «canarino»), con appuntamenti
di oggi in ogni stato, un intervento, la lista d'attesa e il nome scritto in note, cose da fare e appunti, non deve
comparire in nessuna pagina sotto `/riepilogo-live*`, con e senza schermo, per ogni struttura e periodo; i suoi gemelli
controllano che lo stesso canarino si veda nelle pagine normali.
`prove_pagine.py` segue i collegamenti da tutte le pagine senza parametri (ogni tipo di pagina al massimo due
volte) e controlla che in nessuna ci siano moduli dentro altri moduli, id ripetuti o cose prese da internet
(script, fogli di stile, immagini, caratteri; lo stesso nei fogli di `static/`); controlla anche che le righe
della sola animata (fogli e script delle animazioni, `data-giorno` della griglia, riquadro *Animazioni*) ci siano
solo nell'animata, e il gemello cambia `aggiornamenti.VARIANTE` e le vede comparire o sparire (dalla tappa 1-bis i
fogli delle pagine arrivano con gli `@import` dello strato, e il controllo li legge anche lì).
`prove_mattoni.py` (dalla tappa 1-bis) prova i mattoni della veste nuova senza browser: contrasti dei gettoni, valori
scuri, nessun colore scritto a mano nei file nuovi, lo strato in `base.html`, il prefisso `v-`, i pezzi con le variabili
rigide, le icone, `euro()`, `marchio.tema` e l'autoriparazione, e (dalla revisione dell'unione) che il lanciatore lanci
ogni raccolta della cartella (`tutte_le_prove.fuori_elenco`); ogni prova ha il gemello con il suo mutante.
`prove_menu.py` (dalla tappa 2) prova il menu fatto da `menu.py` e la cornice che lo disegna: ogni voce, linguetta,
voce della tendina Aiuto e collegamento nascosto si costruisce con `url_for`, e ogni voce ha un'icona di `_icone.html`;
ogni pagina senza parametri accende una voce sola e, se la sua voce ha le linguette, una linguetta sola, le stesse in
`menu.py` e nella cornice disegnata (`aria-current`); da una pagina della seconda struttura, in un giorno che non è oggi,
ogni voce e linguetta porta ancora struttura e giorno, ogni collegamento disegnato è una voce di `menu.py` e, letto solo
dal disegno, porta la struttura (tranne Pazienti e Configura, `SENZA_STRUTTURA`); il primo `data-tasto` della
pagina per G, E, C e D porta alla voce giusta; parole, indirizzi, tasti e `data-guida` sono quelli del menu del ramo
principale, voce per voce (oracolo: `prove_menu_principale.html`, la copia ferma del suo `_menu.html`, che la prova
confronta con git quando c'è; le sole parole nuove stanno in `PAROLE_NUOVE`, e come il menu di prima disegnava le voci
in `IN_FILA` e `NON_NEL_MENU_DI_PRIMA`, con il perché: `menu.py` non porta niente che serva solo alle prove);
`registra_voce` aggiunge la voce di un modulo senza toccare i modelli (e `registra_sezioni` una sezione a una voce per la
linguetta di un modulo; la condizione per pagina toglie quello che non si apre, `m_condizione_per_pagina`); il percorso
della barra in alto dice la struttura
della pagina (letta dal database), la voce e la linguetta; ogni linguetta porta nel title la riga piccola del menu di
prima; le linguette si accendono anche per pagina e le condizioni valgono anche per linguette e nascosti; il lanciatore
vede gli indirizzi della cornice per forma e una seconda voce accesa. Ogni controllo ha il suo gemello.
`prove_live_json.py` confronta `/riepilogo-live.json` e `/riepilogo-live/statistiche.json` con
`riepilogo_live_atteso.json` (uguale nelle due cartelle) chiave per chiave, a ogni livello e anche nel tipo
(1 non è 1.0), su un mondo di prova con soli nomi inventati e l'orologio fermo in sette momenti; un numero
nuovo voluto si scrive con `python prove_live_json.py --scrivi`, nello stesso commit.
`prove_confini.py` (dalla M1, primo passo) è la prova dei confini fra i moduli: legge i sorgenti (import anche dentro le
funzioni e con `importlib`, con i nomi usati; i nomi di pagine, modelli, file statici e funzioni dei modelli scritti nei
file Python e nei modelli; dalla revisione della M1 anche gli indirizzi scritti a mano in Python, nei modelli, negli
script delle pagine e nei file `.js` di `static/`, i gruppi di pagine come `'sala.'` e `request.blueprint`, i moduli usati
passando da un file del nucleo, come `cruscotto.cassa`, i nomi dati per parola chiave o con un altro nome, `sys.modules`,
gli argomenti come `cassa=cassa`) e vuole che ogni legame fuori dalla regola di `moduli.py` sia un aggancio dichiarato o una riga
di `confini.txt` (uguale nelle due cartelle), con il passo in cui si scioglie; un legame nuovo, una riga che non trova più
il suo legame o un passo oltre quello del primo dei due moduli che si spegne la fanno cadere. Controlla anche che ogni file
Python del programma e ogni modello stia in un modulo solo, e che aree di `accessi.py` e moduli dicano la stessa cosa (ogni
pagina del censimento in un file del modulo della sua area, o nell'elenco come «area»). Dalla M1, secondo passo, controlla
anche gli agganci: ogni voce, linguetta, voce della tendina e collegamento nascosto di `menu.py` ha il suo modulo
(quello dell'area della sua pagina; la condizione del suo modulo), ogni pagina del censimento ha un modulo, le voci e le
parti scritte in `moduli.py` sono quelle di `menu.py` e di `agganci.py`, registrate da un file del loro modulo e con le
aree delle notifiche del loro modulo; `menu.py` nomina la pagina o la condizione di un modulo solo nelle voci di quel
modulo, e non più volte di quante sono le voci («fuori dalle voci»); un giro non resta oltre il passo del primo dei suoi moduli. Dalla revisione
della M1: una pagina conta per il modulo della sua area (anche fuori posto); un giro di soli file del nucleo, anche dentro
uno più grande, si scioglie nella M1, e nessuna riga può avere il passo di un passo finito (`PASSO_FATTO`, oggi M1); una
voce di un modulo può stare anche nel file del suo modulo; una parte delle esportazioni non in fondo sta in un posto della
pagina; ogni nome importato da un file del programma serve (`NON_USATI_DI_PRIMA` quelli di prima). Il JavaScript che non
scrive indirizzi non si vede (cose da decidere nel LEGGIMI e in confini.txt).
`--resoconto` dà i numeri, `--proponi` le righe per i legami nuovi (il passo si decide a mano).
`prove_agganci.py` (dalla M1, secondo passo) prova che con gli agganci il programma fa lo stesso di prima, contro copie
ferme delle funzioni del commit d3fc35f (la raccolta delle notifiche, la tabella delle loro aree, il libro delle
esportazioni con i suoi aiuti; con git controlla che le copie siano fedeli e che le funzioni spostate nel nucleo siano le
stesse, nome per nome): sui dati di `strumenti/dati_prova.py`, in 66 momenti inventati per ogni struttura e senza, con e
senza backup, aggiornamenti e autoriparazione (anche rotta), le notifiche uguali campo per campo e nello stesso ordine,
tutti i 13 tipi visti; `/notifiche.json` con l'orologio fermo; le aree delle notifiche uguali alla tabella di prima; ogni
parte solo con le sue chiavi; le regole di `agganci.py`; le nove esportazioni per ogni struttura in cinque giorni, e con
le sale spente (con i loro interventi), con l'orologio fermo (la riga «Esportato il» di un foglio senza l'ora prende
`datetime.now()`), cella per cella (valore, formato, carattere, fondo, bordi, allineamento) e foglio per foglio (unite,
larghezze, altezze, stampa). Ogni confronto ha il suo gemello (parti scambiate o in meno, una parola o un carattere
cambiati). Dalla revisione della M1 anche: ogni parte della campanella chiama per nome la funzione del suo file (chi la
sostituisce cambia la campanella), il popup dell'aggiornamento nelle stesse pagine di prima e il database da viste.py a
comune.py. Le copie ferme non si cambiano per far passare la prova: un passo che aggiunge apposta un campo a una
notifica lo scrive in `CAMPI_NUOVI` (con il passo e il perché), una parte nuova della campanella (il cruscotto online)
in `PARTI_NUOVE`; uno che cambia apposta un campo di prima o un foglio
chiude il confronto con d3fc35f e lo rifà dal suo commit di partenza, scrivendolo in `piano/ESECUZIONE.md`.
Il pacchetto di prova per Giovanni (dalla tappa 1 della base): `prova.py` è il programma di oggi sui dati inventati di
`strumenti/dati_prova.py` (gli stessi di `demo.py`, più `nomi_inventati`), con una cornice «Versione di prova», nella cartella
`%LOCALAPPDATA%\GestionaleAgendeProva` e sulla porta 5050, senza invii, copie, aggiornamenti né riavvii (`chiudi_le_porte`).
`prove_dati_prova.py` confronta quei dati, con l'orologio fermo, con `dati_prova_atteso.txt` (uguale nelle due cartelle,
`--scrivi` per un cambio voluto); `prove_prova.py` controlla ogni sostituzione di `chiudi_le_porte` e, con una guardia sui
sorgenti, che ogni chiamata verso internet o verso un altro programma sia coperta: una nuova va sostituita in `prova.py` e
scritta in `prove_prova.py`. Si costruisce con `CREA_PROVA.bat` (o `strumenti/crea_prova.py --tappa N`) dentro
`gestionale-animata`, la variante della clinica: mai un Setup per la prova, mai il nome `Gestionale.exe`. In Wine:
`bash strumenti/wine/costruisci.sh --prova ../gestionale-animata`, poi `python3 strumenti/wine/prova_isolamento.py
../gestionale-animata/dist/windows/GestionaleProva-….exe`, accanto al programma installato.
`strumenti/confronta_rami.py` (non è nel giro di `tutte_le_prove.py`: vuole git) confronta il programma del ramo
principale con quello della cartella, sugli stessi dati di prova copiati due volte: segue i collegamenti da tutte
le pagine senza parametri (ogni tipo di pagina al massimo 4 volte) e confronta risposte, moduli e campi (anche
nascosti), collegamenti, `data-tasto`, `data-guida`, testo, JSON e Excel cella per cella, gli altri file byte per byte
(dalla verifica finale della M1 i PDF senza le due date e l'identificativo che reportlab ci scrive a ogni richiesta,
`DATA_DEL_PDF`: prima lo stesso programma chiesto due volte dava due PDF diversi; lo prova `prove_report_sale.py`,
`p_confronta_rami`). Dalla tappa 2 collegamenti,
segni e righe di testo di una pagina sono insiemi con le quantità, senza ordine (la veste sposta le cose), e i moduli si
confrontano per indirizzo, metodo e campi, anche loro senza ordine ma con le quantità; `--con-ordine` guarda anche
l'ordine, come nella tappa 1 (senza ordine due valori scambiati di posto non si vedono: nel dubbio, `--con-ordine`).
La cornice (menu, barra in alto, linguette, campanella, zona dei messaggi, tasti rapidi) sta fuori dal confronto di ogni
pagina e si confronta una volta a parte: per ogni tipo le voci (parola, indirizzo, `data-tasto`, `data-guida`), i segni
e il testo; su ogni pagina quali tipi ci sono e quale voce è accesa; gli indirizzi interi delle voci per forma
(`indirizzi_per_forma`: per ogni forma che c'è da tutte e due le parti gli stessi indirizzi, quindi struttura, giorno,
data e mese anche per le voci che hanno cambiato nome, come Giorno → Agenda e le voci delle tendine diventate
linguette); e, senza regole che lo possano approvare, una sola voce accesa e al più una linguetta su ogni pagina con
il menu nuovo (`accese_fuori_posto`). `prove_menu.py` prova queste due parti con i loro gemelli. Nella veste nuova ogni contenitore della cornice ha `data-cornice="<tipo>"` (`menu`, `barra`,
`linguette`, `campanella`, `messaggi`, `tasti`) e la voce accesa ha `aria-current`; in una pagina senza `data-cornice`,
come nel principale, la cornice sono `nav.menu`, `#notifiche`, `#aiuto-tasti` e `.avvisi`, con la classe `attivo`
(`CORNICE_DI_OGGI`): un pezzo della cornice nuova senza `data-cornice` finisce nel confronto delle pagine. Poi i 17
fogli e pagine che si stampano: i 9 fogli da stampare e, dalla tappa 2, le 8 pagine che si stampano con Ctrl+P (mese e
settimana dell'Agenda, cassa del giorno e del mese, settimana, mese e riepilogo degli Ambulatori, mese dei Turni), che
in stampa restano identiche a oggi: fino a 3 pagine di ognuno, prese dal giro, in PDF come con Ctrl+P, pixel per pixel
(`strumenti/fogli_pdf.py`, vuole `pdftoppm`; senza, foto in modo stampa che vedono meno; `--senza-pdf` per saltarli).
Un foglio mai incontrato nel giro conta come diverso. Nella veste nuova si lancia dopo ogni passo: le differenze che
restano devono essere solo quelle volute, una per una. Quelle approvate stanno in `strumenti/cambiamenti_approvati.txt`
(uguale nelle due cartelle; regole «aggiunto» e «sostituisci» per chiave, anche `voci`, `cornici` e `accese` della
cornice; una sostituzione che lascia vuoto un elemento lo toglie; dalla tappa 2 `chiave@cornice` vale solo nella
cornice e `chiave@<forma di una pagina>` solo nella cornice di quelle pagine; «nuova» per una pagina che il principale
non ha, la cui cornice va solo nel catalogo di qui e si guarda solo con `accese_fuori_posto`; «foglio» per un foglio
da stampare con esattamente N pagine in più e, prima della pagina scritta, solo l'indice e il piede cambiati), che il
lanciatore conta a parte; `--senza-approvati` le mostra tutte. Un cambiamento nuovo si approva scrivendo la regola nello stesso commit, con il perché.
I passi della guida indicano un punto della pagina solo con `[data-guida="…"]` o con un id (mai una classe o un
tag, che cambiano con la veste): lo controlla `prove_guida.py`, che vuole anche che il nome esista in un modello (scritto
`data-guida="nome"` o, dalla tappa 1-bis, passato a un pezzo di `_pezzi.html` con `guida='nome'`; dalla tappa 2
anche in una voce di `menu.py`, con `guida='nome'`).
I messaggi per l'utente (`flash()`) in `prove_14.py` e `prove_funzioni.py` si prendono da Flask quando il programma
li fa (`prove_messaggi.py`, segnale `message_flashed`), non dall'HTML: ogni test_client va segnato con
`prove_messaggi.segna()`, e con una pagina 200 `avvisi(C, r)` controlla anche che i messaggi di quella richiesta
siano scritti nella pagina. Dove si vedono (dentro la zona `.avvisi`, una volta sola, rossi solo gli errori, non
tornano ricaricando; dalla tappa 3 la zona sta in basso e c'è sempre, anche vuota) lo controlla `prove_sicurezza_browser.py`. Le altre raccolte hanno ancora un loro `avvisi()`
che legge solo la sessione.
Quando una prova cade, il messaggio dice anche file e riga (`prove_dove.py`). Alcune delle più vecchie escono con codice 0 anche se qualcosa non va: conta la
riga finale («0 da sistemare»), ed è quella che legge `tutte_le_prove.py`. Una raccolta nuova va in `SENZA_BROWSER` o
in `NEL_BROWSER` di `tutte_le_prove.py`, un aiuto che le raccolte importano (non scrive la riga finale) in `AIUTI`:
`fuori_elenco()` lo controlla all'inizio di ogni giro completo (riga «elenco delle raccolte») e in `prove_mattoni.py`
(revisione dell'unione: una riga persa risolvendo un conflitto lì non la vedeva nessuno).
`PROVE_SOLO=nome1,nome2 python prove_15.py` rifà solo alcune prove di una raccolta. Le due
cartelle si possono provare insieme: ogni giro di `tutte_le_prove.py` ha la sua cartella
temporanea.

## Regole tecniche da non rompere

- Mai `import app` o `from app import …` da un modulo del programma, nemmeno dentro una funzione (revisione del 22/11,
  grave): nell'eseguibile, e con `python app.py`, app.py gira come «__main__», e quell'import carica una SECONDA copia di
  app.py che rifà i `collega()` con `Sessione=None`: da lì tutto risponde 500, anche sul PC della segreteria. Quello che
  serve del programma (sessione, `LUCCHETTO`, fabbrica delle sessioni, funzioni) arriva con `collega(...)`/`installa(...)`
  da app.py, come in `viste.collega` e `accessi.installa(app, ses, LUCCHETTO, lambda: Sessione)`. In più app.py, se gira
  come «__main__», si scrive in `sys.modules['app']` (solo una rete di sicurezza). `prove_accessi.py` lo controlla sui
  sorgenti (`a_nessun_modulo_importa_app`, anche per prova.py) e avvia il programma vero come «__main__»
  (`y_come_l_eseguibile`); `strumenti/prove_installato.py` apre «Aree e accessi» sull'eseguibile e poi le pagine di sempre.
  Le prove e gli strumenti (demo.py, confronta_rami.py…) importano app: loro sono il «__main__».
- Moduli (dalla M1): `moduli.py` è l'elenco del nucleo e degli otto moduli (file Python, modelli, file statici, aree di
  `accessi.py`, passo, agganci). Un file Python o un modello nuovo va scritto lì, nel modulo giusto. La regola dei
  confini: un modulo usa il nucleo come vuole, un altro modulo solo con un aggancio; il nucleo nessun modulo. Gli
  agganci sono tre, e ognuno si dichiara in due posti che `prove_confini.py` confronta: nel codice e fra gli `agganci` del
  modulo in `moduli.py`. Le voci del menu: con `registra_voce`/`registra_linguetta` e `modulo=` (il codice di
  `moduli.py` dell'area della pagina, anche per una linguetta sotto la voce di un altro modulo, e anche per le voci della
  tendina e i collegamenti nascosti), oggi tutte in `menu.py`, che solo lì può nominare le pagine e la condizione di un
  modulo; un modulo le può registrare anche dal suo file (dalla M2, nella sua cartella), da un altro modulo no. Le
  notifiche della campanella: ogni modulo
  registra la sua parte con `agganci.registra_notifiche(modulo, nome, funzione(s, struttura_id, adesso), chiavi=((inizio
  della chiave, area, pagina se la sua non si apre), …), ordine=…)`, nel suo file (Segreteria 10, Sala 20, Comunicazioni
  30, aggiornamenti 40, cruscotto online 45, copie 50, autoriparazione 60), con una lambda che chiama per nome la sua
  funzione (`lambda s, struttura_id, adesso: notifiche(s, struttura_id, adesso)`: chi la sostituisce cambia la
  campanella, `prove_agganci.py`
  lo controlla); `agganci.notifiche` le raccoglie in quell'ordine (`/notifiche.json`,
  `segreteria.notifiche_di`) e `accessi.area_notifica` legge le aree da lì: una notifica nuova si fa nella parte del suo
  modulo, con una chiave che comincia con una delle sue chiavi (una nuova si scrive nella registrazione). Le esportazioni:
  ogni parte (oggi «ambulatori», «sala» e «per medico», di `ambulatori.py`) con `agganci.registra_esportazione(modulo, nome,
  scrivi(libro, c), in_fondo=…)`, con un nome che è un posto della pagina (`agganci.POSTI_ESPORTAZIONI`, gli stessi di
  `esportazioni.PARTI`; un altro è rifiutato) o in fondo; `esportazioni.libro` le chiama per nome e non importa nessun
  modulo. La parte «sala» (e «per medico») va alla Sala (e al nucleo o a Statistiche) nel primo dei passi M6 e M7 che si
  fa: con Ambulatori spento le esportazioni della Sala resterebbero vuote. `agganci.py` non
  importa niente del programma. Le sale e i loro interventi (`servizi.ha_sale`, `interventi_in_sala`, `sale_della`,
  `interventi_periodo`), il titolo del periodo (`servizi.titolo_periodo`) e le voci della checklist (`modelli.voci_checklist`)
  stanno nel nucleo: i nomi di sempre in `sala.py` e `ambulatori.py` portano lì. I nomi dei giorni e dei mesi stanno in
  `calendario.py` (`servizi.GIORNI` e `MESI` sono le stesse liste), e il database lo dice `viste.py` a `comune.py` con
  `comune.registra_database` (`comune.percorso_database`, `cartella_effettiva`, `cartella_dati`): così `comune.py` e
  `pazienti.py` non importano `viste.py` e il nucleo non ha giri. Un legame nuovo fuori regola non si
  aggiunge: si fa con un aggancio, oppure, se proprio serve, si scrive in `confini.txt` con il suo passo e il perché nel
  commit (`prove_confini.py` lo controlla). Un nome di pagina calcolato (`url_for` con una variabile) va scritto per
  intero o in `PUNTI_CALCOLATI` di `prove_confini.py`, con da dove vengono i nomi. Fino alla M2 nessuno importa
  `moduli.py` (la prova lo controlla) e niente si spegne. Dall'unione con la tappa 3 della base (29/11/2026) la
  campanella, la domanda nella pagina e il riquadro dei tasti rapidi sono della cornice, nel nucleo (`_campanella.html`,
  `_domanda.html`, `_tasti.html`; `static/avvisi.js` e `static/domande.js` non si scrivono, come ogni file di `static/`
  del nucleo): le parti delle notifiche registrate in `agganci.py` arrivano alla campanella da `/notifiche.json`, come
  prima, e `comune.senza_risposta` (il «sì» della domanda) è del nucleo, che ogni modulo può usare.
  Il cruscotto online (unito il 28/12/2026) sta nel nucleo: la sua pagina e le sue notifiche sono del Sistema. I numeri
  li prende da Cassa, Ambulatori e dashboard, e da `invii.py` la protezione dei segreti: sono righe di `confini.txt`,
  con
  il loro passo. `viste.ripristina` lo riceve da app.py con `viste.collega(…, cruscotto_invio)`: un import farebbe un
  giro (`cruscotto_invio.py` usa `aggiornamenti.py`, che usa `viste.py`).
- Ogni salvataggio usa il lucchetto condiviso (`LUCCHETTO`); in `invii.py` il lucchetto
  si tiene solo per scrivere nella coda, mai durante l'invio, e la sessione non deve avere
  modifiche in sospeso fuori dal lucchetto.
- Un difetto nei messaggi non deve mai far perdere una prenotazione (try/except intorno a
  `invii.dopo_salvataggio`).
- Schema del database: `modelli.VERSIONE_SCHEMA` (11 dalla 1.10, 12 dalla 1.12.6: le tabelle dei tariffari) e `COLONNE_AGGIUNTE`;
  l'aggiornamento fa prima una copia di sicurezza («prima-della-versione-N») e aggiunge
  colonne e tabelle senza toccare i dati. `_migra_a_8` ricava sesso, data e luogo di
  nascita dai codici fiscali validi già in archivio, senza cambiare quelli scritti. Alla 9
  si aggiungono le tabelle dei turni e, una volta sola (impostazione
  `tipi_turno_iniziali`), i dieci tipi di turno di partenza (`_prepara_tipi_turno`). Alla 10
  le quattro tabelle di Dove si fa, vuote. Alla 11 la colonna `turni.passo`, vuota.
- Fasce dei turni (dalla 1.10): `Turno.passo` (vuoto = le fasce della struttura) e
  `Turno.passo_proprio` (solo i valori di `PASSI_TURNO`, altrimenti None). Tutto in
  `servizi.py`: `base_righe` (righe della tabella = massimo comun divisore fra le fasce della
  struttura, quelle dei turni e i loro orari dall'apertura, mai sotto i 5 minuti),
  `pezzi_colonna` (la colonna divisa nelle sue fasce), `celle_colonna` (le celle, per
  `griglia` e `settimana_medico`), `blocco` (le fasce intere di un appuntamento, per
  `conflitti`, `fuori_turno`, `disponibilita`). `conflitti` e `disponibilita` devono restare
  d'accordo (`prove_110.py` prova la seconda con la prima, ora per ora); modificando un
  appuntamento (`escludi_id`, attivo) non contano le fasce che divideva già con un altro.
  Senza turni a fasce proprie tutto deve restare identico alla 1.9.1: `prove_110.py` lo
  confronta con copie ferme delle funzioni della 1.9.1 (da non toccare). Nei modelli
  `griglia.html` e `settimana.html` la tabella a righe fitte è
  `tbody.fasce-miste` con l'altezza in `--riga`; il nome della prestazione compare solo in
  una cella alta almeno 52 pixel, una cella sotto i 37 è `bassa` (una riga sola).
- Autoriparazione (dalla 1.11): tutto in `autoripara.py`, senza Flask (lo usa l'avvio prima del
  server). L'avvio (`app.principale`) passa prima da `autoripara.entra` (un gestionale solo:
  lucchetto su `gestionale.lock`, `gestionale.pid`, `/salute`) e da `autoripara.all_avvio` (il
  database controllato e, se serve, riparato prima di `crea_sessione`). Regole da non rompere: un
  file del database rovinato non si cancella mai da solo (va in `backup\danneggiati` con il suo giornale,
  `backup.copia_grezza`; dalla 1.12.1 solo *Controllo del programma*, su richiesta e con conferma, toglie
  quelli messi da parte da più di `GIORNI_DANNEGGIATI` giorni con `autoripara.svuota_danneggiati`, mai i
  recenti); con il giornale di un salvataggio interrotto decide SQLite (non si
  controlla la testa del file prima); un database solo occupato non si ripara; «senza perdere
  niente» solo se `_solo_indici` lo dice (una pagina «never used» con righe sono righe perse:
  `_pagina_con_righe`); le copie si aprono in sola lettura (`backup.solo_lettura`) e si verificano
  prima di rimetterle; si chiude un processo solo se `processo_nostro` lo riconosce (percorso intero e
  ora di avvio), mai con `taskkill /T` (chiuderebbe il browser); un gestionale che batte
  (`autoripara.batti`, in `gestionale.pid`) si aspetta, non si chiude; a programma aperto la
  riparazione tiene il `LUCCHETTO` e scrive la copia dentro il file con l'API di backup
  (`backup.metti_al_posto`); dopo un errore «malformed» il controllo è quello completo; il riavvio
  da solo mai durante un aggiornamento e al massimo tre volte in un'ora. `/salute` non tocca database né
  lucchetto. Il server lega la porta da sé (`app.presa_in_ascolto`, senza `SO_REUSEADDR` su
  Windows). Le copie «recenti» (`backup.MOTIVO_RECENTE`) se ne tengono `COPIE_RECENTI`; le altre con
  un motivo restano sempre; la rotazione non cancella mai la copia appena fatta. Se la riga
  `versione_schema` manca, `modelli._versione_dallo_schema` la ricava da tabelle e colonne: una
  versione nuova dello schema va aggiunta anche lì. `prove_autoriparazione.py` crea ogni guasto
  apposta; `GESTIONALE_PORTA` serve solo alle prove (mai la 5000).
- Ambulatori (dalla 1.12): tutto in `ambulatori.py`, calcolato dai turni dei medici (`servizi.Regole`),
  mai ricopiato. La matrice divide la giornata alle `META` (14:00) fra apertura e chiusura della
  struttura; un'ora libera (`MINIMO_LIBERO`) dentro una mezza giornata occupata si segnala, una
  mezza giornata senza nessuno dice solo DISPONIBILE (`libere == []`); in un festivo in cui la
  struttura chiude resta aperta solo la mezza giornata di un turno di un giorno; le sale operatorie
  restano fuori dai conti degli ambulatori (`stanze_della`), ma dalla 1.12.3 la matrice e la
  programmazione le mostrano in una parte loro (`sale_della`, `vista['sale']`, `vista['sala']`): chirurghi
  in turno, interventi attivi (`interventi_attivi`, mai disdetti e non presentati) e chi opera senza turno;
  il testo di una cella della sala è uno solo (`testo_cella_sala`) e i conti `libere`/`parziali` restano
  solo delle stanze. Un giorno che c'è solo per la sala ha le stanze chiuse (`GIORNO_SOLO_SALA`).
  Esportazioni (1.12.3, `esportazioni.py`): giorno, settimana e mese × ambulatori, sala, tutto; i fogli li
  scrivono le stesse funzioni delle pagine (`servizi.esporta_giorno(parte=)`, `foglio_matrice`,
  `fogli_programmazione`, i fogli della sala), dalla M1 attraverso le parti che `ambulatori.py` registra in `agganci.py`
  (`esporta_ambulatori`, `esporta_sala`, `esporta_per_medico`); in «tutto» ambulatori e sala in fogli separati; gli Excel
  classici (`/esporta/`, matrice, programmazione) restano uguali e solo ambulatori, e `prove_112.py` li
  confronta cella per cella con le esportazioni di solo ambulatori. Negli elenchi della sala mai pazienti.
  Dalla 1.12.5 ogni esportazione ha in fondo il foglio «Per medico» (`attivita_per_medico`, `foglio_per_medico`):
  appuntamenti e interventi attivi per medico e giorno, separati, solo numeri; `prove_112.py` (`b_per_medico`) lo
  confronta con un conto fatto a parte. Gli interventi di una mezza giornata della sala sono contati per chirurgo
  (`per_chirurgo`): il numero va sotto il chirurgo che li fa, nella pagina e nell'Excel.
  Pianificazione mensile sale operatorie (dalla 1.12.8, `report_sale.py`, il modello Excel di Giovanni): Excel compilato,
  PDF e modello vuoto sotto `/esportazioni/pianificazione-sale/<aaaa-mm>/`, dalla pagina Esportazioni e da «Stampa e
  scarica» della Sala (`_pianificazione_sale.html`, dietro `puo('statistiche')`). Le righe le fa una funzione sola,
  `pianificazione` (interventi attivi, fasce dell'orologio dalle 08 alle 19 allargate da chi opera prima o dopo, sale
  attive più quelle spente con interventi, il chirurgo fra parentesi quando nella fascia ce n'è più d'uno); l'Excel e il
  PDF la scrivono e basta. Mai pazienti. Il PDF con reportlab e i caratteri di `dati/caratteri` (da
  `strumenti/genera_caratteri_pdf.py`); `prove_report_sale.py` confronta l'Excel con un oracolo minuto per minuto e le
  celle del PDF (pdftotext) con quelle dell'Excel. Dalla revisione del 28/11: MEDICO in ordine alfabetico
  (`ordine_dei_nomi`); nel PDF un giorno resta intero solo se ci sta (`giorno_in_una_pagina`: mai il NOSPLIT su un
  giorno più alto di una pagina, reportlab si ferma) e ogni testo passa da `lettere_pdf` (i caratteri hanno solo le
  lettere latine: le altre diventano un segno simile o «?», mai un buco); l'Excel compilato stampa i giorni interi
  (`scala_e_interruzioni`: interruzioni alla fine dei giorni e scala fissa, perché con «Adatta a» Excel le ignora); il
  modello vuoto senza mese nella testata. Dalla 1.12.9 anche del giorno e della settimana (dal lunedì alla domenica):
  `pianificazione(..., periodo)` cambia solo l'intervallo (`intervallo`), le righe di un giorno sono le stesse in ogni
  periodo; indirizzi `/esportazioni/pianificazione-sale/<giorno|settimana>/<aaaa-mm-gg>/compilata.xlsx|pdf` (quelli del
  mese restano com'erano); il giorno in A4 fino a `SALE_IN_A4` sale (`in_a3`), altrimenti e per settimana e mese A3; il
  modello vuoto solo per il mese. Nel PDF DATA, GIORNO e FASCIA ORARIA mai sotto `MINIMI_PDF` (`larghezze_pdf`). Nelle
  voci di «Stampa e scarica» «Pianificazione sale…»: le linguette di Ambulatori hanno già «Pianificazione della
  settimana». La licenza di ReportLab (e di charset-normalizer) è in
  `static/icone/LICENZE.txt`. Le tendine dei comandi della pagina restano dentro lo schermo e non finiscono sotto il
  menu a sinistra (`gestionale.js`, `dentro`, anche aperte passandoci sopra); con la tastiera la freccia giù le apre
  anche
  dopo Esc (toglie «chiuso», revisione dell'unione con la tappa 3). Nei moduli (dall'unione con la M1, 28/11)
  `report_sale.py` e `_pianificazione_sale.html` sono di Statistiche e report: app.py che la registra e le due pagine
  della Sala che
  includono il pezzo sono righe M5 di `confini.txt` (lì si decide l'aggancio per i comandi di un modulo nelle pagine di un
  altro).
  La regola «una stanza ospita un medico alla volta» è una sola, `anagrafiche.stanza_gia_assegnata`,
  usata dalla scheda del turno e da `/ambulatori/metti`.
  «Togli» non cancella mai la storia: un turno che veniva da prima si chiude la domenica precedente.
  La scheda del turno torna alla pagina di partenza con `torna` (solo indirizzi interni,
  `destinazione_sicura`). Destinatario e chi compila la matrice sono testi fissi
  (`DESTINATARIO`, `COMPILATO_DA`). Negli Excel ogni testo passa da `testo_excel` (anche i nomi
  che cominciano con «=», che altrimenti diventano formule).
- Riepilogo live (dalla 1.12): tutto in `live.py`; il JSON di `/riepilogo-live.json` contiene solo
  conteggi, orari, stanze e medici, mai un dato di pazienti (`prove_112.py` lo controlla con i nomi
  inventati): chi aggiunge un campo lo tiene così (il cruscotto online ha i suoi pacchetti,
  `cruscotto_online.py`). La pagina si rinnova con `fetch` di se stessa ogni minuto; `?schermo=1` toglie il menu.
  Dalla 1.12.2 gli appuntamenti attivi di oggi sono in quattro gruppi che devono sommare al totale
  (`live.stato_visita`: fatto, in corso, da segnare, da fare), anche stanza per stanza: un gruppo
  nuovo si aggiunge lì e in `prove_112.py`, che controlla le somme a dieci ore diverse. Le frasi
  (`riassunto` e `frase` di ogni stanza) e le posizioni della linea del tempo (`linea`, `asse`, in
  percento) le calcola `live.py`, non la pagina. Nei rettangoli delle visite solo orario e stato,
  mai nomi. I conti sono solo delle stanze della pagina (`stanze_della`, senza sale operatorie), così
  le stanze sommano al totale; una stanza è «chiusa» solo se la struttura chiude e lei non ha turni
  né appuntamenti (un turno di un giorno nel festivo la apre). Le classi di questa pagina e del
  riepilogo del periodo hanno il prefisso `gr-` (`gr-fatto`, `gr-in-corso`, `gr-turno`…) e `quando-`,
  perché `turno`, `in-corso` e `adesso` esistono già in altre pagine con un altro aspetto; nel tema
  scuro le eccezioni (asse, mezze giornate tratteggiate) sono ripetute in `tema-scuro-correzioni.css`,
  perché le regole generate con `html.scuro` vincerebbero. Sulla pagina le notifiche non si chiedono
  (`static/avvisi.js`, `body.pagina-live`; la campanella c'è ma nascosta, `pagina_live` in `base.html`): non viste,
  risulterebbero viste anche nelle altre pagine.
  Dopo la mezzanotte il rinnovo vede un altro `data-giorno` e ricarica tutta la pagina; dalla tappa 1 della base
  `data-giorno` contiene anche la versione («2026-12-10 1.13»), così dopo un aggiornamento la pagina rimasta aperta
  su un altro PC passa da sola alla versione nuova entro un minuto (`prove_112_browser.py` lo prova con l'orologio
  della pagina mandato avanti, e controlla che ogni richiesta resti in `/riepilogo-live`, `/static/`, `/logo/`).
- Riepilogo del periodo (dalla 1.12.2): `ambulatori.riepilogo_periodo`, `/ambulatori/riepilogo` (`.xlsx`,
  `.json`). Ore di turno = turni effettivi della stanza uniti (`unisci_intervalli`); ore occupate = la
  parte dei turni coperta dagli appuntamenti in `STATI_OCCUPANO` (il non presentato tiene il posto, il
  disdetto no), il resto è «fuori turno». I cinque gruppi (`gruppo_periodo`) sommano al totale per stanza,
  per giorno e per medico; totali = somma delle stanze = somma dei giorni: `prove_112.py` lo confronta con
  insiemi di minuti contati a parte. Al massimo `MASSIMO_GIORNI_RIEPILOGO` giorni. Gli articoli davanti ai
  numeri passano da `_dal`, `_al` e `il_percento` (lo 0, l'8, l'11, l'80%). Le ore di un medico sono
  l'unione dei suoi turni del giorno su tutte le stanze, mai la somma stanza per stanza; i minuti dopo la
  mezzanotte vanno nel giorno dopo (si leggono anche gli appuntamenti del giorno prima del periodo), ma
  l'appuntamento conta nel giorno in cui comincia; un giorno con turni o appuntamenti non disdetti non è
  chiuso; le stanze disattivate entrano (`stanze_del_periodo`) se nel periodo avevano appuntamenti (anche
  solo la coda), e i loro turni contano solo fino al loro ultimo appuntamento non disdetto (la data dello
  spegnimento non è scritta da nessuna parte e i turni restano validi). Dalla 1.12.6 lo stesso conto per la sala operatoria
  (`riepilogo_periodo(..., parte='sala')`, parole in `PAROLE_RIEPILOGO`; senza parte identico a prima), con le schede
  *Ambulatori* / *Sala operatoria*, e il *Riepilogo del periodo* della dashboard sotto `/riepilogo-live/statistiche`
  (`pagina_riepilogo(cruscotto=True)`): come il riepilogo live mai dati dei pazienti, e con `?schermo=1` (la pagina e
  la dashboard stessa) nessun collegamento fuori da `/riepilogo-live*`, `/static/`, `/logo/` (è quello che lascia passare
  il portiere della rete locale). Nella dashboard non si usa il nome «Statistiche»: è la pagina del menu, che conta in
  un altro modo. Con una sola stanza o sala le frasi vanno al singolare (`PAROLE_UNA`, anche «di turno nella stanza» e
  la nota in fondo), e così il riepilogo live con una sola stanza.
- Tariffari dei medici (dalla 1.12.6): tutto in `tariffari.py` (lettura degli Excel, proposte, prezzi, controllo per
  medico, pagine); i file veri dei tariffari restano fuori dal progetto e si caricano dal programma, prove ed esempi
  usano nomi e prezzi inventati. Il prezzo proposto nella prenotazione: convenzione, poi tariffario del medico
  (`prezzi_dei_medici`, chiave `medico:<id>` in `cassa.mappa_tariffe`), poi listino; un pacchetto non vale come prezzo
  della seduta. Un medico o una prestazione usati da un tariffario non si eliminano. `prove_tariffari.py`.
- Cruscotto online (dalla 1.12.11): i pacchetti in `cruscotto_online.py`, le buste e i segreti
  in `cruscotto_busta.py`, l'invio in `cruscotto_invio.py`, *Configura → Cruscotto online* in `cruscotto_configura.py`,
  la pagina in `static/cruscotto_online/`. Che cosa fa è nel `LEGGIMI.md`. Le regole:
  - dal PC escono solo i numeri della lista chiusa e, unico testo scritto a mano, il nome della struttura: mai nomi di
    pazienti, medici o stanze né testi liberi. La lista è lo schema di `controlla_pacchetto`, ripetuto uguale nella
    pagina (`CruscottoOnline.controlla`): un numero nuovo va in tutti e due e nei vettori
    (`strumenti/genera_cruscotto_vettori.py`, da rilanciare: il JSON mai a mano);
  - al Reparto mai un incasso, nemmeno la parola o «€»;
  - il testo dei dati mai come HTML: solo `createElement`, `createElementNS` e `textContent`, mai `innerHTML` e simili;
    script, stili e caratteri mai da fuori (la regola CSP nel `<meta>`);
  - nella pagina i conti e la crescita stanno in un posto solo (`insieme`, `numeriDi`, `confronto`, `crescita`); numeri
    e linee li muove solo `muovi`;
  - `cryptography` si importa solo in `cruscotto_busta.py`, dentro le funzioni: senza, il programma parte lo stesso;
  - la pagina è una linguetta di Configura, dopo Email e WhatsApp, solo sul PC principale (Sistema nel censimento di
    `accessi.py`); «Cambia la chiave» e «Togli i dati» vogliono il sì della domanda (`comune.senza_risposta`), e le sue
    notifiche si registrano in `agganci.py` come quelle dei moduli;
  - chiavi, permesso e collegamenti mai in `gestionale.log` o negli errori; nelle prove solo inventati, e mai il GitHub
    vero;
  - `nomi_stanze` (la chiama anche `pacchetto_storico`) prende da sé `LUCCHETTO`, che non è rientrante, e salva: mai
    chiamare una delle due con `LUCCHETTO` già preso (il programma si ferma) o con modifiche non ancora salvate
    (salverebbe anche quelle).
  Le prove: `prove_cruscotto_online.py`, `prove_cruscotto_invio.py`, `prove_cruscotto_online_browser.py`.
- Accesso dagli altri PC della rete (dalla 1.12.10, `accessi.py`, richiesta di Giovanni del 22/11/2026): spento di
  partenza; il PC principale resta su 127.0.0.1:5000 senza accesso e con tutte le pagine (con la rete spenta le sue
  pagine sono
  quelle di prima, byte per byte). Acceso da *Configura → Aree e accessi* (`/configura/accessi`, l'ultima linguetta
  di Configura, e il bottone in Impostazioni), il programma ascolta anche su 0.0.0.0:<porta della rete> (5080) con un server suo (`AscoltoRete`,
  fili e limiti suoi). «Dalla rete» = la presa della rete, un'intestazione di un portiere (X-Forwarded-For, Forwarded,
  X-Real-Ip, X-Forwarded-Host: per questo `crea_server` ha `clear_untrusted_proxy_headers=False`) o un indirizzo non del
  PC. Utenti, aree e livelli («solo guardare» = solo GET) fra le impostazioni (`rete_utenti`, JSON: id casuale,
  impronta della password di werkzeug); nessuna tabella nuova. Ogni pagina (funzione di Flask) ha la sua area in
  `accessi.CENSIMENTO`, uno solo: una pagina nuova va scritta lì (una che manca dalla rete è rifiutata come il
  Sistema, e `prove_accessi.py` cade). Il Sistema (aggiornamenti, copie e ripristino, controllo del programma,
  impostazioni, la pagina degli accessi) mai dalla rete. Ricerca dei pazienti, luoghi e codice fiscale servono a più
  aree (`SERVIZIO_PAZIENTI`); la ricerca dei pazienti (`RICERCA_PAZIENTI`, dà tutta l'anagrafica) senza i Pazienti solo
  con Agenda, Segreteria o Dove si fa da modificare (`livello_ricerca_pazienti`; nei modelli `puo_cercare_pazienti()`
  intorno al campo «Cerca in anagrafica», e `dovesifa._paziente` non dà il paziente dell'indirizzo). Un modulo che vale
  anche per un'altra area si scrive in `ANCHE_PER` (oggi: «Manda» il promemoria delle Conferme per la Segreteria). Una notifica nuova ha una chiave che comincia con una delle chiavi della
  sua parte registrata in `agganci.py` (dalla M1: lì c'è anche la sua area; prima era `AREA_NOTIFICHE`); un
  Excel o un documento nuovo va in `REGISTRA_LETTURE`. Nei modelli e nelle pagine `puo('area')` e
  `puo_cambiare('area')` (sul PC sempre vero): la prenotazione cambia la scheda di un paziente che c'è già solo con
  `puo_cambiare('pazienti')` (`pazienti.trova_o_crea(aggiorna=)`), importo e convenzione solo con la Cassa, lista
  d'attesa e appunti solo con la Segreteria. I `{% if puo(...) %}` si scrivono al posto di una riga vuota, così
  sul PC l'HTML resta identico (o dentro una riga, come `{% if puo('cassa') %}<a …>…</a>{% endif %}`). Quello che è di
  un'altra area resta di quella anche dentro le pagine e i file (revisione del 22/11): importi, convenzioni e incassi
  solo con la Cassa (stampa del giorno senza la colonna Importo, `servizi.esporta_giorno(con_cassa=)` senza CONVENZIONE
  e IMPORTO, elenco del giorno, «da incassare» della chiusura); nomi e telefoni degli appuntamenti da spostare di
  un'assenza o di una chiusura solo con l'Agenda (`anagrafiche.elenco_da_spostare`); lista d'attesa e appunti cambiano la
  scheda di un paziente solo con `puo_cambiare('pazienti')`, come la prenotazione. Sessioni della rete sul server (`Sessioni`, `sessioni-rete.json` accanto a
  `chiave-sessione`, nella cartella dei dati), chiave dei cookie casuale (mai più `gestionale-locale`), tentativi
  bloccati per PC e nome, per PC con nomi qualsiasi (`TENTATIVI_PC`) e per nome (`Tentativi`: il tentativo si conta prima
  di provare la password con `prenota`; voci con un tetto, sfoltite al più una volta al minuto; `bloccati()` in un
  passaggio; a un PC bloccato `controlla_accesso` risponde senza leggere il database), sessioni legate al PC da cui si è
  entrati e al massimo `MASSIMO_SESSIONI` per utente, password con `problema_password` (anche almeno 6 lettere, 4 diverse,
  non fatte solo di parole di `VIETATE`), registro per giorno in `accessi/` (i tentativi sbagliati dallo stesso PC al
  massimo una riga al minuto, `annota_sbagliato`; la pagina mostra gli ultimi 7 giorni, letti dalla coda dei file). Regole da non rompere: ogni pagina nuova (funzione
  di Flask) ha la sua area nel censimento; il Sistema mai dalla rete, anche le sue parti dentro le pagine di un'area
  (`SISTEMA_DENTRO`: la casella email e il token WhatsApp di `/invii`, con prove e registrazione del numero; nella
  pagina dietro `{% if puo('sistema') %}`); il PC principale senza accesso e con le pagine di prima. I due server di
  waitress: sul PC `accessi.LIMITI_SERVER` (13 MB, 20 collegamenti, 30 secondi), sulla rete `LIMITI_RETE` (13 MB, 100
  collegamenti, 10 secondi) con al massimo `COLLEGAMENTI_PER_PC` (12) aperti insieme dallo stesso indirizzo
  (`canale_con_limite`; non contano gli indirizzi 127.*, cioè i portieri), e tutti e due non tolgono le intestazioni dei
  portieri. Un file Excel caricato (Importa da Excel, tariffari, strutture del gruppo) passa prima da
  `comune.controlla_excel_compresso` (troppo grande scompattato, o troppo compresso: rifiutato), e Importa da Excel lo
  legge in sola lettura (`importa._leggi_foglio`, con il lettore dei fogli di openpyxl: attenzione aggiornando openpyxl;
  `prove_accessi.py` confronta le righe con la lettura di prima, copiata nella prova); la porta della rete si salva solo dopo un'accensione riuscita, `accessi.applica` si
  richiama dopo un ripristino o una riparazione, all'avvio con la porta occupata si riprova (`RIPROVE_AVVIO`,
  `PAUSA_AVVIO`) in un filo a parte: la rete non deve mai fermare l'avvio del PC principale. Dagli altri PC un
  indirizzo in numeri va sempre bene sulla porta della rete (il DNS rebinding passa da un nome), un nome solo se è del
  PC (`nomi_del_pc`, rifatti ogni minuto) o scritto in «Altri nomi». La password salvata della casella email si toglie
  se cambiano server, porta, sicurezza o nome utente senza riscriverla (`invii.casella_cambiata`). Nella prova
  (`prova.py`) l'accesso dalla rete si prova sulla 5085, mai sulla 5080 della clinica né sulle 5000-5009 e 5050-5059,
  con un cookie suo (`prove_prova.py` lo controlla, anche con la prova avviata davvero).
  Secondo giro della revisione (22/11): una copia rimessa non riporta indietro gli accessi (`CHIAVI_RETE` lette prima del
  ripristino, o da `accessi-rete.json` accanto al database dopo una riparazione e all'avvio: `istantanea`, `ricorda`,
  `dal_file`, `rimetti`; ogni salvataggio degli accessi chiama `ricorda`); senza il file la rete resta spenta. Spegnere
  l'accesso dalla pagina fa uscire tutti (`sessioni.svuota`). Il riquadro rosso della porta solo con la rete accesa e non in
  ascolto (`AscoltoRete.errore`; l'errore della volta è `errore_cambio`). Firewall: `comandi_firewall` toglie tutte le
  regole del programma (Windows crea regole di BLOCCO dopo «Annulla»/«No») e mette quella per programma e porta,
  `profile=private,domain`; la pagina dice l'ultima richiesta arrivata da un altro PC (`ultimo_da_fuori`). «Solo
  guardare»: `segna_moduli` (in `dopo_la_risposta`, solo dalla rete) mette `data-solo-guardare` su ogni `<form
  method="post">` che l'utente non può salvare, e `gestionale.js` lo spegne; una pagina nuova non deve fare niente, ma un
  modulo che salva con `fetch` deve mostrare il motivo del 403 (il JSON `errore`), e una parte che salva senza modulo
  (la griglia dei turni) prende sul suo contenitore `data-solo-guardare="{{ solo_guardare('area') }}"` (vuoto sul PC e
  per chi può salvare): il suo script non apre niente, `gestionale.js` mette il motivo nel title e nella riga in cima;
  i comandi che cambiano qualcosa senza modulo («Aggiungi», gli Strumenti dei Turni) stanno dietro `puo_cambiare`. Per
  una pagina di più aree (il cambio di stato: Agenda o Segreteria; `ANCHE_PER`) la riga, il title e il rifiuto dicono la
  parte da cui viene il livello (`nome_della_parte`). La ricerca rapida della barra c'è solo se una delle pagine dei suoi
  risultati si apre (`ricerca_utile`, `PAGINE_RICERCA_RAPIDA`: un risultato nuovo di `cerca_tutto` verso un'altra pagina
  va scritto lì, `prove_accessi.py` le confronta con gli `url_for` della ricerca), e il giro della guida sullo schermo
  finisce con «La guida con le immagini» solo se `guida.articolo` si apre (`passi_json`, l'articolo vuoto). Pezzi di un'altra parte: cose da fare
  e lista d'attesa nella scheda del paziente con la Segreteria, appunti del giorno con la Segreteria
  (`segreteria.appunti_del_giorno`), ricerca dei pazienti intera solo con Pazienti o Agenda (agli altri nome, nascita e
  telefono), prezzo di listino con `puo_cambiare('cassa')`, tariffario del medico con la Cassa. Statistiche e report
  (predefinito deciso, piano/ESECUZIONE.md): nomi, telefoni, email e note dei pazienti solo con Pazienti o Agenda
  (`cruscotto.con_pazienti`, `servizi.esporta_giorno(con_pazienti=)`), importi e incassi solo con la Cassa, colonne tolte
  (`cruscotto.togli_colonne`), sul PC tutto come prima. Il rifiuto e la pagina d'attesa dicono `PERCORSO_PAGINA`
  («Configura → Aree e accessi», la linguetta). Menu e accessi insieme (dall'unione con la tappa 2): `accessi.py`
  registra la linguetta «Aree e accessi» in Configura (sezione sua «accessi», con `menu.registra_sezioni`; condizione
  `sul_pc_principale`), e app.py dà al menu la condizione per pagina `accessi.si_apre` (`menu.condizione_per_pagina`):
  dalla rete voci, linguette, voci della tendina Aiuto e collegamenti nascosti dei tasti ci sono solo se la loro pagina
  si apre per l'utente (l'area della pagina presa dal censimento, `area_della_pagina`: il Sistema mai), e una voce la cui
  pagina non si apre porta alla prima sua linguetta che si apre, senza il tasto (Configura a chi ha solo Email e
  WhatsApp); sul PC sempre vera, e il menu è quello della tappa 2. Una pagina nuova non va scritta in nessuna lista del
  menu: basta il censimento. Nascondere non protegge: protegge `controlla_accesso`. La riga dell'utente («Entrato da un
  altro PC come», il nome, «La mia password», «Esci») sta nella barra in alto (`_barra.html`, `_utente_rete.html`):
  le pagine senza menu (accesso, password, fogli, Modo schermo) non l'hanno, e il rifiuto (`PAGINA_NO`) resta una
  pagina a sé. Nella pagina le cose da
  tecnico stanno in `<details class="per-assistenza">`, gli utenti in `<details>` chiusi (aperto quello appena salvato,
  `?aperto=`).
- Popup dell'aggiornamento (dalla 1.12.6): `aggiornamenti.popup_aggiornamento` decide, `_popup_aggiornamento.html` lo
  mostra (incluso in `base.html`); solo con `installato()`, mai nella dashboard (le pagine del Modo schermo del
  censimento di `accessi.py`, dalla revisione della M1; prima `live.*`), nelle stampe, nella
  guida e nella pagina degli aggiornamenti. Il pulsante è il POST di «Aggiorna adesso», nient'altro.
- Stampe (dalla 1.12): il foglio del giorno è una `table.impaginazione` con testata in `thead` e
  piede in `tfoot` (il browser li ripete su ogni pagina); il numero di pagina viene dai margin box di
  `@page` in `stile.css`. Le colonne di partenza del foglio sono `viste.COLONNE_DI_PARTENZA`: una
  colonna nuova si aggiunge a `COLONNE_STAMPA` ma non a quelle di partenza (una prova conta le
  intestazioni di serie). Gli Excel passano tutti dagli aiuti di `comune.py` (titolo, intestazione,
  stampa A4, piede): un export nuovo li usa, non si inventa uno stile suo. Dalla 1.12.4 (l'anteprima delle
  esportazioni stampate): `imposta_stampa_excel` mette testata e piede a 0,25 pollici (mai i 0,5 di openpyxl,
  coprono il titolo); `una_pagina_se_manca_poco` dopo la stampa per i fogli che altrimenti lasciano una seconda
  pagina quasi vuota; ogni carattere ha il nome (`carattere_excel`, in `ambulatori.py` `_carattere`); in una
  cella unita il testo non esce, quindi va a capo con la riga alta quanto serve. Il planning del giorno sceglie
  il verso dalla larghezza della sola tabella (`PIXEL_A4_VERTICALE`), unisce le fasce di piu' righe, e il foglio
  della sala usa `griglia(..., solo=di_sala)`. Gli articoli davanti ai giorni passano da `servizi.dal_giorno` e
  `al_giorno` (dall'8, all'11). Per guardare le stampe senza Excel: LibreOffice (`soffice --headless
  --convert-to pdf`) e `pdftoppm`, come per l'anteprima della 1.12.4.
- Certificati dei siti (dalla 1.12): `comune.contesto_tls` (sistema + elenco Mozilla di `certifi`,
  dentro l'eseguibile con `collect_data_files` in `gestionale.spec`, + `certificati.pem` accanto
  al database) lo usano aggiornamenti ed email; `certifi` sta in `requirements.txt` e
  `prove_installato.py` controlla che sia dentro l'eseguibile. Mai `ssl.create_default_context()`
  da solo: su Windows l'elenco delle radici si riempie solo quando le incontra Edge.
- Turni del personale: le regole stanno solo in `personale.py` (sovrapposizioni anche con
  la notte del giorno prima, riposi e assenze tutto il giorno, riposo sotto le 11 ore solo
  avvisato). Cambio dell'ora (dalla 1.12.1): le date stanno solo in `calendario.cambio_ora` e i
  minuti veri in `calendario.minuti_veri`; li usano `TurnoPersonale.minuti`, `personale.riposi` e
  `personale.avvisi_celle`. Ogni altro punto che misura un tempo fra due orari dei turni passa da lì,
  mai da `fine - inizio`; `prove_18.py` confronta tutto con il fuso di Roma di Python (la regola è
  scritta a mano perché l'eseguibile non ha `tzdata`). In `turni.js` il codice scritto da tastiera
  (`nuovoBuffer`) separa i codici scritti di seguito: il più lungo con cui comincia il testo, poi
  il resto da capo. `static/turni.js` manda la richiesta a `POST /personale/turni/cambia` e
  ridisegna quello che risponde, una richiesta alla volta (coda). La risposta porta lo
  stato di prima delle celle cambiate; *ripristina* (Annulla) è tutto o niente. Il disegno
  della cella è due volte, nella macro `contenuto()` di `_personale_cella.html` e in
  `chipCella()` di `turni.js`: se si cambia uno, va cambiato l'altro (le prove nel browser
  lo controllano). La struttura scelta arriva da `request.values`: nelle richieste JSON va
  nell'indirizzo (`?struttura=`). Attenzione a `data_da(x, None)`: senza data dà oggi.
- Dove si fa: tutto in `dovesifa.py`. La ricerca è una sola (`cerca`), per la pagina, per i
  pezzi chiesti mentre si scrive e per la ricerca rapida del menu (`per_ricerca_rapida`,
  dentro un try: un guasto lì non ferma la ricerca dei pazienti). L'indice delle prestazioni si
  rifà solo quando cambia l'impostazione `catalogo_versione`: chi cambia strutture del gruppo,
  prestazioni o sedi chiama `segna_cambio(s)`. Risultati e scheda della struttura sono
  `_dove_risultati.html` e `_dove_scheda.html`, gli stessi nella pagina intera e nei pezzi
  (`/dove-si-fa/risultati`, `/dove-si-fa/scheda/<id>`): `static/dove.js` li inserisce come
  arrivano, quindi ogni dato va scritto nei modelli con l'escape di Jinja (mai `|safe`); il
  colore della struttura passa da `colore_sicuro`, i siti da `sito_valido` (solo http/https).
  Importando una versione nuova del file: stessi id per gli stessi nomi (`chiave`), recapiti
  del foglio Strutture solo dove mancano, prestazioni tolte con `voce_id` messo a vuoto nel
  registro (`Indirizzato` copia i nomi). Eliminando o unendo pazienti, anche `Indirizzato`
  segue (in `pazienti.py`).
- Email (dalla 1.9.1): qualsiasi casella SMTP. I tipi di casella (`invii.CASELLE`: casella del
  sito della clinica, Aruba, Gmail, altro server) servono solo a proporre server, porta e
  sicurezza e a scegliere istruzioni e consigli: si salva quello che c'è nei campi. Le
  impostazioni salvate con la 1.9 non hanno il tipo: `tipo_casella` lo ricava dal server (Gmail
  resta Gmail), quindi non serve migrazione. Non c'è un server di partenza (fino alla 1.9 era
  smtp.gmail.com). Gli spazi si tolgono dalla password solo per Gmail (la password per le
  app); `email_accesso` vuoto vuol dire l'indirizzo; con `email_senza_password` non si fa
  l'accesso. Il server proposto per la casella del sito (mail. + il dominio) si calcola in
  `invii.server_proposto` e, mentre si scrive, in `serverPerTipo()` di `gestionale.js`: se si
  cambia uno, va cambiato l'altro (i valori dei tipi arrivano alla pagina in `#caselle-email`).
  Dalla 1.12.6 l'indirizzo della clinica per i pazienti è segreteria@clinicaposillipolongevity.it
  (`servizi.EMAIL_POSILLIPO`): le informative in `modelli_email/` non hanno più la Gmail, e `servizi.email_segreteria`
  (all'avvio, una volta sola) cambia struttura, informative di prima salvate nelle regole (`INFORMATIVE_PRIMA`, dalle
  impronte) e testi; mai la casella da cui partono (`email_utente`) né il registro degli invii. Un'informativa nuova
  in `modelli_email/` cambia l'impronta: quella vecchia va aggiunta a `INFORMATIVE_PRIMA` se va sostituita in clinica.
  Il recapito alla fine dei messaggi ai pazienti è uno solo, `servizi.recapito` (telefono ed email della struttura):
  un messaggio nuovo lo usa, non scrive «ci contatti» da sé. `invii.ha_la_gmail` segnala gli allegati che hanno ancora
  la Gmail; `prove_15.py` (`j_segreteria_ovunque`) controlla che la Gmail non sia in nessuna comunicazione.
  `manda_email` traduce ogni errore in un testo che dice cosa correggere e decide se riprovare
  (`permanente`: password, SSL sulla porta sbagliata, certificato di un altro nome, mittente o
  destinatario rifiutati); `spiega_accesso_rifiutato` dà il consiglio secondo il fornitore.
- WhatsApp: «Registra il numero» (`invii.registra_numero`) manda il PIN a Meta e non lo
  salva mai, nemmeno nel registro; cambiando l'ID del numero `wa_registrato` si azzera.
- Menu e cornice (dalla tappa 2 della base): voci, linguette, tendina Aiuto e collegamenti nascosti stanno solo in
  `menu.py`, con per ogni voce la funzione della pagina (`endpoint`), gli argomenti che porta dalla pagina aperta
  (`struttura`, `giorno`, `giorno_data`, `mese`), parola, icona (un nome di `_icone.html`; una nuova con
  `strumenti/genera_icone.py`), sezioni che la accendono, condizione (la Sala: `ci_sono_sale`), `data-tasto`,
  `data-guida` e contatore. Una voce nuova (anche di un modulo) si aggiunge con `menu.registra_voce(gruppo, chiave,
  endpoint, parola, argomenti, icona=…, sezioni=…, modulo=…)` e le sue pagine con `menu.registra_linguetta(chiave,
  endpoint, parola, argomenti, sezioni=…, sotto=…, pagine=…, condizione=…, modulo=…)` (il modulo dalla M1: vedi Moduli): rifiutano una sezione, una chiave o un tasto già presi
  (ogni pagina accende una voce sola), una linguetta che si accenderebbe fuori dalla sua voce e una voce senza icona o
  con un'icona che non c'è in `_icone.html` (`menu.collega` le legge); nessun modello si tocca. Una linguetta si accende
  per sezione e, con `pagine=` (le funzioni, `request.endpoint`), solo in quelle pagine: così più linguette stanno sulla
  stessa sezione (la Cassa nella tappa 6). La condizione vale per voci, linguette, voci della tendina e collegamenti
  nascosti (con il loro tasto), e così la condizione per pagina (`menu.condizione_per_pagina`, da app.py:
  `accessi.si_apre`; dalla rete una voce la cui pagina non si apre porta alla prima sua linguetta che si apre, senza
  tasto). La linguetta di un modulo sotto la voce di un altro si accende su una sezione sua, data con
  `menu.registra_sezioni(voce, sezioni)` (che rifiuta una sezione di un'altra voce). Le parole si scrivono con
  `menu.testo` (l'apostrofo resta com'è). Il disegno è la cornice della veste nuova (tavole Nefro-*): `_menu.html` il
  menu a sinistra (248 px; sotto 1200 px solo icone e le iniziali della struttura al posto del logo; sotto 600 px una
  riga in alto), con un solo `<nav class="menu …" aria-label="Pagine">` (la guida e le prove lo cercano; dentro nessun
  altro `<nav>`) e il collegamento nascosto del tasto E; `_barra.html` la barra in alto (percorso, ricerca rapida con
  gli stessi id, dalla tappa 3 la campanella di `_campanella.html`); `_tasti.html` il riquadro dei tasti rapidi (fino
  alla tappa 3 `_notifiche.html`, con le notifiche a scomparsa); `_linguette.html` le linguette della voce accesa, fatte con il pezzo di
  `_pezzi.html` (la riga piccola di prima nel title). Tutti chiedono lo stesso `menu_della_pagina()`, fatto una volta
  per pagina. La voce e la linguetta accese hanno `aria-current` (niente classe `attivo`); `data-tasto` resta il primo
  attributo del collegamento (`prove_19.py`, `strumenti/prove_installato.py`). Regola `data-cornice`: ogni pezzo della
  cornice sta in un contenitore con `data-cornice="<tipo>"` (`menu`, `barra`, `linguette`, `campanella`, `messaggi`,
  `tasti`, dalla tappa 3 `domanda`), altrimenti `confronta_rami.py` lo conta nel confronto di ogni pagina; `base.html` legge il blocco `menu` una
  volta (`self.menu()`) e mette la cornice solo se non è vuoto: le 13 pagine senza menu (i 9 fogli da stampare, le 2
  della dashboard nel Modo schermo, l'accesso e la propria password dagli altri PC) svuotano solo quel blocco, e una
  pagina può svuotare `barra`, `linguette` o `messaggi` (`prove_senza_menu.py` vuole lo stesso numero qui e in
  `base.html`). In stampa la cornice sparisce (`veste.css`, `@media print`, e
  la griglia solo a schermo): le 8 pagine che si stampano e i 9 fogli restano identici in PDF. Le regole del menu di
  prima (`.menu` di `stile.css` e `tema-scuro.css`, dallo strato) arrivano ancora sul nav: `veste.css` riscrive ogni
  proprietà che cambiano, e la tendina Aiuto si apre ancora con le loro regole (mai `display` sulla tendina in
  `veste.css`). `dove.js` mette la scheda sotto la barra in alto (`[data-cornice="barra"]`), non sotto il menu.
  `prove_menu.py` confronta le voci con il menu del ramo principale (`prove_menu_principale.html`).
- Domande (dalla tappa 3 della base): mai `confirm(` né `alert(` (`prove_domande.py` li cerca in modelli e script).
  Una domanda si scrive sul bottone o sul modulo: `data-conferma="<testo>"` e `data-conferma-si="<verbo del sì>"`
  («Elimina», «Togli», «Annulla il pagamento»…), con l'escape di Jinja (mai dentro un testo di JavaScript: un apostrofo
  lo rompeva); da uno script `chiedi(testo, {si: 'verbo'})`, che rende una promessa (come in `turni.js`). La fa la
  finestra unica di `_domanda.html` con il controllo di `static/domande.js` (che parte per primo, nella testa di
  `base.html`): con il sì `requestSubmit(bottone)`, mai `form.submit()` (si perderebbe il bottone premuto), e il campo
  `risposta=si` solo per quell'invio, messo dallo script. Una pagina con una domanda deve avere la cornice (le pagine
  senza menu non hanno la finestra). Se la domanda cancella o cambia dati, il programma prima di scrivere fa `if
  senza_risposta(): return redirect(...)` (`comune.py`: niente cambia e lo dice, `NON_CAMBIATO`) e la domanda va in
  `prove_domande.py` (`ELENCO` e un caso in `CASI`); le prove senza browser che fanno quella richiesta mandano
  `'risposta': 'si'`. Il nome non è `conferma`: quello è la spunta di Ripristina e di Unisci. Fuori dal segno solo
  l'importazione (fa prima la copia), le domande dei Turni (Ctrl+Z) e il JSON di `dove.js`.
- Campanella e messaggi in basso (dalla tappa 3 della base): tutto in `static/avvisi.js`, nella testa di `base.html`
  dopo `domande.js` (Turni e Dove si fa mandano messaggi già mentre la pagina si carica). La campanella
  (`_campanella.html`, nella barra in alto, `data-cornice="campanella"`) prende il posto delle notifiche a scomparsa: il
  pannello ha l'id e l'indirizzo di prima (`id="notifiche"`, `data-indirizzo` di `/notifiche.json`, la cui forma non
  cambia: dagli altri PC la filtra `accessi.py` come prima), gli avvisi li scrive solo lo script (mai il programma: hanno
  dei nomi), «Fatto» e «Domani» sono le richieste di prima (POST con `X-Richiesta: notifica`; rifiutate, l'avviso resta e
  il motivo va in rosso in basso). Il numero conta gli avvisi non chiusi, rosso se fra loro ce n'è uno rosso; la × li
  chiude finché la scheda è aperta (`notifiche-chiuse`); il pannello si apre da solo quando c'è un avviso non visto
  nelle ultime 2 ore (`notifiche-viste`), ma al più una volta ogni 2 ore (`campanella-da-sola`), senza prendere il fuoco,
  e si richiude dopo 15 secondi (non con il mouse sopra). Non si apre da solo sopra quello che si sta usando (revisione
dell'unione con la tappa 3): con una tendina dei comandi della pagina o i suggerimenti di un campo aperti aspetta che si
chiudano (`inUso`, ogni mezzo secondo), e aperto da solo si richiude se se ne apre uno; un riquadro nuovo che il pannello
può coprire (sotto la barra in alto) va in `IN_USO`. Nel riepilogo live niente richieste e campanella nascosta. I
  messaggi in basso: una funzione sola, `avvisa(righe, livello, azione)` ('ok', 'avviso' giallo, 'errore'; azione
  `{etichetta, fai}`), per i messaggi del programma (la zona «Messaggi» di `base.html`, che lo script prepara) e per
  Turni, Dove si fa e la checklist: mai un'altra copia. Gli errori e gli avvisi gialli restano finché si chiudono, gli
  «ok» spariscono dopo 6 secondi ma restano nella zona senza bottoni (`v-messaggio-andato`, `data-andato`); il testo sta
  direttamente nel messaggio, con la classe `errore` se è rosso (`aiuti_browser.nella_zona`). Solo nelle pagine con la
  cornice stanno in basso (veste.css): le pagine senza menu li tengono in cima come prima. Piani: barra in alto 42 (con il
  pannello, che finisce sopra i messaggi), messaggi 44, menu, scheda di Dove si fa e scelta del turno 45; con la scheda
  di Dove si fa aperta i messaggi si spostano a sinistra (sotto 900 px le stanno sopra, e la scheda prende in fondo il
  loro spazio). `animazioni.css` e `animazioni.js` dell'animata li cercano per id e attributi (`#notifiche`,
  `data-livello`, `data-da-solo`, `data-andato`), mai per classi `v-`. Nell'animata un'animazione con `transform` su un
  pezzo che sta al centro con `translateX(-50%)` (il riquadro dei tasti rapidi) tiene lo spostamento nei suoi fotogrammi
  (`a-pop-al-centro`): con «both» l'ultimo fotogramma resta, e `transform: none` lo spostava a destra di mezza larghezza.
- Icone: `templates/_icone.html` lo scrive `strumenti/genera_icone.py` (Lucide, licenza
  ISC; testi in `static/icone/LICENZE.txt` insieme a Radix Colors, MIT): niente icone da
  internet.
- Codice fiscale: il controllo è uno solo, `codice_fiscale.py`, usato dal salvataggio e
  dalla pagina (`/pazienti/codice-fiscale` e `/pazienti/luoghi`; `gestionale.js` mostra
  soltanto la risposta). Un codice sbagliato non si salva; uno che non corrisponde ai dati
  si salva con un avviso (fa fede la tessera). Un codice calcolato non sostituisce mai uno
  già scritto e non si usa per cercare doppioni (per l'omocodia potrebbe essere il codice
  vero di un altro). I luoghi di nascita sono `dati/luoghi_nascita.json`, comuni anche
  soppressi con i loro periodi e stati esteri, scritto da
  `strumenti/genera_luoghi_nascita.py`; finisce dentro l'eseguibile (`gestionale.spec`,
  cartella `dati`) e `strumenti/prove_installato.py` lo controlla.
- Versione del programma: `comune.VERSIONE` e `#define Versione` in `installer.iss`
  devono coincidere, e `novita.py` deve cominciare da quella versione (le prove lo
  controllano). Le due versioni hanno lo stesso AppId: una si installa sopra l'altra e i
  dati restano. Il confronto delle versioni di `novita.confronta` è lo stesso di
  `ConfrontaVersioni` nel `[Code]` di `installer.iss`: se si cambia uno, va cambiato l'altro.
- «Aggiorna adesso» (`aggiornamenti.py`) avvia il Setup con `/SILENT` tramite
  `cmd /c start` e conta sulla voce `[Run]` con `Check: WizardSilent` per far ripartire il
  programma: non toglierla. Il file delle versioni (`aggiornamento.json`, nell'animata
  `aggiornamento-animata.json`) lo scrive `strumenti/prepara_aggiornamento.py`, chiamato da
  `CREA_SETUP.bat`; tutto quello che arriva da fuori (file delle versioni, Setup) si
  controlla prima di usarlo, e si accettano solo indirizzi https o cartelle.
- L'indirizzo degli aggiornamenti di partenza è `INDIRIZZO_PREDEFINITO` in
  `aggiornamenti.py`: il progetto pubblico `number959/gestionale-agende-versioni`, che
  contiene solo le versioni ("Releases"). Finché nella pagina non se ne scrive un altro non
  c'è nessuna riga nelle impostazioni, così vale sempre quello del programma. Le prove
  partono senza indirizzo predefinito (nessuna prova va su internet), tranne quelle che lo
  provano apposta senza rete.
- In `installer.iss`, nel `[Code]`, nessuna riga può cominciare con `#` (il preprocessore
  di Inno Setup la prende per una sua direttiva). File in UTF-8 con BOM e a capo CRLF.
- Dopo una modifica ai colori di `static/stile.css`: `python strumenti/genera_tema_scuro.py`
  (correzioni a mano in `strumenti/tema-scuro-correzioni.css`); `prove_14.py` se ne accorge.
- Veste nuova, i mattoni (dalla 1.13, tappa 1-bis). I fogli di oggi (`stile.css`, nell'animata `animazioni.css`,
  `tema-scuro.css`) e il `:root` con il colore della struttura stanno nello strato `@layer vecchio`, scritto in
  `base.html` con gli `@import … layer(vecchio)` dentro un `<style>`, nell'ordine di ogni variante; `gettoni.css` e
  `veste.css` vengono dopo, fuori dallo strato, e vincono sempre. Mai sotto-strati (`vecchio.tema`…): l'ordine degli
  strati vincerebbe sul peso dei selettori e le pagine di oggi cambierebbero; mai il `:root` della struttura fuori dallo
  strato (in scuro i collegamenti di oggi diventerebbero blu scuro). I fogli da stampare (`foglio_carta`) restano con i
  link di oggi, senza strato e senza fogli nuovi. `stile.css`, `tema-scuro.css` e il loro generatore non si toccano per
  la veste nuova. Regola dei gettoni: i colori nuovi si scrivono solo in `static/gettoni.css`, con un nome di ruolo
  (`--v-…`), il valore scuro sotto `@media screen { html.scuro { … } }` e la loro coppia testo/fondo in
  `strumenti/leggi_gettoni.py` (`COPPIE`): `prove_mattoni.py` le calcola tutte, per il colore della struttura predefinito,
  quelli delle prove e una griglia di 444 colori, e vuole almeno 4,5:1 in chiaro e in scuro. `veste.css`, `_pezzi.html` e
  le pagine nuove usano solo `var(--v-…)`, mai un colore scritto (nemmeno con un nome, come `teal`). Le varianti del colore della struttura per la veste
  (`tinta`, `bordo`, `profondo`, `testo`) le calcola `marchio.varianti_veste` dentro `marchio.tema`, senza cambiare le
  cinque di sempre (`prove_mattoni.py` ne tiene una copia ferma). Le classi nuove hanno il prefisso `v-` e nessuna è già
  usata dalle pagine di oggi (i modelli della cornice, `_menu.html`, `_barra.html`, `_linguette.html`, contano come
nuovi; in `base.html` solo `v-cornice`); due classi di oggi, `marchio` e `giro-invito`, la cornice le nasconde o le
sposta e possono stare in `veste.css` solo dopo un pezzo `v-` (`prove_mattoni.py`, `DALLA_CORNICE`); ogni selettore di
`veste.css` prende solo un pezzo `v-` (un `.v-` dentro `:not()`, o in
  una sola delle scelte di `:is()` e `:where()`, non basta: `a:not(.v-bottone)` prenderebbe i collegamenti di oggi); i pezzi comuni stanno in `templates/_pezzi.html` (macro con `{% call %}`: il pezzo dà il
  contenitore, moduli, campi e bottoni restano scritti nella pagina) e tengono gli agganci di oggi (`primario`,
  `gruppo-comandi`, `apri-gruppo`, `tendina`, `ul.numeri` per l'animata). Un pezzo che tiene una classe di oggi riscrive in
  `veste.css` ogni proprietà che quella cambierebbe (margini compresi: `elenco`, `vuoto`, `ricerca`, `numeri`). Il
  catalogo dei pezzi è un gestionale di prova a sé, `python strumenti/catalogo_pezzi.py` (`/catalogo-pezzi`, porta 5141;
  `--foto CARTELLA` fa le foto a 1366, 1024 e 683 px in chiaro e in scuro): modello e codice stanno in `strumenti/`,
  fuori dall'eseguibile, e `demo.py` non lo conosce. L'autoriparazione (`app.risorse_presenti`) e
  `strumenti/prove_installato.py` controllano anche `gettoni.css`, `veste.css` e `veste-pagine.css`. Un cambiamento che
  non deve toccare l'aspetto si controlla con `python strumenti/foto_pagine.py --principale <ramo o commit>` (due
  programmi sugli stessi dati, uno alla volta, con l'ora ferma; 35 pagine a 1366×657 e intere, in chiaro e in scuro, più
  tendine, fuoco, messaggi e stampa): finisce con «… 0 diverse» o dice il rumore. `@import` con `layer()` vuole Chrome o
  Edge 99 o più nuovi.
- Veste nuova, le pagine (1.13): `static/veste-pagine.css` dà l'aspetto delle tavole alle classi che le pagine usano già
  (`.barra`, `.bottone`, `.campo`, `table.elenco`…), senza riscrivere i modelli: stessi testi, moduli, campi e indirizzi.
  Viene dopo `veste.css`, fuori dallo strato: una regola per la classe base (`.bottone`) vince anche sulle varianti di
  prima (`.bottone.stato-confermato`), quindi ogni variante che deve restare diversa si riscrive lì. Tutto dentro
  `@media screen` (le stampe restano quelle di prima, e i fogli da stampare non lo caricano); le regole per gli elementi
  nudi (`a`, `input`) solo nel blocco `@layer vecchio` in testa; colori solo dai gettoni; una regola di una pagina sola
  con `[data-pagina="…"]` (l'endpoint, scritto sul `body`). Prima le parti comuni, poi una parte per area, fra
  `/* A: inizio */` e `/* A: fine */` (A Oggi e Agenda, B Sala e Ambulatori, C Pazienti e Statistiche, D Segreteria e
  Cassa, E Turni, F Dove si fa, G Configura e Aiuto). `prove_mattoni.py` controlla queste regole. Dopo una modifica: la
  pagina a 1366×657 in chiaro e in scuro, e `strumenti/confronta_rami.py`, che deve finire con 0 pagine e 0 fogli
  stampati diversi.
- Caratteri: Manrope (titoli) e Inter (testo), quelli del sito della clinica, dentro
  `static/fonts` (licenza OFL); niente font da internet, il programma gira offline.
- Immagini della guida: `python strumenti/genera_immagini_guida.py http://127.0.0.1:5001`
  su un gestionale appena avviato con `strumenti/demo.py`; deve finire senza "Elementi non
  trovati". Videoguide: `python strumenti/genera_video_guida.py http://127.0.0.1:5001`
  (serve ffmpeg con libvpx-vp9), deve finire senza "Passi non trovati". PDF della guida:
  `python strumenti/genera_pdf_guida.py http://127.0.0.1:5001`. Si rigenerano le guide
  delle pagine cambiate, in tutte e due le cartelle.
- Logo: `static/logo-posillipo.png` è quello attuale (Longevity Institute);
  `logo-posillipo-precedente.png` serve solo a riconoscere e sostituire il vecchio nei
  database aggiornati (`servizi.logo_nuovo`).

## Costruire eseguibile e installatore

Su Windows: Python 3.10–3.14 e Inno Setup 6. `CREA_EXE.bat` produce `dist\Gestionale.exe`,
`CREA_SETUP.bat` produce `Output\GestionaleAgende-setup.exe` e `Output\aggiornamento.json`
(nell'animata `GestionaleAgende-animata-setup.exe` e `aggiornamento-animata.json`).

Su Linux (per esempio in una sessione nel cloud), con un Windows finto (Wine) e gli stessi
due file .bat:

```
bash strumenti/wine/prepara.sh                      # una volta: Wine, Python e Inno Setup
bash strumenti/wine/costruisci.sh .                 # e poi ../gestionale-animata: Setup in Output/
bash strumenti/wine/installa.sh Output/GestionaleAgende-setup.exe   # installa e apre su :5000
python strumenti/prove_installato.py                # prove sul programma installato
bash strumenti/wine/ferma.sh
```

`installa.sh` sopra un programma già installato fa l'aggiornamento vero (copia di
sicurezza e schema nuovo). «Aggiorna adesso» per intero: una copia della cartella con un
numero di versione più alto (comune.py, installer.iss, una voce in novita.py), costruita
con `costruisci.sh`, messa in una cartella del Windows finto, e
`python strumenti/prova_aggiorna_adesso.py` (le istruzioni sono in testa al file). L'invio
delle email sull'eseguibile: `python strumenti/prova_email_installato.py --certificato DIR
--database <agende.db del programma>`, con finti server di posta su 127.0.0.1 (cambia le
impostazioni email: solo nel Windows finto; per gli invii riusciti con SSL e STARTTLS il
programma va avviato con `SSL_CERT_FILE` sul certificato scritto in DIR). Il cruscotto online
sull'eseguibile: `strumenti/prova_cruscotto_installato.py` con il Python del Windows finto e il
percorso dell'eseguibile (dati suoi, niente internet). Per aggiornare la
clinica: «Aggiorna adesso» dal programma, oppure il Setup nuovo avviato sopra il vecchio; non
serve disinstallare.

## Pubblicare una versione nuova

1. Numero nuovo in `comune.py` e `installer.iss` (tutte e due le cartelle), novità in
   `novita.py` (prima voce = versione nuova, ogni novità con la guida che la spiega).
2. Prove tutte verdi; immagini e video delle guide rigenerati se le pagine sono cambiate;
   PDF della guida.
3. In ciascuna cartella `CREA_EXE.bat` e `CREA_SETUP.bat` (o `strumenti/wine/costruisci.sh`),
   poi le prove sul programma installato sopra la versione precedente.
4. Una release nel progetto delle versioni, con i quattro file di `Output` delle due
   cartelle (il tag è la versione con una "v" davanti), **non** segnata come ultima ("latest"):
   dal 21 novembre 2026 il workflow `pubblica.yml` ha la casella «ultima» spenta per difetto (va
   lasciata così; si accende solo per rifare i file di una release già segnata ultima) e ci mette
   anche il PDF della guida, generato dal gestionale di prova:

   ```
   gh release create v1.10 --repo number959/gestionale-agende-versioni --latest=false \
     --title "Gestionale Agende 1.10" --notes "…" \
     gestionale/Output/GestionaleAgende-setup.exe gestionale/Output/aggiornamento.json \
     gestionale-animata/Output/GestionaleAgende-animata-setup.exe gestionale-animata/Output/aggiornamento-animata.json
   ```

   Se `gh` non può scrivere in quel progetto, la release la fa Giovanni dalla pagina
   GitHub (Releases → Draft a new release, con la casella della pre-release, *Set as a
   pre-release*, accesa), con gli stessi quattro file: togliere solo la spunta di *Set as the
   latest release* non basta, perché senza spunta GitHub sceglie l'ultima da solo guardando il
   numero di versione (la nuova lo diventerebbe subito), mentre una pre-release non è mai
   l'ultima. Il gestionale della clinica legge sempre l'ultima release, all'indirizzo
   predefinito `https://github.com/number959/gestionale-agende-versioni/releases/latest/download/`:
   la trova da solo (ogni sei ore, o con «Controlla adesso») solo da quando è segnata ultima.
   Si pubblica solo dal ramo principale `ccr-07f8e160-7j5lup`: `pubblica.yml` si ferma da solo su ogni altro ramo (il
   lavoro sui moduli sta in `ccr-moduli`, che non deve mai arrivare alla clinica da solo).
   Mentre `pubblica.yml` gira, niente push di modifiche a `.github/workflows/`: il ramo di lavoro
   è il ramo principale, e GitHub rifiuta la release (HTTP 403) se il commit di partenza ha le
   automazioni diverse dal ramo (vedi `../PASSAGGIO_DI_CONSEGNE.md`, *Pubblicare senza un PC*).
5. Controllo, subito dopo: `curl -sL` di quell'indirizzo + `aggiornamento.json` deve dare ancora
   la versione di prima (`pubblica.yml` lo controlla da solo); `…/releases/download/v1.10/aggiornamento.json`
   deve dare la versione nuova, e l'impronta del Setup scaricato da lì deve essere quella scritta nel file.
   Se `latest` dà già la versione nuova, subito si rimette ultima la release di prima (dalla sua pagina:
   *Edit*, *Set as the latest release*, *Update release*; oppure `gh release edit` con il tag di prima e
   `--latest`) e si rifà il controllo. Se intanto il programma della clinica può averla già trovata (due minuti dopo
   l'avvio, ogni sei ore o con «Controlla adesso»), la propone ancora fino al controllo dopo: in clinica «Controlla
   adesso» in *Configura → Aggiornamenti*.
6. Nel momento scelto da Giovanni (a fine giornata, con lui raggiungibile) la release si segna ultima
   dalla sua pagina su GitHub (*Edit*, *Set as a pre-release* spento se era acceso, *Set as the latest
   release* acceso, *Update release*); poi l'indirizzo di `latest` deve dare la versione nuova.

Per passare i file a mano dove c'è un limite di dimensione (una chat):
`python strumenti/consegna.py <cartella con i file> <cartella di uscita>` li divide in
pezzi e scrive `RICOMPONI.bat`, che su Windows li rimette insieme e ne controlla l'impronta.
