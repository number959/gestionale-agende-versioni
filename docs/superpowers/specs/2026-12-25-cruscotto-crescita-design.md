# Il cruscotto online con le tabelle della crescita

25 dicembre 2026. Progetto breve: cambia la pagina e il pacchetto «storico» del cruscotto online (passi 1 e 2 già fatti
o in corso). Tutto il resto del progetto `2026-12-13-cruscotto-fhir-design.md` e del piano del passo 2 vale com'è.

## Perché

Giovanni, 25/12: «Voglio delle tabelle che indicano la crescita, così non mi piace! Impegnatevi tutti cavolo, prendi
spunto dai migliori esempi online». La pagina di oggi dice quanto, non se è di più o di meno: chi dirige deve vedere in
dieci secondi se il gruppo cresce, dove, e rispetto a quando.

Poi, sulle prime quattro bozze: «Queste grafiche sono in linea col design che abbiamo scelto?». Non lo erano. L'aspetto
approvato il 21/11 per il programma nuovo vale anche qui, ed è **vincolante**.

E sulla pagina rifatta: «C'è del motion design? I grafici che indicano la crescita quelli con la linea no?». C'erano solo
colonne e tabelle, ferme: ora ci sono la linea della crescita, una piccola per ogni struttura, e il movimento.

Vista la pagina di prova e i due video, Giovanni ha detto «Mi piace ok»: la pagina vera si fa uguale a quella.

## Che cosa si vuole

- Una riga per struttura e una per tutte insieme: visite, incassi, non presentati, occupazione, ognuno con quanto è
  cresciuto **sul periodo prima** e **su un anno fa**.
- L'andamento degli ultimi 13 mesi, con lo stesso confronto: **una linea che si legge in un secondo**, e la tabella.
- Lo stesso per ogni stanza.
- Leggibile su PC e su telefono, da chi non conosce le tabelle.

Non si fa: nuovi tipi di dato (medici, prestazioni), previsioni, obiettivi, scaricare in Excel, scegliere le date.

Sarebbe un fallimento: una crescita falsa. Un mese a metà confrontato con uno intero, un gruppo confrontato con una
struttura in meno, un mese in rosso solo perché ha due giorni di apertura in meno.

## Strade valutate

1. **Il programma manda già i confronti e i totali dei mesi; la pagina divide e mostra.** Scelta. Con tre strutture il
   pacchetto passa da circa 38 a circa 85 KB (due blocchi da 64 KB), i conti restano quelli del programma, le regole si
   provano in Python.
2. La pagina riceve tutti i giorni di due anni e fa lei le somme. Scartata: i giorni non bastano per stanze, mezze
   giornate e interventi; fuori dal PC andrebbero due anni di giorni invece dei totali; i conti si farebbero due volte.
3. Il programma manda le percentuali già fatte. Scartata: la somma di più strutture non si può fare dalle percentuali, e
   la pagina la fa quando si sceglie «Tutte le strutture».

## L'aspetto

Quello della veste scelta (rami della 1.13: `piano/DECISIONI-VESTE.md`, `static/gettoni.css`, `static/veste.css`), con gli
stessi valori. La prova da seguire è `2026-12-25-cruscotto-crescita/prova.html` (si apre nel browser; dati inventati), con
le foto `pc.png` e `telefono.png`. Con `prova.html?periodo=…&chi=…&scuro=1` si vedono le altre viste;
`dati-primi-mesi.js` al posto di `dati.js` è la clinica nei primi mesi.

- Fondo `#F3F6FA`, schede bianche con bordo `#E3E9F4` e raggio 16; niente fasce blu grandi; blu `#1C4184` solo su voce
  scelta, bottone principale, collegamenti e barre. Titoli e numeri in Manrope, testo in Inter.
- A sinistra il menu: *Periodo* (Oggi, Settimana, Settimana scorsa, Mese, Mese scorso), *Strutture* (Tutte le strutture e
  una per una) e in fondo *Aspetto scuro*. In alto il percorso, l'ora dei dati e «Aggiorna».
- Fino a 1319 px il menu mostra solo le icone; fino a 819 px diventa la barra in basso, con la scelta della struttura in
  alto. La tabella delle strutture, quella dei mesi e quella delle stanze hanno una versione stretta: si usa quando la larga non ci
  sta, misurandola, non secondo lo schermo. Nessuna tabella esce di lato da 360 px in su.
- Due aspetti, chiaro e scuro, al posto dei quattro stili di oggi (Clinica, Notturno, Carta, Contrasto, che venivano dal
  prototipo; la pagina non è mai uscita, nessuno li ha scelti). La prima volta vale quello del dispositivo; poi si
  ricorda la scelta. Contrasto del testo almeno 4,5:1 in tutti e due (i colori della prova ci sono già: il più basso è
  4,84).
- Dopo ogni scelta il fuoco della tastiera resta sul comando premuto, e chi ascolta la pagina sente la frase nuova. Il posto
  della barra di scorrimento c'è sempre, così la pagina non si stringe passando da Oggi a Mese. Su carta escono solo i numeri,
  senza menu.

## La pagina

Si apre su **Mese** (il primo del mese, quando non c'è ancora: Mese scorso). Dall'alto:

1. Il titolo e una frase che risponde: «178 visite e 17.350 € in più di un anno fa. Crescono Centro Nord e Poliambulatorio
   Mare, cala Centro Sud.» Senza un anno fa si confronta con il periodo prima; senza nessuno dei due la frase non c'è.
2. La striscia con quattro numeri (visite, incassi, non presentati, stanze occupate; tre per il Reparto), ognuno con i due
   confronti, e nella stessa scheda **la linea della crescita**: si preme un numero e la linea diventa la sua.
3. «La crescita, struttura per struttura», con una linea piccola sotto ogni nome.
4. «Mese per mese»: la tabella degli ultimi 13 mesi, dal più nuovo.
5. «Giorno per giorno»: le visite per settimana, dai giorni che lo storico ha già, senza la settimana di cui ha solo un
   pezzo; da aprire, i numeri di ogni giorno del periodo (per la Direzione anche pagamenti e incassi).
6. «Altri numeri»: interventi di sala, mezze giornate senza medico, disdetti.
7. Solo Direzione, «Come hanno pagato»: gli incassi del periodo per modo di pagamento (scelta di Giovanni del 13/12).
8. «Le stanze», in tutti e quattro i periodi.
9. Una riga che spiega colori e punti, e «Come si contano» da aprire, com'è oggi.

Le visite sono gli appuntamenti **segnati** come fatti: se la segreteria lascia molti appuntamenti passati senza esito, le
visite sembrano calare. Quando nel periodo, o in uno dei suoi due confronti, quelli da segnare sono almeno il 2% delle
visite, sotto la frase una nota lo dice: «140 appuntamenti di novembre non sono mai stati segnati: la crescita può sembrare
più alta». Se tutte insieme sono sotto il 2% e una struttura no, la nota dice quale.

**Oggi**: appuntamenti, fatti, da fare, da segnare, non presentati o disdetti; per struttura; il confronto è con lo stesso
giorno della settimana prima, preso dai giorni dello storico (se quel giorno non c'è, o se oggi non ci sono appuntamenti:
«—»). Restano da confermare e mezze giornate dei prossimi giorni, che la pagina ha già.

**Reparto**: niente incassi, da nessuna parte. Al loro posto, nella tabella dei mesi, l'occupazione.

Le parole: «visite» sono gli appuntamenti fatti; «non presentati» la parte dei non presentati fra fatti e non presentati;
«occupazione» la parte delle ore di turno piena di visite. Sono le formule di oggi.

## La linea della crescita

- Quest'anno in blu (3 px), un anno prima più chiara (2 px), con almeno 3:1 di contrasto anche sopra i colori. Lo spazio in
  mezzo è verde dove va meglio di un anno prima e rosso dove va peggio (nei non presentati al contrario), abbastanza forte da
  vedersi prima del velo azzurro che sta sotto. Chi non distingue il verde dal rosso legge la frase sopra la linea: «Sopra la
  linea di un anno prima è meglio (verde), sotto è peggio (rosso)», al contrario nei non presentati.
- In fondo un punto e i due numeri, con il nome del mese o i giorni della settimana: «115 dicembre», «102 un anno prima»; sul
  telefono «115 dic», «102 dic 2025». Mai «adesso»: sotto una media al giorno sembra il numero di oggi.
- Sopra i quattro numeri c'è scritto «Premi un numero per vedere la sua linea.», e accanto a ogni linea piccola quale misura è:
  «linea: visite al giorno».
- Tredici punti. Visite e incassi sono **al giorno**, in media nei giorni aperti: così un mese a metà si confronta lo stesso;
  non presentati e stanze occupate sono le percentuali. Il mese in corso si confronta con gli stessi giorni di un anno prima.
  La linea finisce nel periodo che si guarda.
- **Si parte sempre da zero.** Una scala tagliata fa sembrare enorme una crescita del 3%.
- **Un punto per settimana**, senza l'anno prima, in Settimana e Settimana scorsa, e in tutte le viste finché il gruppo ha meno
  di 6 mesi: è quello che la clinica vedrà all'inizio.
- Si legge punto per punto con il mouse, con il dito e con la tastiera (frecce, Inizio, Fine, Esc): un cartello dice il mese,
  i due valori, la crescita e «2.685 visite in 25 giorni aperti, un anno prima 2.431 in 26» (sul telefono solo la prima metà).
  Per visite e incassi accanto alla crescita c'è scritto «a parità di giorni»: la linea confronta le medie al giorno, i numeri
  sopra e le tabelle confrontano i totali, e senza quelle parole due percentuali diverse per lo stesso mese sembrano un errore.
  Su PC il cartello sta in basso, dove la linea passa di rado; sul telefono sopra la linea, al posto del titolo, dove il dito
  non lo copre, e resta finché non si tocca altrove.
- Un periodo senza giorni aperti non è uno zero: la linea si interrompe, il cartello dice «nessun giorno aperto», e se è
  l'ultimo al posto del numero c'è «chiuso». Lo stesso per un numero che non si può calcolare: «nessun numero» e «—». Un
  punto da solo si vede come un pallino.
- La linea piccola di una struttura segue la misura scelta; la sua scala non parte da zero (dal 55% del massimo, o dal
  minimo): serve a vedere la forma, i numeri sono accanto.

## Il movimento

Breve, una volta sola, e solo se spiega qualcosa: fa vedere da dove si è partiti e dove si è arrivati.

- **Alla prima apertura** si disegna da sinistra a destra la linea di un anno prima; da lì sale (o scende) quella di adesso, e
  insieme salgono i numeri, partendo dai valori di un anno prima. In tutto un secondo: di più, e chi dà un'occhiata legge i
  numeri di un anno prima.
- **Quando si cambia** misura, struttura o periodo, linee e numeri si muovono da quello che si vedeva a quello nuovo, in sei
  decimi di secondo. Un cambio fatto mentre qualcosa si muove parte da lì: comunque si prema, si arriva ai numeri giusti. Se i
  mesi non sono gli stessi (da Mese a Mese scorso) la linea nuova compare al suo posto: scivolando direbbe il falso. Il verde e
  il rosso si scambiano a sei decimi della strada, e i due numeri in fondo vanno subito al loro posto.
- Le frecce dei quattro numeri salgono o scendono, le barre crescono, il punto dei dati di Oggi batte tre volte, «Aggiorna»
  gira. Le frecce delle tabelle si muovono solo alla prima apertura.
- Quando la pagina si ridisegna da sola (finestra più larga o più stretta, telefono girato, stampa, aspetto) niente si muove, e
  un cartello aperto resta aperto sullo stesso mese. In Oggi le barre crescono quando si apre, non a ogni lettura.
- Niente si muove se i dati non sono cambiati, niente si ripete da solo, e chi nel suo dispositivo ha chiesto meno movimento
  (`prefers-reduced-motion`) vede tutto già al suo posto.

## Le regole della crescita

- **Con che cosa si confronta.** Settimana e settimana scorsa: gli stessi giorni di 7 e di 364 giorni prima (stesso giorno
  della settimana). Mese: gli stessi numeri di giorno del mese prima (fino alla sua fine) e dell'anno prima. Mese scorso: il
  mese intero prima e lo stesso mese intero dell'anno prima.
- **Quando un confronto c'è.** Solo se la struttura lavorava già con il programma per tutto il periodo di confronto, cioè se
  ha cominciato al più tardi il suo primo giorno aperto. Da quando ha cominciato, lavora: una settimana vuota, come a gennaio,
  non è un nuovo inizio. Se il confronto manca la pagina scrive «—».
- **Quando ha cominciato.** Il primo giorno con appuntamenti, lasciando fuori le prove e gli anni scritti male. Le prove sono
  pochi appuntamenti al giorno, il lavoro molti di più: finiscono con l'ultimo giorno, fra i primi 24, a cui nessuno fin lì è
  arrivato a un terzo della media dei 12 dopo. Finiscono anche con un vuoto lungo almeno il doppio di ognuno dei sei che lo
  seguono: fra i primi sei vuoti sempre, dopo solo se nessun giorno fin lì è arrivato a quella media, se no è una chiusura. Un
  giorno solo non è ancora un inizio. Per gli incassi la stessa regola, con i pagamenti. Scelta fra una trentina su migliaia di
  casi inventati: con qualche prova prima dell'inizio il mese passa per intero, e fa una crescita falsa, in meno di 2 casi su
  100; con un addestramento di una o due settimane in 6-12 su 100, con i soli vuoti erano 58.
- **Mesi interi con mesi interi.** Un mese cominciato a metà non si confronta con quello dopo. Il mese in corso si
  confronta solo con gli stessi giorni.
- **Tutte le strutture insieme** si confrontano solo quando nei due periodi ci sono le stesse strutture, tutte intere; se no
  «—», e una riga dice quale struttura manca e da quando ha numeri. Una struttura chiusa per tutto un periodo in quel periodo
  non c'è: una in ferie non deve sembrare un calo del gruppo; chiusa in tutti e due non toglie il confronto alle altre. Una
  mai usata non conta, e la sua riga dice «nessun dato del periodo». Vale nelle tabelle, nella linea, nei mesi e in Oggi,
  dove al posto dei giorni aperti contano gli appuntamenti del giorno.
- **Gli incassi di tutte insieme** sono quelli delle strutture che segnano i pagamenti, e si confrontano solo se nei due
  periodi li segnavano le stesse. Sotto la frase una riga dice chi non li segna, o li segna da poco: «Poliambulatorio Mare non
  segna i pagamenti: negli incassi non c'è.»
- **Percentuali.** I numeri crescono in percento; non presentati e occupazione, che sono già percentuali, in punti. Con zero
  da cui partire non c'è percentuale: «—». Dal 1000% in su «12 volte» invece di «+1.100,0%».
- **Il colore dice se è una buona notizia**, non se il numero sale: meno non presentati, meno disdetti e meno mezze giornate
  senza medico sono verdi. In più del colore ci sono sempre la freccia e il segno.
- **Grigio** quello che cambia poco: meno del 2%, o di 1 punto. Si guarda la **media per giorno aperto**, così un mese con
  due giorni in meno non diventa rosso per questo. Se la media e il numero vanno in direzioni opposte, è grigio.
- **Quello che manca non è zero.** L'occupazione di una struttura senza turni, i non presentati di un mese senza visite, gli
  incassi di prima che si segnassero i pagamenti o di chi non li ha mai segnati: «—», mai «0», «0 €» o «0,0%». Non hanno
  crescita e la frase non ne parla.
- Dove i giorni aperti non sono gli stessi, la pagina lo scrive: «4 giorni aperti: 1 in più della settimana prima».

## I dati

`formato` resta 1: niente è stato pubblicato. Nello storico, per ogni struttura:

- in ogni periodo `giorni_aperti`, e due gruppi facoltativi, `prima` e `anno`: `da`, `a`, `giorni_aperti`,
  `appuntamenti`, `minuti_turno`, `minuti_occupati`, `mezze`, `libere`, `stanze`, `interventi` e, solo Direzione e solo se
  c'è, `incassato`;
- `mesi`, dal più vecchio al più nuovo, al massimo 26 (25 chiusi e quello in corso), solo da quando la struttura ha
  cominciato: `da`, `a`, `giorni_aperti`, `appuntamenti`, `minuti_turno`, `minuti_occupati` e, come sopra, `incassato`.
  `da` è il primo del mese, o il giorno in cui la struttura ha cominciato se non lavorava già dal primo giorno aperto: così la
  pagina vede che il mese non è intero. Sono 26 perché ognuno degli ultimi 13 trovi il suo anno prima: con 14 la colonna «su un anno fa»
  avrebbe due righe piene su tredici;
- `settimane`, dalla più vecchia alla più nuova, al massimo 13, con le stesse chiavi dei mesi: dal lunedì alla domenica,
  quella in corso fino a ieri. Solo quelle in cui la struttura lavorava già dal primo giorno aperto. Circa 3,4 KB per
  struttura;
- `incassato` è `{numero, cent}`: solo il totale, senza i modi di pagamento.

Un giorno è aperto quando `ambulatori.riepilogo_periodo` lo dà aperto e non chiuso. Ogni numero, dei mesi e dei confronti, è
quello che darebbe il Riepilogo del periodo con le stesse date.

## I controlli

Gli stessi in Python e nella pagina, sugli stessi esempi (`strumenti/cruscotto_vettori.json`), oltre a quelli di oggi:

- periodi di confronto: cominciano prima di finire e finiscono prima che cominci il periodo; cinque stati, minuti, mezze
  giornate e stanze come nei periodi; `giorni_aperti` non più dei giorni;
- mesi: al massimo 26, uno dopo l'altro senza salti, ognuno dentro il suo mese e fino alla sua fine, quello in corso fino a
  ieri;
- settimane: al massimo 13, una dopo l'altra senza salti, ognuna dal lunedì alla domenica, quella in corso fino a ieri;
- nel Reparto `incassato` non ci può essere.

## Che cosa esce dal PC in più

Totali di 25 mesi e di 13 settimane per struttura: appuntamenti per stato, minuti di turno e occupati, giorni aperti e, solo nella busta
della Direzione, quanto è stato incassato e in quanti pagamenti. Mai nomi, mai orari, mai medici. Va scritto nell'elenco
che legge la persona della privacy (progetto del 13/12, sezione 9).

## Che cosa cambia del passo 2

- Il Compito 6 (buste) entra com'è: la crescita cambia solo quello che la pagina disegna dopo averle aperte.
- Il Compito 7 (ritardi, giornata finita, ultimo visto) tiene tutte le regole; cambia dove si vedono: nella tabella di
  Oggi una pastiglia per struttura (sabbia «in ritardo», rossa «ferma dalle 10:30», grigia «giornata finita»), e sopra la
  striscia la nota sabbia o rossa, come le note della veste.

## Da sapere

- Nei primi mesi «su un anno fa» non ci sarà: serve un anno di dati nel programma. La pagina allora mostra solo il
  confronto con il periodo prima, senza colonne vuote, e la linea va per settimane, da sola.
- Se in un mese solo una parte delle agende era nel programma, il programma non può saperlo: la crescita di quello dopo
  sembrerà più alta del vero (se quella parte era meno di un terzo, all'inizio, il programma la lascia fuori).
- A una struttura che comincia piano, o con poche visite sparse, può mancare qualche settimana all'inizio: il programma non sa
  distinguere quelle visite dalle prove, e preferisce un confronto in meno a una crescita falsa.
