# -*- coding: utf-8 -*-
"""Prove del cruscotto online (cruscotto_online.py), passo 1: la lista chiusa
dei numeri e i pacchetti «oggi» e «storico».

- il pacchetto «oggi» conta come il riepilogo del periodo (i cinque stati) e
  prende da confermare e mezze giornate dal riepilogo live;
- lo storico, per la Direzione e per il Reparto: i giorni dal primo del mese
  scorso a ieri e i quattro periodi, con i numeri del riepilogo del periodo
  e della cassa; le stanze con i nomi «Stanza N»; nel Reparto nessun incasso;
- nei pacchetti nessun dato personale: paziente, medici e stanze «trappola»;
- controlla_pacchetto sui vettori di strumenti/cruscotto_vettori.json (gli
  stessi che prova la pagina, scritti da strumenti/genera_cruscotto_vettori.py)
  e sui pacchetti veri, anche di lunedi e del primo del mese;
- gli indirizzi /cruscotto-online/: la pagina, i suoi file e i caratteri solo
  da liste fisse; i tre pacchetti solo se passano il controllo, rifatti una
  volta se un salvataggio li prende a meta';
- la pagina (static/cruscotto_online/): niente HTML scritto da testo, niente
  indirizzi fuori dal programma, niente titolo del prototipo. Il resto della
  pagina lo provano, nel browser, prove_cruscotto_online_browser.py.
Dal passo 2:
- gli orari fissi dei giorni di invio (le chiusure, gli appuntamenti attivi
  fuori dalle sale operatorie), «prossimo» e «fine giornata» nei pacchetti;
- i numeri delle stanze salvati in cruscotto_stanze: una stanza tiene il
  suo, rilette dal database sotto il lucchetto del programma prima di
  scrivere;
- pacchetto_controllato: costruito, controllato e rifatto una volta.

Nomi inventati; le date sono fisse (venerdi 11 dicembre 2026, alle 15; lo
storico di giovedi 10 dicembre, alle 10)."""
import copy
import json
import logging
import os
import re
import shutil
import subprocess
import sys
import tempfile
import traceback
import unittest
from datetime import date, datetime, time, timedelta

CARTELLA = os.path.dirname(os.path.abspath(__file__))
PROVVISORIA = tempfile.mkdtemp(prefix='prove_cruscotto_online_')
os.environ['LOCALAPPDATA'] = os.path.join(PROVVISORIA, 'localappdata')
sys.path.insert(0, CARTELLA)
logging.getLogger().setLevel(logging.CRITICAL)

import app as A  # noqa: E402
import ambulatori  # noqa: E402
import cassa  # noqa: E402
import cruscotto_online as CO  # noqa: E402
import live  # noqa: E402
import modelli  # noqa: E402
from modelli import (crea_sessione, Struttura, Risorsa, Operatore, Paziente, Turno, Appuntamento,  # noqa: E402
                     Chiusura, METODI_PAGAMENTO)
from sqlalchemy import delete, select  # noqa: E402

A.app.config['TESTING'] = True
esiti, _n = [], [0]
SOLO = [x for x in os.environ.get('PROVE_SOLO', '').split(',') if x]
OGGI = date(2026, 12, 11)                     # venerdi
ADESSO = datetime.combine(OGGI, time(15))     # la mattina e' gia' passata
LUNEDI = OGGI + timedelta(days=3)
STORICO = datetime(2026, 12, 10, 10)          # giovedi: la settimana dal 7 al 9, la settimana scorsa dal 30/11 al 6/12
ZERO = dict.fromkeys(('totale',) + CO.STATI, 0)
VETTORI = os.path.join(CARTELLA, 'strumenti', 'cruscotto_vettori.json')
PAGINA = os.path.join(CARTELLA, 'static', 'cruscotto_online')
PROTOTIPO = os.path.join(CARTELLA, 'strumenti', 'cruscotto_prototipo', 'cruscotto.html')
CSP = ("default-src 'none'; script-src 'self'; style-src 'self'; font-src 'self'; img-src 'self'; "
       "connect-src 'self' https://raw.githubusercontent.com; base-uri 'none'; form-action 'none'; "
       "worker-src 'none'; require-trusted-types-for 'script'; trusted-types 'none'")
TROPPO_VECCHIO = ("Questo browser è troppo vecchio per aprire il cruscotto in modo sicuro. Usa Chrome, Edge, Firefox o "
                  "Safari aggiornati.")


def prova(f):
    if SOLO and not any(x in f.__name__ for x in SOLO):
        return
    try:
        esiti.append(('OK', f.__name__, f() or ''))
    except AssertionError as e:
        riga = traceback.extract_tb(sys.exc_info()[2])[-1].lineno
        esiti.append(('ROTTO', f.__name__, '%s (riga %d)' % (str(e) or 'asserzione fallita', riga)))
    except Exception:
        esiti.append(('ERRORE', f.__name__, traceback.format_exc().strip().splitlines()[-1]))


def visita(s, r, medico, giorno, ora, stato, durata=30, **pagato):
    """Un appuntamento della paziente trappola; pagato: pagato_cent, pagamento e pagato_il, se e' pagato."""
    inizio = datetime.combine(giorno, ora)
    s.add(Appuntamento(risorsa_id=r.id, operatore_id=medico.id, paziente_id=s.scalars(select(Paziente)).one().id,
                       inizio=inizio, fine=inizio + timedelta(minutes=durata), stato=stato, note='Trappola Fittizia',
                       **pagato))


def mondo():
    """Un database nuovo, che e' anche quello del programma (A.app.test_client()); (sessione, Centro Nord).
    - Centro Nord, da lunedi a sabato 8-20: Ambulatorio 1 (Fintini il venerdi
      mattina), Sala Trappola (Fittizi il lunedi pomeriggio), una sala operatoria;
    - Centro Sud, attiva e senza stanze, creata per prima (l'ordine di id non e'
      quello dei nomi); Poliambulatorio Mare, non piu' attiva;
    - oggi, in Ambulatorio 1: una visita fatta alle 9, una non presentata alle
      9:30, una disdetta alle 10, una da fare alle 16; in Sala Trappola la
      paziente Trappola Fittizia alle 11, senza esito; in sala operatoria un
      intervento, che non conta fra gli appuntamenti;
    - lunedi 14, il prossimo giorno con appuntamenti: in Sala Trappola due
      prenotati e un confermato;
    - prima, per lo storico: a novembre in Ambulatorio 1 una visita fatta e
      una non presentata il 6, una disdetta il 13 e una ancora da segnare il
      27, in Sala Trappola una fatta lunedi 30; a dicembre una fatta il 4 in
      Ambulatorio 1, lunedi 7 in Sala Trappola una fatta e una non presentata,
      mercoledi 9 in Ambulatorio 1 tre fatte e pagate subito: 50 euro in
      contanti, 70 con il POS, 10 senza il modo di pagamento. La fatta del 7 e'
      pagata giovedi 10, 25 euro in contanti. In sala operatoria un intervento
      fatto mercoledi 2 e uno disdetto giovedi 3."""
    _n[0] += 1
    A.Sessione, A._registro = crea_sessione('sqlite:///' + os.path.join(PROVVISORIA, 'db_%d.db' % _n[0])), None
    s = A.Sessione()
    s.add(Struttura(nome='Centro Sud'))
    s.flush()
    nord = Struttura(nome='Centro Nord')
    s.add_all([nord, Struttura(nome='Poliambulatorio Mare', attiva=False)])
    s.flush()
    amb = Risorsa(nome='Ambulatorio 1', struttura_id=nord.id, ordine=1)
    trappola = Risorsa(nome='Sala Trappola', struttura_id=nord.id, ordine=2)
    sala = Risorsa(nome='Sala operatoria', tipo='SALA_OPERATORIA', struttura_id=nord.id, ordine=3)
    fintini, fittizi = Operatore(cognome='Fintini'), Operatore(cognome='Fittizi')
    paziente = Paziente(cognome='Trappola', nome='Fittizia', telefono='3330000000',
                        note='Trappola Fittizia: richiamare al 3330000000')
    s.add_all([amb, trappola, sala, fintini, fittizi, paziente])
    s.flush()
    s.add_all([Turno(operatore_id=fintini.id, risorsa_id=amb.id, giorno_settimana=4, ora_inizio=time(8),
                     ora_fine=time(14), valido_da=date(2026, 11, 2)),
               Turno(operatore_id=fittizi.id, risorsa_id=trappola.id, giorno_settimana=0, ora_inizio=time(14),
                     ora_fine=time(20), valido_da=date(2026, 11, 2))])
    visita(s, amb, fintini, OGGI, time(9), 'ARRIVATO')
    visita(s, amb, fintini, OGGI, time(9, 30), 'NON_PRESENTATO')
    visita(s, amb, fintini, OGGI, time(10), 'DISDETTO')
    visita(s, trappola, fittizi, OGGI, time(11), 'PRENOTATO')
    visita(s, amb, fintini, OGGI, time(16), 'PRENOTATO')
    visita(s, sala, fittizi, OGGI, time(9), 'ARRIVATO', durata=120)
    visita(s, trappola, fittizi, LUNEDI, time(14, 30), 'PRENOTATO')
    visita(s, trappola, fittizi, LUNEDI, time(15), 'PRENOTATO')
    visita(s, trappola, fittizi, LUNEDI, time(15, 30), 'CONFERMATO')
    # lo storico
    visita(s, amb, fintini, date(2026, 11, 6), time(9), 'ARRIVATO')
    visita(s, amb, fintini, date(2026, 11, 6), time(9, 30), 'NON_PRESENTATO')
    visita(s, amb, fintini, date(2026, 11, 13), time(9), 'DISDETTO')
    visita(s, amb, fintini, date(2026, 11, 27), time(10), 'PRENOTATO')
    visita(s, trappola, fittizi, date(2026, 11, 30), time(15), 'ARRIVATO')
    visita(s, amb, fintini, date(2026, 12, 4), time(9), 'ARRIVATO')
    visita(s, trappola, fittizi, date(2026, 12, 7), time(14, 30), 'ARRIVATO',
           pagato_cent=2500, pagamento='CONTANTI', pagato_il=datetime(2026, 12, 10, 9, 15))
    visita(s, trappola, fittizi, date(2026, 12, 7), time(15), 'NON_PRESENTATO')
    for ora, cent, metodo in ((time(9), 5000, 'CONTANTI'), (time(9, 30), 7000, 'POS'), (time(10), 1000, '')):
        visita(s, amb, fintini, date(2026, 12, 9), ora, 'ARRIVATO',
               pagato_cent=cent, pagamento=metodo, pagato_il=datetime.combine(date(2026, 12, 9), time(12)))
    visita(s, sala, fittizi, date(2026, 12, 2), time(9), 'ARRIVATO', durata=120)
    visita(s, sala, fittizi, date(2026, 12, 3), time(9), 'DISDETTO', durata=120)
    s.commit()
    return s, nord


def di(p, nome):
    """La struttura del pacchetto con quel nome."""
    return next(x for x in p['strutture'] if x['nome'] == nome)


def struttura(s, nome):
    return s.scalars(select(Struttura).where(Struttura.nome == nome)).one()


def prova_oggi_conta_come_il_riepilogo():
    s, nord = mondo()
    attesi = {'totale': 5, 'fatti': 1, 'non_presentati': 1, 'disdetti': 1, 'da_segnare': 1, 'da_fare': 1}
    x = di(CO.pacchetto_oggi(s, ADESSO), 'Centro Nord')
    assert x['appuntamenti'] == attesi, x
    assert CO.stati_da(ambulatori.riepilogo_periodo(s, nord, OGGI, OGGI, ADESSO)['totale']) == attesi
    s.close()


def prova_oggi_da_confermare_e_mezze():
    s, nord = mondo()
    x = di(CO.pacchetto_oggi(s, ADESSO), 'Centro Nord')
    r = live.riepilogo(s, nord, ADESSO)
    assert x['da_confermare'] == {'giorno': r['oggi']['prossimo_giorno'], 'numero': r['oggi']['da_confermare']}, x
    assert x['da_confermare'] == {'giorno': '2026-12-14', 'numero': 2}, x      # i due prenotati di lunedi
    celle = [c for g in r['libere_tabella']['giorni'] for riga in g['celle'] for c in riga]
    assert x['mezze_prossime'] == {'totale': celle.count('libera') + celle.count('occupata'),
                                   'libere': celle.count('libera')}, (x, celle)
    # la prova non e' a vuoto: ci sono mezze giornate passate, libere e occupate
    assert 'passata' in celle and 0 < x['mezze_prossime']['libere'] < x['mezze_prossime']['totale'], (x, celle)
    # un giorno con soli confermati e' il prossimo giorno, con 0 da confermare: null solo se non c'e' un giorno con
    # appuntamenti (prova_oggi_passa_il_controllo)
    a = s.scalars(select(Appuntamento).where(Appuntamento.stato == 'CONFERMATO')).one()
    a.inizio, a.fine = a.inizio - timedelta(days=2), a.fine - timedelta(days=2)        # da lunedi a sabato 12
    x = di(CO.pacchetto_oggi(s, ADESSO), 'Centro Nord')
    assert x['da_confermare'] == {'giorno': '2026-12-12', 'numero': 0}, x
    s.close()


def prova_niente_dati_personali():
    s, nord = mondo()
    assert 'Sala Trappola' in json.dumps(live.riepilogo(s, nord, ADESSO))     # la trappola c'e' davvero
    for p in (CO.pacchetto_oggi(s, ADESSO), CO.pacchetto_storico(s, STORICO, 'direzione'),
              CO.pacchetto_storico(s, STORICO, 'reparto')):
        testo = json.dumps(p, ensure_ascii=False)
        for vietato in ('Trappola', 'Fittizi', 'Fintini', '3330000000', 'Ambulatorio', 'Sala'):
            assert vietato not in testo, (vietato, testo)
    s.close()


def prova_vettori_python():
    with open(VETTORI, encoding='utf-8') as f:
        vettori = json.load(f)
    sbagliati = ['%s: %s' % (v['nome'], CO.controlla_pacchetto(v['pacchetto']) or 'nessun errore')
                 for v in vettori if (CO.controlla_pacchetto(v['pacchetto']) == []) != v['valido']]
    assert not sbagliati, sbagliati
    # mai un'eccezione anche con quello che il JSON non sa scrivere: una chiave che e' un numero di 5000 cifre
    assert CO.controlla_pacchetto({**vettori[0]['pacchetto'], 10 ** 5000: 0}) != []
    # le regole del Compito 2: ogni vettore ha un difetto solo, e il messaggio dice dove
    messaggi = {v['nome']: CO.controlla_pacchetto(v['pacchetto']) for v in vettori}
    attesi = {
        'un giorno di oggi: il 1/3, il giorno di «creato» (nello storico i giorni arrivano a ieri)':
            ['Centro Nord, 2027-03-01: nello storico ci sono solo i giorni fino a ieri (il pacchetto è del 2027-03-01)'],
        'un giorno due volte: il 10/2, a zero': ['Centro Nord, 2027-02-10: il giorno c\'è più di una volta'],
        'periodo che comincia dopo la fine: la settimana scorsa dal 28/2 al 22/2, senza appuntamenti':
            ['Centro Nord, settimana scorsa: comincia il 2027-02-28, dopo la fine (il 2027-02-22)'],
        'due stanze con lo stesso nome: nel mese scorso la Stanza 2 si chiama «Stanza 1»':
            ['Centro Nord, mese scorso, Stanza 1: c\'è più di una stanza con questo nome'],
        'incassi per metodo diversi da quelli dei giorni: un bonifico in più, da 0 centesimi':
            ['Centro Nord, settimana: i pagamenti sono 2 sommando i giorni e 3 sommando i modi di pagamento'],
        'incassi per metodo diversi da quelli dei giorni: 100 centesimi in più col POS':
            ['Centro Nord, settimana: i centesimi incassati sono 6000 sommando i giorni e 6100 sommando i modi di '
             'pagamento'],
        'due strutture con lo stesso nome nel pacchetto oggi: Centro Sud si chiama «Centro Nord»':
            ['Centro Nord: c\'è più di una struttura con questo nome'],
        'due strutture con lo stesso nome nello storico: Centro Nord due volte':
            ['Centro Nord: c\'è più di una struttura con questo nome'],
        'manca la settimana scorsa': ['Centro Nord: manca «settimana scorsa»'],
        'manca il mese scorso': ['Centro Nord: manca «mese scorso»'],
        'chiave «constructor» negli appuntamenti (in JavaScript ogni oggetto ce l\'ha già)':
            ['Centro Nord: «constructor» non è fra i dati permessi'],
        'chiave «__proto__» in una struttura (in JavaScript ogni oggetto ce l\'ha già)':
            ['Centro Nord: «__proto__» non è fra i dati permessi'],
        # Compito 3: una chiave della lista chiusa dove non va si scrive con gli spazi; dopo «comincia dopo la fine»
        # nessun altro conto del periodo; al massimo 61 giorni
        'Reparto con gli incassi per metodo':
            ['Centro Nord, mese scorso: «incassi metodo» non è fra i dati permessi'],
        'periodo che comincia dopo la fine, con appuntamenti: il mese scorso dal 28/2 al 1/2 (un messaggio solo)':
            ['Centro Nord, mese scorso: comincia il 2027-02-28, dopo la fine (il 2027-02-01)'],
        '62 giorni, uno più del massimo: il 30/11/2026 in più, a zero, prima del primo del mese scorso':
            ['Centro Nord: i giorni sono 62, più dei 61 che lo storico può avere (dal primo del mese scorso a ieri)'],
        # passo 2: «prossimo» e «fine giornata» sono giorno e ora, o null, e ci devono essere
        'prossimo con lo spazio al posto della «T»: "2026-12-11 10:30"':
            ['Pacchetto: «prossimo» deve essere giorno e ora, come 2026-12-11T10:30, o null'],
        'prossimo con un\'ora che non esiste: "2026-12-11T25:00"':
            ['Pacchetto: «prossimo» deve essere giorno e ora, come 2026-12-11T10:30, o null'],
        'fine giornata che non è giorno e ora: "domani"':
            ['Centro Nord: «fine giornata» deve essere giorno e ora, come 2026-12-11T10:30, o null'],
        'oggi senza prossimo': ['Pacchetto: manca «prossimo»'],
    }
    assert {k: messaggi.get(k) for k in attesi} == attesi, {k: messaggi.get(k) for k in attesi}
    # le chiavi nei messaggi con gli spazi, come le legge la segreteria, anche quelle della lista chiusa dove non vanno;
    # resta com'e' solo una chiave che non e' in nessuno schema
    trattini = [m for v in messaggi.values() for m in v if '_' in m.replace('«__proto__»', '')]
    assert not trattini, trattini
    p = copy.deepcopy(next(v['pacchetto'] for v in vettori if v['nome'].startswith('oggi buono:')))
    p['strutture'][0]['appuntamenti']['non_presentati'] = -1
    p['strutture'][0]['da_confermare'] = 3
    assert CO.controlla_pacchetto(p) == [
        'Centro Nord: «non presentati» deve essere un numero intero da 0 a 9007199254740991',
        'Centro Nord: «da confermare» non è nel formato giusto'], CO.controlla_pacchetto(p)
    return '%d vettori, %d buoni' % (len(vettori), sum(1 for v in vettori if v['valido']))


def prova_vettori_dal_generatore():
    """Il file dei vettori e' proprio quello che scrive strumenti/genera_cruscotto_vettori.py: si cambia li'."""
    uscita = os.path.join(PROVVISORIA, 'vettori.json')
    subprocess.run([sys.executable, os.path.join(CARTELLA, 'strumenti', 'genera_cruscotto_vettori.py'), uscita],
                   check=True, stdout=subprocess.DEVNULL)
    # letti come testo: su Windows git puo' scrivere il file del repository con gli a capo CRLF
    with open(uscita, encoding='utf-8') as nuovo, open(VETTORI, encoding='utf-8') as nel_repository:
        assert nuovo.read() == nel_repository.read(), 'cruscotto_vettori.json non è quello che scrive il generatore'


def prova_oggi_passa_il_controllo():
    s, nord = mondo()
    p = CO.pacchetto_oggi(s, ADESSO)
    assert CO.controlla_pacchetto(p) == [], CO.controlla_pacchetto(p)
    # le strutture attive in ordine di id (Centro Sud e' la prima); Centro Sud, senza stanze, tutta a zero e senza un
    # prossimo giorno con appuntamenti (live direbbe domani)
    assert [x['nome'] for x in p['strutture']] == ['Centro Sud', 'Centro Nord'], p
    assert p['creato'] == '2026-12-11T15:00' and {x['giorno'] for x in p['strutture']} == {'2026-12-11'}, p
    sud = di(p, 'Centro Sud')
    assert sud['appuntamenti'] == ZERO, sud
    assert sud['mezze_prossime'] == {'totale': 0, 'libere': 0}, sud
    assert sud['da_confermare'] == {'giorno': None, 'numero': 0}, sud
    s.close()


def prova_nomi_delle_strutture():
    s, nord = mondo()
    sud, mare = struttura(s, 'Centro Sud'), struttura(s, 'Poliambulatorio Mare')

    def nomi(attesi):
        for p in (CO.pacchetto_oggi(s, ADESSO), CO.pacchetto_storico(s, STORICO, 'reparto')):
            assert [x['nome'] for x in p['strutture']] == attesi, (attesi, p['strutture'])
            assert CO.controlla_pacchetto(p) == [], CO.controlla_pacchetto(p)

    # Configura salva anche un tab o un carattere di controllo nel nome: nei pacchetti diventano spazi, e un nome
    # fatto solo di quelli diventa «Struttura N»; uno di piu' di 80 caratteri (Configura no, ma il database lo tiene)
    # si taglia. Se due nomi diventano uguali resta quello che e' gia' cosi' nel programma, l'altro prende l'id
    for nome_sud, nome_nord, attesi in (('Centro\tSud\x85', 'Centro Nord', ['Centro Sud', 'Centro Nord']),
                                        ('\x01', 'Centro Nord', ['Struttura %d' % sud.id, 'Centro Nord']),
                                        ('x' * 81, 'Centro Nord', ['x' * 80, 'Centro Nord']),
                                        ('Centro\tNord', 'Centro Nord', ['Centro Nord (%d)' % sud.id, 'Centro Nord']),
                                        ('x' * 81, 'x' * 80, ['x' * 76 + ' (%d)' % sud.id, 'x' * 80])):
        sud.nome, nord.nome = nome_sud, nome_nord
        nomi(attesi)
    # anche il nome con l'id puo' esserci gia': allora un secondo numero
    sud.nome, nord.nome, mare.nome, mare.attiva = 'Centro\tNord', 'Centro Nord', 'Centro Nord (%d)' % sud.id, True
    nomi(['Centro Nord (%d, 2)' % sud.id, 'Centro Nord', 'Centro Nord (%d)' % sud.id])
    s.close()


def prova_riepilogo_ha_id_stanza():
    s, nord = mondo()
    amb, trappola, sala = (s.scalars(select(Risorsa).where(Risorsa.nome == n)).one()
                           for n in ('Ambulatorio 1', 'Sala Trappola', 'Sala operatoria'))
    trappola.attiva = False                 # spenta dopo le visite del 7: nel periodo c'e' ancora
    r = ambulatori.riepilogo_periodo(s, nord, date(2026, 12, 7), date(2026, 12, 9), STORICO)
    assert [(x['id'], x['stanza']) for x in r['stanze']] == [
        (amb.id, 'Ambulatorio 1'), (trappola.id, 'Sala Trappola (non più attiva)')], r['stanze']
    r = ambulatori.riepilogo_periodo(s, nord, date(2026, 12, 7), date(2026, 12, 9), STORICO, parte='sala')
    assert [(x['id'], x['stanza']) for x in r['stanze']] == [(sala.id, 'Sala operatoria')], r['stanze']
    s.close()


def prova_periodi():
    d = date
    assert CO.periodi(d(2026, 12, 14)) == {             # lunedi: la settimana non c'e'
        'settimana_scorsa': (d(2026, 12, 7), d(2026, 12, 13)), 'mese': (d(2026, 12, 1), d(2026, 12, 13)),
        'mese_scorso': (d(2026, 11, 1), d(2026, 11, 30))}
    assert CO.periodi(d(2026, 12, 1)) == {              # martedi, il primo: il mese non c'e'
        'settimana': (d(2026, 11, 30), d(2026, 11, 30)), 'settimana_scorsa': (d(2026, 11, 23), d(2026, 11, 29)),
        'mese_scorso': (d(2026, 11, 1), d(2026, 11, 30))}
    assert CO.periodi(d(2026, 12, 10))['settimana'] == (d(2026, 12, 7), d(2026, 12, 9))     # giovedi
    assert CO.periodi(d(2027, 3, 1)) == {               # lunedi e primo del mese: ne' settimana ne' mese
        'settimana_scorsa': (d(2027, 2, 22), d(2027, 2, 28)), 'mese_scorso': (d(2027, 2, 1), d(2027, 2, 28))}
    assert CO.periodi(d(2027, 1, 5)) == {               # martedi: la settimana scorsa e il mese scorso nel 2026
        'settimana': (d(2027, 1, 4), d(2027, 1, 4)), 'settimana_scorsa': (d(2026, 12, 28), d(2027, 1, 3)),
        'mese': (d(2027, 1, 1), d(2027, 1, 4)), 'mese_scorso': (d(2026, 12, 1), d(2026, 12, 31))}
    assert list(CO.periodi(d(2026, 12, 10))) == list(CO.PERIODI)


def prova_giorni_dal_mese_scorso():
    s, nord = mondo()
    x = di(CO.pacchetto_storico(s, STORICO, 'direzione'), 'Centro Nord')
    r = ambulatori.riepilogo_periodo(s, nord, date(2026, 11, 1), date(2026, 12, 9), STORICO)
    assert [g['data'] for g in x['giorni']] == [g['data'] for g in r['giorni']], x['giorni']
    assert (len(x['giorni']), x['giorni'][0]['data'], x['giorni'][-1]['data']) == (39, '2026-11-01', '2026-12-09')
    assert [g['appuntamenti'] for g in x['giorni']] == [CO.stati_da(g) for g in r['giorni']]
    assert sum(g['appuntamenti']['totale'] for g in x['giorni']) == 11      # la prova non e' a vuoto
    # al massimo 61 giorni (il 31 del mese, dopo un mese di 31): di piu' il pacchetto non si fa
    assert len(di(CO.pacchetto_storico(s, datetime(2027, 1, 31, 10), 'reparto'), 'Centro Nord')['giorni']) == 61
    vero = CO.periodi
    CO.periodi = lambda oggi: dict(vero(oggi), mese_scorso=(date(2026, 10, 9), date(2026, 10, 31)))
    try:
        CO.pacchetto_storico(s, STORICO, 'reparto')
        assert False, 'con 62 giorni il pacchetto non si deve fare'
    except ValueError:
        pass
    finally:
        CO.periodi = vero
    s.close()


def prova_storico_di_lunedi_e_del_primo():
    s, nord = mondo()
    # lunedi 14/12/2026 la settimana non c'e'; lunedi 1/3/2027, il primo del mese, nemmeno il mese; martedi 1/12/2026,
    # il primo, non ha il mese ma ha la settimana (lunedi 30/11, con la visita in Sala Trappola)
    for adesso, attesi in ((datetime(2026, 12, 14, 9, 0), ['settimana_scorsa', 'mese', 'mese_scorso']),
                           (datetime(2027, 3, 1, 9, 0), ['settimana_scorsa', 'mese_scorso']),
                           (datetime(2026, 12, 1, 9, 0), ['settimana', 'settimana_scorsa', 'mese_scorso'])):
        assert list(CO.periodi(adesso.date())) == attesi, CO.periodi(adesso.date())
        for pubblico in ('direzione', 'reparto'):
            p = CO.pacchetto_storico(s, adesso, pubblico)
            assert CO.controlla_pacchetto(p) == [], (adesso, pubblico, CO.controlla_pacchetto(p))
            assert [list(x['periodi']) for x in p['strutture']] == [attesi, attesi], (adesso, pubblico, p['strutture'])
    s.close()


def prova_stanze_neutre():
    s, nord = mondo()
    sud = struttura(s, 'Centro Sud')
    fittizi = s.scalars(select(Operatore).where(Operatore.cognome == 'Fittizi')).one()
    eco = Risorsa(nome='Ecografia', struttura_id=sud.id, ordine=2)
    trappola = Risorsa(nome='Sala Trappola', struttura_id=sud.id, ordine=1)
    s.add(eco)
    s.flush()
    s.add(trappola)
    s.flush()
    visita(s, trappola, fittizi, date(2026, 12, 7), time(9), 'ARRIVATO')
    visita(s, trappola, fittizi, date(2026, 12, 7), time(9, 30), 'ARRIVATO')
    visita(s, eco, fittizi, date(2026, 12, 9), time(9), 'ARRIVATO')
    trappola.attiva = False                 # spenta dopo le visite del 7: nella settimana c'e' ancora
    # in Centro Nord Ambulatorio 1 va in fondo: resta «Stanza 1», e le stanze vanno in ordine di numero
    s.scalars(select(Risorsa).where(Risorsa.nome == 'Ambulatorio 1')).one().ordine = 9
    s.commit()
    assert CO.nomi_stanze(s, sud) == {eco.id: 'Stanza 1', trappola.id: 'Stanza 2'}, CO.nomi_stanze(s, sud)
    r = ambulatori.riepilogo_periodo(s, sud, date(2026, 12, 7), date(2026, 12, 9), STORICO)
    assert [x['stanza'] for x in r['stanze']] == ['Ecografia', 'Sala Trappola (non più attiva)'], r['stanze']
    r = ambulatori.riepilogo_periodo(s, nord, date(2026, 12, 7), date(2026, 12, 9), STORICO)
    assert [x['stanza'] for x in r['stanze']] == ['Sala Trappola', 'Ambulatorio 1'], r['stanze']
    for pubblico in ('direzione', 'reparto'):
        p = CO.pacchetto_storico(s, STORICO, pubblico)
        x = di(p, 'Centro Sud')['periodi']
        assert [(y['nome'], y['appuntamenti']['totale']) for y in x['settimana']['stanze']] == [
            ('Stanza 1', 1), ('Stanza 2', 2)], x['settimana']
        assert [y['nome'] for y in x['settimana_scorsa']['stanze']] == ['Stanza 1'], x   # spenta e vuota: non c'e'
        x = di(p, 'Centro Nord')['periodi']
        assert [(y['nome'], y['appuntamenti']['totale']) for y in x['settimana']['stanze']] == [
            ('Stanza 1', 3), ('Stanza 2', 2)], x['settimana']
        assert CO.controlla_pacchetto(p) == [], CO.controlla_pacchetto(p)
        testo = json.dumps(p, ensure_ascii=False)
        for vietato in ('Ecografia', 'Trappola', 'non più attiva', 'Ambulatorio', 'Sala'):
            assert vietato not in testo, (vietato, testo)
    s.close()


def prova_somme():
    s, nord = mondo()
    for pubblico in ('direzione', 'reparto'):
        p = CO.pacchetto_storico(s, STORICO, pubblico)
        assert CO.controlla_pacchetto(p) == [], CO.controlla_pacchetto(p)
        assert (p['formato'], p['tipo'], p['pubblico'], p['creato']) == (1, 'storico', pubblico, '2026-12-10T10:00'), p
        assert [x['nome'] for x in p['strutture']] == ['Centro Sud', 'Centro Nord'], p['strutture']
        x = di(p, 'Centro Nord')
        assert {k: (date.fromisoformat(v['da']), date.fromisoformat(v['a'])) for k, v in x['periodi'].items()} == \
            CO.periodi(STORICO.date()), x['periodi']
        for k, v in x['periodi'].items():
            nel_periodo = [g['appuntamenti'] for g in x['giorni'] if v['da'] <= g['data'] <= v['a']]
            for stato in ('totale',) + CO.STATI:
                assert sum(y['appuntamenti'][stato] for y in v['stanze']) == v['appuntamenti'][stato], (k, stato, v)
                assert sum(g[stato] for g in nel_periodo) == v['appuntamenti'][stato], (k, stato, v)
            r = ambulatori.riepilogo_periodo(s, nord, date.fromisoformat(v['da']), date.fromisoformat(v['a']), STORICO)
            assert v['appuntamenti'] == CO.stati_da(r['totale']), (k, v)
            for c in ('minuti_turno', 'minuti_occupati', 'mezze', 'libere'):
                assert v[c] == r['totale'][c], (k, c, v)
        # la prova non e' a vuoto: le visite del mondo, e un lunedi di turno con un'ora occupata
        assert {k: v['appuntamenti']['totale'] for k, v in x['periodi'].items()} == {
            'settimana': 5, 'settimana_scorsa': 2, 'mese': 6, 'mese_scorso': 5}, x['periodi']
        assert (x['periodi']['settimana']['minuti_turno'], x['periodi']['settimana']['minuti_occupati']) == (360, 60)
    s.close()


def prova_incassi_direzione():
    s, nord = mondo()
    x = di(CO.pacchetto_storico(s, STORICO, 'direzione'), 'Centro Nord')
    # ieri i tre pagamenti; quello di oggi (giovedi 10, 25 euro in contanti) in nessun posto
    assert [(g['data'], g['incassi']) for g in x['giorni'] if g['incassi'] != {'numero': 0, 'cent': 0}] == [
        ('2026-12-09', {'numero': 3, 'cent': 13000})], x['giorni']
    assert [a.pagato_cent for a in cassa.incassi(s, STORICO.date(), STORICO.date(), nord.id)] == [2500]
    nessuno = {'numero': 0, 'cent': 0}
    for k, v in x['periodi'].items():
        if k in ('settimana', 'mese'):
            assert v['incassi_metodo'] == {'contanti': {'numero': 1, 'cent': 5000}, 'pos': {'numero': 1, 'cent': 7000},
                                           'bonifico': nessuno, 'assegno': nessuno,
                                           'altro': {'numero': 1, 'cent': 1000}}, (k, v)
        else:
            assert v['incassi_metodo'] == dict.fromkeys(CO.METODI, nessuno), (k, v)
    # i modi di pagamento del programma, piu' «altro»: uno che il programma non conosce va li'
    assert [k.lower() for k, _ in METODI_PAGAMENTO] + ['altro'] == list(CO.METODI)
    s.scalars(select(Appuntamento).where(Appuntamento.pagamento == 'POS')).one().pagamento = 'BUONO'
    m = di(CO.pacchetto_storico(s, STORICO, 'direzione'), 'Centro Nord')['periodi']['settimana']['incassi_metodo']
    assert (m['pos'], m['altro']) == (nessuno, {'numero': 2, 'cent': 8000}), m
    s.close()


def prova_reparto_senza_incassi():
    s, nord = mondo()
    reparto = CO.pacchetto_storico(s, STORICO, 'reparto')
    assert 'incassi' not in json.dumps(reparto), reparto
    # per il resto e' quello della Direzione
    direzione = CO.pacchetto_storico(s, STORICO, 'direzione')
    for st in direzione['strutture']:
        for g in st['giorni']:
            del g['incassi']
        for v in st['periodi'].values():
            del v['incassi_metodo']
    assert reparto == dict(direzione, pubblico='reparto')
    for sbagliato in ('tutti', 'Direzione', None):
        try:
            CO.pacchetto_storico(s, STORICO, sbagliato)
            assert False, sbagliato
        except ValueError:
            pass
    s.close()


def prova_interventi():
    s, nord = mondo()
    x = di(CO.pacchetto_storico(s, STORICO, 'reparto'), 'Centro Nord')['periodi']
    attesi = {'totale': 2, 'fatti': 1, 'non_presentati': 0, 'disdetti': 1, 'da_segnare': 0, 'da_fare': 0}
    assert x['settimana_scorsa']['interventi'] == attesi, x['settimana_scorsa']
    r = ambulatori.riepilogo_periodo(s, nord, date(2026, 11, 30), date(2026, 12, 6), STORICO, parte='sala')
    assert CO.stati_da(r['totale']) == attesi, r['totale']
    # gli interventi non sono fra gli appuntamenti: la settimana scorsa ha solo le visite del 30/11 e del 4/12
    assert x['settimana_scorsa']['appuntamenti']['totale'] == 2 and x['settimana']['interventi'] == ZERO, x
    s.close()


def prova_struttura_vuota():
    s, nord = mondo()
    for pubblico in ('direzione', 'reparto'):
        p = CO.pacchetto_storico(s, STORICO, pubblico)
        assert CO.controlla_pacchetto(p) == [], CO.controlla_pacchetto(p)
        sud = di(p, 'Centro Sud')             # niente stanze: tutto a zero, anche gli incassi di Centro Nord
        assert len(sud['giorni']) == 39 and all(g['appuntamenti'] == ZERO for g in sud['giorni']), sud['giorni']
        assert all(g.get('incassi', {'numero': 0, 'cent': 0}) == {'numero': 0, 'cent': 0} for g in sud['giorni'])
        for v in sud['periodi'].values():
            assert (v['appuntamenti'], v['interventi'], v['stanze']) == (ZERO, ZERO, []), v
            assert (v['minuti_turno'], v['minuti_occupati'], v['mezze'], v['libere']) == (0, 0, 0, 0), v
            assert all(y == {'numero': 0, 'cent': 0} for y in v.get('incassi_metodo', {}).values()), v
    s.close()


def prova_indirizzi():
    s, nord = mondo()
    c = A.app.test_client()
    for nome, tipo, pubblico in (('oggi', 'oggi', None), ('storico-direzione', 'storico', 'direzione'),
                                 ('storico-reparto', 'storico', 'reparto')):
        r = c.get('/cruscotto-online/dati/%s.json' % nome)
        assert r.status_code == 200, (nome, r.status_code, r.data[:300])
        j = r.get_json()
        assert (j['formato'], j['tipo'], j.get('pubblico')) == (1, tipo, pubblico), (nome, j)
        assert 'no-store' in r.headers['Cache-Control'], (nome, r.headers)
    r = c.get('/cruscotto-online/')
    pagina = r.get_data(as_text=True)
    assert r.status_code == 200 and 'Content-Security-Policy' in pagina, (r.status_code, pagina)
    assert 'content="%s"' % CSP in pagina and '<title>Cruscotto del gruppo</title>' in pagina, pagina
    # i due file della pagina e i quattro caratteri, ognuno con il suo tipo
    for indirizzo, tipo in (('cruscotto.css', 'text/css'), ('cruscotto.js', 'text/javascript'),
                            ('fonts/inter-latin.woff2', 'font/woff2'), ('fonts/inter-latin-ext.woff2', 'font/woff2'),
                            ('fonts/manrope-latin.woff2', 'font/woff2'),
                            ('fonts/manrope-latin-ext.woff2', 'font/woff2')):
        r = c.get('/cruscotto-online/' + indirizzo)
        assert (r.status_code, r.mimetype) == (200, tipo), (indirizzo, r.status_code, r.mimetype)
    # solo i file delle liste: niente programma, niente risalite di cartella, niente licenze dei caratteri; la pagina
    # solo da /cruscotto-online/ (index.html e' nella cartella, ma non nella lista dei file)
    for indirizzo in ('/cruscotto-online/app.py', '/cruscotto-online/fonts/..%2F..%2Fapp.py',
                      '/cruscotto-online/fonts/OFL-Inter.txt', '/cruscotto-online/dati/altro.json',
                      '/cruscotto-online/index.html'):
        assert c.get(indirizzo).status_code == 404, indirizzo
    s.close()


def prova_dati_non_validi():
    s, nord = mondo()
    vero, chiamate = CO.controlla_pacchetto, []

    def sbaglia(p):
        chiamate.append(p)
        return ['x']
    CO.controlla_pacchetto = sbaglia
    try:
        with unittest.TestCase().assertLogs(level='ERROR') as registro:
            r = A.app.test_client().get('/cruscotto-online/dati/oggi.json')
    finally:
        CO.controlla_pacchetto = vero
    assert r.status_code == 500, (r.status_code, r.data[:300])
    assert r.get_json() == {'errore': 'numeri che non tornano', 'dettagli': ['x']}, r.data[:300]
    # fatto e controllato due volte prima del 500, e una riga sola nel registro
    assert len(chiamate) == 2, len(chiamate)
    assert registro.output == ['ERROR:root:cruscotto online, oggi.json: numeri che non tornano (1 in tutto): x'], \
        registro.output
    s.close()


def prova_dati_rifatti_una_volta():
    """Un salvataggio mentre si fa il pacchetto (qui Centro Nord cambia nome fra la costruzione e il controllo) fa
    sbagliare il primo controllo: il pacchetto si rifa', rileggendo tutto dal database, e parte quello."""
    s, nord = mondo()
    vero, chiamate, tenute = CO.controlla_pacchetto, [], []

    def sbaglia_la_prima(p):
        chiamate.append(p)
        if len(chiamate) > 1:
            return vero(p)
        # le strutture lette dal primo giro restano nella sessione della pagina (succede quando le tiene in vita un
        # ciclo, la struttura con le sue stanze); poi un'altra sessione salva, come la segreteria
        tenute.extend(A.ses().scalars(select(Struttura)))
        nord.nome = 'Clinica Collina'
        s.commit()
        return ['x']
    CO.controlla_pacchetto = sbaglia_la_prima
    try:
        with unittest.TestCase().assertNoLogs(level='ERROR'):
            r = A.app.test_client().get('/cruscotto-online/dati/oggi.json')
    finally:
        CO.controlla_pacchetto = vero
    assert r.status_code == 200 and len(chiamate) == 2, (r.status_code, len(chiamate), r.data[:300])
    assert r.get_json() == chiamate[1], r.data[:300]
    assert [x['nome'] for x in chiamate[1]['strutture']] == ['Centro Sud', 'Clinica Collina'], chiamate[1]
    s.close()


# ===================================================================== passo 2: orari, prossimo, stanze salvate
def ora(g, h, m=0):
    return datetime.combine(g, time(h, m))


def sud_dalle_9_alle_13_15(s):
    """Centro Sud aperta dalle 9 alle 13:15: la sua finestra va dalle 8:30 alle 13:45 (Centro Nord, 8-20, dalle 7:30
    alle 20:30)."""
    sud = struttura(s, 'Centro Sud')
    sud.ora_apertura, sud.ora_chiusura = time(9), time(13, 15)
    return sud


def prova_orari():
    s, nord = mondo()
    sud_dalle_9_alle_13_15(s)
    o = CO.orari(s, OGGI)
    # Centro Nord dalle 7:30 alle 20:30 ogni mezz'ora, 27 orari; Centro Sud aggiunge solo la sua fine, le 13:45
    assert (len(o), len(set(o)), o[0], o[-1]) == (28, 28, ora(OGGI, 7, 30), ora(OGGI, 20, 30)), o
    assert o == sorted(o) and ora(OGGI, 13, 45) in o, o
    assert all(t.minute in (0, 30) for t in o if t != ora(OGGI, 13, 45)), o
    s.close()


def prova_orari_chiusura():
    s, nord = mondo()
    sud_dalle_9_alle_13_15(s)
    martedi = date(2026, 12, 15)
    s.add(Chiusura(struttura_id=nord.id, dal=martedi, al=martedi, motivo='chiusura di prova'))
    s.flush()
    # Centro Nord chiusa: restano gli orari di Centro Sud, dalle 8:30 alle 13:30 ogni mezz'ora e la fine alle 13:45
    attesi = [ora(martedi, 8, 30) + timedelta(minutes=30 * n) for n in range(11)] + [ora(martedi, 13, 45)]
    assert CO.orari(s, martedi) == attesi, CO.orari(s, martedi)
    assert len(attesi) == 12
    s.close()


def prova_prossimo_orario():
    s, nord = mondo()
    sabato, domenica = OGGI + timedelta(days=1), OGGI + timedelta(days=2)
    for dopo, atteso in ((ora(OGGI, 15), ora(OGGI, 15, 30)), (ora(OGGI, 15, 10), ora(OGGI, 15, 30)),
                         (ora(OGGI, 20, 30), ora(sabato, 7, 30)), (ora(sabato, 21), ora(LUNEDI, 7, 30))):
        assert CO.prossimo_orario(s, dopo) == atteso, (dopo, CO.prossimo_orario(s, dopo), atteso)
    # la domenica e' chiusa: un appuntamento disdetto, o uno nella sala operatoria, non la fa mandare
    amb, sala = (s.scalars(select(Risorsa).where(Risorsa.nome == n)).one() for n in ('Ambulatorio 1', 'Sala operatoria'))
    fintini, fittizi = (s.scalars(select(Operatore).where(Operatore.cognome == n)).one() for n in ('Fintini', 'Fittizi'))
    visita(s, amb, fintini, domenica, time(10), 'DISDETTO')
    visita(s, sala, fittizi, domenica, time(9), 'PRENOTATO', durata=120)
    s.flush()
    assert CO.prossimo_orario(s, ora(sabato, 21)) == ora(LUNEDI, 7, 30), CO.prossimo_orario(s, ora(sabato, 21))
    # uno prenotato in Ambulatorio 1 si': quel giorno Centro Nord manda, con la sua finestra
    visita(s, amb, fintini, domenica, time(11), 'PRENOTATO')
    s.flush()
    assert CO.prossimo_orario(s, ora(sabato, 21)) == ora(domenica, 7, 30), CO.prossimo_orario(s, ora(sabato, 21))
    s.close()


def prova_primo_del_giorno_dopo():
    s, nord = mondo()
    assert CO.primo_del_giorno_dopo(s, date(2026, 12, 10)) == ora(OGGI, 7, 30)
    # dopo sabato 12 la domenica, chiusa e senza appuntamenti, si salta
    assert CO.primo_del_giorno_dopo(s, date(2026, 12, 12)) == ora(LUNEDI, 7, 30)
    s.close()


def prova_nessun_giorno_di_invio():
    s, nord = mondo()
    for st in s.scalars(select(Struttura)):
        st.giorni_apertura = '0000000'
    s.execute(delete(Appuntamento))
    s.commit()
    assert (CO.prossimo_orario(s, ADESSO), CO.primo_del_giorno_dopo(s, OGGI)) == (None, None)
    pacchetti = [CO.pacchetto_oggi(s, ADESSO)] + [CO.pacchetto_storico(s, ADESSO, x) for x in ('direzione', 'reparto')]
    for p in pacchetti:
        assert p['prossimo'] is None and CO.controlla_pacchetto(p) == [], (p['prossimo'], CO.controlla_pacchetto(p))
    assert [x['fine_giornata'] for x in pacchetti[0]['strutture']] == [None, None], pacchetti[0]['strutture']
    s.close()


def prova_prossimo_nei_pacchetti():
    s, nord = mondo()
    sud_dalle_9_alle_13_15(s)
    adesso = ora(OGGI, 10, 30)
    p = CO.pacchetto_oggi(s, adesso)
    assert (p['creato'], p['prossimo']) == ('2026-12-11T10:30', '2026-12-11T11:00'), p
    assert [(x['nome'], x['fine_giornata']) for x in p['strutture']] == [
        ('Centro Sud', '2026-12-11T13:45'), ('Centro Nord', '2026-12-11T20:30')], p['strutture']
    # prossimo dopo creato, fine_giornata dopo nome
    assert list(p) == ['formato', 'tipo', 'creato', 'prossimo', 'strutture'], list(p)
    assert all(list(x)[:3] == ['nome', 'fine_giornata', 'giorno'] for x in p['strutture']), p['strutture']
    assert CO.controlla_pacchetto(p) == [], CO.controlla_pacchetto(p)
    for pubblico in ('direzione', 'reparto'):
        q = CO.pacchetto_storico(s, adesso, pubblico)
        assert q['prossimo'] == '2026-12-12T07:30', (pubblico, q['prossimo'])
        assert list(q) == ['formato', 'tipo', 'pubblico', 'creato', 'prossimo', 'strutture'], list(q)
        assert CO.controlla_pacchetto(q) == [], (pubblico, CO.controlla_pacchetto(q))
    s.close()


def prova_fine_giornata_null():
    s, nord = mondo()
    s.add(Chiusura(struttura_id=struttura(s, 'Centro Sud').id, dal=OGGI, al=OGGI, motivo='chiusura di prova'))
    s.flush()
    p = CO.pacchetto_oggi(s, ADESSO)
    assert (di(p, 'Centro Sud')['fine_giornata'], di(p, 'Centro Nord')['fine_giornata']) == (None, '2026-12-11T20:30'), \
        p['strutture']
    assert CO.controlla_pacchetto(p) == [], CO.controlla_pacchetto(p)
    s.close()


class Lucchetto:
    """Al posto del lucchetto del programma: dice se e' chiuso e quante volte si e' chiuso."""
    def __init__(self):
        self.chiuso, self.volte = False, 0

    def __enter__(self):
        self.chiuso, self.volte = True, self.volte + 1

    def __exit__(self, *errore):
        self.chiuso = False


def salvate(s):
    """cruscotto_stanze com'e' nel database."""
    return json.loads(modelli.leggi_impostazione(s, 'cruscotto_stanze'))


def prova_stanze_salvate():
    s, nord = mondo()
    sud = struttura(s, 'Centro Sud')
    a, b = (s.scalars(select(Risorsa).where(Risorsa.nome == n)).one() for n in ('Ambulatorio 1', 'Sala Trappola'))

    def nuova(st, nome):
        r = Risorsa(nome=nome, struttura_id=st.id)
        s.add(r)
        s.commit()
        return r
    c = nuova(nord, 'Studio')
    assert CO.nomi_stanze(s, nord) == {a.id: 'Stanza 1', b.id: 'Stanza 2', c.id: 'Stanza 3'}, CO.nomi_stanze(s, nord)
    assert salvate(s) == {str(a.id): [nord.id, 1], str(b.id): [nord.id, 2], str(c.id): [nord.id, 3]}, salvate(s)
    # B diventa una sala operatoria: le altre tengono il loro numero, e il suo non si ridà
    b.tipo = ambulatori.TIPO_SALA
    s.commit()
    assert CO.nomi_stanze(s, nord) == {a.id: 'Stanza 1', c.id: 'Stanza 3'}, CO.nomi_stanze(s, nord)
    d = nuova(nord, 'Ecografia')
    assert CO.nomi_stanze(s, nord) == {a.id: 'Stanza 1', c.id: 'Stanza 3', d.id: 'Stanza 4'}, CO.nomi_stanze(s, nord)
    e, f = nuova(sud, 'Studio'), nuova(sud, 'Ecografia')
    assert CO.nomi_stanze(s, sud) == {e.id: 'Stanza 1', f.id: 'Stanza 2'}, CO.nomi_stanze(s, sud)
    # A passa a Centro Sud: li' e' nuova, dopo le sue due; in Centro Nord C resta la 3
    a.struttura_id = sud.id
    s.commit()
    assert CO.nomi_stanze(s, sud) == {e.id: 'Stanza 1', f.id: 'Stanza 2', a.id: 'Stanza 3'}, CO.nomi_stanze(s, sud)
    assert CO.nomi_stanze(s, nord) == {c.id: 'Stanza 3', d.id: 'Stanza 4'}, CO.nomi_stanze(s, nord)
    assert salvate(s) == {str(a.id): [sud.id, 3], str(b.id): [nord.id, 2], str(c.id): [nord.id, 3],
                          str(d.id): [nord.id, 4], str(e.id): [sud.id, 1], str(f.id): [sud.id, 2]}, salvate(s)
    # nello storico le stanze in ordine di numero, non di id (A ha l'id piu' piccolo e il numero piu' grande)
    p = CO.pacchetto_storico(s, STORICO, 'reparto')
    assert [y['nome'] for y in di(p, 'Centro Sud')['periodi']['mese']['stanze']] == ['Stanza 1', 'Stanza 2', 'Stanza 3'], \
        di(p, 'Centro Sud')['periodi']['mese']['stanze']
    assert CO.controlla_pacchetto(p) == [], CO.controlla_pacchetto(p)
    # una seconda chiamata uguale non scrive niente, e non chiude il lucchetto
    vero, scritte, finto = (modelli.scrivi_impostazione, CO._lucchetto), [], Lucchetto()
    modelli.scrivi_impostazione, CO._lucchetto = lambda *x: scritte.append(x), finto
    try:
        CO.nomi_stanze(s, sud), CO.nomi_stanze(s, nord)
    finally:
        modelli.scrivi_impostazione, CO._lucchetto = vero
    assert (len(scritte), finto.volte) == (0, 0), (scritte, finto.volte)
    s.close()


def prova_stanze_rilette_sotto_il_lucchetto():
    """Il lucchetto e' quello del programma e si chiude solo per scrivere; sotto, i numeri si rileggono dal database:
    un'altra sessione puo' averli cambiati dopo che questa li ha letti, e non si perdono."""
    s, nord = mondo()
    assert CO._lucchetto is A.LUCCHETTO
    sud = struttura(s, 'Centro Sud')
    CO.nomi_stanze(s, nord)                 # salva Ambulatorio 1 e Sala Trappola, e fa commit
    # s tiene in vita la sua copia (la sessione tiene solo debolmente le righe non cambiate: senza, la rileggerebbe)
    copia = s.get(modelli.Impostazione, 'cruscotto_stanze')
    vecchio = copia.valore
    altra = A.Sessione()                    # un'altra sessione, come il lavoro in sottofondo: salva una stanza nuova
    studio = Risorsa(nome='Studio', struttura_id=nord.id)
    altra.add(studio)
    altra.commit()
    studio_id = studio.id
    CO.nomi_stanze(altra, altra.get(Struttura, nord.id))
    altra.close()
    nuova = Risorsa(nome='Ecografia', struttura=sud)
    s.add(nuova)
    s.flush()
    assert modelli.leggi_impostazione(s, 'cruscotto_stanze') == vecchio, 'la prova vuole la copia vecchia in memoria'
    vero, scritte, finto = (modelli.scrivi_impostazione, CO._lucchetto), [], Lucchetto()

    def scrivi(*x):
        scritte.append(finto.chiuso)
        vero[0](*x)
    modelli.scrivi_impostazione, CO._lucchetto = scrivi, finto
    try:
        assert CO.nomi_stanze(s, sud) == {nuova.id: 'Stanza 1'}, CO.nomi_stanze(s, sud)
    finally:
        modelli.scrivi_impostazione, CO._lucchetto = vero
    assert (scritte, finto.volte) == ([True], 1), (scritte, finto.volte)
    # la stanza salvata dall'altra sessione c'e' ancora
    assert salvate(s)[str(studio_id)] == [nord.id, 3] and salvate(s)[str(nuova.id)] == [sud.id, 1], salvate(s)
    s.close()


def prova_stanze_salvate_rovinate():
    """Un cruscotto_stanze rovinato non ferma i pacchetti: vale come vuoto, con una riga nel registro senza il valore,
    e i numeri si rifanno."""
    s, nord = mondo()
    amb, trappola = (s.scalars(select(Risorsa).where(Risorsa.nome == n)).one() for n in ('Ambulatorio 1', 'Sala Trappola'))
    for rovinato in ('non è JSON', '[1, 2]', '{"%d": [%d]}' % (amb.id, nord.id), '{"%d": [%d, "1"]}' % (amb.id, nord.id),
                     '{"%d": [%d, true]}' % (amb.id, nord.id), '{"uno": [%d, 1]}' % nord.id,
                     '{"%d": [%d, 1000]}' % (amb.id, nord.id)):
        modelli.scrivi_impostazione(s, 'cruscotto_stanze', rovinato)
        s.commit()
        with unittest.TestCase().assertLogs(level='WARNING') as registro:
            assert CO.nomi_stanze(s, nord) == {amb.id: 'Stanza 1', trappola.id: 'Stanza 2'}, (rovinato, CO.nomi_stanze(s, nord))
        assert not any(rovinato in r for r in registro.output), (rovinato, registro.output)
        assert salvate(s) == {str(amb.id): [nord.id, 1], str(trappola.id): [nord.id, 2]}, (rovinato, salvate(s))
    s.close()


def prova_pacchetto_controllato():
    s, nord = mondo()
    veri, costruiti, risposte = (CO.controlla_pacchetto, CO.pacchetto_oggi, CO.datetime), [], []
    CO.pacchetto_oggi = lambda ses, adesso: costruiti.append(adesso) or veri[1](ses, adesso)
    CO.controlla_pacchetto = lambda p: risposte.pop(0) if risposte else veri[0](p)
    try:
        risposte[:] = [['x']]               # sbaglia solo la prima volta: il secondo giro va
        p, errori = CO.pacchetto_controllato(s, adesso=ADESSO)
        assert (errori, costruiti, p) == ([], [ADESSO, ADESSO], veri[1](s, ADESSO)), (errori, costruiti)
        risposte[:], costruiti[:] = [['x'], ['y']], []      # sbaglia sempre: gli errori dell'ultimo giro
        p, errori = CO.pacchetto_controllato(s, None, ADESSO)
        assert (errori, len(costruiti), p['tipo']) == (['y'], 2, 'oggi'), (errori, costruiti)
        # la rotta: 500 con lo stesso JSON del passo 1; senza adesso, ogni giro chiede l'ora a datetime.now()
        ore = [ADESSO, ADESSO + timedelta(minutes=1)]

        class Orologio(datetime):           # un'ora diversa a ogni domanda: un'ora sola per i due giri si vede
            @classmethod
            def now(cls, tz=None):
                return ore.pop(0)
        CO.datetime, risposte[:], costruiti[:] = Orologio, [['x'], ['x']], []
        r = A.app.test_client().get('/cruscotto-online/dati/oggi.json')
        assert (r.status_code, r.get_json()) == (500, {'errore': 'numeri che non tornano', 'dettagli': ['x']}), r.data[:300]
        assert costruiti == [ADESSO, ADESSO + timedelta(minutes=1)], costruiti
    finally:
        CO.controlla_pacchetto, CO.pacchetto_oggi, CO.datetime = veri
    p, errori = CO.pacchetto_controllato(s, 'direzione', STORICO)
    assert (errori, p['pubblico'], p['creato']) == ([], 'direzione', '2026-12-10T10:00'), (errori, p['creato'])
    s.close()


def prova_pagina_senza_html_dai_dati():
    """La pagina scrive solo testo (i nomi delle strutture arrivano dai dati), non legge niente fuori dal programma e
    non ha il titolo del prototipo, che ha nomi veri: la prova lo legge dal prototipo, cosi' qui non si scrive mai."""
    testi = {}
    for nome in ('index.html', 'cruscotto.css', 'cruscotto.js'):
        with open(os.path.join(PAGINA, nome), encoding='utf-8') as f:
            testi[nome] = f.read()
    js, html, css = testi['cruscotto.js'], testi['index.html'], testi['cruscotto.css']
    for vietato in ('innerHTML', 'outerHTML', 'insertAdjacentHTML', 'document.write', 'eval(', 'new Function'):
        assert vietato not in js, vietato
    # la pagina c'e': disegna con createElement e textContent, e senza JavaScript lo dice
    assert 'createElement' in js and 'textContent' in js, 'cruscotto.js non disegna niente'
    assert '<noscript>Per vedere il cruscotto serve JavaScript.</noscript>' in html, html
    # nessun indirizzo fuori dal programma: solo la regola CSP e la lettura delle buste nominano
    # raw.githubusercontent.com (per il passo 2)
    senza_csp = re.sub(r'<meta http-equiv="Content-Security-Policy"[^>]*>', '', html)
    assert senza_csp != html, 'manca la regola CSP'
    for nome, testo in (('index.html', senza_csp), ('cruscotto.css', css)):
        for vietato in ('googleapis', 'http://', 'https://'):
            assert vietato not in testo, (nome, vietato)
    assert set(re.findall(r'https?://[\w.-]+', js)) == {'https://raw.githubusercontent.com'}, \
        re.findall(r'https?://[\w.-]+', js)
    with open(PROTOTIPO, encoding='utf-8') as f:
        titolo = re.search(r'<title>(.*?)</title>', f.read(), re.S).group(1).strip()
    # il messaggio dice solo dove: il titolo non si scrive nemmeno qui
    assert titolo, 'il prototipo non ha più il titolo: la prova non controlla niente'
    dentro = [nome for nome, testo in testi.items() if titolo in testo]
    assert not dentro, ('il titolo del prototipo è in', dentro)


def prova_pagina_prima_dello_script():
    """Quello che index.html dice da solo (passo 2): nessun indirizzo della pagina agli altri siti (referrer, scritto
    prima dei file, cosi' vale anche per loro), e il testo per i browser che non sanno leggere cruscotto.js: lui sta
    nella testa, senza defer, e lo nasconde prima che si veda (prove_cruscotto_online_browser.py)."""
    with open(os.path.join(PAGINA, 'index.html'), encoding='utf-8') as f:
        testa, corpo = f.read().split('</head>')
    assert -1 < testa.find('<meta name="referrer" content="no-referrer">') < testa.find('<link '), testa
    assert '<script src="cruscotto.js"></script>' in testa, testa
    assert re.search('<p [^>]*id="troppo-vecchio">%s</p>' % re.escape(TROPPO_VECCHIO), corpo), corpo


if __name__ == '__main__':
    for f in (prova_oggi_conta_come_il_riepilogo, prova_oggi_da_confermare_e_mezze, prova_niente_dati_personali,
              prova_vettori_python, prova_vettori_dal_generatore, prova_oggi_passa_il_controllo,
              prova_nomi_delle_strutture, prova_riepilogo_ha_id_stanza, prova_periodi, prova_giorni_dal_mese_scorso,
              prova_storico_di_lunedi_e_del_primo, prova_stanze_neutre, prova_somme, prova_incassi_direzione,
              prova_reparto_senza_incassi, prova_interventi, prova_struttura_vuota, prova_indirizzi,
              prova_dati_non_validi, prova_dati_rifatti_una_volta, prova_orari, prova_orari_chiusura,
              prova_prossimo_orario, prova_primo_del_giorno_dopo, prova_nessun_giorno_di_invio,
              prova_prossimo_nei_pacchetti, prova_fine_giornata_null, prova_stanze_salvate,
              prova_stanze_rilette_sotto_il_lucchetto, prova_stanze_salvate_rovinate, prova_pacchetto_controllato,
              prova_pagina_senza_html_dai_dati, prova_pagina_prima_dello_script):
        prova(f)
    for e in esiti:
        print('%-6s %s %s' % e)
    rotte = [e for e in esiti if e[0] != 'OK']
    print('\n%d prove totali, %d superate, %d da sistemare' % (len(esiti), len(esiti) - len(rotte), len(rotte)))
    shutil.rmtree(PROVVISORIA, ignore_errors=True)
    sys.exit(1 if rotte else 0)
