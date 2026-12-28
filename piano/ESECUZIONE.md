# Esecuzione del piano completo (dal 22/11/2026, richiesta di Giovanni)

Richiesta (22/11, dopo la mezzanotte): «Completa tutto il software, attieniti al piano, dammi la possibilità di
scegliere quale modulo rendere disponibile sugli altri PC della rete in locale a quale utente e quale no».

Piano di riferimento: scratchpad/piano2/ (s0-s7) = piano_v3; tappe in piano_v3/tappe.json; dettagli in piano2/s4.md.
Tavole (anteprime): scratchpad/tela/project/*.dc.html (+ canvas.json), scratchpad/anteprime/SPEC-*.md.
3/12/2026: la cartella temporanea (scratchpad) è stata azzerata con l'ambiente nel cloud. Il piano c'è nel repository
(`piano/piano/`: s0-s7 e tappe.json); le tavole e le SPEC no: si riprendono dalla tela su claude.ai e si salvano in
`piano/tavole/`, prima di rifare la tappa 4.

## Decisioni prese (scritte nel resoconto finale per Giovanni)
- Si va avanti tappa dopo tappa senza aspettare il suo sguardo a ogni tappa (lui: «completa tutto»); per ogni
  tappa resoconto + foto salvati, da guardare alla fine.
- MAI: pubblicare, unire al principale, segnare «ultima», Setup fuori da Wine, toccare la clinica.
- Il lavoro a metà si salva su GitHub (3/12/2026, Giovanni: «Sì», dopo che la tappa 4 è andata persa): ogni copia
  isolata ha il suo ramo `lavoro-<nome>` (senza `ccr-`, così le prove su Windows non partono su un lavoro a metà),
  con commit e push a ogni passo e prima di ogni pausa; finito e provato, si unisce a `ccr-interfaccia` come sempre.
  Niente di importante resta solo nel contenitore o nella cartella temporanea: tavole, SPEC e resoconti vanno in
  `piano/`.
- Ramo: tutto su ccr-interfaccia (base e moduli). ccr-moduli resta fermo (push non autorizzato).
- I quattro cambiamenti di funzionamento (M3 mappa e logo del gruppo, M6 dashboard, M7 due agende, M8 finestra)
  si fanno: nel piano erano «sì» e lui ora dice «completa tutto».
- axe-core: no (il piano dice «se Giovanni dice sì»): prova nostra più piccola.
- Le 8 pagine che si stampano: confrontate in PDF anche loro dalla tappa 2 (più sicuro).
- Mese dei turni a 1366: celle strette per stare nei ~1046 px.
- Pagina dei moduli: nome «Aree e accessi» (Configura), con due parti: aree accese/spente e accesso dagli altri PC.
- Statistiche diventa «Statistiche e report» (M5): esportazioni lì, Excel e PDF con grafici (richiesta del 21/11).
- Accesso dagli altri PC (M2-bis, richiesta del 22/11):
  * spento per difetto; quando acceso il programma ascolta ANCHE su 0.0.0.0:<porta rete> (5080 di partenza),
    il PC principale resta su 127.0.0.1:5000 senza accesso, come oggi;
  * utenti (nome, password con hash di werkzeug, attivo) e per ogni utente, area per area:
    non disponibile / solo guardare / guardare e modificare; tenuti fra le impostazioni (schema 12);
  * dalla rete: accesso obbligatorio; un'area non permessa → 403 con pagina italiana; «solo guardare» → solo GET;
    sempre e solo sul PC principale: aggiornamenti, copie e ripristino, autoriparazione, chiudi programma, la pagina
    degli accessi stessa; il Modo schermo (/riepilogo-live*?schermo) resta senza accesso se la clinica lo vuole;
  * richieste con X-Forwarded-For/Forwarded (portiere Caddy) contano come «dalla rete»;
  * chiave della sessione casuale per installazione (oggi è fissa 'gestionale-locale': con la rete sarebbe una
    porta aperta); controllo dell'origine anche per gli indirizzi della rete; tentativi di accesso limitati;
  * HTTP in chiaro sulla rete locale: detto chiaramente nella pagina (HTTPS con Caddy come passo dopo).

## Ordine
T1 (in chiusura: #55 gemelli, #56 tre modelli+main+rigide, #57 guida data-guida+ruoli, #59 pacchetto) →
1-bis mattoni → 2 menu e barra → 3 campanella/messaggi/domande → 4 Pazienti e Statistiche → 5 Oggi/Agenda/Sala →
6 Segreteria e Cassa → 7 Turni → 8 Ambulatori e Dove si fa → 9 Configura/Aiuto/aggiornamenti → 10 prova finale
(1.13, guida, immagini, video, Wine) → [11 pubblicazione: NO, serve il via] → M1 fondamenta → M2 aree + accessi
dalla rete → M3 Dove si fa + mappa → M4 Comunicazioni → M5 Statistiche e report → M6 Ambulatori e dashboard →
M7 Sala e due agende → M8 finestra → M9 Segreteria → M10 nucleo ripulito.

## Accessi dalla rete: progetto pronto (22/11, notte)
Bozza provata: scratchpad/accessi-rete/copia/gestionale/accessi.py + templates/accessi.html + prove_accessi.py (14 prove,
15 mutanti), censimento aree.tsv (152 endpoint), bozza.diff. Revisione di sicurezza (journal wf_528eed0d-c25, attacchi in
accessi-rete/revisione/attacchi/): DA FARE quando si applica (M2):
1. waitress clear_untrusted_proxy_headers=False in crea_server (altrimenti X-Forwarded-For sparisce e il portiere = PC);
   meglio: i portieri puntano alla porta della rete.
2. max_request_body_size 13 MB, connection_limit ~20, channel_timeout 30 s (anche nel server principale).
3. Configurazione casella email e token WhatsApp (sezioni email/whatsapp di /invii) = Sistema; e la password salvata si
   cancella se cambiano server/porta/sicurezza/utente.
4. Sessioni con id casuale tenute sul server (Esci vero, «Fai uscire», password cambiata → fuori); file accanto alla chiave.
5. Scritture fra aree: appuntamento() aggiorna la scheda paziente solo con puo_cambiare('pazienti'), importo/convenzione
   solo con 'cassa', lista d'attesa solo con 'segreteria'.
6. Letture fra aree: appuntamento.html tariffe/pagamento dentro puo('cassa'), messaggi dentro puo('comunicazioni'),
   candidati attesa dentro puo('segreteria'); notifiche con 'area' dichiarata; /sposta/avvisi solo id dell'utente.
7. Endpoint di servizio con più aree (pazienti.cerca_json, luoghi_json, codice_fiscale_json: pazienti|agenda|segreteria|
   dove) + prova: ogni area apre le sue pagine e tutti i JSON che chiamano rispondono 200.
8. Chiave casuale già all'import (secrets.token_bytes(32)); AscoltoRete rifiuta di accendersi con chiave corta/fissa.
9. Blocco tentativi per (indirizzo, nome); per nome soglia 20 con attesa crescente; «Sblocca» nella pagina.
10. Sempre «Nome o password non giusti.»; utente con id casuale; registro senza caratteri di controllo, con le GET di
    schede/documenti/allegati/Excel, file per giorno; porta salvata solo dopo accendi riuscito; applica(cfg) dopo
    ripristino/riparazione; all_avvio riprova per qualche minuto; Modo schermo senza password SPENTO di partenza…
    ma attenzione: oggi la dashboard dietro Caddy funziona senza password → lasciare acceso se rete spenta? Deciso:
    con rete spenta il comportamento di Caddy resta quello di oggi (schermo libero), la casella vale per la rete accesa.
11. Password: lista di vietate, frase lunga consigliata, cambio al primo accesso.
Nucleo applicato (22/11, ramo `accessi`, gestionale/accessi.py + prove_accessi.py): correzioni 4-11 tutte; della 1 il
`clear_untrusted_proxy_headers=False` in crea_server (senza, il portiere di Caddy sembrerebbe il PC); della 2 i limiti
solo per l'ascolto della rete (13 MB, 20 collegamenti, 30 s).
Presa della rete e pagina (22/11, ramo `accessi`, secondo commit): correzioni 1-3 e il resto della 10 applicati. 1: i
portieri puntati alla porta della rete detto nella pagina, nella guida e nel LEGGIMI (con l'accesso acceso gli schermi
non hanno più bisogno di Caddy); 2: gli stessi limiti anche sul server principale (`accessi.LIMITI_SERVER`); 3:
`SISTEMA_DENTRO` (casella email e WhatsApp di /invii: 403 dalla rete e nascoste nella pagina) e la password salvata
tolta se cambiano server, porta, sicurezza o utente (`invii.casella_cambiata`). La pagina: firewall (reti private sì,
pubbliche no, comando netsh), indirizzi, in chiaro, utente nuovo con le aree nello stesso modulo, registro degli ultimi
7 giorni dai file; pagina di accesso con il nome della struttura; rifiuto che dice a chi chiedere. Indirizzi in numeri
sempre buoni sulla porta della rete; nomi del PC rifatti ogni minuto. La guida «Far usare il programma dagli altri PC»
(altri-pc, con immagine e video fatti solo per lei: le altre si rifanno nella tappa 10). Nella prova la porta della rete
è la 5085, mai la 5080. Prove: prove_accessi.py (25, con il programma vero in un processo a parte e richieste
dall'indirizzo non di loopback), prove_accessi_browser.py (nel browser), prove_prova.py. Resta: la pagina come settima
linguetta di Configura (dopo la tappa 2) e la metà «aree accese/spente» (con M1).
Scelte del nucleo: Modo schermo libero solo con ?schermo=1 (le pagine con il menu vogliono l'accesso); «Oggi» senza i
riquadri delle aree che l'utente non ha; menu (_menu.html) non toccato: le voci delle aree negate portano al 403.
Domande lasciate a Giovanni (decido io il predefinito e lo scrivo): Importa da Excel → Configura «modificare» (no Sistema);
Riepilogo medici → Statistiche e report; Oggi: spariscono i riquadri senza area; utenti personali consigliati;
firewall: il programma propone la regola con il consenso di Windows (UAC) + comando netsh nella guida.
Revisione dei tre revisori (22/11, dopo la presa della rete; ramo `accessi`): ogni problema riprodotto prima di correggerlo,
ognuno con la sua prova `z_…` in prove_accessi.py, il gemello e un mutante (38 mutanti, tutti presi). Corretti: assenze e
chiusure senza l'Agenda (solo il numero), ricerca dei pazienti senza i Pazienti solo a chi prenota (anche il paziente di
Dove si fa), importi e convenzioni solo con la Cassa (stampa, Excel ed elenco del giorno, esportazione, chiusura), lista
d'attesa e appunti con `aggiorna=`, Conferme della Segreteria (stato e promemoria, `ANCHE_PER`), incasso con la sola Cassa,
tentativi (limite per PC 30, tetto, `bloccati()` in un passaggio, `prenota`, risposta senza database, registro raggruppato e
letto dal fondo), Excel troppo compressi (`controlla_excel_compresso`, Importa in sola lettura), 12 collegamenti per PC sulla
rete, cookie legato al PC, 5 sessioni per utente, password più severe. Domanda per Giovanni (predefinito: come oggi, ma la
pagina lo dice accanto alla parte): Statistiche e report contiene nomi, telefoni, importi e incassi; togliere i pazienti a
chi non ha Pazienti o Agenda, e gli importi a chi non ha la Cassa? prenota_appunti resta della Segreteria (è il suo giro).
Secondo giro della revisione (22/11, sera; ramo `accessi`): i 14 problemi che al primo giro erano arrivati tagliati, ognuno
riprodotto prima, con la sua prova (`y_come_l_eseguibile`, `a_nessun_modulo_importa_app`, `z_nv_…` in prove_accessi.py), il
gemello e un mutante su una copia. Il grave: nell'eseguibile (e con «python app.py») app.py gira come «__main__» e il
primo «from app import» di accessi.py caricava una seconda copia del programma con Sessione=None: tutto 500, anche sul
PC. Corretto alla causa (`accessi.installa(app, ses, LUCCHETTO, fabbrica)`, nessun modulo importa app) e con la rete di
sicurezza in app.py (`sys.modules['app']`); regola in gestionale/CLAUDE.md.
Decisioni di questo giro (predefiniti decisi, Giovanni può cambiarli):
- *Copia rimessa*: gli accessi dagli altri PC (utenti, password, parti, accensione, porta, schermo, altri nomi) NON tornano
  indietro con una copia di sicurezza, né con il ripristino dalle Impostazioni né con una riparazione (custode, Controllo
  del programma, avvio): sono impostazioni di sicurezza, come la chiave dei cookie. Il ripristino lo dice nel messaggio,
  la riparazione nel diario e nella campanella. Restano quelle di prima del ripristino, o (riparazioni) quelle del file
  accessi-rete.json accanto al database, fuori dalle copie; se il file non c'è, la rete resta spenta finché la segreteria
  non controlla. Così chi è stato spento o ha cambiato password oggi non rientra con la copia di ieri. Con una copia di
  prima della 1.13 gli utenti non spariscono più.
- *Firewall*: dopo «Annulla»/«No» (o se chi usa il PC non è amministratore) Windows crea regole di BLOCCO per il programma,
  che vincono sulle regole che permettono (documentazione Microsoft «Windows Firewall rules»). La pagina lo spiega; in «Per
  l'assistenza» i due comandi: togliere tutte le regole del programma (`delete rule name=all program="…"`, il percorso
  vero da sys.executable) e mettere quella per programma, TCP e porta, reti private e di dominio. La pagina dice l'ultima
  richiesta arrivata da un altro PC, o che non ne è arrivata nessuna. Rimandato: il bottone con il consenso di Windows
  (UAC, ShellExecute «runas») e la lettura del tipo di rete e delle regole di blocco (PowerShell): non si possono provare
  senza un Windows vero (in Wine netsh e PowerShell non fanno niente).
- *Spegnere l'accesso* dalla pagina fa uscire tutti; le sessioni restano solo nei riavvii (per esempio «Aggiorna adesso»).
- *Solo guardare*: i moduli che l'utente non può salvare hanno campi e bottoni spenti, con la spiegazione e una riga in cima
  alla pagina (per tutte le pagine, dal programma: accessi.segna_moduli + gestionale.js); la guardia resta.
- *Statistiche e report*: predefinito deciso, Giovanni può cambiarlo. Dagli altri PC i nomi, telefoni ed email dei pazienti
  (e le note, dove si scrivono nomi) solo a chi ha anche Pazienti o Agenda; importi e incassi solo a chi ha anche la Cassa;
  nelle pagine e negli Excel (statistiche, riepilogo dei medici con la sua email già scritta, esportazione del giorno), con
  le colonne tolte, non vuote. Sul PC principale tutto identico. Tolto dalla pagina l'avviso provvisorio: la descrizione
  della parte dice la regola.
- *Ricerca dei pazienti*: l'anagrafica intera solo a chi ha Pazienti o Agenda; a chi la usa da Dove si fa o dalla Segreteria
  bastano nome, nascita e telefono.
- *Menu*: la voce «Ambulatori → Esportazioni in Excel» del menu porta ancora al 403 a chi non ha Statistiche e report (il menu
  non si tocca finché la tappa 2 non lo rifà, come deciso nel nucleo); le voci dentro le pagine degli Ambulatori sono tolte.
  Fatto all'unione con la tappa 2 (22/11, ramo tappa2): dalla rete menu, linguette, tendina Aiuto e tasti mostrano solo le
  pagine che l'utente può aprire (accessi.si_apre, la condizione per pagina di menu.py, dal censimento), e «Aree e accessi»
  è la settima linguetta di Configura (PERCORSO_PAGINA «Configura → Aree e accessi»; dal 28/12, con «Cruscotto online»,
  l'ottava).
Verifica del secondo giro (22/11, sera; ramo `accessi`): rifatto da capo il grave nell'eseguibile costruito in Wine (e il
gemello: l'eseguibile di prima, 7e94a8a, dà ancora 500 dopo «Aree e accessi» e dopo il portiere), con «python app.py»,
gli altri 13 problemi con i passi del revisore (tutti corretti), Statistiche e report con 4 utenti su 70 pagine ed Excel. Attacco
nuovo: accessi-rete.json rovinato quando all'avvio si rimette una copia. Il programma lo regge (rete spenta), ma nessuna
prova lo guardava: un `dal_file()` che non riconosce il file rovinato faceva vincere la copia (rete riaccesa con gli
utenti di ieri) e tutte le prove restavano verdi. Aggiunta `z_nv_file_accessi_rovinato` (4 file rovinati, gemello con il
file buono; due mutanti presi).

## M1, primo passo: la prova dei confini (28/11, ramo `m1`)
`gestionale/moduli.py` (il nucleo e gli otto moduli: file, modelli, statici, aree, passo, agganci vuoti),
`prove_confini.py` (nel giro senza browser) e `confini.txt` (i legami di oggi da sciogliere, con il passo). Il programma
non cambia (nessuno importa moduli.py). Decisioni:
- *Aree di accessi.py e moduli*: una prova che le confronta, non una fonte sola. Le aree restano in accessi.py (12, con
  nomi e descrizioni per la pagina e il censimento delle pagine, sicurezza); moduli.py dice solo di quale modulo è ogni
  area. Al nucleo Agenda, Pazienti, Anagrafiche, Guida e le categorie libero, utente, sistema, trasversale; ad Ambulatori e
  dashboard anche il Modo schermo. La prova vuole ogni area in un modulo solo e ogni pagina del censimento in un file del
  modulo della sua area; le 13 di oggi fuori posto sono nell'elenco.
- *Un modello è del modulo dell'area della pagina che lo mostra*, non del file che oggi lo disegna (sposta.html è
  dell'Agenda, del nucleo, anche se lo disegna segreteria.py; conferme.html della Segreteria, anche se lo disegna viste.py).
- *Non sono legami* le tabelle che descrivono aree e moduli (CENSIMENTO e compagne di accessi.py, MODULI di moduli.py).
- *Il passo di una riga*: al più tardi quello del primo dei due moduli che si spegne (la prova lo controlla). Nella M1: il
  giro di 12 file, le voci e le linguette dei moduli in menu.py, le notifiche di Sala e Comunicazioni chiamate da
  segreteria.notifiche_di, le parti delle esportazioni prese da ambulatori.py. La pagina /notifiche.json e la ricerca
  rapida restano in segreteria.py fino alla M9 (spostarle cambierebbe i modelli della cornice, che rifà la tappa 3).
- Numeri del 28/11: 144 righe (143 legami): M1 20, M2 19, M3 8, M4 12, M5 14, M6 10, M7 17, M9 44; 95 pagine, 30 import,
  3 modelli, 2 funzioni dei modelli, 13 pagine fuori posto, 1 giro (12 file).

## M1, secondo passo: gli agganci (28/11, ramo `m1`)
`gestionale/agganci.py` (nucleo, non importa niente del programma): i moduli registrano lì le loro parti della campanella
(`registra_notifiche`, con le chiavi e la loro area) e delle esportazioni (`registra_esportazione`); le voci del menu
restano in `menu.py` con `modulo=…`. `prove_agganci.py` (nuova) confronta il programma con le funzioni di d3fc35f copiate
ferme. Il programma fa lo stesso di prima; nessun modulo si spegne. Decisioni:
- *Le aree delle notifiche*: una fonte sola, la registrazione della parte (ogni chiave con la sua area e la pagina di
  riserva); `accessi.AREA_NOTIFICHE` non c'è più, `area_notifica` e `pagina_notifica` leggono `agganci.chiavi_notifiche()`
  (prove_agganci: uguali alla tabella di prima, nello stesso ordine). prove_confini vuole le aree del modulo della parte.
- *Il modulo di una voce del menu* è quello dell'area della sua pagina (anche sotto la voce di un altro modulo); menu.py
  può nominare la pagina o la condizione di un modulo solo in una voce di quel modulo (è l'aggancio «menu»). La riga
  piccola delle Esportazioni guarda la condizione della voce della Sala invece di chiamare `ci_sono_sale` da sé.
- *Gli agganci in moduli.py* sono nomi (le pagine delle voci, i nomi delle parti), non più legami (da, tipo, a): le parti
  registrate in agganci.py non fanno legami. prove_confini confronta moduli.py con menu.py e agganci.py.
- *Le parti delle esportazioni* le registra ambulatori.py (anche quella della sala: i fogli stanno lì); nella M7 si
  decide se passano alla Sala.
- *Le funzioni spostate nel nucleo* (identiche, con i nomi di sempre che portano lì): `servizi.ha_sale`,
  `interventi_in_sala` (da sala.py), `sale_della`, `interventi_periodo`, `titolo_periodo` (da ambulatori.py),
  `modelli.voci_checklist` (da sala.py), `comune.nuovo_foglio` (da esportazioni.py).
- *I giri*: sciolti Sala ↔ Segreteria, Sala ↔ servizi.py, Impostazioni → Sala, Statistiche → Ambulatori, Segreteria →
  aggiornamenti/copie/autoriparazione. Resta un giro di 10 file (prima 12), che passa da Dove si fa, Comunicazioni e
  Segreteria per pagine loro che stanno in viste.py (Statistiche, Conferme) o loro pezzi nell'Elenco e nella stampa, e
  nel nucleo per viste.percorso_database (che le prove cambiano su viste._sessionmaker): regola nuova, un giro resta al più
  fino al passo del primo dei suoi moduli (M3), uno solo del nucleo fino alla M10.
- *Non sono tipi di aggancio della M1* (restano righe dei loro passi): guida, riquadri di Oggi, controlli prima di
  eliminare, la checklist in Impostazioni, appunti e lista d'attesa nell'Elenco del giorno.
- Numeri del 28/11 dopo il secondo passo: 122 righe (122 legami), nessuna della M1: M2 19, M3 9, M4 12, M5 14, M6 10,
  M7 14, M9 44; 80 pagine, 24 import, 3 modelli, 1 funzione dei modelli, 13 pagine fuori posto, 1 giro (10 file).
  Agganci: 19 voci del menu dei moduli (16 legami di menu.py permessi), 6 parti della campanella, 3 delle esportazioni.

## M1, revisione: i 18 problemi dei revisori (28/11, ramo `m1`)
Ogni problema riprodotto su una copia, poi corretto con la sua prova e il suo mutante. Il programma fa le stesse cose della
1.13 (d3fc35f). Decisioni:
- *Il giro del nucleo* (accessi, comune, pazienti, servizi, viste, nascosto nel giro di 10 file): sciolto ora, non
  rimandato alla M10 (il piano chiede alla M1 di sciogliere i giri). I nomi dei giorni e dei mesi in `calendario.py`; il
  database lo registra `viste.py` in `comune.py` (`comune.registra_database`, chiamato per nome). Resta il giro di 5 file
  che passa da Dove si fa, Comunicazioni e Segreteria (M3). La regola della prova «un giro del nucleo fino alla M10» non c'è
  più: un giro di soli file del nucleo si scioglie nella M1, e nessuna riga può avere il passo di un passo finito
  (`PASSO_FATTO = 'M1'`).
- *Le voci del menu di un modulo*: possono stare anche nel file del modulo (registra_voce, registra_linguetta), come
  dicono `menu.py` e il LEGGIMI; da un file di un altro modulo sono un legame. Oggi stanno ancora tutte in `menu.py`.
- *Una pagina conta per la sua area* (come i modelli e le voci del menu), non per il file che la scrive: 11 righe in meno
  (Agenda e cornice scritte in `segreteria.py`), 4 in più (Conferme e Statistiche scritte nel nucleo: guida, Oggi,
  Email e WhatsApp).
- *Il popup dell'aggiornamento* riconosce la dashboard dal Modo schermo del censimento, non dal nome «live.»: niente riga
  M6 per `aggiornamenti.py`.
- *Le parti delle esportazioni*: un posto della pagina (`agganci.POSTI_ESPORTAZIONI`, uguale a `esportazioni.PARTI`) o in
  fondo; un altro nome è rifiutato.
- *Rimandato*: la parte «sala» delle esportazioni (e «per medico») resta di `ambulatori.py` (i fogli usano la sua matrice e
  la sua programmazione); va alla Sala nel primo dei passi M6 e M7 che si fa (scritto in `s4.md`, M6 e M7).
- *Le copie ferme di prove_agganci.py*: un campo nuovo voluto si scrive in `CAMPI_NUOVI`; un campo di prima o un foglio
  cambiato apposta chiude il confronto con d3fc35f e quel passo lo rifà dal suo commit di partenza, scrivendolo qui.
- *Da decidere* (la prova non lo vede): il JavaScript senza indirizzi in `gestionale.js` (la checklist della Sala, M7; la
  classe `pagina-live`, M6).
- Numeri del 28/11 dopo la revisione: 115 righe (115 legami), nessuna della M1: M2 19, M3 9, M4 13, M5 15, M6 10, M7 14,
  M9 35; 73 pagine, 24 import, 3 modelli, 1 funzione dei modelli, 13 pagine fuori posto, 1 giro (5 file). Agganci: 19 voci
  del menu (18 legami di menu.py permessi), 6 parti della campanella, 3 delle esportazioni.
- Verifiche: tutte le prove senza browser verdi nelle due cartelle (39 raccolte); il confronto direttamente con la 1.13,
  `confronta_rami.py --principale d3fc35f --senza-approvati --con-ordine`, dalle due cartelle: 603 pagine, 0 diverse;
  cornice 0 differenze; 48 PDF, 0 diversi (prima la M1 si era confrontata solo con il ramo principale, con 43 regole
  approvate). Mutanti: i 23 dei revisori, 14 sul programma e 18 sulle prove, presi tutti.

## M1 unita alla pianificazione delle sale (28/11, ramo `m1`)
La richiesta di Giovanni «inserisci anche questo altro report da poter scaricare»: il ramo `report-sale` (f41d257, con le
sue correzioni e la verifica finale) unito in `m1`. Nessun conflitto tranne `prove_menu.py`, corretto dai due lavori allo
stesso modo per la stessa data: resta la correzione della M1. Decisioni:
- *Il modulo del report*: Statistiche e report, accanto alle esportazioni (le sue pagine sono dell'area statistiche), con
  il suo pezzo `_pianificazione_sale.html` (i comandi di «Stampa e scarica»), anche se lo mostrano le pagine della Sala.
- *Tre legami nuovi, passo M5*: app.py che registra il report, sala.html e posti_letto.html che ne includono il pezzo. Un
  legame nuovo si scrive solo se serve: serve, perché il report c'è anche nella pagina della Sala. Da dire a Giovanni: la
  M5 deve decidere come la Sala mostra i comandi di Statistiche senza conoscerla (un aggancio nuovo per «i comandi di un
  modulo nelle pagine di un altro», che servirà anche per i riquadri di Oggi).
- Numeri dopo l'unione: 118 righe (M2 19, M3 9, M4 13, M5 18, M6 10, M7 14, M9 35); 73 pagine, 25 import, 5 modelli, 1
  funzione dei modelli, 13 pagine fuori posto, 1 giro.
- Verifiche dopo l'unione: tutte le prove senza browser verdi nelle due cartelle (40 raccolte); nel browser 16 raccolte
  nella normale (1399 controlli) e 18 nell'animata (1464); `confronta_rami.py --principale f41d257 --senza-approvati
  --con-ordine`: 609 pagine, 2 diverse (i due PDF della pianificazione, solo per la data e l'identificativo che reportlab
  scrive nel file: tolti quelli, uguali byte per byte), cornice 0, 48 PDF dei fogli 0, in tutte e due le cartelle.

## M1, verifica finale (29/11, ramo `m1`)
Indipendente, sull'ultimo commit (be3571d): ramo pulito, `allinea_animata.py` 277 file uguali, tutte le prove verdi nelle
due cartelle (40 raccolte senza browser; nel browser 16 nella normale, 1399 controlli, e 18 nell'animata, 1464),
`prove_confini.py` due volte per cartella (24 su 24, uscita uguale). Un controllo a parte con l'orologio fermo, f41d257
contro la M1 sullo stesso database: 3076 richieste GET, pagine, PDF, JSON e `/notifiche.json` uguali byte per byte (tranne
il numero del processo di `/salute`), 660 Excel uguali cella per cella. Decisione:
- *Il lanciatore e i PDF*: `confronta_rami.py --principale f41d257` dava 2 pagine diverse (i PDF della pianificazione)
  perché reportlab scrive in ogni PDF due date e un identificativo nuovi a ogni richiesta: lo stesso programma due volte
  dava due PDF diversi. Ora i PDF si confrontano senza quelle tre cose (`DATA_DEL_PDF`), il resto byte per byte; la prova
  è `p_confronta_rami` in `prove_report_sale.py`, con i suoi gemelli e tre mutanti del lanciatore, più un mutante del
  programma (il piede del PDF cambiato) che il lanciatore vede.
- Dopo la correzione, dalle due cartelle: 609 pagine, 0 diverse; cornice 0; 48 PDF dei fogli, 0 diversi; dalla normale
  con `--per-forma 0`: 3000 pagine, 0 diverse. I legami restano 118 righe (M2 19, M3 9, M4 13, M5 18, M6 10, M7 14, M9 35).

## Tappa 4: il lavoro perso (29/11 → 3/12/2026)
Fatta a metà il 29/11 nella copia isolata `tappa4` (ramo solo locale: allora su GitHub andava solo `ccr-interfaccia`):
753d835, il primo passo (le prove di Pazienti e Statistiche per ruolo e nome), e 15d68b8, il secondo (le cinque pagine
con la veste nuova; tutte le prove verdi, `confronta_rami` 609 pagine per cartella senza differenze inattese). Fermata
prima della revisione per i limiti d'uso della settimana; poi l'ambiente nel cloud è stato azzerato e i due commit sono
andati persi. Si rifà da capo, salvando in `lavoro-tappa4`. Le decisioni del secondo passo, da riprendere:
- La larghezza (REVISIONE, punto 6) la toglie `veste.css`, una volta per tutte le pagine della veste nuova: `.v-pagina`
  toglie max-width e margini di `.pagina`/`.pagina.larga` e la griglia che `stile.css` dà ai `form` di `.pagina`
  (`:where(.v-pagina) form`); la classe `pagina` resta (animata). Con una pagina `.v-pagina` la cornice prende il fondo
  delle tavole e la barra in alto comincia a 36 px dal menu (da 900 px).
- Righe compatte: righe delle tabelle 39 px (testo 8+22+8; i bottoni piccoli nelle righe 30 px), intestazione 32 px,
  16 px fra i pezzi della pagina: a 1366×657 la pagina Pazienti mostra 9 righe intere (prima 10; con le misure delle
  tavole 7).
- Il percorso (approvato): una pagina dell'area che non è la voce scrive `{% set percorso_pagina = [titolo] %}` e
  `_barra.html` lo aggiunge («Pazienti › Cognome Nome»); `prove_menu.py` lo vuole (`TITOLO_NEL_PERCORSO`). Pazienti senza
  la riga piccola sopra il titolo; Statistiche con il titolo diviso.
- Le celle restano scritte come prima (`<td>3,0</td>`, `<option value="M" selected>`): a destra le mette la tabella
  (`v-cifre`, `v-con-barra`).
- Agganci tenuti: le classi di oggi che servono a JavaScript, animata, stampa e strumenti (`pagina`, `elenco`, `vuoto`,
  `primario`, `modulo-paziente`, `azione`, `numeri`, `allarme`, `barra-dato`, `esito-cf`, `suggerimenti`, `contatti`);
  le altre classi di prima delle cinque pagine tolte, con le loro regole di `stile.css`.
- Pezzi nuovi solo nei mattoni (REVISIONE, punto 7); una sola striscia (`striscia(..., semplice=true)` per «In breve»);
  `.v-campo .esito-cf` generale; «Prenota» e i KB (REVISIONE, punto 5) nei mattoni (`td.v-azione`,
  `v-testo-piccolo v-in-riga`); nell'animata l'onda anche su `.v-bottone` (`animazioni.js`).

Le domande per Giovanni nate lì, ancora senza risposta:
1. Statistiche: la scritta al passaggio del mouse sulle barrette, come nella tavola («Saturazione 45%», «131
   appuntamenti»)? Non è fra i testi approvati.
2. Pazienti a 1366×657: 9 righe intere invece di 10. Va bene, o righe più strette per tornare a 10?
3. Il percorso in alto con il nome del paziente («Pazienti › Cognome Nome»): va bene anche se lo schermo
   dell'accettazione lo vedono altre persone?
4. L'intestazione «Prenota» dell'ultima colonna solo per i lettori di schermo, come nella tavola: va bene, o anche scritta?
5. Il campo del file nella scheda: quello del browser («Scegli file») o disegnato in italiano, con «Nessun file
   selezionato», come nella tavola?
6. L'etichetta nascosta «Cerca un paziente» della tavola Paz1: metterla? I lettori di schermo leggerebbero un nome
   diverso da oggi.

## Unione con la 1.12.11 (28/12, ramo `lavoro-unione`)
`ccr-interfaccia` (91a3858) e `lavoro-cruscotto` (6543b69) in un commit solo; il racconto è nei LEGGIMI, *L'unione con
la 1.12.11*. Per i moduli e gli agganci:
- I file del cruscotto online (`cruscotto_busta.py`, `cruscotto_configura.py`, `cruscotto_invio.py`,
  `cruscotto_online.py`) stanno nel nucleo: le loro pagine e le loro notifiche sono del Sistema. I cinque legami nuovi
  sono in `confini.txt` con il passo della parte che usano (M2 la cassa, M4 `invii.py`, M6 gli ambulatori e la
  dashboard): in tutto 123 righe.
- Le notifiche del cruscotto hanno l'ordine 45. `prove_agganci.py` continua il confronto con d3fc35f: le parti nate dopo
  stanno in `PARTI_NUOVE`, con le loro chiavi e la loro area, e si tolgono prima di confrontare.
- Le domande nella pagina sono 28 (le 25 del piano, «Togli» di un utente, e le due del cruscotto).
