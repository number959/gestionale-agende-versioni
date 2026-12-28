# -*- coding: utf-8 -*-
"""La guida del programma, scritta una volta sola e usata in tre modi:

1. la pagina Aiuto → Come fare… con un articolo per ogni cosa da fare,
   i passi numerati e un'immagine con gli stessi numeri;
2. la guida sullo schermo: il pulsante "Mostrami sullo schermo" (o Aiuto →
   Guida di questa pagina) apre la pagina giusta e, passo per passo,
   illumina il punto dove cliccare con un fumetto che spiega;
3. la versione da stampare (e il PDF), tutti gli articoli di seguito;
4. la videoguida: «Guarda il video» mostra la guida sullo schermo registrata
   sui dati di prova, con un puntatore che va dove si clicca
   (static/video/<articolo>.webm, prodotti da strumenti/genera_video_guida.py
   con gli stessi passi).

Un passo e' un dizionario: 'titolo' e 'testo', e se il passo indica un punto
della pagina 'sel' (selettore CSS) e facoltativo 'contiene' (il testo che
l'elemento deve contenere, per scegliere fra piu' pulsanti uguali). Un passo
senza 'sel' e' un fumetto al centro. Le immagini le produce
strumenti/genera_immagini_guida.py dai dati di prova, con gli stessi 'sel'.
"""
import json
import logging
import os
import re
from datetime import date, timedelta

from flask import Blueprint, render_template, abort, url_for, request, Response, redirect

import accessi

bp = Blueprint('guida', __name__, url_prefix='/aiuto')


def P(titolo, testo, sel=None, contiene=None):
    d = {'titolo': titolo, 'testo': testo}
    if sel:
        d['sel'] = sel
    if contiene:
        d['contiene'] = contiene
    return d


# endpoint: la pagina dove si fa (per la guida sullo schermo)
# apri: come aprirla dal programma (endpoint, argomenti; 'OGGI' = la data di oggi, 'MESE' = il mese,
#   'LUNEDI_PROSSIMO' = il lunedi della settimana prossima,
#   'FASCE' = il primo giorno da oggi con un turno a fasce proprie, nella sua struttura)
# condizione: la guida vale solo se nella pagina c'e' questo elemento
# foto: la pagina da fotografare sui dati di prova ({martedi}, {domani}, {oggi})
ARTICOLI = [
    # ------------------------------------------------------------ primi passi
    dict(slug='come-e-fatto', gruppo='Primi passi', titolo='Come è fatto il programma',
         in_breve='Un giro di un minuto: il menu, la pagina Oggi, la ricerca e dove trovare aiuto.',
         endpoint='cruscotto.oggi', apri=('cruscotto.oggi', {}), foto='/oggi',
         passi=[
             P('Per cominciare', 'Il gestionale si apre sempre sulla pagina Oggi: quello che serve sapere entrando la mattina. '
               'Questo giro mostra dove sono le cose; si chiude quando si vuole con Esc o con la ×.'),
             P('Oggi', 'Chi aspettare adesso e nelle prossime due ore, con il pulsante Arrivato; sotto, interventi, '
               'cose da fare, telefonate e cassa.', '[data-guida="menu-oggi"]'),
             P('Agenda', 'La griglia del giorno: una colonna per stanza, una riga per fascia oraria. È da qui che si prenota. '
               'Settimana, mese ed elenco sono le linguette in cima alla pagina.', '[data-guida="menu-giorno"]'),
             P('Pazienti', 'L\'anagrafica: cercare, aprire la scheda, vedere gli appuntamenti e i documenti di un paziente.',
               '[data-guida="menu-pazienti"]'),
             P('Turni', 'I turni del personale (medici, infermieri, OSS e gli altri) nel mese, nella settimana e nel '
               'giorno a ore.', '[data-guida="menu-turni"]'),
             P('Dove si fa', 'In quale struttura del gruppo si fa una prestazione: si scrive la prestazione e si vedono le '
               'strutture, i loro recapiti e il messaggio pronto per il paziente.', '[data-guida="menu-dove"]'),
             P('Segreteria', 'Il lavoro di tutti i giorni oltre a prenotare: conferme, da confermare, chiusura della '
               'giornata, cose da fare, lista d\'attesa. Il numero accanto dice quante prenotazioni sono in sospeso.',
               '[data-guida="menu-segreteria"]'),
             P('Cerca', 'Scrivere qui (o premere il tasto /) un cognome, un telefono, un giorno come "domani" o "24/9", '
               'oppure una prestazione per sapere dove si fa.', '[data-guida="menu-cerca"]'),
             P('Aiuto', 'Da qui si torna sempre a questa guida: "Guida di questa pagina" per un giro sulla pagina aperta, '
               '"Come fare…" per tutte le guide, con le immagini e i video, "Novità" per cosa c\'è di nuovo.',
               '[data-guida="menu-aiuto"]'),
             P('Configura', 'Stanze, medici e turni, l\'importazione da Excel, le impostazioni e gli aggiornamenti: si '
               'usano di rado.', '[data-guida="menu-configura"]'),
             P('Adesso', 'In cima a Oggi: chi è in ritardo e chi arriva, con i pulsanti per segnarlo arrivato.',
               '[data-guida="oggi-adesso"]'),
         ]),
    dict(slug='medici-turni', gruppo='Primi passi', titolo='Aggiungere un medico e i suoi turni',
         in_breve='Senza turni la griglia resta grigia: i turni dicono chi c\'è, dove e a che ora.',
         endpoint='anagrafiche.elenco', apri=('anagrafiche.elenco', {}), foto='/anagrafiche',
         passi=[
             P('Apri le anagrafiche', 'Menu Configura → Anagrafiche. In alto, "Per cominciare" dice cosa manca ancora.'),
             P('Aggiungi il medico', 'Cognome, nome, specialità e colore (serve a riconoscerlo nella griglia). '
               'Email e telefono servono per mandargli la sua agenda.', '[data-guida="anagrafiche-medico-nuovo"]'),
             P('Aggiungi un turno', 'Medico, stanza, giorno della settimana e orario: per esempio Lippiello, Ambulatorio 1, '
               'lunedì dalle 8 alle 14. Si ripete ogni settimana. "Durata delle fasce" dice ogni quanto comincia una '
               'visita in quel turno (vedi Le fasce di ogni ambulatorio).', '[data-guida="anagrafiche-turno-nuovo"]'),
             P('Chi viene senza giorno fisso', 'Per una sostituzione o per chi viene ogni tanto c\'è il turno di un giorno solo.',
               '[data-guida="anagrafiche-turno-giorno"]'),
             P('Ferie e assenze', 'Nei giorni di assenza i turni del medico non aprono fasce, e il programma elenca gli '
               'appuntamenti da spostare.', '[data-guida="anagrafiche-assenza-nuova"]'),
             P('Quando un turno finisce', 'Si apre il turno e si scrive la data in "Fino al". Eliminarlo toglierebbe le '
               'sue ore anche dalle statistiche dei mesi già passati.'),
             P('Le sue email', 'Aprendo il medico, in fondo ci sono le email automatiche ai suoi pazienti e "Nuova email '
               'per questo medico", se ha informative sue.'),
         ]),
    dict(slug='fasce-turno', gruppo='Primi passi', titolo='Le fasce di ogni ambulatorio',
         in_breve='Ogni turno può avere fasce sue (visite ogni 20 minuti, endoscopia ogni 15): la prestazione '
                  'occupa le fasce intere che le servono.',
         endpoint='giorno', apri=('giorno', {'iso': 'FASCE'}), condizione='[data-guida="giorno-fasce-turno"]',
         foto='/giorno/{martedi}?struttura=1',
         passi=[
             P('La durata delle fasce', 'Configura → Anagrafiche, Modifica sul turno, "Durata delle fasce": ogni quanto '
               'comincia una fascia, dall\'ora di inizio del turno. "Come la struttura" lascia le fasce di tutta la '
               'clinica, che si scelgono nella struttura.'),
             P('Nella griglia', 'La colonna lo dice in alto: "fasce da 15\'". Le altre stanze restano come prima.',
               '[data-guida="giorno-fasce-turno"]'),
             P('Le fasce libere', 'Ogni fascia libera mostra la sua ora: un clic e il modulo si apre con quell\'orario e '
               'il medico di turno.', '[data-guida="giorno-fascia-ora"]'),
             P('Fasce intere', 'La prestazione occupa tutte le fasce che tocca: una colonscopia da 45 minuti con fasce da '
               '15 ne occupa tre, una visita più corta della fascia la occupa tutta. Nella stessa fascia il programma '
               'non salva un altro appuntamento.', '[data-guida="giorno-occupata"]', 'Colonscopia'),
             P('Prima disponibilità e orari a mano', 'Prima disponibilità e Sposta propongono le ore delle fasce. Un\'ora '
               'scritta a mano che non è l\'inizio di una fascia si salva, con un avviso che lo dice.'),
         ]),
    # --------------------------------------------------------- tutti i giorni
    dict(slug='prenotare', gruppo='Tutti i giorni', titolo='Prenotare un appuntamento',
         in_breve='Dalla griglia: clic su una fascia "libero", paziente, prestazione, Salva.',
         endpoint='appuntamento', apri=('appuntamento', {'data': 'OGGI'}), condizione='#cerca_paziente',
         foto='/appuntamento?data={martedi}&ora=11:00&risorsa=1&struttura=1',
         passi=[
             P('Dalla griglia', 'Nella griglia del giorno si clicca su una fascia con scritto "libero": il modulo si apre '
               'con stanza, ora e medico di turno già scelti. In alternativa, il pulsante Nuovo appuntamento.'),
             P('Cerca il paziente', 'Si scrivono le prime lettere del cognome o il telefono e si sceglie dall\'elenco. '
               'Se è la prima volta basta scrivere cognome e telefono: la scheda si crea da sola.', '#cerca_paziente'),
             P('Cognome e telefono', 'Per un paziente nuovo. Il telefono serve per le conferme su WhatsApp, l\'email per le '
               'email automatiche (per esempio la preparazione agli esami).', '#paziente'),
             P('Nascita, codice fiscale, indirizzo', 'Finiscono nella scheda del paziente. Il codice fiscale si controlla '
               'mentre si scrive e riempie data, sesso e luogo di nascita; senza codice, si calcola dai dati.',
               '[data-guida="codice-fiscale"]'),
             P('Stanza e medico', 'Già scelti dalla fascia cliccata; si possono cambiare.', '#risorsa'),
             P('Prestazione', 'La durata segue la prestazione; se serve diversa, si cambia in "Durata in minuti".',
               '#prestazione'),
             P('Giorno e ora', 'Si possono cambiare anche qui. Se la stanza o il medico sono già occupati il programma lo '
               'dice e non salva.', '#data'),
             P('Salva', 'Salva appuntamento (anche Ctrl + Invio). Si torna alla giornata con l\'appuntamento al suo posto.',
               '[data-guida="appuntamento-salva"]'),
         ]),
    dict(slug='mese', gruppo='Tutti i giorni', titolo='Il mese: chi c\'è e la sala operatoria',
         in_breve='Agenda → Mese: giorno per giorno appuntamenti, posti liberi, medici e interventi in sala.',
         endpoint='viste.mese', apri=('viste.mese', {'aaaamm': 'MESE'}), foto='/mese/{mese}?struttura=1',
         passi=[
             P('Apri il mese', 'Dentro Agenda, la linguetta Mese: il mese del giorno che si sta guardando; le frecce '
               'cambiano mese.', '[data-guida="menu-mese"]'),
             P('Ogni giorno', 'Quanti appuntamenti, quante fasce sono ancora libere e chi è di turno. Clic sul giorno per '
               'aprire la sua griglia.', '[data-guida="mese-giorno"]'),
             P('Sala operatoria', 'Gli interventi del giorno con i chirurghi. "Sala libera" dice chi opera di solito in '
               'quel giorno della settimana e non ha ancora interventi: lì c\'è posto.', '[data-guida="mese-sala"]'),
             P('Un medico solo', 'Scelto un medico, il mese mostra solo i suoi appuntamenti. Stampa per il foglio.',
               '[data-guida="mese-medico"]'),
         ]),
    dict(slug='cercare', gruppo='Tutti i giorni', titolo='Trovare un paziente o un giorno',
         in_breve='La casella Cerca in alto trova pazienti, medici e giorni, da qualsiasi pagina.',
         endpoint='pazienti.elenco', apri=('pazienti.elenco', {}), foto='/pazienti?q=sepe',
         passi=[
             P('Da ogni pagina', 'Tasto / oppure clic sulla casella Cerca in alto. Si scrive un cognome, un numero di '
               'telefono, un medico o un giorno ("domani", "lunedì", "24/9").', '[data-guida="menu-cerca"]'),
             P('La pagina Pazienti', 'Per cercare con più calma, vedere gli ultimi inseriti o aggiungere un paziente senza '
               'prenotare.', '[data-guida="pazienti-cerca"]'),
             P('La scheda', 'Clic sul nome: telefono, appuntamenti passati e futuri, documenti, cose da fare.',
               '[data-guida="pazienti-apri"]'),
             P('Doppioni', 'Se lo stesso paziente è stato scritto due volte, dalla scheda "Possibili doppioni" si uniscono '
               'le due schede senza perdere niente.'),
         ]),
    dict(slug='codice-fiscale', gruppo='Tutti i giorni', titolo='Codice fiscale, data e luogo di nascita',
         in_breve='Il codice fiscale si controlla mentre lo si scrive e riempie data, sesso e luogo di nascita; se '
                  'manca, si calcola dai dati.',
         endpoint='pazienti.scheda', apri=('pazienti.scheda', {}), condizione='[data-guida="codice-fiscale"]',
         foto='/pazienti/{paziente_esempio}',
         passi=[
             P('Il codice fiscale', 'Si scrive com\'è sulla tessera sanitaria, anche con gli spazi. Il programma lo '
               'controlla mentre si scrive: sotto compare «Codice fiscale corretto» oppure cosa non va, per esempio '
               'l\'ultima lettera sbagliata. Un codice sbagliato non si salva.', '[data-guida="codice-fiscale"]'),
             P('Data, sesso e luogo', 'Da un codice giusto si riempiono da soli data, sesso e luogo di nascita, se sono '
               'vuoti. Si possono sempre correggere.', '#sesso'),
             P('Il luogo di nascita', 'Si scrivono le prime lettere del comune o dello stato estero e si sceglie '
               'dall\'elenco, che ha anche i comuni che non esistono più. Due comuni con lo stesso nome si distinguono '
               'dalla provincia.', '[data-guida="luogo-nascita"]'),
             P('Senza la tessera', 'Con cognome, nome, sesso, data e luogo di nascita il codice si calcola da solo. Va '
               'controllato sulla tessera alla prima occasione: in rari casi (omocodia) quello vero è diverso.'),
             P('Se non torna', 'Se il codice non corrisponde al cognome, al nome, alla data o al luogo scritti, salvando '
               'compare un avviso: è sbagliato uno dei due, e fa fede la tessera sanitaria.'),
             P('Anche nella prenotazione', 'Gli stessi campi, con lo stesso controllo, ci sono nel modulo di '
               'prenotazione: i dati finiscono nella scheda del paziente.'),
         ]),
    dict(slug='controllo-codici-fiscali', gruppo='Tutti i giorni', titolo='Controllare i codici fiscali in archivio',
         in_breve='Pazienti → Controllo dei codici fiscali: quelli che non vanno, quelli che non tornano con i dati, i '
                  'doppioni e chi è senza codice.',
         endpoint='pazienti.codici_fiscali', apri=('pazienti.codici_fiscali', {}), foto='/pazienti/codici-fiscali',
         passi=[
             P('Apri il controllo', 'Dalla pagina Pazienti, pulsante «Controllo dei codici fiscali». In cima, quanti '
               'sono da vedere.', '[data-guida="codici-riepilogo"]'),
             P('Non validi', 'Codici salvati con un errore prima della versione 1.7, con il motivo. Clic sul nome: nella '
               'scheda si corregge e si vede subito se va.', '[data-guida="codici-non-validi"]'),
             P('Non corrispondono', 'Codici validi che però dicono un altro cognome, nome, data, sesso o luogo: è '
               'sbagliato il codice o il dato.', '[data-guida="codici-non-coerenti"]'),
             P('Su più schede', 'Lo stesso codice su due schede: di solito la stessa persona inserita due volte. «Unisci» '
               'mette insieme le schede, con tutti gli appuntamenti.', '[data-guida="codici-doppi"]'),
             P('Da calcolare', 'Schede con tutti i dati ma senza codice: «Calcola e salva» li scrive tutti, dopo una '
               'copia di sicurezza.', '[data-guida="codici-calcolabili"]'),
             P('Senza codice', 'Chi non ha il codice né i dati per calcolarlo, a partire da chi ha un appuntamento: si '
               'chiedono quando viene, o si scrive il codice della tessera.', '[data-guida="codici-senza"]'),
         ]),
    dict(slug='stato', gruppo='Tutti i giorni', titolo='Arrivato, disdetto, non presentato',
         in_breve='Un clic sull\'appuntamento e un clic sullo stato. I disdetti liberano la fascia.',
         endpoint='appuntamento', apri=('giorno', {'iso': 'OGGI'}), condizione='[data-guida="appuntamento-stato"]',
         foto='/appuntamento/{app_esempio}',
         passi=[
             P('Apri l\'appuntamento', 'Nella griglia si clicca sull\'appuntamento colorato.'),
             P('Cambia lo stato', 'Confermato (ha risposto alla conferma), Arrivato (è in sala d\'attesa), Non presentato, '
               'Disdetto. Rimetti prenotato annulla l\'ultimo cambio.', '[data-guida="appuntamento-stato"]'),
             P('Più veloce', 'Dalla pagina Oggi e dalla Chiusura della giornata il pulsante Arrivato è già accanto al nome, '
               'senza aprire l\'appuntamento.'),
             P('Posto liberato', 'Se un appuntamento futuro viene disdetto, il programma dice chi in lista d\'attesa va bene '
               'per quel posto.'),
         ]),
    dict(slug='spostare', gruppo='Tutti i giorni', titolo='Spostare un appuntamento',
         in_breve='Dall\'appuntamento, Sposta: il programma propone i primi posti liberi dello stesso medico.',
         endpoint='appuntamento', apri=('giorno', {'iso': 'OGGI'}), condizione='[data-guida="appuntamento-stato"]',
         foto='/appuntamento/{app_esempio}',
         passi=[
             P('Sposta', 'Nell\'appuntamento, in alto, il collegamento Sposta.', '[data-guida="appuntamento-sposta"]'),
             P('Scegli il posto', 'Sposta qui accanto a uno dei posti proposti, oppure data e ora a mano. Il messaggio per '
               'avvisare il paziente è già scritto.'),
             P('Tutti gli appuntamenti di un medico', 'Per ferie o assenza: Anagrafiche → Aggiungi assenza, poi il '
               'programma propone dove spostare ciascun appuntamento.'),
         ]),
    dict(slug='conferme', gruppo='Tutti i giorni', titolo='Le conferme del giorno dopo',
         in_breve='Segreteria → Conferme: per ogni paziente WhatsApp o email con il messaggio già scritto.',
         endpoint='viste.conferme', apri=('viste.conferme', {}), foto='/conferme',
         passi=[
             P('Apri le conferme', 'Menu Segreteria → Conferme (tasto C). Si apre il prossimo giorno di lavoro: il venerdì '
               'mostra il sabato o il lunedì.', '[data-guida="menu-segreteria"]'),
             P('Contatta', 'WhatsApp o Email aprono il messaggio già scritto con giorno, ora e indicazioni: resta solo da '
               'inviarlo. Chiama compone il numero.', '[data-guida="stato-contatti"]'),
             P('Segna la risposta', 'Confermato quando il paziente risponde; Disdetto se rinuncia (la fascia si libera).',
               '[data-guida="stato-pulsanti"]'),
             P('Promemoria automatici', 'Con i promemoria accesi (Configura → Email e WhatsApp) la colonna Promemoria dice '
               'cosa è partito da solo; Manda lo manda adesso. Restano da chiamare solo gli altri.'),
             P('Il testo', 'Il messaggio si cambia in Configura → Impostazioni → Messaggi ai pazienti.'),
         ]),
    dict(slug='chiusura', gruppo='Tutti i giorni', titolo='Chiudere la giornata',
         in_breve='A fine giornata: chi è arrivato e chi no, in un colpo solo.',
         endpoint='segreteria.chiusura', apri=('segreteria.chiusura', {'iso': 'OGGI'}), foto='/chiusura/{martedi}',
         passi=[
             P('Apri la chiusura', 'Menu Segreteria → Chiusura della giornata. Dopo le 18 lo ricorda anche la campanella.'),
             P('Seleziona e segna', 'Si spuntano i pazienti e si preme Segna i selezionati come arrivati (o come non '
               'presentati).', '[data-guida="chiusura-arrivati"]'),
             P('Da incassare', 'Sotto, chi è arrivato con un importo e non ha ancora pagato.'),
             P('Giorni indietro', 'Se qualche giornata passata è rimasta aperta, è elencata in fondo e fra gli avvisi della campanella.'),
         ]),
    dict(slug='da-confermare', gruppo='Tutti i giorni', titolo='Prenotazioni in sospeso (Da confermare)',
         in_breve='Quando manca la stanza o il paziente deve richiamare: un appunto che poi diventa appuntamento.',
         endpoint='segreteria.da_confermare', apri=('segreteria.da_confermare', {}), foto='/da-confermare',
         passi=[
             P('Scrivi l\'appunto', 'Cosa c\'è da confermare, e se si sa giorno, ora, medico, paziente. Aggiungi.',
               '[data-guida="da-confermare-testo"]'),
             P('Prenota', 'Quando si sa tutto, Prenota apre il modulo già compilato; salvando, l\'appunto si chiude.',
               '[data-guida="da-confermare-prenota"]'),
             P('Più insieme', 'Spuntati più appunti e scelta la stanza, Prenota i selezionati li mette tutti in agenda.',
               '#prenota-insieme'),
             P('Nella giornata', 'Gli appunti di un giorno compaiono anche in cima alla griglia di quel giorno.'),
         ]),
    dict(slug='attesa', gruppo='Tutti i giorni', titolo='Lista d\'attesa',
         in_breve='Chi vuole un posto prima: quando uno si libera, il programma dice chi chiamare.',
         endpoint='segreteria.attesa', apri=('segreteria.attesa', {}), foto='/attesa',
         passi=[
             P('Aggiungi', 'Paziente, medico o prestazione se contano, e da quando a quando va bene.',
               '[data-guida="attesa-nuova"]'),
             P('Posto libero', 'Quando un appuntamento futuro viene disdetto, il programma avvisa e propone chi in lista va '
               'bene, dal più vecchio.'),
             P('Prima disponibilità', 'Da ogni riga si cerca il primo posto libero di quel medico.'),
         ]),
    dict(slug='cose-da-fare', gruppo='Tutti i giorni', titolo='Cose da fare e avvisi',
         in_breve='Promemoria per la segreteria: richiamare, sollecitare un referto. Arrivano fra gli avvisi della campanella.',
         endpoint='segreteria.cose_da_fare', apri=('segreteria.cose_da_fare', {}), foto='/cose-da-fare',
         passi=[
             P('Scrivi cosa', 'Cosa fare e per che giorno. Anche dalla scheda del paziente o dall\'appuntamento, con '
               '"Ricordami di…".', '[data-guida="cose-da-fare-nuova"]'),
             P('Gli avvisi', 'Nel giorno indicato compare un avviso nella campanella, in alto a destra, con Fatto e Domani. '
               'Si chiude con la ×; ricompare solo se c\'è qualcosa di nuovo.', '#campanella'),
             P('Fatto', 'Fatto la toglie; Domani la rimanda di un giorno.', '[data-guida="cose-da-fare-fatto"]'),
         ]),
    # ---------------------------------------------------------- sala operatoria
    # ------------------------------------------------------------- dove si fa
    dict(slug='dove-si-fa', gruppo='Dove si fa', titolo='Dove si fa una prestazione: indirizzare il paziente',
         in_breve='Si scrive la prestazione: le strutture del gruppo dove si fa, i loro recapiti e il messaggio già '
                  'pronto per il paziente, da copiare, mandare su WhatsApp o per email, o stampare.',
         endpoint='dovesifa.pagina', apri=('dovesifa.pagina', {'q': 'ecografia'}), condizione='#q-dove',
         foto='/dove-si-fa/?q=rm+ginocchio&voce=1&gruppo=2&struttura=1',
         passi=[
             P('Apri la pagina', 'Menu Dove si fa, o il tasto D. Si può anche scrivere la prestazione nella ricerca in alto '
               '(tasto /): le prestazioni compaiono insieme ai pazienti.', '[data-guida="menu-dove"]'),
             P('Scrivi la prestazione', 'Come la dice il paziente: «risonanza ginocchio», «tac torace», «eco addome», '
               '«holter». Bastano le prime lettere; valgono le sigle d\'uso (RM, TC, RX, ECG, MOC) e i sinonimi del '
               'database. Una parola scritta male si corregge da sola.', '#q-dove'),
             P('Dove si fa', 'Sotto ogni prestazione le strutture dove si fa, ciascuna con il suo colore. «qui» è questa '
               'struttura; «da confermare» vuol dire che il database non ne è sicuro: meglio chiedere alla struttura '
               'prima di mandarci il paziente.', '[data-guida="dove-sedi"]'),
             P('La scheda della struttura', 'Un clic sulla struttura apre la sua scheda: indirizzo con la mappa, telefoni, '
               'prenotazione online, orari e come si prenota. Esc la chiude.', '[data-guida="dove-recapiti"]'),
             P('Il messaggio per il paziente', 'Già scritto, con la prestazione e i recapiti; si può cambiare. Copia, '
               'WhatsApp, Email, oppure Stampa per un foglio da dare al paziente allo sportello.',
               '[data-guida="dove-azioni"]'),
             P('Segna come indirizzato', 'Il registro dei pazienti mandati alle altre strutture: si vede in «Pazienti '
               'indirizzati», nelle Statistiche e in Excel. WhatsApp, email e stampa si segnano da sole, con Annulla se '
               'non serviva.', '[data-guida="dove-segna"]'),
             P('Per un paziente', 'Scegliendo il paziente (anche dalla sua scheda: «Dove si fa una prestazione») il '
               'messaggio porta il suo nome e WhatsApp ed email partono verso i suoi recapiti.',
               '[data-guida="dove-paziente"]'),
             P('Si fa anche qui', 'Se la prestazione è anche nel listino di questo gestionale, sopra i risultati c\'è il '
               'collegamento per prenotarla subito.'),
         ]),
    dict(slug='strutture-gruppo', gruppo='Dove si fa', titolo='Il database delle prestazioni e i recapiti',
         in_breve='Il file Excel del gruppo con le prestazioni di ogni struttura: si carica una volta e di nuovo a ogni '
                  'versione; i recapiti delle strutture si scrivono nel programma.',
         endpoint='dovesifa.strutture', apri=('dovesifa.strutture', {}), foto='/dove-si-fa/strutture',
         passi=[
             P('Apri la pagina', 'Menu Configura → Strutture del gruppo.', '[data-guida="menu-configura"]'),
             P('Carica il database', 'Il file Excel del database delle prestazioni: una riga per prestazione e una colonna '
               'per struttura, con una X dove si fa. Prima si vede cosa cambia e si conferma; il programma fa una copia '
               'di sicurezza.', '[data-guida="gruppo-carica"]'),
             P('Una versione nuova', 'Quando il database viene aggiornato si carica il file nuovo allo stesso modo: si '
               'vedono le prestazioni nuove, quelle tolte e le strutture nuove. I recapiti scritti e il registro dei '
               'pazienti indirizzati restano.'),
             P('I recapiti', '«Recapiti», accanto a ogni struttura: indirizzo, telefoni, email, prenotazione online, orari '
               'e come si prenota. Finiscono nella scheda, nel messaggio e nel foglio per il paziente.',
               '[data-guida="gruppo-elenco"]'),
             P('Questa struttura', 'Una struttura del database con lo stesso nome di una di questo gestionale porta il '
               'segno «qui»; altrimenti si sceglie nei suoi recapiti.'),
             P('Spegnere una struttura', 'Togliendo la spunta «Compare nelle ricerche di Dove si fa» la struttura non '
               'viene più proposta, senza cancellare niente.'),
         ]),
    # ------------------------------------------------------------ turni del personale
    dict(slug='turni-personale', gruppo='Turni del personale', titolo='I turni del personale: il mese e la settimana',
         in_breve='Menu Turni: una riga per persona, una colonna per giorno. Clic sulla cella, oppure il codice scritto '
                  'da tastiera, come in un foglio di calcolo.',
         endpoint='personale.mese', apri=('personale.mese', {'aaaamm': 'MESE'}), foto='/personale/turni/mese/{mese}',
         passi=[
             P('Apri i turni', 'Menu Turni: il foglio del mese, con una riga per persona divisa per ruolo (medici, '
               'infermieri, OSS, tecnici, accettazione, ausiliari) e una colonna per giorno.',
               '[data-guida="menu-turni"]'),
             P('Giorno, settimana, mese', 'Il mese è il foglio dei turni con i codici. La settimana mostra anche orari e '
               'aree, e le ore di ciascuno contro quelle del contratto. Il giorno è a ore: chi c\'è e quando.',
               '[data-guida="turni-viste"]'),
             P('I codici', 'Ogni turno ha un codice e un colore: M mattina, P pomeriggio, N notte, R riposo, F ferie… Si '
               'cambiano e se ne aggiungono in Tipi di turno.', '[data-guida="turni-legenda"]'),
             P('Mettere un turno', 'Clic sulla cella della persona nel giorno: si apre la scelta con tutti i turni. Oppure, '
               'con la cella scelta, si scrive il codice: il turno si mette e si passa al giorno dopo. Invio apre la '
               'scelta, le frecce si spostano.', '[data-guida="turni-griglia"]'),
             P('Più celle insieme', 'Trascinando con il mouse, o con Maiusc e le frecce, si scelgono più celle, anche di '
               'più persone: il turno va in tutte. Canc toglie i turni delle celle scelte.'),
             P('Orario diverso, area, nota', 'Nella scelta, «Orario diverso, area, nota»: un orario scritto a mano (per '
               'esempio 8–12), l\'area (Degenza, Sala operatoria…) o una nota; e un secondo turno nello stesso giorno.'),
             P('Annullare', 'Ogni modifica si annulla con Ctrl+Z, o con «Annulla» nell\'avviso in basso, e si rifà con '
               'Ctrl+Y.'),
             P('I controlli', 'Due turni della stessa persona che si sovrappongono, anche con la notte del giorno prima, non '
               'si salvano: il programma dice perché. Meno di 11 ore di riposo fra due turni si possono tenere, ma la '
               'cella ha un triangolino arancione.'),
             P('Totali e copertura', 'In fondo alla riga le ore lavorate (con quelle del contratto), le notti, i festivi e '
               'i giorni di assenza. Sotto ogni ruolo la copertura del giorno, quanti per turno: in rosso dove manca '
               'qualcuno rispetto alle coperture minime.', '[data-guida="turni-copertura"]'),
             P('Filtri', 'Solo un ruolo (per esempio gli infermieri) o solo un\'area.', '[data-guida="turni-filtri"]'),
             P('Stampa ed Excel', 'In Strumenti: il foglio da stampare in orizzontale e il mese in Excel, con un secondo '
               'foglio di un turno per riga (per le paghe).', '[data-guida="turni-strumenti"]'),
         ]),
    dict(slug='turni-giorno', gruppo='Turni del personale', titolo='Il giorno a ore: chi c\'è e quando',
         in_breve='Turni → Giorno: una riga per persona sulle 24 ore, quanti al lavoro ora per ora, gli ambulatori dei '
                  'medici. Clic sulla riga per cambiare il turno.',
         endpoint='personale.giorno', apri=('personale.giorno', {'iso': 'OGGI'}),
         foto='/personale/turni/giorno/{martedi}',
         passi=[
             P('Il giorno a ore', 'Una riga per chi ha un turno quel giorno, sulla linea delle 24 ore; la notte cominciata '
               'il giorno prima parte da sinistra. La linea rossa è adesso.', '[data-guida="turni-scala-ore"]'),
             P('Quanti al lavoro', 'Per ogni ruolo, le barre dicono quante persone sono al lavoro ora per ora. «Manca '
               'qualcuno» se una copertura minima non è raggiunta.', '[data-guida="turni-presenze"]'),
             P('Gli ambulatori', 'Per i medici collegati all\'agenda si vedono anche i loro ambulatori del giorno, '
               'tratteggiati (sotto il turno, se c\'è anche quello): così turno e agenda si confrontano a colpo '
               'd\'occhio.'),
             P('Cambiare un turno', 'Clic sulla riga della persona (o Invio, con il tasto Tab fin lì): si apre la stessa '
               'scelta della griglia. Si può anche scrivere il codice.', '[data-guida="turni-pista"]'),
             P('Riposi e assenze', 'Valgono tutto il giorno e compaiono accanto al nome.', '[data-guida="turni-giorno-intero"]'),
             P('Un turno a chi non c\'è', '«Turno a…»: si sceglie la persona e poi il turno.', '#aggiungi-persona'),
         ]),
    dict(slug='turni-schema', gruppo='Turni del personale', titolo='Schema a rotazione e copia della settimana',
         in_breve='Una sequenza come M M P P N SN R R che si ripete da sola, persona per persona; oppure la settimana '
                  'prima copiata nelle celle vuote.',
         endpoint='personale.settimana', apri=('personale.settimana', {'iso': 'OGGI'}),
         foto='/personale/turni/settimana/{oggi}',
         passi=[
             P('Strumenti', 'Nella settimana e nel mese, Strumenti → «Schema a rotazione…»; nella settimana anche «Copia '
               'la settimana prima».', '[data-guida="turni-strumenti"]'),
             P('La sequenza', 'I codici che si ripetono giorno dopo giorno, per esempio M M P P N SN R R. Si scrivono o si '
               'compongono con i pulsanti colorati; un trattino è un giorno vuoto.'),
             P('Lo sfasamento', 'Con più persone ognuna comincia qualche giorno più avanti nella sequenza: con otto '
               'infermieri e una sequenza di otto giorni sfasata di uno, ogni giorno ci sono due mattine, due pomeriggi '
               'e una notte.'),
             P('Prima di applicare', 'Sotto si vede come verranno i primi giorni per le persone scelte. Le celle già piene '
               'restano come sono, a meno di «Sostituisci anche i turni già messi».'),
             P('Più veloce dalla griglia', 'Scelto prima un gruppo di celle nella griglia (persone e giorni), lo schema si '
               'apre già con quelle persone e quel periodo.', '[data-guida="turni-griglia"]'),
             P('Copia la settimana prima', 'Gli stessi turni della settimana precedente, nelle celle ancora vuote; poi si '
               'correggono le eccezioni.'),
         ]),
    dict(slug='turni-persone', gruppo='Turni del personale', titolo='Le persone del personale',
         in_breve='Turni → Persone: chi fa i turni, con ruolo e ore del contratto. I medici dell\'agenda si aggiungono '
                  'tutti insieme.',
         endpoint='personale.persone', apri=('personale.persone', {}), foto='/personale/persone',
         passi=[
             P('Aggiungi una persona', 'Cognome, nome e ruolo: medico, infermiere, OSS, tecnico, accettazione, ausiliario.',
               '[data-guida="persone-nuova"]'),
             P('Le ore del contratto', 'Le ore a settimana (36, oppure 37:30 o 37,5): nei turni si confrontano con quelle '
               'lavorate, settimana per settimana e nel mese.'),
             P('I medici dell\'agenda', '«Aggiungi i medici dell\'agenda» li aggiunge tutti insieme, già collegati: nella '
               'vista del giorno si vedono anche i loro ambulatori. Il pulsante c\'è finché qualche medico manca.'),
             P('Chi non lavora più', 'Nella sua scheda si toglie la spunta «In servizio»: non compare nei turni nuovi ma '
               'resta in quelli passati. Si può eliminare solo chi non ha turni.'),
             P('Modificare', 'Modifica, sulla riga della persona.', '[data-guida="persone-modifica"]'),
         ]),
    dict(slug='turni-tipi', gruppo='Turni del personale', titolo='Tipi di turno e coperture minime',
         in_breve='Turni → Tipi di turno: codici, orari e colori dei turni, e quante persone servono almeno, per ruolo '
                  'e turno.',
         endpoint='personale.tipi_turno', apri=('personale.tipi_turno', {}), foto='/personale/tipi',
         passi=[
             P('I tipi di turno', 'Codice, nome, orario e colore di ogni turno. Si comincia con mattina, pomeriggio, notte, '
               'giornata, reperibilità, smonto notte, riposo, ferie, malattia e permesso.', '[data-guida="tipi-elenco"]'),
             P('Un tipo nuovo', 'Codice (da una a quattro lettere o cifre), nome, categoria e colore; per lavoro e '
               'reperibilità anche inizio, fine e pausa. Le ore contate sono la durata meno la pausa; se la fine viene '
               'prima dell\'inizio, il turno finisce il giorno dopo.', '#modulo-tipo'),
             P('Le categorie', 'Lavoro: conta nelle ore e nella copertura. Reperibilità: ore a parte. Riposo e assenza: '
               'valgono tutto il giorno e non stanno insieme ad altri turni.'),
             P('Le coperture minime', 'Quante persone servono almeno, per ruolo e turno, nei giorni scelti (ed '
               'eventualmente in un\'area): dove manca qualcuno la copertura del giorno si colora di rosso.', '#coperture'),
             P('Cambiare un orario', 'I turni già messi tengono l\'orario di prima. Un tipo già usato non si elimina: '
               'smette solo di comparire fra quelli da mettere.'),
         ]),
    dict(slug='checklist', gruppo='Sala operatoria', titolo='Checklist pre-operatoria',
         in_breve='Esami, consenso, anestesista, preparazione, acconto: le caselle si salvano da sole.',
         endpoint='sala.giornata', apri=('sala.giornata', {'iso': 'OGGI'}), foto='/sala/{domani}',
         passi=[
             P('La pagina Sala', 'Menu Sala: gli interventi del giorno o dei prossimi sette.', '[data-guida="menu-sala"]'),
             P('Spunta', 'Clic sulla casella: si salva subito, con data e ora. Il numero dice quante sono fatte.',
               '[data-guida="sala-checklist"]'),
             P('Nella griglia', 'Ogni intervento mostra quante voci mancano (3/5); passandoci sopra, quali.'),
             P('Il giorno prima', 'La campanella avvisa degli interventi di domani ancora da completare.'),
             P('Le voci', 'Si cambiano in Configura → Impostazioni → Checklist pre-operatoria.'),
         ]),
    dict(slug='lista-operatoria', gruppo='Sala operatoria', titolo='Lista operatoria e posti letto',
         in_breve='Il foglio per la sala e il conto dei letti per chi resta la notte.',
         endpoint='sala.giornata', apri=('sala.giornata', {'iso': 'OGGI'}), foto='/sala/{domani}',
         passi=[
             P('Degenza', 'Nel modulo dell\'intervento: Day hospital, Una notte o Ricovero con le notti.'),
             P('Stampa la lista operatoria', 'Una tabella per sala con età, telefono, chirurgo, anestesista, degenza e cosa '
               'manca della checklist.', '[data-guida="sala-lista-operatoria"]'),
             P('Posti letto', 'Notte per notte, quanti letti sono occupati. Salvando un intervento che non trova letto '
               'compare un avviso.', '[data-guida="sala-posti-letto"]'),
             P('Quanti letti', 'Il numero si scrive una volta in Configura → Anagrafiche → Nome, logo e colori.'),
         ]),
    dict(slug='chirurghi', gruppo='Sala operatoria', titolo='Giorni di sala dei chirurghi',
         in_breve='In che giorni opera ciascun chirurgo: la griglia dice chi è in sala e chi è libero.',
         endpoint='sala.chirurghi', apri=('sala.chirurghi', {}), foto='/sala/chirurghi',
         passi=[
             P('Proponi dagli interventi', 'Il programma spunta i giorni in cui ciascuno ha operato almeno due volte.',
               '[data-guida="chirurghi-proponi"]'),
             P('Controlla e salva', 'Si tolgono o aggiungono spunte e si salva.', '[data-guida="chirurghi-giorni"]'),
             P('A cosa serve', 'La riga Sala operatoria in cima alla griglia dice chi è in sala e chi, operando di solito quel '
               'giorno, è ancora libero. Prenotando un chirurgo in un altro giorno compare un avviso.'),
         ]),
    # --------------------------------------------------------- cassa e fogli
    dict(slug='cassa', gruppo='Cassa e fogli', titolo='Pagamenti e chiusura di cassa',
         in_breve='Un clic sul metodo di pagamento; a fine giornata la chiusura di cassa da stampare.',
         endpoint='cassa.cassa_giorno', apri=('cassa.cassa_giorno', {'iso': 'OGGI'}), foto='/cassa/{martedi}',
         passi=[
             P('Apri la cassa', 'Menu Cassa: gli incassi del giorno e chi deve ancora pagare.'),
             P('Registra', 'Accanto a chi deve pagare, il pulsante del metodo (Contanti, POS…) registra l\'importo previsto. '
               'Altro… per un importo diverso.', '[data-guida="cassa-incassa"]', 'Contanti'),
             P('Chiusura', 'Stampa la chiusura di cassa: totali per metodo di pagamento.', '[data-guida="cassa-stampa"]'),
             P('Il mese', 'Mese mostra i totali giorno per giorno, anche in Excel.', '[data-guida="cassa-mese"]'),
         ]),
    dict(slug='tariffari', gruppo='Cassa e fogli', titolo='I tariffari dei medici',
         in_breve='Cassa → Tariffari: i prezzi di ogni medico, con pacchetti e voci aggiuntive, caricati da un Excel o '
                  'scritti a mano. Prenotando con quel medico il prezzo si propone da solo.',
         endpoint='tariffari.elenco', apri=('tariffari.elenco', {}), foto='/cassa/tariffari',
         passi=[
             P('Controllo dei medici', 'Per ogni medico: se il suo tariffario è attivo e per quante prestazioni il prezzo '
               'si propone da solo. «Nessun tariffario» o «spento»: vale il listino; un punto esclamativo vuol dire che '
               'nessuna voce è collegata a una prestazione del programma.', '[data-guida="tariffari-controllo"]'),
             P('Carica tariffario', 'Si sceglie il file Excel e si preme «Carica tariffario». Ogni foglio è un tariffario: '
               'servono una colonna Prestazione e una Prezzo; possono esserci anche Sezione, Modalità (singola, pacchetto) '
               'e Dettagli. Un PDF va prima ricopiato in Excel.', '[data-guida="tariffari-carica"]'),
             P('L\'anteprima', 'Prima di salvare si vede tutto: si correggono i nomi, si spuntano i medici a cui vale ogni '
               'tariffario (proposti quelli con il cognome nel nome) e, voce per voce, la prestazione del programma a cui '
               'corrisponde. Le voci aggiuntive, come l\'istologico, restano solo nel tariffario.'),
             P('Nella prenotazione', 'Scelti medico e prestazione, il prezzo del tariffario si scrive da solo nel campo '
               'Importo. Con una convenzione vale la sua tariffa; un importo scritto a mano non si tocca. I pacchetti non '
               'si propongono: si scrivono a mano.'),
             P('Cambiare e stampare', 'Un clic sul tariffario: si cambiano prezzi, voci, medici e note, lo si spegne o lo si '
               'elimina. «Stampa» fa il foglio da dare ai pazienti.'),
             P('Nuovo a mano', 'Senza file: un nome, «Crea», poi si scrivono le voci.', '[data-guida="tariffari-nuovo"]'),
         ]),
    dict(slug='riepilogo', gruppo='Cassa e fogli', titolo='Riepilogo del mese per medico',
         in_breve='Da Statistiche: un foglio per medico da stampare, scaricare in Excel o mandare per email.',
         endpoint='viste.statistiche', apri=('viste.statistiche', {}), foto='/statistiche',
         passi=[
             P('Dalle statistiche', 'Menu Statistiche → Riepilogo del mese per medico.', '[data-guida="statistiche-riepilogo-medici"]'),
             P('Scegli', 'Tutti i medici o uno solo; frecce per il mese prima e dopo.'),
             P('Manda', 'Stampa (un medico per pagina), Scarica in Excel, o Manda per email con il messaggio già scritto.'),
         ]),
    dict(slug='stampare-giornata', gruppo='Cassa e fogli', titolo='Stampare la giornata',
         in_breve='Dalla griglia, Stampa e scarica: il foglio del giorno, le agende dei medici, l\'Excel.',
         endpoint='giorno', apri=('giorno', {'iso': 'OGGI'}), foto='/giorno/{martedi}?struttura=1',
         passi=[
             P('Stampa e scarica', 'Nella barra della griglia: il foglio del giorno, un foglio per medico (anche per email), '
               'la lista operatoria, il planning in Excel; «Altre esportazioni» porta agli Excel di ambulatori, sala '
               'operatoria o tutto insieme, per il giorno, la settimana e il mese.', '[data-guida="giorno-stampa"]'),
             P('Le colonne', 'Quali colonne, foglio verticale o orizzontale: Configura → Impostazioni → Foglio del giorno.'),
         ]),
    # ---------------------------------------------------------- configurazione
    dict(slug='griglia', gruppo='Primi passi', titolo='Leggere la griglia del giorno',
         in_breve='Colori, fasce libere e chiuse, i segni sugli appuntamenti.',
         endpoint='giorno', apri=('giorno', {'iso': 'OGGI'}), foto='/giorno/{domani}?struttura=1',
         passi=[
             P('Un giorno alla volta', 'Le frecce cambiano giorno (anche ← → sulla tastiera), Vai a oggi torna a oggi.',
               '[data-guida="giorno-passo"]'),
             P('Fasce libere', 'Le celle bianche con "libero" sono dentro un turno: clic per prenotare. Le grigie sono chiuse.',
               '[data-guida="giorno-libera"]'),
             P('Gli appuntamenti', 'Il bordo colorato è il medico. Verde: arrivato; ✓: confermato. Clic per aprirlo.',
               '[data-guida="giorno-appuntamento"]'),
             P('Interventi', 'Negli interventi il numero è la checklist (3/5, verde quando è completa) e accanto c\'è la degenza.',
               '[data-guida="giorno-segni-sala"]'),
             P('Sala operatoria', 'La riga in alto: quanti interventi, checklist da completare, letti della notte, chi è in '
               'sala e quanti interventi fa ciascun chirurgo quel giorno.',
               '[data-guida="giorno-sala"]'),
             P('Nota del giorno', 'Un appunto per tutta la giornata: "Lippiello arriva alle 10". Si vede anche in stampa.',
               '[data-guida="giorno-nota"]'),
         ]),
    dict(slug='importare', gruppo='Configurazione', titolo='Importare dai file Excel',
         in_breve='Rubrica dei pazienti o agende vecchie: il programma riconosce le colonne e mostra un\'anteprima.',
         endpoint='importa.carica', apri=('importa.carica', {}), foto='/importa',
         passi=[
             P('Scegli il file', '.xlsx o .csv (va bene anche il .txt "Testo Unicode" di Excel). Il vecchio .xls va '
               'salvato prima come .xlsx da Excel.', '[data-guida="importa-file"]'),
             P('Anteprima', 'Carica e mostra l\'anteprima: niente viene salvato finché non si conferma. Le colonne si possono '
               'correggere.', '[data-guida="importa-carica"]'),
             P('Importa', 'Prima di importare il programma fa un backup. Le righe in conflitto finiscono fra i Da confermare.'),
         ]),
    dict(slug='backup', gruppo='Configurazione', titolo='Backup e ripristino',
         in_breve='Una copia al giorno è automatica; si può farne una subito e tornare a una copia.',
         endpoint='viste.impostazioni', apri=('viste.impostazioni', {}), foto='/impostazioni#backup',
         passi=[
             P('Automatico', 'Ogni giorno il programma fa una copia verificata e tiene le ultime 30 più una al mese.',
               '#backup'),
             P('Adesso', 'Fai un backup adesso, prima di un\'operazione importante.', '[data-guida="backup-adesso"]'),
             P('Un\'altra cartella', 'Meglio una chiavetta o una cartella di rete: si sceglie nella stessa sezione.'),
         ]),
    dict(slug='autoriparazione', gruppo='Configurazione', titolo='Il programma si ripara da solo',
         in_breve='Il programma controlla da solo database, copie di sicurezza e lavori in sottofondo, ripara quello '
                  'che può senza perdere dati e dice cosa ha fatto.',
         endpoint='autoriparazione', apri=('autoriparazione', {}), foto='/autoriparazione',
         passi=[
             P('Com\'è adesso', 'La tabella dice com\'è il database, l\'ultima copia di sicurezza, i lavori in '
               'sottofondo e lo spazio sul disco. Si apre da Impostazioni → Controllo del programma.',
               '#stato-programma'),
             P('Controlla adesso', 'Il controllo completo del database, dei lavori e dello spazio: qualche secondo. '
               'Se trova un guasto lo ripara subito.', '[data-guida="autoriparazione-controlla"]'),
             P('Cosa ha fatto da solo', 'Ogni riparazione resta scritta qui, con quando e cosa; la campanella la dice '
               'anche nei giorni dopo. Se c\'è da ricontrollare qualcosa, lo dice.', '#diario'),
             P('Se si blocca', 'Se il programma non risponde più, basta cliccare di nuovo l\'icona Agende: quello '
               'bloccato si chiude e se ne apre uno nuovo, in mezzo minuto.'),
             P('Niente si perde', 'Un database rovinato non si cancella mai da solo: resta in backup\\danneggiati, per '
               'l\'assistenza. Da Controllo del programma si vede quanto spazio occupano questi file e, con una '
               'conferma, si tolgono quelli messi da parte da più di tre mesi. Le copie di sicurezza si fanno ogni '
               'giorno e ogni due ore se ci sono modifiche.'),
         ]),
    dict(slug='altri-pc', gruppo='Configurazione', titolo='Far usare il programma dagli altri PC',
         in_breve='Dal PC della segreteria, Configura → Aree e accessi: si accende l\'accesso dalla '
                  'rete, si crea un utente per ogni persona e si sceglie, parte per parte, cosa può guardare o '
                  'modificare dagli altri PC della clinica.',
         endpoint='accessi.pagina', apri=('accessi.pagina', {}), foto='/configura/accessi',
         passi=[
             P('Apri «Aree e accessi»', 'Solo dal PC della segreteria: menu Configura → Aree e accessi. Questo PC '
               'continua ad aprire tutto senza password, come sempre.', '[data-guida="menu-configura"]'),
             P('Accendi l\'accesso', 'Spuntare «Gli altri PC della rete possono aprire il programma» e Salva. La porta '
               'è la 5080: si cambia solo se un altro programma la usa già.', '[data-guida="accessi-rete"]'),
             P('Il firewall di Windows', 'La prima volta Windows chiede se il programma può usare la rete: spuntare '
               '«Reti private», togliere «Reti pubbliche» e «Consenti accesso» (serve la password di un '
               'amministratore). Se si è premuto «Annulla» o «No», Windows blocca il programma e gli altri PC restano '
               'fuori: le regole che bloccano le toglie l\'assistenza, con i comandi del riquadro «Per l\'assistenza».',
               '[data-guida="accessi-firewall"]'),
             P('L\'indirizzo per gli altri PC', 'Qui c\'è l\'indirizzo da aprire nel browser degli altri PC, con il nome '
               'di questo PC o con i suoi numeri: meglio metterlo nei Preferiti. Sotto, l\'ultima richiesta arrivata da '
               'un altro PC: se non ne arriva nessuna, quasi sempre è il firewall.', '[data-guida="accessi-indirizzi"]'),
             P('Un utente per persona', 'Nome e una password per il primo accesso: la persona la cambia con una sua appena '
               'entra. Meglio un utente per ogni persona, così il registro dice chi ha fatto cosa.',
               '[data-guida="accessi-nuovo-utente"]'),
             P('Le parti del programma', 'Per ogni parte (Agenda, Pazienti, Cassa, Turni…): non disponibile, solo '
               'guardare (si aprono le pagine e i file; i bottoni per salvare sono spenti) o guardare e modificare. '
               'Quello che è di un\'altra parte resta suo anche dentro le pagine: per esempio gli importi solo con la '
               'Cassa, i nomi dei pazienti nelle statistiche solo con Pazienti o Agenda. Aggiornamenti, copie, '
               'impostazioni e questa pagina restano sempre solo su questo PC.', '[data-guida="accessi-aree"]'),
             P('Dagli altri PC', 'Sull\'altro PC si apre l\'indirizzo, si scrivono nome e password ed «Entra». In alto '
               'si vede con quale nome si è entrati, con «La mia password» ed «Esci». Una parte non data risponde '
               '«non è fra le parti disponibili per questo utente».'),
             P('Gli schermi della dashboard', 'Per uno schermo in sala d\'attesa: con questa spunta il Modo schermo (solo '
               'numeri, mai nomi) si apre senza password, all\'indirizzo con riepilogo-live?schermo=1. Così il '
               'portiere Caddy non serve più; se lo si tiene, va puntato alla porta della rete (lo dice «Per '
               'l\'assistenza: il portiere Caddy», nel riquadro del firewall).', '[data-guida="accessi-schermo"]'),
             P('Senza protezione', 'Nella rete della clinica tutto viaggia in chiaro (http): va bene solo nella rete '
               'interna del personale, mai in una Wi-Fi aperta ai pazienti o da fuori.',
               '[data-guida="accessi-in-chiaro"]'),
             P('Chi è entrato', 'Gli ultimi accessi e salvataggi dagli altri PC. Nel riquadro di ogni utente (si apre con '
               'un clic sul nome): «Fai uscire», la password nuova se l\'ha dimenticata, la spunta per spegnerlo; chi '
               'sbaglia troppe volte la password si sblocca da «Tentativi sbagliati». Spegnendo l\'accesso dagli altri '
               'PC escono tutti; una copia di sicurezza rimessa non riporta indietro utenti e password.',
               '[data-guida="accessi-registro"]'),
         ]),
    dict(slug='cruscotto-online', gruppo='Configurazione', titolo='I numeri del gruppo sul telefono',
         in_breve='Il cruscotto online: le visite, la crescita e gli incassi di tutte le strutture in una pagina da '
                  'aprire con il telefono. Si accende da Configura → Cruscotto online, e il collegamento si dà di '
                  'persona.',
         endpoint='cruscotto_configura.pagina', apri=('cruscotto_configura.pagina', {}),
         foto='/configura/cruscotto-online',
         passi=[
             P('Che cos\'è', 'Una pagina da aprire con il telefono o da un altro PC, con i numeri di tutte le '
               'strutture, aggiornati ogni mezz\'ora. I nomi dei pazienti e dei medici non escono mai. Di partenza è '
               'spento: finché non lo si accende, da questo PC non esce niente.'),
             P('Dove si trova', 'Menu Configura → Cruscotto online, solo da questo PC: dagli altri PC della clinica '
               'non si apre.', '[data-guida="menu-configura"]'),
             P('Dove vanno i numeri', 'Su GitHub, un sito di fuori, chiusi a chiave. Qui si scrivono '
               'l\'organizzazione e il permesso, che dà l\'assistenza, e si preme Salva.', '#org'),
             P('Accendi', 'Da acceso i numeri partono da soli, ogni mezz\'ora, quando le strutture sono aperte; '
               '«Manda adesso» li manda subito. La riga sopra i bottoni dice se è andato tutto '
               'bene.', '[data-guida="cruscotto-accendi"]'),
             P('Dai il collegamento', 'Dopo il primo invio riuscito, «Mostra il collegamento» dà l\'indirizzo e il '
               'QR da inquadrare con il telefono. Sono due: con quello della Direzione si vedono anche gli incassi, '
               'con quello del Reparto no.', '[data-guida="cruscotto-mostra"]'),
             P('Solo di persona', 'Chi ha il collegamento vede i numeri: si dà a pochi e di persona, mai per email o '
               'WhatsApp. Se finisce a chi non deve averlo si preme «Cambia la chiave»: quello di prima non apre più '
               'i dati nuovi, e agli altri si dà quello nuovo.', '[data-guida="cruscotto-cambia"]'),
             P('Sul telefono', 'Si sceglie il periodo e la struttura; premendo uno dei numeri in alto si vede la sua '
               'linea, mese per mese. Verde è meglio, rosso è peggio, grigio cambia poco. «—» vuol dire che manca un '
               'periodo giusto con cui confrontare.'),
             P('Per smettere', '«Spegni» ferma gli invii, ma gli ultimi numeri restano su internet. Per toglierli '
               'c\'è «Togli i dati da internet».', '[data-guida="cruscotto-togli"]'),
             P('Se una struttura è «ferma»', '«In ritardo»: si aspetta, il programma riprova da solo. «Ferma»: si '
               'guarda che questo PC sia acceso con il programma aperto; il perché si legge in cima a questa pagina '
               'o qui, in «Ultimi invii». Sistemato quello, si preme «Manda adesso».',
               '[data-guida="cruscotto-invii"]'),
         ]),
    dict(slug='aggiornare', gruppo='Configurazione', titolo='Aggiornare a una versione nuova',
         in_breve='Quando esce una versione nuova il programma lo dice: «Aggiorna adesso», e in un minuto si riapre '
                  'aggiornato. I dati restano.',
         endpoint='aggiornamenti.pagina', apri=('aggiornamenti.pagina', {}), foto='/aggiornamenti',
         passi=[
             P('L\'avviso', 'Quando c\'è una versione nuova e il programma l\'ha già scaricata, compare un avviso in '
               'mezzo alla pagina: «Clicca qui per installare» la installa subito, «Più tardi» lo fa tornare dopo qualche '
               'ora. La pagina degli aggiornamenti è anche in Configura → Aggiornamenti.'),
             P('Il controllo automatico', 'In cima alla pagina: acceso vuol dire che il programma cerca da solo le versioni '
               'nuove, poco dopo l\'avvio e poi ogni sei ore. Spento: si riaccende con «Rimetti l\'indirizzo predefinito».',
               '[data-guida="aggiornamento-automatico"]'),
             P('Cosa arriva', 'La pagina dice quale versione è installata, quale è pronta e cosa porta di nuovo.',
               '[data-guida="aggiornamento-stato"]'),
             P('Aggiorna adesso', 'Il programma fa prima una copia di sicurezza dei dati, poi si chiude, si aggiorna e si '
               'riapre da solo: circa un minuto. Meglio farlo quando non si sta prenotando.', '[data-guida="aggiorna-adesso"]'),
             P('Le novità', 'Finito l\'aggiornamento si apre la pagina delle novità, con i loro video. Si ritrova in '
               'Aiuto → Novità.'),
             P('I dati restano', 'Non serve disinstallare niente: appuntamenti, pazienti, documenti e impostazioni stanno '
               'in una cartella a parte (%LOCALAPPDATA%\\GestionaleAgende), che né l\'aggiornamento né la '
               'disinstallazione toccano.'),
             P('Da dove arriva', 'L\'indirizzo è già scritto: quello predefinito, le versioni del Gestionale Agende su '
               'GitHub. Non serve toccarlo. Vuoto, gli aggiornamenti automatici si spengono; «Rimetti l\'indirizzo '
               'predefinito» li riaccende.', '[data-guida="aggiornamenti-indirizzo"]'),
             P('A mano', 'Senza internet si aggiorna come prima: doppio clic sul Setup nuovo (GestionaleAgende-setup.exe), '
               'Avanti, Fine. Il Setup dice quale versione c\'è e quale arriva.'),
         ]),
    dict(slug='aspetto', gruppo='Configurazione', titolo='Logo, colori e tema scuro',
         in_breve='Il nome e il logo della struttura, il colore del programma, il tema chiaro o scuro.',
         endpoint='viste.impostazioni', apri=('viste.impostazioni', {}), foto='/impostazioni',
         passi=[
             P('Tema', 'Chiaro, scuro o come Windows: vale per questo PC. Le stampe restano chiare.', '#aspetto-tema'),
             P('Logo e colori', 'Configura → Anagrafiche → Nome, logo e colori: caricando un logo si propone il suo colore.'),
             P('Foglio del giorno', 'Colonne, orientamento, se stampare anche disdetti e non presentati, la casella da spuntare a penna. Su ogni foglio si ripetono testata e piede; ogni stanza dice quanti appuntamenti ha e chi è di turno.', '#stampa'),
         ]),
]

ARTICOLI += [
    # ------------------------------------------------------------ ambulatori
    dict(slug='ambulatori', gruppo='Ambulatori', titolo='Chi sta in quale stanza: la pianificazione della settimana',
         in_breve='Menu Ambulatori: ogni stanza, mattina e pomeriggio, con il medico che la occupa, calcolato dai '
                  'turni. Le stanze libere sono «DISPONIBILE»; dal «+» si mette un medico. In fondo la sala operatoria, '
                  'con i chirurghi e gli interventi. La matrice si scarica in Excel per la direzione sanitaria.',
         endpoint='ambulatori.settimana', apri=('ambulatori.settimana', {'iso': 'LUNEDI_PROSSIMO'}),
         foto='/ambulatori/settimana/{lunedi_prossimo}?struttura=1',
         passi=[
             P('Apri la pianificazione', 'Menu Ambulatori → Pianificazione della settimana: una riga per stanza, una '
               'colonna per ogni mattina e pomeriggio dei giorni di apertura.', '[data-guida="menu-ambulatori"]'),
             P('Chi c\'è', 'In ogni cella il medico con l\'orario, calcolato dai turni scritti in Anagrafiche. Una cella '
               'senza nessuno è DISPONIBILE, in verde; se avanza almeno un\'ora, la cella dice «libero» e da che ora. Un '
               'medico assente lascia la stanza libera solo in quella settimana.', '[data-guida="matrice-spiegazione"]'),
             P('Mettere un medico', 'Il «+» in alto a destra della cella: si sceglie il medico, le ore (proposte quelle '
               'libere) e se vale ogni settimana da questa in poi o quel giorno solo. Le regole sono quelle dei turni: '
               'una stanza ospita un medico alla volta.', '[data-guida="matrice-metti"]'),
             P('Cambiare o togliere', 'Clic sul nome apre il turno, con tutte le sue impostazioni (fasce, fino al…). '
               'La «×» accanto al nome toglie il medico da quella settimana in poi: le settimane già fatte restano '
               'com\'erano, anche nelle statistiche.', '[data-guida="matrice-turno"]'),
             P('La sala operatoria', 'In fondo alla tabella la sala operatoria: per ogni sala, mattina e pomeriggio, i '
               'chirurghi in turno e, sotto ciascuno, quanti interventi fa (clic per aprirli nella pagina Sala); chi '
               'opera senza un turno è segnato, con i suoi. Qui si guarda soltanto: la sala si programma dalla pagina Sala e non conta nelle stanze '
               'DISPONIBILI.', '[data-guida="matrice-sala"]'),
             P('La matrice in Excel', 'Stampa e scarica → La matrice in Excel: il foglio «Matrice turni ambulatori e '
               'disponibilità integrative» già compilato, con intestazione, legenda e firme, per la direzione '
               'sanitaria. «Settimana tipo» è la stessa senza assenze e chiusure. Nello stesso menu la sala '
               'operatoria della settimana e ambulatori e sala insieme, in fogli separati.', '[data-guida="matrice-scarica"]'),
         ]),
    dict(slug='programmazione', gruppo='Ambulatori', titolo='La programmazione ambulatori del mese',
         in_breve='Menu Ambulatori → Programmazione del mese: per ogni specialità e medico, il giorno, le date del '
                  'mese in cui viene davvero, l\'orario e la stanza; in fondo la sala operatoria con gli interventi. '
                  'Si scarica in Excel, con il calendario.',
         endpoint='ambulatori.mese', apri=('ambulatori.mese', {'aaaamm': 'MESE'}),
         foto='/ambulatori/mese/{mese}?struttura=1',
         passi=[
             P('Apri la programmazione', 'Menu Ambulatori → Programmazione del mese; le frecce cambiano mese.',
               '[data-guida="menu-ambulatori"]'),
             P('Una riga per turno', 'Raggruppate per specialità del medico (si scrive nella sua scheda): il giorno '
               'della settimana, le date del mese in cui viene davvero, l\'orario e la stanza. Le note dicono i giorni '
               'saltati e perché (assente, chiusura, festivo), da quando vale un turno nuovo e fino a quando uno che '
               'finisce.', '[data-guida="programmazione-spiegazione"]'),
             P('Niente da ricopiare', 'Le date nascono dai turni, dalle assenze e dalle chiusure già nel programma: il '
               'foglio non può dire una cosa diversa dall\'agenda. Clic sul medico apre il suo turno.',
               '#programmazione-ambulatori'),
             P('La sala operatoria', 'Dopo le specialità, la sala operatoria: i turni dei chirurghi con le date e gli '
               'interventi di ciascuno, e una riga per chi ha operato fuori dai suoi turni. Sotto la tabella, quanti '
               'interventi nel mese e quanti fuori dai turni.', '[data-guida="programmazione-sala"]'),
             P('Giorno per giorno', 'In fondo, il calendario del mese: per ogni giorno chi c\'è in quale stanza, poi la '
               'sala con il numero di interventi.',
               '[data-guida="programmazione-calendario"]'),
             P('In Excel', 'Scarica in Excel: il foglio della programmazione pronto da stampare o mandare, più il '
               'calendario del mese in un secondo foglio.', '[data-guida="programmazione-excel"]'),
             P('Altre esportazioni', 'La sala operatoria del mese (giorno per giorno, i turni dei chirurghi e gli '
               'interventi) o ambulatori e sala in un file solo, in fogli separati; e la pagina con tutte le '
               'esportazioni.', '[data-guida="programmazione-altre"]'),
         ]),
    dict(slug='riepilogo-live', gruppo='Ambulatori', titolo='Il riepilogo live: la giornata adesso, stanza per stanza',
         in_breve='Menu Ambulatori → Riepilogo live: una frase dice com\'è la giornata, gli appuntamenti di oggi sono '
                  'divisi in fatti, in corso, da segnare e da fare, e ogni stanza ha la sua linea del tempo con il turno '
                  'del medico, le visite e l\'ora di adesso. Si rinnova da solo ogni minuto.',
         endpoint='live.pagina', apri=('live.pagina', {}), foto='/riepilogo-live?struttura=1',
         passi=[
             P('La giornata in una frase', 'In cima, in parole semplici: quante visite sono in corso, quante stanze hanno '
               'un medico, chi ha l\'orario passato senza l\'arrivo segnato e il prossimo appuntamento. Sotto, la barra '
               'e i quattro numeri, che sommano agli appuntamenti di oggi: fatti, in corso, da segnare (si segnano in '
               'Oggi) e da fare.', '[data-guida="live-numeri"]'),
             P('Le stanze adesso', 'Una riga per stanza. A sinistra cosa succede adesso: visita in corso fino a quando, '
               'libera fino al prossimo paziente o alla fine del turno, oppure nessun medico e chi arriva. A destra la '
               'giornata: la fascia azzurra è il turno del medico, i rettangoli sono le visite (verde fatta, blu in corso, '
               'arancione da segnare, bianco da fare), la linea rossa è l\'ora di adesso.', '[data-guida="live-stanze"]'),
             P('Ora per ora', 'Una colonna per ogni ora di apertura, con il numero sopra: in scuro quanti sono già '
               'arrivati. L\'ora di adesso è bordata di rosso.', '[data-guida="live-ore"]'),
             P('Mezze giornate libere', 'Una riga per giorno e una colonna per stanza: M e P in verde sono la mattina e il '
               'pomeriggio senza nessun medico, nei prossimi sette giorni. Si riempiono dalla pianificazione degli '
               'ambulatori.', '[data-guida="live-libere"]'),
             P('Modo schermo', 'Caratteri grandi e niente menu, per il secondo monitor o lo schermo della direzione: '
               'si lascia aperta e si rinnova da sola. Su questa pagina la campanella degli avvisi non c\'è.',
               '[data-guida="live-schermo"]'),
             P('Riepilogo del periodo', '«Riepilogo del periodo» apre i numeri di un giorno, una settimana o un mese, '
               'degli ambulatori o della sala operatoria, senza uscire dalla dashboard (anche nel modo schermo): si '
               'sceglie il periodo e si torna con «Torna al riepilogo live». Sono gli stessi numeri di Ambulatori → '
               'Riepilogo del periodo; come il riepilogo live, non mostra dati dei pazienti.',
               '[data-guida="live-statistiche"]'),
         ]),
    dict(slug='riepilogo-periodo', gruppo='Ambulatori', titolo='Il riepilogo del periodo: com\'è andata, stanza per stanza',
         in_breve='Menu Ambulatori → Riepilogo del periodo: per un giorno, una settimana o un mese, le ore di turno '
                  'delle stanze e quanto sono state occupate, le visite fatte, i non presentati, i disdetti, quelli '
                  'ancora da segnare e le mezze giornate senza nessun medico, per stanza, per medico e giorno per '
                  'giorno; con la scheda Sala operatoria lo stesso per le sale, i chirurghi e gli interventi. Si scarica '
                  'in Excel e si stampa.',
         endpoint='ambulatori.riepilogo', apri=('ambulatori.riepilogo', {}),
         foto='/ambulatori/riepilogo?struttura=1&periodo=settimana',
         passi=[
             P('Ambulatori o sala operatoria', 'In alto si sceglie la parte: Ambulatori (le stanze, i medici, gli '
               'appuntamenti) o Sala operatoria (le sale, i chirurghi, gli interventi, con le mezze giornate in cui la '
               'sala è rimasta libera). Le regole dei conti sono le stesse.', '[data-guida="periodo-parti"]'),
             P('Il periodo', 'Oggi, ieri, questa settimana, la settimana scorsa, questo mese o il mese scorso; oppure '
               'due date a scelta (fino a tre mesi) e «Mostra». Le frecce in alto vanno al periodo prima e dopo.',
               '[data-guida="periodo-scelta"]'),
             P('Com\'è andata', 'In cima una frase riassume il periodo; sotto, gli appuntamenti divisi in fatti, non '
               'presentati, disdetti, da segnare e da fare, che sommano al totale, e le ore di turno con quanto sono '
               'state occupate.', '[data-guida="periodo-numeri"]'),
             P('Le stanze', 'Per ogni stanza i medici, le ore di turno, le ore occupate (anche dai non presentati, che '
               'tenevano il posto) e l\'occupazione in percento, i conti degli appuntamenti e le mezze giornate senza '
               'nessun medico. Le visite prenotate fuori dai turni sono segnate a parte.', '[data-guida="periodo-stanze"]'),
             P('I medici', 'Per ogni medico i giorni e le ore di turno, l\'occupazione e i suoi appuntamenti, con la '
               'percentuale dei non presentati.', '[data-guida="periodo-medici"]'),
             P('Excel e stampa', 'L\'Excel ha un foglio per il riepilogo, le stanze, i medici e i giorni; «Stampa» '
               'stampa la pagina com\'è.', '[data-guida="periodo-excel"]'),
         ]),
    dict(slug='esportazioni', gruppo='Ambulatori', titolo='Le esportazioni in Excel: ambulatori, sala operatoria o tutto insieme',
         in_breve='Menu Ambulatori → Esportazioni in Excel: il giorno, la settimana o il mese della data scelta, '
                  'solo gli ambulatori, solo la sala operatoria oppure tutto insieme in un file, con ambulatori e '
                  'sala in fogli separati. Nove pulsanti, un clic per ciascun file.',
         endpoint='esportazioni.pagina', apri=('esportazioni.pagina', {}),
         foto='/esportazioni?struttura=1',
         passi=[
             P('Apri le esportazioni', 'Menu Ambulatori → Esportazioni in Excel. Ci si arriva anche da «Altre '
               'esportazioni» nel giorno e nella programmazione del mese, e da «Stampa e scarica» nella '
               'pianificazione della settimana.',
               '[data-guida="menu-ambulatori"]'),
             P('La data', 'Si sceglie un giorno e «Mostra»: la tabella propone quel giorno, la sua settimana (da lunedì '
               'a domenica) e il suo mese.', '[data-guida="esportazioni-data"]'),
             P('Nove file', 'Una riga per il giorno, la settimana e il mese; una colonna per gli ambulatori, la sala '
               'operatoria e tutto insieme. Sotto ogni pulsante c\'è scritto cosa contiene il file: il planning del '
               'giorno, la matrice per la direzione sanitaria, la programmazione del mese, la sala giorno per giorno '
               'con i chirurghi e gli interventi.', '[data-guida="esportazioni-tabella"]'),
             P('Ambulatori e sala separati', 'Nell\'esportazione di tutto insieme ambulatori e sala stanno in fogli '
               'diversi, ciascuno con il suo nome. I conti degli ambulatori (le mezze giornate libere) non '
               'contano la sala.', '[data-guida="esportazioni-spiegazione"]'),
             P('Per medico', 'In ogni file c\'è anche il foglio «Per medico»: quanti appuntamenti negli ambulatori e '
               'quanti interventi in sala operatoria ha ogni medico, giorno per giorno, separati, con i totali. Un '
               'intervento conta per il chirurgo scritto nell\'intervento; i disdetti e i non presentati no.',
               '[data-guida="esportazioni-per-medico"]'),
             P('La pianificazione delle sale', 'Sotto, «Pianificazione delle sale operatorie»: il foglio della '
               'pianificazione delle sale operatorie del giorno, della settimana (dal lunedì alla domenica) o del mese '
               'della data scelta, compilato dal programma con gli interventi (ogni giorno dalle 08:00 alle 19:00, i '
               'chirurghi e il tipo di intervento in ogni sala, senza pazienti), in Excel o in PDF da stampare (il giorno '
               'in A4, in A3 con più di quattro sale; la settimana e il mese in A3), più il modello vuoto del mese da '
               'compilare a mano. C\'è anche in '
               '«Stampa e scarica» della pagina Sala.', '[data-guida="esportazioni-pianificazione-sale"]'),
         ]),
    # ------------------------------------------------------- email e WhatsApp
    dict(slug='email-casella', gruppo='Email e WhatsApp', titolo='Collegare l\'email della clinica',
         in_breve='Le email ai pazienti partono da una casella della clinica: quella del sito (bastano indirizzo e '
                  'password), Aruba, Gmail o un altro server.',
         endpoint='invii.pagina', apri=('invii.pagina', {}), foto='/invii#email',
         passi=[
             P('Apri la pagina', 'Menu Configura → Email e WhatsApp.', '[data-guida="menu-configura"]'),
             P('Il tipo di casella', 'Va bene qualsiasi casella. Quella del sito della clinica (per esempio segreteria@ e '
               'il dominio del sito) è la più semplice: bastano indirizzo e password, niente verifica in due passaggi. '
               'Poi Aruba, Gmail (vuole la password per le app) o un altro server.', '[data-guida="email-tipo"]'),
             P('Come si collega', 'Le istruzioni cambiano con il tipo scelto: dove si crea la casella, quale password '
               'serve, cosa fare se il fornitore indica un altro server.', '[data-guida="email-istruzioni"]'),
             P('Indirizzo e password', 'L\'indirizzo è già proposto (quello della struttura): si scrive la password della '
               'casella (con Gmail la password per le app) e si salva. Resta in questo PC, cifrata con la protezione di '
               'Windows.', '[data-guida="email-account"]'),
             P('Server e accesso', 'Server, porta e sicurezza si compilano da soli con il tipo di casella; si cambiano solo '
               'se il fornitore ne indica altri. Il nome utente serve solo se è diverso dall\'indirizzo.',
               '[data-guida="email-server"]'),
             P('Prova', 'Manda la prova al proprio indirizzo: se arriva, le email ai pazienti partono. Se non parte, il '
               'messaggio dice cosa correggere (password, porta e sicurezza, nome del server).',
               '[data-guida="email-prova"]'),
         ]),
    dict(slug='email-automatiche', gruppo='Email e WhatsApp', titolo='Email automatiche alla prenotazione',
         in_breve='La preparazione agli esami endoscopici parte da sola, con le informative allegate, appena si prenota.',
         endpoint='invii.pagina', apri=('invii.pagina', {}), foto='/invii#regole',
         passi=[
             P('Le email', 'Raggruppate per medico, con oggetto, testo e PDF allegati; in fondo quelle per tutti i medici. '
               'Per il Dr. Galasso c\'è quella già pronta: un clic e parte per EGDS e colonscopia.', '#regole'),
             P('Nuova email', 'Si sceglie il medico (o tutti i medici) e Crea: prestazioni, testo (con giorno e ora '
               'dell\'appuntamento, se servono) e i PDF. Prova la manda al proprio indirizzo prima di attivarla.',
               '[data-guida="nuova-regola"]'),
             P('Alla prenotazione', 'Salvando l\'appuntamento compare "Email … in partenza per …". Se il paziente non ha '
               'l\'email lo dice subito: la si aggiunge e la si manda dalla pagina dell\'appuntamento.'),
             P('A comando', 'Nella pagina dell\'appuntamento, riquadro Email e WhatsApp al paziente: Manda l\'email (anche di '
               'nuovo) e Manda il promemoria adesso.'),
             P('Il registro', 'Registro, in alto, porta in fondo alla pagina: cosa è partito, cosa è in coda, cosa non è '
               'partito e perché. Senza rete si riprova da solo; per un errore da correggere, Riprova.',
               '[data-guida="invii-registro"]'),
         ]),
    dict(slug='email-per-medico', gruppo='Email e WhatsApp', titolo='Un\'email diversa per ogni medico',
         in_breve='Ogni medico può avere le sue informative: per le sue prestazioni parte la sua email, non quella '
                  'per tutti.',
         endpoint='invii.pagina', apri=('invii.pagina', {}), foto='/invii#regole',
         passi=[
             P('Una per medico', 'Ogni medico ha il suo gruppo, con le sue email e i suoi PDF. "Nuova email per…" sotto il '
               'gruppo ne aggiunge un\'altra per lui.', '[data-guida="regole-medico"]'),
             P('Chi parte', 'Per la stessa prestazione parte l\'email del medico al posto di quella per tutti i medici: '
               'sotto ogni email è scritto dove ne sostituisce un\'altra. Un\'email del medico senza prestazioni spuntate '
               'si aggiunge alle altre.', '[data-guida="regole-al-posto-di"]'),
             P('Per un medico nuovo', 'Si sceglie il medico e Crea: il medico è già scelto, restano prestazioni, testo e PDF.',
               '[data-guida="nuova-regola"]'),
             P('Partire da una già fatta', 'Aperta un\'email, in fondo "Duplica per un altro medico": una copia spenta con '
               'testo e PDF. Si mettono le informative del medico, si spunta Attiva e si salva.'),
             P('Due email allo stesso paziente', 'Se due email partono per lo stesso appuntamento il programma lo dice, '
               'salvando e nella pagina dell\'email: a volte è voluto, altrimenti se ne spegne una.'),
         ]),
    dict(slug='promemoria', gruppo='Email e WhatsApp', titolo='Promemoria del giorno prima',
         in_breve='Ogni giorno all\'ora scelta il promemoria parte su WhatsApp o per email a chi ha appuntamento domani.',
         endpoint='invii.pagina', apri=('invii.pagina', {}), foto='/invii#promemoria',
         passi=[
             P('Accendi', 'Spunta "Manda i promemoria da solo", scegli l\'ora e i canali, salva. Il venerdì (con il sabato '
               'chiuso) partono anche quelli di lunedì.', '[data-guida="promemoria"]'),
             P('WhatsApp', 'Per i WhatsApp automatici serve la piattaforma WhatsApp Business di Meta: numero dedicato, modello '
               'approvato, token. Finché manca, i promemoria vanno per email a chi ce l\'ha.', '[data-guida="whatsapp-requisiti"]'),
             P('Nelle conferme', 'La pagina Conferme dice per ogni paziente cosa è partito; chi non ha né cellulare né email '
               'resta da chiamare come prima.'),
         ]),
    dict(slug='whatsapp-numero', gruppo='Email e WhatsApp', titolo='Attivare i WhatsApp automatici',
         in_breve='Token e ID del numero da Meta, poi «Registra il numero» con un PIN di 6 cifre e una prova al proprio '
                  'cellulare.',
         endpoint='invii.pagina', apri=('invii.pagina', {}), foto='/invii#whatsapp',
         passi=[
             P('Cosa serve', 'I passi da fare in Meta, in ordine: account Meta Business, app con il caso d\'uso WhatsApp, '
               'numero dedicato verificato, modello di messaggio approvato, token permanente.',
               '[data-guida="whatsapp-requisiti"]'),
             P('Token e ID del numero', 'Si incollano qui e si preme «Salva WhatsApp». L\'ID lo mostra Meta in WhatsApp → '
               'Configurazione API; il token si crea con un utente di sistema, scadenza «mai».', '#wa_numero_id'),
             P('Registra il numero', 'Una volta sola: un PIN di 6 cifre e «Registra il numero». Se il numero ha già la '
               'verifica in due passaggi il PIN è quello; altrimenti questo diventa il suo PIN. Conservarlo.',
               '[data-guida="whatsapp-registra"]'),
             P('La prova', 'Una prova al proprio cellulare: se arriva, i promemoria del giorno prima possono partire.',
               '[data-guida="whatsapp-prova"]'),
             P('Se qualcosa non va', 'Il messaggio dice cosa fare in parole semplici: token scaduto, PIN sbagliato, numero '
               'non registrato, modello non approvato. Nel Registro, in fondo alla pagina, l\'esito di ogni messaggio.'),
         ]),
]

PER_SLUG = {a['slug']: a for a in ARTICOLI}
# guide che hanno cambiato nome: il vecchio indirizzo porta a quella nuova
# (1.9.1: «email-gmail» e' diventata «email-casella», l'email va con ogni casella)
NOMI_VECCHI = {'email-gmail': 'email-casella'}
GRUPPI = ['Primi passi', 'Tutti i giorni', 'Ambulatori', 'Dove si fa', 'Turni del personale', 'Sala operatoria',
          'Cassa e fogli', 'Email e WhatsApp', 'Configurazione']


def collega(app):
    app.register_blueprint(bp)

    @app.context_processor
    def funzioni_guida():
        return {'guide_della_pagina': guide_della_pagina, 'video_guida': video}


def giorno_con_fasce(entro=21):
    """(data, id della struttura) del primo giorno, da oggi e per tre settimane, in cui
    un turno ha fasce sue: "Mostrami sullo schermo" della guida sulle fasce apre quel
    giorno, dove ci sono i punti da illuminare. (oggi, None) se non ce n'e'."""
    oggi = date.today()
    try:
        from sqlalchemy import select
        import servizi
        import viste
        from modelli import Struttura
        s = viste.ses()
        strutture = s.scalars(select(Struttura).where(Struttura.attiva == True).order_by(Struttura.id)).all()
        regole = servizi.Regole(s, oggi, oggi + timedelta(days=entro))
        for n in range(entro + 1):
            g = oggi + timedelta(days=n)
            for st in strutture:
                if any(t.passo_proprio for t in regole.turni_effettivi(g, st)):
                    return g, st.id
    except Exception:              # la pagina della guida si apre comunque, su oggi
        logging.exception('guida: ricerca del giorno con le fasce dei turni')
    return oggi, None


def indirizzo_apri(a, guida=True):
    endpoint, argomenti = a['apri']
    oggi = date.today()
    valori = {'OGGI': oggi.isoformat(), 'MESE': oggi.strftime('%Y-%m'),
              # la settimana prossima: tutta nel futuro, cosi' la pianificazione ha sempre il «+»
              'LUNEDI_PROSSIMO': (oggi + timedelta(days=7 - oggi.weekday())).isoformat()}
    if 'FASCE' in argomenti.values():
        g, sid = giorno_con_fasce()
        valori['FASCE'] = g.isoformat()
        if sid:
            argomenti = dict(argomenti, struttura=sid)
    argomenti = {k: valori.get(v, v) if isinstance(v, str) else v for k, v in argomenti.items()}
    if guida and a['endpoint'] == endpoint:
        argomenti['guida'] = a['slug']
    return url_for(endpoint, **argomenti)


def con_guida(percorso, slug):
    """L'indirizzo di una pagina con la guida sullo schermo accesa (?guida=...),
    prima dell'eventuale #ancora: '/invii#regole' -> '/invii?guida=x#regole'."""
    pagina, _, ancora = percorso.partition('#')
    pagina += ('&' if '?' in pagina else '?') + 'guida=' + slug
    return pagina + ('#' + ancora if ancora else '')


def guide_della_pagina():
    """Per il menu Aiuto: le guide sullo schermo della pagina aperta, in JSON."""
    ep = request.endpoint or ''
    trovate = [{'slug': a['slug'], 'titolo': a['titolo'], 'condizione': a.get('condizione', '')}
               for a in ARTICOLI if a['endpoint'] == ep and any('sel' in p for p in a['passi'])]
    return json.dumps(trovate, ensure_ascii=False)


def immagine(slug):
    """L'indirizzo dell'immagine dell'articolo; None se non e' stata prodotta."""
    from modelli import cartella_risorse
    if not os.path.exists(os.path.join(cartella_risorse(), 'static', 'guida', '%s.png' % slug)):
        return None
    return url_for('static', filename='guida/%s.png' % slug)


_durate = {}


def durate_video():
    """Secondi di ogni videoguida, scritti da genera_video_guida.py in
    static/video/durate.json; letti una volta sola."""
    if 'tutte' not in _durate:
        from modelli import cartella_risorse
        try:
            with open(os.path.join(cartella_risorse(), 'static', 'video', 'durate.json'), encoding='utf-8') as f:
                letti = json.load(f)
            _durate['tutte'] = {k: v for k, v in letti.items() if isinstance(v, (int, float))} if isinstance(letti, dict) else {}
        except (OSError, ValueError):
            _durate['tutte'] = {}
    return _durate['tutte']


def video(slug):
    """La videoguida dell'articolo: {'url': …, 'durata': '1:25'} oppure None
    se non e' stata prodotta."""
    from modelli import cartella_risorse
    if not slug or not re.fullmatch(r'[a-z0-9-]{1,40}', slug) or \
            not os.path.exists(os.path.join(cartella_risorse(), 'static', 'video', '%s.webm' % slug)):
        return None
    secondi = durate_video().get(slug)
    return {'url': url_for('static', filename='video/%s.webm' % slug),
            'durata': '%d:%02d' % divmod(int(round(secondi)), 60) if secondi else ''}


@bp.route('')
def indice():
    q = ' '.join((request.args.get('q') or '').lower().split())[:60]
    scelti = [a for a in ARTICOLI if not q or q in (a['titolo'] + ' ' + a['in_breve'] + ' ' +
                                                   ' '.join(p['titolo'] + ' ' + p['testo'] for p in a['passi'])).lower()]
    gruppi = [(g, [a for a in scelti if a['gruppo'] == g]) for g in GRUPPI]
    return render_template('aiuto.html', gruppi=[x for x in gruppi if x[1]], q=q, n=len(scelti),
                           indirizzo_apri=indirizzo_apri, sezione='aiuto')


@bp.route('/stampa')
def stampa():
    return render_template('aiuto_stampa.html', gruppi=[(g, [a for a in ARTICOLI if a['gruppo'] == g]) for g in GRUPPI],
                           immagine=immagine, oggi=date.today())


@bp.route('/<slug>')
def articolo(slug):
    if slug in NOMI_VECCHI:
        return redirect(url_for('guida.articolo', slug=NOMI_VECCHI[slug]))
    a = PER_SLUG.get(slug)
    if a is None:
        abort(404)
    stesso = [x for x in ARTICOLI if x['gruppo'] == a['gruppo'] and x['slug'] != slug]
    return render_template('aiuto_articolo.html', a=a, immagine=immagine, altri=stesso,
                           indirizzo_apri=indirizzo_apri, con_giro=any('sel' in p for p in a['passi']),
                           sezione='aiuto')


@bp.route('/<slug>/passi.json')
def passi_json(slug):
    """I passi per la guida sullo schermo."""
    if slug in NOMI_VECCHI:
        return redirect(url_for('guida.passi_json', slug=NOMI_VECCHI[slug]))
    a = PER_SLUG.get(slug)
    if a is None:
        abort(404)
    # l'ultimo passo porta alla guida con le immagini (guida.js), che è dell'area «Guida e aiuto»: dagli altri PC solo a
    # chi ce l'ha, altrimenti il collegamento non c'è (revisione dell'unione: portava al 403). I passi sono di tutti.
    articolo = url_for('guida.articolo', slug=slug) if accessi.si_apre('guida.articolo') else ''
    testo = json.dumps({'slug': a['slug'], 'titolo': a['titolo'], 'passi': a['passi'], 'articolo': articolo},
                       ensure_ascii=False)
    testo = testo.replace('<', '\\u003c').replace('>', '\\u003e').replace('&', '\\u0026')
    r = Response(testo, mimetype='application/json')
    r.headers['Cache-Control'] = 'no-store'
    return r
