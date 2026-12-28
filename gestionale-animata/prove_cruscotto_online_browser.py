# -*- coding: utf-8 -*-
"""Prove nel browser del cruscotto online, la vista «Oggi» e quelle dei quattro periodi, su un gestionale gia' avviato
con i dati di prova (strumenti/demo.py):
    python prove_cruscotto_online_browser.py http://127.0.0.1:5811
Su Linux il programma di prova si avvia con TZ=Europe/Rome; su Windows senza TZ: l'orologio del PC e' gia' in ora
italiana, e Windows non capisce Europe/Rome scritto in TZ.
- la cornice: il menu con i cinque periodi e le strutture, «del gruppo · Direzione»; la pagina legge solo oggi.json e lo
  storico del suo pubblico (Direzione, o Reparto con ?pubblico=reparto); il pubblico e' chiuso: la Direzione solo con
  l'indirizzo nudo o con proprio «?pubblico=direzione», ogni altro indirizzo, anche scritto male («Reparto», «reparto »,
  ?pubblico=tutti, ?publico=reparto, #pubblico=reparto, il parametro due volte…), il Reparto, che chiede solo
  storico-reparto.json e in nessuna vista ha «incass» o «€»;
- oggi_come_i_dati: in Oggi il titolo, l'ora dei dati, la frase, la striscia, le righe delle due tabelle e quanto e'
  piena la barra dei fatti sono quelli che la prova calcola dai due pacchetti (come li ha letti la pagina), per tutte e
  per ogni struttura; con un pacchetto inventato le somme, «da confermare» di tutte solo con lo stesso giorno, le
  strutture del menu, «Aggiorna»;
- oggi_contro_la_settimana_prima: il confronto con lo stesso giorno di 7 giorni prima, con lo storico, senza, con una
  struttura che nello storico non c'e' e con lo storico che arriva dopo; oggi_chi_c_e: una struttura che in uno solo dei
  due giorni non ha appuntamenti: tutte insieme non si confrontano e una riga dice di chi; oggi chiuso: «—», mai −100%;
- i nomi: una struttura senza un nome valido si chiama «struttura n. 2», con le stesse parole nel menu, nella tabella e
  nel motivo; un nome valido uguale a quello di ripiego di un'altra da' «dati non validi»; un nome che comincia con un
  carattere di direzione (U+202E) sta sempre dentro <bdi>; «1 appuntamento» al singolare;
- nome_con_html: un nome con dentro HTML si legge come testo: nessuna immagine, nessun dialogo, e in nessun attributo;
- pacchetto_cattivo e struttura_non_valida: una struttura con gli stati che non sommano ha la nota rossa, la riga «dati
  non validi», ed e' fuori dalle somme (rotta solo nello storico, in Oggi manca il suo confronto); un pacchetto rovinato
  non mostra nessun numero; poi «nessun dato di oggi» e l'errore di rete;
- Oggi non aspetta lo storico: i numeri ci sono mentre lo storico e' ancora in viaggio, e la vista di un periodo dice
  «carico i dati…» finche' non arriva; la vista e' occupata (aria-busy) solo mentre e' in viaggio il suo pacchetto;
- crescita_come_i_dati: nei quattro periodi, per tutte e per ogni struttura, il titolo, ogni numero e ogni crescita
  della striscia e della tabella, con il colore, sono quelli che la prova calcola da se' dallo storico (Decimal e
  Fraction), con i dati del programma di prova, della Direzione e del Reparto, e con quelli inventati, anche sul
  telefono; con uno storico senza confronti i numeri scritti qui (6,2%, 50,0%, 18,2%, «120 €», «—»): niente crescita e
  niente frase; oltre 2^46 · 100 centesimi «—»;
- toni: CruscottoOnline.crescita sui casi del progetto; frase: le due righe sotto il titolo, parola per parola;
- gruppo_senza_confronto: una struttura senza l'anno prima: le altre hanno la crescita, «Tutte insieme» e la striscia
  no, e una riga dice quale manca e da quando; chiusa_per_tutto_il_periodo: lo stesso con una struttura che non ha mai
  aperto in un periodo solo dei due, e tutte chiuse; se era chiusa in tutti e due le altre si confrontano lo stesso, e
  la riga non la nomina; giorni_aperti_diversi: una chiude un giorno in piu' delle altre, o ha cominciato questo mese;
- chi_c_e_nel_gruppo: una struttura mai usata, o cominciata dopo il periodo, dice «nessun dato del periodo» e non entra
  nelle somme ne' nei confronti; incassi_del_gruppo: quelli di tutte insieme sono di chi segna i pagamenti, si
  confrontano se nei due periodi li segnavano le stesse, e la riga sotto dice chi manca; al Reparto niente di questo;
- chiusa_ma_con_numeri: un bonifico, dei disdetti o degli interventi di una struttura che nel periodo non ha aperto sono
  nel totale, ma quel numero non si confronta; solo_sala_operatoria: chi negli ambulatori non ha avuto niente conta per
  i suoi interventi, e non toglie alle altre il confronto delle visite;
- da_segnare: la nota del periodo e una per ogni confronto, dal 2% in su, con il nome di chi ci arriva da sola;
- numero_che_manca: una struttura senza turni, un periodo senza visite, i pagamenti cominciati dopo: «—», mai uno zero,
  che invece ha chi li segna e non ne ha avuti;
- apertura: su Mese o, se non ha ancora un giorno aperto, su Mese scorso; una scelta non la cambia una lettura nuova,
  nemmeno una rotta; primo_di_lunedi: il 1° che e' lunedi', Settimana e Mese dicono che sono appena cominciati, e
  quando arrivano i primi numeri; date_con_l_apostrofo: «all'8» e «dall'11»;
- una_struttura: senza il gruppo Strutture, la riga «Tutte insieme» e la scelta sul telefono; nomi_lunghi: otto
  strutture con nomi di 80 caratteri senza spazi; larghezze: da 360 a 1920 px, nelle cinque viste, per la Direzione e il
  Reparto, con ogni <details> aperto, con milioni di euro al mese e con la finestra che cambia a pagina aperta: niente
  scorre di lato, nessuna tabella e' tagliata e nelle schede strette nessun nome di misura e' spezzato; con migliaia di
  visite al giorno quello che non sta in una scheda si puo' scorrere;
- mesi_come_i_dati, giorni_come_i_dati, altri_come_i_dati, pagati_come_i_dati, stanze_come_i_dati: le schede sotto la
  crescita, riga per riga, con i colori, le barre e le note, sono quelle che la prova calcola da se' dallo storico, nei
  quattro periodi, per tutte e per ogni struttura: con i dati del programma di prova e con quelli inventati (tre
  strutture, tre cominciate in giorni diversi, il primo del mese), della Direzione e del Reparto, anche sul telefono.
  Fra loro devono tornare: i giorni sommano alla striscia, e la riga di un mese che e' il periodo ha i suoi numeri;
- con i numeri scritti qui: mese_a_meta (cominciata il 12 ottobre o in questo mese), mese_chiuso (agosto senza giorni
  aperti), struttura_nuova_nei_mesi (una comincia a marzo, o una sola e' chiusa per tutto agosto), giorni_che_contano
  (prima dell'inizio solo quelli che hanno qualcosa), domenica (la sua colonna c'e' solo se ci sono visite, e una
  settimana a meta' non c'e'), stanza_nuova (nei confronti non c'era: «—»), pagati (i modi, i centesimi, «nessun
  pagamento nel periodo»), i giorni prima che si segnassero i pagamenti; «Giorno per giorno» anche in Oggi, se lo
  storico ha tutte le strutture che si guardano; «I numeri di ogni giorno» resta aperto, con il fuoco, dopo una lettura
  nuova;
- stampa: nei PDF la pagina c'e' tutta, senza fogli bianchi (senza pdftotext questo non si guarda, e la prova lo dice),
  anche con i numeri nuovi arrivati durante l'anteprima; un titolo non resta solo in fondo a un foglio, il cartello
  aperto non va sulla carta, e dopo la pagina e' quella di prima, alla stessa altezza; se il browser non dice quando la
  stampa finisce, i numeri si aggiornano lo stesso. Firefox si prova a parte, a mano: qui c'e' solo Chromium;
- ascolto_e_stampa, aspetto, tastiera: la riga per chi ascolta, la carta senza cornice e con la vista rifatta una volta
  prima e una dopo, chiaro e scuro, il fuoco (anche dopo «Aggiorna», una finestra che cambia e la stampa, e quando il
  comando per un po' non c'e') e, dove il menu ha solo le icone, il nome accanto;
- linea_come_i_dati: nei quattro periodi, per tutte e per ogni struttura, nelle quattro misure, ogni punto della linea
  (letto dal cartello e da quello che sente chi ascolta, con le frecce), i suoi pallini, il punto e i due numeri in
  fondo, i nomi e gli anni sotto e le altezze disegnate sono quelli che la prova calcola da se', e la curva non va oltre
  i suoi punti; cosi' anche le linee piccole. linea_settimane: con pochi mesi un punto per settimana;
- giorni_del_numero: con una struttura che comincia a meta' mese, e prima ha qualche giorno di prova, le date del
  cartello sono quelle del numero che dice: da sola da quando ha cominciato, insieme alle altre quelle della striscia;
  e nella tabella dei mesi «dal 16» c'e' solo se prima non c'e' niente;
- linea_buchi: dove manca un numero la linea si interrompe, tutte insieme hanno «un anno prima» solo se nei due mesi
  erano aperte le stesse strutture, e gli incassi di chi segna i pagamenti; una da sola che comincia a segnarli a meta'
  mese ha quelli della striscia; il verde e il rosso ci sono solo fra due numeri veri, e in nessun attributo c'e' «NaN»
  o «Infinity»; senza nemmeno un punto si legge perche' la linea non c'e'. linea_reparto: tre numeri da premere, e
  nessun incasso;
- due_percentuali: il cartello confronta le medie al giorno e lo dice, le tabelle i totali; cartello: a ogni punto sta
  dentro la scheda, da 360 a 1920 px, e sul telefono non copre la linea; i due numeri in fondo stanno nella scheda anche
  con un milione di euro al giorno, e non toccano nessun'altra scritta; col mouse, col dito e con la tastiera dice
  proprio quel mese, e ci resta aperto quando la pagina si ridisegna da sola; linea_tastiera: frecce, Inizio, Fine, Esc;
- movimento_apertura, movimento_arriva, movimento_fermo, linea_colori: con l'orologio dei movimenti in mano alla prova.
  La prima volta i numeri salgono in un secondo; dopo 40 cambi di fila la vista e' quella di una pagina aperta li';
  niente si muove per chi ha chiesto meno movimento, con gli stessi dati, in Oggi con un numero cambiato, premendo
  quello che e' gia' scelto, o quando la pagina si ridisegna da sola; finito un movimento non si chiede piu' niente da
  disegnare. Il verde e il rosso si scambiano a sei decimi della strada, e una linea interrotta riparte da dov'e'.
  Tutte le altre prove chiedono meno movimento, e leggono subito i numeri finali;
- reparto_senza_incassi: con ?pubblico=reparto in nessuna vista, nemmeno nel codice della pagina, nel titolo o nei
  <details> aperti, ci sono «incass» o «€»; con una chiave «incassi» in una struttura la sua nota rossa dice solo «dati
  non validi», senza il motivo; uno storico della Direzione dato al Reparto, e uno del Reparto dato alla Direzione:
  «dati non validi»;
- come_si_contano: in fondo alla pagina una nota per numero e per parola della crescita, e di chi sono gli incassi di
  tutte insieme;
- vettori_js: CruscottoOnline.controlla da' lo stesso verdetto di controlla_pacchetto su ogni vettore e, per
  «prossimo» e «fine giornata» sbagliati (passo 2), le stesse parole;
- ogni 120 secondi si rilegge oggi.json, e lo storico solo se manca, se non si può mostrare o se è di un altro giorno
  (passata la mezzanotte italiana); una lettura che non risponde si lascia dopo 30 secondi («non riesco a leggere i
  dati: riprovo tra poco») e quella dopo legge di nuovo; una data che non e' un testo ({"toString": 0}) in una
  struttura: lei in rosso, nessun errore JavaScript, e il giro dei 120 secondi rilegge lo stesso oggi.json; se
  decidere se rileggere lo storico si rompe, il giro non si ferma e li rilegge tutti e due;
- pages_*: la pagina come sta su GitHub Pages (passo 2), con le buste chiuse dal programma (cruscotto_busta.chiudi) e
  tutto finto: nessuna richiesta esce dal PC. pages_direzione: nomi e numeri come la pagina locale, gli incassi, la
  chiave mai in CruscottoOnline o in window; pages_reparto: si leggono solo i file reparto-* e non c'e' «incass», anche
  con «?pubblico=direzione» nell'indirizzo. Fermano tutto, con il loro testo da solo nella pagina: un collegamento
  senza chiave o copiato male, un'altra pagina intorno, un service worker (che si toglie), niente https, un browser
  troppo vecchio, la chiave sbagliata e quella sostituita, anche a pagina aperta; il testo «troppo vecchio» di
  index.html, invece, in un browser che va non si vede nemmeno per un attimo. Restano al posto dei numeri di quel
  file, e la pagina riprova dopo 2 minuti: la chiave nuova non ancora usata, un formato piu' nuovo, nessun dato, la
  rete che manca; una busta rotta da' «dati non validi» e l'altro file si vede lo stesso. Un collegamento nuovo
  incollato nella stessa scheda ricarica la pagina, anche ferma. pages_stampa: sui fogli l'indirizzo della pagina esce
  senza la chiave, anche da una pagina ferma. Ogni prova finisce guardando gli indirizzi chiesti (la chiave non c'e'
  mai, e la pagina non dice il suo nel Referer), gli errori JavaScript e della CSP;
- pages_service_worker: si chiede di toglierlo e non si aspetta, anche se si blocca o non riesce; se il browser non dice
  se c'e', la pagina si apre lo stesso. Ferma senza collegamento, la pagina non chiede mai i file della Direzione;
- su Pages, con i pacchetti che dicono quando arriva il prossimo e quando finisce la giornata. ritmo: ognuno si rilegge
  un minuto dopo il suo prossimo invio, poi ogni 2 minuti e, da due ore dopo, ogni 10 (contati in una notte intera);
  dopo «Aggiorna» con gli stessi dati «oggi» ogni 2 minuti e lo storico no; subito in_primo_piano, se e' ora, e
  torna_la_rete, se una lettura non era riuscita. Con l'ora italiana, anche se il dispositivo e' in un altro fuso:
  in_ritardo (dopo un quarto d'ora: pastiglia sabbia, i numeri nella somma), non_manda (dopo due ore: pastiglia e nota
  rosse, fuori dalla somma), senza_rete (non si dice che qualcuno e' fermo, ma di quando sono i suoi numeri; lo stesso
  se in un'altra scheda si sono gia' visti dati piu' nuovi),
  giornata_finita, ferma_dalla_mattina, nessun_dato_di_oggi e nessun_dato_in_ritardo, storico_non_di_oggi,
  settimana_ferma, con le pastiglie nelle due tabelle di Oggi e il colore del punto in alto, anche sul telefono.
  giorno_per_giorno: i giorni passati di chi e' fermo contano, e il sottotitolo lo dice. Chi ascolta sente una volta
  sola chi e' in ritardo o si e' fermato, e quella riga si svuota quando non e' piu' vera. ultimo_invio_perso: chi
  spegne il PC alla chiusura non risulta fermo la notte e la domenica: si aspetta il primo invio del giorno in cui si
  manda di nuovo, che e' scritto nello storico, arrivi prima o dopo di «oggi». lettura_appesa: una pagina che ha
  dormito, finche' non ha riletto, dice «carico i dati…» e non i numeri di prima, e chi era a meta' pagina ci resta.
  copia_vecchia: un pacchetto piu' vecchio di quello gia' visto non ne prende il posto, nemmeno in una pagina nuova;
  futuro: un'ora che deve ancora venire si dice e non si ricorda, e finche' e' cosi' si rilegge ogni 2 minuti;
  orologio_corretto: se quello del dispositivo torna indietro a pagina aperta si rilegge tutto, ma non quando torna
  l'ora solare; senza_localstorage la pagina va lo stesso. La pagina del programma di tutto questo non parla;
- tabelle_aperte: con gli stessi numeri la vista non si rifa', nella pagina del programma e su Pages; una pastiglia o una
  nota che compare non muove i numeri e lascia il fuoco dov'era. righe_da_aprire: alte almeno 24 px;
- nessun errore JavaScript e nessuna violazione della CSP (il browser le scrive nella console).
Il browser ha l'ora di un fuso lontano: la pagina deve ragionare in ora italiana lo stesso. Non cambia i dati di prova."""
import base64
import functools
import json
import os
import random
import re
import sys
import urllib.request
import zlib
from datetime import date, datetime, time, timedelta, timezone
from decimal import Decimal
from fractions import Fraction
from math import floor
from types import SimpleNamespace
from unittest import mock
from urllib.parse import urlsplit
from zoneinfo import ZoneInfo

from playwright.sync_api import TimeoutError as Scaduto, sync_playwright

import cruscotto_busta      # solo per chiudere le buste: il database del programma non si apre
import prove_pdf as PP
from aiuti_browser import indirizzo_di_prova

B = indirizzo_di_prova(sys.argv)   # mai la porta 5000, quella del programma vero
PAGINA = B + '/cruscotto-online/'
VETTORI = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'strumenti', 'cruscotto_vettori.json')
GIORNI = ['lunedì', 'martedì', 'mercoledì', 'giovedì', 'venerdì', 'sabato', 'domenica']
NOMI_MESI = ['gennaio', 'febbraio', 'marzo', 'aprile', 'maggio', 'giugno', 'luglio', 'agosto', 'settembre', 'ottobre',
             'novembre', 'dicembre']
STATI = ('totale', 'fatti', 'non_presentati', 'disdetti', 'da_segnare', 'da_fare')
PERIODI = ('settimana', 'settimana_scorsa', 'mese', 'mese_scorso')
VISTE = ('oggi',) + PERIODI                                                     # le voci del menu, nel loro ordine
NOMI_VISTE = {'oggi': 'Oggi', 'settimana': 'Settimana', 'settimana_scorsa': 'Settimana scorsa', 'mese': 'Mese',
              'mese_scorso': 'Mese scorso'}
APPENA = {'settimana': 'La settimana è appena cominciata', 'mese': 'Il mese è appena cominciato'}
METODI = ('contanti', 'pos', 'bonifico', 'assegno', 'altro')
# le misure della striscia e della tabella, nell'ordine: come si chiamano nella tabella e nella striscia
MISURE = {'visite': ('Visite', 'visite fatte'), 'incasso': ('Incassi', 'incassati'),
          'non_presentati_perc': ('Non presentati', 'non presentati'),
          'occupazione_perc': ('Stanze occupate', 'stanze occupate')}
RETE = 'non riesco a leggere i dati: riprovo tra poco'
NON_VALIDI = 'dati non validi: non li mostro'
# il cruscotto su GitHub Pages: gli indirizzi (tutti finti, li serve pages()), le chiavi e i testi a pagina intera
ORG = 'organizzazione-finta'
CRUSCOTTO = 'https://%s.github.io/cruscotto/' % ORG
STAMPA = 'quando => { dispatchEvent(new Event(quando)); return location.href; }'      # l'indirizzo dopo quell'avviso
RAW = 'https://raw.githubusercontent.com/%s/dati-1/main/' % ORG
CHIAVI = {'direzione': bytes(range(32)), 'reparto': bytes(range(32, 64))}
IFRAME = "Il cruscotto non si apre dentro un'altra pagina."
ESTRANEO = ("In questo browser c'è un programma estraneo legato al cruscotto: ho chiesto di toglierlo. Avvisa Giovanni e non "
            "usare questo collegamento finché non te ne dà uno nuovo.")
SOLO_HTTPS = 'Il cruscotto si apre solo dal suo collegamento https.'
TROPPO_VECCHIO = ('Questo browser è troppo vecchio per aprire il cruscotto in modo sicuro. Usa Chrome, Edge, Firefox o '
                  'Safari aggiornati.')
SENZA_CHIAVE = 'Per vedere il cruscotto serve il collegamento completo, con la chiave. Chiedilo a Giovanni, di persona.'
NON_APRE = 'Questo collegamento non apre i dati: forse è incompleto o copiato male. Chiedi a Giovanni quello giusto.'
SOSTITUITO = 'Questo collegamento è stato sostituito. Chiedi quello nuovo.'
try:
    ROMA = ZoneInfo('Europe/Rome')
except Exception:   # su Windows senza il pacchetto tzdata il fuso di Roma manca: vale l'ora del PC, che è italiana
    ROMA = None
OGGI = datetime.now(ROMA).date()
UN_GIORNO = timedelta(days=1)
esiti = []

# Quello che una vista mostra: la testa, le note, la striscia (misura, numero, che cos'e', le crescite) e le righe delle
# tabelle, cella per cella; dopo il testo di una crescita il suo colore (bene, male, poco). La tabella della crescita
# stretta, una scheda per struttura, si legge come quella larga: nome, poi le celle di ogni misura. Di quelle di Oggi
# anche i nomi delle colonne e, per le barre, che non hanno testo, quanta parte e' piena
LEGGI = """() => {
    const testo = (q, dove = document) => { const x = dove.querySelector(q); return x ? x.textContent : null; };
    const colore = c => (c ? ' ' + ['bene', 'male', 'poco'].filter(t => c.classList.contains(t)).join() : '');
    const cella = e => e.textContent + colore(e.querySelector('.c'));
    const celle = r => [...r.children].map(cella);
    const righe = q => [...document.querySelectorAll(q + ' tbody tr')].map(celle);
    const strette = [...document.querySelectorAll('.schede-strutture > section')];
    return {sopra: testo('#vista .testata .sopra'), titolo: testo('#titolo'), frase: testo('#frase'),
        manca: testo('#manca'), ora: testo('#ora'),
        avvisi: [...document.querySelectorAll('#vista .avviso')].map(x => x.textContent),
        striscia: [...document.querySelectorAll('#striscia [data-misura]')].map(n => [n.dataset.misura,
            n.querySelector('.grande').textContent, n.querySelector('.cosa').textContent,
            [...n.querySelectorAll('.riga-crescita')].map(cella)]),
        larga: !strette.length, oggi: righe('#oggi'), prossimi: righe('#prossimi'),
        teste: ['#oggi', '#prossimi'].map(q => [...document.querySelectorAll(q + ' thead th')].map(e => e.textContent)),
        barre: [...document.querySelectorAll('#oggi .barra')].map(b =>
            100 * b.firstChild.getBoundingClientRect().width / b.getBoundingClientRect().width),
        crescita: !strette.length ? righe('#crescita') : strette.map(s => [testo('h2', s)].concat(s.querySelector('table')
            ? [...s.querySelectorAll('tbody tr')].flatMap(r => celle(r).slice(1)) : testo('.testa p', s)))};
}"""
# il Reparto non vede gli incassi da nessuna parte: con ogni <details> aperto, nel codice della pagina e nel titolo
SENZA_INCASSI = """() => {
    document.querySelectorAll('details').forEach(d => { d.open = true; });
    const tutto = document.documentElement.outerHTML + document.title;
    return !/incass/i.test(tutto) && !tutto.includes('€');
}"""
# nelle schede strette, i nomi delle misure e quelli con una parola divisa fra due righe
SPEZZATI = """() => [...document.querySelectorAll('.schede-strutture tbody th')].map(e => {
    const r = document.createRange(), n = e.firstChild;
    return [e.textContent, [...n.data.matchAll(/\\S+/g)].some(m => {
        r.setStart(n, m.index);
        r.setEnd(n, m.index + m[0].length);
        return r.getClientRects().length > 1; })]; })"""
# quello che esce di lato, con ogni <details> aperto: la pagina, il menu, le schede (e in quella dei numeri la linea, con ogni numero premuto), i
# numeri e le tabelle piu' larghi del posto che hanno. L'ultimo numero premuto e' il primo, com'era.
# Nelle schede strette la tabella puo' prendersi 8 px dei 14 del margine di destra
FUORI = """() => {
    document.querySelectorAll('details').forEach(d => { d.open = true; });
    const fuori = () => [document.documentElement, ...document.querySelectorAll(
        '.lato, .telefono, .basso, #vista .scheda, #vista .gira, #striscia [data-misura]')]
        .filter(e => e.scrollWidth > e.clientWidth + (e.closest('.schede-strutture') ? 8 : 0))
        .map(e => [e.id || e.className || e.tagName, e.scrollWidth, e.clientWidth]);
    const numeri = [...document.querySelectorAll('#striscia button')].reverse();
    return numeri.length ? numeri.flatMap(b => { b.click(); return fuori(); }) : fuori();
}"""


def ok(n, c, d=''):
    esiti.append(bool(c))
    print(('OK ' if c else 'KO ') + n, '' if c else d)


def giorno(testo):
    """«venerdì 11/12» da «2026-12-11»."""
    d = date.fromisoformat(testo)
    return '%s %d/%d' % (GIORNI[d.weekday()], d.day, d.month)


def struttura(nome, stati, confermare, mezze, quando=OGGI, fine_giornata=None):
    """Una struttura inventata del pacchetto «oggi». stati: fatti, non presentati, disdetti, da segnare, da fare;
    confermare: (giorno, numero); mezze: (senza medico, tutte); fine_giornata: 'AAAA-MM-GGTHH:MM' o None."""
    return {'nome': nome, 'fine_giornata': fine_giornata, 'giorno': quando.isoformat(),
            'appuntamenti': dict(zip(STATI, (sum(stati),) + tuple(stati))),
            'da_confermare': {'giorno': confermare[0] and confermare[0].isoformat(), 'numero': confermare[1]},
            'mezze_prossime': {'totale': mezze[1], 'libere': mezze[0]}}


def pacchetto(*strutture, creato='2026-12-11T10:30', prossimo=None):
    return {'formato': 1, 'tipo': 'oggi', 'creato': creato, 'prossimo': prossimo, 'strutture': list(strutture)}


def servi(pg, dati, nome='oggi.json'):
    """Da qui in avanti la pagina legge questo pacchetto (o questo testo) al posto di quello del programma."""
    pg.unroute('**/dati/' + nome)
    corpo = dati if isinstance(dati, str) else json.dumps(dati)
    pg.route('**/dati/' + nome, lambda r: r.fulfill(status=200, content_type='application/json', body=corpo))


def diverso(p):
    """Una copia del pacchetto con una mezza giornata in piu': con gli stessi numeri la pagina non rifa' la vista."""
    p = json.loads(json.dumps(p))
    st = p['strutture'][0]
    if p['tipo'] == 'oggi':
        st['mezze_prossime']['totale'] += 1
    else:
        st['periodi']['mese_scorso']['mezze'] += 1
    return p


def finito(pg):
    """Aspetta la fine della lettura: «Aggiorna» torna cliccabile quando sono arrivati tutti e due i pacchetti
    (aria-busy dice solo di quello della vista scelta). Sul telefono quel bottone c'e' ma non si vede."""
    pg.wait_for_selector('#aggiorna:enabled', state='attached')


def apri(pg, indirizzo=PAGINA):
    pg.goto(indirizzo)
    finito(pg)


def testo_di(pg, sel):
    """Il testo del primo elemento che corrisponde a sel, '' se non c'e' (senza aspettarlo)."""
    return pg.evaluate("s => (document.querySelector(s) || {}).textContent || ''", sel)


def scheda(pg, i):
    """Sceglie la vista n. i: 0 Oggi, poi i quattro periodi; dal menu o, sul telefono, dalla barra in basso."""
    pg.locator('[data-scheda="%s"]:visible' % VISTE[i]).click(timeout=5000)


def scegli(pg, i):
    """Sceglie la struttura n. i del menu, 0 «Tutte le strutture»; sul telefono dalla tendina."""
    if pg.locator('#scelta').is_visible():
        pg.locator('#scelta').select_option(index=i)
    else:
        pg.locator('#strutture button').nth(i).click(timeout=5000)


def voci(pg, dove):
    """I nomi dei bottoni del menu in dove, e quelli scelti (aria-current)."""
    return pg.evaluate("""q => ['', '[aria-current]'].map(s =>
        [...document.querySelectorAll(q + ' button' + s)].map(b => b.textContent))""", dove)


def segui(pg, err, letti):
    """Errori JavaScript e della CSP, e i pacchetti che la pagina chiede. L'icona del sito non conta: la pagina non ne
    ha una, e il Chromium intero (non quello ridotto di Playwright) la chiede da se' e scrive il 404 nella console."""
    pg.on('pageerror', lambda e: err.append(str(e)))
    pg.on('console', lambda m: err.append(m.text)
          if m.type == 'error' and not m.location['url'].endswith('/favicon.ico') else None)
    pg.on('request', lambda r: letti.append(r.url.split('?')[0].rsplit('/', 1)[1])
          if '/cruscotto-online/dati/' in r.url else None)


# --------------------------------------------------------------- i conti della prova, fatti da se' e non dalla pagina
def percento(parte, tutto):
    """Come il Riepilogo del periodo: round(100 * parte / tutto, 1); None se non si puo' dividere."""
    return Decimal(str(round(100.0 * parte / tutto, 1))) if tutto else None


def valori(x):
    """I numeri di un periodo, di un suo confronto o di una somma: None quello che non c'e', che non si puo' calcolare o
    che confronto() lascia fuori («senza»)."""
    if x is None:
        return None
    a, metodi = x['appuntamenti'], x.get('incassi_metodo')
    v = {'giorni': x['giorni_aperti'], 'visite': a['fatti'], 'disdetti': a['disdetti'],
         'incasso': sum(m['cent'] for m in metodi.values()) if metodi else (x.get('incassato') or {}).get('cent'),
         'non_presentati_perc': percento(a['non_presentati'], a['fatti'] + a['non_presentati']),
         'occupazione_perc': percento(x['minuti_occupati'], x['minuti_turno']),
         'interventi': x.get('interventi', {}).get('fatti'), 'mezze_senza_medico': x.get('libere')}
    return {c: None if c in x.get('senza', ()) else n for c, n in v.items()}


def insieme(blocchi):
    """La somma dei blocchi di piu' strutture: gli incassi di quelle che li hanno, i giorni aperti di chi ne ha di
    piu'."""
    s = {c: sum(x.get(c, 0) for x in blocchi) for c in ('minuti_turno', 'minuti_occupati', 'libere')}
    s.update(da=min(x['da'] for x in blocchi), a=blocchi[0]['a'],
             giorni_aperti=max(x['giorni_aperti'] for x in blocchi),
             appuntamenti={c: sum(x['appuntamenti'][c] for x in blocchi) for c in STATI},
             interventi={'fatti': sum(x['interventi']['fatti'] for x in blocchi if 'interventi' in x)})
    cent = [valori(x)['incasso'] for x in blocchi]
    if any(c is not None for c in cent):
        s['incassato'] = {'cent': sum(c or 0 for c in cent)}
    return s


def lavorano(blocchi):
    """Chi c'e' in un tempo: i nomi delle strutture che hanno aperto almeno un giorno. blocchi: {nome: blocco, o None}.
    """
    return {n for n, x in blocchi.items() if x and x['giorni_aperti']}


def incassano(blocchi):
    return {n for n in lavorano(blocchi) if valori(blocchi[n])['incasso'] is not None}


def sommati(blocchi):
    """La somma di chi c'e' o, se erano chiuse tutte, dei loro zeri."""
    return insieme([blocchi[n] for n in blocchi if n in lavorano(blocchi)] or [x for x in blocchi.values() if x])


def confronto(ora, prima):
    """Con che cosa si confrontano i blocchi ora: la somma di prima, se nei due tempi c'erano le stesse strutture (o se
    adesso sono chiuse tutte); senza gli incassi se non li segnavano le stesse, e senza i numeri («senza») che in uno
    dei due tempi ha anche una che non ha aperto (un bonifico, delle disdette, degli interventi): nella somma ci sono, e
    sembrerebbero una crescita di tutte. None se non si puo'."""
    if not lavorano(prima) or lavorano(ora) not in (lavorano(prima), set()):
        return None
    s = sommati(prima)
    if incassano(ora) and incassano(prima) not in (incassano(ora), set()):
        del s['incassato']
    s['senza'] = {c for tempo in (ora, prima) for nome, x in tempo.items()
                  if x and nome not in lavorano(tempo) != set() for c, n in valori(x).items()
                  if n or n is not None and c.endswith('_perc')}
    return s


def incassi_saputi(st):
    """I giorni di cui si sanno gli incassi di una struttura: quelli che hanno un pagamento, e tutti da quando li segna.
    Li segna dalla prima settimana che li ha o, se nei sette giorni prima c'e' gia' un pagamento, da quello; da un mese
    che li ha, se e' finito prima ancora o se quelle settimane non ci sono (poi e' stata chiusa)."""
    giorni = {date.fromisoformat(g['data']): g['incassi']['numero'] for g in st['giorni']}
    pagati = {d for d, n in giorni.items() if n}
    settimane, mesi = [[(date.fromisoformat(x['da']), date.fromisoformat(x['a'])) for x in st[c] if 'incassato' in x]
                       for c in ('settimane', 'mesi')]
    vicino = (settimane[0][0] if settimane else max(giorni) + UN_GIORNO) - 7 * UN_GIORNO
    da = [x for x, _ in settimane[:1]] + [d for d in pagati if d >= vicino] \
        + [x for x, a in mesi[:1] if not settimane or a < vicino]
    return pagati | {d for d in giorni if da and d >= min(da)}


def del_periodo(st, k):
    """Il periodo k di una struttura come si deve vedere: None se manca, o se fino ad allora non c'e' mai stato niente
    (ne' un mese cominciato, ne' un appuntamento o un pagamento di prova, ne' un intervento); con gli ambulatori chiusi
    se fino ad allora ha avuto solo interventi; senza gli incassi, che non sono zero, se non segnava i pagamenti."""
    x = st['periodi'].get(k)
    if not x:
        return None
    nel = [g for g in st['giorni'] if x['da'] <= g['data'] <= x['a']]
    if not (any(m['da'] <= x['a'] for m in st['mesi']) or any(g['appuntamenti']['totale'] for g in nel)):
        if x['interventi']['totale']:
            x = dict(x, giorni_aperti=0, minuti_turno=0, minuti_occupati=0, mezze=0, libere=0, stanze=[])
        elif not any(g['incassi']['numero'] for g in nel if 'incassi' in g):
            return None
    if 'incassi_metodo' in x and not incassi_saputi(st) & {date.fromisoformat(g['data']) for g in nel}:
        return {c: v for c, v in x.items() if c != 'incassi_metodo'}
    return x


def gruppo(quali, k):
    """Il periodo k delle strutture quali, insieme: {'ora': la somma, 'prima' e 'anno': i confronti, o None}; None se
    non ne resta nessuna."""
    ora = {st['nome']: del_periodo(st, k) for st in quali}
    ora = {n: x for n, x in ora.items() if x}
    return {'ora': insieme(list(ora.values())),
            **{b: confronto(ora, {n: x.get(b) for n, x in ora.items()}) for b in ('prima', 'anno')}} if ora else None


def nel_mese(quali, k):
    """Il periodo k, che e' un mese, delle strutture quali insieme, come in una riga dei mesi: i numeri della striscia,
    con i giorni da quando hanno cominciato se a contare solo quelli viene lo stesso (gli appuntamenti, i pagamenti e,
    per il Reparto, che guarda le stanze occupate, i turni), se no con tutti. None se non ne resta nessuna."""
    g, suoi, lo_stesso = gruppo(quali, k), {}, True
    for st in quali:
        x, metodi = del_periodo(st, k), st['periodi'].get(k, {}).get('incassi_metodo')
        mese = suoi[st['nome']] = next((m for m in st['mesi'] if x and m['da'][:7] == x['da'][:7]), None)
        if x:
            dopo = [d for d in st['giorni'] if mese and mese['da'] <= d['data'] <= mese['a']]
            lo_stesso &= sum(d['appuntamenti']['totale'] for d in dopo) == x['appuntamenti']['totale'] and (
                sum(d['incassi']['numero'] for d in dopo) == sum(m['numero'] for m in metodi.values())
                if metodi else (mese or {'minuti_turno': 0})['minuti_turno'] == x['minuti_turno'])
    if g and lo_stesso and any(suoi.values()):
        g['ora'].update({c: sommati(suoi)[c] for c in ('da', 'giorni_aperti')})
    return g


def spaiate(ora, allora):
    """In Oggi: se una struttura ha appuntamenti in uno solo dei due giorni, e in tutti e due ne ha qualcuna, tutte
    insieme non si confrontano. ora e allora: gli appuntamenti di ogni struttura."""
    return any(ora) and any(allora) and [n > 0 for n in ora] != [n > 0 for n in allora]


def intero(n):
    return '{:,}'.format(n).replace(',', '.')


def decimale(n):
    return ('%.1f' % n).replace('.', ',')


def scritto(n, k):
    """Il numero della misura k come si legge: «2.895», «17.350 €» (euro interi), «6,2%»; «—» quello che manca."""
    if n is None or (k == 'incasso' and n > 2 ** 46 * 100):
        return '—'
    return decimale(n) + '%' if k.endswith('_perc') else intero(floor(Fraction(n, 100) + Fraction(1, 2))) + ' €' \
        if k == 'incasso' else intero(n)


def segno(n, testo):
    return ('+' if n > 0 else '−' if n < 0 else '') + testo


def crescita(ora, prima, k, giorni=True):
    """La crescita della misura k fra due valori(): (come si legge, com'e' nella tabella, la differenza, il colore), o
    None. Dalle frazioni esatte; a meta' si va in su, anche sotto lo zero, come Math.round."""
    if None in (ora, prima) or None in (ora[k], prima[k]) or (giorni and 0 in (ora['giorni'], prima['giorni'])):
        return None
    if k.endswith('_perc'):
        n = ora[k] - prima[k]
        peso, testo, poco, detta = Fraction(n), segno(n, decimale(abs(n))), 1, 'punti'
    elif not prima[k]:
        return None
    else:
        volte, d = Fraction(ora[k], prima[k]), ora[k] - prima[k]
        n, poco = Decimal(floor((volte - 1) * 1000 + Fraction(1, 2))) / 10, 2
        peso = ((volte * Fraction(prima['giorni'], ora['giorni']) if giorni else volte) - 1) * 100
        testo = '%d volte' % floor(volte + Fraction(1, 2)) if n >= 1000 else segno(n, decimale(abs(n)) + '%')
        if k == 'incasso':
            d = (1 if d > 0 else -1) * floor(Fraction(abs(d), 100) + Fraction(1, 2))
        detta = segno(d, intero(abs(d)) + (' €' if k == 'incasso' else ''))
    colore = 'poco' if abs(peso) < poco or peso * Fraction(n) <= 0 else \
        'bene' if (n > 0) != (k in ('non_presentati_perc', 'mezze_senza_medico', 'disdetti')) else 'male'
    freccia = '▲' if n > 0 else '▼' if n < 0 else '='
    return freccia + testo + (' punti' if k.endswith('_perc') else ''), freccia + testo, detta, colore


def tratto(x):
    """«1–17 dicembre», «30 novembre – 6 dicembre», «14 dicembre»."""
    da, a = date.fromisoformat(x['da']), date.fromisoformat(x['a'])
    fine = '%d %s' % (a.day, NOMI_MESI[a.month - 1])
    return fine if da == a else '%d–%s' % (da.day, fine) if da.month == a.month \
        else '%d %s – %s' % (da.day, NOMI_MESI[da.month - 1], fine)


def articolo(a, giorno):
    """«al 17», «all'8», «dall'11 dicembre», «dell'8/12»: a e' «a», «da» o «de»."""
    return a + ("ll'%s" if re.match(r'(8|11)\b', str(giorno)) else 'l %s') % giorno


def titolo_di(k, x):
    """«Dicembre 2026, dal 1° al 17», «Novembre 2026», «Settimana dal 14 al 17 dicembre 2026»."""
    da, a = date.fromisoformat(x['da']), date.fromisoformat(x['a'])
    if k.startswith('mese'):
        fino = '' if k == 'mese_scorso' else ', solo il 1°' if da == a else ', dal 1° ' + articolo('a', a.day)
        return '%s %d%s' % (NOMI_MESI[a.month - 1].capitalize(), a.year, fino)
    if da == a:
        return 'Settimana, solo %s %s %d' % (GIORNI[a.weekday()], tratto(x), a.year)
    if da.month == a.month:
        return 'Settimana %s %s %s %d' % (articolo('da', da.day), articolo('a', a.day), NOMI_MESI[a.month - 1], a.year)
    return 'Settimana %s %d' % (tratto(x), a.year)


def su(k, x, corto=False):
    """Come si chiama il confronto con il periodo prima, x: «su novembre», «sulla settimana prima»."""
    return 'su ' + NOMI_MESI[int(x['da'][5:7]) - 1] if k.startswith('mese') \
        else 'sulla sett. prima' if corto else 'sulla settimana prima'


ANNO = 'su un anno\u00a0fa'


def giorni_diversi(k, x):
    """«25 giorni aperti: 2 in meno di ottobre, 1 in più di un anno fa»; '' se sono gli stessi. x: i tre blocchi."""
    g, v = x['ora']['giorni_aperti'], []
    for base in ('prima', 'anno'):
        y = x[base]
        if y and y['giorni_aperti'] != g:
            chi = 'di un anno fa' if base == 'anno' else 'della settimana prima' if k.startswith('settimana') \
                else 'di ' + NOMI_MESI[int(y['da'][5:7]) - 1]
            v.append('%d in %s %s' % (abs(g - y['giorni_aperti']), 'più' if g > y['giorni_aperti'] else 'meno', chi))
    return '%d %s: %s' % (g, 'giorno aperto' if g == 1 else 'giorni aperti', ', '.join(v)) if v else ''


def attesa_periodo(storico, k, i=0):
    """Quello che la vista del periodo k deve mostrare, calcolato qui dallo storico, per la voce n. i del menu (0: tutte
    le strutture insieme). Le strutture devono essere buone; quelle che nel periodo non ci sono hanno solo la loro
    riga."""
    nomi = [st['nome'] for st in storico['strutture']]
    scelta = nomi[i - 1] if i else None
    misure = [m for m in MISURE if m != 'incasso' or storico['pubblico'] == 'direzione']
    righe, tutte = [], gruppo(storico['strutture'], k)
    blocchi = {st['nome']: gruppo([st], k) for st in storico['strutture']}
    guarda = blocchi[scelta] if scelta else tutte
    if len(blocchi) > 1:
        blocchi['Tutte insieme'] = tutte
    ci_sono = [base for base in ('prima', 'anno') if any(x[base] for x in blocchi.values() if x)]
    diversi = {n: giorni_diversi(k, x) for n, x in blocchi.items() if x}
    uguali = len(set(diversi.values())) == 1
    for nome, x in blocchi.items():
        if not x:
            righe.append([nome, 'nessun dato del periodo'])
            continue
        riga = [nome + ('' if uguali else diversi[nome])]
        ora = valori(x['ora'])
        for m in misure:
            riga.append(scritto(ora[m], m))
            for base in ci_sono:
                c = crescita(ora, valori(x[base]), m)
                riga.append('%s%s %s' % c[1:] if c else '—')
        righe.append(riga)
    ora, striscia = guarda and valori(guarda['ora']), []
    for m in misure if guarda else ():
        crescite = [('%s%s %s' % (c[0], detto, c[3])) for detto, c in (
            (base == 'anno' and ANNO or su(k, guarda['prima'], True), crescita(ora, valori(guarda[base]), m))
            for base in ('anno', 'prima') if guarda[base]) if c]
        cosa = 'visita fatta' if m == 'visite' and ora[m] == 1 else MISURE[m][1]
        striscia.append([m, scritto(ora[m], m), cosa, crescite])
    return {'sopra': '%s · %s' % (NOMI_VISTE[k], scelta or (nomi[0] if len(nomi) == 1 else 'Tutte le strutture')),
            'titolo': titolo_di(k, tutte['ora']), 'striscia': striscia, 'crescita': righe}


def controlla_periodo(pg, storico, k, prova, i=0):
    """La vista del periodo k (gia' scelta, con la voce n. i delle strutture): il titolo con le date, la striscia e la
    tabella come li calcola la prova o, se nessuna struttura ha il periodo, «… appena cominciata», e se nessuna lo ha
    mai usato «nessun dato del periodo». Da' quello che si vede."""
    detto = '%s, %s, %s' % (prova, NOMI_VISTE[k], 'struttura n. %d' % i if i else 'tutte')
    v = pg.evaluate(LEGGI)
    if not gruppo(storico['strutture'], k):
        testo = 'nessun dato del periodo' if any(k in st['periodi'] for st in storico['strutture']) else APPENA[k]
        if testo == APPENA.get(k) and storico['prossimo']:      # il primo invio del prossimo giorno in cui si manda
            d = date.fromisoformat(storico['prossimo'][:10])
            testo += ': i primi numeri arrivano %s %d/%d' % (GIORNI[d.weekday()], d.day, d.month)
        ok(detto + ': senza il periodo si legge «%s», e nessun numero' % testo,
           v['avvisi'] == [testo] and not v['striscia'] and not v['crescita'], v)
        return v
    attesa = attesa_periodo(storico, k, i)
    if not v['larga']:      # le schede strette: senza «Tutte insieme», e i giorni aperti stanno sotto il nome
        attesa['crescita'] = [[st['nome']] + r[1:] for st, r in zip(storico['strutture'], attesa['crescita'])]
    diversi = {c: (v[c], x) for c, x in attesa.items() if v[c] != x}
    scritti = re.findall('NaN|null|undefined|Infinity', testo_di(pg, '#vista'))
    ok(detto + ': titolo, striscia e tabella con i numeri e le crescite dei dati', not diversi and not scritti,
       (diversi, scritti))
    return v


def attesa_oggi(dati, storico=None, i=0):
    """Quello che la vista Oggi deve mostrare, calcolato qui dai due pacchetti, per la voce n. i del menu (0: tutte le
    strutture insieme). Le strutture devono essere buone e di oggi; storico None: non c'e' ancora."""
    d = date.fromisoformat(dati['strutture'][0]['giorno'])
    scorso = '%s %s' % (GIORNI[d.weekday()], 'scorsa' if d.weekday() == 6 else 'scorso')
    settimana_prima = {(st['nome'], g['data']): g['appuntamenti']['totale']
                       for st in (storico['strutture'] if storico else []) for g in st['giorni']}
    mostrate = [dati['strutture'][i - 1]] if i else dati['strutture']
    righe, prossimi = [], []

    def conf(n, prima):
        c = crescita({'visite': n}, {'visite': prima}, 'visite', giorni=False) if n else None
        return '%s %s' % (c[0], c[3]) if c else '—'

    def riga(nome, a, prima):
        righe.append([nome, intero(a['totale']), conf(a['totale'], prima), scritto(prima, 'visite')]
                     + [intero(a[s]) for s in ('fatti', 'da_fare', 'da_segnare', 'non_presentati', 'disdetti')])

    def prossima(nome, c, m):
        quando = '—' if c is None else '—nessun appuntamento nei prossimi giorni' if c['giorno'] is None \
            else intero(c['numero']) + giorno(c['giorno'])
        prossimi.append([nome, quando, '%s su %s' % (intero(m['libere']), intero(m['totale']))])

    prime = [settimana_prima.get((st['nome'], (d - 7 * UN_GIORNO).isoformat())) for st in mostrate]
    for st, prima in zip(mostrate, prime):
        riga(st['nome'], st['appuntamenti'], prima)
        prossima(st['nome'], st['da_confermare'], st['mezze_prossime'])
    a = {s: sum(st['appuntamenti'][s] for st in mostrate) for s in STATI}
    prima = None if None in prime or spaiate([st['appuntamenti']['totale'] for st in mostrate], prime) else sum(prime)
    if len(mostrate) > 1:
        quando = {st['da_confermare']['giorno'] for st in mostrate}
        riga('Tutte insieme', a, prima)
        quanti = sum(st['da_confermare']['numero'] for st in mostrate)
        prossima('Tutte insieme', {'giorno': min(quando), 'numero': quanti} if len(quando) == 1 else None,
                 {c: sum(st['mezze_prossime'][c] for st in mostrate) for c in ('libere', 'totale')})
    frase = '%s %s, %s già %s.' % (intero(a['totale']), 'appuntamento' if a['totale'] == 1 else 'appuntamenti',
                                  intero(a['fatti']), 'fatto' if a['fatti'] == 1 else 'fatti')
    if prima is not None:
        frase += ' %s %s.' % (scorso.capitalize(), 'non ce n\'erano' if not prima else 'era 1' if prima == 1
                              else 'erano ' + intero(prima))
    c = conf(a['totale'], prima)
    c = [] if c == '—' else ['%ssu %s %s' % (c.rsplit(' ', 1)[0], scorso, c.rsplit(' ', 1)[1])]
    detti = 'appuntamento oggi' if a['totale'] == 1 else 'appuntamenti oggi'
    chi = 'Tutte le strutture' if len(mostrate) > 1 else mostrate[0]['nome']
    teste = [['Struttura', 'Oggi', 'su ' + scorso, scorso.capitalize(), 'Fatti', 'Da fare', 'Da segnare', 'Non presentati',
              'Disdetti'], ['Struttura', 'Da confermare', 'Mezze giornate senza medico']]
    return {'sopra': 'Oggi · ' + chi, 'frase': frase, 'oggi': righe, 'prossimi': prossimi, 'teste': teste,
            'titolo': '%s %d %s %d' % (GIORNI[d.weekday()].capitalize(), d.day, NOMI_MESI[d.month - 1], d.year),
            'striscia': [['totale', intero(a['totale']), detti, c],
                         ['fatti', intero(a['fatti']), 'fatti', []], ['da_fare', intero(a['da_fare']), 'da fare', []],
                         ['da_segnare', intero(a['da_segnare']), 'da segnare', []],
                         ['altri', intero(a['non_presentati'] + a['disdetti']), 'disdetti o non presentati', []]]}


def controlla_oggi(pg, dati, storico, prova, i=0, stretta=False):
    """La vista Oggi (gia' scelta, con la voce n. i delle strutture) come la calcola la prova; stretta: sul telefono la
    tabella ha solo oggi, la crescita, i fatti e quelli da fare. Da' quello che si vede."""
    v, attesa = pg.evaluate(LEGGI), attesa_oggi(dati, storico, i)
    if stretta:
        attesa['oggi'] = [[r[c] for c in (0, 1, 2, 4, 5)] for r in attesa['oggi']]
        attesa['teste'][0] = [attesa['teste'][0][c] for c in (0, 1, 2, 4, 5)]
    diversi = {c: (v[c], x) for c, x in attesa.items() if v[c] != x}
    # la barra accanto ai fatti di ogni struttura e' piena quanto la loro parte; sul telefono non c'e'
    stati = [st['appuntamenti'] for st in ([dati['strutture'][i - 1]] if i else dati['strutture'])]
    parti = [] if stretta else [100 * a['fatti'] / a['totale'] for a in stati if a['totale']]
    if len(v['barre']) != len(parti) or any(abs(b - x) > .1 for b, x in zip(v['barre'], parti)):
        diversi['barre'] = v['barre'], parti
    ok('%s: titolo, frase, striscia e tabelle con i numeri dei dati' % prova, not diversi, diversi)
    return v


DOMANI, DOPODOMANI, IERI = OGGI + UN_GIORNO, OGGI + 2 * UN_GIORNO, OGGI - UN_GIORNO
# i numeri dello schizzo del progetto (6.7): il gruppo fa 32 appuntamenti e 12 mezze giornate senza medico su 60
NORD = struttura('Centro Nord', (8, 1, 1, 0, 4), (DOMANI, 9), (5, 24))
SUD = struttura('Centro Sud', (6, 0, 2, 1, 9), (DOMANI, 5), (7, 36))
MARE = struttura('Poliambulatorio Mare', (2, 0, 0, 0, 1), (None, 0), (1, 8))     # nessun giorno da confermare

# Lo storico inventato senza confronti e' di giovedi' 10/12/2026: ci sono tutti e quattro i periodi, e le date non
# cambiano con il giorno della prova. Ogni struttura: il nome; i giorni con qualcosa, {data: ((fatti, non presentati,
# disdetti, da segnare, da fare), (pagamenti, centesimi, modo di pagamento))}; i minuti e le mezze giornate dei periodi
# (e della sua unica stanza); gli interventi di sala nei cinque stati.
QUANDO = {'settimana': ('2026-12-07', '2026-12-09'), 'settimana_scorsa': ('2026-11-30', '2026-12-06'),
          'mese': ('2026-12-01', '2026-12-09'), 'mese_scorso': ('2026-11-01', '2026-11-30')}
NORD_STORICO = ('Centro Nord', {'2026-11-20': ((3, 0, 1, 2, 0), (1, 2500, 'bonifico')),
                                '2026-12-02': ((1, 0, 0, 0, 0), (2, 8077, 'pos')),
                                '2026-12-08': ((15, 1, 0, 0, 0), (1, 12000, 'contanti'))},
                {'minuti_turno': 1200, 'minuti_occupati': 455, 'mezze': 10, 'libere': 3}, (1, 0, 0, 0, 0))
# occupazione_zero: Centro Sud ha 0 minuti di turno, nella struttura e nella stanza
SUD_STORICO = ('Centro Sud', {'2026-12-09': ((3, 3, 0, 0, 0), (0, 0, 'contanti'))},
               {'minuti_turno': 0, 'minuti_occupati': 0, 'mezze': 4, 'libere': 4}, (1, 0, 1, 0, 0))


def senza_incassi(x):
    """Lo storico della Direzione come lo vede il Reparto: una copia senza gli incassi."""
    if isinstance(x, dict):
        return {k: 'reparto' if k == 'pubblico' else senza_incassi(v) for k, v in x.items()
                if k not in ('incassi', 'incassi_metodo', 'incassato')}
    return [senza_incassi(y) for y in x] if isinstance(x, list) else x


def inventato(pubblico, *strutture, creato='2026-12-10T06:00', prossimo=None):
    """Lo storico inventato per pubblico: i giorni dal 1/11 a ieri (il 9/12), i periodi di QUANDO sommando i giorni."""
    tutti = [(date(2026, 11, 1) + timedelta(days=n)).isoformat() for n in range(39)]
    uscita = []
    for nome, qualcosa, occupazione, interventi in strutture:
        giorni, modo = [], {}
        for d in tutti:
            stati, (numero, cent, metodo) = qualcosa.get(d, ((0,) * 5, (0, 0, 'contanti')))
            giorni.append({'data': d, 'appuntamenti': dict(zip(STATI, (sum(stati),) + stati)),
                           'incassi': {'numero': numero, 'cent': cent}})
            modo[d] = metodo
        periodi = {}
        for k, (da, a) in QUANDO.items():
            nel = [g for g in giorni if da <= g['data'] <= a]
            app = {s: sum(g['appuntamenti'][s] for g in nel) for s in STATI}
            metodi = {m: {'numero': 0, 'cent': 0} for m in METODI}
            for g in nel:
                for c in ('numero', 'cent'):
                    metodi[modo[g['data']]][c] += g['incassi'][c]
            periodi[k] = dict(da=da, a=a, giorni_aperti=len(nel), appuntamenti=app,
                              stanze=[dict(nome='Stanza 1', appuntamenti=app, **occupazione)],
                              interventi=dict(zip(STATI, (sum(interventi),) + interventi)), incassi_metodo=metodi,
                              **occupazione)
        uscita.append({'nome': nome, 'giorni': giorni, 'periodi': periodi, 'mesi': [], 'settimane': []})
    p = {'formato': 1, 'tipo': 'storico', 'pubblico': 'direzione', 'creato': creato, 'prossimo': prossimo,
         'strutture': uscita}
    # una copia vera: le stanze non dividono i numeri col periodo
    return json.loads(json.dumps(senza_incassi(p) if pubblico == 'reparto' else p))


# ----------------------------------------------------------- gli storici inventati con i confronti, giorno per giorno
VENERDI = date(2026, 12, 18)                                        # il giorno della pagina di prova approvata
VOCI_GIORNO = ('aperto', 'fatti', 'non_presentati', 'disdetti', 'da_segnare', 'turno', 'occupati', 'mezze', 'libere',
               'interventi', 'pagamenti', 'cent')
CHIUSO = dict.fromkeys(VOCI_GIORNO, 0)


def alle(d, ora=9, minuto=31):
    """Un momento del giorno d, scritto in UTC: d'inverno le 9:31 sono le 10:31 italiane."""
    return datetime(d.year, d.month, d.day, ora, minuto, tzinfo=timezone.utc)


def uguale(d, **cambi):
    """Una giornata sempre uguale: 10 visite e 1.000 euro ogni giorno, chiuso la domenica."""
    if d.weekday() == 6:
        return dict(CHIUSO)
    return dict(dict(CHIUSO, aperto=1, fatti=10, non_presentati=1, turno=960, occupati=480, mezze=4, libere=1, pagamenti=10,
                     cent=100000), **cambi)


def vuota(d):
    """Una giornata di una struttura che non usa il programma: aperta, e senza niente."""
    return uguale(d, fatti=0, non_presentati=0, turno=0, occupati=0, libere=4, pagamenti=0, cent=None)


def varia(i, d):
    """Una giornata della struttura n. i, che cambia da un giorno all'altro ma e' sempre quella: da un anno all'altro le
    visite della prima crescono, quelle della seconda calano, quelle della terza restano quasi uguali."""
    caso = (d.toordinal() * 7 + i * 5) % 11
    fatti = 40 + 10 * i + caso + (d.year - 2026) * (6, -5, 0)[i % 3]
    return uguale(d, fatti=fatti, non_presentati=caso % 4, disdetti=caso % 3, occupati=500 + 30 * caso, libere=caso % 3,
                  interventi=caso % 2, pagamenti=fatti, cent=fatti * (9150 + 7 * caso))


def fine_mese(d):
    return (d.replace(day=28) + 4 * UN_GIORNO).replace(day=1) - UN_GIORNO


def mesi_prima(d, n):
    """Lo stesso giorno di n mesi prima o, se quel mese e' piu' corto, il suo ultimo."""
    primo = d.replace(day=1)
    for _ in range(n):
        primo = (primo - UN_GIORNO).replace(day=1)
    return min(primo + (d.day - 1) * UN_GIORNO, fine_mese(primo))


def date_dei_periodi(oggi):
    """I periodi di oggi come li fa il programma, {nome: [(da, a), quelli del periodo prima, quelli di un anno fa]}: di
    lunedi' senza la settimana, il primo senza il mese."""
    ieri, lunedi, primo = oggi - UN_GIORNO, oggi - oggi.weekday() * UN_GIORNO, oggi.replace(day=1)
    v = {'settimana': (lunedi, ieri), 'settimana_scorsa': (lunedi - 7 * UN_GIORNO, lunedi - UN_GIORNO),
         'mese': (primo, ieri), 'mese_scorso': (mesi_prima(primo, 1), primo - UN_GIORNO)}
    uscita = {}
    for k, (da, a) in v.items():
        if da <= a:
            uscita[k] = [(da, a)] + (
                [(da - n * UN_GIORNO, a - n * UN_GIORNO) for n in (7, 364)] if k.startswith('settimana') else
                [(mesi_prima(da, n), fine_mese(mesi_prima(da, n)) if k == 'mese_scorso' else mesi_prima(a, n))
                 for n in (1, 12)])
    return uscita


def storico_di(oggi, strutture, pubblico='direzione', inizio={}):
    """Lo storico del giorno oggi, fatto dai giorni come lo fa il programma: i periodi con i confronti, 26 mesi e 13
    settimane. strutture: {nome: di}, dove di(data) da' la giornata, o None prima che la struttura usasse il programma;
    con cent None la cassa non si usava ancora. Una struttura comincia dal primo appuntamento, o da inizio[nome] se il
    programma prende quelli di prima per prove; se non ne ha mai avuti non ha ne' mesi, ne' settimane, ne' confronti."""
    uscita = []
    for nome, di in strutture.items():
        giorni, d = {}, mesi_prima(oggi.replace(day=1), 25)
        while d < oggi:
            giorni[d] = di(d) or vuota(d)
            d += UN_GIORNO
        dal = inizio.get(nome) or min((d for d, g in giorni.items() if any(
            g[c] for c in ('fatti', 'non_presentati', 'disdetti', 'da_segnare'))), default=None)
        cassa = max((d for d, g in giorni.items() if g['aperto'] and g['cent'] is None), default=date.min) + UN_GIORNO

        def aperti(da, a):
            return [d for d, g in giorni.items() if da <= d <= a and g['aperto']]

        def coperto(da, a, quando):     # cominciato al piu' tardi il primo giorno aperto; se e' tutto chiuso no
            return quando is not None and quando <= (aperti(da, a) or [date.min])[0]

        def somma(da, a, mese=False):
            nel = [g for d, g in giorni.items() if da <= d <= a]
            s = {c: sum(g[c] or 0 for g in nel) for c in VOCI_GIORNO}
            stati = [s[c] for c in ('fatti', 'non_presentati', 'disdetti', 'da_segnare')] + [0]
            app = dict(zip(STATI, [sum(stati)] + stati))
            x = dict(da=da.isoformat(), a=a.isoformat(), giorni_aperti=s['aperto'], appuntamenti=app,
                     minuti_turno=s['turno'], minuti_occupati=s['occupati'])
            if coperto(da, a, cassa):
                x['incassato'] = {'numero': s['pagamenti'], 'cent': s['cent']}
            if not mese:
                occupazione = dict(minuti_turno=s['turno'], minuti_occupati=s['occupati'], mezze=s['mezze'],
                                   libere=s['libere'])
                x.update(occupazione, stanze=[dict(nome='Stanza 1', appuntamenti=app, **occupazione)],
                         interventi=dict(dict.fromkeys(STATI, 0), totale=s['interventi'], fatti=s['interventi']))
            return x, s

        periodi = {}
        for k, (quando, *basi) in date_dei_periodi(oggi).items():
            x, s = somma(*quando)
            x.pop('incassato', None)
            x['incassi_metodo'] = dict({m: {'numero': 0, 'cent': 0} for m in METODI},
                                       pos={'numero': s['pagamenti'], 'cent': s['cent']})
            for base, date_base in zip(('prima', 'anno'), basi):
                if coperto(*date_base, dal):
                    x[base] = somma(*date_base)[0]
            periodi[k] = x
        mesi, settimane, ieri = [], [], oggi - UN_GIORNO
        for n in range(25, -1, -1):
            da = mesi_prima(oggi.replace(day=1), n)
            a = min(fine_mese(da), ieri)
            if dal and max(da, dal) <= a:
                mesi.append(somma(dal if aperti(da, a) and not coperto(da, a, dal) else da, a, True)[0])
        for n in range(12, -1, -1):
            da = ieri - (ieri.weekday() + 7 * n) * UN_GIORNO
            a = min(da + 6 * UN_GIORNO, ieri)
            if dal and dal <= (aperti(da, a) or [da])[0]:
                settimane.append(somma(da, a, True)[0])
        uscita.append({'nome': nome, 'periodi': periodi, 'mesi': mesi, 'settimane': settimane, 'giorni': [
            {'data': d.isoformat(), 'appuntamenti': somma(d, d, True)[0]['appuntamenti'],
             'incassi': {'numero': g['pagamenti'], 'cent': g['cent'] or 0}}
            for d, g in giorni.items() if d >= mesi_prima(oggi.replace(day=1), 1)]})
    p = {'formato': 1, 'tipo': 'storico', 'pubblico': 'direzione', 'creato': oggi.isoformat() + 'T06:00',
         'prossimo': None, 'strutture': uscita}
    return json.loads(json.dumps(senza_incassi(p) if pubblico == 'reparto' else p))


def oggi_di(d, storico, **cambi):
    """Il pacchetto «oggi» del giorno d per le strutture di storico; cambi: {nome: (fatti, non presentati, …)}."""
    return pacchetto(*[struttura(st['nome'], cambi.get(st['nome'], (12 + i, 1, 2, 0, 63 - 9 * i)),
                                 (d + UN_GIORNO, 9 - i), (12 - i, 70 - 5 * i), d)
                       for i, st in enumerate(storico['strutture'])], creato=d.isoformat() + 'T10:31')


TRE = {'Centro Nord': functools.partial(varia, 0), 'Centro Sud': functools.partial(varia, 1),
       'Poliambulatorio Mare': functools.partial(varia, 2)}


def contesto(br, **altro):
    """Un browser pulito, in un fuso lontano (UTC+14): con l'ora del dispositivo invece di quella italiana i giorni non
    tornerebbero. Chiede meno movimento, cosi' ogni prova legge subito i numeri finali; quelle del movimento no."""
    return br.new_context(**dict(dict(viewport={'width': 1366, 'height': 820}, locale='it-IT', reduced_motion='reduce',
                                      timezone_id='Pacific/Kiritimati'), **altro))


def nuova(br, err, quando=alle(VENERDI), larga=1440, alta=900, **altro):
    """Una pagina nuova con l'orologio fermo a quando: sotto gli 820 px un telefono vero, con il tocco e senza un posto
    per la barra di scorrimento."""
    if larga < 820:
        altro.update(is_mobile=True, has_touch=True)
    pg = contesto(br, viewport={'width': larga, 'height': alta}, **altro).new_page()
    segui(pg, err, [])
    pg.clock.set_fixed_time(quando)
    return pg


def con_storico(br, err, storico, dopo='', oggi=None, **altro):
    """La pagina aperta con questo storico, nel suo giorno, e con «oggi» delle stesse strutture (o quello dato)."""
    d = date.fromisoformat(storico['creato'][:10])
    pg = nuova(br, err, altro.pop('quando', alle(d)), **altro)
    servi(pg, storico, 'storico-%s.json' % storico['pubblico'])
    servi(pg, oggi or oggi_di(d, storico))
    apri(pg, PAGINA + (dopo or ('?pubblico=reparto' if storico['pubblico'] == 'reparto' else '')))
    return pg


# ----------------------------------- le schede sotto la crescita: mesi, giorni, altri numeri, modi di pagamento, stanze
# Ogni scheda, per id (None se non c'e'): il testo sotto il titolo, le note, le tabelle riga per riga con la loro testa
# (dopo il testo di una cella il colore della sua crescita, o quello della casella di un giorno, da n0 a n4) e quanto
# sono piene le barre
CARTE = """() => Object.fromEntries(['mesi', 'giorni', 'altri', 'pagati', 'stanze'].map(id => {
    const s = document.getElementById(id);
    const cella = e => [e.textContent, ...[...e.querySelectorAll('.c, td > [class^=n]')].map(x =>
        x.className.split(' ').find(t => /^(bene|male|poco|n[0-4])$/.test(t)))].join(' ');
    return [id, s && {sotto: s.querySelector('.testa p').textContent,
        note: [...s.querySelectorAll('.nota')].map(x => x.textContent),
        tabelle: [...s.querySelectorAll('table')].map(t => [...t.rows].map(r => [...r.cells].map(cella))),
        barre: [...s.querySelectorAll('.barra')].map(b =>
            100 * b.firstChild.getBoundingClientRect().width / b.getBoundingClientRect().width)}];
}))"""
CARTE_ID = ('mesi', 'giorni', 'altri', 'pagati', 'stanze')
METODI_DETTI = dict(zip(METODI, ('Contanti', 'POS / carta', 'Bonifico', 'Assegno', 'Altro')))


def carta(sotto, tabelle, note=(), barre=()):
    return {'sotto': sotto, 'note': list(note), 'tabelle': tabelle, 'barre': [float(b) for b in barre]}


def leggi_carta(pg, c):
    """La scheda c come la da' CARTE, o una vuota se nella pagina non c'e'."""
    return pg.evaluate(CARTE)[c] or carta(None, [[[]], [[]]])


def in_pillola(c, senza_punti=0):
    """Una crescita() come si legge in una cella, con il suo colore; «—» se non c'e'."""
    return '%s %s' % (c[senza_punti], c[3]) if c else '—'


def in_euro(cent, pagamenti):
    """I centesimi per intero, e sotto in quanti pagamenti: «1.234,50 €12 pagamenti»; «—» se sono troppi per essere
    esatti."""
    return '%s%s %s' % ('—' if cent > 2 ** 46 * 100 else '%s,%02d €' % (intero(cent // 100), cent % 100),
                        intero(pagamenti), 'pagamento' if pagamenti == 1 else 'pagamenti')


def attesa_mesi(quali, pubblico, chi, stretta):
    """«Mese per mese» delle strutture quali, sommate: gli ultimi 13 mesi, dal piu' nuovo, o None senza mesi. Quello in
    corso e quello scorso, che sono anche dei periodi, hanno i numeri e i confronti della striscia (nel_mese). Gli altri
    si confrontano, se sono interi, con quello prima e con lo stesso di un anno prima. Una che in un mese non ha aperto
    in quel mese non c'e', se le altre hanno aperto."""
    blocchi = {m: {st['nome']: x for st in quali for x in st['mesi'] if x['da'][:7] == m}
               for m in sorted({x['da'][:7] for st in quali for x in st['mesi']})}
    mesi = list(blocchi)
    if not mesi:
        return None
    somme = {m: sommati(v) for m, v in blocchi.items()}
    fine = date.fromisoformat(somme[mesi[-1]]['a'])
    in_corso = fine != fine_mese(fine)
    periodi = {g['ora']['da'][:7]: g for g in (nel_mese(quali, k) for k in ('mese', 'mese_scorso')) if g}
    in_riga = {m: periodi[m]['ora'] if m in periodi else somme[m] for m in mesi}

    def di_prima(m, quanti):
        if m in periodi:
            return periodi[m]['prima' if quanti == 1 else 'anno']
        altro = blocchi.get(mesi_prima(date.fromisoformat(m + '-01'), quanti).isoformat()[:7], {})
        return confronto(blocchi[m], altro) if all(
            x['da'][8:] == '01' and x['a'] == fine_mese(date.fromisoformat(x['a'])).isoformat()
            for v in (blocchi[m], altro) for x in v.values() if x['giorni_aperti']) else None

    def nome(m):
        return NOMI_MESI[int(m[5:]) - 1].capitalize() + ('' if m[:4] == str(fine.year) else ' ' + m[:4])

    misure = ('visite', 'incasso' if pubblico == 'direzione' else 'occupazione_perc')
    dal = {m: x['da'] for m, x in somme.items()}
    righe = []
    for m in mesi[:-14:-1]:
        ora = dict(valori(in_riga[m]), dal=int(in_riga[m]['da'][8:]))
        righe.append((m, ora, *[{k: crescita(ora, valori(di_prima(m, n)), k) for k in misure} for n in (1, 12)]))
    con_anno = [k for k in misure if any(anno[k] for _, _, _, anno in righe) and not stretta]
    if stretta:
        tabella = [['Mese'] + [MISURE[k][0] for k in misure]] + [
            [nome(m) + ('chiuso' if not ora['giorni'] else
                        ('solo il 1°' if fine.day == 1 else 'fino ' + articolo('a', fine.day))
                        if in_corso and m == mesi[-1] else articolo('da', ora['dal']) if ora['dal'] > 1
                        else '1 giorno aperto' if ora['giorni'] == 1 else '%d giorni aperti' % ora['giorni'])]
            + [scritto(ora[k], k) + in_pillola(prima[k]) for k in misure] for m, ora, prima, _ in righe]
    else:       # «punti» sta nella testa, non in ogni riga
        punti = {k: 'punti ' * k.endswith('_perc') for k in misure}
        tabella = [['Mese', 'Giorni aperti'] + [x for k in misure for x in (
            [MISURE[k][0], punti[k] + 'sul mese prima'] + [punti[k] + ANNO] * (k in con_anno))]] + [
            [nome(m), str(ora['giorni'] or 'chiuso')] + [x for k in misure for x in (
                [scritto(ora[k], k), in_pillola(prima[k], 1)] + [in_pillola(anno[k], 1)] * (k in con_anno))]
            for m, ora, prima, anno in righe]
    frasi = []
    if in_corso:
        frasi.append(nome(mesi[-1]) + ' non è finito' + (
            ': è confrontato con %s degli altri mesi.' % ('il primo giorno' if fine.day == 1
                                                         else 'i primi %d giorni' % fine.day)
            if di_prima(mesi[-1], 1) or di_prima(mesi[-1], 12) else '.'))
    guardati = mesi[-25 if con_anno else -14:]      # quelli in tabella e quelli con cui si confrontano
    primo = guardati[0]
    if dal[primo][8:] != '01':
        frasi.append('%s comincia %s: non si confronta con un mese intero.'
                     % (nome(primo), articolo('da', int(dal[primo][8:]))))
    manca = []
    for st in quali:
        inizio = min((x['da'] for x in st['mesi']), default='')
        if inizio > dal[primo]:
            d = date.fromisoformat(inizio)
            manca.append('%s ha numeri %s %s %d' % (st['nome'], articolo('da', d.day), NOMI_MESI[d.month - 1], d.year))
        # la prima riga con i suoi incassi: un mese che li ha, o quello di un giorno di cui si sanno. Si dice se viene
        # dopo il suo primo mese, e prima ce n'erano gia' di un'altra
        soldi = min([x['da'][:7] for x in st['mesi'] if 'incassato' in x] + [
            d.isoformat()[:7] for d in (incassi_saputi(st) if pubblico == 'direzione' else ())], default='')
        if soldi > inizio[:7] and any(valori(in_riga[m])['incasso'] is not None for m in guardati if m < soldi):
            manca.append('%s ha gli incassi da %s %s' % (st['nome'], NOMI_MESI[int(soldi[5:]) - 1], soldi[:4]))
        chiusi = [nome(m).lower() for m in guardati if st['nome'] in blocchi[m]
                  and st['nome'] not in lavorano(blocchi[m]) != set()]
        if chiusi:
            manca.append('%s non ha aperto in %s' % (st['nome'], ' e in '.join(chiusi)))
    if manca:
        frasi.append('Un mese si confronta solo con le stesse strutture: %s.' % ', '.join(manca))
    if stretta:
        frasi.append('Sotto ogni numero, la crescita sul mese prima.')
    return carta('Visite e %s di %s' % (MISURE[misure[1]][0].lower(), chi or 'tutte le strutture'), [tabella],
                 [' '.join(frasi)] if frasi else [])


def attesa_giorni(quali, pubblico, x=None):
    """«Giorno per giorno» delle strutture quali, sommate: le visite delle ultime 7 settimane e, con x (il periodo), i
    numeri di ogni suo giorno, dal piu' nuovo. Di ognuna ogni giorno da quando ha cominciato e, prima, quelli che hanno
    un appuntamento o un pagamento. Gli incassi di un giorno sono di chi li segnava, «—» se nessuna. None se non c'e'
    niente."""
    per = {}
    for st in quali:
        for g in st['giorni']:
            if g['appuntamenti']['totale'] or 'incassi' in g and g['incassi']['numero'] \
                    or any(m['da'] <= g['data'] for m in st['mesi']):
                per.setdefault(date.fromisoformat(g['data']), {})[st['nome']] = g
    visite = {d: sum(g['appuntamenti']['fatti'] for g in v.values()) for d, v in per.items()}
    # non si mostra la settimana cominciata prima dei giorni del pacchetto, che e' solo un pezzo, ne' una di cui c'e'
    # solo una domenica senza visite
    primo = date.fromisoformat(min(g['data'] for st in quali for g in st['giorni']))
    lunedi = sorted({d - d.weekday() * UN_GIORNO for d in visite if d.weekday() < 6 or visite[d]})
    lunedi = [d for d in lunedi if d >= primo][:-8:-1]
    settimane = [[visite.get(d + n * UN_GIORNO) for n in range(7)] for d in lunedi]
    colonne, massimo = 6 + any(s[6] for s in settimane), max((n or 0 for s in settimane for n in s), default=0)

    def casella(n):
        return '' if n is None else '– n0' if not n else '%s n%d' % (
            intero(n), min(4, 1 + floor(Fraction(3999, 1000) * n / massimo)))

    tabelle = [[['dal'] + [g[:3] for g in GIORNI[:colonne]] + ['totale']] + [
        ['%d %s' % (d.day, NOMI_MESI[d.month - 1][:3])] + [casella(n) for n in s[:colonne]]
        + [intero(sum(n or 0 for n in s))] for d, s in zip(lunedi, settimane)]] if lunedi else []
    ogni = []
    for d in sorted(per, reverse=True):
        if x and x['da'] <= d.isoformat() <= x['a']:
            ogni.append(['%s %d/%d' % (GIORNI[d.weekday()][:3], d.day, d.month), intero(visite[d]),
                         intero(sum(g['appuntamenti']['non_presentati'] for g in per[d].values()))])
            if pubblico == 'direzione':
                soldi = [per[d][st['nome']]['incassi'] for st in quali
                         if st['nome'] in per[d] and d in incassi_saputi(st)]
                ogni[-1].append(in_euro(*[sum(s[c] for s in soldi) for c in ('cent', 'numero')]) if soldi else '—')
    if ogni:
        tabelle.append([['Giorno', 'Visite', 'Non presentati'] + ['Incassato'] * (pubblico == 'direzione')] + ogni)
    return carta('Le visite, settimana per settimana', tabelle, ['I numeri di ogni giorno'] * bool(ogni)) if tabelle \
        else None


def attesa_altri(g, k):
    """«Altri numeri» di g, il gruppo() del periodo k."""
    basi = [b for b in ('prima', 'anno') if g[b]]
    ora, confronti = valori(g['ora']), {b: valori(g[b]) for b in basi}
    testa = ['Che cosa', 'adesso'] + [su(k, g[b]) if b == 'prima' else ANNO for b in basi]
    return carta(tratto(g['ora']), [[testa] + [
        [nome, intero(ora[c])] + [in_pillola(crescita(ora, confronti[b], c)) for b in basi]
        for c, nome in (('interventi', 'Interventi di sala'), ('mezze_senza_medico', 'Mezze giornate senza medico'),
                        ('disdetti', 'Disdetti'))]])


def attesa_pagati(xs):
    """«Come hanno pagato» di xs, i blocchi del periodo di ogni struttura (solo la Direzione)."""
    n, cent = [{m: sum(x['incassi_metodo'][m][c] for x in xs if 'incassi_metodo' in x) for m in METODI}
               for c in ('numero', 'cent')]
    usati, tutto = [m for m in METODI if n[m]], sum(cent.values())
    if not usati:
        return carta(tratto(xs[0]), [], ['nessun pagamento nel periodo'])
    parti = [percento(cent[m], tutto if tutto <= 2 ** 46 * 100 else 0) for m in usati]
    return carta(tratto(xs[0]), [[['Modo di pagamento', 'Incassato', 'Parte del totale']] + [
        [METODI_DETTI[m], in_euro(cent[m], n[m]), scritto(p, 'parte_perc')] for m, p in zip(usati, parti)]
        + [['Totale', in_euro(tutto, sum(n.values())), '']]], barre=[p for p in parti if p is not None])


def attesa_stanze(quali, k, chi, stretta):
    """«Le stanze» del periodo k, una per una: con chi None quelle di ogni struttura sotto il suo nome. None senza
    stanze."""
    def di(x, nome):            # i numeri di una stanza nel blocco x; None se li' non c'era
        trovate = [valori(dict(s, giorni_aperti=x['giorni_aperti'])) for s in (x or {'stanze': []})['stanze']
                   if s['nome'] == nome]
        return trovate[0] if trovate else None

    righe = [(st['nome'], s, di(x, s['nome']), {b: di(x.get(b), s['nome']) for b in ('prima', 'anno')})
             for st in quali for x in [del_periodo(st, k)] for s in x['stanze']]
    if not righe:
        return None
    x = quali[0]['periodi'][k]
    nomi = {'anno': ANNO, **{'prima': su(k, y['prima']) for y in [st['periodi'][k] for st in quali] if 'prima' in y}}
    basi = [b for b in ('prima', 'anno') if any(r[3][b] for r in righe)]
    tabella, sotto = [], ''
    if stretta:
        tabella.append(['Stanza', 'Visite', 'Occupazione'])
        sotto = '; sotto, la crescita ' + nomi[basi[-1]] if basi else ''
    else:
        tabella.append(['Stanza', 'Visite'] + [nomi[b] for b in basi] + ['Occupazione'] + [nomi[b] for b in basi]
                       + ['Mezze giornate senza medico'])
    di_chi = chi
    for struttura_, s, ora, prima in righe:
        if di_chi != struttura_ and chi is None:
            tabella.append([struttura_])
            di_chi = struttura_
        celle = [[scritto(ora[m], m)] + [in_pillola(crescita(ora, prima[b], m)) for b in basi]
                 for m in ('visite', 'occupazione_perc')]
        tabella.append([s['nome']] + ([c[0] + (c[-1] if basi else '') for c in celle] if stretta
                                      else celle[0] + celle[1] + ['%d su %d' % (s['libere'], s['mezze'])]))
    return carta('%s, quante visite e quanto sono state occupate%s' % (tratto(x), sotto), [tabella], barre=[
        ora['occupazione_perc'] for _, _, ora, _ in righe if ora['occupazione_perc'] is not None and not stretta])


def attesa_carte(storico, k, i=0, stretta=False):
    """Le schede sotto la crescita nella vista del periodo k (None: Oggi), per la voce n. i del menu (0: tutte). I mesi
    e i giorni sono di tutte, le altre di chi in quel periodo c'e'."""
    quali, pubblico = [storico['strutture'][i - 1]] if i else storico['strutture'], storico['pubblico']
    chi = quali[0]['nome'] if len(quali) == 1 else None
    attese = dict.fromkeys(CARTE_ID)
    con = [st for st in quali if k and del_periodo(st, k)]
    if k is None:
        attese['giorni'] = attesa_giorni(quali, pubblico)
    elif con:
        xs = [del_periodo(st, k) for st in con]
        attese.update(mesi=attesa_mesi(quali, pubblico, chi, stretta), giorni=attesa_giorni(quali, pubblico, xs[0]),
                      altri=attesa_altri(gruppo(quali, k), k), stanze=attesa_stanze(con, k, chi, stretta),
                      pagati=attesa_pagati(xs) if pubblico == 'direzione' else None)
    return attese


def diverse(viste, attese):
    """Le schede che non sono come le calcola la prova, {id: [quello che si vede, quello che si aspetta]}: solo le parti
    e le righe diverse."""
    uscita = {}
    for c, attesa in attese.items():
        vista = viste[c]
        if vista and attesa and len(vista['barre']) == len(attesa['barre']) and all(
                abs(a - b) < .1 for a, b in zip(vista['barre'], attesa['barre'])):
            vista = dict(vista, barre=attesa['barre'])
        if vista != attesa:
            uscita[c] = [vista, attesa] if not (vista and attesa) else {
                p: [vista[p], attesa[p]] if p != 'tabelle' else [
                    (a, b) for t, u in zip(vista[p], attesa[p]) for a, b in zip(t, u) if a != b][:3] or (
                    [[len(t) for t in x[p]] for x in (vista, attesa)])
                for p in attesa if vista[p] != attesa[p]}
    return uscita


def non_torna(viste, striscia, mese):
    """Quello che nella pagina non torna da se', senza guardare i dati: i numeri di ogni giorno sommano a quelli della
    striscia, e nei mesi la riga mese (il suo nome, o None) ha gli stessi numeri."""
    numeri = {MISURE[x[0]][0]: x[1] for x in striscia}
    ogni = [r for t in viste['giorni']['tabelle'] if t[0][0] == 'Giorno' for r in t[1:]] if viste['giorni'] else []
    soldi = [int(re.sub(r'\D', '', r[3].split('€')[0])) for r in ogni if r[3:] not in ([], ['—'])]
    somma = {'Visite': intero(sum(int(r[1].replace('.', '')) for r in ogni)),
             'Incassi': scritto(sum(soldi) if soldi else None, 'incasso')}
    testa, *righe = viste['mesi']['tabelle'][0] if viste['mesi'] else [[]]
    letti = [('giorni', somma)] + [('mesi', dict(zip(testa, r))) for r in righe if r[0] == mese]
    return [(c, x, numeri) for c, x in letti if any(x.get(m, n) != n for m, n in numeri.items())]


def con_stanze(storico):
    """Lo stesso storico con tre stanze per struttura al posto di una, divise in modo diverso nel periodo e nei
    confronti, e gli incassi in piu' modi di pagamento. La «Stanza 10» di Centro Sud nei confronti non c'era, la
    «Stanza 2» di Poliambulatorio Mare non ha turni."""
    s = json.loads(json.dumps(storico))

    def dividi(n, quote):
        parti = [n * q // 100 for q in quote[:-1]]
        return parti + [n - sum(parti)]

    for i, st in enumerate(s['strutture']):
        for x in st['periodi'].values():
            for y, quote in ((x, (50, 30, 20)), (x.get('prima'), (45, 40, 15)), (x.get('anno'), (55, 20, 25))):
                if y is None:
                    continue
                nomi = ['Stanza 1', 'Stanza 2', 'Stanza 10']
                if st['nome'] == 'Centro Sud' and y is not x:
                    nomi, quote = nomi[:2], (quote[0], 100 - quote[0])
                a = {c: dividi(y['appuntamenti'][c], quote) for c in STATI[1:]}
                o = {c: dividi(y[c], quote) for c in ('minuti_turno', 'minuti_occupati', 'mezze', 'libere')}
                y['stanze'] = [dict({c: v[n] for c, v in o.items()}, nome=nome, appuntamenti=dict(
                    {c: v[n] for c, v in a.items()}, totale=sum(v[n] for v in a.values())))
                    for n, nome in enumerate(nomi)]
                if st['nome'] == 'Poliambulatorio Mare':
                    y['stanze'][1].update(minuti_turno=0, minuti_occupati=0)
            if 'incassi_metodo' in x:
                modi = (('contanti', 'pos', 'bonifico'), METODI, ('pos', 'assegno'))[i % 3]
                quote = {3: (25, 60, 15), 5: (20, 40, 25, 10, 5), 2: (90, 10)}[len(modi)]
                tutto = {c: sum(m[c] for m in x['incassi_metodo'].values()) for c in ('numero', 'cent')}
                x['incassi_metodo'] = {m: {'numero': 0, 'cent': 0} for m in METODI}
                for c, n in tutto.items():
                    for m, parte in zip(modi, dividi(n, quote)):
                        x['incassi_metodo'][m][c] = parte
    return s


# ------------------------------------------------------------------------------- la linea della crescita e il movimento
# le misure: il titolo della linea, come il cartello chiama un valore, e se e' una media al giorno
LINEE = {'visite': ('Visite al giorno', 'visite al giorno', True), 'incasso': ('Incassi al giorno', 'al giorno', True),
         'non_presentati_perc': ('Non presentati', 'non presentati', False),
         'occupazione_perc': ('Stanze occupate', 'di stanze occupate', False)}
SENZA_PUNTI = 'Per questo periodo non ci sono ancora numeri.'
SENZA_SETTIMANE = 'La linea comincia con la prima settimana intera.'          # i numeri del periodo ci sono gia'
# La linea com'e' adesso: il titolo e la frase; ogni punto come lo dice il cartello, andandoci con le frecce (le sue
# righe, quello che sente chi ascolta, dov'e', i suoi due pallini); il punto e i due numeri in fondo; i nomi e gli anni
# sotto; le righe della scala; i punti da cui passano le due linee, un tratto alla volta; quali delle due, fra un punto
# e l'altro, vanno piu' in alto o piu' in basso di loro
LINEA = """() => {
    const l = document.querySelector('.linea');
    if (!l) return null;
    const tasto = key => l.dispatchEvent(new KeyboardEvent('keydown', {key, bubbles: true, cancelable: true}));
    const testi = e => [...e.children].map(x => x.textContent);
    const dove = e => e.style.transform.match(/-?[\\d.]+/g).map(Number);
    const colore = c => ['bene', 'male', 'poco'].filter(t => c.classList.contains(t)).join();
    const riga = e => (e.matches('.riga-crescita') ? [e.firstChild.textContent, colore(e.firstChild)]
        .concat(testi(e).slice(1)).join(' ') : e.matches('div') ? testi(e).join(' ') : e.textContent);
    const tratti = c => (l.querySelector('.tracce .' + c).getAttribute('d') || '').replaceAll('h0', '').split('M').slice(1)
        .map(t => t.split('C').map(n => n.split(',').slice(-2).map(Number)));
    const oltre = c => (l.querySelector('.tracce .' + c).getAttribute('d') || '').split('M').some(t => t.split('C')
        .map(n => n.split(',').map(Number)).some((n, i, pezzi) => i && [n[1], n[3]].some(y =>
            y < Math.min(n[5], pezzi[i - 1].at(-1)) - .01 || y > Math.max(n[5], pezzi[i - 1].at(-1)) + .01)));
    const testa = l.parentElement.querySelector('.testa'), punti = [], quanti = +l.getAttribute('aria-valuemax') + 1;
    tasto('Home');
    for (let i = 0; i < quanti; i++) {
        if (i) tasto('ArrowRight');
        punti.push([[...l.querySelectorAll('.cartello > *')].map(riga), l.getAttribute('aria-valuetext'),
            dove(l.querySelector('.mira'))[0], +l.getAttribute('aria-valuenow'),
            [...l.querySelectorAll('.segno')].filter(e => !e.hidden).map(e => [e.matches('.prima'), dove(e)])]);
    }
    tasto('Escape');
    const punto = l.querySelector('.punto:not(.segno)');
    return {punto: punto.hidden ? null : dove(punto), nomi: [...l.querySelectorAll('.assi > text')].map(x =>
            [+x.getAttribute('x'), +x.getAttribute('y'), x.textContent]),
        titolo: testa.querySelector('h2').textContent, frase: testa.querySelector('p').textContent, punti,
        fondo: [...l.querySelectorAll('.fine')].filter(e => !e.hidden).map(e => e.textContent),
        scala: [...l.querySelectorAll('.assi g line')].map(x => [+x.getAttribute('y1'), x.nextSibling.textContent]),
        ora: tratti('ora'), prima: tratti('prima'), oltre: ['ora', 'prima'].filter(oltre)};
}"""
# le linee piccole: di ognuna la struttura e i punti da cui passano le sue due linee
FILI = """() => [...document.querySelectorAll('#crescita svg.filo')].map(s => {
    const tratti = c => (s.querySelector('.' + c).getAttribute('d') || '').replaceAll('h0', '').split('M').slice(1)
        .map(t => t.split('C').map(n => n.split(',').slice(-2).map(Number)));
    return [s.closest('tr, section').querySelector('h2, .apri, th').firstChild.textContent, tratti('ora'), tratti('prima')];
})"""
# Le scritte della linea che si toccano fra loro, premendo i numeri uno a uno, con il cartello chiuso e aperto: il
# titolo e la frase sopra, riga per riga, la scala, i nomi sotto e i due numeri in fondo. Il cartello sta sopra il
# disegno: non deve toccare il titolo, la frase e i due numeri
SCONTRI = """() => [...document.querySelectorAll('#striscia button')].flatMap(premuto => {
    premuto.click();
    const l = document.querySelector('.linea'), scontri = [];
    const righe = e => {
        const r = document.createRange();
        r.selectNodeContents(e);
        return e.matches('.testa > *') ? [...r.getClientRects()] : [e.getBoundingClientRect()]; };
    for (const key of ['Escape', 'End']) {
        l.dispatchEvent(new KeyboardEvent('keydown', {key, bubbles: true, cancelable: true}));
        const pezzi = [...l.parentElement.querySelectorAll('.testa > *, .assi text, .fine, .segue .cartello')]
            .filter(e => !e.hidden && e.textContent && getComputedStyle(e).visibility === 'visible');
        pezzi.forEach((a, i) => pezzi.slice(i + 1).forEach(b => {
            if (a.matches('.assi text') && b.matches('.cartello')) return;
            for (const r of righe(a)) for (const s of righe(b)) {
                const largo = Math.min(r.right, s.right) - Math.max(r.left, s.left);
                const alto = Math.min(r.bottom, s.bottom) - Math.max(r.top, s.top);
                if (largo > .5 && alto > .5) {
                    scontri.push([premuto.dataset.misura, a.textContent.slice(-30), b.textContent.slice(0, 30),
                        Math.round(largo), Math.round(alto)]);
                }
            }
        }));
    }
    return scontri; })"""
# tutto quello che si vede nella vista, senza i numeri d'ordine dei pezzi e senza i segni di come ci si e' arrivati
VISTA = """() => {
    const v = document.querySelector('#vista').cloneNode(true);
    v.querySelectorAll('.luce').forEach(e => { e.style.transition = ''; });
    v.querySelectorAll('.tracce').forEach(e => e.classList.remove('scopri', 'compare'));
    v.querySelectorAll('.nuova').forEach(e => e.removeAttribute('class'));
    return v.innerHTML.replace(/ class=""/g, '').replace(/(sopra|sotto|velo|scheda)-\\d+/g, '$1');
}"""
# quello che si muove con il foglio di stile, senza i movimenti gia' finiti: 'animazione' o 'transizione', e di che cosa
MOSSI = """() => document.getAnimations().filter(a => a.playState !== 'finished').map(a =>
    [a.transitionProperty || a.animationName || 'codice', a.effect.target.className.baseVal || a.effect.target.className
        || a.effect.target.tagName, Boolean(a.effect.target.closest('.numeri'))])"""


def al_giorno(n, k):
    """Un valore della linea come si legge: «115», «9,6» sotto i 20, «10.240 €», «6,2%»."""
    if k != 'visite':
        return scritto(n, k)
    return intero(floor(n + Fraction(1, 2))) if n >= 20 else decimale(Decimal(floor(n * 10 + Fraction(1, 2))) / 10)


def a_settimane(storico, k):
    """Se la linea ha un punto per settimana: nelle viste della settimana, e finche' chi c'e' ha meno di sei mesi."""
    return k.startswith('settimana') or len({
        x['da'][:7] for st in storico['strutture'] if del_periodo(st, k) for x in st['mesi']}) < 6


def punti_attesi(storico, k, i=0):
    """I punti della linea nella vista del periodo k, calcolati qui dallo storico, per la voce n. i del menu (0: tutte):
    di ognuno (il nome, i nomi corti [su PC, sul telefono, un anno prima], il blocco, quello di un anno prima o None).
    Dove il punto e' anche un periodo, piu' d'una hanno i numeri della striscia; una da sola si conta da quando ha
    cominciato, e dalla striscia prende gli incassi se nel suo blocco non ci sono."""
    tutte = [st for st in storico['strutture'] if del_periodo(st, k)]
    quali, uscita = [storico['strutture'][i - 1]] if i else tutte, []
    fine = quali[0]['periodi'][k]['a']
    corto = lambda d: NOMI_MESI[int(d[5:7]) - 1][:3]                                            # noqa: E731
    striscia = {g['ora']['da'][:n]: g for conta, n, nomi in (
        (gruppo, 10, ('settimana', 'settimana_scorsa')), (nel_mese, 7, ('mese', 'mese_scorso')))
        for g in (conta(quali, c) for c in nomi) if g}

    def punto(g, blocchi):
        if g and len(quali) > 1:
            return g['ora']
        x, soldi = sommati(blocchi), g and valori(g['ora'])['incasso']
        return x if 'incassato' in x or soldi is None else dict(x, incassato={'cent': soldi})

    if a_settimane(storico, k):
        for lunedi in sorted({x['da'] for st in quali for x in st['settimane'] if x['a'] <= fine}):
            x = punto(striscia.get(lunedi),
                      {st['nome']: x for st in quali for x in st['settimane'] if x['da'] == lunedi})
            primo, ultimo = '%d %s' % (int(x['da'][8:]), corto(x['da'])), '%d %s' % (int(x['a'][8:]), corto(x['a']))
            su_pc = primo if x['da'] == x['a'] else '%s–%s' % (
                primo.split()[0] if corto(x['da']) == corto(x['a']) else primo, ultimo)
            uscita.append(('Settimana ' + tratto(x), [su_pc, primo, None], x, None))
        return uscita
    in_corso = gruppo(quali, 'mese')
    for m in sorted({x['da'][:7] for st in quali for x in st['mesi'] if x['da'][:7] <= fine[:7]})[-13:]:
        prima = '%d%s' % (int(m[:4]) - 1, m[4:])
        ora, base = [{st['nome']: x for st in quali for x in st['mesi'] if x['da'][:7] == q} for q in (m, prima)]
        x, mese = punto(striscia.get(m), ora), NOMI_MESI[int(m[5:]) - 1]
        if in_corso and m == in_corso['ora']['a'][:7]:
            nome = '%s %s' % (tratto(x), m[:4])
        else:
            nome = '%s %s' % (mese.capitalize(), m[:4]) \
                + (', ' + articolo('da', int(x['da'][8:]))) * (x['da'][8:] > '01')
        if m in striscia:               # il mese in corso si confronta con gli stessi giorni
            anno = striscia[m]['anno']
        else:       # un anno prima c'e' se nei due mesi erano aperte le stesse, tutte dal primo; se quest'anno erano
            #         chiuse tutte si vede lo stesso, senza una crescita
            intere = all(x['da'].endswith('-01') for v in (ora, base) for x in v.values() if x['giorni_aperti'])
            anno = confronto(ora, base) if intere else None
        uscita.append((nome, [mese, corto(m), '%s %s' % (corto(m), prima[:4])], x, anno))
    return uscita


def attesa_linea(storico, k, m, i=0, tel=False):
    """La linea della misura m come la deve mostrare la vista del periodo k (i come in punti_attesi): il titolo, la frase,
    i punti (le righe del cartello e quello che sente chi ascolta), i due numeri in fondo e i valori delle due linee."""
    (titolo, unita, media), punti, valori_punti, fondo = LINEE[m], [], [], []
    for nome, corti, ora, anno in punti_attesi(storico, k, i):
        o, a = valori(ora), valori(anno)
        vo, va = [None if x is None or not x['giorni'] or x[m] is None else Fraction(x[m], x['giorni']) if media else x[m]
                  for x in (o, a)]
        # le medie al giorno si confrontano senza dividere: visite di quest'anno per i giorni di un anno prima, e viceversa
        c = None if None in (vo, va) else crescita({m: o[m] * a['giorni']}, {m: a[m] * o['giorni']}, m, False) if media \
            else crescita(o, a, m)
        cresce = c and c[3] + (' a parità di giorni' if media else '')
        quanti = 'nessun numero' if o['giorni'] else 'nessun giorno aperto'
        if vo is not None:
            quanti = '' if not media else '%s%s in %d %s' % (
                scritto(o[m], m), '' if m == 'incasso' else ' visita' if o[m] == 1 else ' visite', o['giorni'],
                'giorno aperto' if o['giorni'] == 1 else 'giorni aperti')
        altri = 'un anno prima %s in %d' % (scritto(a[m], m), a['giorni']) if media and va is not None else ''
        righe = [nome, vo is not None and '%s %s' % (al_giorno(vo, m), unita),
                 va is not None and al_giorno(va, m) + ' un anno prima', c and '%s %s' % (c[0], cresce),
                 ', '.join(x for x in (quanti, altri) if x)]
        detti = [quanti if vo is None else righe[1], va is not None and 'un anno prima ' + al_giorno(va, m),
                 c and ' '.join([c[0][1:]] + cresce.split()[1:]), vo is not None and quanti, altri]
        punti.append([[x for x in righe if x], '%s: %s' % (nome, ', '.join(x for x in detti if x))])
        valori_punti.append((vo, va))
        fondo = [('chiuso' if not o['giorni'] else '—' if vo is None else al_giorno(vo, m)) + corti[tel]] \
            + ([al_giorno(va, m) + (corti[2] if tel else 'un anno prima')] if va is not None else [])
    ci_sono = [any(v[n] is not None for v in valori_punti) for n in (0, 1)]
    meglio = ('Sopra', 'sotto') if m != 'non_presentati_perc' else ('Sotto', 'sopra')
    frase = 'Non ci sono numeri da mostrare.' if not ci_sono[0] else '%s%s.%s' % (
        'Settimana per settimana' if punti[0][0][0].startswith('Settimana') else 'Mese per mese',
        ', in media nei giorni aperti' if media else '',
        ' %s la linea di un anno prima è meglio (verde), %s è peggio (rosso).' % meglio if ci_sono[1] else '')
    return {'titolo': titolo, 'frase': frase, 'punti': punti, 'fondo': fondo}, valori_punti


def tratti_attesi(xs, valori_linea, alto):
    """I punti da cui passa una linea: un tratto finche' ci sono numeri; alto(v) e' l'altezza di un valore."""
    tratti, aperto = [], False
    for x, v in zip(xs, valori_linea):
        if v is not None:
            if not aperto:
                tratti.append([])
            tratti[-1].append([x, alto(float(v))])
        aperto = v is not None
    return tratti


def quasi_uguali(a, b, quanto=.6):
    """Due elenchi di tratti con gli stessi punti, a meno di quanto pixel."""
    return [len(t) for t in a] == [len(t) for t in b] and all(
        abs(p[n] - q[n]) <= quanto for t, u in zip(a, b) for p, q in zip(t, u) for n in (0, 1))


def scegli_misura(pg, m):
    pg.locator('#striscia [data-misura="%s"]' % m).click(timeout=5000)


def controlla_linea(pg, storico, k, i=0, tel=False):
    """La linea della vista che c'e' (il periodo k, la voce n. i delle strutture), premendo i suoi numeri uno a uno: ogni
    punto, i due numeri in fondo e le altezze disegnate sono quelli che calcola la prova. Da' quello che non torna."""
    nel_periodo = gruppo([storico['strutture'][i - 1]] if i else storico['strutture'], k)
    if not nel_periodo:                         # nessun dato del periodo
        return {'striscia': testo_di(pg, '#striscia')} if testo_di(pg, '#striscia') else {}
    if not punti_attesi(storico, k, i):         # nemmeno un punto: niente linea, e c'e' scritto perche'
        numeri_ora, detto = valori(nel_periodo['ora']), testo_di(pg, '#striscia .nota')
        attesa = SENZA_SETTIMANE if a_settimane(storico, k) and any(numeri_ora[m] for m in LINEE) else SENZA_PUNTI
        return {} if detto == attesa and not pg.evaluate(LINEA) else {'senza punti': detto}
    diversi = {}
    for m in [m for m in LINEE if m != 'incasso' or storico['pubblico'] == 'direzione']:
        scegli_misura(pg, m)
        attesa, valori_punti = attesa_linea(storico, k, m, i, tel)
        v = pg.evaluate(LINEA)
        xs, segni = [p[2] for p in v['punti']], [p[4] for p in v['punti']]
        if [p[3] for p in v['punti']] != list(range(len(xs))) or xs != sorted(xs):
            diversi[m, 'posti'] = xs
        v['punti'] = [p[:2] for p in v['punti']]
        diversi.update({(m, c): (v[c], x) for c, x in attesa.items() if v[c] != x})
        # la scala parte da zero, con numeri tondi che non vanno oltre il piu' alto; le due linee ci passano giuste
        (y0, zero), (y1, cima) = v['scala'][0], v['scala'][-1]
        massimo = max([float(x) for p in valori_punti for x in p if x is not None] or [0])
        cima = float(cima.rstrip('%').replace('.', '').replace(',', '.') or 0) * (100 if m == 'incasso' else 1)
        if zero or cima > massimo * 1.03 or (massimo and not 3 <= len(v['scala']) <= 6):
            diversi[m, 'scala'] = v['scala'], massimo
        if v['oltre']:
            diversi[m, 'la curva va oltre i suoi punti'] = v['oltre']

        def alto(x):
            return y0 - (y0 - y1) * float(x) / (cima or 1)

        for n, c in enumerate(('ora', 'prima')):
            disegnati = tratti_attesi(xs, [p[n] for p in valori_punti], alto)
            if not quasi_uguali(v[c], disegnati):
                diversi[m, 'linea ' + c] = v[c], disegnati
        # i pallini del punto che si guarda, uno per linea, e il punto in fondo stanno sui loro numeri
        for x, visti, (o, a) in zip(xs, segni, valori_punti):
            attesi = [[prima, [x, alto(y)]] for prima, y in ((True, a), (False, o)) if y is not None]
            if [s[0] for s in visti] != [s[0] for s in attesi] or not quasi_uguali(
                    [[s[1]] for s in visti], [[s[1]] for s in attesi]):
                diversi[m, 'i pallini', x] = visti, attesi
        ultimo = valori_punti[-1][0]
        if (v['punto'] is None) != (ultimo is None) or ultimo is not None and not quasi_uguali(
                [[v['punto']]], [[[xs[-1], alto(ultimo)]]]):
            diversi[m, 'il punto in fondo'] = v['punto'], ultimo
        # sotto, i nomi: uno ogni tanti, contando dall'ultimo; e l'anno sotto il primo, e dove cambia
        corti = [c for _, c, _, _ in punti_attesi(storico, k, i)]
        nomi, anni = [{min(range(len(xs)), key=lambda n: abs(xs[n] - x)): testo for x, y, testo in v['nomi']
                       if round(y - y0) == giu} for giu in (18, 33)]
        visti = sorted(nomi)
        passo = visti[-1] - visti[-2] if len(visti) > 1 else len(xs)
        di_anno = {n: str(int(corti[n][2][-4:]) + 1) for n in visti if corti[n][2]}
        if nomi != {n: corti[n][1] for n in range(len(xs) - 1, -1, -passo)} or anni != {
                n: x for n, x in di_anno.items() if x != di_anno.get(n - passo)}:
            diversi[m, 'i nomi sotto'] = v['nomi']
    return diversi


def controlla_fili(pg, storico, k, m):
    """Le linee piccole della misura m: di ogni struttura e, nella tabella larga, di tutte insieme. Usano tutta la loro
    altezza: dal 55% del massimo o, se e' piu' basso, dal minimo. Da' quelle che non tornano."""
    diversi, nomi_delle = {}, [st['nome'] for st in storico['strutture']]
    for nome, ora, prima in pg.evaluate(FILI):
        valori_punti = attesa_linea(storico, k, m, nomi_delle.index(nome) + 1 if nome in nomi_delle else 0)[1]
        numeri = [float(x) for p in valori_punti for x in p if x is not None]
        massimo = max(numeri + [0])
        basso = min(numeri + [massimo * .55])
        xs = [2 + 144 * n / max(1, len(valori_punti) - 1) for n in range(len(valori_punti))]
        for n, disegnata in enumerate((ora, prima)):
            attesa = tratti_attesi(xs, [p[n] for p in valori_punti],
                                   lambda x: 31 - 28 * (x - basso) / (massimo - basso or 1))
            if not quasi_uguali(disegnata, attesa, .1):
                diversi[nome, n] = disegnata, attesa
    return diversi


def ferma_a(pg, quando=alle(VENERDI)):
    """Ferma l'orologio della pagina, anche quello dei movimenti fatti dal codice: va avanti solo con pg.clock.run_for().
    I movimenti del foglio di stile, invece, vanno con l'orologio vero."""
    pg.clock.install(time=quando - timedelta(seconds=1))
    pg.clock.pause_at(quando)


def in_moto(br, err, storico, larga=1440, script='', **altro):
    """La pagina con il movimento e l'orologio fermo, aperta con questo storico: i numeri sono appena arrivati. script va
    prima di quello della pagina."""
    if larga < 820:
        altro.update(is_mobile=True, has_touch=True)
    pg = contesto(br, **dict(dict(viewport={'width': larga, 'height': 900}, reduced_motion='no-preference'),
                             **altro)).new_page()
    segui(pg, err, [])
    pg.add_init_script(script)
    ferma_a(pg)
    servi(pg, storico, 'storico-%s.json' % storico['pubblico'])
    servi(pg, oggi_di(VENERDI, storico))
    apri(pg, PAGINA + ('?pubblico=reparto' if storico['pubblico'] == 'reparto' else ''))
    pg.evaluate('document.fonts.ready.then(() => null)')        # se arrivassero piu' tardi la vista si rimisurerebbe
    return pg


def finisci(pg):
    """Porta alla fine tutti i movimenti: quelli del codice con l'orologio, quelli del foglio di stile con il browser."""
    pg.clock.run_for(2000)
    pg.evaluate('() => document.getAnimations().forEach(a => a.finish())')


def colore_li(pg, x, y):
    """Di che colore e' un punto della finestra: 'verde', 'rosso' o ''. Una foto di un pixel solo: dentro ci sono il
    numero del filtro (0 per il primo pixel non cambia niente) e i tre colori."""
    foto = pg.screenshot(clip={'x': floor(x), 'y': floor(y), 'width': 1, 'height': 1})
    i = foto.index(b'IDAT')
    r, g, _ = zlib.decompressobj().decompress(foto[i + 4:i + 4 + int.from_bytes(foto[i - 4:i], 'big')])[1:4]
    return 'verde' if g > r + 8 else 'rosso' if r > g + 8 else ''


# --------------------------------------------------------------------------------------- il cruscotto su GitHub Pages
def chiuse(dati, pubblico, generazione=1, chiave=None):
    """I due file del pubblico come il programma li manda su GitHub: {nome: busta}. dati: i pacchetti in chiaro, 'oggi' e
    lo storico di ogni pubblico."""
    return {'%s-%s.json' % (pubblico, x['tipo']): cruscotto_busta.chiudi(x, chiave or CHIAVI[pubblico], pubblico,
                                                                       generazione)
            for x in (dati['oggi'], dati[pubblico])}


def chiusa(byte, tipo='oggi'):
    """Una busta della Direzione chiusa bene, ma con questi byte al posto del pacchetto."""
    vera, finto = json.dumps, {'tipo': tipo, 'pubblico': 'direzione'}

    def dumps(x, **altro):
        return SimpleNamespace(encode=lambda _: byte) if x is finto else vera(x, **altro)

    with mock.patch.object(json, 'dumps', dumps), mock.patch.object(cruscotto_busta, 'MASSIMO', len(byte)):
        return cruscotto_busta.chiudi(finto, CHIAVI['direzione'], 'direzione', 1)


def frammento(pubblico, generazione=1):
    """La fine del collegamento che il programma da' al pubblico: «#p=direzione.1&k=…»."""
    return '#' + cruscotto_busta.collegamento(ORG, pubblico, CHIAVI[pubblico], generazione).split('#')[1]


@functools.lru_cache(maxsize=None)
def file_della_pagina(nome):
    """Un file della pagina dal programma di prova ('' e' index.html): il corpo e il Content-Type."""
    with urllib.request.urlopen(PAGINA + nome) as r:
        return r.read(), r.headers['Content-Type']


def pages(pg, buste, dopo, dentro=None):
    """Apre la pagina come sta su GitHub Pages: CRUSCOTTO + dopo (il frammento del collegamento) o, con dentro, un'altra
    pagina che la tiene in un iframe. E' tutto finto: i file sono quelli del programma di prova, con solo il corpo e il
    Content-Type, senza le intestazioni del programma; buste ({nome: testo}, None: la rete manca) e' quello che c'e' in
    dati-1, e si puo' cambiare a pagina aperta. Ogni altra richiesta si interrompe e si conta. Da' quello che ha visto."""
    visto = SimpleNamespace(richieste=[], raw=[], interrotte=[], errori=[], k=re.findall('k=([^&]+)', dopo))

    def richiesta(r):
        visto.richieste.append((r.url, r.headers.get('referer', '')))
        if r.url.startswith(RAW):
            visto.raw.append(r.url[len(RAW):])

    def console(m):     # una busta che non c'e' o che non arriva non e' un errore della pagina, ma il browser lo scrive
        if m.type == 'error' and not (m.text.startswith('Failed to load resource') and m.location['url'].startswith(RAW)):
            visto.errori.append(m.text)

    def interrompi(r):
        visto.interrotte.append(r.request.url)
        r.abort()

    def un_file(r):
        nome = r.request.url.split('?')[0][len(CRUSCOTTO):]
        if nome not in ('', 'cruscotto.css', 'cruscotto.js') and not nome.startswith('fonts/'):
            return interrompi(r)
        corpo, tipo = file_della_pagina(nome)
        r.fulfill(status=200, content_type=tipo, body=corpo)

    def una_busta(r):
        testo = buste.get(r.request.url[len(RAW):], '')
        if testo is None:
            return r.abort()
        r.fulfill(status=200 if testo else 404, content_type='application/json',
                  headers={'Access-Control-Allow-Origin': '*'}, body=testo)

    pg.on('request', richiesta)
    pg.on('pageerror', lambda e: visto.errori.append(str(e)))
    pg.on('console', console)
    pg.route('**/*', interrompi)        # la rotta scritta dopo vale prima: qui arriva solo quello che le altre lasciano
    pg.route('**/favicon.ico', lambda r: r.fulfill(status=404))
    pg.route(CRUSCOTTO + '**', un_file)
    pg.route(RAW + '*', una_busta)
    if dentro:
        pg.route(dentro, lambda r: r.fulfill(status=200, content_type='text/html',
                                             body='<iframe src="%s"></iframe>' % (CRUSCOTTO + dopo).replace('&', '&amp;')))
    pg.goto(dentro or CRUSCOTTO + dopo)
    return visto


def aspetta(pg, sel):
    """Aspetta un elemento al massimo 10 secondi: se non arriva, la prova dice che cosa c'e' al suo posto e le altre
    vanno avanti."""
    try:
        pg.wait_for_selector(sel, timeout=10000)
    except Scaduto:
        pass


def aperta(pg):
    """Aspetta i numeri su Pages: prima i controlli d'avvio (aria-busy c'e' da quando la pagina parte), poi la lettura."""
    aspetta(pg, '#vista[aria-busy]')
    aspetta(pg, '#aggiorna:enabled')


def messaggio(pg):
    """Quello che si legge nella pagina quando c'e' il testo a pagina intera, un elemento solo."""
    aspetta(pg, 'body > .messaggio:only-child')
    return pg.evaluate('document.body.textContent')


def pulita(pg, visto, prova, host=(urlsplit(CRUSCOTTO).hostname, urlsplit(RAW).hostname)):
    """La fine di ogni prova pages_*, poi chiude la pagina: chiesti solo gli host attesi; la chiave del collegamento mai
    in un indirizzo, in un Referer o nella pagina; la pagina non dice il suo indirizzo a nessuno (i caratteri li chiede
    il foglio di stile, allo stesso sito, e il browser ci mette il suo); nessun errore."""
    altrove = [u for u, _ in visto.richieste if urlsplit(u).hostname not in host]
    detta = [r for r in visto.richieste if any(k in ' '.join(r) for k in visto.k)
             or ('github.io' in r[1] and r[1] != CRUSCOTTO + 'cruscotto.css')]
    scritta = any(k in f.content() for f in pg.frames if f.url.startswith(CRUSCOTTO) for k in visto.k)
    ok(prova + ': solo gli indirizzi del cruscotto e dei dati, e la pagina non dice il suo; la chiave mai in un '
       'indirizzo o nella pagina; nessun errore JavaScript o della CSP, nessuna richiesta interrotta',
       visto.richieste and not (altrove or detta or scritta or visto.errori or visto.interrotte),
       (altrove[:3], detta[:3], scritta, visto.errori[:3], visto.interrotte[:3]))
    pg.close()


with sync_playwright() as p:
    # quelli di GitHub sono finti: una richiesta che sfugge alle prove trova un proxy che non c'e', e non esce in rete
    br = p.chromium.launch(executable_path=os.environ.get('CHROMIUM') or None, args=['--proxy-server=127.0.0.1:9'])
    ctx = contesto(br)
    pg = ctx.new_page()
    err, letti, dialoghi = [], [], []
    segui(pg, err, letti)
    pg.on('dialog', lambda d: (dialoghi.append(d.message), d.dismiss()))

    # --------------------------------------------------- la cornice e oggi_come_i_dati: i dati del programma di prova
    with pg.expect_response(lambda r: r.url.endswith('/cruscotto-online/dati/oggi.json')) as r_oggi, \
            pg.expect_response(lambda r: r.url.endswith('/cruscotto-online/dati/storico-direzione.json')) as r_storico:
        pg.goto(PAGINA)
    finito(pg)
    dati, storico = r_oggi.value.json(), r_storico.value.json()
    strutture, nomi = dati['strutture'], [s['nome'] for s in dati['strutture']]
    ok('nel menu «Cruscotto» e «del gruppo · Direzione»; la pagina legge solo oggi.json e lo storico della Direzione',
       testo_di(pg, '.lato .nome b') == 'Cruscotto' and testo_di(pg, '#pubblico') == 'del gruppo · Direzione'
       and sorted(set(letti)) == ['oggi.json', 'storico-direzione.json'], (testo_di(pg, '.lato .nome'), letti))
    # il primo del mese il mese non c'e' ancora: vale quello scorso
    si_apre = 'Mese' if any('mese' in st['periodi'] for st in storico['strutture']) else 'Mese scorso'
    ok('nel menu i cinque periodi, con %s scelto, e le strutture dei dati, con «Tutte le strutture» scelta' % si_apre,
       len(nomi) >= 2 and voci(pg, '.lato [aria-label="Periodo"]') == [list(NOMI_VISTE.values()), [si_apre]]
       and voci(pg, '#strutture') == [['Tutte le strutture'] + nomi, ['Tutte le strutture']],
       (voci(pg, '.lato [aria-label="Periodo"]'), voci(pg, '#strutture')))
    scheda(pg, 0)
    v = controlla_oggi(pg, dati, storico, 'oggi_come_i_dati')
    ok('oggi_come_i_dati: in alto l\'ora dei dati',
       v['ora'] == 'dati delle %d:%s' % (int(dati['creato'][11:13]), dati['creato'][14:16]), v['ora'])
    for i in range(1, len(nomi) + 1):
        scegli(pg, i)
        controlla_oggi(pg, dati, storico, 'oggi_come_i_dati, struttura n. %d' % i, i)
    scegli(pg, 0)
    # «Aggiorna» con dei dati nuovi: la vista si rifa' da capo (il segno messo sulla striscia vecchia sparisce), senza
    # crescere
    pg.evaluate("document.querySelector('#striscia').dataset.vecchia = '1'")
    prima = len(letti)
    servi(pg, diverso(dati))
    pg.click('#aggiorna')
    pg.wait_for_selector('#striscia:not([data-vecchia])')
    finito(pg)
    dopo = pg.evaluate(LEGGI)
    ok('«Aggiorna» rilegge oggi e lo storico e rifà la vista, senza righe in più',
       sorted(letti[prima:]) == ['oggi.json', 'storico-direzione.json'] and pg.locator('#striscia').count() == 1
       and [len(dopo[c]) for c in ('oggi', 'prossimi')] == [len(nomi) + 1] * 2, (letti[prima:], dopo['oggi']))
    pg.unroute('**/dati/oggi.json')
    letti.clear()
    apri(pg, PAGINA + '?pubblico=reparto')
    ok('con ?pubblico=reparto: «del gruppo · Reparto» e lo storico del Reparto',
       testo_di(pg, '#pubblico') == 'del gruppo · Reparto'
       and sorted(set(letti)) == ['oggi.json', 'storico-reparto.json'], (testo_di(pg, '#pubblico'), letti))
    # il pubblico e' chiuso: un ?pubblico= scritto male da' il Reparto, che non vede gli incassi, mai la Direzione
    for scritta, chi in (('direzione', 'direzione'), ('Reparto', 'reparto'), ('reparto%20', 'reparto')):
        letti.clear()
        apri(pg, PAGINA + '?pubblico=' + scritta)
        ok('con ?pubblico=%s: «del gruppo · %s» e storico-%s.json' % (scritta, chi.capitalize(), chi),
           testo_di(pg, '#pubblico') == 'del gruppo · ' + chi.capitalize()
           and sorted(set(letti)) == ['oggi.json', 'storico-%s.json' % chi], (testo_di(pg, '#pubblico'), letti))
    # la regola vale per tutto quello che segue l'indirizzo: la Direzione solo con l'indirizzo nudo o con proprio
    # «?pubblico=direzione»; ogni altra cosa, anche scritta male, il Reparto, senza incassi in nessuna vista
    for dopo in ('?pubblico=tutti', '?pubblico=', '?pubblico=direzione&pubblico=reparto', '?publico=reparto',
                 '?Pubblico=reparto', '?reparto', '#pubblico=reparto'):
        letti.clear()
        apri(pg, PAGINA + dopo)
        pulito = [pg.evaluate(SENZA_INCASSI)]
        for i in range(5):
            scheda(pg, i)
            pulito.append(pg.evaluate(SENZA_INCASSI))
        ok('con %s: «del gruppo · Reparto», storico-reparto.json e mai quello della Direzione; in nessuna vista, con ogni '
           '<details> aperto, «incass» o «€»' % dopo,
           testo_di(pg, '#pubblico') == 'del gruppo · Reparto'
           and sorted(set(letti)) == ['oggi.json', 'storico-reparto.json'] and all(pulito),
           (testo_di(pg, '#pubblico'), letti, pulito))

    # --------------------------------------------------- le somme e le strutture del menu, con un pacchetto inventato
    # (lo storico e' ancora quello del programma: di queste strutture non sa niente, e il confronto e' «—»)
    servi(pg, pacchetto(NORD, SUD))
    apri(pg)
    scheda(pg, 0)
    v = controlla_oggi(pg, pacchetto(NORD, SUD), None, 'somme')
    ok('somme: «32 appuntamenti, 14 già fatti.»; nella striscia 32, 14 fatti, 13 da fare, 1 da segnare, 4 disdetti o non '
       'presentati; in «Tutte insieme» 1 non presentato e 3 disdetti', v['frase'] == '32 appuntamenti, 14 già fatti.'
       and [x[1] for x in v['striscia']] == ['32', '14', '13', '1', '4']
       and v['oggi'][-1] == ['Tutte insieme', '32', '—', '—', '14', '13', '1', '1', '3'], v)
    ok('somme: mezze giornate senza medico 12 su 60; da confermare con lo stesso giorno 9 + 5',
       v['prossimi'][-1] == ['Tutte insieme', '14' + giorno(DOMANI.isoformat()), '12 su 60'], v['prossimi'])
    altri = pacchetto(NORD, struttura('Centro Sud', (6, 0, 2, 1, 9), (DOPODOMANI, 5), (7, 36)))
    servi(pg, altri)
    apri(pg)
    scheda(pg, 0)
    v = controlla_oggi(pg, altri, None, 'somme, due giorni diversi')
    ok('somme: con due giorni diversi «da confermare» ha il numero solo nelle righe delle strutture, il totale è «—»',
       [r[1] for r in v['prossimi']] == ['9' + giorno(DOMANI.isoformat()), '5' + giorno(DOPODOMANI.isoformat()), '—'],
       v['prossimi'])
    scegli(pg, 2)
    v = controlla_oggi(pg, altri, None, 'strutture del menu, «Centro Sud»', 2)
    ok('strutture del menu: «Centro Sud» ha solo la sua riga, senza «Tutte insieme», ed è la voce scelta; in alto '
       '«Cruscotto › Centro Sud › Oggi»',
       [r[0] for r in v['oggi']] == ['Centro Sud'] and voci(pg, '#strutture')[1] == ['Centro Sud']
       and pg.locator('#percorso > span').all_text_contents() == ['Cruscotto', 'Centro Sud', 'Oggi'], v['oggi'])
    scegli(pg, 0)
    ok('strutture del menu: «Tutte le strutture» rimette le due righe e le somme',
       [r[0] for r in pg.evaluate(LEGGI)['oggi']] == ['Centro Nord', 'Centro Sud', 'Tutte insieme'])
    # una struttura scelta che nel pacchetto nuovo non c'e' piu': si torna a tutte
    scegli(pg, 2)
    servi(pg, pacchetto(NORD, MARE))
    pg.click('#aggiorna')
    pg.wait_for_selector('#strutture button:has-text("Poliambulatorio Mare")')
    ok('una struttura scelta che sparisce dai dati nuovi: si torna a «Tutte le strutture»',
       voci(pg, '#strutture') == [['Tutte le strutture', 'Centro Nord', 'Poliambulatorio Mare'], ['Tutte le strutture']]
       and [r[0] for r in pg.evaluate(LEGGI)['oggi']] == ['Centro Nord', 'Poliambulatorio Mare', 'Tutte insieme'],
       voci(pg, '#strutture'))
    servi(pg, pacchetto())
    apri(pg)
    scheda(pg, 0)
    v = pg.evaluate(LEGGI)
    ok('un pacchetto senza strutture: «nessuna struttura da sommare», nessun numero',
       v['avvisi'] == ['nessuna struttura da sommare'] and not v['striscia'] and not v['oggi'], v)

    # --------------------------------------------------------------- i nomi, il singolare, da confermare senza giorno
    servi(pg, pacchetto(NORD, dict(SUD, nome='')))
    apri(pg)
    scheda(pg, 0)
    v, motivo = pg.evaluate(LEGGI), testo_di(pg, '#vista .non-valida .motivo')
    ok('una struttura senza un nome valido è «struttura n. 2»: nel menu, nella nota, nel motivo e nella tabella',
       voci(pg, '#strutture')[0][2] == 'struttura n. 2' and motivo.startswith('struttura n. 2: ')
       and v['avvisi'][0].startswith('struttura n. 2 · ' + NON_VALIDI)
       and v['oggi'][1] == ['struttura n. 2', 'dati non validi'], (v['avvisi'], motivo, v['oggi']))
    servi(pg, pacchetto(NORD, dict(SUD, nome=''), dict(SUD, nome='struttura n. 2')))
    apri(pg)
    scheda(pg, 0)
    v = pg.evaluate(LEGGI)
    ok('un nome valido uguale a quello di ripiego di un\'altra («struttura n. 2»): «dati non validi», nessun numero',
       v['avvisi'] == [NON_VALIDI] and not v['striscia'] and not v['oggi'], v)
    # dove si legge il nome: ogni volta dentro <bdi> (una scelta della tendina ha dir="auto"), e mai in un attributo
    dove_sta = """n => { const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT), fuori = [];
        let dentro = 0;
        while (w.nextNode()) if (w.currentNode.data.includes(n)) {
            const e = w.currentNode.parentElement;
            if (e.closest('bdi, option[dir=auto]')) dentro++; else fuori.push(e.outerHTML); }
        return [dentro, fuori, [...document.querySelectorAll('*')].filter(e => [...e.attributes].some(a =>
            a.value.includes(n))).map(e => e.tagName)]; }"""
    # U+202E gira a sinistra quello che segue
    for detto, nome in (('U+202E', '\u202eCentro Nord'), ('HTML', '<img src=x onerror=alert(1)>')):
        s = storico_di(VENERDI, {nome: TRE['Centro Nord'],
                                 'Centro Sud': lambda d: uguale(d) if d >= date(2026, 3, 12) else None})
        rotto = json.loads(json.dumps(s))
        rotto['strutture'][0]['periodi']['mese']['appuntamenti']['totale'] += 1
        for storto, q in ((False, con_storico(br, err, s)), (True, con_storico(br, err, rotto))):
            q.on('dialog', lambda d: (dialoghi.append(d.message), d.dismiss()))
            letto = []
            for i, larga in ((0, 1440), (3, 1440), (3, 390)):
                q.set_viewport_size({'width': larga, 'height': 900})
                scheda(q, i)
                for n in (1, 0):
                    scegli(q, n)
                    letto.append(q.evaluate(dove_sta, nome))
            q.wait_for_timeout(300)         # un'immagine rotta chiamerebbe onerror dopo un momento
            ok('un nome con %s%s: in Oggi e in Mese, larga e stretta, sempre dentro <bdi> e mai in un attributo; nessuna '
               'immagine, nessun dialogo' % (detto, ', in una struttura con errori' if storto else ''),
               all(dentro >= 4 and not fuori and not attributi for dentro, fuori, attributi in letto)
               and q.locator('img').count() == 0 and not dialoghi, (letto, dialoghi))
            q.context.close()
    una = pacchetto(struttura('Clinica Collina', (1, 0, 0, 0, 0), (DOMANI, 1), (0, 2)), SUD)
    servi(pg, una)
    apri(pg)
    scheda(pg, 0)
    scegli(pg, 1)
    ok('singolare: «1 appuntamento, 1 già fatto.»', controlla_oggi(pg, una, None, 'singolare', 1)['frase']
       == '1 appuntamento, 1 già fatto.', testo_di(pg, '#frase'))
    scegli(pg, 0)
    nessuno = '—nessun appuntamento nei prossimi giorni'
    for detto, dati_mare, totale in (('in una', pacchetto(NORD, MARE), '—'),
                                     ('in tutte', pacchetto(MARE, dict(MARE, nome='Clinica Collina')), nessuno)):
        servi(pg, dati_mare)
        apri(pg)
        scheda(pg, 0)
        v = controlla_oggi(pg, dati_mare, None, 'da confermare senza giorno, ' + detto)
        ok('da confermare senza giorno, %s: nella riga «%s», nel totale «%s»' % (detto, nessuno, totale),
           v['prossimi'][1][1] == nessuno and v['prossimi'][-1][1] == totale, v['prossimi'])

    # ---------------------------------------------------------------------------------------------- pacchetto_cattivo
    sud_cattivo = dict(SUD, appuntamenti=dict(SUD['appuntamenti'], totale=19))       # i cinque stati fanno 18
    servi(pg, pacchetto(sud_cattivo, NORD))
    apri(pg)
    scheda(pg, 0)
    v = pg.evaluate(LEGGI)
    ok('pacchetto_cattivo: la nota rossa di Centro Sud con «dati non validi: non li mostro» e il motivo, sopra la '
       'striscia; nelle tabelle la sua riga dice «dati non validi»',
       v['avvisi'] == ['Centro Sud · ' + NON_VALIDI + 'Centro Sud: i cinque stati fanno 18, il totale è 19']
       and pg.locator('#vista .avviso.grave.non-valida ~ #striscia').count() == 1
       and v['oggi'][0] == v['prossimi'][0] == ['Centro Sud', 'dati non validi'], v)
    ok('pacchetto_cattivo: nelle somme solo Centro Nord', [x[1] for x in v['striscia']] == ['14', '8', '4', '0', '2']
       and v['oggi'][-1] == ['Tutte insieme', '14', '—', '—', '8', '4', '0', '1', '1']
       and v['prossimi'][-1][2] == '5 su 24', v)
    scegli(pg, 2)
    v = pg.evaluate(LEGGI)
    ok('pacchetto_cattivo: scelta Centro Nord, i suoi numeri, senza la nota rossa di Centro Sud',
       not v['avvisi'] and v['striscia'][0][1] == '14', v)
    s = pg.evaluate('strutture => CruscottoOnline.somma(strutture)', [sud_cattivo, NORD])
    ok('CruscottoOnline.somma: Centro Sud fra le escluse con il motivo, i numeri di Centro Nord',
       s['escluse'] == [{'nome': 'Centro Sud', 'motivo': 'Centro Sud: i cinque stati fanno 18, il totale è 19'}]
       and s['stati'] == NORD['appuntamenti'] and s['mezze'] == NORD['mezze_prossime']
       and s['da_confermare'] == NORD['da_confermare'], s)
    for caso, cattivo in (('formato 2', dict(pacchetto(NORD, SUD), formato=2)),
                          ('due strutture con lo stesso nome', pacchetto(NORD, dict(SUD, nome='Centro Nord'))),
                          ('un testo che non è JSON', 'questo non è un pacchetto')):
        servi(pg, cattivo)
        apri(pg)
        scheda(pg, 0)
        v = pg.evaluate(LEGGI)
        ok('pacchetto_cattivo, %s: in rosso «dati non validi: non li mostro», nessun numero' % caso,
           v['avvisi'] == [NON_VALIDI] and pg.locator('#vista .avviso.grave').count() == 1 and not v['striscia']
           and not v['oggi'], v)
    servi(pg, pacchetto(struttura('Centro Nord', (8, 1, 1, 0, 4), (DOMANI, 9), (5, 24), IERI), SUD))
    apri(pg)
    scheda(pg, 0)
    v = pg.evaluate(LEGGI)
    ok('una struttura di ieri: «nessun dato di oggi» nella sua riga, ed è fuori dalle somme',
       v['oggi'][0] == v['prossimi'][0] == ['Centro Nord', 'nessun dato di oggi'] and v['oggi'][-1][1] == '18'
       and [x[1] for x in v['striscia']] == ['18', '6', '9', '1', '2'], v)
    scegli(pg, 1)
    v = pg.evaluate(LEGGI)
    ok('una struttura di ieri, scelta nel menu: «nessun dato di oggi», nessun numero e nessuna ora',
       v['avvisi'] == ['nessun dato di oggi'] and not v['striscia'] and pg.locator('#ora').is_hidden(), v)
    scegli(pg, 0)
    pg.unroute('**/dati/oggi.json')
    pg.route('**/dati/oggi.json', lambda r: r.abort())
    prima = len(err)
    apri(pg)
    scheda(pg, 0)
    ok('errore di rete: «%s», in rosso' % RETE, pg.evaluate(LEGGI)['avvisi'] == [RETE]
       and pg.locator('#vista .avviso.rete[role="status"]').count() == 1, testo_di(pg, '#vista'))
    pg.unroute('**/dati/oggi.json')
    pg.route('**/dati/oggi.json', lambda r: r.fulfill(status=404))
    apri(pg)
    scheda(pg, 0)
    ok('un 404 del programma è un errore di rete come gli altri («nessun dato ancora» si dice solo su GitHub Pages)',
       pg.evaluate(LEGGI)['avvisi'] == [RETE], testo_di(pg, '#vista'))
    # con la pagina gia' aperta, una lettura che non va lascia i numeri dell'ultima che e' andata
    servi(pg, pacchetto(NORD, SUD))
    apri(pg)
    scheda(pg, 0)
    pg.unroute('**/dati/oggi.json')
    pg.route('**/dati/oggi.json', lambda r: r.abort())
    pg.click('#aggiorna')
    pg.wait_for_selector('#vista .avviso.rete')
    finito(pg)
    v = pg.evaluate(LEGGI)
    ok('errore di rete a pagina aperta: l\'avviso, e restano i numeri dell\'ultima lettura',
       v['avvisi'] == [RETE] and v['striscia'][0][1] == '32', v)
    err[prima:] = [e for e in err[prima:] if 'Failed to load resource' not in e]     # le richieste fallite: volute
    pg.unroute('**/dati/oggi.json')

    # --------------------------------------------------------------- Oggi non aspetta lo storico (che e' piu' grande)
    fermi = []
    pg.route('**/dati/storico-direzione.json', lambda r: fermi.append(r))
    pg.goto(PAGINA)
    pg.wait_for_selector('#vista .avviso')
    ok('all\'apertura, con lo storico in viaggio: «carico i dati…», e la vista è occupata (aria-busy true)',
       pg.evaluate(LEGGI)['avvisi'] == ['carico i dati…'] and pg.get_attribute('#vista', 'aria-busy') == 'true',
       testo_di(pg, '#vista'))
    scheda(pg, 0)
    pg.wait_for_selector('#striscia')
    ok('Oggi non aspetta lo storico: i numeri ci sono mentre lo storico è ancora in viaggio, e la vista di Oggi non è '
       'più occupata (aria-busy false, «Aggiorna» ancora spento)',
       pg.get_attribute('#vista', 'aria-busy') == 'false' and pg.locator('#aggiorna').is_disabled()
       and len(pg.evaluate(LEGGI)['oggi']) == len(strutture) + 1, pg.get_attribute('#vista', 'aria-busy'))
    scheda(pg, 2)
    ok('la vista di un periodo, con lo storico in viaggio: di nuovo «carico i dati…», occupata',
       pg.evaluate(LEGGI)['avvisi'] == ['carico i dati…'] and pg.get_attribute('#vista', 'aria-busy') == 'true',
       (testo_di(pg, '#vista'), pg.get_attribute('#vista', 'aria-busy')))
    for _ in range(100):
        if fermi:
            break
        pg.wait_for_timeout(50)
    for r in fermi:
        r.continue_()
    pg.wait_for_selector('#vista[aria-busy="false"]')
    controlla_periodo(pg, storico, 'settimana_scorsa', 'arrivato lo storico, la vista si disegna da sola')
    scelto = voci(pg, '.lato [aria-label="Periodo"]')[1]
    ok('e nel menu è ancora scelta Settimana scorsa', scelto == ['Settimana scorsa'], scelto)
    pg.unroute('**/dati/storico-direzione.json')

    # --------------------------------------------------------------------------------- oggi_contro_la_settimana_prima
    s = storico_di(VENERDI, TRE)
    o = oggi_di(VENERDI, s, **{'Centro Nord': (0, 0, 0, 0, 46), 'Centro Sud': (20, 1, 2, 3, 40)})
    q = con_storico(br, err, s, oggi=o)
    scheda(q, 0)
    v = controlla_oggi(q, o, s, 'oggi_contro_la_settimana_prima, con lo storico')
    ok('oggi_contro_la_settimana_prima: «Venerdì scorso erano …», la crescita «su venerdì scorso» e, uguale a venerdì '
       'scorso, «=0,0%» in grigio',
       'Venerdì scorso erano ' in v['frase'] and 'su venerdì scorso' in v['striscia'][0][3][0]
       and v['oggi'][0][2] == '=0,0% poco' and testo_di(q, '#oggi thead').count('enerdì scorso') == 2, v)
    for i in (1, 2, 3):
        scegli(q, i)
        controlla_oggi(q, o, s, 'oggi_contro_la_settimana_prima, con lo storico, struttura n. %d' % i, i)
    # una struttura che nello storico non c'e': «—» per lei, e nessun confronto per tutte
    altra = struttura('Clinica Collina', (3, 0, 0, 0, 9), (None, 0), (0, 4), VENERDI)
    altri = dict(o, strutture=o['strutture'] + [altra])
    servi(q, altri)
    q.click('#aggiorna')
    q.wait_for_selector('#strutture button:has-text("Clinica Collina")')
    finito(q)
    scegli(q, 0)
    v = controlla_oggi(q, altri, s, 'oggi_contro_la_settimana_prima, una struttura senza storico')
    ok('oggi_contro_la_settimana_prima: se il giorno manca a una struttura, «—» da lei e da «Tutte insieme»; le altre '
       'hanno il loro confronto', [r[2] == '—' for r in v['oggi']] == [False, False, False, True, True]
       and v['frase'].endswith(' già fatti.'), v['oggi'])
    q.context.close()
    # lo storico che arriva dopo: prima «—», poi Oggi si ridisegna da sola
    q, fermi = nuova(br, err), []
    q.route('**/dati/storico-direzione.json', lambda r: fermi.append(r))
    servi(q, o)
    q.goto(PAGINA)
    scheda(q, 0)
    q.wait_for_selector('#striscia')
    controlla_oggi(q, o, None, 'oggi_contro_la_settimana_prima, senza lo storico')
    for _ in range(100):
        if fermi:
            break
        q.wait_for_timeout(50)
    for r in fermi:
        r.fulfill(status=200, content_type='application/json', body=json.dumps(s))
    finito(q)
    controlla_oggi(q, o, s, 'oggi_contro_la_settimana_prima, con lo storico che arriva dopo')
    q.context.close()
    # la domenica: «domenica scorsa»; pochi appuntamenti: «era 1», «non ce n'erano»
    domenica = VENERDI + 2 * UN_GIORNO
    for quanti, detta in ((1, 'Domenica scorsa era 1.'), (0, 'Domenica scorsa non ce n\'erano.')):
        s = storico_di(domenica, {'Centro Nord': lambda d, n=quanti: dict(CHIUSO, fatti=n) if d.weekday() == 6
                                  else uguale(d)})
        o = oggi_di(domenica, s)
        q = con_storico(br, err, s, oggi=o)
        scheda(q, 0)
        v = controlla_oggi(q, o, s, 'oggi_contro_la_settimana_prima, di domenica')
        ok('oggi_contro_la_settimana_prima, di domenica: «%s»' % detta, v['frase'].endswith(' ' + detta), v['frase'])
        q.context.close()

    # --------------------------------------------------------------------------------------------------- oggi_chi_c_e
    # Oggi e venerdi' scorso di Centro Nord, Centro Sud e Clinica Collina, che nel secondo caso ha cominciato lunedi'. I
    # risultati sono scritti a mano: la crescita e venerdi' scorso delle tre e di tutte insieme, la fine della frase e la
    # riga sotto
    scorso, senza_confronto = VENERDI - 7 * UN_GIORNO, ': tutte insieme non si confrontano.'
    for detto, numeri, attesi, fine, manca in (
            ('una chiusa venerdì scorso', ((20, 20), (15, 15), (25, 0)), ('=0,0% poco', '=0,0% poco', '—', '—', '—'),
             ' già fatti.', 'Clinica Collina venerdì scorso non aveva appuntamenti'),
            ('una nuova', ((20, 20), (15, 15), (25, None)), ('=0,0% poco', '=0,0% poco', '—', '—', '—'),
             ' già fatti.', 'Clinica Collina venerdì scorso non aveva appuntamenti'),
            ('due chiuse venerdì scorso', ((20, 0), (15, 12), (25, 0)), ('—', '▲+25,0% bene', '—', '—', '—'),
             ' già fatti.', 'Centro Nord e Clinica Collina venerdì scorso non avevano appuntamenti'),
            ('una chiusa oggi', ((0, 20), (15, 15), (20, 25)), ('—', '=0,0% poco', '▼−20,0% male', '—', '—'),
             ' già fatti.', 'Centro Nord oggi non ha appuntamenti'),
            ('due chiuse oggi', ((0, 20), (0, 15), (25, 25)), ('—', '—', '=0,0% poco', '—', '—'),
             ' già fatti.', 'Centro Nord e Centro Sud oggi non hanno appuntamenti'),
            ('una chiusa oggi, un\'altra venerdì scorso', ((0, 20), (15, 15), (25, 0)), ('—', '=0,0% poco', '—', '—', '—'),
             ' già fatti.', 'Clinica Collina venerdì scorso non aveva appuntamenti, Centro Nord oggi non ha appuntamenti'),
            ('una chiusa tutti e due i giorni', ((0, 0), (15, 15), (25, 20)),
             ('—', '=0,0% poco', '▲+25,0% bene', '▲+14,3% bene', '35'), ' già fatti. Venerdì scorso erano 35.', None),
            ('tutte chiuse oggi', ((0, 20), (0, 15), (0, 25)), ('—', '—', '—', '—', '60'),
             '0 appuntamenti, 0 già fatti. Venerdì scorso erano 60.', None),
            ('tutte chiuse venerdì scorso', ((20, 0), (15, 0), (25, 0)), ('—', '—', '—', '—', '0'),
             ' già fatti. Venerdì scorso non ce n\'erano.', None)):
        s = storico_di(VENERDI, {nome: lambda d, n=n: (dict(CHIUSO, fatti=n) if n is not None else None) if d == scorso
                                 else uguale(d) if n is not None or d > scorso else None
                                 for nome, (_, n) in zip(('Centro Nord', 'Centro Sud', 'Clinica Collina'), numeri)})
        o = oggi_di(VENERDI, s, **{st['nome']: (0, 0, 0, 0, n) for st, (n, _) in zip(s['strutture'], numeri)})
        q = con_storico(br, err, s, oggi=o)
        scheda(q, 0)
        v = controlla_oggi(q, o, s, 'oggi_chi_c_e, ' + detto)
        manca = manca and manca + senza_confronto
        ok('oggi_chi_c_e, %s: tutte insieme «%s»%s' % (detto, attesi[3], ', e una riga dice «%s»' % manca if manca else ''),
           tuple(r[2] for r in v['oggi']) + (v['oggi'][-1][3],) == attesi and v['frase'].endswith(fine)
           and v['manca'] == manca and len(v['striscia'][0][3]) == (attesi[3] != '—'),
           (v['oggi'], v['frase'], v['manca'], v['striscia'][0]))
        if detto == 'una chiusa oggi':
            scegli(q, 1)
            v = controlla_oggi(q, o, s, 'oggi_chi_c_e, scelta quella chiusa oggi', 1)
            ok('oggi_chi_c_e, scelta quella chiusa oggi: nessuna crescita e nessuna riga, e la frase dice i 20 di venerdì '
               'scorso', not v['striscia'][0][3] and v['manca'] is None and v['oggi'][0][2:4] == ['—', '20']
               and v['frase'] == '0 appuntamenti, 0 già fatti. Venerdì scorso erano 20.', v)
        q.context.close()

    # -------------------------------------------------------- crescita_come_i_dati: lo storico del programma di prova
    for pubblico, dopo in (('direzione', ''), ('reparto', '?pubblico=reparto')):
        with pg.expect_response(lambda r: '/dati/storico-' in r.url) as risposta:
            pg.goto(PAGINA + dopo)
        finito(pg)
        vero = risposta.value.json()
        for i, k in enumerate(PERIODI, 1):
            scheda(pg, i)
            for n in range(len(vero['strutture']), -1, -1):
                scegli(pg, n)
                controlla_periodo(pg, vero, k, 'crescita_come_i_dati, programma di prova, ' + pubblico, n)
    # con i numeri inventati, che si conoscono: su un PC e sul telefono, dove ogni struttura ha la sua scheda
    tre = {x: storico_di(VENERDI, TRE, x) for x in ('direzione', 'reparto')}
    for pubblico, s in tre.items():
        for larga in (1440, 390):
            q, viste = con_storico(br, err, s, larga=larga), {}
            for i, k in enumerate(PERIODI, 1):
                scheda(q, i)
                for n in (1, 2, 3, 0):
                    scegli(q, n)
                    viste[k] = controlla_periodo(q, s, k, 'crescita_come_i_dati, %s, %d px' % (pubblico, larga), n)
                viste[k, 'testa'] = q.locator('#crescita .testa p, #crescita thead th, .schede-strutture tbody th'
                                              ).all_text_contents()
            ok('crescita_come_i_dati, %s, %d px: la tabella è %s' % (
                pubblico, larga, 'larga' if larga > 820 else 'stretta, una scheda per struttura'),
               all(viste[k]['larga'] == (larga > 820) for k in PERIODI))
            misure = [m[0] for c, m in MISURE.items() if c != 'incasso' or pubblico == 'direzione']
            for k, date_, aperti, base in (
                    ('settimana', '14–17 dicembre', '4 giorni aperti', 'sulla settimana prima'),
                    ('settimana_scorsa', '7–13 dicembre', '6 giorni aperti', 'sulla settimana prima'),
                    ('mese', '1–17 dicembre', '15 giorni aperti: 1 in più di novembre', 'su novembre'),
                    ('mese_scorso', '1–30 novembre', '25 giorni aperti: 2 in meno di ottobre', 'su ottobre')):
                colonne = ['adesso', base, ANNO]
                if larga > 820:         # i giorni aperti solo se nel confronto sono diversi
                    attese = [date_ + (' · ' + aperti if ':' in aperti else '')] + misure \
                        + ['Strutturalinea: visite al giorno'] + colonne * len(misure)
                else:
                    attese = ([aperti, 'linea: visite al giorno'] + colonne + misure) * len(TRE)
                ok('crescita_come_i_dati, %s, %d px, %s: sopra i numeri %si giorni aperti, i nomi delle misure e «adesso», '
                   '«%s» e «su un anno fa»' % (pubblico, larga, NOMI_VISTE[k], 'le date e ' if larga > 820 else '', base),
                   viste[k, 'testa'] == attese, viste[k, 'testa'])
            q.context.close()

    # ------------------------------------------ uno storico senza confronti: i numeri scritti qui, e nessuna crescita
    inv = inventato('direzione', NORD_STORICO, SUD_STORICO)
    ok('lo storico inventato passa il controllo della pagina', pg.evaluate('p => CruscottoOnline.controlla(p)', inv) == [],
       pg.evaluate('p => CruscottoOnline.controlla(p)', inv))
    servi(pg, inv, 'storico-direzione.json')
    apri(pg)
    visti = {}
    for i, k in enumerate(PERIODI, 1):
        scheda(pg, i)
        visti[k] = controlla_periodo(pg, inv, k, 'senza confronti')
    ok('senza confronti: Settimana, 6,2% di non presentati a Centro Nord (1 su 16, arrotondato come il Riepilogo), '
       '50,0% a Centro Sud, 18,2% insieme (4 su 22, dalle somme); con 0 minuti di turno le stanze sono «—»; 12000 '
       'centesimi «120 €», e «—» dove non si è mai segnato un pagamento',
       visti['settimana']['crescita'] == [['Centro Nord', '15', '120 €', '6,2%', '37,9%'],
                                          ['Centro Sud', '3', '—', '50,0%', '—'],
                                          ['Tutte insieme', '18', '120 €', '18,2%', '37,9%']], visti['settimana'])
    ok('senza confronti: Settimana scorsa, 8077 centesimi sono «81 €»; Centro Sud, che fino ad allora ha avuto solo '
       'un intervento in sala operatoria, ha 0 visite e «—»',
       visti['settimana_scorsa']['crescita'] == [
           ['Centro Nord', '1', '81 €', '0,0%', '37,9%'], ['Centro Sud', '0', '—', '—', '—'],
           ['Tutte insieme', '1', '81 €', '0,0%', '37,9%']], visti['settimana_scorsa'])
    sotto = 'Centro Sud non segna i pagamenti: negli incassi non c\'è.'
    ok('senza confronti: nessuna crescita e nessuna frase; sotto solo chi non segna i pagamenti',
       all(not any(x[3] for x in v['striscia']) and v['frase'] is None for v in visti.values())
       and [v['manca'] for v in visti.values()] == [sotto] * 4, visti)
    # gli euro: oltre 2^46 · 100 centesimi cent / 100 puo' sbagliare, e la pagina scrive «—»; un conteggio oltre il piu'
    # grande intero esatto anche (due strutture con 2^53 - 1 visite)
    minuti, tante = {'minuti_turno': 60, 'minuti_occupati': 30, 'mezze': 2, 'libere': 0}, (2 ** 53 - 1, 0, 0, 0, 0)
    servi(pg, inventato(
        'direzione', ('Centro Nord', {'2026-11-20': (tante, (1, 7036874417766401, 'pos'))}, minuti, (0,) * 5),
        ('Centro Sud', {'2026-11-23': (tante, (1, 123456789, 'contanti'))}, minuti, (0,) * 5)), 'storico-direzione.json')
    apri(pg)
    scheda(pg, 4)
    v = pg.evaluate(LEGGI)
    ok('numeri enormi: 7036874417766401 centesimi (più di 2^46 · 100) sono «—», 123456789 «1.234.568 €»; due volte '
       '2^53 - 1 visite fanno «—», e così la loro percentuale', [r[1:4] for r in v['crescita']] ==
       [['9.007.199.254.740.991', '—', '0,0%'], ['9.007.199.254.740.991', '1.234.568 €', '0,0%'], ['—', '—', '—']]
       and [x[1] for x in v['striscia']] == ['—', '—', '—', '50,0%'], v)

    # ---------------------------------------------------------------- senza la settimana e il mese, in una o in tutte
    senza = inventato('direzione', NORD_STORICO, SUD_STORICO)
    del senza['strutture'][1]['periodi']['settimana']
    servi(pg, senza, 'storico-direzione.json')
    apri(pg)
    scheda(pg, 1)
    v = controlla_periodo(pg, senza, 'settimana', 'una struttura senza il periodo')
    ok('una struttura senza il periodo: «nessun dato del periodo» nella sua riga, ed è fuori dalle somme',
       v['crescita'][1:] == [['Centro Sud', 'nessun dato del periodo'],
                             ['Tutte insieme', '15', '120 €', '6,2%', '37,9%']], v)
    scegli(pg, 2)
    v = pg.evaluate(LEGGI)
    ok('una struttura senza il periodo, scelta nel menu: «nessun dato del periodo», nessun numero suo',
       v['avvisi'] == ['nessun dato del periodo'] and not v['striscia'], v)
    scegli(pg, 0)
    for st in senza['strutture']:
        st['periodi'].pop('settimana', None)
        del st['periodi']['mese']
    servi(pg, senza, 'storico-direzione.json')
    apri(pg)
    for i, k in enumerate(PERIODI, 1):
        scheda(pg, i)
        controlla_periodo(pg, senza, k, 'senza la settimana e il mese')
    pg.unroute('**/dati/storico-direzione.json')

    # ----------------------------------------------------------------------------------------------------------- toni
    casi = [('visite', 100, 20, 101, 20, ['+1,0%', 'poco']), ('visite', 100, 20, 110, 20, ['+10,0%', 'bene']),
            ('visite', 3131, 27, 2895, 25, ['−7,5%', 'poco']),          # due giorni aperti in meno: non e' un calo
            ('visite', 100, 20, 110, 25, ['+10,0%', 'poco']),           # di piu', ma meno di prima per ogni giorno
            ('visite', 110, 20, 100, 20, ['−9,1%', 'male']), ('disdetti', 40, 20, 50, 20, ['+25,0%', 'male']),
            ('non_presentati_perc', 6, 20, 4.5, 20, ['−1,5 punti', 'bene']),
            ('occupazione_perc', 60, 20, 59.1, 20, ['−0,9 punti', 'poco']),
            ('visite', 1, 20, 12, 20, ['12 volte', 'bene']), ('visite', 10, 20, 109, 20, ['+990,0%', 'bene']),
            ('visite', 10, 20, 110, 20, ['11 volte', 'bene']),          # proprio il 1000%
            ('visite', 80, 20, 81, 20, ['+1,3%', 'poco']),              # a meta' si va in su, anche sotto lo zero
            ('visite', 80, 20, 79, 20, ['−1,2%', 'poco']),
            ('incasso', 1000050, 20, 1100055, 20, ['+10,0%', 'bene']), ('visite', 0, 20, 5, 20, None),
            ('visite', 100, 0, 110, 20, None), ('visite', 100, 20, 0, 0, None), ('incasso', None, 20, 5, 20, None)]
    visti = pg.evaluate("""casi => casi.map(([k, prima, gPrima, ora, gOra]) => {
        const c = CruscottoOnline.crescita({giorni_aperti: gOra, [k]: ora}, {giorni_aperti: gPrima, [k]: prima}, k);
        return c && [c.testo, c.tono]; })""", casi)
    ok('toni: CruscottoOnline.crescita dà il testo e il colore giusti in %d casi' % len(casi),
       visti == [c[5] for c in casi], [(c, v) for c, v in zip(casi, visti) if v != c[5]])

    # -------------------------------------------------------------------------------- frase: le righe sotto il titolo
    # Il 18/12/2026 il mese ha 15 giorni aperti, gli stessi di novembre 14, quelli di un anno fa 15; novembre ne ha 25,
    # ottobre 27
    def per_anno(ora, prima):
        """Le giornate sempre uguali del 2026 e quelle di prima: (visite, euro)."""
        def di(d):
            visite, euro = ora if d.year == 2026 else prima
            return uguale(d, fatti=visite, pagamenti=visite, cent=euro and euro * 100)
        return di

    def dal(primo, **cambi):
        return lambda d: uguale(d, **cambi) if d >= primo else None

    def chiusa_nel(anno):           # dal 1° al 7 dicembre di quell'anno
        return lambda d: dict(CHIUSO) if (d.year, d.month) == (anno, 12) and d.day < 8 else uguale(d)

    def questa_settimana(visite):
        return lambda d: uguale(d, fatti=visite if d >= VENERDI - 4 * UN_GIORNO else 10)

    su_novembre = ' Su novembre: +10 visite (+7,1%), con 1 giorno aperto in più.'
    cresce, cala, uguali = (per_anno((10, 1000), x) for x in ((8, 800), (12, 1200), (10, 1000)))
    da_ottobre = dal(date(2026, 10, 1))
    for detto, strutture_di, i, attesa in (
            ('visite e incassi in più', [cresce], 3, '30 visite e 3.000 € in più di un anno fa.' + su_novembre),
            ('visite e incassi in meno', [cala], 3, '30 visite e 3.000 € in meno di un anno fa.' + su_novembre),
            ('più visite e meno incassi', [per_anno((10, 1000), (8, 1200))], 3,
             '30 visite in più e 3.000 € in meno di un anno fa.' + su_novembre),
            ('le stesse visite', [uguali], 3, 'Le stesse visite di un anno fa.' + su_novembre),
            ('le stesse visite, più incassi', [per_anno((10, 1000), (10, 800))], 3,
             'Le stesse visite e 3.000 € in più di un anno fa.' + su_novembre),
            ('gli stessi incassi', [per_anno((10, 1000), (8, 1000))], 3,
             '30 visite in più di un anno fa.' + su_novembre),
            ('la cassa cominciata dopo', [per_anno((10, 1000), (8, None))], 3,
             '30 visite in più di un anno fa.' + su_novembre),
            ('una visita', [lambda d: uguale(d, fatti=11 if d == VENERDI - UN_GIORNO else 10)], 3,
             '1 visita in più di un anno fa. Su novembre: +11 visite (+7,9%), con 1 giorno aperto in più.'),
            ('Mese scorso', [cresce], 4, '50 visite e 5.000 € in più di un anno fa. Su ottobre: −20 visite (−7,4%), con '
             '2 giorni aperti in meno.'),
            ('Settimana, come quella prima', [cresce], 1,
             '8 visite e 800 € in più di un anno fa. Sulla settimana prima cambia poco: le stesse visite.'),
            ('Settimana, più di quella prima', [questa_settimana(12)], 1,
             '8 visite in più di un anno fa. Sulla settimana prima cresce: +8 visite (+20,0%).'),
            ('Settimana, meno di quella prima', [questa_settimana(8)], 1,
             '8 visite in meno di un anno fa. Sulla settimana prima cala: −8 visite (−20,0%).'),
            ('senza un anno fa', [da_ottobre], 3, '10 visite e 1.000 € in più degli stessi giorni di novembre.'),
            ('Mese scorso, senza un anno fa', [da_ottobre], 4, '20 visite e 2.000 € in meno di ottobre.'),
            ('Settimana, senza un anno fa', [da_ottobre], 1, 'Le stesse visite della settimana prima.'),
            ('un anno fa era chiuso', [lambda d: dict(CHIUSO) if d.year == 2025 else uguale(d)], 3,
             '10 visite e 1.000 € in più degli stessi giorni di novembre.'),
            ('senza nessun confronto', [dal(date(2026, 12, 7))], 3, None),
            ('tre strutture', [cresce, cala, uguali], 3,
             'Le stesse visite di un anno fa. Cresce Centro Nord, cala Centro Sud, resta quasi uguale Poliambulatorio '
             'Mare. Su novembre: +30 visite (+7,1%), con 1 giorno aperto in più.'),
            ('quattro strutture', [cresce, cresce, uguali, uguali], 3,
             '60 visite e 6.000 € in più di un anno fa. Crescono Centro Nord e Centro Sud, restano quasi uguali '
             'Poliambulatorio Mare e Clinica Collina. Su novembre: +40 visite (+7,1%), con 1 giorno aperto in più.'),
            # la media per giorno aperto e' la stessa, le visite no: dal 1° al 7 dicembre sei giorni aperti in meno
            ('meno giorni aperti', [chiusa_nel(2026), cresce], 3,
             '30 visite e 3.000 € in meno di un anno fa. Cresce Centro Sud, con meno giorni aperti cala Centro Nord. '
             'Su novembre: −40 visite (−14,3%), con 1 giorno aperto in più.'),
            ('meno giorni aperti, in due', [chiusa_nel(2026)] * 2, 3,
             '120 visite e 12.000 € in meno di un anno fa. Con meno giorni aperti calano Centro Nord e Centro Sud. '
             'Su novembre: −100 visite (−35,7%), con 5 giorni aperti in meno.'),
            ('più giorni aperti', [chiusa_nel(2025), uguali], 3,
             '60 visite e 6.000 € in più di un anno fa. Con più giorni aperti cresce Centro Nord, resta quasi uguale '
             'Centro Sud. Su novembre: +20 visite (+7,1%), con 1 giorno aperto in più.')):
        s = storico_di(VENERDI, dict(zip(('Centro Nord', 'Centro Sud', 'Poliambulatorio Mare', 'Clinica Collina'),
                                         strutture_di)))
        q = con_storico(br, err, s)
        scheda(q, i)
        letta = q.evaluate(LEGGI)['frase']
        ok('frase, %s: %s' % (detto, '«%s»' % attesa if attesa else 'nessuna'), letta == attesa, letta)
        if len(strutture_di) == 3:
            scegli(q, 1)
            letta = q.evaluate(LEGGI)['frase']
            ok('frase, una struttura scelta: solo la sua',
               letta == '30 visite e 3.000 € in più di un anno fa.' + su_novembre, letta)
        q.context.close()
    q = con_storico(br, err, storico_di(VENERDI, {'Centro Nord': cresce}, 'reparto'))
    letta = q.evaluate(LEGGI)['frase']
    ok('frase, Reparto: solo le visite', letta == '30 visite in più di un anno fa.' + su_novembre, letta)
    q.context.close()

    # ----------------------------------------------------------------------------------------- gruppo_senza_confronto
    collina, lago = dal(date(2026, 3, 12)), dal(date(2026, 11, 20))
    s = storico_di(VENERDI, {'Centro Nord': cresce, 'Centro Sud': cala, 'Clinica Collina': collina})
    for larga in (1440, 390):
        q = con_storico(br, err, s, larga=larga)
        v = controlla_periodo(q, s, 'mese', 'gruppo_senza_confronto, %d px' % larga)
        su_un_anno = [[r[n] != '—' for n in (3, 6, 9, 12)] for r in v['crescita']]
        ok('gruppo_senza_confronto, %d px: le due strutture di prima hanno la crescita su un anno fa, Clinica Collina e '
           '«Tutte insieme» no, e la striscia ha solo quella su novembre; una riga dice quale manca e da quando' % larga,
           su_un_anno == [[True] * 4] * 2 + [[False] * 4] * (2 if larga > 820 else 1)
           and [[ANNO in c for c in x[3]] for x in v['striscia']] == [[False]] * 4
           and v['manca'] == 'Su un anno fa manca Clinica Collina, che ha numeri dal 12 marzo 2026.', (su_un_anno, v))
        ok('gruppo_senza_confronto, %d px: la frase parte da novembre, che ce l\'hanno tutte' % larga,
           v['frase'] == '30 visite e 3.000 € in più degli stessi giorni di novembre. Con più giorni aperti crescono '
                         'Centro Nord, Centro Sud e Clinica Collina.', v['frase'])
        scheda(q, 3)
        detto = 'Mese · Tutte le strutture. Dicembre 2026, dal 1° al 17. %s %s' % (v['frase'], v['manca'])
        ok('gruppo_senza_confronto, %d px: chi ascolta sente anche quale manca' % larga, testo_di(q, '#detto') == detto,
           testo_di(q, '#detto'))
        scegli(q, 1)
        v = controlla_periodo(q, s, 'mese', 'gruppo_senza_confronto, %d px' % larga, 1)
        ok('gruppo_senza_confronto, %d px: scelta Centro Nord c\'è la sua crescita su un anno fa, e quella riga no'
           % larga,
           v['manca'] is None and v['frase'].startswith('30 visite e 3.000 € in più di un anno fa.'), v)
        q.context.close()
    s = storico_di(VENERDI, {'Centro Nord': cresce, 'Clinica Collina': collina, 'Diagnostica Lago': lago})
    q = con_storico(br, err, s)
    v = controlla_periodo(q, s, 'mese', 'gruppo_senza_confronto, due')
    ok('gruppo_senza_confronto, due: chi manca su un anno fa e chi su novembre, ognuna da quando',
       v['manca'] == 'Su un anno fa mancano Clinica Collina, che ha numeri dal 12 marzo 2026, e Diagnostica Lago, che '
                     'ha numeri dal 20 novembre 2026. Su novembre manca Diagnostica Lago, che ha numeri dal 20 novembre '
                     '2026.' and v['frase'] is None, (v['manca'], v['frase']))
    q.context.close()

    # ------------------------------------------------------------------------------------- chiusa_per_tutto_il_periodo
    # Settimana scorsa e' dal 7 al 13 dicembre, quella prima dal 30 novembre al 6: aperta, una struttura fa 60 visite alla
    # settimana, e un anno fa 48. La riga di tutte insieme, la frase e la riga sotto sono scritte a mano
    def ferma_dal(da, a):
        return lambda d: dict(CHIUSO) if da <= d <= a else cresce(d)

    lunedi, domenica, settimana_prima = date(2026, 12, 7), date(2026, 12, 13), date(2026, 11, 30)
    adesso, sempre = ferma_dal(lunedi, domenica), ferma_dal(settimana_prima, domenica)
    allora = ferma_dal(settimana_prima, date(2026, 12, 6))
    senza = ['120', '—', '—', '12.000 €', '—', '—', '9,1%', '—', '—', '50,0%', '—', '—']
    un_anno = ['180', '—', '▲+25,0%+36 bene', '18.000 €', '—', '▲+25,0%+3.600 € bene', '9,1%', '—', '▼−2,0punti bene',
               '50,0%', '—', '=0,0punti poco']
    in_piu = '36 visite e 3.600 € in più di un anno fa. Crescono Centro Nord, Centro Sud e Poliambulatorio Mare.'
    non_ha = 'Centro Nord in questo periodo non ha aperto' + senza_confronto
    in_tutte_e_due = (['120', '=0,0%0 poco', '—', '12.000 €', '=0,0%0 € poco', '—', '9,1%', '=0,0punti poco', '—',
                       '50,0%', '=0,0punti poco', '—'],
                      'Le stesse visite della settimana prima. Restano quasi uguali Centro Sud e Poliambulatorio Mare.',
                      'Su un anno fa manca Centro Nord, che in questo periodo non ha aperto.')
    for detto, strutture_di, riga, frase, manca in (
            ('una', [adesso, cresce, cresce], senza, None, non_ha),
            ('due', [adesso, adesso, cresce], ['60', '—', '—', '6.000 €'] + senza[4:], None,
             'Centro Nord e Centro Sud in questo periodo non hanno aperto' + senza_confronto),
            ('una, solo nella settimana prima', [allora, cresce, cresce], un_anno, in_piu,
             'Sulla settimana prima manca Centro Nord, che in quei giorni non ha numeri.'),
            ('una, anche nella settimana prima', [sempre, cresce, cresce], *in_tutte_e_due),
            # da piu' delle 13 settimane dello storico: i pagamenti li segnava, e i suoi incassi sono 0, non «—»
            ('una, da giugno', [ferma_dal(date(2026, 6, 1), domenica), cresce, cresce], *in_tutte_e_due),
            # chi non c'e' ne' adesso ne' nel periodo di prima non toglie niente, e non si nomina
            ('una da più di un anno, e una nuova', [ferma_dal(date(2025, 12, 1), domenica), dal(lunedi), cresce], senza,
             None, 'Su un anno fa manca Centro Sud, che ha numeri dal 7 dicembre 2026. Sulla settimana prima manca '
                   'Centro Sud, che ha numeri dal 7 dicembre 2026.'),
            ('tutte', [adesso] * 3, ['0', '—', '—', '0 €'] + ['—'] * 8, None, None),
            ('una, e nessuna ha con che cosa confrontarsi',
             [lambda d: dict(CHIUSO) if d >= lunedi else dal(date(2026, 12, 5))(d), dal(lunedi), dal(lunedi)],
             ['120', '12.000 €', '9,1%', '50,0%'], None, None)):
        s = storico_di(VENERDI, dict(zip(TRE, strutture_di)))
        q = con_storico(br, err, s)
        scheda(q, 2)
        v = controlla_periodo(q, s, 'settimana_scorsa', 'chiusa_per_tutto_il_periodo, ' + detto)
        ok('chiusa_per_tutto_il_periodo, %s: tutte insieme %s; %s' % (
            detto, ' '.join(riga[:3]), '«%s»' % manca if manca else 'nessuna riga sotto'),
           v['crescita'][-1] == ['Tutte insieme'] + riga and (v['frase'], v['manca']) == (frase, manca)
           and [len(x[3]) for x in v['striscia']] == [sum(c[0] in '=▲▼' for c in riga[:3])] * 4,
           (v['crescita'][-1], v['frase'], v['manca'], v['striscia']))
        if detto == 'una':
            ok('chiusa_per_tutto_il_periodo: nella tabella Centro Nord ha i suoi zeri, e Centro Sud le sue crescite',
               v['crescita'][:2] == [
                   ['Centro Nord0 giorni aperti: 6 in meno della settimana prima, 6 in meno di un anno fa', '0', '—', '—',
                    '0 €'] + ['—'] * 8,
                   ['Centro Sud', '60', '=0,0%0 poco', '▲+25,0%+12 bene', '6.000 €', '=0,0%0 € poco',
                    '▲+25,0%+1.200 € bene', '9,1%', '=0,0punti poco', '▼−2,0punti bene', '50,0%', '=0,0punti poco',
                    '=0,0punti poco']], v['crescita'][:2])
        q.context.close()

    # nel mese: la frase corta solo se a togliere tutti e due i confronti sono quelle chiuse, e nomina solo loro
    def chiusa_nei(*mesi):
        return lambda d: dict(CHIUSO) if (d.year, d.month) in mesi else cresce(d)

    dic_2025, nov, dic = (2025, 12), (2026, 11), (2026, 12)
    di_centro_sud = 'Centro Sud, che in questo periodo non ha aperto'
    for detto, sud, collina_, manca in (
            ('una da novembre e a dicembre di un anno fa, e una nuova da marzo', chiusa_nei(dic_2025, nov, dic),
             collina, 'Su un anno fa manca Clinica Collina, che ha numeri dal 12 marzo 2026.'),
            ('una in tutti e tre i periodi e una solo adesso', chiusa_nei(dic_2025, nov, dic), chiusa_nei(dic),
             'Clinica Collina in questo periodo non ha aperto' + senza_confronto),
            ('una adesso e un anno fa, e una solo adesso', chiusa_nei(dic_2025, dic), chiusa_nei(dic),
             'Centro Sud e Clinica Collina in questo periodo non hanno aperto' + senza_confronto),
            ('una adesso, e una nuova da marzo', chiusa_nei(dic), collina,
             'Su un anno fa mancano %s, e Clinica Collina, che ha numeri dal 12 marzo 2026. Su novembre manca %s.' % (
                 di_centro_sud, di_centro_sud)),
            ('una adesso, nel primo anno di tutte', lambda d: chiusa_nei(dic)(d) if d >= date(2026, 3, 1) else None,
             None, 'Su novembre manca %s.' % di_centro_sud)):
        s = storico_di(VENERDI, {'Centro Nord': cresce, 'Centro Sud': sud, 'Clinica Collina': collina_} if collina_
                       else {'Centro Nord': dal(date(2026, 3, 1)), 'Centro Sud': sud})
        q = con_storico(br, err, s)
        v = controlla_periodo(q, s, 'mese', 'chiusa_per_tutto_il_periodo, nel mese, ' + detto)['manca']
        ok('chiusa_per_tutto_il_periodo, nel mese, %s: «%s»' % (detto, manca), v == manca, v)
        q.context.close()

    # ------------------------------------------------------------------------------------------- giorni_aperti_diversi
    # Centro Sud chiude anche il sabato: ognuna ha i suoi giorni, e tutte insieme quelli di chi ne ha di piu'
    s = storico_di(VENERDI, {'Centro Nord': cresce,
                             'Centro Sud': lambda d: dict(CHIUSO) if d.weekday() == 5 else cala(d)})
    for larga in (1440, 390):
        q = con_storico(br, err, s, larga=larga)
        v = controlla_periodo(q, s, 'mese', 'giorni_aperti_diversi, %d px' % larga)
        detti = [r[0] for r in v['crescita']] if larga > 820 else q.locator('#crescita .testa').all_text_contents()
        attesi = ['Centro Nord15 giorni aperti: 1 in più di novembre', 'Centro Sud13 giorni aperti: 1 in più di novembre',
                  'Tutte insieme15 giorni aperti: 1 in più di novembre']
        linea = '' if larga > 820 else 'linea: visite al giorno'        # sul telefono sta sotto il nome anche lei
        ok('giorni_aperti_diversi, %d px: sotto il nome 15 per Centro Nord, 13 per Centro Sud%s' % (
            larga, ' e 15 per tutte insieme' if larga > 820 else ''),
           detti == [x + linea for x in attesi[:len(v['crescita'])]], detti)
        if larga < 820:
            scheda(q, 1)
            detti = q.locator('#crescita .testa').all_text_contents()
            ok('giorni_aperti_diversi, %d px, Settimana: gli stessi delle altre, e si legge solo quanti' % larga,
               detti == ['Centro Nord4 giorni aperti' + linea, 'Centro Sud4 giorni aperti' + linea], detti)
        q.context.close()
    # chi ha cominciato questo mese: i giorni della sua riga dei mesi, cioe' dal 7, o tutti se prima ha qualche prova
    di_prova = lambda d: uguale(d, fatti=3) if d == date(2026, 12, 2) else dal(lunedi)(d)                 # noqa: E731
    q = con_storico(br, err, storico_di(VENERDI, dict(zip(TRE, (cresce, dal(lunedi), di_prova))),
                                        inizio={'Poliambulatorio Mare': lunedi}), larga=390)
    detti = q.locator('#crescita .testa').all_text_contents()
    ok('giorni_aperti_diversi, 390 px: chi ha cominciato il 7 dicembre ne ha 10, e 15 se il 2 ha tre visite di prova',
       detti == [x + linea for x in ('Centro Nord15 giorni aperti: 1 in più di novembre', 'Centro Sud10 giorni aperti',
                                     'Poliambulatorio Mare15 giorni aperti')], detti)
    q.context.close()

    # ----------------------------------------------------------------------------------------------------- da_segnare
    def segnati(da, a, quanti=1, **cambi):
        """Come cresce, con quanti appuntamenti da segnare in ogni giorno aperto da ... a; cambi: il primo di quei
        giorni."""
        return lambda d: dict(cresce(d), da_segnare=quanti * (da <= d <= a and d.weekday() < 6),
                              **(cambi if d == da else {}))

    passati = '%d appuntamenti passati sono ancora da segnare: qualche visita manca nel conto.'
    mai = '%d appuntamenti %s non sono mai stati segnati: la crescita può sembrare più alta.'
    di_chi = '%s: %d appuntamenti %s non sono mai stati segnati, la %s crescita può sembrare più alta.'
    primo_dic, tutto_nov = date(2026, 12, 1), (date(2026, 11, 1), date(2026, 11, 30), 10)
    tutto_2025, primi_nov = (date(2025, 12, 1), date(2025, 12, 31), 10), (date(2026, 11, 2), date(2026, 11, 4))
    fino_al = functools.partial(date, 2026, 12)
    for detto, strutture_di, i, scelta, attese in (
            ('4 su 154', [segnati(primo_dic, fino_al(4))], 3, 0, [passati % 4]),
            ('3 su 153, meno del 2%', [segnati(primo_dic, fino_al(3))], 3, 0, []),
            ('3 su 150, il 2% giusto', [segnati(primo_dic, fino_al(3), fatti=7)], 3, 0, [passati % 3]),
            ('140 di novembre', [segnati(*tutto_nov)], 3, 0, [mai % (140, 'di novembre')]),
            ('novembre, che è il Mese scorso', [segnati(*tutto_nov)], 4, 0, [passati % 250]),
            ('di un anno fa', [segnati(*tutto_2025)], 3, 0, [mai % (150, 'di un anno fa')]),
            ('del mese, di un anno fa e di novembre',
             [lambda d: dict(cresce(d), da_segnare=int(d.weekday() < 6 and d.month > 10))], 3, 0,
             [passati % 15, mai % (15, 'di un anno fa'), mai % (14, 'di novembre')]),
            ('della settimana prima', [segnati(fino_al(7), fino_al(10), 2)], 1, 0, [mai % (8, 'della settimana prima')]),
            ('due strutture, insieme', [segnati(primo_dic, fino_al(4)), segnati(primo_dic, fino_al(5))], 3, 0,
             [passati % 9]),
            ('due strutture, la seconda', [segnati(primo_dic, fino_al(4)), segnati(primo_dic, fino_al(5))], 3, 2,
             [passati % 5]),
            ('due strutture, insieme meno del 2%', [segnati(primo_dic, fino_al(4)), cresce], 3, 0,
             ['Centro Nord: 4 appuntamenti passati sono ancora da segnare, qualche visita manca nel conto.']),
            ('due strutture, insieme meno del 2%, scelta la prima', [segnati(primo_dic, fino_al(4)), cresce], 3, 1,
             [passati % 4]),
            ('due strutture, insieme meno del 2%, uno solo', [segnati(fino_al(14), fino_al(14)), cresce], 1, 0,
             ['Centro Nord: 1 appuntamento passato è ancora da segnare, una visita può mancare nel conto.']),
            ('due strutture, insieme meno del 2%, uno solo della settimana prima',
             [cresce, segnati(fino_al(7), fino_al(7))], 1, 0,
             ['Centro Sud: 1 appuntamento della settimana prima non è mai stato segnato, la sua crescita può sembrare più '
              'alta.']),
            ('tre strutture, insieme meno del 2%', [segnati(*primi_nov), cresce, segnati(*primi_nov)], 3, 0,
             [di_chi % ('Centro Nord e Clinica Collina', 6, 'di novembre', 'loro')]),
            ('due strutture, una senza un anno fa', [segnati(*tutto_2025), collina], 3, 0,
             [di_chi % ('Centro Nord', 150, 'di un anno fa', 'sua')]),
            ('di un anno fa, che era chiuso e non si confronta',
             [lambda d: dict(CHIUSO, da_segnare=5) if d.year == 2025 else uguale(d)], 3, 0, []),
            ('uno solo', [lambda d: uguale(d, da_segnare=int(d == VENERDI - UN_GIORNO))], 1, 0,
             ['1 appuntamento passato è ancora da segnare: una visita può mancare nel conto.'])):
        q = con_storico(br, err, storico_di(VENERDI, dict(zip(('Centro Nord', 'Centro Sud', 'Clinica Collina'),
                                                              strutture_di))))
        scheda(q, i)
        if scelta:
            scegli(q, scelta)
        letti_ora = q.evaluate(LEGGI)['avvisi']
        ok('da_segnare, %s: %s' % (detto, ' '.join('«%s»' % x for x in attese) or 'nessuna nota'), letti_ora == attese
           and q.locator('#vista .avviso.sabbia').count() == len(attese), letti_ora)
        q.context.close()

    # ----------------------------------------------------------------------------------------------- numero_che_manca
    ferma = date(2026, 12, 1)
    s = storico_di(VENERDI, {
        'Centro Nord': lambda d: uguale(d, cent=None if d < date(2026, 6, 1) else 100000),      # la cassa da giugno
        'Centro Sud': lambda d: uguale(d, turno=0, occupati=0, mezze=0, libere=0),              # senza turni
        'Poliambulatorio Mare': lambda d: uguale(d, fatti=0, non_presentati=0, pagamenti=0, cent=0) if d >= ferma
        else uguale(d)})                                                                        # aperta, senza visite
    q = con_storico(br, err, s)
    v = controlla_periodo(q, s, 'mese', 'numero_che_manca')
    nord, sud, mare, insieme_tre = v['crescita']
    ok('numero_che_manca, nella tabella: gli incassi su un anno fa a Centro Nord, le stanze a Centro Sud, i non '
       'presentati a Poliambulatorio Mare e gli incassi su un anno fa di tutte sono «—»',
       nord[5].startswith('▲') and nord[6] == '—' and sud[10:] == ['—'] * 3 and mare[1] == '0'
       and mare[7:10] == ['—'] * 3 and insieme_tre[6] == '—', v['crescita'])
    ok('numero_che_manca: Poliambulatorio Mare, che segna i pagamenti e non ne ha avuti, ha 0 €, e nel gruppo conta',
       mare[4:7] == ['0 €', '▼−100,0%−14.000 € male', '▼−100,0%−15.000 € male']
       and insieme_tre[4:6] == ['30.000 €', '▼−28,6%−12.000 € male'], (mare, insieme_tre))
    ok('numero_che_manca: la frase parla solo delle visite', re.match(r'150 visite in meno di un anno fa\. ', v['frase']),
       v['frase'])
    for i, k, sotto in ((1, 'incasso', ['su novembre']), (2, 'occupazione_perc', []), (3, 'non_presentati_perc', [])):
        scegli(q, i)
        v = controlla_periodo(q, s, 'mese', 'numero_che_manca', i)
        voce = {x[0]: x for x in v['striscia']}[k]
        ok('numero_che_manca, nella striscia della struttura n. %d: «%s» è «%s», %s' % (
            i, voce[2], voce[1], 'solo su novembre' if sotto else 'senza crescita'),
           (voce[1] == '—') == (not sotto) and [x for x in ('su novembre', ANNO) if x in ''.join(voce[3])] == sotto, voce)
    q.context.close()
    # il 2 novembre 2026 e' lunedi': il mese e' solo domenica 1, con tutte le strutture chiuse
    s = storico_di(date(2026, 11, 2), {'Centro Nord': cresce, 'Centro Sud': cala})
    q = con_storico(br, err, s)
    aperta_su = testo_di(q, '#titolo')
    scheda(q, 3)
    v = controlla_periodo(q, s, 'mese', 'numero_che_manca, nessun giorno aperto')
    ok('numero_che_manca, nessun giorno aperto: si apre su Mese scorso; Mese si può scegliere, «Novembre 2026, solo il '
       '1°», senza crescite e senza frase', aperta_su == 'Ottobre 2026' and v['titolo'] == 'Novembre 2026, solo il 1°'
       and v['frase'] is None and not any(x[3] for x in v['striscia']), (aperta_su, v))
    q.context.close()

    # ------------------------------------------------------------------------------------- apertura, in alto a destra
    s = tre['direzione']
    q = con_storico(br, err, s)
    v = q.evaluate(LEGGI)
    ok('apertura: su Mese, con tutte le strutture; in alto «dati fino a ieri»', (v['sopra'], v['titolo'], v['ora'])
       == ('Mese · Tutte le strutture', 'Dicembre 2026, dal 1° al 17', 'dati fino a ieri'), v)
    scheda(q, 1)
    scegli(q, 2)
    servi(q, storico_di(VENERDI, dict(TRE, **{'Clinica Collina': collina})), 'storico-direzione.json')
    q.click('#aggiorna')
    q.wait_for_selector('#strutture button:has-text("Clinica Collina")')
    finito(q)
    ok('apertura: scelte Settimana e Centro Sud, una lettura nuova non le cambia',
       q.evaluate(LEGGI)['sopra'] == 'Settimana · Centro Sud', q.evaluate(LEGGI)['sopra'])
    scheda(q, 0)
    ok('in alto a destra, in Oggi: «dati delle 10:31»', q.evaluate(LEGGI)['ora'] == 'dati delle 10:31')
    q.context.close()
    # «Aggiorna» con una lettura che non si puo' mostrare, o senza strutture, e poi con una buona
    q, buoni = con_storico(br, err, s), (s, oggi_di(VENERDI, s))
    scegli(q, 2)
    for i, nome in ((3, 'Mese'), (0, 'Oggi')):
        scheda(q, i)
        visti = []
        for nuovi in (('rotto', 'rotto'), buoni, (dict(s, strutture=[]), pacchetto()), buoni):
            servi(q, nuovi[0], 'storico-direzione.json')
            servi(q, nuovi[1])
            q.click('#aggiorna')
            finito(q)
            v = q.evaluate(LEGGI)
            visti.append((v['avvisi'], v['sopra'], bool(v['striscia'])))
            visti.append((voci(q, '#strutture')[1], testo_di(q, '#scelta option:checked')))
        ok('apertura, %s: con una lettura rotta, e con una senza strutture, Centro Sud resta scelto, nel menu e nella '
           'tendina del telefono; con quella buona dopo ci sono di nuovo i suoi numeri' % nome,
           visti[::2] == [(avvisi, nome + ' · Centro Sud', not avvisi)
                          for avvisi in ([NON_VALIDI], [], ['nessuna struttura da sommare'], [])]
           and visti[1::2] == [(['Centro Sud'], 'Centro Sud')] * 4, visti)
    q.context.close()
    ieri_l_altro = storico_di(VENERDI - UN_GIORNO, TRE)     # lo storico fatto ieri, che arriva fino al 16
    for larga, attesa in ((1440, 'dati fino al 16/12'), (390, 'fino al 16/12')):
        q = con_storico(br, err, ieri_l_altro, larga=larga, quando=alle(VENERDI))
        letta = q.locator('.stato:visible').all_text_contents()
        ok('in alto a destra, %d px, uno storico di ieri: «%s»' % (larga, attesa), letta == [attesa], letta)
        q.context.close()

    # ------------------------------------------------------------------------------------------------ primo_di_lunedi
    primo = date(2027, 3, 1)
    s = storico_di(primo, TRE)
    q = con_storico(br, err, s)
    ok('primo_di_lunedi: lunedì 1/3/2027 si apre su Mese scorso, «Febbraio 2027»',
       voci(q, '.lato [aria-label="Periodo"]')[1] == ['Mese scorso'] and testo_di(q, '#titolo') == 'Febbraio 2027')
    for i, k in enumerate(PERIODI, 1):
        scheda(q, i)
        for n in (2, 0):
            scegli(q, n)
            v = controlla_periodo(q, s, k, 'primo_di_lunedi', n)
    q.context.close()
    martedi = storico_di(primo + UN_GIORNO, TRE)
    q = con_storico(br, err, martedi)
    v = controlla_periodo(q, martedi, 'mese', 'primo_di_lunedi, il giorno dopo')
    ok('primo_di_lunedi, il giorno dopo: di nuovo su Mese, «Marzo 2027, solo il 1°»',
       v['titolo'] == 'Marzo 2027, solo il 1°', v['titolo'])
    scheda(q, 1)
    ok('primo_di_lunedi, il giorno dopo: «Settimana, solo lunedì 1 marzo 2027»',
       controlla_periodo(q, martedi, 'settimana', 'primo_di_lunedi, il giorno dopo')['titolo']
       == 'Settimana, solo lunedì 1 marzo 2027', testo_di(q, '#titolo'))
    q.context.close()
    # lunedi' 7 dicembre: domani e' festa e non si manda
    s = dict(storico_di(date(2026, 12, 7), TRE), prossimo='2026-12-09T07:30')
    q = con_storico(br, err, s)
    scheda(q, 1)
    v = q.evaluate(LEGGI)
    ok('appena_cominciata: i primi numeri arrivano il prossimo giorno in cui si manda, non per forza domani',
       v['avvisi'] == ['La settimana è appena cominciata: i primi numeri arrivano mercoledì 9/12'], v['avvisi'])
    q.context.close()
    # il PC si e' fermato quel lunedi': il venerdi' dopo il giorno detto e' passato
    q = con_storico(br, err, s, quando=alle(date(2026, 12, 11)))
    scheda(q, 1)
    v = q.evaluate(LEGGI)
    ok('appena_cominciata, con un giorno già passato: non si dice', 'La settimana è appena cominciata' in v['avvisi'],
       v['avvisi'])
    q.context.close()
    # «al 17» ma «all'8» e «all'11»: il 9/12 la pagina arriva all'8, e Clinica Collina ha cominciato l'11 novembre
    s = storico_di(date(2026, 12, 9), dict(TRE, **{
        'Clinica Collina': lambda d: uguale(d) if d >= date(2026, 11, 11) else None}))
    q = con_storico(br, err, s, quando=alle(date(2026, 12, 10)))
    v = q.evaluate(LEGGI)
    scegli(q, 4)
    scritte = [v['titolo'], v['ora'], v['manca'], *q.evaluate(CARTE)['mesi']['note']]
    scheda(q, 1)
    scritte.append(testo_di(q, '#titolo'))
    q.context.close()
    q = con_storico(br, err, s, larga=390)
    scegli(q, 1)
    scritte.append(q.evaluate(CARTE)['mesi']['tabelle'][0][1][0])
    ok("date_con_l_apostrofo: «all'8» e «dall'11», nei titoli, nelle note e nelle tabelle", scritte == [
        "Dicembre 2026, dal 1° all'8", "dati fino all'8/12",
        "Su un anno fa manca Clinica Collina, che ha numeri dall'11 novembre 2026. "
        "Su novembre manca Clinica Collina, che ha numeri dall'11 novembre 2026.",
        "Dicembre non è finito. Novembre comincia dall'11: non si confronta con un mese intero.",
        "Settimana dal 7 all'8 dicembre 2026", "Dicembrefino all'8"], scritte)
    q.context.close()

    # -------------------------------------------------------------------------------------------------- una_struttura
    s = storico_di(VENERDI, {'Centro Nord': TRE['Centro Nord']})
    for larga in (1440, 390):
        q = con_storico(br, err, s, larga=larga)
        v = controlla_periodo(q, s, 'mese', 'una_struttura, %d px' % larga)
        senza_scelta = [q.locator(x).is_visible() for x in ('#strutture', '#scelta')] == [False, False]
        ok('una_struttura, %d px: nel menu non c\'è il gruppo Strutture, né la riga «Tutte insieme», e il suo nome è %s'
           % (larga, 'in alto' if larga > 820 else 'al posto della scelta'),
           senza_scelta and v['sopra'] == 'Mese · Centro Nord' and [r[0] for r in v['crescita']] == ['Centro Nord']
           and q.locator('#crescita button').count() == 0
           and testo_di(q, '#percorso > span:nth-child(2)' if larga > 820 else '.telefono bdi') == 'Centro Nord', v)
        scheda(q, 0)
        v = controlla_oggi(q, oggi_di(VENERDI, s), s, 'una_struttura, %d px' % larga, stretta=larga < 820)
        ok('una_struttura, %d px, in Oggi: una riga sola' % larga, [r[0] for r in v['oggi']] == ['Centro Nord'], v)
        letto = [q.evaluate(dove_sta, 'Centro Nord')]
        scheda(q, 3)
        letto.append(q.evaluate(dove_sta, 'Centro Nord'))
        ok('una_struttura, %d px: il suo nome sta sempre dentro <bdi> e mai in un attributo' % larga,
           all(dentro >= 3 and not fuori and not attributi for dentro, fuori, attributi in letto), letto)
        q.context.close()

    # ------------------------------------------------------------------------------------------- struttura_non_valida
    for pubblico, s in tre.items():
        rotto = json.loads(json.dumps(s))
        rotto['strutture'][1]['periodi']['settimana']['appuntamenti']['totale'] += 1
        buone = dict(s, strutture=[s['strutture'][0], s['strutture'][2]])
        q = con_storico(br, err, rotto)
        for i, k in enumerate(PERIODI, 1):
            scheda(q, i)
            v, attesa = q.evaluate(LEGGI), attesa_periodo(buone, k)
            attesa['crescita'].insert(1, ['Centro Sud', 'dati non validi'])
            a = s['strutture'][1]['periodi']['settimana']['appuntamenti']['totale']
            motivo = 'Centro Sud, settimana: i cinque stati fanno %d, il totale è %d' % (a, a + 1)
            ok('struttura_non_valida, %s, %s: la nota rossa di Centro Sud %s il motivo, la sua riga «dati non validi», e '
               'le somme delle altre due' % (pubblico, NOMI_VISTE[k], 'con' if pubblico == 'direzione' else 'senza'),
               all(v[c] == x for c, x in attesa.items())
               and len(v['avvisi']) == 1 and v['avvisi'][0].startswith('Centro Sud · ' + NON_VALIDI)
               and (motivo in v['avvisi'][0] if pubblico == 'direzione' else v['avvisi'][0].endswith(NON_VALIDI)),
               (v['avvisi'], {c: (v[c], x) for c, x in attesa.items() if v[c] != x}))
        scheda(q, 0)
        v = controlla_oggi(q, oggi_di(VENERDI, s), buone, 'struttura_non_valida, %s, in Oggi' % pubblico)
        ok('struttura_non_valida, %s, in Oggi: chi è rotto solo nello storico ha i suoi numeri di oggi e nessuna nota; il '
           'confronto manca a lui e a tutte insieme' % pubblico, not v['avvisi'] and v['manca'] is None
           and v['frase'].endswith(' già fatti.') and not v['striscia'][0][3]
           and [r[2:4] == ['—', '—'] for r in v['oggi']] == [False, True, False, True]
           and [r[1] for r in v['oggi']] == ['78', '70', '62', '210'], v)
        scheda(q, 4)
        scegli(q, 2)
        v = q.evaluate(LEGGI)
        ok('struttura_non_valida, %s: scelta nel menu, la sua nota rossa e nessun numero suo' % pubblico,
           len(v['avvisi']) == 1 and v['avvisi'][0].startswith('Centro Sud · ' + NON_VALIDI) and not v['striscia']
           and v['frase'] is None and v['crescita'][1] == ['Centro Sud', 'dati non validi'], v)
        scegli(q, 1)
        v = q.evaluate(LEGGI)
        ok('struttura_non_valida, %s: scelta un\'altra, i suoi numeri e nessuna nota' % pubblico,
           not v['avvisi'] and v['striscia'] == attesa_periodo(s, 'mese_scorso', 1)['striscia'], v)
        q.context.close()
    rotto = json.loads(json.dumps(tre['direzione']))
    for st in rotto['strutture']:
        st['periodi']['settimana']['appuntamenti']['totale'] += 1
    q = con_storico(br, err, rotto, larga=390)
    v = q.evaluate(LEGGI)
    ok('struttura_non_valida, tutte: tre note rosse e «nessuna struttura da sommare», nessun numero',
       len(v['avvisi']) == 4 and v['avvisi'][3] == 'nessuna struttura da sommare' and not v['striscia'], v)
    q.context.close()

    # ----------------------------------------------------------------------------------------- larghezze, nomi_lunghi
    lunghi = {x * 80: TRE['Centro Nord'] for x in 'abcdefgh'}
    for prova, strutture_di, quante in (('larghezze', TRE, (360, 390, 768, 820, 1024, 1200, 1280, 1366, 1440, 1920)),
                                        ('nomi_lunghi', lunghi, (360, 768, 1280, 1920))):
        for pubblico in ('direzione', 'reparto'):
            s = con_stanze(tre[pubblico] if strutture_di is TRE else storico_di(VENERDI, strutture_di, pubblico))
            oggi = oggi_di(VENERDI, s)      # con il testo più lungo di «I prossimi giorni»
            oggi['strutture'][-1]['da_confermare'] = {'giorno': None, 'numero': 0}
            for larga in quante:
                q, fuori, visti, nomi_misure = con_storico(br, err, s, larga=larga, oggi=oggi), {}, [], []
                for i, k in enumerate(VISTE):
                    scheda(q, i)
                    fuori[k] = q.evaluate(FUORI)
                    visti.append(q.locator('#striscia').is_visible() and (k == 'oggi') != q.locator('.linea').is_visible())
                    nomi_misure.append(q.evaluate(SPEZZATI))
                scegli(q, 1)
                fuori['una scelta'] = q.evaluate(FUORI)
                ok('%s, %s, %d px: nelle cinque viste niente scorre di lato e nessuna tabella è tagliata' % (
                    prova, pubblico, larga), all(visti) and not any(fuori.values()), (visti, fuori))
                if larga <= 820 and strutture_di is TRE:
                    # a 768 e 820 px, con i caratteri di Windows, in qualche vista ci sta la tabella larga
                    schede = [v for v in nomi_misure if v]
                    ok('larghezze, %s, %d px: nelle schede delle strutture nessun nome di misura è spezzato a metà parola'
                       % (pubblico, larga), len(schede) >= (4 if larga < 768 else 1)
                       and {len(v) for v in schede} == {3 * (4 if pubblico == 'direzione' else 3)}
                       and not any(spezzato for v in schede for _, spezzato in v),
                       ([len(v) for v in schede], {nome for v in schede for nome, spezzato in v if spezzato}))
                q.context.close()
    # la finestra che cambia a pagina aperta, senza premere niente: la tabella diventa stretta, e poi di nuovo larga. 1330
    # e 1440 px stanno dalla stessa parte delle soglie di cruscotto.css: passandole Chromium rilegge anche i caratteri
    q, visti = con_storico(br, err, tre['direzione']), []
    for larga, sel in ((1330, '.schede-strutture'), (1440, 'section#crescita')):
        q.set_viewport_size({'width': larga, 'height': 900})
        aspetta(q, sel)
        visti.append((q.evaluate(LEGGI)['larga'], q.evaluate(FUORI)))
    ok('larghezze: stringendo la finestra la tabella larga diventa una scheda per struttura, e allargandola torna',
       visti == [(False, []), (True, [])], visti)
    q.evaluate("""() => { document.querySelector('#striscia').dataset.vecchia = '1';
        document.fonts.dispatchEvent(new Event('loadingdone')); }""")
    ok('larghezze: quando arrivano i caratteri, che possono essere più larghi di quelli di ripiego, si misura di nuovo',
       q.locator('#striscia:not([data-vecchia])').count() == 1)
    q.context.close()

    # ----------------------------------------------------------------------------------------------- ascolto_e_stampa
    q = con_storico(br, err, tre['direzione'], color_scheme='dark')
    ok('ascolto_e_stampa: all\'apertura la riga per chi ascolta è vuota',
       testo_di(q, '#detto') == '' and q.get_attribute('#detto', 'role') == 'status', testo_di(q, '#detto'))
    scheda(q, 1)
    v = q.evaluate(LEGGI)
    ok('ascolto_e_stampa: dopo una scelta dice dove si è, il titolo e la frase',
       v['frase'] and testo_di(q, '#detto') == 'Settimana · Tutte le strutture. Settimana dal 14 al 17 dicembre 2026. '
       + v['frase'], testo_di(q, '#detto'))
    scegli(q, 1)
    frase = q.evaluate(LEGGI)['frase']
    ok('ascolto_e_stampa: e così dopo aver scelto una struttura', testo_di(q, '#detto') ==
       'Settimana · Centro Nord. Settimana dal 14 al 17 dicembre 2026. ' + frase, testo_di(q, '#detto'))
    # le schede e le tabelle hanno un nome; le intestazioni dicono se sono di colonna o di riga; frecce e icone zitte
    nomi_per_chi_ascolta = """() => [[...document.querySelectorAll('#vista [aria-labelledby]')].map(s =>
            document.getElementById(s.getAttribute('aria-labelledby')).textContent),
        [...document.querySelectorAll('#vista table')].map(t => t.caption.textContent),
        document.querySelectorAll('#vista th:not([scope]), svg:not([aria-hidden]), .c i:not([aria-hidden])').length]"""
    nomi_visti = [q.evaluate(nomi_per_chi_ascolta)]
    q.set_viewport_size({'width': 390, 'height': 900})
    aspetta(q, '.schede-strutture')
    nomi_visti.append(q.evaluate(nomi_per_chi_ascolta))
    q.set_viewport_size({'width': 1440, 'height': 900})
    aspetta(q, 'section#crescita')
    scheda(q, 0)
    nomi_visti.append(q.evaluate(nomi_per_chi_ascolta))
    scheda(q, 1)
    titoli_sotto = ['Mese per mese', 'Giorno per giorno', 'Altri numeri', 'Come hanno pagato', 'Le stanze']
    tabelle_sotto = ['Visite e incassi mese per mese', 'Visite di ogni giorno', 'I numeri di ogni giorno',
                     'Altri numeri', 'Come hanno pagato', 'La crescita di ogni stanza']
    ok('ascolto_e_stampa: ogni scheda e ogni tabella ha il suo nome, e ogni intestazione dice di che cosa', nomi_visti == [
        [['Visite al giorno', 'La crescita, struttura per struttura'] + titoli_sotto, ['La crescita di ogni struttura'] + tabelle_sotto, 0],
        [['Visite al giorno'] + list(TRE) + titoli_sotto, [n + ': la crescita' for n in TRE] + tabelle_sotto, 0],
        [['Struttura per struttura', 'I prossimi giorni', 'Giorno per giorno'],
         ['Oggi, struttura per struttura', 'I prossimi giorni, struttura per struttura', 'Visite di ogni giorno'],
         0]], nomi_visti)
    # la vista si rifa' prima di stampare, larga quanto un A4 in piedi qualunque sia il foglio, e poi quando e' finita
    q.evaluate("""() => { const v = document.querySelector('#vista'), rifai = v.replaceChildren; let quante = 0;
        window.fogli = [];
        v.replaceChildren = (...parti) => { quante += 1; rifai.apply(v, parti); };
        for (const quando of ['beforeprint', 'afterprint']) addEventListener(quando, () =>
            fogli.push([quante, !document.querySelector('.schede-strutture')])); }""")
    for coricato in (False, True):
        q.pdf(format='A4', landscape=coricato)
    in_piedi, dopo, coricata, fine = q.evaluate('fogli')
    ok('ascolto_e_stampa: per la stampa la vista si rifà una volta sola, su un foglio in piedi o coricato, con la '
       'tabella stretta, che ci sta sempre; mentre si stampa sta ferma, e dopo torna com\'era',
       [in_piedi, dopo] == [[1, False], [2, True]] and [coricata[1], fine] == [False, [coricata[0] + 1, True]],
       (in_piedi, dopo, coricata, fine))
    scuro = q.evaluate('getComputedStyle(document.body).color')
    q.emulate_media(media='print')
    cornice = [q.locator(s).is_visible() for s in ('.lato', '.alto', '.telefono', '.basso', '#vista')]
    riga, colore = q.evaluate("""() => [getComputedStyle(document.querySelector('#crescita tr')).breakInside,
        getComputedStyle(document.body).color]""")
    ok('ascolto_e_stampa: su carta la cornice non si vede, la vista sì, una riga di tabella non si spezza fra due fogli, '
       'e i colori sono quelli chiari anche con l\'aspetto scuro',
       cornice == [False] * 4 + [True] and riga == 'avoid' and colore == 'rgb(18, 36, 74)' != scuro,
       (cornice, riga, colore, scuro))
    q.context.close()
    q = con_storico(br, err, storico_di(primo, TRE))
    scheda(q, 3)
    ok('ascolto_e_stampa: senza numeri dice perché', testo_di(q, '#detto').endswith(APPENA['mese']), testo_di(q, '#detto'))
    q.context.close()

    # -------------------------------------------------------------------------------------------------------- aspetto
    q = con_storico(br, err, tre['direzione'], color_scheme='dark')
    aspetto = """() => [document.documentElement.dataset.aspetto, getComputedStyle(document.body).backgroundColor,
        document.querySelector('#aspetto').textContent, localStorage.getItem('cruscotto-aspetto')]"""
    scuro, chiaro = 'rgb(20, 26, 33)', 'rgb(243, 246, 250)'
    visti = [q.evaluate(aspetto)]
    for che, attesa in (('light', ['chiaro', chiaro, 'Aspetto scuro', None]),
                        ('dark', ['scuro', scuro, 'Aspetto chiaro', None])):
        q.emulate_media(color_scheme=che)
        q.wait_for_function('x => document.documentElement.dataset.aspetto === x', arg=attesa[0], timeout=5000)
        visti.append(q.evaluate(aspetto))
        ok('aspetto: senza una scelta segue il dispositivo, anche a pagina aperta (%s)' % attesa[0],
           visti[-1] == attesa, visti[-1])
    ok('aspetto: con il dispositivo scuro la pagina si apre scura, e non salva niente',
       visti[0] == ['scuro', scuro, 'Aspetto chiaro', None], visti[0])
    q.click('#aspetto')
    ok('aspetto: «Aspetto chiaro» la fa chiara e se lo ricorda; il fuoco resta sul bottone, che ora dice «Aspetto scuro»',
       q.evaluate(aspetto) == ['chiaro', chiaro, 'Aspetto scuro', 'chiaro']
       and q.evaluate('document.activeElement.id') == 'aspetto', q.evaluate(aspetto))
    q.add_init_script("""new MutationObserver((_, o) => { if (document.body) {
        window.alla_nascita = document.documentElement.dataset.aspetto; o.disconnect(); } })
        .observe(document, {childList: true, subtree: true});""")
    apri(q)
    ok('aspetto: ricaricando resta quello scelto, e c\'è già quando nasce la pagina',
       q.evaluate(aspetto)[0] == q.evaluate('alla_nascita') == 'chiaro', (q.evaluate(aspetto), q.evaluate('alla_nascita')))
    q.context.close()
    q = nuova(br, err, color_scheme='dark')
    q.add_init_script("Object.defineProperty(window, 'localStorage', {get() { throw new Error('vietato'); }});")
    servi(q, tre['direzione'], 'storico-direzione.json')
    apri(q)
    visti = [q.evaluate('document.documentElement.dataset.aspetto')]
    q.click('#aspetto')
    visti.append(q.evaluate('document.documentElement.dataset.aspetto'))
    ok('aspetto: senza localStorage segue il dispositivo e si sceglie lo stesso, e i numeri ci sono',
       visti == ['scuro', 'chiaro'] and q.locator('#striscia').count() == 1, visti)
    q.context.close()

    # ------------------------------------------------------------------------------------------------------- tastiera
    q = con_storico(br, err, tre['direzione'])
    fuoco = "() => { const e = document.activeElement; return [e.dataset.scheda || e.id || e.tagName, e.textContent]; }"
    scheda(q, 1)
    visti = [q.evaluate(fuoco)]
    q.keyboard.press('Tab')
    q.keyboard.press('Enter')
    visti.append(q.evaluate(fuoco))
    ok('tastiera: dopo un clic nel menu, o Invio, il fuoco è ancora sulla voce scelta',
       visti == [['settimana', 'Settimana'], ['settimana_scorsa', 'Settimana scorsa']]
       and voci(q, '.lato [aria-label="Periodo"]')[1] == ['Settimana scorsa'], visti)
    scegli(q, 1)
    ok('tastiera: anche scegliendo una struttura', q.evaluate(fuoco)[1] == 'Centro Nord'
       and voci(q, '#strutture')[1] == ['Centro Nord'], q.evaluate(fuoco))
    scegli(q, 0)
    q.locator('#crescita tbody button').nth(1).focus()
    q.keyboard.press('Enter')
    ok('tastiera: il nome nella tabella porta alla struttura, con il fuoco sul titolo',
       q.evaluate(fuoco)[0] == 'titolo' and q.evaluate(LEGGI)['sopra'] == 'Settimana scorsa · Centro Sud'
       and voci(q, '#strutture')[1] == ['Centro Sud'], (q.evaluate(fuoco), q.evaluate(LEGGI)['sopra']))
    q.locator('#crescita tbody button').nth(2).focus()
    servi(q, diverso(tre['direzione']), 'storico-direzione.json')
    q.evaluate("document.querySelector('#striscia').dataset.vecchia = '1'")
    q.evaluate("document.querySelector('#aggiorna').click()")
    q.wait_for_selector('#striscia:not([data-vecchia])')
    finito(q)
    ok('tastiera: una lettura nuova rifà la vista, e il fuoco resta sul nome dov\'era',
       q.evaluate(fuoco)[1] == 'Poliambulatorio Mare', q.evaluate(fuoco))
    # «Aggiorna» con Invio: il bottone si spegne e perde il fuoco; la lettura resta ferma finche' la prova non la lascia
    for detto, altrove in (('torna su «Aggiorna»', None), ('se intanto è andato altrove resta lì', '.lato [data-scheda="mese"]')):
        fermi = []
        q.unroute('**/dati/storico-direzione.json')
        q.route('**/dati/storico-direzione.json', lambda r: fermi.append(r))
        q.focus('#aggiorna')
        q.keyboard.press('Enter')
        q.wait_for_function('() => document.activeElement === document.body', timeout=5000)
        if altrove:
            q.focus(altrove)
        for _ in range(100):
            if fermi:
                break
            q.wait_for_timeout(50)
        fermi[0].fulfill(status=200, content_type='application/json', body=json.dumps(tre['direzione']))
        finito(q)
        ok('tastiera: «Aggiorna» con Invio, a lettura finita il fuoco ' + detto,
           q.evaluate(fuoco)[0] == ('mese' if altrove else 'aggiorna'), q.evaluate(fuoco))
    q.context.close()
    # la tabella larga ha un bottone per struttura, quella stretta no: il fuoco resta sullo stesso comando
    q, visti = con_storico(br, err, tre['direzione']), {}
    for sel in ('#giorni summary', '.linea', '#striscia [data-misura=incasso]'):
        q.focus(sel)
        for detto, fai in (('1330 px', lambda: q.set_viewport_size({'width': 1330, 'height': 900})),
                           ('1440 px', lambda: q.set_viewport_size({'width': 1440, 'height': 900})),
                           ('stampa', lambda: q.pdf(format='A4'))):
            fai()
            aspetta(q, '.schede-strutture' if detto == '1330 px' else 'section#crescita')
            visti[sel, detto] = q.evaluate('s => document.querySelector(s) === document.activeElement', sel)
    ok('tastiera: se la finestra cambia, e dopo la stampa, il fuoco resta su «I numeri di ogni giorno», sulla linea o '
       'sul numero dov\'era', all(visti.values()), [k for k in visti if not visti[k]])

    # le schede strette non hanno i nomi da premere: il fuoco aspetta sul titolo, e ci torna con la tabella larga
    def alla_larghezza(larga):
        q.set_viewport_size({'width': larga, 'height': 900})
        aspetta(q, 'section#crescita' if larga == 1440 else '.schede-strutture')
        return q.evaluate(fuoco)

    q.locator('#crescita .apri').nth(1).focus()
    visti = [alla_larghezza(x)[0] for x in (1330, 390)] + [alla_larghezza(1440)]
    q.pdf(format='A4')
    visti.append(q.evaluate(fuoco))
    ok('tastiera: il fuoco sul nome di una struttura, dove il nome non si preme, va sul titolo; con la finestra di '
       'nuovo larga, e dopo la stampa, è ancora sul nome',
       visti == ['titolo', 'titolo'] + [['BUTTON', 'Centro Sud']] * 2, visti)
    visti = []
    for altrove in ('#aggiorna', '.linea'):
        q.locator('#crescita .apri').nth(1).focus()
        alla_larghezza(1330)
        q.focus(altrove)
        alla_larghezza(1440)
        visti.append(q.evaluate('s => document.querySelector(s) === document.activeElement', altrove))
        q.focus('#titolo')
        visti.append(alla_larghezza(1330)[0])
        visti.append(alla_larghezza(1440)[0])
    ok('tastiera: se intanto il fuoco è andato altrove resta lì, e il nome di prima non lo riprende più',
       visti == [True, 'titolo', 'titolo'] * 2, visti)
    q.context.close()

    # con le sole icone il nome si legge accanto: un title sarebbe un attributo fatto con i dati
    q = con_storico(br, err, tre['direzione'], larga=1024, alta=380)
    mare = q.locator('#strutture button').nth(3)
    nome_accanto = """b => { const n = b.querySelector('span'), mezzo = r => r.top + r.height / 2,
        x = n.getBoundingClientRect(), y = b.getBoundingClientRect();
        return n.contains(document.elementFromPoint(x.left + x.width / 2, mezzo(x)))
            && x.left >= y.right && Math.abs(mezzo(x) - mezzo(y)) < 1; }"""
    mare.scroll_into_view_if_needed()
    visti = [mare.evaluate(nome_accanto)]
    mare.hover()
    visti.append(mare.evaluate(nome_accanto))
    q.mouse.move(700, 200)
    visti.append(mare.evaluate(nome_accanto))
    q.locator('#strutture button').nth(2).focus()
    q.keyboard.press('Tab')
    visti.append(mare.evaluate(nome_accanto))
    ok('tastiera: a 1024 px il menu ha solo le icone, e il nome di una struttura si legge accanto alla sua, anche se il '
       'menu scorre, con il mouse sopra e con il fuoco',
       visti == [False, True, False, True] and q.evaluate("document.querySelector('.lato').scrollTop") > 0, visti)
    veste, visti = q.locator('#aspetto'), []
    veste.scroll_into_view_if_needed()
    veste.focus()
    for mossa in (lambda: None, lambda: q.keyboard.press('Enter'), veste.hover, veste.click):
        mossa()
        visti.append((veste.text_content(), veste.evaluate(nome_accanto)))
    ok('tastiera: a 1024 px «Aspetto» cambia nome, con Invio e con un clic, e il nome resta accanto alla sua icona',
       visti == [('Aspetto scuro', True), ('Aspetto chiaro', True), ('Aspetto chiaro', True), ('Aspetto scuro', True)],
       visti)
    q.evaluate('scrollTo(0, 300)')
    visti = [q.evaluate('scrollY')]
    mare.click()
    visti.append(q.evaluate('scrollY'))
    ok('tastiera: dopo una scelta la pagina torna in cima, dove c\'è la risposta', visti == [300, 0], visti)
    q.context.close()

    # ------------------ mesi_come_i_dati, giorni_come_i_dati, altri_come_i_dati, pagati_come_i_dati, stanze_come_i_dati
    def come_i_dati(q, s, prova, stretta=False):
        """In ogni periodo, per tutte insieme e per ogni struttura, le schede sotto la crescita sono quelle che la prova
        calcola dallo storico s, e tornano da se'. stretta: sul telefono, dove pero' una tabella larga che ci sta resta
        larga."""
        trovate = {c: [] for c in CARTE_ID}
        for i, k in enumerate(PERIODI, 1):
            scheda(q, i)
            for n in range(len(s['strutture']), -1, -1):
                scegli(q, n)
                viste, attese, larghe = q.evaluate(CARTE), attesa_carte(s, k, n, stretta), attesa_carte(s, k, n)
                attese.update({c: larghe[c] for c in ('mesi', 'stanze')
                               if stretta and viste[c] and larghe[c]
                               and viste[c]['tabelle'][0][0] == larghe[c]['tabelle'][0][0]})
                for c, che in diverse(viste, attese).items():
                    trovate[c].append((k, n, che))
                striscia = q.evaluate(LEGGI)['striscia']
                for c, *che in non_torna(viste, striscia, k.startswith('mese') and NOMI_MESI[int(
                        s['strutture'][0]['periodi'][k]['da'][5:7]) - 1].capitalize()) if striscia else ():
                    trovate[c].append((k, n, 'non torna da se\'', che))
        pagati = 'ogni modo di pagamento con la sua parte, e il totale' if s['pubblico'] == 'direzione' \
            else 'al Reparto la scheda non c\'è'
        for c, detto in zip(CARTE_ID, ('gli ultimi 13 mesi con le loro crescite, e la nota; quello del periodo è come '
                                       'la striscia',
                                       'le settimane con i loro colori, e i numeri di ogni giorno, che sommano alla '
                                       'striscia',
                                       'interventi, mezze giornate senza medico e disdetti', pagati,
                                       'ogni stanza con le sue crescite, mai sommate')):
            ok('%s_come_i_dati, %s: %s' % (c, prova, detto), not trovate[c], (len(trovate[c]), trovate[c][:1]))

    for pubblico in ('direzione', 'reparto'):
        with pg.expect_response(lambda r: '/dati/storico-' in r.url) as risposta:
            pg.goto(PAGINA + ('?pubblico=reparto' if pubblico == 'reparto' else ''))
        finito(pg)
        come_i_dati(pg, risposta.value.json(), 'programma di prova, ' + pubblico)
    # tre strutture con piu' stanze e piu' modi di pagamento; tre cominciate in giorni diversi; il primo del mese, che
    # e' anche lunedi': i mesi sono tutti finiti, e non ci sono ne' la settimana ne' il mese
    diverse_date = {'Centro Nord': cresce, 'Clinica Collina': collina, 'Diagnostica Lago': lago}
    for detto, quando, strutture_di in (('tre strutture', VENERDI, TRE), ('tre inizi diversi', VENERDI, diverse_date),
                                        ('il primo del mese', primo, TRE)):
        for pubblico in ('direzione', 'reparto'):
            s = con_stanze(storico_di(quando, strutture_di, pubblico))
            errori = pg.evaluate('p => CruscottoOnline.controlla(p)', s)
            ok('lo storico inventato con più stanze (%s, %s) passa il controllo della pagina' % (detto, pubblico),
               errori == [], errori[:3])
            for larga in (1440, 390):
                q = con_storico(br, err, s, larga=larga)
                come_i_dati(q, s, '%s, %s, %d px' % (detto, pubblico, larga), larga < 820)
                q.context.close()

    # ----------------------------------------------------------------------------- mese_a_meta: i numeri scritti qui
    non_finito = 'Dicembre non è finito: è confrontato con i primi 17 giorni degli altri mesi.'
    da_ottobre_12 = [['Mese', 'Giorni aperti', 'Visite', 'sul mese prima', 'Incassi', 'sul mese prima'],
                     ['Dicembre', '15', '150', '▲+7,1% poco', '15.000 €', '▲+7,1% poco'],
                     ['Novembre', '25', '250', '—', '25.000 €', '—'], ['Ottobre', '18', '180', '—', '18.000 €', '—']]
    da_ottobre_12_stretta = [['Mese', 'Visite', 'Incassi'],
                             ['Dicembrefino al 17', '150▲+7,1% poco', '15.000 €▲+7,1% poco'],
                             ['Novembre25 giorni aperti', '250—', '25.000 €—'], ['Ottobredal 12', '180—', '18.000 €—']]
    s = storico_di(VENERDI, {'Centro Nord': dal(date(2026, 10, 12))})
    for larga, tabella, sotto in ((1440, da_ottobre_12, ''),
                                  (390, da_ottobre_12_stretta, ' Sotto ogni numero, la crescita sul mese prima.')):
        q = con_storico(br, err, s, larga=larga)
        v = leggi_carta(q, 'mesi')
        ok('mese_a_meta, %d px: cominciata il 12 ottobre, né ottobre né novembre hanno la crescita, la nota dice '
           'perché, e la colonna su un anno fa non c\'è' % larga,
           v == carta('Visite e incassi di Centro Nord', [tabella], [
               non_finito + ' Ottobre comincia dal 12: non si confronta con un mese intero.' + sotto]), v)
        q.context.close()
    q = con_storico(br, err, storico_di(VENERDI, {'Centro Nord': dal(date(2026, 12, 7))}))
    v = leggi_carta(q, 'mesi')
    ok('mese_a_meta: cominciata in questo mese, c\'è solo lui, senza crescita',
       v['tabelle'][0][1:] == [['Dicembre', '10', '100', '—', '10.000 €', '—']] and v['note'] == [
           'Dicembre non è finito. Dicembre comincia dal 7: non si confronta con un mese intero.'], v)
    v = leggi_carta(q, 'giorni')['tabelle']
    ok('mese_a_meta: cominciata il 7 dicembre, i giorni partono da lì: prima mancano, non sono zero',
       v[0][1:] == [['14 dic'] + ['10 n4'] * 4 + ['', '', '40'], ['7 dic'] + ['10 n4'] * 6 + ['60']]
       and [r[0] for r in v[1][1:]] == ['%s %d/12' % (GIORNI[(g - 7) % 7][:3], g) for g in range(17, 6, -1)], v)
    q.context.close()
    q = con_storico(br, err, storico_di(primo + UN_GIORNO, {'Centro Nord': cresce}), larga=390)
    v = leggi_carta(q, 'mesi')
    ok('mese_a_meta: il 2 del mese si confronta «con il primo giorno degli altri mesi», e sotto il nome «solo il 1°»',
       [r[0] for r in v['tabelle'][0][1:2]] == ['Marzosolo il 1°'] and ''.join(v['note']).startswith(
           'Marzo non è finito: è confrontato con il primo giorno degli altri mesi.'), v)
    q.context.close()

    # ----------------------------------------- i pagamenti si segnano dal 10 dicembre: prima gli incassi non sono zero
    dal_10 = {'Centro Nord': lambda d: uguale(d) if d >= date(2026, 12, 10) else uguale(d, pagamenti=0, cent=None),
              'Centro Sud': uguale}
    q = con_storico(br, err, storico_di(VENERDI, dal_10))
    due_insieme = ['0,00 €0 pagamenti' if g in (6, 13) else
                   '1.000,00 €10 pagamenti' if g < 10 else '2.000,00 €20 pagamenti' for g in range(17, 0, -1)]
    da_sola = ['0,00 €0 pagamenti' if g == 13 else '—' if g < 10 else '1.000,00 €10 pagamenti' for g in range(17, 0, -1)]
    visti = []
    for n in (0, 1):
        scegli(q, n)
        visti.append([r[-1] for r in leggi_carta(q, 'giorni')['tabelle'][1][1:]])
    ok('giorni: prima che la struttura segnasse i pagamenti l\'incassato è «—», dopo una domenica è 0,00 €; per tutte '
       'insieme la somma di quelle che li segnano', visti == [due_insieme, da_sola], visti)
    q.context.close()
    # e un pagamento di prova di 80 € il 2 novembre: vale per il suo giorno, non per quelli dopo. Un'altra li segna
    # davvero da quel giorno, un lunedi': la domenica prima non si sanno ancora
    nov_2 = date(2026, 11, 2)
    s = storico_di(VENERDI, {
        'Centro Nord': lambda d: uguale(d, pagamenti=1, cent=8000) if d == nov_2 else dal_10['Centro Nord'](d),
        'Centro Sud': lambda d: uguale(d) if d >= nov_2 else uguale(d, pagamenti=0, cent=None)})
    q, visti = con_storico(br, err, s), []
    for i, n in ((3, 1), (4, 1), (4, 2)):
        scheda(q, i)
        scegli(q, n)
        visti.append([r[-1] for r in leggi_carta(q, 'giorni')['tabelle'][1][1:]])
    ok('giorni: un pagamento di prova di 80 € il 2 novembre è nel suo giorno, e fino al 9 dicembre gli incassi sono '
       '«—», mai «0,00 €»', visti[:2] == [da_sola, ['—'] * 28 + ['80,00 €1 pagamento', '—']], visti)
    da_lunedi_2 = ['0,00 €0 pagamenti' if g in (8, 15, 22, 29) else '1.000,00 €10 pagamenti' for g in range(30, 1, -1)]
    ok('giorni: chi segna i pagamenti da lunedì 2 novembre domenica 1° ha «—», e nelle domeniche dopo 0,00 €',
       visti[2] == da_lunedi_2 + ['—'], visti[2])
    q.context.close()

    # -------------------------------------------------------------------------------------------------- mese_chiuso
    def chiusa_ad_agosto(*anni):
        return lambda d: dict(CHIUSO) if d.month == 8 and d.year in anni else uguale(d)

    s = storico_di(VENERDI, {'Centro Nord': chiusa_ad_agosto(2026)})
    for larga, attese in ((1440, [['Agosto', 'chiuso', '0', '—', '—', '—', '—', '—'],
                                  ['Settembre', '26', '260', '—', '=0,0% poco', '26.000 €', '—', '=0,0% poco']]),
                          (390, [['Agostochiuso', '0—', '——'], ['Settembre26 giorni aperti', '260—', '26.000 €—']])):
        q = con_storico(br, err, s, larga=larga)
        righe = [r for m in ('Agosto', 'Settembre') for r in leggi_carta(q, 'mesi')['tabelle'][0][1:]
                 if r[0].startswith(m)]
        strani = re.findall('NaN|Infinity|undefined|100,0%', testo_di(q, '#mesi'))
        ok('mese_chiuso, %d px: agosto senza giorni aperti è «chiuso», e né lui né settembre hanno la crescita sul mese '
           'prima; niente «NaN», «Infinity» o «−100,0%%»' % larga, righe == attese and not strani, (righe, strani))
        q.context.close()
    s = storico_di(VENERDI, dict.fromkeys(('Centro Nord', 'Centro Sud'), chiusa_ad_agosto(2026)))
    q = con_storico(br, err, s)
    v = leggi_carta(q, 'mesi')
    righe = [r for r in v['tabelle'][0] if r[0] in ('Agosto', 'Settembre')]
    ok('mese_chiuso: se ad agosto erano chiuse tutte, per tutte insieme è come per una sola, e la nota non le nomina',
       righe == [['Settembre', '26', '520', '—', '=0,0% poco', '52.000 €', '—', '=0,0% poco'],
                 ['Agosto', 'chiuso', '0', '—', '—', '—', '—', '—']] and v['note'] == [non_finito], (righe, v['note']))
    q.context.close()

    # ------------------------------------------------------------------------------------- struttura_nuova_nei_mesi
    # il 1° marzo 2026 e' domenica: Clinica Collina comincia con il mese intero
    s = storico_di(VENERDI, {'Centro Nord': cresce, 'Clinica Collina': dal(date(2026, 3, 1))})
    q = con_storico(br, err, s)
    v = leggi_carta(q, 'mesi')
    senza = [[r[0] for r in v['tabelle'][0][1:] if r[c] == '—'] for c in (3, 4, 6, 7)]
    da_marzo = [m.capitalize() for m in NOMI_MESI[:1:-1]]
    ok('struttura_nuova_nei_mesi: insieme a una che comincia a marzo, «—» sul mese prima solo in marzo e su un anno fa '
       'da marzo a dicembre; la nota dice quale e da quando', senza == [['Marzo'], da_marzo] * 2
       and [r[0] for r in v['tabelle'][0][-3:]] == ['Febbraio', 'Gennaio', 'Dicembre 2025'] and v['note'] == [
           non_finito + ' Un mese si confronta solo con le stesse strutture: Clinica Collina ha numeri dal 1 marzo '
                        '2026.'], (senza, v['note']))
    scegli(q, 2)
    v = leggi_carta(q, 'mesi')
    ok('struttura_nuova_nei_mesi: scelta lei, dieci mesi, «—» solo in marzo, senza la colonna su un anno fa',
       len(v['tabelle'][0]) == 11 and [r[0] for r in v['tabelle'][0] if '—' in r] == ['Marzo']
       and ANNO not in v['tabelle'][0][0] and v['note'] == [non_finito], v)
    scegli(q, 1)
    v = leggi_carta(q, 'mesi')
    ok('struttura_nuova_nei_mesi: scelta l\'altra, tutti i mesi hanno le due crescite',
       len(v['tabelle'][0]) == 14 and not any('—' in r for r in v['tabelle'][0]) and v['note'] == [non_finito], v)
    q.context.close()
    # una chiusa per tutto agosto in quel mese non c'e': tutte insieme sono l'altra, e non calano perche' era in ferie
    non_ha_aperto = ' Un mese si confronta solo con le stesse strutture: Centro Sud non ha aperto in %s.'
    sotto = ' Sotto ogni numero, la crescita sul mese prima.'
    in_due = ['Agosto26 giorni aperti', '520▼−3,7% poco', '52.000 €▼−3,7% poco']
    for detto, sud, larga, agosto, vuoti, nota_sud in (
            ('chiusa ad agosto', chiusa_ad_agosto(2026), 1440,
             ['Agosto', '26', '260', '—', '—', '26.000 €', '—', '—'],
             [['Settembre', 'Agosto'], ['Agosto']] * 2, non_ha_aperto % 'agosto'),
            ('chiusa ad agosto di un anno prima', chiusa_ad_agosto(2025), 1440,
             ['Agosto', '26', '520', '▼−3,7% poco', '—', '52.000 €', '▼−3,7% poco', '—'],
             [[], ['Agosto']] * 2, non_ha_aperto % 'agosto 2025'),
            ('chiusa tutti e due gli agosto', chiusa_ad_agosto(2025, 2026), 1440,
             ['Agosto', '26', '260', '—', '=0,0% poco', '26.000 €', '—', '=0,0% poco'],
             [['Settembre', 'Agosto'], []] * 2, non_ha_aperto % 'agosto 2025 e in agosto'),
            ('chiusa ad agosto', chiusa_ad_agosto(2026), 390, ['Agosto26 giorni aperti', '260—', '26.000 €—'], None,
             non_ha_aperto % 'agosto' + sotto),
            # sul telefono la crescita su un anno fa non c'e': chi manca solo li' non serve dirlo
            ('chiusa ad agosto di un anno prima', chiusa_ad_agosto(2025), 390, in_due, None, sotto),
            ('cominciata il 10 aprile 2025', dal(date(2025, 4, 10)), 390, in_due, None, sotto)):
        q = con_storico(br, err, storico_di(VENERDI, {'Centro Nord': uguale, 'Centro Sud': sud}), larga=larga)
        v = leggi_carta(q, 'mesi')
        righe = v['tabelle'][0][1:]
        visti = [r for r in righe if r[0].startswith('Agosto')], v['note'], vuoti and [
            [r[0] for r in righe if r[c] == '—'] for c in (3, 4, 6, 7)]
        ok('struttura_nuova_nei_mesi, %d px, Centro Sud %s: un mese è la somma di quelle aperte e si confronta solo se '
           'sono le stesse; la nota dice chi manca, se in tabella manca un confronto' % (larga, detto),
           visti == ([agosto], [non_finito + nota_sud], vuoti), visti)
        q.context.close()

    q = con_storico(br, err, storico_di(VENERDI, {'Clinica Collina': collina, 'Centro Nord': uguale}), larga=390)
    v = [r[0] for r in leggi_carta(q, 'mesi')['tabelle'][0] if r[0].startswith('Marzo')]
    ok('struttura_nuova_nei_mesi: la prima della lista ha cominciato il 12 marzo, ma marzo di tutte insieme comincia '
       'dal 1°', v == ['Marzo26 giorni aperti'], v)
    q.context.close()

    # ------------------------------------------------------------------------------------------- chi_c_e_nel_gruppo
    # Una struttura che non usa ancora il programma in un periodo non c'e', ne' nelle somme ne' nei confronti. Le altre
    # due fanno 150 visite e 15.000 € nel mese, 140 e 14.000 nei primi 17 giorni di novembre, 120 e 12.000 un anno fa
    s = con_stanze(storico_di(VENERDI, {'Centro Nord': cresce, 'Centro Sud': cresce, 'Poliambulatorio Mare': vuota}))
    q = con_storico(br, err, s)
    v, mesi = controlla_periodo(q, s, 'mese', 'chi_c_e_nel_gruppo, una mai usata'), leggi_carta(q, 'mesi')
    ok('chi_c_e_nel_gruppo: una mai usata ha «nessun dato del periodo», e le altre due insieme si confrontano come '
       'senza di lei', v['crescita'][2:] == [['Poliambulatorio Mare', 'nessun dato del periodo'], [
           'Tutte insieme', '300', '▲+7,1%+20 poco', '▲+25,0%+60 bene', '30.000 €', '▲+7,1%+2.000 € poco',
           '▲+25,0%+6.000 € bene', '9,1%', '=0,0punti poco', '▼−2,0punti bene', '50,0%', '=0,0punti poco',
           '=0,0punti poco']] and (v['frase'], v['manca']) == (
               '60 visite e 6.000 € in più di un anno fa. Crescono Centro Nord e Centro Sud. Su novembre: +20 visite '
               '(+7,1%), con 1 giorno aperto in più.', None), v)
    ok('chi_c_e_nel_gruppo: anche nei mesi, dove dicembre ha i numeri della striscia, e nella linea',
       mesi['tabelle'][0][1] == ['Dicembre', '15', '300', '▲+7,1% poco', '▲+25,0% bene', '30.000 €', '▲+7,1% poco',
                                 '▲+25,0% bene']
       and not any('—' in r for r in mesi['tabelle'][0]) and mesi['note'] == [non_finito]
       and not controlla_linea(q, s, 'mese'), (mesi, controlla_linea(q, s, 'mese')))
    come_i_dati(q, s, 'una mai usata')
    scheda(q, 3)
    scegli(q, 3)
    v = q.evaluate(LEGGI)
    ok('chi_c_e_nel_gruppo: scelta lei, «nessun dato del periodo» e nessun numero suo',
       v['avvisi'] == ['nessun dato del periodo'] and not v['striscia'] and not any(q.evaluate(CARTE).values()), v)
    q.context.close()
    q, visti = con_storico(br, err, storico_di(VENERDI, dict.fromkeys(TRE, vuota))), []
    for i in range(5):
        scheda(q, i)
        visti.append((q.evaluate(LEGGI)['avvisi'], [c for c, x in q.evaluate(CARTE).items() if x]))
    ok('chi_c_e_nel_gruppo: se non ne è usata nessuna ogni periodo dice «nessun dato del periodo», e in Oggi «Giorno '
       'per giorno» non c\'è', visti == [([], [])] + [(['nessun dato del periodo'], [])] * 4, visti)
    q.context.close()
    s = con_stanze(storico_di(VENERDI, {'Centro Nord': cresce, 'Clinica Collina': dal(date(2026, 12, 10))}))
    q = con_storico(br, err, s)
    come_i_dati(q, s, 'una cominciata dopo il mese scorso')
    scheda(q, 4)
    scegli(q, 0)
    v, viste = controlla_periodo(q, s, 'mese_scorso', 'chi_c_e_nel_gruppo, una cominciata dopo'), q.evaluate(CARTE)
    ok('chi_c_e_nel_gruppo: una cominciata dopo il periodo lì non c\'è, e non toglie il confronto all\'altra',
       [r[1:4] for r in v['crescita']] == [['250', '▼−7,4%−20 poco', '▲+25,0%+50 bene'], ['nessun dato del periodo'],
                                           ['250', '▼−7,4%−20 poco', '▲+25,0%+50 bene']] and v['manca'] is None, v)
    ok('chi_c_e_nel_gruppo: c\'è nelle settimane e nei mesi da quando ha cominciato',
       viste['giorni']['tabelle'][0][1] == ['14 dic'] + ['20 n4'] * 4 + ['', '', '80']
       and [r[:3] for r in viste['mesi']['tabelle'][0][1:3]] == [['Dicembre', '15', '220'], ['Novembre', '25', '250']],
       (viste['giorni'], viste['mesi']))
    q.context.close()

    # -------------------------------------------------------------------------------------------- incassi_del_gruppo
    # Gli incassi di tutte insieme sono di chi segna i pagamenti, e si confrontano se nei due periodi li segnavano le
    # stesse. Le visite no: qui ognuna ne fa come sopra, e sono sempre 450 su 420 e su 360
    def cassa_dal(primo_):
        return lambda d: cresce(d) if d >= primo_ else dict(cresce(d), pagamenti=0, cent=None)

    mai, da_marzo_2, dal_10_11, dal_10_12 = (cassa_dal(d) for d in (
        VENERDI, date(2026, 3, 2), date(2026, 11, 10), date(2026, 12, 10)))
    non_segna = 'Poliambulatorio Mare non segna i pagamenti: negli incassi non c\'è.'
    mare_no = 'Gli incassi non si confrontano: Poliambulatorio Mare non segnava ancora i pagamenti.'
    un_anno_fa = 'Su un anno fa gli incassi non si confrontano: Centro Sud '
    stesse = ' Un mese si confronta solo con le stesse strutture: '
    nei_mesi, mare_da = stesse + 'Centro Sud ha gli incassi da marzo 2026.', 'Poliambulatorio Mare ha gli incassi da '
    # nel mese scorso, chi ha cominciato dopo «non segnava ancora»: non e' vero che non li segna
    scorso = {'una dal 10 dicembre': 'Poliambulatorio Mare non segnava ancora i pagamenti: negli incassi non c\'è.',
              'due dal 10 dicembre': 'Centro Sud e Poliambulatorio Mare non segnavano ancora i pagamenti: negli '
                                     'incassi non ci sono.',
              'una dal 10 dicembre e una mai': non_segna + ' Centro Sud non segnava ancora i pagamenti: negli incassi '
                                                           'non c\'è.'}
    scorso['una da marzo e una dal 10 dicembre'] = '%s %snon segnava ancora i pagamenti.' % (
        scorso['una dal 10 dicembre'], un_anno_fa)
    for detto, strutture_di, incassi, sotto, nota_mesi in (
            ('una non li segna', (cresce, cresce, mai), ['30.000 €', '▲+7,1%+2.000 € poco', '▲+25,0%+6.000 € bene'],
             non_segna, ''),
            ('due non li segnano', (cresce, mai, mai), ['15.000 €', '▲+7,1%+1.000 € poco', '▲+25,0%+3.000 € bene'],
             'Centro Sud e Poliambulatorio Mare non segnano i pagamenti: negli incassi non ci sono.', ''),
            ('non li segna nessuna', (mai, mai, mai), ['—'] * 3, None, ''),
            ('una li segna da marzo', (cresce, da_marzo_2, cresce), ['45.000 €', '▲+7,1%+3.000 € poco', '—'],
             un_anno_fa + 'non segnava ancora i pagamenti.', nei_mesi),
            ('li segnano tutte da marzo', (da_marzo_2,) * 3, ['45.000 €', '▲+7,1%+3.000 € poco', '—'], None, ''),
            # novembre e dicembre hanno i numeri della striscia: gli incassi dal 10 ci sono gia', 18.000 e 7.000 euro
            ('una dal 10 novembre', (cresce, cresce, dal_10_11), ['45.000 €', '—', '—'], mare_no,
             stesse + mare_da + 'novembre 2026.'),
            ('una dal 10 dicembre', (cresce, cresce, dal_10_12), ['37.000 €', '—', '—'], mare_no,
             stesse + mare_da + 'dicembre 2026.'),
            ('due dal 10 dicembre', (cresce, dal_10_12, dal_10_12), ['29.000 €', '—', '—'],
             'Gli incassi non si confrontano: Centro Sud e Poliambulatorio Mare non segnavano ancora i pagamenti.',
             stesse + 'Centro Sud ha gli incassi da dicembre 2026, ' + mare_da + 'dicembre 2026.'),
            ('una dal 10 dicembre e una mai', (cresce, dal_10_12, mai), ['22.000 €', '—', '—'], non_segna
             + ' Gli incassi non si confrontano: Centro Sud non segnava ancora i pagamenti.',
             stesse + 'Centro Sud ha gli incassi da dicembre 2026.'),
            ('una da marzo e una dal 10 dicembre', (cresce, da_marzo_2, dal_10_12), ['37.000 €', '—', '—'],
             un_anno_fa + 'e Poliambulatorio Mare non segnavano ancora i pagamenti. Su novembre gli incassi non si '
             'confrontano: Poliambulatorio Mare non segnava ancora i pagamenti.',
             nei_mesi[:-1] + ', ' + mare_da + 'dicembre 2026.'),
            ('una da marzo e una mai', (cresce, da_marzo_2, mai), ['30.000 €', '▲+7,1%+2.000 € poco', '—'],
             non_segna + ' ' + un_anno_fa + 'non segnava ancora i pagamenti.', nei_mesi)):
        s = con_stanze(storico_di(VENERDI, dict(zip(TRE, strutture_di))))
        q = con_storico(br, err, s)
        v, note = controlla_periodo(q, s, 'mese', 'incassi_del_gruppo, ' + detto), leggi_carta(q, 'mesi')['note']
        ok('incassi_del_gruppo, %s: tutte insieme %s; %s' % (detto, ' '.join(incassi), sotto or 'nessuna riga sotto'),
           v['crescita'][-1][1:7] == ['450', '▲+7,1%+30 poco', '▲+25,0%+90 bene'] + incassi and v['manca'] == sotto
           and note == [non_finito + nota_mesi], (v['crescita'][-1], v['manca'], note))
        scheda(q, 4)
        v, attesa = q.evaluate(LEGGI)['manca'], scorso.get(detto, sotto)
        ok('incassi_del_gruppo, %s: nel mese scorso %s' % (detto, attesa or 'nessuna riga sotto'), v == attesa, v)
        come_i_dati(q, s, 'gli incassi, ' + detto)
        if detto == 'una da marzo e una mai':
            scheda(q, 3)
            scegli(q, 0)
            ok('incassi_del_gruppo: nella riga sotto i nomi stanno dentro <bdi>',
               q.locator('#manca bdi').all_text_contents() == ['Poliambulatorio Mare', 'Centro Sud'])
            ok('incassi_del_gruppo: nella linea, prima di marzo, ci sono solo gli incassi di chi li segnava',
               not controlla_linea(q, s, 'mese'), controlla_linea(q, s, 'mese'))
            mesi = {r[0]: r[5] for r in leggi_carta(q, 'mesi')['tabelle'][0][1:]}
            ok('incassi_del_gruppo: e così nei mesi: febbraio, 24 giorni di una, e marzo, 26 giorni di due',
               (mesi['Febbraio'], mesi['Marzo']) == ('24.000 €', '52.000 €'), mesi)
            scegli(q, 3)
            v, viste = controlla_periodo(q, s, 'mese', 'incassi_del_gruppo', 3), q.evaluate(CARTE)
            ok('incassi_del_gruppo: scelta quella che non li segna gli incassi sono «—» dappertutto, mai «0 €»',
               v['striscia'][1] == ['incasso', '—', 'incassati', []] and v['manca'] is None
               and {r[5] for r in viste['mesi']['tabelle'][0][1:]} == {r[3] for r in viste['giorni']['tabelle'][1][1:]}
               == {'—'} and viste['pagati']['note'] == ['nessun pagamento nel periodo'], (v, viste))
        q.context.close()
    q = con_storico(br, err, storico_di(VENERDI, {'Centro Sud': da_marzo_2}))
    v = leggi_carta(q, 'mesi')
    ok('incassi_del_gruppo: una sola, che li segna da marzo, su un anno fa ha la colonna delle visite e non quella '
       'degli incassi', v['tabelle'][0][0] == ['Mese', 'Giorni aperti', 'Visite', 'sul mese prima', ANNO, 'Incassi',
                                         'sul mese prima'] and v['note'] == [non_finito], v)
    q.context.close()
    s = storico_di(VENERDI, dict(zip(TRE, (cresce, da_marzo_2, mai))), 'reparto')
    q, pulito = con_storico(br, err, s), []
    for i in range(5):
        scheda(q, i)
        pulito.append((q.evaluate(SENZA_INCASSI), 'pagament' in q.content().lower(), q.evaluate(LEGGI)['manca']))
    ok('incassi_del_gruppo: al Reparto niente di tutto questo, nemmeno le parole', pulito == [(True, False, None)] * 5,
       pulito)
    q.context.close()

    # -------------------------------------------------------------------------------------------- chiusa_ma_con_numeri
    # Una struttura chiusa che il 10 dicembre ha dei numeri lo stesso: sono nel totale, ma non sono una crescita. Centro
    # Nord ha 15 disdetti e 15 interventi nel mese, 14 nei primi 17 giorni di novembre e 15 un anno fa; e a novembre un
    # appuntamento mai segnato, troppo poco per una nota
    def lavora(d):
        return uguale(d, disdetti=1, interventi=1, da_segnare=int(d == date(2026, 11, 10)),
                      **{} if d.year == 2026 else dict(fatti=8, pagamenti=8, cent=80000))

    def chiusa_dal(primo_, **suoi):
        return lambda d: lavora(d) if d < primo_ else dict(CHIUSO, **suoi if d == date(2026, 12, 10) else {})

    da_un_anno, bonifico = date(2025, 11, 1), dict(pagamenti=1, cent=500000)
    crescono = {c: [c, '15', '▲+7,1% poco', '=0,0% poco'] for c in (
        'Interventi di sala', 'Mezze giornate senza medico', 'Disdetti')}
    for detto, accanto, soldi, incassi, altri_, manca in (
            ('con un bonifico, sei disdetti e due interventi',
             [chiusa_dal(da_un_anno, disdetti=6, interventi=2, **bonifico)], '', ['20.000 €', '—', '—'],
             {'Interventi di sala': ['17', '—', '—'], 'Disdetti': ['21', '—', '—']},
             'Gli incassi non si confrontano: Centro Sud in questo periodo non ha aperto, ma ne ha.'),
            ('con sei disdetti', [chiusa_dal(da_un_anno, disdetti=6)], 'e 3.000 € ',
             ['15.000 €', '▲+7,1%+1.000 € poco', '▲+25,0%+3.000 € bene'], {'Disdetti': ['21', '—', '—']}, None),
            ('due con un bonifico', [chiusa_dal(da_un_anno, **bonifico)] * 2, '', ['25.000 €', '—', '—'], {},
             'Gli incassi non si confrontano: Centro Sud e Poliambulatorio Mare in questo periodo non hanno aperto, '
             'ma ne hanno.')):
        s = con_stanze(storico_di(VENERDI, dict(zip(TRE, [lavora] + accanto))))
        q = con_storico(br, err, s)
        v = controlla_periodo(q, s, 'mese', 'chiusa_ma_con_numeri, ' + detto)
        visti = [v['crescita'][-1][1:7], leggi_carta(q, 'altri')['tabelle'][0][1:], v['frase'], v['manca']]
        ok('chiusa_ma_con_numeri, %s: tutte insieme 150 visite che crescono, %s; e %s' % (
            detto, ' '.join(incassi), ', '.join('%s %s' % (c, ' '.join(x)) for c, x in altri_.items()) or 'il resto'),
           visti == [['150', '▲+7,1%+10 poco', '▲+25,0%+30 bene'] + incassi,
                     [[c] + altri_[c] if c in altri_ else riga for c, riga in crescono.items()],
                     '30 visite %sin più di un anno fa. Cresce Centro Nord. Su novembre: +10 visite (+7,1%%), con 1 '
                     'giorno aperto in più.' % soldi, manca], visti)
        if len(altri_) > 1:
            come_i_dati(q, s, 'chiusa ma con dei numeri')
            scheda(q, 3)
            scegli(q, 0)
            visti = controlla_linea(q, s, 'mese')
            ok('chiusa_ma_con_numeri: anche nella linea', not visti, visti)
        q.context.close()
    # chiusa da novembre: un anno fa lavorava, e li' manca lei; con novembre si confrontano le visite, gli incassi no.
    # Con delle visite in un giorno di chiusura non si confrontano ne' quelle ne' i non presentati, nemmeno se in
    # percentuale sono gli stessi o se non ne ha; e senza crescita niente nota su quello che non e' stato segnato
    soldi = ['15.000 €', '▲+7,1%+1.000 € poco', '▲+25,0%+3.000 € bene']
    for detto, primo_, suoi, riga, manca in (
            ('chiusa da novembre, con un bonifico', date(2026, 11, 1), bonifico,
             ['150', '▲+7,1%+10 poco', '—', '20.000 €', '—', '—', '9,1%', '=0,0punti poco', '—'],
             'Su un anno fa manca Centro Sud, che in questo periodo non ha aperto. Su novembre gli incassi non si '
             'confrontano: Centro Sud in questo periodo non ha aperto, ma ne ha.'),
            ('con dieci visite e un non presentato', da_un_anno, dict(fatti=10, non_presentati=1),
             ['160', '—', '—'] + soldi + ['9,1%', '—', '—'], None),
            ('con due visite', da_un_anno, dict(fatti=2), ['152', '—', '—'] + soldi + ['9,0%', '—', '—'], None)):
        s = storico_di(VENERDI, {'Centro Nord': lavora, 'Centro Sud': chiusa_dal(primo_, **suoi)})
        q = con_storico(br, err, s)
        v = controlla_periodo(q, s, 'mese', 'chiusa_ma_con_numeri, ' + detto)
        visti = v['crescita'][-1][1:10], v['manca'], v['avvisi']
        ok('chiusa_ma_con_numeri, %s: tutte insieme %s; %s' % (detto, ' '.join(riga), manca or 'nessuna riga sotto'),
           visti == (riga, manca, []), visti)
        q.context.close()

    # -------------------------------------------------------------------------------------------- solo_sala_operatoria
    # Due interventi al giorno, e negli ambulatori niente: 30 nel mese, 50 a novembre. Conta solo per quelli, e non
    # toglie all'altra il confronto delle visite; se segna anche i pagamenti, 500 euro al giorno, sono nel totale. Gli
    # ambulatori di Clinica Collina cominciano il 10 dicembre, e gli interventi di novembre restano contati
    def solo_sala(d, **altro):
        return CHIUSO if d.weekday() == 6 else dict(vuota(d), interventi=2, **altro)

    paga = functools.partial(solo_sala, pagamenti=1, cent=50000)
    non_segna = ' pagamenti: negli incassi non c\'è.'
    for pubblico, nome, di, attesi in (
            ('direzione', 'Centro Sud', solo_sala, {
                'mese': ('45', '15.000 €', 'Centro Sud non segna i' + non_segna),
                'mese_scorso': ('75', '25.000 €', 'Centro Sud non segna i' + non_segna)}),
            ('direzione', 'Centro Sud', paga, {'mese': (
                '45', '22.500 €',
                'Gli incassi non si confrontano: Centro Sud in questo periodo non ha aperto, ma ne ha.')}),
            ('direzione', 'Clinica Collina', lambda d: uguale(d, interventi=2) if d >= date(2026, 12, 10)
             else solo_sala(d), {
                 'mese_scorso': ('75', '25.000 €', 'Clinica Collina non segnava ancora i' + non_segna)}),
            ('reparto', 'Centro Sud', solo_sala, {'mese': ('45', None, None)})):
        s = storico_di(VENERDI, {'Centro Nord': lavora, nome: di}, pubblico)
        q, diversi = con_storico(br, err, s), {}
        prova = 'solo_sala_operatoria, %s, %s' % (nome, 'con i pagamenti' if di == paga else pubblico)
        for k, (interventi, incasso, manca) in attesi.items():
            scheda(q, PERIODI.index(k) + 1)
            v = controlla_periodo(q, s, k, prova)
            visti = [leggi_carta(q, 'altri')['tabelle'][0][1], v['crescita'][-1][1:4], v['manca'],
                     v['crescita'][-1][4] if incasso else None]
            ok('%s, %s: tutte insieme %s interventi, e le visite si confrontano' % (prova, NOMI_VISTE[k], interventi),
               visti == [['Interventi di sala', interventi, '—', '—'], {
                   'mese': ['150', '▲+7,1%+10 poco', '▲+25,0%+30 bene'],
                   'mese_scorso': ['250', '▼−7,4%−20 poco', '▲+25,0%+50 bene']}[k], manca, incasso], visti)
        come_i_dati(q, s, prova)
        for i, k in enumerate(PERIODI, 1):
            scheda(q, i)
            for n in (1, 2, 0):
                scegli(q, n)
                diversi.update(((k, n, c), x) for c, x in controlla_linea(q, s, k, n).items())
        ok('%s: la linea è quella dei dati' % prova, not diversi, diversi)
        if di == solo_sala:
            scheda(q, 3)
            scegli(q, 2)
            v, viste = controlla_periodo(q, s, 'mese', prova, 2), q.evaluate(CARTE)
            ok('%s: scelta lei, 0 visite, 30 interventi e nient\'altro' % prova,
               [x[1] for x in v['striscia']] == ['0'] + ['—'] * (len(v['striscia']) - 1)
               and viste['altri']['tabelle'] == [[['Che cosa', 'adesso'], ['Interventi di sala', '30'],
                                                  ['Mezze giornate senza medico', '0'], ['Disdetti', '0']]]
               and not (viste['mesi'] or viste['giorni'] or viste['stanze']), (v, viste))
        q.context.close()

    # ------------------------------------------------------------------------------------------- giorni_che_contano
    # Centro Nord lavora dal 30 novembre, ma nelle prime settimane l'inizio puo' uscire piu' avanti di quello vero, qui
    # il 7 dicembre: i giorni di prima con qualcosa ci sono lo stesso, quelli vuoti no. E cosi' accanto a una mai usata
    def lavorati(d):
        return uguale(d, fatti=30, non_presentati=0, pagamenti=30, cent=240000) \
            if d >= date(2026, 11, 30) and d.weekday() < 5 else None

    calendario = [['7 dic'] + ['30 n4'] * 3 + ['', '', '', '90'], ['30 nov'] + ['30 n4'] * 5 + ['', '150']]
    di_un_giorno = ['30', '0', '2.400,00 €30 pagamenti']
    for detto, strutture_di in (('da sola', {'Centro Nord': lavorati}),
                                ('accanto a una mai usata', {'Centro Nord': lavorati, 'Centro Sud': vuota})):
        s = storico_di(date(2026, 12, 10), strutture_di, inizio={'Centro Nord': date(2026, 12, 7)})
        q, visti = con_storico(br, err, s), []
        for i in (3, 4):
            scheda(q, i)
            viste = q.evaluate(CARTE)
            visti.append(([x[1] for x in q.evaluate(LEGGI)['striscia'][:2]], viste['giorni']['tabelle'][0][1:],
                          viste['giorni']['tabelle'][1][1:], viste['mesi']['tabelle'][0][1:]))
        dicembre = [['Dicembre', '8', '210', '—', '16.800 €', '—']]
        ok('giorni_che_contano, %s: i giorni della tabella sommano alla striscia, 210 visite e 16.800 €, senza il '
           'sabato e la domenica vuoti; nel mese scorso c\'è solo il 30 novembre' % detto, visti == [
               (['210', '16.800 €'], calendario, [[g + '/12'] + di_un_giorno for g in (
                   'mer 9', 'mar 8', 'lun 7', 'ven 4', 'gio 3', 'mer 2', 'mar 1')], dicembre),
               (['30', '2.400 €'], calendario, [['lun 30/11'] + di_un_giorno], dicembre)], visti)
        q.context.close()
    # un pagamento di prova di domenica 1° novembre, e poi piu' niente: un giorno solo, e nessuna settimana intera
    s = storico_di(VENERDI, {'Centro Nord': lambda d: dict(CHIUSO, pagamenti=1, cent=8000) if d == date(2026, 11, 1)
                             else None})
    q = con_storico(br, err, s)
    scheda(q, 4)
    v, viste = controlla_periodo(q, s, 'mese_scorso', 'giorni_che_contano, un pagamento di prova'), q.evaluate(CARTE)
    ok('giorni_che_contano, solo un pagamento di prova: è nella striscia e nella tabella dei giorni, e senza una '
       'settimana intera il calendario non c\'è', v['striscia'][1][1] == '80 €' and viste['giorni']['tabelle'] == [
           [['Giorno', 'Visite', 'Non presentati', 'Incassato'], ['dom 1/11', '0', '0', '80,00 €1 pagamento']]],
       (v, viste['giorni']))
    scheda(q, 0)
    ok('giorni_che_contano, solo un pagamento di prova: in Oggi, senza quella tabella, la scheda non resta vuota',
       q.evaluate(CARTE)['giorni'] is None, q.evaluate(CARTE)['giorni'])
    q.context.close()

    # -------------------------------------------------------------------------------------------------------- domenica
    # i giorni del pacchetto partono dal primo del mese prima: la settimana cominciata prima non c'e', perche' il suo
    # totale sarebbe un pezzo con l'aria di essere intero; e nemmeno quella di cui c'e' solo una domenica senza visite
    def con_domenica(domenica_):
        return lambda d: dict(uguale(d), aperto=1, fatti=4) if d == domenica_ else uguale(d)

    novembre = ['30 nov', '23 nov', '16 nov', '9 nov', '2 nov']
    for detto, oggi, di, riga, attese in (
            ('una domenica aperta, il 29 novembre', VENERDI, con_domenica(date(2026, 11, 29)),
             ['23 nov'] + ['10 n4'] * 6 + ['4 n2', '64'], ['14 dic', '7 dic'] + novembre),
            ('una aperta 7 settimane prima', VENERDI, con_domenica(date(2026, 11, 1)), None,
             ['14 dic', '7 dic'] + novembre),
            ('una aperta il 1° novembre, viste il 2 dicembre', date(2026, 12, 2), con_domenica(date(2026, 11, 1)), None,
             novembre),
            ('viste il 2 ottobre, e il 1° settembre è martedì', date(2026, 10, 2), uguale, None,
             ['28 set', '21 set', '14 set', '7 set']),
            ('cominciata lunedì 2 novembre, viste il 20', date(2026, 11, 20), dal(date(2026, 11, 2)), None,
             ['16 nov', '9 nov', '2 nov'])):
        q = con_storico(br, err, storico_di(oggi, {'Centro Nord': di}))
        testa, *righe = leggi_carta(q, 'giorni')['tabelle'][0]
        ok('domenica, %s: le settimane sono intere, e la domenica %s' % (detto, 'c\'è, e il totale la conta' if riga
                                                                         else 'non c\'è'),
           [r[0] for r in righe] == attese and ('dom' in testa) == bool(riga) and (riga is None or riga in righe),
           (testa, righe))
        q.context.close()

    # ---------------------------------------------------------------------------------------------------- stanza_nuova
    ricchi = {x: con_stanze(tre[x]) for x in tre}
    for larga in (1440, 390):
        q = con_storico(br, err, ricchi['direzione'], larga=larga)
        scegli(q, 2)
        v = {r[0]: r for r in leggi_carta(q, 'stanze')['tabelle'][0][1:]}
        vecchie = [x for n in ('Stanza 1', 'Stanza 2') for x in v.get(n, ['—'])]
        senza = [x.count('—') for x in v.get('Stanza 10', [])]
        ok('stanza_nuova, %d px: la «Stanza 10» di Centro Sud, che nei confronti non c\'era, ha i suoi numeri e «—» al '
           'posto di ogni crescita; le altre due le hanno tutte' % larga,
           list(v) == ['Stanza 1', 'Stanza 2', 'Stanza 10'] and not any('—' in x for x in vecchie)
           and senza == ([0, 0, 1, 1, 0, 1, 1, 0] if larga > 820 else [0, 1, 1]), v)
        scegli(q, 3)
        v = leggi_carta(q, 'stanze')
        celle = [x for r in v['tabelle'][0] if r[0] == 'Stanza 2' for x in r[4 if larga > 820 else 2:][:3]]
        ok('stanze, %d px: una stanza senza turni ha «—» al posto dell\'occupazione e della sua crescita, senza barra'
           % larga, celle == (['—'] * 3 if larga > 820 else ['——']) and len(v['barre']) == (2 if larga > 820 else 0), v)
        scegli(q, 0)
        gruppi = q.evaluate("""() => [...document.querySelectorAll('#stanze tbody th')].filter(e => e.scope !== 'row')
            .map(e => [e.textContent, e.scope, e.colSpan, e.firstElementChild.tagName])""")
        ok('stanze, %d px: per tutte insieme un gruppo per struttura, con il suo nome, e nessuna somma' % larga,
           gruppi == [[n, 'rowgroup', 8 if larga > 820 else 3, 'BDI'] for n in TRE]
           and 'insieme' not in testo_di(q, '#stanze tbody'), gruppi)
        q.context.close()
    # una nuova in mezzo all'elenco (la 2), e una che non c'e' piu' (la 11): la «Stanza 10», che era la seconda, si
    # confronta con se' stessa
    in_mezzo, righe = json.loads(json.dumps(ricchi['direzione'])), []
    for x in in_mezzo['strutture'][0]['periodi'].values():
        for k in {'prima', 'anno'} & set(x):
            x[k]['stanze'].append(dict(x[k]['stanze'].pop(1), nome='Stanza 11'))
    for s in (ricchi['direzione'], in_mezzo):
        q = con_storico(br, err, s)
        scegli(q, 1)
        righe.append({r[0]: r for r in leggi_carta(q, 'stanze')['tabelle'][0][1:]})
        q.context.close()
    con_tutte, v = righe
    ok('stanza_nuova: anche in mezzo all\'elenco ha «—» lei sola, e le altre le stesse crescite di sempre',
       [x.count('—') for x in v['Stanza 2']] == [0, 0, 1, 1, 0, 1, 1, 0]
       and {**v, 'Stanza 2': None} == {**con_tutte, 'Stanza 2': None}, (v, con_tutte))
    # 150 visite in 15 giorni aperti su 140 in 14: ogni giorno le stesse
    q = con_storico(br, err, storico_di(VENERDI, {'Centro Nord': uguale}))
    v = leggi_carta(q, 'stanze')['tabelle'][0][1]
    ok('stanze: +7,1% di visite con un giorno aperto in più, e ogni giorno le stesse, resta grigio',
       v == ['Stanza 1', '150', '▲+7,1% poco', '=0,0% poco', '50,0%'] + ['=0,0 punti poco'] * 2 + ['15 su 60'], v)
    q.context.close()

    # -------------------------------------------------------------------------- pagati, i numeri scritti qui; senza mesi
    servi(pg, inv, 'storico-direzione.json')
    apri(pg)
    scheda(pg, 3)
    v = leggi_carta(pg, 'pagati')
    ok('pagati: solo i modi con almeno un pagamento, con i centesimi e la loro parte, «1 pagamento» al singolare, e il '
       'totale in fondo', v == carta('1–9 dicembre', [[
           ['Modo di pagamento', 'Incassato', 'Parte del totale'], ['Contanti', '120,00 €1 pagamento', '59,8%'],
           ['POS / carta', '80,77 €2 pagamenti', '40,2%'], ['Totale', '200,77 €3 pagamenti', '']]], barre=v['barre'])
       and [round(b) for b in v['barre']] == [60, 40], v)
    v = pg.evaluate(CARTE)
    ok('mesi: senza mesi la scheda non c\'è, e le altre sì', [c for c in v if not v[c]] == ['mesi'],
       [c for c in v if not v[c]])
    scegli(pg, 2)
    v = leggi_carta(pg, 'pagati')
    ok('pagati: senza pagamenti «nessun pagamento nel periodo», e nessuna tabella',
       v == carta('1–9 dicembre', [], ['nessun pagamento nel periodo']), v)
    servi(pg, inventato('direzione', ('Centro Nord', {'2026-12-08': ((1, 0, 0, 0, 0), (1, 7036874417766401, 'pos'))},
                                      minuti, (0,) * 5)), 'storico-direzione.json')
    apri(pg)
    scheda(pg, 3)
    v, ogni = leggi_carta(pg, 'pagati'), leggi_carta(pg, 'giorni')['tabelle'][1:]
    ok('pagati: più di 2^46 · 100 centesimi sono «—», nel modo di pagamento, nel totale e nel loro giorno, senza la '
       'parte', v['tabelle'][0][1:] == [['POS / carta', '—1 pagamento', '—'], ['Totale', '—1 pagamento', '']]
       and v['barre'] == [] and ['mar 8/12', '1', '0', '—1 pagamento'] in sum(ogni, []), (v, ogni))
    pg.unroute('**/dati/storico-direzione.json')

    # ------------------------------------------- «I numeri di ogni giorno»: chiusi, e una lettura nuova non li richiude
    q = con_storico(br, err, ricchi['direzione'])
    fatti = """() => { const d = document.querySelector('#giorni details'), a = document.activeElement;
        return [d && d.open, a.tagName, a.textContent]; }"""
    visti = [q.evaluate(fatti)[0]]
    if visti[0] is False:
        q.locator('#giorni summary').focus()
        q.keyboard.press('Enter')
        visti.append(q.evaluate(fatti)[0])
        servi(q, diverso(ricchi['direzione']), 'storico-direzione.json')
        q.evaluate("document.querySelector('#striscia').dataset.vecchia = '1'")
        q.evaluate("document.querySelector('#aggiorna').click()")
        q.wait_for_selector('#striscia:not([data-vecchia])')
        finito(q)
        visti.append(q.evaluate(fatti))
        scheda(q, 1)
        visti.append(q.evaluate(fatti)[0])
    ok('«I numeri di ogni giorno»: all\'apertura chiusi; aperti con la tastiera restano aperti, con il fuoco dov\'era, '
       'dopo una lettura nuova, e aperti cambiando periodo',
       visti == [False, True, [True, 'SUMMARY', 'I numeri di ogni giorno'], True], visti)
    q.context.close()

    # ------------------------------------------------------------------------------------ «Giorno per giorno» in Oggi
    s = tre['direzione']
    con_collina = oggi_di(VENERDI, storico_di(VENERDI, dict(TRE, **{'Clinica Collina': collina})))
    # le voci del menu e, per ognuna, se le settimane ci sono: solo dove nello storico ci sono tutte quelle da mostrare
    for detto, oggi, voci_ in (('le tre dello storico', None, {0: True, 1: True, 2: True, 3: True}),
                               ('una quarta che nello storico non c\'è', con_collina,
                                {0: False, 1: True, 2: True, 3: True, 4: False})):
        for larga in (1440, 390):
            q, trovate = con_storico(br, err, s, larga=larga, oggi=oggi), []
            scheda(q, 0)
            for n, ci_sono in voci_.items():
                scegli(q, n)
                attese = attesa_carte(s, None, n) if ci_sono else dict.fromkeys(CARTE_ID)
                trovate += [(n, che) for che in diverse(q.evaluate(CARTE), attese).items()]
            ok('giorni, in Oggi, %s, %d px: le settimane come i dati, senza i numeri di ogni giorno e senza le altre '
               'schede' % (detto, larga), not trovate, trovate[:2])
            q.context.close()
    q = nuova(br, [])             # il browser segna da se' un errore per il file che non arriva
    q.route('**/dati/storico-direzione.json', lambda r: r.abort())
    servi(q, oggi_di(VENERDI, s))
    apri(q)
    scheda(q, 0)
    v = q.evaluate(CARTE)
    ok('giorni, in Oggi: senza lo storico la scheda non c\'è, e i numeri di oggi sì',
       not any(v.values()) and q.locator('#striscia').count() == 1, v)
    q.context.close()

    # ----------------------------------------------------------------------------------------------------------- stampa
    # Chromium conta i fogli e poi li riempie: se in mezzo la pagina cresce la fine si perde. Un foglio bianco avanza se
    # una pagina corta vuol essere alta come lo schermo, o per lo spazio in fondo. Il testo dei PDF si legge come in
    # prove_report_sale.py
    for come, s, larga, margine, fine in (
            ('appena aperta', ricchi['direzione'], 1440, '1cm', 'Come si contano'),
            ('con tutto aperto', ricchi['direzione'], 390, '1cm', 'che lascia fuori i non presentati.'),
            ('corta e senza margini', storico_di(primo, TRE), 1440, '0', 'Come si contano')):
        stanze_ = [x['nome'] for st in s['strutture'] for x in st['periodi'].get('mese', {}).get('stanze', [])]
        q = con_storico(br, err, s, larga=larga)
        scheda(q, 3)
        if come == 'con tutto aperto':
            q.evaluate("document.querySelectorAll('details').forEach(d => { d.open = true; })")
        prima = q.evaluate(VISTA)
        for coricato in (False, True):
            pdf = q.pdf(format='A4', landscape=coricato,
                        margin=dict.fromkeys(('top', 'bottom', 'left', 'right'), margine))
            detto = 'stampa, da %d px, %s, su un foglio %s' % (larga, come, 'coricato' if coricato else 'in piedi')
            if not PP.PDFTOTEXT:
                print('%s: saltata: manca pdftotext, il testo dei fogli non si legge' % detto)
                continue
            testo_ = PP.testo(pdf, '-layout')
            fogli = testo_.split('\f')[:-1]
            ok('%s: ci sono tutte le stanze di tutte le strutture e la pagina fino all\'ultima parola, senza i menu e '
               'senza fogli bianchi' % detto, re.findall(r'^\s*(Stanza \d+)', testo_, re.M) == stanze_
               and 'Come si contano' in testo_ and ' '.join(testo_.split()).endswith(fine)
               and 'Aggiorna' not in testo_ and all(x.strip() for x in fogli),
               (len(fogli), len(re.findall(r'^\s*Stanza', testo_, re.M)), testo_.split()[-8:]))
        ok('stampa, da %d px, %s: dopo, la pagina è quella di prima' % (larga, come), q.evaluate(VISTA) == prima)
        q.context.close()
    # i numeri nuovi che arrivano con l'anteprima aperta escono come da una pagina che li aveva gia'. L'avviso che manda
    # la stampa vera alla pagina non arriva: quello del browser e' stato il primo
    s, un_avviso = ricchi['direzione'], """for (const quando of ['beforeprint', 'afterprint'])
        addEventListener(quando, e => { if (window.basta) e.stopImmediatePropagation(); });"""
    nuovi = storico_di(VENERDI, dict(TRE, **{'Centro Nord': cresce}))
    for larga in (1440, 1920):
        fogli = []
        for primi in (nuovi, s):
            q = nuova(br, err, larga=larga)
            q.add_init_script(un_avviso)
            servi(q, primi, 'storico-direzione.json')
            servi(q, oggi_di(VENERDI, s))
            apri(q)
            if primi is s:
                q.evaluate("() => { dispatchEvent(new Event('beforeprint')); window.basta = true; }")
                servi(q, nuovi, 'storico-direzione.json')
                q.evaluate("document.querySelector('#aggiorna').click()")
                finito(q)
            if PP.PDFTOTEXT:
                fogli.append(' '.join(PP.testo(q.pdf(format='A4'), '-raw').split()))
            q.context.close()
        if fogli:
            ok('stampa, da %d px, con i numeri nuovi arrivati durante l\'anteprima: il foglio è quello di una pagina '
               'che li aveva già, con tutti i mesi della linea e tutte le colonne' % larga, fogli[0] == fogli[1]
               and 'dic feb apr giu ago ott dic' in fogli[1] and fogli[1].count('Stanze occupate') == 3,
               (fogli[1][:900], fogli[1].count('Stanze occupate')))
    # un browser che non dice quando la stampa e' finita: i numeri si aggiornano lo stesso, e una scelta la finisce
    q = con_storico(br, err, s)
    scheda(q, 0)
    q.evaluate("dispatchEvent(new Event('beforeprint'))")
    servi(q, oggi_di(VENERDI, s, **{'Centro Nord': (20, 1, 2, 0, 55)}))         # otto visite in piu' di prima
    prima = q.evaluate(LEGGI)['striscia'][1][1]
    q.evaluate("document.querySelector('#aggiorna').click()")
    finito(q)
    visti = [prima, q.evaluate(LEGGI)['striscia'][1][1]]
    scheda(q, 3)
    visti.append(q.locator('section#crescita').count())
    q.evaluate("dispatchEvent(new Event('beforeprint'))")
    visti.append(q.locator('section#crescita').count())
    scheda(q, 3)
    visti.append(q.locator('section#crescita').count())
    ok('stampa, senza sapere quando finisce: in Oggi i numeri nuovi si vedono, e una scelta, anche la stessa, riporta '
       'la pagina com\'era', visti == ['39', '47', 1, 0, 1], visti)
    q.context.close()
    # sul telefono il foglio e' piu' basso della pagina: dopo si torna all'altezza dov'era
    q = con_storico(br, err, s, larga=390)
    visti = [q.evaluate('() => { scrollTo(0, document.body.scrollHeight); return scrollY; }')]
    q.pdf(format='A4')
    visti.append(q.evaluate('scrollY'))
    ok('stampa, da 390 px: dopo, la pagina è alla stessa altezza di prima', visti[0] == visti[1] > 2000, visti)
    q.context.close()
    # un titolo non resta solo in fondo a un foglio
    q = con_storico(br, err, ricchi['direzione'])
    q.evaluate("dispatchEvent(new Event('beforeprint'))")
    q.emulate_media(media='print')
    v = q.evaluate("""() => [...document.querySelectorAll('#mesi, #giorni, #altri, #pagati, #stanze')]
        .flatMap(s => [...s.querySelectorAll('.testa, .blocco')])
        .map(e => [e.firstElementChild.textContent, getComputedStyle(e)])
        .map(([titolo, c]) => [titolo, c.breakAfter, c.breakInside])""")
    ok('stampa: il titolo di una scheda e il nome di una struttura restano sul foglio della riga che segue, e non si '
       'spezzano', v == [[t, 'avoid', 'avoid'] for t in [
           'Mese per mese', 'Giorno per giorno', 'Altri numeri', 'Come hanno pagato', 'Le stanze', *TRE]], v)
    v = q.evaluate("""() => [...document.querySelectorAll('.scheda')].map(e => [e.parentElement.className,
        getComputedStyle(e.parentElement).display, e.offsetWidth])""")
    ok('stampa: sulla carta le schede stanno una dopo l\'altra, larghe quanto il foglio e senza griglie, che Firefox '
       'non divide fra due fogli', len(v) == 9 and all(come == 'block' and larga_ > 1300 for _, come, larga_ in v), v)
    q.context.close()
    # il cartello che si sta leggendo coprirebbe la linea o il suo titolo: resta sullo schermo, e sulla carta non va
    si_vede = "s => { const e = document.querySelector(s), c = getComputedStyle(e); " \
              "return e.getClientRects().length > 0 && c.visibility === 'visible' && c.opacity === '1'; }"
    for larga in (1440, 390):
        q, visti = con_storico(br, err, ricchi['direzione'], larga=larga), []
        q.locator('.linea').press('Home')
        for quando, come in (('beforeprint', 'print'), ('afterprint', 'screen')):
            q.evaluate("quando => { dispatchEvent(new Event(quando)); }", quando)
            q.emulate_media(media=come)
            visti.append([q.evaluate(si_vede, x) for x in ('.cartello', '.mira', '.punto.segno', '.fine', '#t-linea')])
        ok('stampa, da %d px: con un cartello aperto sulla carta ci sono il titolo e la linea, senza il cartello; '
           'dopo, sullo schermo, è ancora aperto' % larga,
           visti == [[False, False, False, True, True], [True, True, True, True, larga == 1440]], visti)
        q.context.close()

    # ------------------------------------------- reparto_senza_incassi e larghezze, con piu' stanze e con tanti soldi
    q, pulito = con_storico(br, err, ricchi['reparto']), []
    for i in range(5):
        scheda(q, i)
        pulito.append((q.evaluate(SENZA_INCASSI), q.locator('#giorni').count(), q.locator('#pagati').count()))
    ok('reparto_senza_incassi: con mesi, giorni e stanze, in ogni vista e con ogni <details> aperto né «incass» né «€»',
       pulito == [(True, 1, 0)] * 5, pulito)
    q.context.close()
    # agosto a un quarto, come nelle ferie, e un anno prima un quinto in meno: le crescite piu' lunghe da scrivere
    ferie = {n: lambda d, di=di: dict(di(d), **{c: di(d)[c] * (4 + (d.year == 2026)) * (4 - 3 * (d.month == 8)) // 20
                                                for c in ('fatti', 'occupati')}) for n, di in TRE.items()}
    for pubblico in ('direzione', 'reparto'):
        q = con_storico(br, err, storico_di(VENERDI, ferie, pubblico))
        v = leggi_carta(q, 'mesi')['tabelle'][0]
        ok('larghezze, 1440 px, %s: anche con un mese di ferie la tabella dei mesi è quella larga, con le due crescite'
           % pubblico, len(v[0]) == 8 and not q.evaluate(FUORI), v[:1])
        q.context.close()
    ricca = {n: lambda d, di=di: dict(di(d), cent=di(d)['cent'] * 100) for n, di in TRE.items()}    # milioni al mese
    for larga in (360, 820, 1024, 1330, 1400, 1440):
        q, fuori = con_storico(br, err, con_stanze(storico_di(VENERDI, ricca)), larga=larga), {}
        for i, k in enumerate(VISTE):
            scheda(q, i)
            fuori[k] = q.evaluate(FUORI)
        ok('larghezze, %d px, con milioni di euro al mese: niente scorre di lato e nessuna tabella è tagliata' % larga,
           not any(fuori.values()), fuori)
        q.context.close()
    # con migliaia di visite al giorno, anche la domenica, e a dicembre con cento volte i disdetti e i pagamenti di
    # prima, una tabella puo' non starci: allora scorre dentro la scheda
    tante = {n: lambda d, di=di: {
        c: v if c == 'aperto' else v * (10000 if c in ('disdetti', 'pagamenti') and d >= date(2026, 12, 1) else 100)
        for c, v in di(d - (d.weekday() == 6) * UN_GIORNO).items()} for n, di in TRE.items()}
    for larga in (360, 390, 768, 820, 1024, 1200, 1280, 1330, 1400, 1440):
        q, fuori = con_storico(br, err, con_stanze(storico_di(VENERDI, tante)), larga=larga), {}
        for i, k in enumerate(VISTE):
            scheda(q, i)
            fuori[k] = [x for x in q.evaluate(FUORI) if 'gira' not in x[0].split()]
        testa = leggi_carta(q, 'giorni')['tabelle'][0][0]
        ok('larghezze, %d px, con migliaia di visite al giorno: quello che esce dalla scheda si può scorrere' % larga,
           'dom' in testa and not any(fuori.values()), (testa, fuori))
        q.context.close()

    # ---------------------------------------------------------------------------------------------- linea_come_i_dati
    dette = lambda i: 'struttura n. %d' % i if i else 'tutte'                                   # noqa: E731
    s = tre['direzione']
    q = con_storico(br, err, s)
    for i, k in enumerate(PERIODI, 1):
        scheda(q, i)
        for n in (1, 2, 3, 0):
            scegli(q, n)
            diversi = controlla_linea(q, s, k, n)
            ok('linea_come_i_dati, %s, %s: nelle quattro misure ogni punto, letto dal cartello con le frecce, i due numeri '
               'in fondo e le altezze disegnate sono quelli dei dati' % (NOMI_VISTE[k], dette(n)), not diversi, diversi)
    q.context.close()
    # premere un numero: acceso solo lui, con la luce sotto, e accanto alle linee piccole c'e' scritto quale misura sono
    premuti = """() => {
        const dove = e => {
            const r = e.getBoundingClientRect();
            return [r.x, r.y, r.width, r.height].map(Math.round).join(); };
        const acceso = document.querySelectorAll('#striscia button[aria-pressed="true"]');
        return [[...acceso].map(b => b.dataset.misura), dove(acceso[0]) === dove(document.querySelector('.luce')),
            [...new Set([...document.querySelectorAll('#crescita .detto')].map(e => e.textContent))]]; }"""
    for larga in (1440, 390):
        q, diversi = con_storico(br, err, s, larga=larga), {}
        for m in LINEE:
            scegli_misura(q, m)
            visti = q.evaluate(premuti)
            if visti != [[m], True, ['linea: ' + LINEE[m][0].lower()]]:
                diversi[m] = visti
            diversi.update(controlla_fili(q, s, 'mese', m))
        ok('linea_come_i_dati, %d px: premendo un numero si accende solo lui, le linee piccole diventano le sue e c\'è '
           'scritto quali sono; di ogni struttura e di tutte insieme passano per i loro numeri' % larga, not diversi
           and q.locator('#crescita svg.filo').count() == (4 if larga > 820 else 3), diversi)
        ok('linea_come_i_dati, %d px: sopra i numeri «Premi un numero per vedere la sua linea.»' % larga,
           testo_di(q, '#striscia .invito') == 'Premi un numero per vedere la sua linea.')
        if larga < 820:
            for i, k in enumerate(PERIODI, 1):
                scheda(q, i)
                diversi = controlla_linea(q, s, k, tel=True)
                ok('linea_come_i_dati, sul telefono, %s: i punti, e in fondo i nomi corti' % NOMI_VISTE[k], not diversi,
                   diversi)
        q.context.close()
    # un esempio scritto qui, con i conti fatti a mano: 10 visite al giorno contro 8 di un anno prima
    s = storico_di(VENERDI, {'Centro Nord': cresce})
    q = con_storico(br, err, s)
    v = q.evaluate(LINEA)
    ok('linea_come_i_dati, un esempio: «1–17 dicembre 2026», 10,0 visite al giorno contro 8,0, «▲+25,0% a parità di '
       'giorni», 150 visite in 15 giorni aperti contro 120 in 15',
       v['punti'][-1][:2] == [['1–17 dicembre 2026', '10,0 visite al giorno', '8,0 un anno prima',
                               '▲+25,0% bene a parità di giorni', '150 visite in 15 giorni aperti, un anno prima 120 in 15'],
                              '1–17 dicembre 2026: 10,0 visite al giorno, un anno prima 8,0, +25,0% a parità di giorni, 150 '
                              'visite in 15 giorni aperti, un anno prima 120 in 15'] and len(v['punti']) == 13
       and v['fondo'] == ['10,0dicembre', '8,0un anno prima'], v)
    q.context.close()
    # sotto ci sono i nomi dei mesi che ci stanno, e l'anno dove cambia
    sotto = {1440: ('dic gen feb mar apr mag giu lug ago set ott nov dic', '2025 2026'),
             390: ('dic mar giu set dic', '2025 2026')}
    visti = {}
    for larga in sotto:
        q = con_storico(br, err, s, larga=larga)
        nomi = q.evaluate(LINEA)['nomi']
        visti[larga] = tuple(' '.join(x[2] for x in nomi if x[2].isdigit() == cifre) for cifre in (False, True))
        q.context.close()
    ok('linea_come_i_dati: sotto la linea, su PC tutti e tredici i mesi, sul telefono uno ogni tre, e i due anni',
       visti == sotto, visti)

    # ------------------------------------------------------------------------------------------------ linea_settimane
    for detto, strutture_di, quanti in (
            ('due mesi', {'Centro Nord': dal(date(2026, 11, 2)), 'Centro Sud': dal(date(2026, 11, 16), fatti=14)}, 7),
            ('cinque mesi', {'Centro Nord': dal(date(2026, 8, 1))}, 13),
            ('sei mesi', {'Centro Nord': dal(date(2026, 7, 1))}, 6)):
        s = storico_di(VENERDI, strutture_di)
        q, per_mesi = con_storico(br, err, s), detto == 'sei mesi'
        v = q.evaluate(LINEA)
        ok('linea_settimane, un gruppo con %s, in Mese: %d %s, senza «un anno prima»' % (
            detto, quanti, 'mesi' if per_mesi else 'settimane, fino a quella del 14–17 dicembre'), len(v['punti']) == quanti
           and v['frase'] == ('Mese per mese' if per_mesi else 'Settimana per settimana') + ', in media nei giorni aperti.'
           and v['punti'][-1][0][0] == ('1–17 dicembre 2026' if per_mesi else 'Settimana 14–17 dicembre')
           and 'un anno prima' not in testo_di(q, '.andamento') and not v['prima'], v)
        diversi = {}
        for i, k in enumerate(PERIODI, 1):
            scheda(q, i)
            diversi.update(((k, c), x) for c, x in controlla_linea(q, s, k).items())
        ok('linea_settimane, un gruppo con %s: nei quattro periodi i punti sono quelli dei dati' % detto, not diversi,
           diversi)
        q.context.close()

    # --------------------------------------------------------------------------------------------- giorni_del_numero
    # Centro Nord fa 12 visite al giorno. Centro Sud ne fa 9 e comincia a meta' mese, ma prima ha qualche giorno di
    # prova: i suoi mesi partono da dopo, la striscia li conta. Da sola il cartello dice i suoi giorni, insieme
    # all'altra i numeri della striscia: 180 + 63 visite, non 180 + 36
    nord = dal(date(2025, 11, 3), fatti=12)
    for detto, sud, inizio, visti_da in (
            ('dal 10 dicembre, contata dal 14', dal(date(2026, 12, 10), fatti=9), date(2026, 12, 14), {
                (3, 2): ['14–17 dicembre 2026', '9,0 visite al giorno', '36 visite in 4 giorni aperti'],
                (3, 0): ['1–17 dicembre 2026', '16,2 visite al giorno', '243 visite in 15 giorni aperti'],
                (1, 0): ['Settimana 14–17 dicembre', '21 visite al giorno', '84 visite in 4 giorni aperti'],
                (2, 0): ['Settimana 7–13 dicembre', '16,5 visite al giorno', '99 visite in 6 giorni aperti']}),
            ('dal 10 novembre, contata dal 16', dal(date(2026, 11, 10), fatti=9), date(2026, 11, 16), {
                (4, 2): ['Novembre 2026, dal 16', '9,0 visite al giorno', '117 visite in 13 giorni aperti'],
                (4, 0): ['Novembre 2026', '18,5 visite al giorno', '462 visite in 25 giorni aperti']})):
        s = con_stanze(storico_di(VENERDI, {'Centro Nord': nord, 'Centro Sud': sud}, inizio={'Centro Sud': inizio}))
        q = con_storico(br, err, s)
        for (i, n), righe in visti_da.items():
            scheda(q, i)
            scegli(q, n)
            v, striscia = q.evaluate(LINEA)['punti'][-1][:2], testo_di(q, '#striscia .grande')
            ok('giorni_del_numero, Centro Sud %s, %s, %s: «%s»%s' % (
                detto, NOMI_VISTE[PERIODI[i - 1]], dette(n), ' · '.join(righe), '' if n else ', come la striscia'),
               v == [righe, '%s: %s' % (righe[0], ', '.join(righe[1:]))]
               and (n or striscia == righe[2].split()[0]), (v, striscia))
        come_i_dati(q, s, 'Centro Sud ' + detto)
        diversi = {}
        for i, k in enumerate(PERIODI, 1):
            scheda(q, i)
            for n in (1, 2, 0):
                scegli(q, n)
                diversi.update(((k, n, c), x) for c, x in controlla_linea(q, s, k, n).items())
        ok('giorni_del_numero, Centro Sud %s: in ogni vista ogni punto è quello dei dati' % detto, not diversi, diversi)
        q.context.close()
    q = con_storico(br, err, storico_di(VENERDI, {'Clinica Collina': collina}))
    v = q.evaluate(LINEA)['punti'][0][:2]
    ok('giorni_del_numero: di un mese finito cominciato a metà, «Marzo 2026, dal 12»', v == [
        ['Marzo 2026, dal 12', '10,0 visite al giorno', '170 visite in 17 giorni aperti'],
        'Marzo 2026, dal 12: 10,0 visite al giorno, 170 visite in 17 giorni aperti'], v)
    q.context.close()
    # in «Mese per mese» il mese scorso ha i numeri della striscia, che parte dal 1°: «dal 16» solo se prima non c'e'
    # niente, ne' una visita ne' un pagamento ne', per il Reparto, che guarda le stanze occupate, un turno
    dal_16 = lambda d, **prima: uguale(d) if d >= date(2026, 11, 16) else uguale(d, **dict(             # noqa: E731
        dict(fatti=0, non_presentati=0, occupati=0, turno=0, pagamenti=0, cent=None), **prima))
    for detto, di, pubblico, righe in (
            ('niente', dal_16, 'direzione', (['Novembredal 16', '130—', '13.000 €—'], '13')),
            ('tre giorni di visite', lambda d: dal_16(d, **dict(fatti=9) if date(2026, 11, 3) <= d < date(2026, 11, 6)
                                                      else {}), 'direzione',
             (['Novembre25 giorni aperti', '157—', '13.000 €—'], '25')),
            ('un pagamento', lambda d: dal_16(d, **dict(pagamenti=1, cent=8000) if d == date(2026, 11, 5) else {}),
             'direzione', (['Novembre25 giorni aperti', '130—', '13.080 €—'], '25')),
            ('i turni', lambda d: dal_16(d, turno=960), 'direzione', (['Novembredal 16', '130—', '13.000 €—'], '13')),
            ('i turni', lambda d: dal_16(d, turno=960), 'reparto',
             (['Novembre25 giorni aperti', '130—', '26,0%—'], '25'))):
        s, visti = storico_di(VENERDI, {'Centro Sud': di}, pubblico, inizio={'Centro Sud': date(2026, 11, 16)}), []
        for larga in (320, 1440):
            q = con_storico(br, err, s, larga=larga)
            visti.append(leggi_carta(q, 'mesi')['tabelle'][0][2])
            q.context.close()
        ok('giorni_del_numero, %s, cominciata il 16 novembre, e prima %s: nella tabella dei mesi «%s», su PC %s giorni '
           'aperti' % (pubblico, detto, ' · '.join(righe[0]), righe[1]),
           visti[0] == righe[0] and visti[1][:2] == ['Novembre', righe[1]], visti)

    # --------------------------------------------------------------------------------------------------- linea_buchi
    def salvo(di, quando, che=None):
        """Le giornate di di, tranne quelle dei mesi quando, [(anno, mese)]: chiuse, o come dice che(d)."""
        return lambda d: di(d) if (d.year, d.month) not in quando else dict(CHIUSO) if che is None else che(d)

    def niente(d):
        return uguale(d, fatti=0, non_presentati=0, pagamenti=0, cent=0)

    def due_soli(d):            # due appuntamenti in un giorno di chiusura
        return dict(CHIUSO, fatti=int(d.day == 12), non_presentati=int(d.day == 12), turno=60, occupati=30)

    rotti = "() => document.querySelector('#vista').outerHTML.match(/NaN|Infinity|undefined|null/g)"
    angolo = "() => { const r = document.querySelector('.linea').getBoundingClientRect(); return [r.x, r.y]; }"
    settembre, un_anno = date(2026, 9, 10), [(2025, m) for m in range(1, 13)]
    for detto, quando, strutture_di, i, che, righe, fondo in (
            ('agosto chiuso', VENERDI, [salvo(cresce, [(2026, 8)])], 3, 'visite',
             {8: ['Agosto 2026', '8,0 un anno prima', 'nessun giorno aperto, un anno prima 208 in 26']},
             ['10,0dicembre', '8,0un anno prima']),
            ('agosto chiuso, che è il Mese scorso', settembre, [salvo(cresce, [(2026, 8)])], 4, 'occupazione_perc',
             {12: ['Agosto 2026', '50,0% un anno prima', 'nessun giorno aperto']},
             ['chiusoagosto', '50,0%un anno prima']),
            ('luglio e settembre chiusi: agosto è un punto solo', VENERDI, [salvo(cresce, [(2026, 7), (2026, 9)])], 3,
             'visite', {}, ['10,0dicembre', '8,0un anno prima']),
            ('un anno prima agosto era chiuso', VENERDI, [salvo(cresce, [(2025, 8)])], 3, 'visite',
             {8: ['Agosto 2026', '10,0 visite al giorno', '260 visite in 26 giorni aperti']},
             ['10,0dicembre', '8,0un anno prima']),
            ('agosto chiuso, tranne due appuntamenti in un giorno di chiusura', VENERDI,
             [salvo(cresce, [(2026, 8)], due_soli)], 3, 'non_presentati_perc',
             {8: ['Agosto 2026', '11,1% un anno prima', 'nessun giorno aperto']}, ['9,1%dicembre', '11,1%un anno prima']),
            ('agosto con una struttura chiusa e una aperta', VENERDI, [cresce, salvo(cala, [(2026, 8)])], 3, 'visite',
             {8: ['Agosto 2026', '10,0 visite al giorno', '260 visite in 26 giorni aperti']},
             ['20dicembre', '20un anno prima']),
            ('un anno prima, ad agosto, una struttura chiusa e una aperta', VENERDI, [cresce, salvo(cala, [(2025, 8)])], 3,
             'visite', {8: ['Agosto 2026', '20 visite al giorno', '520 visite in 26 giorni aperti']},
             ['20dicembre', '20un anno prima']),
            ('agosto con una struttura aperta e una chiusa, tranne due appuntamenti in un giorno di chiusura', VENERDI,
             [cresce, salvo(cala, [(2026, 8)], due_soli)], 3, 'visite',
             {8: ['Agosto 2026', '10,0 visite al giorno', '260 visite in 26 giorni aperti']},
             ['20dicembre', '20un anno prima']),
            ('ad agosto una struttura chiusa tutti e due gli anni, un anno prima con quei due appuntamenti', VENERDI,
             [cresce, salvo(salvo(cala, [(2026, 8)]), [(2025, 8)], due_soli)], 3, 'visite',
             {8: ['Agosto 2026', '10,0 visite al giorno', '260 visite in 26 giorni aperti']},
             ['20dicembre', '20un anno prima']),
            ('ad agosto due strutture chiuse', VENERDI, [salvo(cresce, [(2026, 8)]), salvo(cala, [(2026, 8)])], 3, 'visite',
             {8: ['Agosto 2026', '20 un anno prima', 'nessun giorno aperto, un anno prima 520 in 26']},
             ['20dicembre', '20un anno prima']),
            ('il mese in corso, con una struttura chiusa e una aperta', VENERDI, [cresce, salvo(cala, [(2026, 12)])], 3,
             'visite', {12: ['1–17 dicembre 2026', '10,0 visite al giorno', '150 visite in 15 giorni aperti']},
             ['10,0dicembre']),
            ('cominciata il 10 settembre di un anno prima', VENERDI, [dal(date(2025, 9, 10))], 3, 'visite',
             {9: ['Settembre 2026', '10,0 visite al giorno', '260 visite in 26 giorni aperti'],
              10: ['Ottobre 2026', '10,0 visite al giorno', '10,0 un anno prima', '=0,0% poco a parità di giorni',
                   '270 visite in 27 giorni aperti, un anno prima 270 in 27']}, ['10,0dicembre', '10,0un anno prima']),
            ('una struttura cominciata a marzo, e chiusa ad agosto', VENERDI, [cresce, cala, salvo(collina, [(2026, 8)])], 3,
             'visite', {2: ['Febbraio 2026', '20 visite al giorno', '20 un anno prima', '=0,0% poco a parità di giorni',
                            '480 visite in 24 giorni aperti, un anno prima 480 in 24'],
                        4: ['Aprile 2026', '30 visite al giorno', '780 visite in 26 giorni aperti'],
                        8: ['Agosto 2026', '20 visite al giorno', '20 un anno prima', '=0,0% poco a parità di giorni',
                            '520 visite in 26 giorni aperti, un anno prima 520 in 26']}, ['30dicembre']),
            ('un anno prima a zero', VENERDI, [salvo(cresce, un_anno, niente)], 3, 'visite',
             {11: ['Novembre 2026', '10,0 visite al giorno', '0,0 un anno prima',
                   '250 visite in 25 giorni aperti, un anno prima 0 in 25']}, ['10,0dicembre', '0,0un anno prima']),
            ('la cassa cominciata a giugno', VENERDI,
             [lambda d: uguale(d, cent=None if d < date(2026, 6, 1) else 100000)], 3, 'incasso',
             {5: ['Maggio 2026', 'nessun numero'], 6: ['Giugno 2026', '1.000 € al giorno', '26.000 € in 26 giorni aperti']},
             ['1.000 €dicembre']),
            # tutte insieme: gli incassi di chi segna i pagamenti, a confronto se un anno prima li segnavano le stesse
            ('una struttura non segna i pagamenti', VENERDI, [cresce, lambda d: uguale(d, pagamenti=0, cent=None)], 3,
             'incasso', {11: ['Novembre 2026', '1.000 € al giorno', '800 € un anno prima',
                              '▲+25,0% bene a parità di giorni',
                              '25.000 € in 25 giorni aperti, un anno prima 20.000 € in 25'],
                         12: ['1–17 dicembre 2026', '1.000 € al giorno', '800 € un anno prima',
                              '▲+25,0% bene a parità di giorni',
                              '15.000 € in 15 giorni aperti, un anno prima 12.000 € in 15']},
             ['1.000 €dicembre', '800 €un anno prima']),
            ('una struttura segna i pagamenti dal 10 dicembre', VENERDI, [uguale, dal_10['Centro Nord']], 3, 'incasso',
             {11: ['Novembre 2026', '1.000 € al giorno', '1.000 € un anno prima', '=0,0% poco a parità di giorni',
                   '25.000 € in 25 giorni aperti, un anno prima 25.000 € in 25'],
              12: ['1–17 dicembre 2026', '1.467 € al giorno', '22.000 € in 15 giorni aperti']}, ['1.467 €dicembre']),
            # soltanto una: il blocco del mese in cui comincia a segnarli non ha gli incassi, la striscia si'
            ('soltanto una, che segna i pagamenti dal 10 dicembre', VENERDI, [dal_10['Centro Nord']], 3, 'incasso',
             {11: ['Novembre 2026', 'nessun numero'],
              12: ['1–17 dicembre 2026', '467 € al giorno', '7.000 € in 15 giorni aperti']}, ['467 €dicembre']),
            ('la stessa, nella settimana scorsa', VENERDI, [dal_10['Centro Nord']], 2, 'incasso',
             {10: ['Settimana 30 novembre – 6 dicembre', 'nessun numero'],
              11: ['Settimana 7–13 dicembre', '500 € al giorno', '3.000 € in 6 giorni aperti']}, ['500 €7–13 dic']),
            ('una mai usata e una che segna i pagamenti dal 16 novembre, nel mese scorso', VENERDI,
             [vuota, lambda d: uguale(d) if d >= date(2026, 11, 16) else uguale(d, pagamenti=0, cent=None)], 4,
             'incasso', {12: ['Novembre 2026', '520 € al giorno', '13.000 € in 25 giorni aperti']}, ['520 €novembre']),
            ('un mese solo, in una settimana sola', VENERDI, [dal(date(2026, 12, 9))], 3, 'visite',
             {0: ['Settimana 14–17 dicembre', '10,0 visite al giorno', '40 visite in 4 giorni aperti']}, ['10,014–17 dic']),
            ('una struttura senza turni', VENERDI, [lambda d: uguale(d, turno=0, occupati=0)], 3, 'occupazione_perc',
             {12: ['1–17 dicembre 2026', 'nessun numero']}, ['—dicembre'])):
        s = storico_di(quando, dict(zip(('Centro Nord', 'Centro Sud', 'Clinica Collina'), strutture_di)))
        q, diversi = con_storico(br, err, s), {}
        for n, k in enumerate(PERIODI, 1):
            scheda(q, n)
            for quale in (*range(1, len(strutture_di) + 1), 0) if len(strutture_di) > 1 else (0,):
                if len(strutture_di) > 1:       # se no nel menu non c'e' niente da scegliere
                    scegli(q, quale)
                diversi.update(((k, quale, c), x) for c, x in controlla_linea(q, s, k, quale).items())
                if q.evaluate(rotti):
                    diversi[k, quale] = q.evaluate(rotti)
        ok('linea_buchi, %s: in ogni vista e misura la linea si interrompe dove non c\'è un numero, e in nessun attributo '
           'c\'è «NaN» o «Infinity»' % detto, not diversi, diversi)
        scheda(q, i)
        scegli_misura(q, che)
        v = q.evaluate(LINEA)
        letti_ora = {n: v['punti'][n][0] for n in righe}
        ok('linea_buchi, %s: %s; in fondo %s' % (detto, ' e '.join('«%s»' % ' · '.join(x) for x in righe.values())
           or 'il punto da solo si vede', ' e '.join('«%s»' % x for x in fondo)), letti_ora == righe and v['fondo'] == fondo,
           (letti_ora, v['fondo']))
        if 'punto solo' in detto or 'sola' in detto:
            x, y = [t for t in v['ora'] if len(t) == 1][0][0]
            x0, y0 = q.evaluate(angolo)
            blu = q.screenshot(clip={'x': x0 + x - 1, 'y': y0 + y - 1, 'width': 2, 'height': 2})
            bianco = q.screenshot(clip={'x': x0 + x - 1, 'y': y0 + y - 9, 'width': 2, 'height': 2})
            ok('linea_buchi, %s: il pallino c\'è' % detto, blu != bianco)
        q.context.close()
    # lo spazio fra le due linee: verde dove va meglio di un anno prima, rosso dove va peggio, niente dove una delle due
    # manca. A meta' strada fra un mese e quello dopo, premendo le visite e i non presentati (dove e' meglio scendere)
    for detto, di, tinta in (('cresce', cresce, 'verde'), ('cala', cala, 'rosso'),
                             ('cresce, con agosto chiuso', salvo(cresce, [(2026, 8)]), 'verde'),
                             ('cresce, con agosto di un anno prima chiuso', salvo(cresce, [(2025, 8)]), 'verde')):
        q = con_storico(br, err, storico_di(VENERDI, {'Centro Nord': di}))
        for m in ('visite', 'non_presentati_perc'):
            scegli_misura(q, m)
            v = q.evaluate(LINEA)
            x0, y0 = q.evaluate(angolo)
            xs = [round(p[2]) for p in v['punti']]
            alte = [{round(x): y for t in v[c] for x, y in t} for c in ('ora', 'prima')]
            visti, attesi = [], []
            for a, b in zip(xs, xs[1:]):
                qui = [(h[a] + h[b]) / 2 for h in alte if a in h and b in h]
                alto = sum(qui) / 2 if len(qui) == 2 else (qui or [100])[0] + 40
                visti.append(colore_li(q, x0 + (a + b) / 2, y0 + alto))
                attesi.append(tinta if len(qui) == 2 else '')
            ok('linea_buchi, i colori, %s, %s: %s fra i mesi che hanno tutti e due i numeri, niente dove uno manca' % (
                detto, LINEE[m][0].lower(), tinta), visti == attesi and attesi.count('') == 2 * ('agosto' in detto),
               (visti, attesi))
        q.context.close()
    # una struttura con i numeri sbagliati resta fuori anche dalla linea di tutte
    s = storico_di(VENERDI, TRE)
    rotto = json.loads(json.dumps(s))
    rotto['strutture'][1]['periodi']['settimana']['appuntamenti']['totale'] += 1
    del s['strutture'][1]
    q, diversi = con_storico(br, err, rotto), {}
    for n, k in enumerate(PERIODI, 1):
        scheda(q, n)
        scegli_misura(q, 'visite')
        diversi.update(((k, c), x) for c, x in [*controlla_fili(q, s, k, 'visite').items(),
                                                *controlla_linea(q, s, k).items()])
    ok('linea_buchi, una struttura con i numeri sbagliati: la linea di tutte è quella delle altre due, e lei non ne ha una',
       not diversi and q.locator('#crescita svg.filo').count() == 3, diversi)
    q.context.close()
    # nessuna settimana intera e nessun mese abbastanza: la linea non c'e'. Dove va a mesi non si promette una settimana
    di_prova = lambda d: uguale(d, fatti=3) if d == date(2026, 11, 12) else dal(date(2026, 12, 14))(d)    # noqa: E731
    for detto, strutture_di, vista, perche, visite in (
            ('con due giorni di visite', [dal(date(2026, 12, 16))], 3, SENZA_SETTIMANE, '20'),
            ('con due disdetti e nient\'altro', [dal(date(2026, 12, 16), fatti=0, non_presentati=0, disdetti=1, turno=0,
                                                     occupati=0, pagamenti=0, cent=None)], 3, SENZA_PUNTI, '0'),
            ('Mese scorso di una dal 14 dicembre, con tre visite di prova a novembre, accanto a una con 26 mesi',
             [di_prova, cresce], 4, SENZA_PUNTI, '3')):
        q = con_storico(br, err, storico_di(VENERDI, dict(zip(('Centro Nord', 'Centro Sud'), strutture_di)),
                                            inizio={'Centro Nord': date(2026, 12, 14)} if vista == 4 else {}))
        scheda(q, vista)
        if vista == 4:
            scegli(q, 1)
        ok('linea_buchi, senza nemmeno un punto, %s: «%s», e la linea non c\'è' % (detto, perche),
           testo_di(q, '#striscia .nota') == perche and testo_di(q, '#striscia .grande') == visite
           and not q.evaluate(LINEA) and not q.evaluate(rotti), testo_di(q, '#striscia'))
        for m in LINEE:
            scegli_misura(q, m)
        ok('linea_buchi, senza nemmeno un punto, %s: i numeri si premono lo stesso' % detto,
           q.evaluate(premuti)[0] == ['occupazione_perc'])
        q.context.close()

    # -------------------------------------------------------------------------------------------------- linea_reparto
    s = tre['reparto']
    for larga in (1440, 390):
        q = con_storico(br, err, s, larga=larga)
        bottoni, diversi, pulito = q.locator('#striscia button').count(), {}, []
        for i, k in enumerate(PERIODI, 1):
            scheda(q, i)
            diversi.update(((k, c), x) for c, x in controlla_linea(q, s, k, tel=larga < 820).items())
            pulito.append(q.evaluate(SENZA_INCASSI))
        ok('linea_reparto, %d px: tre numeri da premere, con la loro linea come i dati; «incass» o «€» da nessuna parte'
           % larga, bottoni == 3 and not diversi and all(pulito), (bottoni, diversi, pulito))
        q.context.close()

    # ------------------------------------------------------------------------------------------------ due_percentuali
    # a novembre 2025 Centro Nord ha chiuso dal 21: 136 visite in 17 giorni; quest'anno 250 in 25
    q = con_storico(br, err, storico_di(VENERDI, {
        'Centro Nord': lambda d: dict(CHIUSO) if date(2025, 11, 20) < d < date(2025, 12, 1) else cresce(d)}))
    scheda(q, 4)
    v, vista_intera = q.evaluate(LINEA)['punti'][-1][0], q.evaluate(LEGGI)
    ok('due_percentuali, Mese scorso: il cartello confronta le medie e lo dice, «+25,0% a parità di giorni»; la striscia '
       'e la tabella i totali, +83,8%, senza quelle parole',
       v[3:] == ['▲+25,0% bene a parità di giorni', '250 visite in 25 giorni aperti, un anno prima 136 in 17']
       and vista_intera['striscia'][0][3][0] == '▲+83,8%' + ANNO + ' bene'
       and vista_intera['crescita'][0][3] == '▲+83,8%+114 bene'
       and 'a parità di giorni' not in testo_di(q, '.numeri') + testo_di(q, '#crescita'), (v, vista_intera))
    scegli_misura(q, 'non_presentati_perc')
    v = q.evaluate(LINEA)['punti'][-1][0]
    ok('due_percentuali: per una percentuale quelle parole non servono, e i giorni nemmeno',
       v == ['Novembre 2026', '9,1% non presentati', '11,1% un anno prima', '▼−2,0 punti bene'], v)
    q.context.close()

    # ------------------------------------------------------------------------------------------------------- cartello
    # a ogni punto: sta tutto dentro la scheda e si legge intero; sul telefono sopra la linea, se no in basso
    fuori_posto = """tel => {
        const l = document.querySelector('.linea'), c = l.querySelector('.cartello'), fuori = [];
        const tasto = key => l.dispatchEvent(new KeyboardEvent('keydown', {key, bubbles: true, cancelable: true}));
        tasto('Home');
        for (let i = 0; i <= +l.getAttribute('aria-valuemax'); i++) {
            if (i) tasto('ArrowRight');
            const [r, q, s] = [c, l, l.closest('.scheda')].map(e => e.getBoundingClientRect());
            if (getComputedStyle(c).opacity !== '1' || r.left < s.left || r.right > s.right || r.top < s.top
                || r.bottom > s.bottom || c.scrollWidth > c.clientWidth
                || (tel ? r.bottom > q.top + 1 : r.bottom > q.bottom || r.top < q.top)) {
                fuori.push([i, [r.left, r.top, r.right, r.bottom], [s.left, s.top, s.right, s.bottom], q.top]);
            }
        }
        return fuori; }"""
    s = tre['direzione']
    for larga in (360, 390, 768, 1280, 1920):
        q, fuori = con_storico(br, err, s, larga=larga), {}
        for i, k in enumerate(PERIODI, 1):
            scheda(q, i)
            for m in LINEE:
                scegli_misura(q, m)
                fuori[k, m] = q.evaluate(fuori_posto, larga < 820)
        ok('cartello, %d px: a ogni punto sta dentro la scheda%s' % (
            larga, ', sopra la linea e senza coprirla' if larga < 820 else ', in basso'), not any(fuori.values()),
           {c: x for c, x in fuori.items() if x})
        q.context.close()
    # sul telefono accanto all'ultimo punto ci sono 66 px, che a un milione di euro al giorno non bastano
    q = con_storico(br, err, storico_di(VENERDI, {'Centro Nord': per_anno((10, 1000000), (9, 900000))}), larga=360)
    scegli_misura(q, 'incasso')
    v = q.evaluate("""() => {
        const s = document.querySelector('#striscia').getBoundingClientRect(), r = e => e.getBoundingClientRect();
        const p = r(document.querySelector('.linea .punto:not(.segno)'));
        return [...document.querySelectorAll('.linea .fine')].map(e => [e.firstChild.textContent, r(e).right <= s.right,
            Math.round(r(e).left - (p.left + p.right) / 2)]); }""")
    ok('larghezze, 360 px, con un milione di euro al giorno: i due numeri in fondo alla linea stanno nella scheda, accanto '
       'al punto', v == [['1.000.000 €', True, 14], ['900.000 €', True, 14]], v)
    q.context.close()
    # i due numeri in fondo non toccano nessun'altra scritta: alti e vicini a quelli di un anno prima; con la
    # percentuale a zero, in un mese o sempre; con una struttura chiusa questa settimana
    vicini = per_anno((22, 2200), (21, 2100))
    senza = lambda d: dict(vicini(d), non_presentati=0)                                           # noqa: E731
    s = storico_di(VENERDI, {'Centro Nord': salvo(vicini, [(2026, 12)], senza),
                             'Centro Sud': lambda d: senza(d) if d < date(2026, 12, 14) else dict(CHIUSO)})
    for larga in (360, 390, 819, 860, 900, 1024, 1080, 1440):
        q, toccano = con_storico(br, err, s, larga=larga), {}
        for i, k in enumerate(PERIODI, 1):
            scheda(q, i)
            for quale in range(3):
                scegli(q, quale)
                toccano[k, quale] = q.evaluate(SCONTRI)
        ok('cartello, %d px: i due numeri in fondo alla linea non toccano nessun\'altra scritta, e le altre nemmeno '
           'fra loro' % larga, not any(toccano.values()), {c: x for c, x in toccano.items() if x})
        q.context.close()

    def quasi_zero(anno):
        """A dicembre di un anno un solo non presentato, di quell'altro nessuno; negli altri mesi tre al giorno."""
        return lambda d: dict(vicini(d), non_presentati=3 if d.month < 12 else int(d == date(anno, 12, 10)))

    visti = {}
    for anno in (2026, 2025):
        q = con_storico(br, err, storico_di(VENERDI, {'Centro Nord': quasi_zero(anno)}))
        scegli_misura(q, 'non_presentati_perc')
        visti[anno] = q.evaluate("""() => [...document.querySelectorAll('.linea .fine')].sort((a, b) =>
            a.getBoundingClientRect().top - b.getBoundingClientRect().top).map(e => e.textContent)""")
        q.context.close()
    ok('cartello: dei due numeri in fondo sta sopra il più alto, anche quando sono tutti e due in fondo alla scala',
       visti == {2026: ['0,3%dicembre', '0,0%un anno prima'], 2025: ['0,3%un anno prima', '0,0%dicembre']}, visti)
    s = tre['direzione']
    aperto = "() => [document.querySelectorAll('.linea.segue').length, document.querySelector('.cartello h3').textContent]"
    q, fine = con_storico(br, err, s, larga=390), '1–17 dicembre 2026'
    box = q.locator('.linea').bounding_box()
    q.touchscreen.tap(box['x'] + 150, box['y'] + 80)
    q.wait_for_timeout(300)         # il dito si e' alzato da un pezzo
    visti = [q.evaluate(aperto)]
    q.touchscreen.tap(box['x'] + 60, box['y'] + 80)
    visti.append(q.evaluate(aperto))
    q.touchscreen.tap(200, 90)
    visti.append(q.evaluate(aperto))
    ok('cartello, col dito: resta aperto, si sposta toccando un altro mese e si chiude toccando altrove',
       visti == [[1, 'Giugno 2026'], [1, 'Gennaio 2026'], [0, fine]], visti)
    q.dispatch_event('.linea', 'pointerdown', {'clientX': box['x'] + 150, 'pointerType': 'touch'})
    visti = [q.evaluate(aperto)[0], q.evaluate("document.activeElement.matches('.linea')")]
    q.touchscreen.tap(200, 90)
    ok('cartello, col dito: si chiude toccando altrove anche se il dito non ha dato il fuoco alla linea',
       visti == [1, False] and q.evaluate(aperto) == [0, fine], (visti, q.evaluate(aperto)))
    q.context.close()
    q = con_storico(br, err, s)
    box = q.locator('.linea').bounding_box()
    visti = []
    for x, y in ((300, 80), (500, 200), (300, -300)):
        q.mouse.move(box['x'] + x, box['y'] + y, steps=3)
        visti.append(q.evaluate(aperto))
    ok('cartello, col mouse: segue il puntatore, e fuori dalla linea torna l\'ultimo mese',
       visti == [[1, 'Marzo 2026'], [1, 'Giugno 2026'], [0, fine]] and testo_di(q, '.assi .qui') == 'dic', visti)
    # Mentre si legge un mese la pagina si ridisegna da sola: il cartello resta aperto su quel mese, e poi si chiude
    # come sempre. Col mouse la finestra non si prova: cambiando le misure sotto il puntatore c'e' un altro mese.
    # Con gli stessi numeri: movimento_fermo
    rileggi = "() => document.querySelector('#aggiorna').click()"
    altri_numeri = storico_di(VENERDI, dict(TRE, **{'Centro Nord': cresce}))
    for come, larga, mese, apre, chiude in (
            ('col mouse', 1440, 'Marzo 2026', lambda b: p2.mouse.move(b['x'] + 300, b['y'] + 80),
             lambda: p2.mouse.move(300, 20)),
            ('col dito', 390, 'Giugno 2026', lambda b: p2.touchscreen.tap(b['x'] + 150, b['y'] + 80),
             lambda: p2.touchscreen.tap(200, 90)),
            ('con la tastiera', 1440, 'Dicembre 2025', lambda b: p2.locator('.linea').press('Home'),
             lambda: p2.keyboard.press('Escape'))):
        p2, visti = con_storico(br, err, s, larga=larga), {}
        apre(p2.locator('.linea').bounding_box())
        servi(p2, altri_numeri, 'storico-direzione.json')
        for detto, fai in (
                ('aperto', None),
                ('altri numeri', lambda: p2.evaluate(rileggi)),
                ('i caratteri', lambda: p2.evaluate("document.fonts.dispatchEvent(new Event('loadingdone'))")),
                ('la finestra', lambda: p2.set_viewport_size({'width': larga - 20, 'height': 900}))):
            if fai and (come, detto) != ('col mouse', 'la finestra'):
                p2.evaluate("document.querySelector('#striscia').dataset.vecchia = '1'")
                fai()
                aspetta(p2, '#striscia:not([data-vecchia])')
                finito(p2)
            visti[detto] = p2.evaluate(aperto)
        chiude()
        ok('cartello, %s: aperto su %s ci resta se arrivano altri numeri o i caratteri e se cambia la finestra; poi si '
           'chiude come sempre' % (come, mese),
           set(map(tuple, visti.values())) == {(1, mese)} and p2.evaluate(aperto) == [0, fine],
           (visti, p2.evaluate(aperto)))
        if come == 'con la tastiera':
            p2.keyboard.press('Home')
            servi(p2, storico_di(VENERDI, {'Centro Nord': dal(date(2026, 7, 1))}), 'storico-direzione.json')
            p2.evaluate(rileggi)
            finito(p2)
            ok('cartello: se nei numeri nuovi quel mese non c\'è più si chiude, e la linea torna all\'ultimo',
               p2.evaluate(aperto) == [0, fine] and p2.get_attribute('.linea', 'aria-valuenow') == '5',
               (p2.evaluate(aperto), p2.get_attribute('.linea', 'aria-valuenow')))
        p2.context.close()

    # ------------------------------------------------------------------------------------------------- linea_tastiera
    q.locator('#striscia button').last.focus()
    q.keyboard.press('Tab')
    chi = "() => { const e = document.activeElement; return [e.getAttribute('role'), e.className, " \
          "(document.getElementById(e.getAttribute('aria-labelledby')) || {}).textContent, " \
          "['now', 'min', 'max'].map(x => e.getAttribute('aria-value' + x))]; }"
    ok('linea_tastiera: dopo i quattro numeri il fuoco va sulla linea, che si chiama «Visite al giorno» e ha 13 posti',
       q.evaluate(chi) == ['slider', 'linea', 'Visite al giorno', ['12', '0', '12']], q.evaluate(chi))
    visti = []
    for tasto in ('Home', 'ArrowLeft', 'ArrowRight', 'ArrowRight', 'End', 'ArrowRight', 'ArrowLeft', 'Escape'):
        q.keyboard.press(tasto)
        visti.append((q.get_attribute('.linea', 'aria-valuetext').split(':')[0], q.locator('.linea.segue').count()))
    ok('linea_tastiera: Inizio, Fine e le frecce vanno da un mese all\'altro senza uscire dalla linea; Esc chiude il '
       'cartello e torna all\'ultimo', visti == [
           ('Dicembre 2025', 1), ('Dicembre 2025', 1), ('Gennaio 2026', 1), ('Febbraio 2026', 1), (fine, 1), (fine, 1),
           ('Novembre 2026', 1), (fine, 0)], visti)
    q.keyboard.press('Home')
    q.keyboard.press('Shift+Tab')
    visti = [q.evaluate(aperto)[0], q.evaluate('document.activeElement.dataset.misura')]
    q.keyboard.press('Enter')
    ok('linea_tastiera: lasciando la linea il cartello si chiude; Invio su un numero cambia la linea, e il fuoco resta lì',
       visti == [0, 'occupazione_perc'] and testo_di(q, '#t-linea') == 'Stanze occupate'
       and q.evaluate('document.activeElement.dataset.misura') == 'occupazione_perc', visti)
    q.keyboard.press('Tab')
    servi(q, diverso(s), 'storico-direzione.json')
    q.evaluate("document.querySelector('#striscia').dataset.vecchia = '1'")
    q.evaluate("document.querySelector('#aggiorna').click()")
    q.wait_for_selector('#striscia:not([data-vecchia])')
    finito(q)
    ok('linea_tastiera: una lettura nuova rifà la vista, e il fuoco resta sulla linea della stessa misura',
       q.evaluate(chi)[:3] == ['slider', 'linea', 'Stanze occupate'], q.evaluate(chi))
    q.context.close()

    # --------------------------------------------------------------------------------------------- movimento_apertura
    grandi = "() => [...document.querySelectorAll('#striscia .grande')].map(e => e.textContent)"
    s = tre['direzione']
    ferma = con_storico(br, err, s)
    arrivata, attesa = ferma.evaluate(VISTA), attesa_periodo(s, 'mese')
    ferma.context.close()
    un_anno_fa = valori(insieme([st['periodi']['mese']['anno'] for st in s['strutture']]))
    q = in_moto(br, err, s)
    nascita = """() => [document.querySelector('#vista').classList.contains('prima-volta'),
        getComputedStyle(document.querySelector('.linea .tracce .ora')).opacity,
        document.querySelector('.linea .tracce').classList.contains('scopri')]"""
    visti = [q.evaluate(nascita), q.evaluate(grandi)]
    # i caratteri arrivano un momento dopo i numeri, come alla prima visita: la vista si rimisura, ma dopo l'apertura
    q.evaluate("() => { document.querySelector('#striscia').dataset.vecchia = '1'; "
               "document.fonts.dispatchEvent(new Event('loadingdone')); }")
    q.clock.run_for(330)
    visti.append(q.evaluate(grandi))
    ok('movimento_apertura: al primo disegno con i numeri (non a «carico i dati…») la vista entra e si disegna la linea di '
       'un anno prima; i numeri partono da quelli di un anno prima',
       visti == [[True, '0', True]] + [[scritto(un_anno_fa[m], m) for m in LINEE]] * 2, visti)
    q.clock.run_for(300)
    a_meta = q.evaluate(grandi)
    q.clock.run_for(400)            # 350 millesimi di attesa e 650 di salita: un secondo in tutto
    ok('movimento_apertura: in un secondo i numeri salgono a quelli di adesso, e la vista è quella di una pagina ferma, '
       'rimisurata con i caratteri arrivati nel frattempo',
       a_meta not in visti and q.evaluate(grandi) == [x[1] for x in attesa['striscia']] and q.evaluate(VISTA) == arrivata
       and q.locator('[data-vecchia]').count() == 0, (a_meta, q.evaluate(grandi)))
    scheda(q, 4)
    ok('movimento_apertura: la seconda vista non entra più', not q.evaluate(nascita)[0], q.evaluate(nascita))
    finisci(q)
    # quante volte la pagina chiede di disegnare un altro momento di un movimento, da qui in poi
    conta_quadri = """() => {
        const vero = requestAnimationFrame;
        window.quadri = 0;
        window.requestAnimationFrame = f => { quadri += 1; return vero(f); }; }"""
    q.evaluate(conta_quadri)
    q.evaluate("document.querySelector('#striscia').dataset.vecchia = '1'")
    visti = []
    for arrivano, passo in ((True, 600), (True, 900), (False, 200)):
        if arrivano:
            q.evaluate("document.fonts.dispatchEvent(new Event('loadingdone'))")
        q.clock.run_for(passo)
        visti.append((q.locator('[data-vecchia]').count(), q.evaluate('quadri')))
    ok('movimento_apertura: se i caratteri arrivano in due volte la vista si rimisura una volta sola, un secondo dopo '
       'gli ultimi, e mentre aspetta non chiede niente da disegnare', visti == [(1, 0), (1, 0), (0, 0)], visti)
    q.context.close()
    # con i caratteri gia' pronti la vista non si rimisura, e l'apertura finisce da sola
    q = in_moto(br, err, s, script='document.fonts.addEventListener = () => {};')
    finisci(q)
    q.evaluate(conta_quadri)
    q.clock.run_for(500)
    visti = q.evaluate(nascita)[1], q.evaluate(VISTA) == arrivata, q.evaluate('quadri')
    ok('movimento_apertura: anche senza rimisurarla, alla fine la vista è quella di una pagina ferma, la linea di '
       'quest\'anno si vede e non si chiede più niente da disegnare', visti == ('1', True, 0), visti)
    q.context.close()

    # ----------------------------------------------------------------------------------------------- movimento_arriva
    caso = random.Random(7)
    clic = "([dove, n]) => { const b = document.querySelectorAll(dove)[n]; if (b) b.click(); }"
    # quello che si muove appena premuto: nella stessa istruzione, perche' dura pochi decimi di secondo veri
    mossi_da = 'scelta => { (%s)(scelta); return (%s)(); }' % (clic, MOSSI)
    numeri_premuti, le_strutture, i_periodi = '#striscia button', '#strutture button', '.lato [data-scheda]'
    for larga in (1440, 390):
        ferma = con_storico(br, err, s, larga=larga)
        scegli(ferma, 2)
        scegli_misura(ferma, 'incasso')
        for passo in (15, 70, 240):
            q, brutti = in_moto(br, err, s, larga), []
            for _ in range(40):
                q.evaluate(clic, caso.choice([[numeri_premuti, caso.randrange(4)]] * 2 + [
                    [le_strutture, caso.randrange(4)], [i_periodi, caso.randrange(5)]]))
                q.clock.run_for(passo)
                brutti += q.evaluate(rotti) or []
            for scelta in ([i_periodi, 3], [le_strutture, 2], [numeri_premuti, 1]):
                q.evaluate(clic, scelta)
            finisci(q)
            differenze = [x for x in zip(*(a.evaluate(VISTA).split('<') for a in (q, ferma))) if x[0] != x[1]]
            ok('movimento_arriva, %d px: dopo 40 cambi di misura, struttura e periodo, uno ogni %d millesimi, anche appena '
               'aperta, la vista è quella di una pagina aperta lì' % (larga, passo), not differenze and not brutti,
               (brutti[:3], differenze[:5]))
            q.context.close()
        ferma.context.close()

    # ------------------------------------------------------------------------------------------------ movimento_fermo
    # chi ha chiesto meno movimento, e la scheda che non si vede: tutto al suo posto dal primo disegno
    nascosta = "Object.defineProperty(Document.prototype, 'hidden', {get: () => true});"
    # i colori dei bottoni sfumano quando ci si passa sopra o si accendono: non e' un movimento
    senza_colori = lambda q: [x for x in q.evaluate(MOSSI) if 'color' not in x[0]]                 # noqa: E731
    for detto, altro in (('chi vuole meno movimento', dict(reduced_motion='reduce')),
                         ('la scheda nascosta', dict(script=nascosta))):
        q = in_moto(br, err, s, **altro)
        visti = [q.evaluate(VISTA) == arrivata, senza_colori(q)]
        q.evaluate(clic, [numeri_premuti, 2])
        premuta = q.evaluate(VISTA)
        visti.append(q.evaluate(MOSSI) if 'reduced_motion' in altro else [])
        q.clock.run_for(2000)
        ok('movimento_fermo, %s: i numeri giusti ci sono al primo disegno, e premendo un numero la sua linea; niente si '
           'muove' % detto, visti == [True, [], []] and q.evaluate(VISTA) == premuta, visti)
        q.context.close()
    # gli stessi numeri letti di nuovo, in un altro momento, anche mentre si legge un cartello; poi dei numeri diversi,
    # che si muovono
    q = in_moto(br, err, s)
    servi(q, dict(s, creato='2026-12-18T06:30', prossimo='2026-12-18T07:00'), 'storico-direzione.json')
    for giro_n, detto in enumerate(('', ', col cartello aperto su agosto', None)):
        if giro_n == 1:
            q.focus('.linea')
            for _ in range(4):
                q.keyboard.press('ArrowLeft')
        elif giro_n == 2:
            servi(q, altri_numeri, 'storico-direzione.json')
        finisci(q)
        prima = q.evaluate(VISTA)
        gira = [x[1] for x in q.evaluate(mossi_da, ['#aggiorna', 0]) if x[0] == 'codice']
        finito(q)
        visti = [q.evaluate(VISTA) == prima, [x for x in senza_colori(q) if x[1] != 'icona']]
        q.clock.run_for(100)
        visti.append(q.evaluate(VISTA) == prima)
        if giro_n < 2:
            ok('movimento_fermo%s: una lettura nuova con gli stessi dati, fatti in un altro momento, non cambia e non '
               'muove niente; gira solo l\'icona di «Aggiorna»' % detto, visti == [True, [], True] and gira == ['icona']
               and q.evaluate(aperto) == [giro_n, ('1–17 dicembre 2026', 'Agosto 2026')[giro_n]],
               (visti, gira, q.evaluate(aperto)))
        else:
            ok('movimento_fermo: con dei dati diversi, invece, i numeri vanno da quelli di prima ai nuovi; il cartello '
               'resta su agosto', visti[0] is False and q.evaluate(aperto) == [1, 'Agosto 2026']
               and q.evaluate(grandi) != [x[1] for x in attesa_periodo(altri_numeri, 'mese')['striscia']],
               (visti, q.evaluate(aperto)))
    finisci(q)
    q.evaluate("dispatchEvent(new Event('beforeprint'))")
    servi(q, s, 'storico-direzione.json')
    q.evaluate("document.querySelector('#aggiorna').click()")
    finito(q)
    visti = [x for x in senza_colori(q) if x[1] != 'icona'], q.evaluate(grandi)
    ok('movimento_fermo: con l\'anteprima di stampa aperta anche i numeri diversi vanno subito al loro posto',
       visti == ([], [x[1] for x in attesa_periodo(s, 'mese')['striscia']]), visti)
    q.context.close()
    # in Oggi le barre crescono quando si apre, con i primi numeri o scegliendola, e quando si sceglie una struttura;
    # una lettura con un numero cambiato cambia quello e basta
    q, fermi = in_moto(br, err, s), []
    q.unroute('**/dati/oggi.json')
    q.route('**/dati/oggi.json', lambda r: fermi.append(r))
    q.goto(PAGINA)
    q.wait_for_selector('#striscia')
    q.evaluate(clic, [i_periodi, 0])            # i numeri di Oggi arrivano quando e' gia' scelta: «carico i dati…»
    fermi[0].fulfill(status=200, content_type='application/json', body=json.dumps(oggi_di(VENERDI, s)))
    finito(q)
    visti = [(sum(x[0] == 'cresce' for x in q.evaluate(MOSSI)), q.locator('#vista .barra').count())]
    for scelta in ([le_strutture, 1], [le_strutture, 0], [i_periodi, 3], [i_periodi, 0]):
        mossi = q.evaluate(mossi_da, scelta)
        visti.append((sum(x[0] == 'cresce' for x in mossi), q.locator('#vista .barra').count()))
    ok('movimento_fermo: in Oggi le barre crescono con i primi numeri, scegliendo una struttura e scegliendo Oggi',
       all(n == quante for n, quante in visti) and all(visti[n][0] for n in (0, 1, 2, 4)), visti)
    finisci(q)
    prima = q.evaluate(grandi)
    servi(q, oggi_di(VENERDI, s, **{'Centro Nord': (20, 1, 2, 0, 55)}))         # otto visite in piu' di prima
    q.clock.fast_forward(120000)            # la lettura che la pagina fa da sola ogni due minuti, e chiede solo Oggi
    finito(q)
    visti = [x for x in senza_colori(q) if x[1] != 'icona'], prima[1], q.evaluate(grandi)[1]
    ok('movimento_fermo: in Oggi una lettura con un numero cambiato lo aggiorna, e niente si muove',
       visti == ([], '39', '47'), visti)
    # la voce o la struttura gia' scelta: si torna in cima alla pagina, e la vista resta quella che c'e'
    for detto, n in (('Oggi', 0), ('Mese', 3)):
        q.evaluate(clic, [i_periodi, n])
        finisci(q)
        q.evaluate("document.querySelector('#striscia').dataset.vecchia = '1'")
        prima, visti = q.evaluate(VISTA), []
        for scelta in ([i_periodi, n], [le_strutture, 0]):
            sceso = q.evaluate('() => { scrollTo(0, 300); return scrollY; }')
            mossi = [x for x in q.evaluate(mossi_da, scelta) if 'color' not in x[0]]
            visti.append((sceso > 0, mossi, q.evaluate('scrollY'), q.evaluate(VISTA) == prima))
        ok('movimento_fermo, %s: premendo la voce o la struttura già scelta si torna in cima alla pagina, e niente si '
           'muove' % detto, visti == [(True, [], 0, True)] * 2, visti)
    q.context.close()
    # la pagina che si ridisegna da sola durante l'apertura: subito tutto al suo posto
    for detto, fai, altro in (
            ('la finestra più stretta', lambda q: q.set_viewport_size({'width': 1200, 'height': 900}), dict(larga=1200)),
            # solo i due avvisi: una stampa vera dura piu' dei movimenti che potrebbero ripartire dopo
            ('la stampa', lambda q: q.evaluate(
                "['beforeprint', 'afterprint'].forEach(x => dispatchEvent(new Event(x)))"), {})):
        q = in_moto(br, err, s)
        q.clock.run_for(250)
        q.evaluate("document.querySelector('#striscia').dataset.vecchia = '1'")
        fai(q)
        q.wait_for_selector('#striscia:not([data-vecchia])')
        visti = [q.evaluate(VISTA), senza_colori(q)]
        q.clock.run_for(2000)
        ferma = con_storico(br, err, s, **altro)
        uguale_a = visti[0] == ferma.evaluate(VISTA)
        ferma.context.close()
        ok('movimento_fermo, %s durante l\'apertura: subito i numeri giusti, e niente si muove' % detto,
           (uguale_a, visti[1], q.evaluate(VISTA) == visti[0]) == (True, [], True),
           (uguale_a, visti[1], q.evaluate(VISTA) == visti[0]))
        scala = [x[1] for x in q.evaluate(mossi_da, [numeri_premuti, 2]) if x[0] == 'appare']
        ok('movimento_fermo, %s: e dopo, premendo un numero, la scala nuova compare sfumando come sempre' % detto,
           scala == ['nuova'], scala)
        q.context.close()
    # l'aspetto cambia i colori tutti insieme, senza sfumare e senza rifare niente
    q = in_moto(br, err, s)
    finisci(q)
    prima = q.evaluate(VISTA)
    q.evaluate("document.querySelector('#aspetto').click()")
    ok('movimento_fermo, l\'aspetto: cambiano solo i colori', q.evaluate(MOSSI) == [] and q.evaluate(VISTA) == prima,
       q.evaluate(MOSSI))
    # scelta una struttura si muovono le frecce dei quattro numeri, non quelle delle tabelle
    frecce = [x[2] for x in q.evaluate(mossi_da, [le_strutture, 2]) if x[0] in ('sale', 'scende')]
    ok('movimento_fermo: scelta una struttura le frecce delle tabelle restano ferme, quelle dei quattro numeri no',
       frecce == [True] * 8 and q.locator('#crescita .c i').count() == 32, frecce)
    finisci(q)
    q.evaluate(clic, [i_periodi, 0])
    q.evaluate(conta_quadri)
    q.evaluate(clic, [i_periodi, 3])
    visti = q.evaluate(grandi), q.evaluate('quadri')
    ok('movimento_fermo: tornando alla stessa vista numeri e linee ci sono già, senza niente da disegnare un poco alla '
       'volta', visti == ([x[1] for x in attesa_periodo(s, 'mese', 2)['striscia']], 0), visti)
    q.context.close()

    # --------------------------------------------------------------------------------------------------- linea_colori
    # la linea in un momento: l'altezza del primo punto; se il verde e il rosso sono scambiati, in lei e nelle quattro
    # piccole; dove sono i due numeri in fondo; se e' comparsa invece di muoversi
    com_e = """() => [Number(document.querySelector('.linea .tracce .ora').getAttribute('d').split(/[^-\\d.]+/)[2]),
        [...document.querySelectorAll('.tracce')].map(t => t.classList.contains('rovescio')),
        [...document.querySelectorAll('.linea .fine')].map(e =>
            e.style.transform + getComputedStyle(e).transitionDuration),
        document.querySelector('.linea .tracce').classList.contains('compare')]"""

    def strada(q):
        """Un movimento da adesso alla fine, ogni 16 millesimi di secondo: quanta strada ha fatto, e com_e."""
        passi = []
        for _ in range(45):
            passi.append(q.evaluate(com_e))
            q.clock.run_for(16)
        return [(p[0] - passi[0][0]) / (passi[-1][0] - passi[0][0] or 1) for p in passi], passi

    def a_sei_decimi(fatta, passi):
        """Se la strada si fa una volta sola, senza tornare indietro, e in tutte e cinque le linee il verde e il rosso
        si scambiano a sei decimi."""
        return fatta == sorted(fatta) and [p[1] for p in passi] == [[f > .6] * 5 for f in fatta]

    q = in_moto(br, err, s)
    finisci(q)
    prima = q.evaluate(com_e)
    q.evaluate(clic, [numeri_premuti, 2])
    fatta, passi = strada(q)
    ok('linea_colori: da visite a non presentati le linee partono da dove sono e arrivano in poco più di sei decimi di '
       'secondo, e il verde e il rosso si scambiano una volta sola, a sei decimi della strada',
       passi[0][0] == prima[0] and a_sei_decimi(fatta, passi) and fatta[37] < 1 == fatta[44],
       [(f, p[1]) for f, p in zip(fatta, passi)])
    ok('linea_colori: i due numeri in fondo vanno subito al loro posto, senza scivolare',
       all(p[2] == passi[0][2] for p in passi) and passi[0][2] != prima[2] and all(x.endswith('0s') for x in passi[0][2]),
       (prima[2], passi[0][2]))
    disegno = "() => document.querySelector('.linea .tracce .ora').getAttribute('d')"
    q.evaluate(clic, [numeri_premuti, 3])
    q.clock.run_for(200)
    a_meta = q.evaluate(disegno)
    q.evaluate(clic, [numeri_premuti, 0])
    subito, (fatta, _) = q.evaluate(disegno), strada(q)
    ok('linea_colori: premendo un altro numero a metà strada la linea riparte da dov\'è, senza salti',
       subito == a_meta and fatta == sorted(fatta) and fatta[1] < .1, (subito == a_meta, fatta))
    mese = q.evaluate(disegno)
    q.evaluate(clic, [i_periodi, 4])
    subito = q.evaluate(disegno), q.evaluate(com_e)[3]
    finisci(q)
    ok('linea_colori: da Mese a Mese scorso, che hanno mesi diversi, la linea nuova è subito al suo posto',
       subito == (q.evaluate(disegno), True) and subito[0] != mese, subito)
    q.evaluate(clic, [numeri_premuti, 2])
    q.clock.run_for(64)
    q.evaluate(clic, [i_periodi, 1])
    visti = q.evaluate(com_e)[1]
    ok('linea_colori: se subito dopo la misura si va alle settimane, le linee nuove nascono già con i loro colori',
       visti == [True] * 5, visti)
    q.context.close()
    # subito dopo la misura si va anche altrove: i colori che si vedono restano fino a sei decimi della strada nuova
    for detto, altro in (
            ('si preme una struttura', lambda: q.evaluate(clic, [le_strutture, 2])),
            ('arrivano altri numeri', lambda: (servi(q, altri_numeri, 'storico-direzione.json'), q.evaluate(rileggi),
                                               finito(q)))):
        q = in_moto(br, err, s)
        finisci(q)
        q.evaluate(clic, [numeri_premuti, 2])
        q.clock.run_for(64)
        altro()
        fatta, passi = strada(q)
        ok('linea_colori: se subito dopo la misura %s, i colori si scambiano a sei decimi della strada nuova' % detto,
           a_sei_decimi(fatta, passi), [(f, p[1]) for f, p in zip(fatta, passi)])
        q.context.close()

    # ------------------------------------------------------------------------------------------ reparto_senza_incassi
    letti.clear()
    apri(pg, PAGINA + '?pubblico=reparto')
    ok('reparto_senza_incassi: la pagina chiede solo oggi.json e storico-reparto.json',
       sorted(set(letti)) == ['oggi.json', 'storico-reparto.json'], letti)
    pulito = [pg.evaluate(SENZA_INCASSI)]
    for i in range(5):
        scheda(pg, i)
        pulito.append(pg.evaluate(SENZA_INCASSI))
    ok('reparto_senza_incassi: in nessuna vista, nemmeno nel codice della pagina, nel titolo o nei <details> aperti, '
       '«incass» o «€»', all(pulito), pulito)
    servi(pg, inv, 'storico-reparto.json')          # lo storico della Direzione, con gli incassi
    apri(pg, PAGINA + '?pubblico=reparto')
    scheda(pg, 1)
    v = pg.evaluate(LEGGI)
    ok('uno storico della Direzione al Reparto: «dati non validi: non li mostro», nessun numero e nessun «€»',
       v['avvisi'] == [NON_VALIDI] and pg.locator('#vista .avviso.grave').count() == 1
       and '€' not in pg.text_content('body') and not v['striscia'] and not v['crescita'], v)
    # una chiave «incassi» in un giorno di Centro Sud: la sua nota rossa dice solo «dati non validi», mai il motivo, che
    # nominerebbe gli incassi
    con_incassi = inventato('reparto', NORD_STORICO, SUD_STORICO)
    con_incassi['strutture'][1]['giorni'][0]['incassi'] = {'numero': 1, 'cent': 2500}
    servi(pg, con_incassi, 'storico-reparto.json')
    apri(pg, PAGINA + '?pubblico=reparto')
    pulito, rossi = [pg.evaluate(SENZA_INCASSI)], []
    for i in range(1, 5):
        scheda(pg, i)
        rossi.append(pg.locator('#vista .avviso.grave').all_text_contents())
        pulito.append(pg.evaluate(SENZA_INCASSI))
    ok('reparto_senza_incassi: con una chiave «incassi» in Centro Sud, in ogni vista la sua nota rossa dice solo «dati non '
       'validi», senza il motivo; nella pagina né «incass» né «€»',
       all(pulito) and rossi == [['Centro Sud · ' + NON_VALIDI]] * 4, rossi)
    pg.unroute('**/dati/storico-reparto.json')
    servi(pg, inventato('reparto', NORD_STORICO, SUD_STORICO), 'storico-direzione.json')
    apri(pg)
    scheda(pg, 1)
    v = pg.evaluate(LEGGI)
    ok('uno storico del Reparto alla Direzione: «dati non validi: non li mostro», nessun numero',
       v['avvisi'] == [NON_VALIDI] and pg.locator('#vista .avviso.grave').count() == 1 and not v['striscia']
       and not v['crescita'], v)
    pg.unroute('**/dati/storico-direzione.json')

    # ------------------------------------------------------------------------------------------------ come_si_contano
    voci_note = ['appuntamenti', 'fatti', 'da fare', 'da segnare', 'non presentati', 'disdetti', 'da confermare',
                 'mezze giornate senza medico', 'occupazione delle stanze', 'visite', 'interventi di sala', 'incassi',
                 'giorni aperti', 'crescita', 'punti', 'quando non c\'è un confronto', '—']
    apri(pg, PAGINA + '?pubblico=reparto')
    viste_note, note_reparto = [pg.locator('.come-si-contano dt').all_text_contents()], testo_di(pg, '.come-si-contano')
    apri(pg)
    viste_note.append(pg.locator('.come-si-contano dt').all_text_contents())
    ok('come_si_contano: una nota per numero e per parola della crescita; al Reparto tutte tranne gli incassi',
       viste_note == [[v for v in voci_note if v != 'incassi'], voci_note], viste_note)
    nota = testo_di(pg, '.come-si-contano')
    ok('come_si_contano: in fondo una nota per numero (fatti, da segnare, da confermare, incassi…) e il Riepilogo',
       all(t in nota for t in ('Come si contano', 'arrivo segnato, anche con la visita ancora in corso',
                               'orario finito senza esito', 'anche gli interventi delle sale operatorie', 'incassi',
                               'il Riepilogo del periodo, non come la pagina Statistiche, che lascia fuori i non '
                               'presentati')), nota)
    ok('come_si_contano: gli incassi di tutte insieme sono di chi segna i pagamenti; al Reparto questo non c\'è',
       'Quelli di tutte insieme sono delle strutture che segnano i pagamenti' in nota
       and 'pagament' not in note_reparto.lower(), (nota, note_reparto))

    # ----------------------------------------------------------------------------------------------------- vettori_js
    # i vettori passano come testo e si leggono con JSON.parse nella pagina: con un dict Playwright farebbe di
    # «__proto__» il prototipo invece di una chiave, e di un numero di 4300 cifre un oggetto invece di Infinity
    with open(VETTORI, encoding='utf-8') as f:
        testo = f.read()
    vettori = json.loads(testo)
    verdetti = pg.evaluate("""t => JSON.parse(t).map(v => {
        try { return CruscottoOnline.controlla(v.pacchetto).length === 0; } catch (e) { return 'eccezione: ' + e; }
    })""", testo)
    diversi = [(v['nome'], j) for v, j in zip(vettori, verdetti) if j is not v['valido']]
    ok('vettori_js: CruscottoOnline.controlla dà lo stesso verdetto di controlla_pacchetto su %d vettori' % len(vettori),
       len(verdetti) == len(vettori) and not diversi, diversi[:5])
    # «prossimo» e «fine giornata» (passo 2): giorno e ora, o null, con le stesse parole del programma
    attesi = {'prossimo con lo spazio al posto della «T»: "2026-12-11 10:30"':
              ['Pacchetto: «prossimo» deve essere giorno e ora, come 2026-12-11T10:30, o null'],
              'prossimo con un\'ora che non esiste: "2026-12-11T25:00"':
              ['Pacchetto: «prossimo» deve essere giorno e ora, come 2026-12-11T10:30, o null'],
              'fine giornata che non è giorno e ora: "domani"':
              ['Centro Nord: «fine giornata» deve essere giorno e ora, come 2026-12-11T10:30, o null'],
              'oggi senza prossimo': ['Pacchetto: manca «prossimo»']}
    detti = pg.evaluate("""([t, nomi]) => Object.fromEntries(JSON.parse(t).filter(v => nomi.includes(v.nome))
        .map(v => [v.nome, CruscottoOnline.controlla(v.pacchetto)]))""", [testo, list(attesi)])
    ok('vettori_js: «prossimo» e «fine giornata» sbagliati, con le stesse parole di controlla_pacchetto', detti == attesi,
       detti)

    # ----- ogni 120 secondi si rilegge oggi.json, lo storico se manca, non va o è di ieri; una lettura che non risponde
    # con il fuso opposto (UTC-11): fra i due, a ogni ora del giorno uno ha la data diversa da quella italiana
    ctx2 = contesto(br, timezone_id='Pacific/Pago_Pago')
    pg2 = ctx2.new_page()
    letti2 = []
    segui(pg2, err, letti2)
    prima = len(err)
    pg2.route('**/dati/storico-direzione.json', lambda r: r.abort())         # all'apertura lo storico non arriva
    pg2.clock.install()             # l'orologio della pagina lo manda avanti la prova
    apri(pg2)
    scheda(pg2, 0)
    v = pg2.evaluate(LEGGI)
    ok('in un fuso indietro di 12 ore i dati di oggi sono ancora di oggi',
       len(v['oggi']) == len(strutture) + 1 and 'nessun dato di oggi' not in testo_di(pg2, '#vista'), v['oggi'])
    scheda(pg2, 2)
    v = pg2.evaluate(LEGGI)
    ok('lo storico non letto: la vista Settimana scorsa dice «%s»' % RETE, v['avvisi'] == [RETE] and not v['striscia'], v)
    pg2.unroute('**/dati/storico-direzione.json')
    n = len(letti2)
    with pg2.expect_request('**/dati/storico-direzione.json'):
        pg2.clock.run_for(121000)
    finito(pg2)
    ok('dopo 120 secondi la pagina rilegge anche lo storico che manca',
       sorted(letti2[n:]) == ['oggi.json', 'storico-direzione.json'], letti2[n:])
    controlla_periodo(pg2, storico, 'settimana_scorsa', 'riletto lo storico che mancava')
    # uno storico che arriva ma non si può mostrare (qui un testo che non è JSON) si rilegge anche lui dopo 120 secondi
    servi(pg2, 'questo non è un pacchetto', 'storico-direzione.json')
    pg2.click('#aggiorna')
    pg2.wait_for_selector('#vista .avviso.grave')
    finito(pg2)
    pg2.unroute('**/dati/storico-direzione.json')
    n = len(letti2)
    with pg2.expect_request('**/dati/oggi.json'):
        pg2.clock.run_for(121000)
    finito(pg2)
    ok('uno storico che non si può mostrare: dopo 120 secondi la pagina lo rilegge',
       sorted(letti2[n:]) == ['oggi.json', 'storico-direzione.json'], letti2[n:])
    controlla_periodo(pg2, storico, 'settimana_scorsa', 'riletto lo storico che non si poteva mostrare')
    scheda(pg2, 0)
    prima_letti = len(letti2)
    with pg2.expect_request('**/dati/oggi.json'):
        pg2.clock.run_for(121000)
    finito(pg2)
    ok('ogni 120 secondi la pagina rilegge oggi.json (lo storico, che ora c\'è, no) e rifà la vista senza crescere',
       letti2[prima_letti:] == ['oggi.json'] and len(pg2.evaluate(LEGGI)['oggi']) == len(strutture) + 1,
       (letti2[prima_letti:], pg2.evaluate(LEGGI)['oggi']))
    # una lettura che non risponde si lascia dopo 30 secondi; quella dopo legge di nuovo
    fermi = []
    pg2.route('**/dati/oggi.json', lambda r: fermi.append(r))
    pg2.click('#aggiorna')
    for _ in range(100):
        if fermi:
            break
        pg2.wait_for_timeout(50)
    pg2.clock.run_for(30001)
    finito(pg2)
    v = pg2.evaluate(LEGGI)
    ok('una lettura che non risponde: dopo 30 secondi «%s», con i numeri di prima' % RETE,
       len(fermi) == 1 and v['avvisi'] == [RETE] and len(v['oggi']) == len(strutture) + 1, (len(fermi), v))
    for r in fermi:
        r.abort()               # la pagina l'ha gia' lasciata: cosi' non resta appesa alla chiusura
    pg2.unroute('**/dati/oggi.json')
    pg2.click('#aggiorna')
    pg2.wait_for_selector('#vista .avviso.rete', state='detached')
    finito(pg2)
    v = pg2.evaluate(LEGGI)
    ok('dopo, «Aggiorna» legge di nuovo: niente avviso, le righe di oggi',
       not v['avvisi'] and len(v['oggi']) == len(strutture) + 1, v)
    # passata la mezzanotte italiana lo storico, che è del giorno prima, si rilegge: se no le viste dei periodi
    # resterebbero a ieri. Alle 23:55 e alle 0:01 italiane a Pago Pago (e in UTC) è lo stesso giorno: conta l'italiano
    for quando, attese, detto in (
            (datetime.combine(OGGI, time(23, 55), ROMA), ['oggi.json'], 'alle 23:55 italiane lo storico di oggi resta'),
            (datetime.combine(DOMANI, time(0, 1), ROMA), ['oggi.json', 'storico-direzione.json'],
             'passata la mezzanotte italiana, ogni 120 secondi si rilegge anche lo storico, che è del giorno prima')):
        n = len(letti2)
        pg2.clock.set_system_time(quando)       # l'ora del muro; i 120 secondi li conta run_for
        with pg2.expect_request('**/dati/oggi.json'):
            pg2.clock.run_for(121000)
        finito(pg2)
        ok(detto, sorted(letti2[n:]) == attese, letti2[n:])
    # una data che non e' un testo ({"toString": 0}, che non si puo' nemmeno scrivere come testo) in Centro Sud: solo
    # lei in rosso, nessun errore JavaScript, e il giro dei 120 secondi va avanti
    strana = inventato('direzione', NORD_STORICO, SUD_STORICO)
    strana['strutture'][1]['periodi']['settimana']['da'] = {'toString': 0}
    servi(pg2, strana, 'storico-direzione.json')
    errori_prima = len(err)
    pg2.click('#aggiorna')
    finito(pg2)
    scheda(pg2, 1)
    rossi = [[r[0] for r in pg2.evaluate(LEGGI)['crescita'] if r[1:] == ['dati non validi']],
             pg2.locator('#vista .avviso.non-valida b').all_text_contents()]
    n = len(letti2)
    with pg2.expect_request('**/dati/oggi.json'):
        pg2.clock.run_for(121000)
    finito(pg2)
    ok('una data {"toString": 0} in Centro Sud: nella vista Settimana solo Centro Sud in rosso, nessun errore '
       'JavaScript, e dopo 120 secondi la pagina rilegge oggi.json',
       rossi == [['Centro Sud']] * 2 and 'oggi.json' in letti2[n:] and len(err) == errori_prima,
       (rossi, letti2[n:], err[errori_prima:]))
    pg2.unroute('**/dati/storico-direzione.json')
    # se decidere se rileggere lo storico si rompe (qui l'ora italiana: Object.fromEntries rotto apposta), il giro
    # rilegge tutti e due; le letture restano ferme finche' Object.fromEntries non e' rimesso, che serve al disegno.
    # Prima una lettura che va: con la rete giu' il giro deciderebbe senza guardare l'ora. fast_forward e non run_for:
    # il giro scatta una volta alla fine, e i 30 secondi delle letture ferme non passano
    pg2.click('#aggiorna')
    finito(pg2)
    fermi = []
    pg2.route('**/dati/*.json', lambda r: fermi.append(r))
    pg2.evaluate("""() => { window.veroFromEntries = Object.fromEntries;
        Object.fromEntries = () => { throw new Error('rotto apposta'); }; }""")
    pg2.clock.fast_forward(121000)
    pg2.evaluate('() => { Object.fromEntries = window.veroFromEntries; }')
    for _ in range(100):
        if len(fermi) >= 2:
            break
        pg2.wait_for_timeout(50)
    for r in fermi:
        r.continue_()
    pg2.unroute('**/dati/*.json')
    finito(pg2)
    ok('con l\'ora italiana rotta il giro dei 120 secondi non si ferma: rilegge oggi.json e lo storico',
       sorted(r.request.url.rsplit('/', 1)[1] for r in fermi) == ['oggi.json', 'storico-direzione.json']
       and len(err) == errori_prima, ([r.request.url for r in fermi], err[errori_prima:]))
    err[prima:] = [e for e in err[prima:] if 'Failed to load resource' not in e]     # le richieste fallite: volute

    # --------------------------------------------------------------------------------- pages_direzione, pages_reparto
    # i pacchetti del programma di prova; in «oggi» anche due strutture inventate: di festa le sue sono tutte a zero.
    # Senza il prossimo invio e la fine della giornata: la pagina cambierebbe con l'ora della prova (i ritardi sono dopo)
    dati = {n: dict(pg.request.get(PAGINA + 'dati/%s.json' % f).json(), prossimo=None)
            for n, f in (('oggi', 'oggi'), ('direzione', 'storico-direzione'), ('reparto', 'storico-reparto'))}
    dati['oggi']['strutture'] = [dict(st, fine_giornata=None) for st in dati['oggi']['strutture']] + [NORD, SUD]
    servi(pg, dati['oggi'])
    apri(pg)
    scheda(pg, 0)
    locale = pg.evaluate(LEGGI)
    p1 = ctx.new_page()
    p1.add_init_script("""const vera = SubtleCrypto.prototype.importKey;
        SubtleCrypto.prototype.importKey = function (...a) { window.importata = a; return vera.apply(this, a); };""")
    visto = pages(p1, chiuse(dati, 'direzione'), frammento('direzione'))
    aperta(p1)
    scheda(p1, 0)
    online = p1.evaluate(LEGGI)
    ok('pages_direzione: «del gruppo · Direzione», e in Oggi gli stessi nomi e numeri della pagina locale',
       testo_di(p1, '#pubblico') == 'del gruppo · Direzione' and len(locale['oggi']) == 1 + len(dati['oggi']['strutture'])
       and online == locale, (testo_di(p1, '#pubblico'), online, locale))
    for i, k in enumerate(PERIODI):
        scheda(p1, i + 1)
        controlla_periodo(p1, dati['direzione'], k, 'pages_direzione')
    ok('pages_direzione: degli incassi si parla', not p1.evaluate(SENZA_INCASSI))
    ok('pages_direzione: window.CruscottoOnline ha solo le sue quattro funzioni; la chiave non è lì né in window',
       p1.evaluate("""() => [Object.keys(CruscottoOnline).sort(), Object.values(CruscottoOnline).map(v => typeof v),
           Object.getOwnPropertyNames(window).filter(n => window[n] instanceof CryptoKey)]""")
       == [['carica', 'controlla', 'crescita', 'somma'], ['function'] * 4, []])
    chiave = p1.evaluate("() => [importata[0], ...importata.slice(2), importata[1].length, importata[1].every(b => !b)]")
    ok('pages_direzione: la chiave serve solo ad aprire e non si può rileggere; i suoi 32 byte sono azzerati',
       chiave == ['raw', 'AES-GCM', False, ['decrypt'], 32, True], chiave)
    pulita(p1, visto, 'pages_direzione')
    p1 = ctx.new_page()
    visto = pages(p1, chiuse(dati, 'reparto'), '?pubblico=direzione' + frammento('reparto'))    # conta solo il frammento
    aperta(p1)
    pulito = [p1.evaluate(SENZA_INCASSI)]
    scheda(p1, 0)
    nomi = [r[0] for r in p1.evaluate(LEGGI)['oggi']]
    pulito.append(p1.evaluate(SENZA_INCASSI))
    for i, k in enumerate(PERIODI):
        scheda(p1, i + 1)
        controlla_periodo(p1, dati['reparto'], k, 'pages_reparto')
        pulito.append(p1.evaluate(SENZA_INCASSI))
    ok('pages_reparto: «del gruppo · Reparto», tutte le strutture, si leggono solo i file reparto-*; in nessuna vista '
       '«incass» o «€»', testo_di(p1, '#pubblico') == 'del gruppo · Reparto' and all(pulito)
       and nomi == [s['nome'] for s in dati['oggi']['strutture']] + ['Tutte insieme']
       and sorted(visto.raw) == ['reparto-oggi.json', 'reparto-storico.json'],
       (testo_di(p1, '#pubblico'), nomi, visto.raw, pulito))
    pulita(p1, visto, 'pages_reparto')
    # con i numeri del mese scorso, che il programma di prova non ha: sono di un'altra ora, quindi in un browser nuovo
    dati['direzione'], ctx = tre['direzione'], contesto(br)

    # ------------------------------------------------ i controlli d'avvio: ognuno ferma tutto prima di leggere i dati
    giusto, k, b64u = frammento('direzione'), cruscotto_busta.testo_chiave(CHIAVI['direzione']), cruscotto_busta._b64u
    for prova, dopo, finto, testo in (
            ('pages_senza_frammento', '', '', SENZA_CHIAVE),
            ('pages_frammento_storto, senza k', '#p=direzione.1', '', NON_APRE),
            ('pages_frammento_storto, k di 42 caratteri', '#p=direzione.1&k=' + b64u(bytes(range(31))), '', NON_APRE),
            ('pages_frammento_storto, k senza gli ultimi due caratteri', giusto[:-2], '', NON_APRE),
            ('pages_frammento_storto, k con «+»', giusto[:-1] + '+', '', NON_APRE),
            # l'ultimo carattere porta 4 bit e 2 zeri: «9» darebbe gli stessi byte di «8», ma non e' come si scrive
            ('pages_frammento_storto, k con l\'ultimo carattere non canonico', giusto[:-1] + '9', '', NON_APRE),
            ('pages_frammento_storto, p=prova.1', '#p=prova.1&k=' + k, '', NON_APRE),
            ('pages_frammento_storto, p=direzione.0', '#p=direzione.0&k=' + k, '', NON_APRE),
            ('pages_frammento_storto, un parametro in più', giusto + '&x=1', '', NON_APRE),
            ('pages_service_worker, una registrazione', giusto, """navigator.serviceWorker.getRegistrations = async () =>
                [{unregister: async () => { window.tolto = true; return true; }}];""", ESTRANEO),
            # si chiede di toglierlo e non si aspetta: se si blocca il testo si legge lo stesso, se non va nessun errore
            ('pages_service_worker, una registrazione che si blocca', giusto, """
                navigator.serviceWorker.getRegistrations = async () => [{unregister: () => {
                    window.tolto = true; return new Promise(() => {}); }}];""", ESTRANEO),
            ('pages_service_worker, una registrazione che non si toglie', giusto, """
                navigator.serviceWorker.getRegistrations = async () => [{unregister: async () => {
                    window.tolto = true; throw new Error('non si toglie'); }}];""", ESTRANEO),
            ('pages_service_worker, nessuna registrazione e un controller', giusto,
             "Object.defineProperty(navigator.serviceWorker, 'controller', {get: () => ({})});", ESTRANEO),
            ('pages_service_worker, getRegistrations() che rifiuta e un controller', giusto, """
                navigator.serviceWorker.getRegistrations = async () => { throw new Error('negato'); };
                Object.defineProperty(navigator.serviceWorker, 'controller', {get: () => ({})});""", ESTRANEO),
            ('pages_service_worker, una registrazione e il controller negato', giusto, """
                navigator.serviceWorker.getRegistrations = async () =>
                    [{unregister: async () => { window.tolto = true; return true; }}];
                Object.defineProperty(navigator.serviceWorker, 'controller',
                                      {get: () => { throw new Error('negato'); }});""", ESTRANEO),
            ('pages_non_https', giusto, "Object.defineProperty(window, 'isSecureContext', {get: () => false});",
             SOLO_HTTPS),
            ('pages_troppo_vecchio, senza crypto.subtle', giusto, 'delete Crypto.prototype.subtle;', TROPPO_VECCHIO),
            ('pages_troppo_vecchio, senza TextDecoder', giusto, 'delete window.TextDecoder;', TROPPO_VECCHIO),
            ('pages_troppo_vecchio, senza fetch', giusto, 'delete window.fetch;', TROPPO_VECCHIO),
            ('pages_troppo_vecchio, AES-GCM che non va', giusto,
             'SubtleCrypto.prototype.decrypt = async () => new ArrayBuffer(3);', TROPPO_VECCHIO),
            # manca una cosa che i controlli non guardano: mai una pagina bianca
            ('pages_troppo_vecchio, senza replaceChildren', giusto, 'delete Element.prototype.replaceChildren;',
             TROPPO_VECCHIO)):
        p1 = ctx.new_page()
        if finto:
            p1.add_init_script(finto)       # gira prima degli script della pagina
        visto = pages(p1, chiuse(dati, 'direzione'), dopo)
        letto = messaggio(p1)
        ok('%s: nella pagina solo «%s», e nessuna richiesta dei dati' % (prova, testo), letto == testo and not visto.raw,
           (letto[:200], visto.raw))
        indirizzi = [p1.evaluate(STAMPA, quando) for quando in ('beforeprint', 'afterprint')]
        ok(prova + ': stampata, l\'indirizzo è senza la chiave; dopo torna', indirizzi == [CRUSCOTTO, CRUSCOTTO + dopo],
           indirizzi)
        if 'tolto' in finto:
            ok(prova + ': tolta (unregister)', p1.evaluate('window.tolto === true'))
        if 'replaceChildren' in finto:
            ok(prova + ': il perché resta nella console', ['replaceChildren' in e for e in visto.errori] == [True],
               visto.errori)
            visto.errori.clear()
        pulita(p1, visto, prova)
    p1 = ctx.new_page()
    visto = pages(p1, chiuse(dati, 'direzione'), giusto, dentro='https://esempio.invalid/')
    letto = messaggio(p1.frames[-1])
    ok('pages_iframe: dentro un\'altra pagina solo «%s», e nessuna richiesta dei dati' % IFRAME,
       p1.frames[-1].url.startswith(CRUSCOTTO) and letto == IFRAME and not visto.raw, (letto[:200], visto.raw))
    pulita(p1, visto, 'pages_iframe', ('esempio.invalid', urlsplit(CRUSCOTTO).hostname))

    # il pubblico su Pages lo dice solo il collegamento: finche' non l'ha letto la pagina non e' mai della Direzione
    p1 = ctx.new_page()
    visto = pages(p1, {}, '')
    messaggio(p1)
    p1.evaluate('() => CruscottoOnline.carica(true)')
    ok('pages_senza_frammento: ferma senza collegamento, la pagina non chiede i file della Direzione',
       sorted(visto.raw) == ['reparto-oggi.json', 'reparto-storico.json'], visto.raw)
    pulita(p1, visto, 'pages_senza_frammento, il pubblico')
    # un browser che non dice se c'e' un service worker (i dati dei siti bloccati): la pagina si apre lo stesso
    for prova, finto in (
            ('getRegistrations() che rifiuta',
             "navigator.serviceWorker.getRegistrations = async () => { throw new Error('negato'); };"),
            ('controller che non si legge', """Object.defineProperty(navigator.serviceWorker, 'controller',
                {get: () => { throw new Error('negato'); }});""")):
        p1 = ctx.new_page()
        p1.add_init_script(finto)
        visto = pages(p1, chiuse(dati, 'direzione'), giusto)
        aperta(p1)
        scheda(p1, 0)
        ok('pages_service_worker, %s: la pagina si apre lo stesso' % prova,
           len(p1.evaluate(LEGGI)['oggi']) == 1 + len(dati['oggi']['strutture']), testo_di(p1, 'body')[:200])
        pulita(p1, visto, 'pages_service_worker, ' + prova)

    # un browser che non sa leggere cruscotto.js (qui JavaScript spento), o che si ferma a meta' (qui senza Intl), resta
    # a index.html: il testo, senza i pulsanti
    for prova, con_js in (('senza lo script', False), ('lo script si ferma a metà', True)):
        p1 = contesto(br, java_script_enabled=con_js).new_page()
        p1.add_init_script('delete window.Intl;')
        visto = pages(p1, {}, giusto)
        ok('pages_troppo_vecchio, %s: si legge «%s», e i pulsanti non si vedono' % (prova, TROPPO_VECCHIO),
           p1.locator('#troppo-vecchio').is_visible() and p1.locator('#troppo-vecchio').text_content() == TROPPO_VECCHIO
           and p1.locator('button:visible').count() == 0 and ['Intl' in e for e in visto.errori] == [True] * con_js,
           (p1.locator('button:visible').count(), visto.errori))
        visto.errori.clear()
        pulita(p1, visto, 'pages_troppo_vecchio, ' + prova)
    # un browser che va, invece, non deve vedere quel testo nemmeno per un attimo: puo' disegnare la pagina prima che
    # avvia() lo tolga, percio' conta com'e' appena nasce. La cornice si vede da subito, come al passo 1
    p1 = ctx.new_page()
    p1.add_init_script("""window.nati = {};
        new MutationObserver(() => ['#troppo-vecchio', '.cornice'].forEach(s => {
            const nato = document.querySelector(s);
            if (nato && !nati[s]) nati[s] = getComputedStyle(nato).display;
        })).observe(document, {childList: true, subtree: true});""")
    apri(p1)
    nati = [p1.evaluate('nati')]
    visto = pages(p1, chiuse(dati, 'direzione'), giusto)
    aperta(p1)
    nati.append(p1.evaluate('nati'))
    ok('pages_troppo_vecchio, un browser che va: nella pagina locale e su Pages quel testo nasce già nascosto, e la '
       'cornice si vede da subito', nati == [{'#troppo-vecchio': 'none', '.cornice': 'grid'}] * 2, nati)
    pulita(p1, visto, 'pages_troppo_vecchio, un browser che va')

    # -------------------------------------------- quello che una busta puo' dire a pagina intera, all'apertura o dopo
    p1 = ctx.new_page()
    visto = pages(p1, chiuse(dati, 'direzione', chiave=bytes(range(64, 96))), giusto)
    letto = messaggio(p1)
    ok('pages_chiave_sbagliata: buste chiuse con un\'altra chiave, nella pagina solo «%s»' % NON_APRE, letto == NON_APRE,
       letto[:200])
    pulita(p1, visto, 'pages_chiave_sbagliata')
    p1 = ctx.new_page()
    visto = pages(p1, chiuse(dati, 'direzione', 2), giusto)
    letto = messaggio(p1)
    ok('pages_sostituito: busta di generazione 2, collegamento 1: nella pagina solo «%s»' % SOSTITUITO,
       letto == SOSTITUITO, letto[:200])
    pulita(p1, visto, 'pages_sostituito')
    p1 = ctx.new_page()
    p1.clock.install()              # l'orologio della pagina lo manda avanti la prova
    mandate = chiuse(dati, 'direzione')
    visto = pages(p1, mandate, giusto)
    aperta(p1)
    prima = p1.locator('#striscia').count()
    mandate.update(chiuse(dati, 'direzione', 2))            # la chiave cambia mentre la pagina e' aperta
    p1.clock.fast_forward(150000)
    letto, n = messaggio(p1), len(visto.raw)
    p1.clock.run_for(241000)
    p1.wait_for_timeout(300)
    ok('pages_sostituito, a pagina aperta: alla lettura dopo solo «%s», e la pagina non legge più niente' % SOSTITUITO,
       prima == 1 and letto == SOSTITUITO and len(visto.raw) == n,
       (prima, letto[:200], visto.raw))
    pulita(p1, visto, 'pages_sostituito, a pagina aperta')

    # ---------------------------------- quello che si legge al posto dei numeri di un file: la pagina resta e rilegge
    with mock.patch.object(cruscotto_busta, 'FORMATO', 'cruscotto-busta-aes/2'):
        nuove = chiuse(dati, 'direzione')
    for prova, mandate, generazione, testo in (
            ('pages_in_attesa', chiuse(dati, 'direzione'), 2, 'in attesa dei dati con la chiave nuova'),
            ('pages_formato_nuovo', nuove, 1, 'i dati sono in un formato più nuovo: aggiorna la pagina'),
            ('pages_nessun_dato', {}, 1, 'nessun dato ancora'),
            ('pages_rete', dict.fromkeys(nuove), 1, RETE)):
        p1 = ctx.new_page()
        p1.clock.install()
        visto = pages(p1, mandate, frammento('direzione', generazione))
        aperta(p1)
        letti = []
        for i in (0, 4):
            scheda(p1, i)
            v = p1.evaluate(LEGGI)
            letti.append((v['avvisi'], v['striscia'], v['oggi'], v['crescita']))
        ok('%s: in Oggi e in Mese scorso, al posto dei numeri, «%s»' % (prova, testo), letti == [([testo], [], [], [])] * 2
           and testo_di(p1, '#pubblico') == 'del gruppo · Direzione', letti)
        mandate.update(chiuse(dati, 'direzione', generazione))
        p1.clock.fast_forward(150000)
        aspetta(p1, '#striscia [data-misura]')
        aspetta(p1, '#aggiorna:enabled')
        visti = [len(p1.evaluate(LEGGI)['crescita'])]
        scheda(p1, 0)
        visti.append(len(p1.evaluate(LEGGI)['oggi']))
        ok(prova + ': arrivate le buste giuste, dopo 2 minuti i numeri, in Mese scorso e in Oggi',
           visti == [len(dati['direzione']['strutture']) + 1, len(dati['oggi']['strutture']) + 1],
           (visti, testo_di(p1, '#vista')[:200]))
        pulita(p1, visto, prova)

    # ----------------------------------------------------- pages_busta_rotta: il file di Oggi rotto, lo storico buono
    buone = chiuse(dati, 'direzione')
    busta = json.loads(buone['direzione-oggi.json'])
    testa, sigillo = (base64.urlsafe_b64decode(busta[c] + '==') for c in ('intestazione', 'sigillo'))
    # dentro, un pacchetto buono: se il controllo non ci fosse, i numeri si vedrebbero
    oggi = json.dumps(dict(dati['oggi'], strutture=[dict(NORD, nome='Centro Nòrd')]), ensure_ascii=False)
    for detto, rotta in (
            ('tagliata a metà', buone['direzione-oggi.json'][:-9]),
            ('3.000.001 caratteri', json.dumps(busta).ljust(3000001)),      # gli spazi intorno in JSON sono permessi
            ('una chiave in più nella busta', dict(busta, altro=1)),
            ('sigillo con un byte in meno', dict(busta, sigillo=b64u(sigillo[:-1]))),
            ('sigillo senza testo', dict(busta, sigillo=b64u(sigillo[:28]))),
            ('intestazione con una chiave in più',
             dict(busta, intestazione=b64u(json.dumps(dict(json.loads(testa), altro=1)).encode()))),
            ('intestazione di 4097 byte', dict(busta, intestazione=b64u(testa.ljust(4097)))),
            ('intestazione non in UTF-8', dict(busta, intestazione=b64u(testa.replace(b'aes/1', b'aes/\xff')))),
            ('generazione che non è un numero', dict(busta, intestazione=b64u(testa.replace(b':1,', b':"1",')))),
            ('pubblico Reparto nel file della Direzione',
             cruscotto_busta.chiudi(dati['oggi'], CHIAVI['direzione'], 'reparto', 1)),
            ('lo storico al posto di oggi', buone['direzione-storico.json']),
            ('dice di essere lo storico, ma dentro è oggi', chiusa(oggi.encode(), 'storico')),
            # come in k: il carattere dopo l'ultimo da' gli stessi byte, ma non e' come si scrive
            ('base64url non canonico', dict(busta, sigillo=busta['sigillo'][:-1] + chr(ord(busta['sigillo'][-1]) + 1))),
            ('base64 normale, con + e /', dict(busta, sigillo=base64.b64encode(sigillo).decode().rstrip('='))),
            ('dentro non è UTF-8', chiusa(oggi.encode('latin-1'))),
            ('dentro 2.097.153 byte', chiusa(oggi.encode().rjust(2097153))),
            ('dentro non è JSON', chiusa(oggi.encode()[:-1]))):
        p1 = ctx.new_page()
        visto = pages(p1, dict(buone, **{'direzione-oggi.json': rotta if isinstance(rotta, str) else json.dumps(rotta)}),
                      giusto)
        aperta(p1)
        scheda(p1, 0)
        v = p1.evaluate(LEGGI)
        scheda(p1, 4)
        ok('pages_busta_rotta, %s: in Oggi solo «%s», e Mese scorso si vede lo stesso' % (detto, NON_VALIDI),
           v['avvisi'] == [NON_VALIDI] and not v['striscia'] and not v['oggi']
           and len(p1.evaluate(LEGGI)['crescita']) == len(dati['direzione']['strutture']) + 1,
           (v, testo_di(p1, '#vista')[:200]))
        pulita(p1, visto, 'pages_busta_rotta, ' + detto)

    # ------------------------------------ pages_cambio_frammento: un altro collegamento incollato nella stessa scheda
    p1 = ctx.new_page()
    visto = pages(p1, dict(buone, **chiuse(dati, 'reparto')), giusto)
    visto.k.append(cruscotto_busta.testo_chiave(CHIAVI['reparto']))
    aperta(p1)
    titoli = [testo_di(p1, '#pubblico')]
    for dopo, chi in ((frammento('reparto'), 'Reparto'), ('#p=reparto.1', None), (giusto, 'Direzione')):
        p1.evaluate('f => { location.hash = f; }', dopo)
        if chi:
            aspetta(p1, '#pubblico:text("%s")' % chi)
            aperta(p1)
        titoli.append(testo_di(p1, '#pubblico') if chi else messaggio(p1))
    ok('pages_cambio_frammento: da p=direzione.1 a p=reparto.1 la pagina si ricarica e mostra il Reparto; con un '
       'collegamento incompleto si ferma, e con quello giusto riparte',
       titoli == ['del gruppo · Direzione', 'del gruppo · Reparto', NON_APRE, 'del gruppo · Direzione']
       and p1.locator('#striscia').count() == 1, titoli)
    pulita(p1, visto, 'pages_cambio_frammento')

    # ----------------------- pages_stampa: sul foglio il browser scrive l'indirizzo della pagina, dove c'e' la chiave
    # solo gli avvisi della stampa: pdf() legge l'indirizzo prima di beforeprint, la stampa vera dopo (provata a mano)
    p1 = ctx.new_page()
    visto = pages(p1, buone, giusto)
    aperta(p1)
    indirizzi = [p1.evaluate(STAMPA, quando) for quando in ('beforeprint', 'afterprint', 'beforeprint')]
    scheda(p1, 4)               # un browser che non dice quando ha finito
    indirizzi.append(p1.evaluate('location.href'))
    ok('pages_stampa: mentre si stampa l\'indirizzo è senza la chiave; dopo, o alla prima scelta, il collegamento è di '
       'nuovo intero', indirizzi == [CRUSCOTTO, CRUSCOTTO + giusto] * 2, indirizzi)
    pulita(p1, visto, 'pages_stampa')

    # ------------------------------- il ritmo delle letture e i ritardi, su Pages: oggi e' venerdi' 11/12/2026
    # Centro Nord manda fino alle 20:30 (fine_giornata), Centro Sud oggi non manda (null) o manda fino a fine_sud. creato
    # e prossimo sono del pacchetto, come li scrive il programma: valgono per tutte e due
    venerdi, sabato = date(2026, 12, 11), date(2026, 12, 12)
    storico_11 = inventato('direzione', NORD_STORICO, SUD_STORICO, creato='2026-12-11T06:00', prossimo='2026-12-12T07:30')

    def due(creato='11T10:30', prossimo='11T11:00', fine='11T20:30', fine_sud=None, fatti=8):
        """«Oggi» di Centro Nord e Centro Sud; le ore senza l'anno e il mese."""
        creato, prossimo, fine, fine_sud = (x and '2026-12-' + x for x in (creato, prossimo, fine, fine_sud))
        d = date.fromisoformat(creato[:10])
        return pacchetto(struttura('Centro Nord', (fatti, 1, 1, 0, 4), (d + UN_GIORNO, 9), (5, 24), d, fine),
                         struttura('Centro Sud', (6, 0, 2, 1, 9), (d + UN_GIORNO, 5), (7, 36), d, fine_sud),
                         creato=creato, prossimo=prossimo)

    def ore(h, m=0, giorno=venerdi):
        """Un'ora italiana: a dicembre quella UTC e' un'ora prima."""
        return alle(giorno, h - 1, m)

    def manda(buste, oggi, storico=storico_11):
        """Un invio: le buste che la pagina trova da qui in avanti."""
        buste.update(chiuse({'oggi': oggi, 'direzione': storico}, 'direzione'))

    def pagina_alle(quando, oggi, storico=storico_11, vista=0, dove=None, script='', **altro):
        """La pagina su Pages aperta a quell'ora, con l'orologio fermo, in un browser che non la conosce (o in dove):
        lei, quello che ha visto e le sue buste."""
        p1, buste = (dove or contesto(br, **altro)).new_page(), {}
        p1.add_init_script(script)
        ferma_a(p1, quando)
        manda(buste, oggi, storico)
        visto = pages(p1, buste, giusto)
        aperta(p1)
        scheda(p1, vista)
        return p1, visto, buste

    def vai_alle(p1, quando):
        """Sposta avanti l'orologio come a un PC che si risveglia: il giro scatta una volta sola, all'arrivo. Poi aspetta
        la fine della lettura, se ne e' cominciata una."""
        p1.clock.fast_forward(round(quando.timestamp() * 1000 - p1.evaluate('Date.now()')))
        finito(p1)

    def a_passi(p1, da, a):
        """Da un'ora all'altra 2 minuti alla volta, come a una pagina sveglia: a ogni passo da' l'ora."""
        while da < a:
            da += timedelta(minutes=2)
            vai_alle(p1, da)
            yield da

    def letture(visto):
        return [visto.raw.count('direzione-%s.json' % n) for n in ('oggi', 'storico')]

    # quello che cambia con l'ora: la riga piccola, l'ora dei dati e il suo punto (quelli che si vedono: sul telefono
    # sono altri), le note, la pastiglia sotto il titolo, il primo numero della striscia e, in Oggi, ogni struttura con
    # la sua pastiglia e il suo numero. Il punto ha il nome del suo colore nel foglio di stile, note e pastiglie quello
    # del loro. posti: ogni pastiglia sta sotto il suo nome o sotto il titolo, e le note sopra la striscia. prossimi:
    # anche «I prossimi giorni», se ci sono, hanno le stesse pastiglie
    ritardi = """() => {
        const nomi = {}, prova = document.body.appendChild(document.createElement('i'));
        for (const n of ['verde', 'sabbia', 'sabbia-fondo', 'male', 'errore', 'errore-fondo', 'tenue', 'chiuso']) {
            prova.style.color = 'var(--' + n + ')';
            nomi[getComputedStyle(prova).color] = n;
        }
        prova.remove();
        const uno = q => document.querySelector(q), tutti = q => [...document.querySelectorAll(q)];
        const colore = (e, che, pezzo) => nomi[getComputedStyle(e, pezzo)[che]];
        const scritta = e => e && [e.textContent, {'sabbia su sabbia-fondo': 'sabbia', 'errore su errore-fondo': 'rosso',
            'tenue su chiuso': 'grigio'}[colore(e, 'color') + ' su ' + colore(e, 'backgroundColor')]];
        const sotto = (e, x) => !e || !x || e.getBoundingClientRect().top >= x.getBoundingClientRect().bottom;
        const ora = tutti('.stato').find(e => e.offsetParent) || uno('#ora');
        const striscia = uno('#striscia'), delTitolo = uno('.testata .pastiglia');
        const pastiglie = q => tutti(q + ' tbody tr').map(r => scritta(r.querySelector('.pastiglia'))).join(' | ');
        const note = tutti('#vista .avviso'), righe = tutti('#oggi tbody tr').map(r => ({nome: r.querySelector('bdi')
            || r.cells[0], pastiglia: r.querySelector('.pastiglia'), numero: r.cells[1] ? r.cells[1].textContent : ''}));
        return {sopra: uno('.testata .sopra').textContent, ora: ora.hidden ? '' : ora.textContent,
            punto: ora.hidden ? '' : colore(ora, 'backgroundColor', '::before'), note: note.map(scritta),
            sotto: scritta(delTitolo), somma: striscia && striscia.querySelector('.grande').textContent,
            righe: righe.map(r => [r.nome.textContent, scritta(r.pastiglia), r.numero]),
            posti: sotto(delTitolo, uno('#titolo')) && righe.every(r => sotto(r.pastiglia, r.nome))
                && note.every(n => sotto(striscia, n)),
            prossimi: !uno('#prossimi') || pastiglie('#prossimi') === pastiglie('#oggi')};
    }"""

    def righe(nord=None, sud=None, somma='32'):
        """Le righe di Oggi con le pastiglie delle due strutture; somma: quella di tutte insieme, None senza la riga."""
        return [['Centro Nord', nord, '14'], ['Centro Sud', sud, '18']] + [['Tutte insieme', None, somma]] * bool(somma)

    tutte = 'Oggi · Tutte le strutture'
    normale = {'sopra': tutte, 'ora': 'dati delle 10:30', 'punto': 'verde', 'note': [], 'sotto': None, 'somma': '32',
               'righe': righe(), 'posti': True, 'prossimi': True}

    def controlla_ritardi(p1, prova, **cambi):
        """Adesso la vista e' quella di Oggi di sempre, con questi cambi."""
        v, attesa = p1.evaluate(ritardi), dict(normale, **cambi)
        ok(prova, v == attesa, {c: (v[c], attesa[c]) for c in v if v[c] != attesa[c]})

    # ------------------------------------------------------------------------------------------------------------- ritmo
    p1, visto, buste = pagina_alle(ore(10, 31), due())
    visti = [letture(visto)]
    for secondi in (29 * 60 + 59, 1, 119, 1):           # fino alle 11:00:59, alle 11:01, alle 11:02:59 e alle 11:03
        p1.clock.run_for(secondi * 1000)
        finito(p1)
        visti.append(letture(visto))
    ok('ritmo: aperta alle 10:31, la pagina rilegge «oggi» alle 11:01, un minuto dopo il prossimo invio, e non prima; '
       'gli stessi dati, di nuovo alle 11:03', visti == [[1, 1], [1, 1], [2, 1], [2, 1], [3, 1]], visti)
    manda(buste, due('11T11:00', '11T11:30', fatti=9))
    vai_alle(p1, ore(11, 5))
    visti = [p1.evaluate(ritardi)['somma'], letture(visto)]
    vai_alle(p1, ore(11, 30))
    visti.append(letture(visto))
    buste['direzione-oggi.json'] = None                 # la rete manca
    vai_alle(p1, ore(11, 31))
    visti += [p1.evaluate(ritardi)['note'], letture(visto)]
    manda(buste, due('11T11:30', '11T12:00'))
    vai_alle(p1, ore(11, 32))
    visti.append(letture(visto))
    vai_alle(p1, ore(11, 33))
    visti += [p1.evaluate(ritardi)['note'], letture(visto)]
    ok('ritmo: dopo dei dati nuovi si aspetta il loro prossimo invio; se la rete manca si riprova dopo 2 minuti',
       visti == ['33', [4, 1], [4, 1], [[RETE, 'rosso']], [5, 1], [5, 1], [], [6, 1]], visti)
    visti = []
    for minuto in (30, 31, 32, 33):
        vai_alle(p1, ore(7, minuto, sabato))
        visti.append(letture(visto)[1])
    prima = letture(visto)
    p1.click('#aggiorna')
    finito(p1)
    ok('ritmo: lo storico si rilegge quando arriva il suo, sabato alle 7:31, e di nuovo dopo 2 minuti; «Aggiorna» li '
       'rilegge subito tutti e due', visti == [1, 2, 2, 3] and letture(visto) == [n + 1 for n in prima],
       (visti, prima, letture(visto)))
    pulita(p1, visto, 'ritmo')
    p1, visto, buste = pagina_alle(ore(11, 20), due())
    visti = []
    for secondi in (119, 1):
        p1.clock.run_for(secondi * 1000)
        finito(p1)
        visti.append(letture(visto)[0])
    ok('ritmo: se il prossimo invio doveva già arrivare si riprova dopo 2 minuti, non a ogni giro', visti == [1, 2],
       visti)
    pulita(p1, visto, 'ritmo, dati in ritardo')
    p1, visto, buste = pagina_alle(ore(10, 31) + timedelta(seconds=40), due())
    visti = []
    for secondi in (29 * 60 + 19, 31):                  # fino alle 11:00:59 e alle 11:01:30
        p1.clock.run_for(secondi * 1000)
        finito(p1)
        visti.append(letture(visto)[0])
    ok('ritmo: una lettura parte entro 30 secondi dalla sua ora', visti == [1, 2], visti)
    pulita(p1, visto, 'ritmo, entro 30 secondi')
    p1, visto, buste = pagina_alle(ore(10, 31), due(), dict(storico_11, prossimo='2026-12-11T10:40'))
    vai_alle(p1, ore(10, 41))
    visti = [letture(visto)]
    p1.click('#aggiorna')
    finito(p1)
    for minuto in (42, 43):
        vai_alle(p1, ore(10, minuto))
        visti.append(letture(visto))
    ok('ritmo: si rilegge solo quello dei due file che è ora di rileggere; dopo «Aggiorna», se i dati sono gli stessi, '
       'tutti e due dopo 2 minuti', visti == [[1, 2], [2, 3], [3, 4]], visti)
    pulita(p1, visto, 'ritmo, «Aggiorna»')
    # lo storico di stamattina vale fino a domani alle 7:30, anche riletto; «oggi» no: dopo «Manda adesso» GitHub puo'
    # dare ancora per qualche minuto la copia di prima
    p1, visto, buste = pagina_alle(ore(10, 31), due())
    p1.click('#aggiorna')
    finito(p1)
    visti = [letture(visto)] + [letture(visto) for _ in a_passi(p1, ore(10, 31), ore(11, 1))]
    ok('ritmo: dopo «Aggiorna» con gli stessi dati «oggi» si rilegge ogni 2 minuti, e lo storico, che arriva di nuovo '
       'domani alle 7:30, non più', visti == [[n, 2] for n in range(2, 18)], visti)
    pulita(p1, visto, 'ritmo, «Aggiorna» con gli stessi dati')
    # dalla sera alla mattina con l'ultimo invio perso: ogni 2 minuti sarebbero 331 letture
    p1, visto, buste = pagina_alle(ore(20, 31), due('11T20:00', '11T20:30'))
    quante = {quando: letture(visto)[0] for quando in a_passi(p1, ore(20, 31), ore(7, 29, sabato))}
    visti = [quante[q] for q in (ore(22, 29), ore(22, 31), ore(22, 39), ore(22, 41), ore(7, 29, sabato))]
    manda(buste, due('12T07:30', '12T08:00', '12T20:30'),
          dict(storico_11, creato='2026-12-12T07:30', prossimo='2026-12-14T07:30'))
    for ora, minuto in ((7, 31), (7, 59), (8, 1), (8, 2), (8, 3)):
        vai_alle(p1, ore(ora, minuto, sabato))
        visti.append(letture(visto)[0])
    ok('ritmo: con l\'ultimo invio perso, da due ore dopo quando doveva arrivare «oggi» si rilegge ogni 10 minuti: 115 '
       'letture dalle 20:31 alle 7:31', visti[:6] == [60, 61, 61, 62, 114, 115], visti)
    ok('ritmo: la mattina dopo, con i primi dati buoni, torna quello di sempre; lo storico si è letto due volte',
       visti[5:] == [115, 115, 116, 116, 117] and letture(visto)[1] == 2, (visti, letture(visto)))
    pulita(p1, visto, 'ritmo, una notte')
    p1, visto, buste = pagina_alle(ore(12, 57), due())
    buste['direzione-oggi.json'], visti = None, []
    for ora, minuto in ((12, 59), (13, 1), (13, 3), (13, 10), (13, 11)):
        vai_alle(p1, ore(ora, minuto))
        visti.append(letture(visto)[0])
    ok('ritmo: ogni 10 minuti anche se la rete manca', visti == [2, 3, 3, 3, 4], visti)
    pulita(p1, visto, 'ritmo, fermo da ore e senza rete')

    # ----------------------------------------------------------------------------------- in_ritardo, non_manda, ascolto
    tardi, ferma = ['in ritardo: dati delle 10:30', 'sabbia'], ['ferma dalle 10:30', 'rosso']
    nord_tardi = dict(sopra=tutte + ' (Centro Nord in ritardo)', punto='sabbia', righe=righe(tardi))
    nord_ferma = dict(sopra=tutte + ' (senza Centro Nord: ferma)', punto='male', somma='18',
                      righe=righe(ferma, None, '18'), note=[['Centro Nord non manda dalle 10:30', 'rosso']])
    # vale l'ora italiana, su ogni dispositivo: nei primi due fusi non e' lo stesso giorno
    for fuso in ('Pacific/Kiritimati', 'Pacific/Pago_Pago', 'Europe/Rome'):
        p1, visto, buste = pagina_alle(ore(10, 31), due(), timezone_id=fuso)
        detti = []
        for quando, prova, cambi in (
                (ore(11, 14), 'in_ritardo: alle 11:14 tutto come sempre', {}),
                (ore(11, 15), 'in_ritardo: anche alle 11:15, un quarto d\'ora dopo il prossimo invio', {}),
                (ore(11, 16), 'in_ritardo: dalle 11:16 la pastiglia sabbia sotto il nome, i numeri ancora nella somma, '
                              '«Centro Nord in ritardo» nella riga piccola e il punto sabbia', nord_tardi),
                (ore(11, 20), 'in_ritardo: alle 11:20 lo stesso', nord_tardi),
                (ore(13), 'non_manda: alle 13:00, due ore dopo il prossimo invio, ancora in ritardo', nord_tardi),
                (ore(13, 1), 'non_manda: dalle 13:01 la pastiglia rossa, i numeri fuori dalla somma, la nota sopra la '
                             'striscia e il punto rosso; Centro Sud, che oggi non manda, come sempre', nord_ferma),
                (ore(15), 'non_manda: alle 15:00 lo stesso', nord_ferma)):
            vai_alle(p1, quando)
            controlla_ritardi(p1, '%s (fuso %s)' % (prova, fuso), **cambi)
            detti.append(testo_di(p1, '#detto'))
            p1.evaluate("document.querySelector('#detto').textContent = ''")
        ok('ascolto: la riga per chi ascolta dice una volta sola che Centro Nord è in ritardo, e una che non manda '
           '(fuso %s)' % fuso, detti[1:] == ['', 'Centro Nord in ritardo: dati delle 10:30', '', '',
                                             'Centro Nord non manda dalle 10:30', ''], detti)
        if fuso == 'Europe/Rome':
            scegli(p1, 1)
            controlla_ritardi(p1, 'non_manda, scelta Centro Nord: i suoi numeri, la pastiglia sotto il titolo e la nota',
                              sopra='Oggi · Centro Nord', punto='male', somma='14', sotto=ferma, note=nord_ferma['note'],
                              righe=[['Centro Nord', None, '14']])
            detti = [testo_di(p1, '#detto')]
            scegli(p1, 2)
            controlla_ritardi(p1, 'non_manda, scelta Centro Sud, che oggi non manda: niente di diverso',
                              sopra='Oggi · Centro Sud', somma='18', righe=[['Centro Sud', None, '18']])
            scegli(p1, 0)
            detti.append(testo_di(p1, '#detto'))
            ok('ascolto: scegliendo Centro Nord si sente anche la sua pastiglia, e con tutte la riga piccola per intero',
               detti[0].startswith('Oggi · Centro Nord. Venerdì 11 dicembre 2026. ferma dalle 10:30. 14 appuntamenti')
               and detti[1].startswith(nord_ferma['sopra'] + '. Venerdì 11 dicembre 2026. 18 appuntamenti'), detti)
            manda(buste, due('11T15:00', '11T15:30'))
            vai_alle(p1, ore(15, 10))
            controlla_ritardi(p1, 'non_manda: quando i dati tornano, tutto come sempre', ora='dati delle 15:00')
            vai_alle(p1, ore(15, 50))
            ok('ascolto: un altro ritardo si dice di nuovo',
               testo_di(p1, '#detto') == 'Centro Nord in ritardo: dati delle 15:00', testo_di(p1, '#detto'))
            p1.evaluate("document.querySelector('#detto').textContent = ''")
            buste['direzione-oggi.json'] = None
            vai_alle(p1, ore(15, 52))
            detti = [testo_di(p1, '#detto'), p1.evaluate(ritardi)['note']]
            ok('ascolto: se la vista si rifà per altro, come quando manca la rete, il ritardo già detto non si ripete',
               detti == ['', [[RETE, 'rosso']]], detti)
        pulita(p1, visto, 'in_ritardo, non_manda (fuso %s)' % fuso)
    # tutte e due: ferme non c'e' niente da sommare, e non si vede uno zero
    p1, visto, buste = pagina_alle(ore(11, 14), due(fine_sud='11T20:30'))
    vai_alle(p1, ore(11, 16))
    controlla_ritardi(p1, 'in_ritardo, tutte e due', punto='sabbia', righe=righe(tardi, tardi),
                      sopra=tutte + ' (Centro Nord e Centro Sud in ritardo)')
    vai_alle(p1, ore(13, 1))
    controlla_ritardi(p1, 'non_manda, tutte e due: i numeri di ognuna, senza la striscia e senza «Tutte insieme»',
                      sopra=tutte + ' (senza Centro Nord: ferma, Centro Sud: ferma)', punto='male', somma=None,
                      note=[['Centro Nord e Centro Sud non mandano dalle 10:30', 'rosso']],
                      righe=righe(ferma, ferma, None))
    v, detto, nomi = p1.evaluate(LEGGI), testo_di(p1, '#detto'), p1.evaluate(dove_sta, 'Centro Nord')
    ok('non_manda, tutte e due: niente frase, e «I prossimi giorni» senza la somma, con le pastiglie; una riga sola '
       'per chi ascolta; i nomi sempre dentro <bdi>', v['frase'] is None
       and [r[0] for r in v['prossimi']] == [n + ferma[0] for n in ('Centro Nord', 'Centro Sud')]
       and detto == 'Centro Nord e Centro Sud non mandano dalle 10:30' and nomi[0] >= 8 and not (nomi[1] or nomi[2]),
       (v['frase'], v['prossimi'], detto, nomi))
    sotto = leggi_carta(p1, 'giorni')['sotto']
    ok('giorno_per_giorno: con tutte e due ferme lo dice di tutte e due',
       sotto == 'Le visite, settimana per settimana, anche di Centro Nord e Centro Sud', sotto)
    pulita(p1, visto, 'non_manda, tutte e due')
    # i giorni passati di chi e' fermo sono buoni: «Giorno per giorno» li conta, e lo dice
    p1, visto, buste = pagina_alle(ore(10, 31), due())
    nord_e_sud = storico_11['strutture']
    for quando, i, quali, anche, somma, prova in (
            (ore(10, 32), 0, nord_e_sud, '', '18', 'nessuna ferma'),
            (ore(13, 1), 0, nord_e_sud, ', anche di Centro Nord', '18', 'Centro Nord ferma'),
            (ore(13, 1), 1, nord_e_sud[:1], '', '15', 'Centro Nord ferma, e si guarda solo lei')):
        vai_alle(p1, quando)
        scegli(p1, i)
        v, attesa = leggi_carta(p1, 'giorni'), attesa_giorni(quali, 'direzione')
        attesa['sotto'] += anche
        ok('giorno_per_giorno, %s: il totale di questa settimana è %s; il sottotitolo %s' % (
            prova, somma, 'finisce con «%s»' % anche if anche else 'è quello di sempre'),
           v == attesa and v['tabelle'][0][1][-1] == somma, (v, attesa))
    pulita(p1, visto, 'giorno_per_giorno')
    # sul telefono l'ora e il suo punto sono altri, senza le prime parole
    p1, visto, buste = pagina_alle(ore(10, 31), due(), viewport={'width': 390, 'height': 844}, is_mobile=True,
                                   has_touch=True)
    controlla_ritardi(p1, 'telefono: il punto verde', ora='10:30')
    vai_alle(p1, ore(13, 1))
    controlla_ritardi(p1, 'telefono: con Centro Nord ferma il punto è rosso anche qui', **dict(nord_ferma, ora='10:30'))
    pulita(p1, visto, 'non_manda, sul telefono')
    # la riga per chi ascolta resta scritta nella pagina: quando non e' piu' vera si svuota. fine_sud: Centro Sud alle
    # 11:30 ha finito, e Centro Nord e' ancora in ritardo
    p1, visto, buste = pagina_alle(ore(10, 31), due(fine_sud='11T11:30'))
    visti = []
    for quando, oggi in ((ore(11, 16), None), (ore(11, 31), None), (ore(11, 33), due('11T11:30', '11T12:00')),
                         (ore(12, 16), None)):
        if oggi:
            manda(buste, oggi)
        vai_alle(p1, quando)
        visti.append(testo_di(p1, '#detto'))
    ok('ascolto: la riga resta finché una di quelle che dice è in ritardo o ferma, poi si svuota', visti == [
        'Centro Nord e Centro Sud in ritardo: dati delle 10:30'] * 2 + ['', 'Centro Nord in ritardo: dati delle 11:30'],
       visti)
    scegli(p1, 0)
    visti = [testo_di(p1, '#detto')]
    manda(buste, due('11T12:00', '11T12:30'))
    vai_alle(p1, ore(12, 18))
    visti += [testo_di(p1, '#detto'), p1.evaluate(ritardi)['ora']]
    ok('ascolto: quello che ci ha scritto una scelta, invece, resta', visti[0] == visti[1]
       and visti[0].startswith(tutte + ' (Centro Nord in ritardo). ') and visti[2] == 'dati delle 12:00', visti)
    pulita(p1, visto, 'ascolto, la riga si svuota')
    p1, visto, buste = pagina_alle(ore(10, 31), due())
    visti = []
    for quando in (ore(11, 16), ore(11, 56)):
        vai_alle(p1, quando)
        visti.append([testo_di(p1, '#detto'), p1.evaluate(ritardi)['righe'][0][1]])
        manda(buste, due('11T11:00', '11T11:30'))
    ok('ascolto: se arrivano dati più nuovi, ma già in ritardo anche loro, la riga con l\'ora di prima si svuota',
       visti == [['Centro Nord in ritardo: dati delle 10:30', tardi], ['', ['in ritardo: dati delle 11:00', 'sabbia']]],
       visti)
    pulita(p1, visto, 'ascolto, dati più nuovi già in ritardo')
    # i primi numeri arrivano gia' in ritardo: non e' una cosa che cambia mentre si guarda
    p1, visto, buste = pagina_alle(ore(11, 20), due('11T10:00', '11T10:30'), script=(
        "localStorage.setItem('cruscotto-visto-direzione-oggi', '2026-12-11T10:30');"))
    p1.evaluate("document.querySelector('#detto').textContent = ''")
    manda(buste, due())
    vai_alle(p1, ore(11, 22))
    controlla_ritardi(p1, 'in_ritardo: anche i primi numeri che la pagina riceve', **nord_tardi)
    ok('ascolto: un ritardo che c\'è già quando arrivano i primi numeri non si annuncia', testo_di(p1, '#detto') == '',
       testo_di(p1, '#detto'))
    pulita(p1, visto, 'in_ritardo, i primi numeri')
    # Centro Sud con i dati non validi e Centro Nord in ritardo, poi ferma: nella stessa parentesi, prima i «senza»
    storta = due()
    storta['strutture'][1]['appuntamenti']['totale'] += 1
    p1, visto, buste = pagina_alle(ore(11, 20), storta)
    visti = [p1.evaluate(ritardi)[c] for c in ('sopra', 'somma')]
    vai_alle(p1, ore(13, 1))
    visti += [p1.evaluate(ritardi)[c] for c in ('sopra', 'somma')]
    ok('in_ritardo e non_manda con Centro Sud che ha i dati non validi: nella parentesi, prima chi è fuori dalla somma',
       visti == [tutte + ' (senza Centro Sud: dati non validi; Centro Nord in ritardo)', '14',
                 tutte + ' (senza Centro Nord: ferma, Centro Sud: dati non validi)', None], visti)
    pulita(p1, visto, 'in_ritardo e non_manda, dati non validi')
    q = con_storico(br, err, storico_11, oggi=due(fine_sud='11T20:30'), quando=ore(23))
    scheda(q, 0)
    controlla_ritardi(q, 'in_ritardo, giornata_finita: la pagina del programma non ne parla, nemmeno alle 23:00')
    fermi = []
    q.route('**/dati/oggi.json', lambda r: fermi.append(r))
    q.click('#aggiorna')
    scegli(q, 1)
    scegli(q, 0)
    controlla_ritardi(q, 'in_ritardo: la pagina del programma, mentre rilegge, tiene i suoi numeri')
    for r in fermi:
        r.continue_()
    q.context.close()

    # ------------------------------------------------------------------------------ giornata_finita, ferma_dalla_mattina
    def finita(ora):
        return dict(ora='dati delle ' + ora, punto='tenue',
                    righe=righe(['giornata finita · ultimi dati delle ' + ora, 'grigio']))

    for prova, oggi, casi in (
            ('giornata_finita', due('11T20:30', '12T07:30'),
             ((ore(20, 31), finita('20:30')), (ore(23), finita('20:30')))),
            ('giornata_finita senza l\'ultimo invio, ma non era ferma', due('11T20:00', '11T20:30'),
             ((ore(20, 29), dict(ora='dati delle 20:00')), (ore(20, 30), finita('20:00')), (ore(23), finita('20:00')))),
            ('giornata_finita, senza un prossimo invio', due('11T20:30', None), ((ore(23), finita('20:30')),)),
            ('giornata_finita per Centro Nord e non per Centro Sud: il punto resta verde',
             due('11T20:30', '11T21:00', fine_sud='11T22:30'), ((ore(20, 31), dict(finita('20:30'), punto='verde')),)),
            ('ferma_dalla_mattina: a fine giornata non torna grigia', due(),
             ((ore(13, 1), nord_ferma), (ore(20, 31), nord_ferma), (ore(23), nord_ferma))),
            ('ferma_dalla_mattina: chi ha mandato fino alle 18:00 invece sì, ma prima è in ritardo',
             due('11T18:00', '11T18:30'), (
                 (ore(20, 29), dict(nord_tardi, ora='dati delle 18:00', righe=righe(['in ritardo: dati delle 18:00',
                                                                                     'sabbia']))),
                 (ore(20, 31), finita('18:00'))))):
        p1, visto, buste = pagina_alle(casi[0][0] - timedelta(minutes=1), oggi)
        for quando, cambi in casi:
            vai_alle(p1, quando)
            controlla_ritardi(p1, '%s, alle %d:%02d' % (prova, quando.hour + 1, quando.minute), **cambi)
        pulita(p1, visto, prova)

    # ----------------------------------------------------------------------- nessun_dato_di_oggi, nessun_dato_in_ritardo
    fuori = tutte + ' (senza Centro Nord: nessun dato di oggi, Centro Sud: nessun dato di oggi)'
    niente = dict(ora='', punto='', somma=None, righe=[])
    atteso = 'nessun dato di oggi · primo invio atteso '
    in_ritardo = ['nessun dato di oggi · in ritardo: dati delle 20:30 del 10/12', 'sabbia']
    ieri = functools.partial(due, '10T20:30', fine='10T20:30', fine_sud='10T20:30')
    for prova, oggi, casi in (
            ('nessun_dato_di_oggi', ieri('11T07:30'), ((ore(7, 40), [atteso + 'alle 7:30', 'grigio']),
                                                       (ore(7, 45), [atteso + 'alle 7:30', 'grigio']))),
            ('nessun_dato_di_oggi, il prossimo invio è lunedì', ieri('14T07:30'),
             ((ore(7, 40), [atteso + 'lunedì 14/12 alle 7:30', 'grigio']),)),
            ('nessun_dato_di_oggi, senza un prossimo invio', ieri(None),
             ((ore(7, 40), ['nessun dato di oggi', 'grigio']),)),
            ('nessun_dato_di_oggi, mandato ieri: conta quando, anche se i numeri dicono di essere di oggi',
             dict(due(), creato='2026-12-10T20:30', prossimo='2026-12-11T07:30'),
             ((ore(7, 40), [atteso + 'alle 7:30', 'grigio']),)),
            ('nessun_dato_in_ritardo', ieri('11T07:30'), (
                (ore(7, 46), in_ritardo), (ore(7, 50), in_ritardo), (ore(9, 30), in_ritardo),
                (ore(9, 31), ['ferma dalle 20:30 del 10/12', 'rosso'])))):
        p1, visto, buste = pagina_alle(casi[0][0], oggi)
        for quando, pastiglia in casi:
            vai_alle(p1, quando)
            sopra = pastiglia[1] == 'rosso' and 'dalle 20:30 del 10/12'
            controlla_ritardi(p1, '%s, alle %d:%02d: i nomi con la pastiglia, e nessun numero' % (
                prova, quando.hour + 1, quando.minute), **dict(
                niente, sopra=fuori, righe=[[n, pastiglia, ''] for n in ('Centro Nord', 'Centro Sud')],
                note=[['Centro Nord e Centro Sud non mandano ' + sopra, 'rosso']] if sopra else []))
        scegli(p1, 1)
        controlla_ritardi(p1, prova + ', scelta Centro Nord: la pastiglia sotto il titolo', **dict(
            niente, sopra='Oggi · Centro Nord', sotto=pastiglia,
            note=[['Centro Nord non manda ' + sopra, 'rosso']] if sopra else []))
        pulita(p1, visto, prova)
    p1, visto, buste = pagina_alle(ore(23, 58), due('11T20:30', '12T07:30'))
    vai_alle(p1, ore(1, 1, sabato))
    v = p1.evaluate(ritardi)
    ok('nessun_dato_di_oggi: passata la mezzanotte, a pagina aperta, i numeri di ieri spariscono da soli',
       (v['somma'], v['righe'][:1], testo_di(p1, '#titolo'))
       == (None, [['Centro Nord', [atteso + 'alle 7:30', 'grigio'], '']], 'Sabato 12 dicembre 2026'), v)
    pulita(p1, visto, 'nessun_dato_di_oggi, la mezzanotte')

    # ----------------------------------------------------------------------------------------------- ultimo_invio_perso
    # il PC si spegne alla chiusura, e l'ultimo invio, che parte fino a mezz'ora dopo, non c'e'. Nessuno si e' fermato: dal
    # giorno dopo si aspetta il primo invio, che e' scritto nello storico di quel giorno
    def senza_numeri(p1, prova, nord, sud):
        """Adesso in Oggi ci sono solo i nomi, con queste pastiglie, e la nota di quelle ferme."""
        ferme = [n for n, q in (('Centro Nord', nord), ('Centro Sud', sud)) if q[1] == 'rosso']
        nota = [' e '.join(ferme) + (' non mandano' if len(ferme) > 1 else ' non manda') + nord[0][5:], 'rosso']
        controlla_ritardi(p1, prova, **dict(niente, sopra=fuori, note=[nota] if ferme else [], righe=[
            ['Centro Nord', nord, ''], ['Centro Sud', sud, '']]))

    def di_ieri_alle(ora):
        return (['nessun dato di oggi · in ritardo: dati delle %s dell\'11/12' % ora, 'sabbia'],
                ['ferma dalle %s dell\'11/12' % ora, 'rosso'])

    domenica, lunedi = date(2026, 12, 13), date(2026, 12, 14)
    alle_7_30, da_lunedi = ([atteso + x + 'alle 7:30', 'grigio'] for x in ('', 'lunedì 14/12 '))
    delle_20, ferma_20 = di_ieri_alle('20:00')
    senza_ultimo = due('11T20:00', '11T20:30', fine_sud='11T20:30')
    fino_a_lunedi = dict(storico_11, prossimo='2026-12-14T07:30')               # sabato e domenica non si manda
    for prova, oggi, storico, casi in (
            ('ultimo_invio_perso', senza_ultimo, storico_11, (
                (ore(24, 1), alle_7_30, alle_7_30), (ore(7, 45, sabato), alle_7_30, alle_7_30),
                (ore(7, 46, sabato), delle_20, delle_20), (ore(9, 30, sabato), delle_20, delle_20),
                (ore(9, 31, sabato), ferma_20, ferma_20))),
            ('ultimo_invio_perso, si manda di nuovo lunedì', senza_ultimo, fino_a_lunedi, (
                (ore(24, 1), da_lunedi, da_lunedi), (ore(11, 0, domenica), da_lunedi, da_lunedi),
                (ore(7, 45, lunedi), alle_7_30, alle_7_30), (ore(7, 46, lunedi), delle_20, delle_20),
                (ore(9, 31, lunedi), ferma_20, ferma_20))),
            # Centro Sud venerdi' non mandava: non doveva niente. Centro Nord fino a due ore dalla fine aveva finito
            ('ultimo_invio_perso: chi si era fermato la mattina resta fermo', due(), storico_11,
             ((ore(24, 1), di_ieri_alle('10:30')[1], alle_7_30),)),
            ('ultimo_invio_perso: chi ha mandato fino alle 18:00 aveva finito', due('11T18:00', '11T18:30'), storico_11,
             ((ore(24, 1), alle_7_30, alle_7_30),)),
            ('ultimo_invio_perso: chi ha mandato fino alle 17:30 no', due('11T17:30', '11T18:00'), storico_11,
             ((ore(24, 1), di_ieri_alle('17:30')[1], alle_7_30),)),
            ('ultimo_invio_perso, senza lo storico di quel giorno non si sa quando si manda di nuovo', senza_ultimo,
             dict(storico_11, creato='2026-12-10T07:30', prossimo='2026-12-11T07:30'),
             ((ore(24, 1), ferma_20, ferma_20),))):
        p1, visto, buste = pagina_alle(ore(23, 59), oggi, storico)
        detti = []
        for quando, nord, sud in casi:
            p1.evaluate("document.querySelector('#detto').textContent = ''")
            vai_alle(p1, quando)
            senza_numeri(p1, '%s, %s alle %d:%02d' % (prova, GIORNI[(quando + timedelta(hours=1)).weekday()],
                                                     (quando.hour + 1) % 24, quando.minute), nord, sud)
            detti.append(testo_di(p1, '#detto'))
        if len(casi) == 5:
            due_nomi = 'Centro Nord e Centro Sud '
            ok(prova + ': chi ascolta non sente niente finché non è in ritardo il primo invio', [d for d in detti if d] == [
                due_nomi + 'in ritardo: dati delle 20:00 dell\'11/12', due_nomi + 'non mandano dalle 20:00 dell\'11/12']
               and not detti[0] + detti[1], detti)
        pulita(p1, visto, prova)
    # alle 7:31 lo storico e' gia' quello nuovo e «oggi» ancora la copia di prima, che GitHub puo' dare per qualche minuto
    p1, visto, buste = pagina_alle(ore(23, 59), senza_ultimo)
    vai_alle(p1, ore(24, 1))
    p1.evaluate("document.querySelector('#detto').textContent = ''")
    storico_12 = dict(storico_11, creato='2026-12-12T07:30', prossimo='2026-12-14T07:30')
    manda(buste, senza_ultimo, storico_12)
    vai_alle(p1, ore(7, 31, sabato))
    senza_numeri(p1, 'ultimo_invio_perso: se la mattina dopo lo storico nuovo arriva prima di «oggi», nessuno è fermo',
                 alle_7_30, alle_7_30)
    detto = testo_di(p1, '#detto')
    manda(buste, due('12T07:30', '12T08:00', '12T20:30', '12T20:30'), storico_12)
    vai_alle(p1, ore(7, 41, sabato))
    controlla_ritardi(p1, 'ultimo_invio_perso: poi arriva anche «oggi», e tutto è come sempre', ora='dati delle 7:30')
    ok('ultimo_invio_perso: intanto chi ascolta non sente niente', [detto, testo_di(p1, '#detto')] == ['', ''], detto)
    pulita(p1, visto, 'ultimo_invio_perso, lo storico nuovo')
    # la pagina ha dormito da venerdi' mattina: quando si sveglia una e' gia' ferma e l'altra solo in ritardo
    p1, visto, buste = pagina_alle(ore(10, 31), due())
    vai_alle(p1, ore(8, 0, sabato))
    sud, nord = di_ieri_alle('10:30')
    senza_numeri(p1, 'ultimo_invio_perso: insieme una ferma e una in ritardo', nord, sud)
    detto = testo_di(p1, '#detto')
    ok('ascolto: se nello stesso momento una è ferma e una in ritardo, di ognuna si sente la sua', detto
       == 'Centro Nord non manda dalle 10:30 dell\'11/12. Centro Sud in ritardo: dati delle 10:30 dell\'11/12', detto)
    pulita(p1, visto, 'ultimo_invio_perso, una ferma e una in ritardo')

    # -------------------------------------------------------------------------------- copia_vecchia, senza_localstorage
    in_attesa = [['in attesa di dati più nuovi di quelli delle 10:30', 'sabbia']]
    ricordate = "() => Object.entries(localStorage).filter(([k]) => k.startsWith('cruscotto-visto')).sort()"
    # il browser puo' negare localStorage (navigazione privata, dati dei siti bloccati), o solo di scriverci
    for prova, script in (
            ('copia_vecchia', ''),
            ('senza_localstorage',
             "Object.defineProperty(window, 'localStorage', {get: () => { throw new DOMException('negato'); }});"),
            ('senza_localstorage, solo da leggere',
             "Storage.prototype.setItem = () => { throw new DOMException('pieno'); };")):
        p1, visto, buste = pagina_alle(ore(10, 31), due(), script=script)
        controlla_ritardi(p1, prova + ': la pagina mostra i dati')
        manda(buste, due('11T10:00', '11T10:30', fatti=5))
        vai_alle(p1, ore(11, 1))
        controlla_ritardi(p1, prova + ': se arriva una copia delle 10:00 restano i numeri delle 10:30, con la nota',
                          note=in_attesa)
        visti = [letture(visto)[0]]
        vai_alle(p1, ore(11, 3))
        visti.append(letture(visto)[0])
        ok(prova + ': dopo una copia vecchia si riprova dopo 2 minuti', visti == [2, 3], visti)
        if not script:
            visti = p1.evaluate(ricordate)
            ok('copia_vecchia: il browser ricorda l\'ora dei dati più nuovi, di «oggi» e dello storico',
               visti == [['cruscotto-visto-direzione-oggi', '2026-12-11T10:30'],
                         ['cruscotto-visto-direzione-storico', '2026-12-11T06:00']], visti)
            dove = p1.context
        pulita(p1, visto, prova)
    vecchio = inventato('direzione', NORD_STORICO, SUD_STORICO, creato='2026-12-10T06:00', prossimo='2026-12-11T06:00')
    p1, visto, buste = pagina_alle(ore(11, 4), due('11T10:00', '11T10:30'), vecchio, dove=dove)
    controlla_ritardi(p1, 'copia_vecchia: una pagina nuova, nello stesso browser, con la copia delle 10:00 non mostra '
                          'nessun numero, solo la nota', note=in_attesa, **niente)
    scheda(p1, 3)
    controlla_ritardi(p1, 'copia_vecchia: lo stesso lo storico, nella vista di un periodo', **dict(
        niente, sopra='Mese · Tutte le strutture', note=[['in attesa di dati più nuovi di quelli delle 6:00', 'sabbia']]))
    manda(buste, due('11T11:00', '11T11:30'))
    vai_alle(p1, ore(11, 6))
    visti = [p1.evaluate(ritardi)['note'], p1.locator('#striscia').count()]
    scheda(p1, 0)
    controlla_ritardi(p1, 'copia_vecchia: quando arrivano i dati nuovi i numeri tornano', ora='dati delle 11:00')
    ok('copia_vecchia: anche nella vista del periodo', visti == [[], 1], visti)
    pulita(p1, visto, 'copia_vecchia, una pagina nuova')
    # nello stesso browser il Reparto ha i suoi ricordi: quello che ha visto la Direzione non rende vecchi i suoi dati
    p1 = dove.new_page()
    ferma_a(p1, ore(11, 5))
    visto = pages(p1, chiuse({'oggi': due(), 'reparto': inventato(
        'reparto', NORD_STORICO, SUD_STORICO, creato='2026-12-11T06:00')}, 'reparto'), frammento('reparto'))
    aperta(p1)
    scheda(p1, 0)
    controlla_ritardi(p1, 'copia_vecchia: i dati delle 10:30 del Reparto si vedono anche dove la Direzione ha visto '
                          'quelli delle 11:00')
    pulita(p1, visto, 'copia_vecchia, il Reparto nello stesso browser')
    # in un'altra scheda del browser si sono gia' visti i dati delle 11:30: quelli delle 11:00 sono vecchi anche qui
    p1, visto, buste = pagina_alle(ore(10, 31), due())
    p1.evaluate("localStorage.setItem('cruscotto-visto-direzione-oggi', '2026-12-11T11:30')")
    altra, delle_11 = [['in attesa di dati più nuovi di quelli delle 11:30', 'sabbia']], due('11T11:00', '11T11:30')
    manda(buste, delle_11)
    vai_alle(p1, ore(11, 40))
    controlla_ritardi(p1, 'copia_vecchia: più nuova di quella che si vede ma non di quella vista in un\'altra scheda: '
                          'restano i numeri di prima, con la nota', **dict(nord_tardi, note=altra))
    buste.clear()
    vai_alle(p1, ore(11, 42))
    visti = [r[0] for r in p1.evaluate(ritardi)['note']]
    manda(buste, delle_11)
    vai_alle(p1, ore(11, 44))
    controlla_ritardi(p1, 'copia_vecchia: la nota prende anche il posto di un avviso', note=altra, **niente)
    ok('copia_vecchia: prima c\'era l\'avviso che non c\'è nessun dato', visti == ['nessun dato ancora'], visti)
    pulita(p1, visto, 'copia_vecchia, un\'altra scheda')
    p1, visto, buste = pagina_alle(ore(10, 31), due(), vista=3)
    p1.evaluate("localStorage.setItem('cruscotto-visto-direzione-storico', '2026-12-11T09:00')")
    prima = testo_di(p1, '#striscia')
    manda(buste, due(), dict(storico_11, creato='2026-12-11T08:00'))
    p1.click('#aggiorna')
    finito(p1)
    visti = [testo_di(p1, '#striscia'), p1.evaluate(ritardi)['note']]
    ok('copia_vecchia: lo stesso lo storico: nella vista di un periodo restano i numeri di prima, con la nota',
       prima and visti == [prima, [['in attesa di dati più nuovi di quelli delle 9:00', 'sabbia']]], (prima, visti))
    pulita(p1, visto, 'copia_vecchia, un\'altra scheda, lo storico')
    # quello che si ricorda non ferma la pagina: un testo rovinato, o un'ora che deve ancora venire
    for ricordo in ('domani', '2099-01-01T00:00'):
        p1, visto, buste = pagina_alle(ore(10, 31), due(), script=(
            "localStorage.setItem('cruscotto-visto-direzione-oggi', '%s');" % ricordo))
        controlla_ritardi(p1, 'copia_vecchia: se nel browser c\'è scritto «%s» i dati si vedono lo stesso' % ricordo)
        pulita(p1, visto, 'copia_vecchia, ' + ricordo)

    # ----------------------------------------------------------------------------------------------------------- futuro
    futuro = "l'ora di questi dati è nel futuro: l'orologio di questo dispositivo, o del PC che li manda, è sbagliato"
    p1, visto, buste = pagina_alle(ore(10, 31), due('11T12:00', '11T12:30'))
    controlla_ritardi(p1, 'futuro: alle 10:31 i dati delle 12:00 si vedono, e una nota dice che un orologio è sbagliato',
                      ora='dati delle 12:00', note=[[futuro, 'sabbia']])
    visti = p1.evaluate(ricordate)
    manda(buste, due(fatti=5))
    p1.click('#aggiorna')
    finito(p1)
    v = p1.evaluate(ritardi)
    ok('futuro: quell\'ora non si ricorda, e i dati giusti, anche se sembrano più vecchi, prendono il posto di quelli',
       visti == [['cruscotto-visto-direzione-storico', '2026-12-11T06:00']]
       and (v['ora'], v['note'], v['somma']) == ('dati delle 10:30', [], '29'), (visti, v))
    pulita(p1, visto, 'futuro')
    for minuto, detto, note in ((41, 'fino a 10 minuti è solo un orologio un po\' avanti', []),
                                (42, 'da 11 minuti la nota c\'è', [[futuro, 'sabbia']])):
        p1, visto, buste = pagina_alle(ore(10, 31), due('11T10:%d' % minuto, '11T11:00'))
        controlla_ritardi(p1, 'futuro: ' + detto, ora='dati delle 10:%d' % minuto, note=note)
        pulita(p1, visto, 'futuro, ' + detto)
    # un orologio indietro di un'ora: qui sono le 8:00 e il PC, che manda ogni mezz'ora, manda i dati delle 9:00. Se si
    # aspettasse il prossimo invio con quest'orologio la nota sparirebbe, e dei numeri vecchi sembrerebbero buoni
    invii, senza = ['11T09:00', '11T09:30', '11T10:00', '11T10:30', '11T11:00'], []
    p1, visto, buste = pagina_alle(ore(8), due(*invii[:2]))
    for i in range(4):
        manda(buste, due(*invii[i:i + 2]))
        da = ore(8) + timedelta(minutes=30 * i)
        senza += [(q.hour + 1, q.minute) for q in a_passi(p1, da, da + timedelta(minutes=30))
                  if p1.evaluate(ritardi)['note'] != [[futuro, 'sabbia']]]
    ok('futuro: con l\'orologio indietro di un\'ora la nota c\'è sempre, perché «oggi» si rilegge ogni 2 minuti',
       not senza and letture(visto) == [61, 1], (senza, letture(visto)))
    pulita(p1, visto, 'futuro, un orologio indietro')
    # un orologio avanti di tre ore, che si corregge a pagina aperta: subito, o dopo il primo giro
    for giri in (0, 1):
        p1, visto, buste = pagina_alle(ore(13, 31), due())
        p1.clock.run_for(giri * 30000)
        visti = [p1.evaluate(ritardi)['righe'][0][1], letture(visto)]
        p1.clock.set_system_time(ore(10, 31))
        p1.clock.run_for(30000)
        finito(p1)
        visti.append(letture(visto))
        controlla_ritardi(p1, 'orologio_corretto: Centro Nord non è ferma (giri %d)' % giri)
        manda(buste, due('11T11:00', '11T11:30'))
        vai_alle(p1, ore(11, 1))
        controlla_ritardi(p1, 'orologio_corretto: e alle 11:01 arrivano i dati nuovi (giri %d)' % giri,
                          ora='dati delle 11:00')
        ok('orologio_corretto: tornato indietro di tre ore, la pagina rilegge subito tutti e due i file (giri %d)'
           % giri, visti == [ferma, [1, 1], [2, 2]], visti)
        pulita(p1, visto, 'orologio_corretto (giri %d)' % giri)
    # quando torna l'ora solare le 3:00 diventano le 2:00 (qui l'1:00 UTC), ma l'orologio del dispositivo e' giusto
    di_ottobre = [json.loads(json.dumps(x).replace('2026-12-11', '2026-10-24').replace('2026-12-12', '2026-10-26'))
                  for x in (due('11T20:30', '12T07:30'), storico_11)]
    p1, visto, buste = pagina_alle(alle(date(2026, 10, 25), 0, 59), *di_ottobre)
    vai_alle(p1, alle(date(2026, 10, 25), 1, 1))
    ok('orologio_corretto: la notte in cui torna l\'ora solare non si rilegge niente', letture(visto) == [1, 1],
       letture(visto))
    pulita(p1, visto, 'orologio_corretto, l\'ora solare')

    # ---------------------------------------------------------------------------- storico_non_di_oggi, settimana_ferma
    di_ieri = dict(vecchio, prossimo='2026-12-11T07:30')
    for prova, storico, quando, ora, punto, note in (
            ('lo storico di oggi', storico_11, ore(10, 31), 'dati fino a ieri', 'verde', []),
            ('storico_non_di_oggi', di_ieri, ore(7, 40), 'dati fino al 9/12', 'sabbia', []),
            ('settimana_ferma, sabato alle 9:30', storico_11, ore(9, 30, sabato), 'dati fino al 10/12', 'sabbia', []),
            ('settimana_ferma, sabato alle 9:31', storico_11, ore(9, 31, sabato), 'dati fino al 10/12', 'sabbia',
             [['settimana e mese fermi a 10/12', 'sabbia']])):
        p1, visto, buste = pagina_alle(quando, due(), storico)
        in_oggi = p1.evaluate(ritardi)['note']
        ok(prova + ': in Oggi non se ne parla', not any('settimana' in n[0] for n in in_oggi), in_oggi)
        for i, k in enumerate(PERIODI):
            scheda(p1, i + 1)
            controlla_periodo(p1, storico, k, prova)
            v = p1.evaluate(ritardi)
            altre = [n for n in v['note'] if 'da segnare' not in n[0]]          # in Mese scorso ci sono anche quelle
            ok('%s, %s: in alto «%s», con il punto %s; sopra la striscia %s' % (
                prova, NOMI_VISTE[k], ora, punto, '«%s»' % note[0][0] if note else 'niente'),
               (v['ora'], v['punto'], altre, v['posti']) == (ora, punto, note, True), v)
        pulita(p1, visto, prova)

    p1, visto, buste = pagina_alle(ore(23, 58), due('11T20:30', '12T07:30'), vista=3)
    visti = [[v[c] for c in ('ora', 'punto')] for v in (p1.evaluate(ritardi), vai_alle(p1, ore(24, 1))
                                                       or p1.evaluate(ritardi))]
    ok('storico_non_di_oggi: Mese lasciato aperto passa da solo, a mezzanotte, da «dati fino a ieri» a «dati fino al '
       '10/12»', visti == [['dati fino a ieri', 'verde'], ['dati fino al 10/12', 'sabbia']], visti)
    pulita(p1, visto, 'storico_non_di_oggi, la mezzanotte')
    q, visti = con_storico(br, err, vecchio, oggi=due(), quando=ore(10, 31)), []
    for i in range(1, 5):
        scheda(q, i)
        v = q.evaluate(ritardi)
        visti.append([v['ora'], v['punto']])
    ok('storico_non_di_oggi: nella pagina del programma il punto dei periodi resta verde',
       visti == [['dati fino al 9/12', 'verde']] * 4, visti)
    q.context.close()

    # --------------------------------------------------------------------------------------------------- in_primo_piano
    # la pagina torna a vedersi, o si nasconde: da' se ha cominciato a leggere
    si_vede = """si => { Object.defineProperty(document, 'hidden', {configurable: true, get: () => !si});
        document.dispatchEvent(new Event('visibilitychange')); return document.querySelector('#aggiorna').disabled; }"""
    p1, visto, buste = pagina_alle(ore(10, 31), due())
    visti = [p1.evaluate(si_vede, True)]
    p1.clock.set_system_time(ore(11, 1))                # l'ora cambia e il giro non scatta: il telefono era spento
    visti += [p1.evaluate(si_vede, False), p1.evaluate(si_vede, True)]
    finito(p1)
    ok('in_primo_piano: tornando a vedersi la pagina legge subito, ma solo se è ora; nascondendosi no',
       visti == [False, False, True] and letture(visto) == [2, 1], (visti, letture(visto)))
    pulita(p1, visto, 'in_primo_piano')
    p1, visto, buste = pagina_alle(ore(14), due())
    visti = []
    for minuto in (1, 2):
        p1.clock.set_system_time(ore(14, minuto))
        visti += [p1.evaluate(si_vede, False), p1.evaluate(si_vede, True)]
    finito(p1)
    ok('in_primo_piano: chi torna a vederla non aspetta i 10 minuti di quando è tutto fermo da ore, ne bastano 2',
       visti == [False, False, False, True] and letture(visto) == [2, 1], (visti, letture(visto)))
    pulita(p1, visto, 'in_primo_piano, fermo da ore')
    # una pagina che si e' fermata (il collegamento sostituito) resta ferma, anche se una lettura non era riuscita
    p1, visto, buste = pagina_alle(ore(10, 31), due())
    buste['direzione-storico.json'] = None
    p1.click('#aggiorna')
    finito(p1)
    buste.update(chiuse({'oggi': due(), 'direzione': storico_11}, 'direzione', 2), **{'direzione-storico.json': None})
    p1.clock.fast_forward(31 * 60000)
    letto, n = messaggio(p1), len(visto.raw)
    p1.clock.set_system_time(ore(15))
    p1.evaluate("document.dispatchEvent(new Event('visibilitychange')), dispatchEvent(new Event('online'))")
    p1.wait_for_timeout(300)
    ok('in_primo_piano: una pagina sostituita resta ferma', letto == SOSTITUITO and len(visto.raw) == n,
       (letto[:200], visto.raw))
    pulita(p1, visto, 'in_primo_piano, sostituita')

    # --------------------------------------------------------------------------------------------------- lettura_appesa
    # la pagina ha dormito, e la lettura con cui si sveglia non finisce: intanto non puo' dire per buoni i dati di prima
    def appesa(p1, quando=None, quali='*'):
        """Da qui in avanti le letture restano appese, tutte o quelle di un file; con quando il telefono si riaccende a
        quell'ora. Da' come lasciarle andare, o farle fallire con 'abort', che poi aspetta la fine."""
        fermi = []

        def tieni(r):
            fermi.append(r)

        def lascia(come='fallback'):
            p1.unroute(RAW + quali, tieni)
            for r in fermi:
                getattr(r, come)()
            finito(p1)
        # prima finisce quello che la pagina aveva ancora da fare: i caratteri, che rifanno la vista, e il secondo di prima
        p1.evaluate('() => document.fonts.ready.then(() => null)')
        p1.clock.run_for(1000)
        p1.route(RAW + quali, tieni)
        if quando:
            p1.clock.set_system_time(quando)
            p1.evaluate(si_vede, True)
        return lascia

    def nel_frattempo():
        return [testo_di(p1, s) for s in ('#titolo', '#detto')]

    carico, zitta = dict(niente, note=[['carico i dati…', None]]), "document.querySelector('#detto').textContent = ''"
    p1, visto, buste = pagina_alle(ore(10, 31), due())
    p1.evaluate(zitta)
    lascia = appesa(p1, ore(15))
    p1.clock.run_for(900)
    controlla_ritardi(p1, 'lettura_appesa: accesa di nuovo alle 15:00, per un secondo la vista non cambia: di solito la '
                          'lettura è già finita, e niente lampeggia')
    p1.clock.run_for(100)
    controlla_ritardi(p1, 'lettura_appesa: poi, al posto dei numeri delle 10:30, «carico i dati…»; e non dice che '
                          'Centro Nord è ferma, perché ancora non si sa', **carico)
    visti = nel_frattempo()
    scegli(p1, 1)
    controlla_ritardi(p1, 'lettura_appesa: lo stesso scegliendo una struttura', **dict(carico, sopra='Oggi · Centro Nord'))
    scegli(p1, 0)
    p1.evaluate(zitta)
    manda(buste, due('11T15:00', '11T15:30'))
    lascia()
    controlla_ritardi(p1, 'lettura_appesa: quando i dati arrivano, tutto come sempre', ora='dati delle 15:00')
    ok('lettura_appesa: intanto il titolo è solo «Oggi», e chi ascolta non sente di nessun ritardo',
       visti == ['Oggi', ''] and nel_frattempo() == ['Venerdì 11 dicembre 2026', ''], (visti, nel_frattempo()))
    pulita(p1, visto, 'lettura_appesa')
    # il giorno dopo, su un PC che si riaccende con la pagina davanti: il browser non lo dice, se ne accorge il giro
    p1, visto, buste = pagina_alle(ore(10, 31), due())
    p1.evaluate(zitta)
    lascia = appesa(p1)
    p1.clock.fast_forward('23:29:00')
    p1.clock.run_for(1000)
    controlla_ritardi(p1, 'lettura_appesa: sabato alle 10:00 i numeri di venerdì non sono più quelli di oggi', **carico)
    visti = nel_frattempo()
    p1.clock.run_for(29000)         # 30 secondi: la pagina lascia la lettura
    finito(p1)
    vecchi, ferma_10 = ['dati delle 10:30 dell\'11/12', 'rosso'], di_ieri_alle('10:30')[1]
    controlla_ritardi(p1, 'lettura_appesa: se poi la lettura non riesce, si dice solo di quando sono i dati', **dict(
        niente, sopra=fuori, righe=[['Centro Nord', vecchi, ''], ['Centro Sud', vecchi, '']], note=[[RETE, 'rosso']]))
    visti += nel_frattempo()
    lascia()
    p1.click('#aggiorna')
    finito(p1)
    senza_numeri(p1, 'lettura_appesa: quando una lettura riesce, e i dati sono ancora quelli, sono ferme', ferma_10,
                 ferma_10)
    ok('lettura_appesa: chi ascolta lo sente solo allora', visti == ['Oggi', '', 'Sabato 12 dicembre 2026', '']
       and nel_frattempo() == ['Sabato 12 dicembre 2026',
                               'Centro Nord e Centro Sud non mandano dalle 10:30 dell\'11/12'],
       (visti, nel_frattempo()))
    pulita(p1, visto, 'lettura_appesa, il giorno dopo')
    # «oggi» e' quello di venerdi' senza l'ultimo invio, e lo storico, che dice quando si manda di nuovo ed e' piu' grande,
    # non c'e' ancora: la pagina si apre domenica, o si sveglia sabato dopo aver dormito da giovedi'
    lo_storico, non_si_sa = 'direzione-storico.json', ['nessun dato di oggi', 'grigio']
    p1, visto, buste = pagina_alle(ore(11, 0, domenica), senza_ultimo, fino_a_lunedi)
    lascia = appesa(p1, quali=lo_storico)
    p1.reload()
    aspetta(p1, '#vista[aria-busy]')
    scheda(p1, 0)
    aspetta(p1, '#vista[aria-busy="false"]')
    senza_numeri(p1, 'lettura_appesa: aperta domenica, prima che arrivi lo storico nessuno è fermo', non_si_sa, non_si_sa)
    lascia()
    senza_numeri(p1, 'lettura_appesa: lo storico dice quando si manda di nuovo', da_lunedi, da_lunedi)
    pulita(p1, visto, 'lettura_appesa, solo lo storico, aperta domenica')
    p1, visto, buste = pagina_alle(ore(10, 31, venerdi - UN_GIORNO), due('10T10:30', '10T11:00', '10T20:30', '10T20:30'),
                                   dict(storico_11, creato='2026-12-10T07:30', prossimo='2026-12-11T07:30'))
    p1.evaluate(zitta)
    manda(buste, senza_ultimo)
    lascia = appesa(p1, ore(7, 0, sabato), lo_storico)
    aspetta(p1, '#vista[aria-busy="false"]')
    senza_numeri(p1, 'lettura_appesa: lo stesso se la pagina ha lo storico di giovedì', non_si_sa, non_si_sa)
    p1.clock.run_for(30000)
    finito(p1)
    senza_numeri(p1, 'lettura_appesa: e se la lettura dello storico non riesce', non_si_sa, non_si_sa)
    lascia()
    vai_alle(p1, ore(7, 11, sabato))
    senza_numeri(p1, 'lettura_appesa: poi lo storico arriva', alle_7_30, alle_7_30)
    ok('lettura_appesa: intanto chi ascolta non sente niente', testo_di(p1, '#detto') == '', testo_di(p1, '#detto'))
    pulita(p1, visto, 'lettura_appesa, solo lo storico')
    # il PC si riaccende e la pagina si tocca prima del giro: nessuna lettura e' ancora cominciata
    p1, visto, buste = pagina_alle(ore(10, 31), due())
    p1.clock.set_system_time(ore(15))
    scegli(p1, 1)
    controlla_ritardi(p1, 'lettura_appesa: «carico i dati…» anche prima che la lettura cominci', **dict(
        carico, sopra='Oggi · Centro Nord'))
    pulita(p1, visto, 'lettura_appesa, prima del giro')
    p1, visto, buste = pagina_alle(ore(10, 31), due())
    lascia = appesa(p1)
    p1.clock.set_system_time(ore(15))
    p1.click('#aggiorna')
    p1.clock.run_for(1000)
    controlla_ritardi(p1, 'lettura_appesa: lo stesso con «Aggiorna», se la rete è lenta', **carico)
    lascia()
    pulita(p1, visto, 'lettura_appesa, con «Aggiorna»')
    p1, visto, buste = pagina_alle(ore(10, 31), due())
    lascia = appesa(p1)
    p1.click('#aggiorna')
    p1.clock.run_for(2000)
    p1.clock.set_system_time(ore(15))
    p1.evaluate(si_vede, True)
    p1.clock.run_for(1000)
    controlla_ritardi(p1, 'lettura_appesa: lo stesso se la lettura era già in viaggio quando la pagina si è addormentata',
                      **carico)
    lascia()
    pulita(p1, visto, 'lettura_appesa, già in viaggio')
    # settimana e mese: i numeri restano, con la loro data; che siano fermi si dice solo dopo la lettura
    p1, visto, buste = pagina_alle(ore(10, 31), due(), vista=1)
    lascia = appesa(p1, ore(10, 0, lunedi))
    p1.clock.run_for(1000)
    for i in (1, 3):
        if i == 3:
            scheda(p1, i)
        v = p1.evaluate(ritardi)
        ok('lettura_appesa, %s, lunedì alle 10:00: «dati fino al 10/12» in sabbia, e nessuna nota' % NOMI_VISTE[VISTE[i]],
           (v['ora'], v['punto'], v['note']) == ('dati fino al 10/12', 'sabbia', []) and v['somma'], v)
    p1.clock.run_for(29000)
    finito(p1)
    visti = p1.evaluate(ritardi)['note']
    ok('lettura_appesa, Mese: la nota c\'è quando la lettura non riesce',
       visti == [[RETE, 'rosso'], ['settimana e mese fermi a 10/12', 'sabbia']], visti)
    lascia()
    pulita(p1, visto, 'lettura_appesa, i periodi')
    # a pagina sveglia, o se i dati non sono ancora in ritardo, i numeri restano anche mentre si legge. Alle 11:17 la
    # lettura delle 11:16 puo' essere ancora in viaggio: la pagina non ha dormito
    p1, visto, buste = pagina_alle(ore(11, 14), due())
    lascia = appesa(p1, ore(11, 17))
    p1.clock.run_for(1000)
    controlla_ritardi(p1, 'lettura_appesa: a pagina sveglia il ritardo si dice anche mentre si legge, con i suoi numeri',
                      **nord_tardi)
    lascia()
    pulita(p1, visto, 'lettura_appesa, a pagina sveglia')
    p1, visto, buste = pagina_alle(ore(10, 31), due())
    lascia = appesa(p1, ore(11, 10))
    p1.clock.run_for(1000)
    controlla_ritardi(p1, 'lettura_appesa: accesa di nuovo alle 11:10, i dati delle 10:30 vanno ancora bene')
    lascia()
    lascia = appesa(p1, ore(12))
    p1.clock.run_for(1000)
    controlla_ritardi(p1, 'lettura_appesa: e alle 12:00 non più, anche se due ore non sono passate', **carico)
    lascia()
    pulita(p1, visto, 'lettura_appesa, dopo poco')
    # chi leggeva a meta' pagina ci resta: «carico i dati…» non la accorcia. Con 'none' il browser non tiene il posto da
    # solo, come Safari
    for ancora in ('', 'none'):
        p1, visto, buste = pagina_alle(ore(10, 31), due(), viewport={'width': 390, 'height': 700}, is_mobile=True,
                                       has_touch=True)
        p1.evaluate("""ancora => { document.documentElement.style.overflowAnchor = ancora;
            document.querySelector('#prossimi').scrollIntoView(); }""", ancora)
        lascia = appesa(p1, ore(15))
        visti = [p1.evaluate('scrollY')]
        p1.clock.run_for(1000)
        visti += [p1.evaluate(ritardi)['note'], p1.evaluate('scrollY')]
        manda(buste, due('11T15:00', '11T15:30'))
        lascia()
        visti += [p1.evaluate(ritardi)['ora'], p1.evaluate('scrollY'), p1.evaluate(
            "document.querySelector('#vista').style.minHeight")]
        ok('lettura_appesa: chi leggeva a metà pagina ci resta, mentre si legge e dopo (overflow-anchor «%s»)' % ancora,
           visti[0] > 300 and visti[1:] == [carico['note'], visti[0], '15:00', visti[0], ''], visti)
        pulita(p1, visto, 'lettura_appesa, a metà pagina (overflow-anchor «%s»)' % ancora)

    # -------------------------------------------------------------------------------------- senza_rete, torna_la_rete
    # la pagina non riesce piu' a leggere: se Centro Nord si e' fermata non lo sa, sa solo di quando sono i suoi numeri
    vecchi, senza_rete = ['dati delle 10:30', 'rosso'], [[RETE, 'rosso']]
    nord_vecchi = dict(nord_ferma, sopra=tutte + ' (senza Centro Nord: dati vecchi)', righe=righe(vecchi, None, '18'),
                       note=senza_rete)
    # il browser dice che la rete e' tornata: da' se la pagina ha cominciato a leggere
    torna = "() => { dispatchEvent(new Event('online')); return document.querySelector('#aggiorna').disabled; }"
    p1, visto, buste = pagina_alle(ore(10, 31), due())
    p1.evaluate(zitta)
    buste['direzione-oggi.json'], detti = None, []
    for quando in a_passi(p1, ore(10, 31), ore(12, 59)):
        detti.append(testo_di(p1, '#detto'))
        p1.evaluate(zitta)
    controlla_ritardi(p1, 'senza_rete: fino alle 13:00 Centro Nord è in ritardo, come con la rete',
                      **dict(nord_tardi, note=senza_rete))
    vai_alle(p1, ore(13, 1))
    controlla_ritardi(p1, 'senza_rete: dalle 13:01 la pastiglia rossa dice di quando sono i dati, e non che è ferma',
                      **nord_vecchi)
    detti.append(testo_di(p1, '#detto'))
    ok('senza_rete: chi ascolta sente il ritardo, e non che Centro Nord non manda',
       [d for d in detti if d] == ['Centro Nord in ritardo: dati delle 10:30'], detti)
    scegli(p1, 1)
    controlla_ritardi(p1, 'senza_rete, scelta Centro Nord: lo stesso sotto il titolo', sopra='Oggi · Centro Nord',
                      punto='male', somma='14', sotto=vecchi, note=senza_rete, righe=[['Centro Nord', None, '14']])
    scegli(p1, 0)
    visti = []
    for minuto in (11, 21):                             # la prima lettura che riesce; poi manca ancora, e torna
        manda(buste, due())
        p1.evaluate(zitta)
        p1.evaluate(torna)
        finito(p1)
        controlla_ritardi(p1, 'torna_la_rete: i dati sono ancora quelli delle 10:30, e adesso Centro Nord è ferma',
                          **nord_ferma)
        visti.append(testo_di(p1, '#detto'))
        buste['direzione-oggi.json'] = None
        vai_alle(p1, ore(13, minuto))
        visti += [testo_di(p1, '#detto'), p1.evaluate(ritardi)['righe'][0][1]]
    ok('torna_la_rete: chi ascolta lo sente allora, una volta sola; se la rete manca di nuovo la riga si svuota',
       visti == ['Centro Nord non manda dalle 10:30', '', vecchi, '', '', vecchi], visti)
    pulita(p1, visto, 'senza_rete, a pagina sveglia')
    # il telefono ripreso in mano alle 15:00: la prima lettura non riesce, e un momento dopo la rete torna
    p1, visto, buste = pagina_alle(ore(10, 31), due())
    p1.evaluate(zitta)
    buste['direzione-oggi.json'] = None
    p1.clock.set_system_time(ore(15))
    visti = [p1.evaluate(si_vede, True)]
    finito(p1)
    controlla_ritardi(p1, 'senza_rete: al risveglio nessuno è fermo finché non si riesce a leggere', **nord_vecchi)
    manda(buste, due('11T15:00', '11T15:30'))
    visti.append(p1.evaluate(torna))
    finito(p1)
    controlla_ritardi(p1, 'torna_la_rete: i dati nuovi arrivano subito', ora='dati delle 15:00')
    visti.append(testo_di(p1, '#detto'))
    ok('torna_la_rete: al risveglio chi ascolta non sente di nessuno che non manda', visti == [True, True, ''], visti)
    pulita(p1, visto, 'senza_rete, al risveglio')
    # in un'altra scheda si sono gia' visti i dati delle 13:30, e GitHub da' ancora quelli delle 13:00: stanno mandando
    p1, visto, buste = pagina_alle(ore(10, 31), due())
    p1.evaluate(zitta)
    p1.evaluate("localStorage.setItem('cruscotto-visto-direzione-oggi', '2026-12-11T13:30')")
    manda(buste, due('11T13:00', '11T13:30'))
    vai_alle(p1, ore(13, 33))
    controlla_ritardi(p1, 'senza_rete: nessuno è fermo nemmeno se in un\'altra scheda si sono già visti dati più nuovi',
                      **dict(nord_vecchi, note=[['in attesa di dati più nuovi di quelli delle 13:30', 'sabbia']]))
    visti = testo_di(p1, '#detto')
    manda(buste, due('11T13:30', '11T14:00'))
    vai_alle(p1, ore(13, 35))
    controlla_ritardi(p1, 'senza_rete: allora si riprova dopo 2 minuti, e non 10', ora='dati delle 13:30')
    ok('senza_rete: e chi ascolta non sente di nessuno che non manda', visti == '', visti)
    pulita(p1, visto, 'senza_rete, un\'altra scheda')
    p1, visto, buste = pagina_alle(ore(10, 31), due())
    vai_alle(p1, ore(13, 1))
    buste['direzione-storico.json'] = None
    p1.click('#aggiorna')
    finito(p1)
    controlla_ritardi(p1, 'senza_rete: se non si legge solo lo storico Centro Nord è ferma lo stesso', **nord_ferma)
    pulita(p1, visto, 'senza_rete, solo lo storico')
    # la rete torna mentre si sta ancora leggendo, e quella lettura non riesce
    p1, visto, buste = pagina_alle(ore(10, 31), due())
    with p1.expect_request(RAW + 'direzione-oggi.json'):        # se no potrebbe partire dopo, e riuscire
        lascia = appesa(p1, ore(15))
    manda(buste, due('11T15:00', '11T15:30'))
    p1.evaluate(torna)
    lascia('abort')
    controlla_ritardi(p1, 'torna_la_rete: se torna mentre si legge si rilegge appena quella lettura è finita',
                      ora='dati delle 15:00')
    visti, buste['direzione-oggi.json'] = [letture(visto)], None
    p1.click('#aggiorna')
    p1.wait_for_timeout(300)
    visti.append(letture(visto))
    ok('torna_la_rete: anche allora solo il file che non si era letto, e una volta sola, anche se poi la rete manca di '
       'nuovo', visti == [[3, 1], [4, 2]], visti)
    pulita(p1, visto, 'torna_la_rete, mentre si legge')
    for i, nome in enumerate(('direzione-oggi.json', 'direzione-storico.json')):
        p1, visto, buste = pagina_alle(ore(10, 31), due())
        visti = [p1.evaluate(torna)]
        buste[nome] = None
        p1.click('#aggiorna')
        finito(p1)
        manda(buste, due())
        visti.append(p1.evaluate(torna))
        finito(p1)
        visti += [p1.evaluate(torna), letture(visto)]
        ok('torna_la_rete: si rilegge subito, una volta sola, il file che non si era letto (%s), e solo quello; con le '
           'letture a posto niente' % nome, visti == [False, True, False, [3 - i, 2 + i]], visti)
        pulita(p1, visto, 'torna_la_rete, ' + nome)

    # --------------------------------------------------------------------------------------------------- tabelle_aperte
    aperte = """() => [[...document.querySelectorAll('details')].map(d => d.open),
        document.querySelectorAll('#striscia[data-vecchia]').length,
        document.querySelector('#altri tr:nth-child(2) td').textContent]"""
    cambiato = json.loads(json.dumps(storico_11))
    cambiato['strutture'][0]['periodi']['mese']['libere'] += 1          # le mezze giornate senza medico: da 7 a 8
    segna = "document.querySelector('#striscia').dataset.vecchia = '1'"         # la vista rifatta non ha piu' il segno
    for dove in ('nella pagina del programma', 'su Pages'):
        if dove == 'su Pages':
            p1, visto, buste = pagina_alle(ore(10, 31), due(), vista=3)
        else:
            p1 = con_storico(br, err, storico_11, oggi=due(), quando=ore(10, 31))

        def legge(oggi, storico):
            if dove == 'su Pages':
                manda(buste, oggi, storico)
            else:
                servi(p1, oggi)
                servi(p1, storico, 'storico-direzione.json')
            p1.click('#aggiorna')
            finito(p1)

        p1.evaluate('() => document.fonts.ready.then(() => null)')          # se arrivano dopo, la vista si rifa'
        for s in ('#giorni summary', '.come-si-contano summary'):
            p1.locator(s).click()
        p1.evaluate(segna)
        legge(due(), storico_11)
        visti = [p1.evaluate(aperte)]
        legge(due('11T10:32'), dict(cambiato, creato='2026-12-11T10:32'))
        visti.append(p1.evaluate(aperte))
        ok('tabelle_aperte, %s: con lo stesso pacchetto la vista non si rifà; con uno nuovo i numeri cambiano, e le '
           'tabelle aperte restano aperte' % dove, visti == [[[True, True], 1, '7'], [[True, True], 0, '8']], visti)
        scheda(p1, 0)
        p1.evaluate(segna)
        legge(due('11T10:34'), dict(cambiato, creato='2026-12-11T10:32'))
        visti = [p1.evaluate(ritardi)['ora'], p1.locator('#striscia[data-vecchia]').count()]
        ok('tabelle_aperte, %s: in Oggi, con gli stessi numeri fatti più tardi, cambia solo l\'ora in alto' % dove,
           visti == ['dati delle 10:34', 1], visti)
        if dove == 'su Pages':
            pulita(p1, visto, 'tabelle_aperte')
        else:
            p1.context.close()

    # gli stessi numeri di oggi, mentre lo storico e' ancora in viaggio: la vista di Oggi non si rifa', e non e' occupata
    q, fermi = con_storico(br, err, storico_11, oggi=due(), quando=ore(10, 31)), []
    scheda(q, 0)
    q.route('**/dati/storico-direzione.json', lambda r: fermi.append(r))
    q.click('#aggiorna')
    aspetta(q, '#vista[aria-busy="false"]')
    ok('la vista di Oggi non è più occupata appena arrivano i suoi numeri, anche se sono gli stessi',
       q.get_attribute('#vista', 'aria-busy') == 'false' and q.locator('#aggiorna').is_disabled(),
       (q.get_attribute('#vista', 'aria-busy'), q.locator('#aggiorna').is_disabled()))
    for r in fermi:
        r.continue_()
    q.context.close()

    # ---------------------------------------- una pastiglia o una nota che compare non muove niente, e il fuoco resta li'
    p1, visto, buste = pagina_alle(ore(10, 31), due(), vista=3, reduced_motion='no-preference')
    finisci(p1)
    p1.locator('#striscia button').nth(2).focus()
    fermo = """() => [document.activeElement.dataset.misura,
        ...[...document.querySelectorAll('.grande')].map(e => e.textContent)]"""
    prima = p1.evaluate(fermo)
    vai_alle(p1, ore(9, 31, sabato))
    visti = p1.evaluate(ritardi)['note'], p1.evaluate(MOSSI), p1.evaluate(fermo)
    ok('settimana_ferma: la nota compare e niente si muove; il fuoco resta sul suo numero',
       visti == ([['settimana e mese fermi a 10/12', 'sabbia']], [], prima) and prima[0] == 'non_presentati_perc',
       (visti, prima))
    nuovo = json.loads(json.dumps(dict(storico_11, creato='2026-12-11T10:32')))
    nuovo['strutture'][0]['periodi']['mese']['minuti_occupati'] += 200
    manda(buste, due(), nuovo)
    vai_alle(p1, ore(9, 41, sabato))
    visti = [p1.evaluate(fermo)]
    finisci(p1)
    visti.append(p1.evaluate(fermo))
    ok('ritmo: i numeri nuovi, invece, vanno da quelli di prima ai loro', visti[0] == prima != visti[1], (prima, visti))
    p1.evaluate("document.activeElement.blur()")
    pulita(p1, visto, 'settimana_ferma, il movimento')
    p1, visto, buste = pagina_alle(ore(10, 31), due(), reduced_motion='no-preference')
    finisci(p1)
    vai_alle(p1, ore(11, 20))
    visti = p1.evaluate(ritardi)['righe'], p1.evaluate(MOSSI)
    ok('in_ritardo: la pastiglia compare e niente si muove', visti == (righe(tardi), []), visti)
    pulita(p1, visto, 'in_ritardo, il movimento')

    # ----------------------------------------------------------------- righe_da_aprire, e larghezze con i nomi lunghi
    q = con_storico(br, err, storico_11, oggi=due(), larga=375)
    alti = q.evaluate("() => [...document.querySelectorAll('summary')].map(e => [e.textContent, e.offsetHeight])")
    ok('righe_da_aprire: a 375 px sono alte almeno 24 px',
       [x[0] for x in alti] == ['I numeri di ogni giorno', 'Come si contano'] and min(x[1] for x in alti) >= 24, alti)
    q.context.close()
    for larga in (360, 390, 820, 1100, 1440):
        altro, uscito = dict(viewport={'width': larga, 'height': 900}), []
        if larga < 820:
            altro.update(is_mobile=True, has_touch=True)
        for apre, dopo, pacco in ((ore(11, 20), ore(13, 1), due(fine_sud='11T20:30')),
                                  (ore(7, 40), ore(9, 31), ieri('14T07:30'))):
            p1, visto, buste = pagina_alle(apre, json.loads(json.dumps(pacco).replace('Centro Sud', 'Z' * 80)), **altro)
            uscito.append(p1.evaluate(FUORI))
            vai_alle(p1, dopo)
            uscito.append(p1.evaluate(FUORI))
            pulita(p1, visto, 'le pastiglie, a %d px' % larga)
        ok('le pastiglie e le note, a %d px, anche con un nome di 80 caratteri: niente scorre di lato' % larga,
           uscito == [[]] * 4, uscito)

    ok('nessun errore JavaScript e nessuna violazione della CSP', not err, err[:3])
    br.close()

print('%d prove nel browser, %d superate' % (len(esiti), sum(esiti)))
sys.exit(0 if all(esiti) else 1)
