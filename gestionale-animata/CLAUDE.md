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
  occhio devono essere parole normali, nomi di prestazioni o intestazioni. Se un nome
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

- `CREA_SETUP.bat`, `LEGGIMI.md`, `installer.iss`, `templates/base.html`,
  `templates/griglia.html`, `templates/impostazioni.html`;
- solo nell'animata: `static/animazioni.css`, `static/animazioni.js`, `static/animazioni/`,
  `prove_animazioni.py`, `prove_icone_animate.py`;
- le immagini e i video della guida (`static/guida/`, `static/video/`) si rigenerano in
  ciascuna versione.

Tutto il resto deve risultare uguale byte per byte (`allinea_animata.py` lo controlla).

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
127.0.0.1 si dice rifiutata solo dopo un paio di secondi).

Senza `--solo` e con `--browser` le lancia tutte, anche quelle nel browser (Playwright con
Chromium): `prove_guida_browser.py`, `prove_sicurezza_browser.py`, `prove_tendine_browser.py`,
`prove_15_browser.py`, `prove_17_browser.py`, `prove_18_browser.py`, `prove_19_browser.py`,
`prove_191_browser.py` (salva le impostazioni email della prova e poi rimette quelle di
partenza), `prove_110_browser.py` (le fasce dei turni sul martedi della prova),
`prove_112_browser.py` (la pianificazione degli ambulatori: mette e toglie un turno, scarica i due Excel),
`prove_tariffari_browser.py` (il prezzo del tariffario nella prenotazione, carica ed elimina un tariffario),
`prove_cruscotto_online_browser.py` (la pagina del cruscotto online sui pacchetti del gestionale di prova e su pacchetti
inventati; non cambia i dati),
`prove_accessi_browser.py` (dalla 1.12.10: *Aree e accessi* dal PC, l'accesso dalla rete acceso su una porta libera, mai
la 5080, un utente, poi da un'altra scheda sull'indirizzo della rete accesso, password nuova, nota salvata, «Solo
guardare», Pazienti negata, Esci; alla fine tutto come prima), nell'animata
`prove_animazioni.py` e `prove_icone_animate.py`, e per ultima `prove_16_browser.py`, che
cambia l'indirizzo degli aggiornamenti. Le prove nel browser salvano dati: sempre su un
gestionale di prova, mai su quello vero.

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
settimana, il modello vuoto calcolato da LibreOffice e le celle del PDF lette con pdftotext, se ci sono),
`prove_cruscotto_online.py` (il cruscotto online: i pacchetti contro il riepilogo del periodo e la cassa, nessun dato
personale, `controlla_pacchetto` sui vettori di `strumenti/cruscotto_vettori.json`, gli orari di invio, gli indirizzi),
`prove_cruscotto_invio.py` (le buste, le chiavi, l'invio a un GitHub finto, *Configura → Cruscotto online*),
`prove_accessi.py` (dalla 1.12.10: l'accesso dagli altri PC, dal censimento delle pagine al programma vero in un processo
a parte, ogni prova con il suo gemello; aiuta `prove_messaggi.py`, che non è una raccolta) e
`campagna.py` (casi generati con oracoli e
invarianti). Alcune delle più vecchie escono con codice 0 anche se qualcosa non va: conta la
riga finale («0 da sistemare»), ed è quella che legge `tutte_le_prove.py`.
`PROVE_SOLO=nome1,nome2 python prove_15.py` rifà solo alcune prove di una raccolta. Le due
cartelle si possono provare insieme: ogni giro di `tutte_le_prove.py` ha la sua cartella
temporanea.

## Regole tecniche da non rompere

- Mai `import app` o `from app import …` da un modulo del programma, nemmeno dentro una funzione: nell'eseguibile (e con
  `python app.py`) app.py gira come «__main__» e quell'import ne carica una seconda copia, con tutte le pagine a 500.
  Quello che serve arriva con `collega(...)`/`installa(...)` da app.py (`accessi.installa(app, ses, LUCCHETTO, lambda:
  Sessione)`); `prove_accessi.py` lo controlla (`a_nessun_modulo_importa_app`, `y_come_l_eseguibile`). Le prove e gli
  strumenti importano app: loro sono il «__main__».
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
  `griglia.html` (tutte e due le versioni) e `settimana.html` la tabella a righe fitte è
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
  `fogli_programmazione`, i fogli della sala); in «tutto» ambulatori e sala in fogli separati; gli Excel
  classici (`/esporta/`, matrice, programmazione) restano uguali e solo ambulatori, e `prove_112.py` li
  confronta cella per cella con le esportazioni di solo ambulatori. Negli elenchi della sala mai pazienti.
  Dalla 1.12.5 ogni esportazione ha in fondo il foglio «Per medico» (`attivita_per_medico`, `foglio_per_medico`):
  appuntamenti e interventi attivi per medico e giorno, separati, solo numeri; `prove_112.py` (`b_per_medico`) lo
  confronta con un conto fatto a parte. Gli interventi di una mezza giornata della sala sono contati per chirurgo
  (`per_chirurgo`): il numero va sotto il chirurgo che li fa, nella pagina e nell'Excel.
  Pianificazione mensile sale operatorie (dalla 1.12.8, `report_sale.py`, il modello Excel di Giovanni): Excel compilato,
  PDF e modello vuoto sotto `/esportazioni/pianificazione-sale/<aaaa-mm>/`, dalla pagina Esportazioni e da «Stampa e
  scarica» della Sala (`_pianificazione_sale.html`). Le righe le fa una funzione sola,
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
  voci di «Stampa e scarica» «Pianificazione sale…»: il menu Ambulatori ha già «Pianificazione della settimana».
  La licenza di ReportLab (e di charset-normalizer) è in
  `static/icone/LICENZE.txt`. Le tendine dei comandi della pagina restano dentro lo schermo anche aperte passandoci
  sopra (`gestionale.js`, `dentro`).
  La regola «una stanza ospita un medico alla volta» è una sola, `anagrafiche.stanza_gia_assegnata`,
  usata dalla scheda del turno e da `/ambulatori/metti`.
  «Togli» non cancella mai la storia: un turno che veniva da prima si chiude la domenica precedente.
  La scheda del turno torna alla pagina di partenza con `torna` (solo indirizzi interni,
  `destinazione_sicura`). Destinatario e chi compila la matrice sono testi fissi
  (`DESTINATARIO`, `COMPILATO_DA`). Negli Excel ogni testo passa da `testo_excel` (anche i nomi
  che cominciano con «=», che altrimenti diventano formule).
- Riepilogo live (dalla 1.12): tutto in `live.py`; il JSON di `/riepilogo-live.json` contiene solo
  conteggi, orari, stanze e medici, mai un dato di pazienti (`prove_112.py` lo controlla con i nomi
  inventati): chi aggiunge un campo lo tiene così. La pagina si rinnova con `fetch` di se stessa ogni
  minuto; `?schermo=1` toglie il menu. Dalla 1.12.2 gli appuntamenti attivi di oggi sono in quattro
  gruppi che devono sommare al totale (`live.stato_visita`: fatto, in corso, da segnare, da fare),
  anche stanza per stanza: un gruppo nuovo si aggiunge lì e in `prove_112.py`, che controlla le somme a
  dieci ore diverse. Le frasi (`riassunto` e `frase` di ogni stanza) e le posizioni della linea del
  tempo (`linea`, `asse`, in percento) le calcola `live.py`, non la pagina. Nei rettangoli delle visite
  solo orario e stato, mai nomi. I conti sono solo delle stanze della pagina (`stanze_della`, senza
  sale operatorie), così le stanze sommano al totale; una stanza è «chiusa» solo se la struttura chiude
  e lei non ha turni né appuntamenti (un turno di un giorno nel festivo la apre). Le classi di questa
  pagina e del riepilogo del periodo hanno il prefisso `gr-` (`gr-fatto`, `gr-in-corso`, `gr-turno`…) e
  `quando-`, perché `turno`, `in-corso` e `adesso` esistono già in altre pagine con un altro aspetto;
  nel tema scuro le eccezioni (asse, mezze giornate tratteggiate) sono ripetute in
  `tema-scuro-correzioni.css`, perché le regole generate con `html.scuro` vincerebbero. Sulla pagina le
  notifiche non si chiedono (`gestionale.js`, `body.pagina-live`): non viste, risulterebbero viste
  anche nelle altre pagine. Dopo la mezzanotte il rinnovo vede un altro `data-giorno` e ricarica tutta
  la pagina.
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
  - chiavi, permesso e collegamenti mai in `gestionale.log` o negli errori; nelle prove solo inventati, e mai il GitHub
    vero;
  - `nomi_stanze` (la chiama anche `pacchetto_storico`) prende da sé `LUCCHETTO`, che non è rientrante, e salva: mai
    chiamare una delle due con `LUCCHETTO` già preso (il programma si ferma) o con modifiche non ancora salvate
    (salverebbe anche quelle).
  Le prove: `prove_cruscotto_online.py`, `prove_cruscotto_invio.py`, `prove_cruscotto_online_browser.py`.
- Accesso dagli altri PC della rete (dalla 1.12.10, `accessi.py`, dal ramo della 1.13 senza il menu nuovo): spento di
  partenza; il PC principale (127.0.0.1:5000) senza accesso e con le pagine di prima. Acceso da *Configura → Impostazioni
  → Aree e accessi* (`/configura/accessi`), il programma ascolta anche su 0.0.0.0:<porta della rete> (5080) con un server
  suo (`AscoltoRete`). Ogni pagina nuova (funzione di Flask) ha la sua area in `accessi.CENSIMENTO` (una che manca dalla
  rete è rifiutata come il Sistema, e `prove_accessi.py` cade); un Excel, un PDF o un documento nuovo va anche in
  `REGISTRA_LETTURE`, una notifica nuova ha una chiave con un prefisso di `AREA_NOTIFICHE`. Il Sistema mai dalla rete,
  anche le sue parti dentro una pagina (`SISTEMA_DENTRO`). Nei modelli `puo('area')` e `puo_cambiare('area')` (sul PC
  sempre veri), scritti al posto di una riga vuota o dentro una riga, così sul PC l'HTML resta identico; quello che è
  di un'altra parte resta di quella anche dentro le pagine e gli Excel (importi solo con la Cassa, pazienti nelle
  statistiche solo con Pazienti o Agenda: `cruscotto.togli_colonne`, `servizi.esporta_giorno(con_cassa=, con_pazienti=)`).
  «Solo guardare»: `segna_moduli` mette `data-solo-guardare` sui moduli che l'utente non può salvare e `gestionale.js`
  li spegne (una parte che salva con `fetch` usa `accessi.solo_guardare`, come la griglia dei turni, e mostra il motivo
  del 403). Il menu non si tocca: una voce di una parte non data porta alla pagina 403 con «Torna alle pagine
  disponibili». Utenti e sessioni fra le impostazioni e accanto al database (nessuna tabella nuova); una copia rimessa
  non riporta indietro gli accessi (`accessi-rete.json`); la rete non deve mai fermare l'avvio del PC principale.
- Popup dell'aggiornamento (dalla 1.12.6): `aggiornamenti.popup_aggiornamento` decide, `_popup_aggiornamento.html` lo
  mostra (incluso nei due `base.html`); solo con `installato()`, mai nella dashboard (`live.*`), nelle stampe, nella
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
