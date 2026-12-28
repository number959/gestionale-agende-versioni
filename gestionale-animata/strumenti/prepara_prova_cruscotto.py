# -*- coding: utf-8 -*-
"""Prepara la cartella per provare il cruscotto online su un PC, prima di accenderlo in clinica: il programma con dati
tutti inventati, accanto a quello installato e senza toccarlo (dati suoi, indirizzo suo). Ci scrive il database, «Avvia
la prova», «Ferma la prova» e il LEGGIMI. Il programma deve stare in CARTELLA/programma e il suo Python in
CARTELLA/python (il piano del passo 3 dice come). Si lancia dentro la cartella del programma:

    python strumenti/prepara_prova_cruscotto.py CARTELLA [--org ORGANIZZAZIONE] [--dal AAAA-MM-GG]"""
import argparse
import os
import random
import shutil
import sqlite3
import sys
import tempfile
from datetime import date, datetime, time, timedelta

QUI = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PORTA = 5090                                    # non 5000: lì risponde il gestionale vero
AVVIA = r"""@echo off
rem Il programma di prova del cruscotto: dati inventati, tutto in questa cartella.
rem Non tocca il gestionale installato: ha i suoi dati e il suo indirizzo (http://127.0.0.1:%(porta)d).
cd /d "%%~dp0"
set "LOCALAPPDATA=%%~dp0dati"
set "GESTIONALE_PORTA=%(porta)d"
start "" "%%~dp0python\Cruscotto di prova.exe" "%%~dp0programma\app.py"
echo.
echo   Il programma di prova si apre nel browser fra qualche secondo: http://127.0.0.1:%(porta)d
echo   Per chiuderlo: "Ferma la prova".
echo.
timeout /t 8 >nul
""" % {'porta': PORTA}
FERMA = r"""@echo off
rem Chiude solo il programma di prova, non il gestionale installato.
taskkill /F /T /IM "Cruscotto di prova.exe" >nul 2>&1
echo.
echo   Il programma di prova e' chiuso.
echo.
timeout /t 4 >nul
"""
LEGGIMI = """PROGRAMMA DI PROVA DEL CRUSCOTTO

È il Gestionale Agende con il cruscotto online, con dati tutti inventati: Centro Nord, Centro Sud e Poliambulatorio
Mare, due anni di appuntamenti. Sta tutto in questa cartella e non tocca il gestionale installato: ha i suoi dati
e il suo indirizzo, http://127.0.0.1:%d (quello vero è :5000).

Aprire      doppio clic su «Avvia la prova». Se il PC si riavvia, va riaperto a mano.
Chiudere    «Ferma la prova». Chiude solo questo, non il gestionale vero.
Togliere    «Ferma la prova», poi si cancella la cartella.

Le visite di prova si segnano da sole come arrivate e pagate, mezz'ora dopo mezz'ora: così sul telefono i numeri
cambiano durante la giornata senza che nessuno faccia la segreteria.

I collegamenti e il permesso di GitHub restano in questa cartella, protetti da Windows con il tuo utente.
""" % PORTA

MEDICI = (('Fintini', 'Aldo', 'Cardiologia', '#0087B4'), ('Esempietti', 'Rosa', 'Ortopedia', '#2E7D32'),
          ('Provolo', 'Ugo', 'Dermatologia', '#B35F16'), ('Testabianca', 'Lia', 'Oculistica', '#6A4FB6'),
          ('Fittizi', 'Piero', 'Ginecologia', '#B3261E'), ('Esempio', 'Ada', 'Endocrinologia', '#0F7C8C'))
VISITE = (('Visita cardiologica', 30, 9000), ('Visita ortopedica', 30, 10000), ('Ecografia', 30, 7000),
          ('Visita dermatologica', 30, 8000), ('Visita oculistica', 30, 8500), ('Elettrocardiogramma', 30, 4000),
          ('Artroscopia', 60, 120000))          # l'ultima solo in sala operatoria
COGNOMI = ('Bianchini', 'Verdolini', 'Nerucci', 'Azzurrini', 'Grigetti', 'Rosatelli', 'Violetti', 'Marroncini')
NOMI = ('Anna', 'Carlo', 'Dora', 'Elio', 'Gina', 'Ivo')
# nome, ambulatori, giorni aperti da lunedì, sala operatoria, crescita in un anno. Centro Nord apre anche la domenica
# mattina: la prova può cominciare un giorno qualsiasi
STRUTTURE = (('Centro Nord', 5, '1111111', True, 1.12), ('Centro Sud', 3, '1111100', False, .94),
             ('Poliambulatorio Mare', 4, '1111110', False, 1.3))
METODI = ('CONTANTI', 'POS', 'POS', 'POS', 'BONIFICO', 'ASSEGNO')

# Al posto della segreteria: a ogni invio il programma scrive un'impostazione del cruscotto, e questo automatismo, che
# sta solo nel database di prova, segna le visite finite come arrivate e pagate. Una su 200 la lascia indietro.
NON_SI_PAGA = """id % 20 = 0 OR id % 14 = 1
    OR risorsa_id IN (SELECT id FROM risorse WHERE tipo = 'SALA_OPERATORIA')"""
SEGNA = """UPDATE appuntamenti SET
    stato = CASE WHEN id %% 20 = 0 THEN 'NON_PRESENTATO' ELSE 'ARRIVATO' END, stato_il = inizio,
    arrivato_alle = CASE WHEN id %% 20 = 0 THEN NULL ELSE inizio END,
    pagato_cent = CASE WHEN %(no)s THEN pagato_cent
                       ELSE (SELECT tariffa_cent FROM prestazioni WHERE id = prestazione_id) END,
    pagamento = CASE WHEN %(no)s THEN pagamento
                     WHEN id %% 6 = 0 THEN 'CONTANTI' WHEN id %% 6 = 4 THEN 'BONIFICO' WHEN id %% 6 = 5 THEN 'ASSEGNO'
                     ELSE 'POS' END,
    pagato_il = CASE WHEN %(no)s THEN pagato_il
                     ELSE strftime('%%Y-%%m-%%d %%H:%%M:%%S.000000', inizio, '+20 minutes') END
  WHERE stato IN ('PRENOTATO', 'CONFERMATO') AND fine <= datetime('now', 'localtime') AND id %% 200""" % {
    'no': NON_SI_PAGA}


def database(percorso, org, dal):
    """Il database inventato: gli appuntamenti da dal a fra tre mesi."""
    os.environ['LOCALAPPDATA'] = tempfile.mkdtemp()     # import app non deve trovare un database vero
    sys.path.insert(0, QUI)
    import app  # noqa: F401  (carica tutte le tabelle)
    import calendario
    import modelli
    from modelli import Appuntamento, Operatore, Paziente, Prestazione, Risorsa, Struttura, Turno
    adesso, caso = datetime.now(), random.Random(12)
    oggi = adesso.date()
    Sessione = modelli.crea_sessione('sqlite:///' + percorso)
    s = Sessione()
    for st in s.query(Struttura):
        st.attiva = False                       # quelle con cui nasce il programma
    medici = [Operatore(cognome=c, nome=n, specialita=x, colore=k) for c, n, x, k in MEDICI]
    visite = [Prestazione(nome=n, durata_min=d, tariffa_cent=c) for n, d, c in VISITE]
    pazienti = [Paziente(cognome=c, nome=n) for c in COGNOMI for n in NOMI]
    strutture, sale, cresce, turni = [], set(), {}, []
    for nome, quanti, giorni, con_sala, _ in STRUTTURE:
        st = Struttura(nome=nome, attiva=True, ora_apertura=time(8), ora_chiusura=time(20), giorni_apertura=giorni,
                       chiusa_festivi=True, passo=30)
        st.risorse = [Risorsa(nome='Ambulatorio %d' % (i + 1), ordine=i) for i in range(quanti)]
        if con_sala:
            st.risorse.append(Risorsa(nome='Sala operatoria', tipo='SALA_OPERATORIA', ordine=9))
        strutture.append(st)
    s.add_all(medici + visite + pazienti + strutture)
    s.flush()
    for k, st in enumerate(strutture):
        for r in st.risorse:
            cresce[r.id] = STRUTTURE[k][4]
            if r.tipo == 'SALA_OPERATORIA':
                sale.add(r.id)
                turni += [Turno(operatore_id=medici[1].id, risorsa_id=r.id, giorno_settimana=g, ora_inizio=time(8),
                                ora_fine=time(14), valido_da=dal) for g in (1, 3)]
                continue
            for g in sorted(st.giorni_aperti):
                for pomeriggio in (0, 1):
                    if g > 4 and pomeriggio or caso.random() < (.12, .3)[pomeriggio]:
                        continue
                    turni.append(Turno(
                        operatore_id=medici[(r.ordine + g + pomeriggio + k * 2) % 6].id, risorsa_id=r.id,
                        giorno_settimana=g, ora_inizio=time((8, 14)[pomeriggio]), ora_fine=time((14, 20)[pomeriggio]),
                        valido_da=dal))
    s.add_all(turni)
    s.flush()
    for g in (dal + timedelta(days=i) for i in range((oggi - dal).days + 91)):
        if calendario.festivo(g):
            continue
        lontano = (g - oggi).days
        mese = (.5 if g.month == 8 else 1) * (1 if lontano < 21 else max(.12, .75 - (lontano - 20) * .05))
        for t in turni:
            if t.giorno_settimana != g.weekday():
                continue
            in_sala = t.risorsa_id in sale
            durata = timedelta(minutes=90 if in_sala else 30)
            pieno = (.7 if in_sala else .62 + .2 * caso.random()) * mese * cresce[t.risorsa_id] ** (lontano / 365)
            inizio = datetime.combine(g, t.ora_inizio)
            while inizio + durata <= datetime.combine(g, t.ora_fine):
                if caso.random() < pieno:
                    visita = visite[-1] if in_sala else caso.choice(visite[:-1])
                    s.add(_appuntamento(Appuntamento, t, inizio, inizio + durata, visita, caso.choice(pazienti).id,
                                        adesso, in_sala, caso))
                inizio += durata
    modelli.scrivi_impostazione(s, 'cruscotto_org', org)
    s.commit()
    s.close()
    Sessione.motore.dispose()
    with sqlite3.connect(percorso) as c:
        for quando in ('INSERT', 'UPDATE'):
            c.execute("CREATE TRIGGER prova_segreteria_%s AFTER %s ON impostazioni WHEN NEW.chiave LIKE 'cruscotto_%%' "
                      "BEGIN %s; END" % (quando.lower(), quando, SEGNA))
    c.close()


def _appuntamento(Appuntamento, turno, inizio, fine, visita, paziente, adesso, in_sala, caso):
    x = caso.random()
    if fine <= adesso:
        stato = 'NON_PRESENTATO' if x < .05 else 'DISDETTO' if x < .11 else 'CONFERMATO' if x < .115 else 'ARRIVATO'
    else:
        stato = 'DISDETTO' if x < .05 else 'ARRIVATO' if inizio <= adesso else 'CONFERMATO' if x < .65 else 'PRENOTATO'
    a = Appuntamento(risorsa_id=turno.risorsa_id, operatore_id=turno.operatore_id, paziente_id=paziente,
                     prestazione_id=visita.id, inizio=inizio, fine=fine, stato=stato,
                     creato_il=inizio - timedelta(days=9), stato_il=inizio)
    if stato == 'ARRIVATO':
        a.arrivato_alle = inizio
        if not in_sala and caso.random() < .93:
            a.pagato_cent, a.pagamento = visita.tariffa_cent, caso.choice(METODI)
            a.pagato_il = inizio + timedelta(minutes=20)
    return a


def prepara(cartella, org='', dal=None):
    dati = os.path.join(cartella, 'dati', 'GestionaleAgende')
    if os.path.exists(dati):
        raise SystemExit('In %s la prova c\'è già: non la tocco.' % cartella)
    os.makedirs(dati)
    if dal is None:                             # la pagina mostra 26 mesi
        mesi = date.today().year * 12 + date.today().month - 1 - 26
        dal = date(mesi // 12, mesi % 12 + 1, 1)
    database(os.path.join(dati, 'agende.db'), org, dal)
    for nome, testo, codifica in (('Avvia la prova.bat', AVVIA, 'ascii'), ('Ferma la prova.bat', FERMA, 'ascii'),
                                  ('LEGGIMI.txt', LEGGIMI, 'utf-8-sig')):
        with open(os.path.join(cartella, nome), 'w', encoding=codifica, newline='\r\n') as f:
            f.write(testo)
    senza_finestra = os.path.join(cartella, 'python', 'pythonw.exe')
    if os.path.exists(senza_finestra):          # con un nome suo: «Ferma la prova» chiude solo questo
        shutil.copyfile(senza_finestra, os.path.join(cartella, 'python', 'Cruscotto di prova.exe'))


if __name__ == '__main__':
    scelte = argparse.ArgumentParser(usage=__doc__)
    scelte.add_argument('cartella')
    scelte.add_argument('--org', default='')
    scelte.add_argument('--dal', type=date.fromisoformat)
    scelte = scelte.parse_args()
    prepara(os.path.abspath(scelte.cartella), scelte.org, scelte.dal)
    print('Prova pronta in %s' % os.path.abspath(scelte.cartella))
