# -*- coding: utf-8 -*-
"""Prove del cruscotto online (cruscotto_online.py), passo 1: la lista chiusa
dei numeri e il pacchetto «oggi».

- il pacchetto «oggi» conta come il riepilogo del periodo (i cinque stati) e
  prende da confermare e mezze giornate dal riepilogo live;
- nel pacchetto nessun dato personale: paziente, medico e stanza «trappola»;
- controlla_pacchetto sui vettori di strumenti/cruscotto_vettori.json (gli
  stessi che prova la pagina) e sul pacchetto vero.

Nomi inventati; le date sono fisse (venerdi 11 dicembre 2026, alle 15)."""
import json
import logging
import os
import shutil
import sys
import tempfile
import traceback
from datetime import date, datetime, time, timedelta

CARTELLA = os.path.dirname(os.path.abspath(__file__))
PROVVISORIA = tempfile.mkdtemp(prefix='prove_cruscotto_online_')
os.environ['LOCALAPPDATA'] = os.path.join(PROVVISORIA, 'localappdata')
sys.path.insert(0, CARTELLA)
logging.getLogger().setLevel(logging.CRITICAL)

import app as A  # noqa: E402
import ambulatori  # noqa: E402
import cruscotto_online as CO  # noqa: E402
import live  # noqa: E402
from modelli import crea_sessione, Struttura, Risorsa, Operatore, Paziente, Turno, Appuntamento  # noqa: E402
from sqlalchemy import select  # noqa: E402

A.app.config['TESTING'] = True
esiti, _n = [], [0]
SOLO = [x for x in os.environ.get('PROVE_SOLO', '').split(',') if x]
OGGI = date(2026, 12, 11)                     # venerdi
ADESSO = datetime.combine(OGGI, time(15))     # la mattina e' gia' passata
LUNEDI = OGGI + timedelta(days=3)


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


def mondo():
    """Un database nuovo; (sessione, Centro Nord).
    - Centro Nord, da lunedi a sabato 8-20: Ambulatorio 1 (Fintini il venerdi
      mattina), Sala Trappola (Fittizi il lunedi pomeriggio), una sala operatoria;
    - Centro Sud, attiva e senza stanze; Poliambulatorio Mare, non piu' attiva;
    - oggi, in Ambulatorio 1: una visita fatta alle 9, una non presentata alle
      9:30, una disdetta alle 10, una da fare alle 16; in Sala Trappola la
      paziente Trappola Fittizia alle 11, senza esito; in sala operatoria un
      intervento, che non conta fra gli appuntamenti;
    - lunedi 14, il prossimo giorno con appuntamenti: in Sala Trappola due
      prenotati e un confermato."""
    _n[0] += 1
    s = crea_sessione('sqlite:///' + os.path.join(PROVVISORIA, 'db_%d.db' % _n[0]))()
    nord = Struttura(nome='Centro Nord')
    s.add_all([nord, Struttura(nome='Centro Sud'), Struttura(nome='Poliambulatorio Mare', attiva=False)])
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

    def visita(r, medico, giorno, ora, stato, durata=30):
        inizio = datetime.combine(giorno, ora)
        s.add(Appuntamento(risorsa_id=r.id, operatore_id=medico.id, paziente_id=paziente.id, inizio=inizio,
                           fine=inizio + timedelta(minutes=durata), stato=stato, note='Trappola Fittizia'))

    visita(amb, fintini, OGGI, time(9), 'ARRIVATO')
    visita(amb, fintini, OGGI, time(9, 30), 'NON_PRESENTATO')
    visita(amb, fintini, OGGI, time(10), 'DISDETTO')
    visita(trappola, fittizi, OGGI, time(11), 'PRENOTATO')
    visita(amb, fintini, OGGI, time(16), 'PRENOTATO')
    visita(sala, fittizi, OGGI, time(9), 'ARRIVATO', durata=120)
    visita(trappola, fittizi, LUNEDI, time(14, 30), 'PRENOTATO')
    visita(trappola, fittizi, LUNEDI, time(15), 'PRENOTATO')
    visita(trappola, fittizi, LUNEDI, time(15, 30), 'CONFERMATO')
    s.commit()
    return s, nord


def prova_oggi_conta_come_il_riepilogo():
    s, nord = mondo()
    attesi = {'totale': 5, 'fatti': 1, 'non_presentati': 1, 'disdetti': 1, 'da_segnare': 1, 'da_fare': 1}
    x = CO.pacchetto_oggi(s, ADESSO)['strutture'][0]
    assert x['appuntamenti'] == attesi, x
    assert CO.stati_da(ambulatori.riepilogo_periodo(s, nord, OGGI, OGGI, ADESSO)['totale']) == attesi
    s.close()


def prova_oggi_da_confermare_e_mezze():
    s, nord = mondo()
    x = CO.pacchetto_oggi(s, ADESSO)['strutture'][0]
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
    x = CO.pacchetto_oggi(s, ADESSO)['strutture'][0]
    assert x['da_confermare'] == {'giorno': '2026-12-12', 'numero': 0}, x
    s.close()


def prova_niente_dati_personali():
    s, nord = mondo()
    testo = json.dumps(CO.pacchetto_oggi(s, ADESSO))
    assert 'Sala Trappola' in json.dumps(live.riepilogo(s, nord, ADESSO))     # la trappola c'e' davvero
    for vietato in ('Trappola', 'Fittizi', '3330000000'):
        assert vietato not in testo, (vietato, testo)
    s.close()


def prova_vettori_python():
    with open(os.path.join(CARTELLA, 'strumenti', 'cruscotto_vettori.json'), encoding='utf-8') as f:
        vettori = json.load(f)
    sbagliati = ['%s: %s' % (v['nome'], CO.controlla_pacchetto(v['pacchetto']) or 'nessun errore')
                 for v in vettori if (CO.controlla_pacchetto(v['pacchetto']) == []) != v['valido']]
    assert not sbagliati, sbagliati
    # mai un'eccezione anche con quello che il JSON non sa scrivere: una chiave che e' un numero di 5000 cifre
    assert CO.controlla_pacchetto({**vettori[0]['pacchetto'], 10 ** 5000: 0}) != []
    return '%d vettori, %d buoni' % (len(vettori), sum(1 for v in vettori if v['valido']))


def prova_oggi_passa_il_controllo():
    s, nord = mondo()
    p = CO.pacchetto_oggi(s, ADESSO)
    assert CO.controlla_pacchetto(p) == [], CO.controlla_pacchetto(p)
    # le strutture attive in ordine di id; Centro Sud, senza stanze, tutta a zero e senza un prossimo giorno con
    # appuntamenti (live direbbe domani)
    assert [x['nome'] for x in p['strutture']] == ['Centro Nord', 'Centro Sud'], p
    assert p['creato'] == '2026-12-11T15:00' and {x['giorno'] for x in p['strutture']} == {'2026-12-11'}, p
    sud = p['strutture'][1]
    assert sud['appuntamenti'] == dict.fromkeys(('totale',) + CO.STATI, 0), sud
    assert sud['mezze_prossime'] == {'totale': 0, 'libere': 0}, sud
    assert sud['da_confermare'] == {'giorno': None, 'numero': 0}, sud
    # Configura salva anche un tab o un carattere di controllo nel nome: nel pacchetto diventano spazi, e un nome
    # fatto solo di quelli diventa «Struttura N»; uno di piu' di 80 caratteri (Configura no, ma il database lo tiene)
    # si taglia
    st = s.scalars(select(Struttura).where(Struttura.nome == 'Centro Sud')).one()
    for nome, atteso in (('Centro\tSud\x85', 'Centro Sud'), ('\x01', 'Struttura %d' % st.id), ('x' * 81, 'x' * 80)):
        st.nome = nome
        p = CO.pacchetto_oggi(s, ADESSO)
        assert CO.controlla_pacchetto(p) == [] and p['strutture'][1]['nome'] == atteso, (nome, p)
    s.close()


if __name__ == '__main__':
    for f in (prova_oggi_conta_come_il_riepilogo, prova_oggi_da_confermare_e_mezze, prova_niente_dati_personali,
              prova_vettori_python, prova_oggi_passa_il_controllo):
        prova(f)
    for e in esiti:
        print('%-6s %s %s' % e)
    rotte = [e for e in esiti if e[0] != 'OK']
    print('\n%d prove totali, %d superate, %d da sistemare' % (len(esiti), len(esiti) - len(rotte), len(rotte)))
    shutil.rmtree(PROVVISORIA, ignore_errors=True)
    sys.exit(1 if rotte else 0)
