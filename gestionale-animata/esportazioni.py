# -*- coding: utf-8 -*-
"""Le esportazioni in Excel per giorno, settimana e mese, ciascuna in tre versioni: solo gli ambulatori, solo
la sala operatoria, oppure tutto insieme (dalla 1.12.3, richiesta di Giovanni: «esportazioni singole giornaliere,
settimanali e mensili rispettivamente di ambulatori e sale operatorie, e un'esportazione unica che accorpi tutto
per giorno, settimana e mese»).

Nove file, una pagina (menu Ambulatori → Esportazioni in Excel) e un indirizzo solo:
/esportazioni/<giorno|settimana|mese>/<ambulatori|sala|tutto>/<data>.xlsx. I fogli li scrivono le stesse
funzioni delle pagine (servizi.esporta_giorno, ambulatori.foglio_matrice, fogli_programmazione e i fogli della
sala), cosi' un'esportazione non puo' dire una cosa diversa dalla pagina. In «tutto insieme» ambulatori e sala
stanno in fogli separati, con il loro nome.

Dalla M1 («Fondamenta dei moduli») i fogli della settimana e del mese e il foglio «Per medico» arrivano con gli agganci
(agganci.py): le parti «ambulatori», «sala» e «per medico» le registra ambulatori.py (modulo Ambulatori e dashboard),
e qui non si importa nessun altro modulo. Il giorno è servizi.esporta_giorno (nucleo), con in fondo le parti «in
fondo». Senza una parte registrata (dalla M2, con il suo modulo spento) i suoi fogli non ci sono.

Cosa c'e' in ciascuno:
- giorno: il planning delle stanze (o delle sale) con l'elenco degli appuntamenti; tutto: due fogli di planning,
  Ambulatori e Sala operatoria, piu' l'elenco di tutto;
- settimana: la matrice per la direzione sanitaria; la sala con i chirurghi e gli interventi di ogni mattina e
  pomeriggio, piu' l'elenco degli interventi; tutto: i tre fogli insieme;
- mese: la programmazione e il calendario; la sala giorno per giorno, i turni dei chirurghi e l'elenco degli
  interventi; tutto: la programmazione, il calendario con la sala, e i fogli della sala.
In ogni file, in fondo, il foglio «Per medico» (1.12.5): quanti appuntamenti e quanti interventi ha ogni medico, giorno
per giorno, ambulatori e sala separati (ambulatori.attivita_per_medico e foglio_per_medico).
Gli elenchi della sala non hanno i dati dei pazienti (per quelli c'e' la lista operatoria del giorno); il planning
del giorno si', come sempre."""
import threading
from datetime import date, datetime, timedelta
from io import BytesIO

from flask import Blueprint, abort, render_template, request
from openpyxl import Workbook

import agganci
import calendario
import servizi
import accessi
from comune import data_da, scarica_excel, struttura_scelta

bp = Blueprint('esportazioni', __name__)
_fornitore = None
_lucchetto = threading.Lock()

PERIODI = (('giorno', 'Giorno'), ('settimana', 'Settimana'), ('mese', 'Mese'))
PARTI = (('ambulatori', 'Ambulatori'), ('sala', 'Sala operatoria'), ('tutto', 'Tutto insieme'))
PREFISSI = {'ambulatori': 'ambulatori', 'sala': 'sala-operatoria', 'tutto': 'ambulatori-e-sala'}
CONTENUTO = {
    ('giorno', 'ambulatori'): 'il planning delle stanze e l\'elenco degli appuntamenti',
    ('giorno', 'sala'): 'il planning delle sale e l\'elenco degli interventi',
    ('giorno', 'tutto'): 'ambulatori e sala in due fogli, più l\'elenco di tutto',
    ('settimana', 'ambulatori'): 'la matrice per la direzione sanitaria',
    ('settimana', 'sala'): 'chirurghi e interventi, mattina e pomeriggio, più l\'elenco degli interventi',
    ('settimana', 'tutto'): 'la matrice, la sala e gli interventi, in fogli separati',
    ('mese', 'ambulatori'): 'la programmazione per specialità e il calendario',
    ('mese', 'sala'): 'la sala giorno per giorno, i turni dei chirurghi e l\'elenco degli interventi',
    ('mese', 'tutto'): 'la programmazione, il calendario con la sala e i fogli della sala',
}


def collega(app, fornitore_sessione, lucchetto=None):
    global _fornitore, _lucchetto
    _fornitore = fornitore_sessione
    if lucchetto is not None:
        _lucchetto = lucchetto
    app.register_blueprint(bp)


def ses():
    return _fornitore()


def intervallo(periodo, g):
    """(primo, ultimo) giorno del periodo che contiene g."""
    if periodo == 'giorno':
        return g, g
    if periodo == 'settimana':
        lunedi = calendario.lunedi_di(g)
        return lunedi, lunedi + timedelta(days=6)
    primo = g.replace(day=1)
    return primo, (primo + timedelta(days=32)).replace(day=1) - timedelta(days=1)


def titolo_periodo(periodo, g):
    primo, ultimo = intervallo(periodo, g)
    if periodo == 'giorno':
        return servizi.etichetta_giorno(primo)
    if periodo == 'settimana':
        return 'settimana ' + servizi.titolo_periodo(primo, ultimo)
    return '%s %d' % (servizi.MESI[primo.month - 1], primo.year)


def nome_file(periodo, parte, g):
    primo, _ = intervallo(periodo, g)
    quando = primo.strftime('%Y-%m') if periodo == 'mese' else primo.isoformat()
    return '%s-%s-%s.xlsx' % (PREFISSI[parte], periodo, quando)


def libro(s, st, periodo, parte, g, adesso=None):
    """Il libro Excel di un'esportazione: un Workbook, oppure i byte del planning del giorno. Le parti (ambulatori,
    sala) e il foglio in fondo (per medico) le scrivono i moduli che le registrano (agganci.parti_esportazione)."""
    adesso = adesso or datetime.now()
    primo, ultimo = intervallo(periodo, g)
    # in «tutto insieme» i fogli della sala ci sono se la struttura ha sale, o interventi nel periodo (in sale spente)
    con_sala = parte == 'sala' or bool(servizi.sale_della(st)) or bool(servizi.interventi_periodo(s, st, primo, ultimo))
    # le parti di questo file, nell'ordine: sono anche quelle che conta il foglio «Per medico» (1.12.5)
    incluse = {'ambulatori': ['ambulatori'], 'sala': ['sala'],
               'tutto': ['ambulatori'] + (['sala'] if con_sala else [])}[parte]
    c = dict(s=s, st=st, periodo=periodo, parte=parte, g=g, primo=primo, ultimo=ultimo, adesso=adesso,
             titolo=titolo_periodo(periodo, g))
    parti = agganci.parti_esportazione()

    def in_fondo(wb_):
        for p in parti.values():
            if p['in_fondo']:
                p['scrivi'](wb_, c, incluse)
    if periodo == 'giorno':
        dati = BytesIO()
        # dagli altri PC (accessi.py, «Statistiche e report», predefinito del 22/11): importi solo con la Cassa, nomi,
        # telefoni ed email dei pazienti solo con Pazienti o Agenda; le colonne tolte, non vuote. Settimana e mese non
        # hanno né pazienti né importi
        servizi.esporta_giorno(s, g, st.id, dati, parte=parte, in_piu=in_fondo, con_cassa=accessi.puo('cassa'),
                               con_pazienti=accessi.puo('pazienti') or accessi.puo('agenda'))
        return dati
    wb = Workbook()
    for nome in incluse:
        p = parti.get(nome)
        if p is not None and not p['in_fondo']:
            p['scrivi'](wb, c)
    in_fondo(wb)
    wb.active = 0
    return wb


@bp.route('/esportazioni')
def pagina():
    s = ses()
    st, strutture = struttura_scelta(s)
    if st is None:
        return render_template('da_configurare.html'), 200
    g = data_da(request.args.get('data'), date.today())
    voci = []
    for periodo, nome_periodo in PERIODI:
        quando = titolo_periodo(periodo, g)
        voci.append({'periodo': periodo, 'nome': nome_periodo,
                     'quando': quando[len('settimana '):] if periodo == 'settimana' else quando,
                     'parti': [{'parte': parte, 'nome': nome_parte, 'contenuto': CONTENUTO[(periodo, parte)],
                                'file': nome_file(periodo, parte, g)} for parte, nome_parte in PARTI]})
    return render_template('esportazioni.html', st=st, sid=st.id, strutture=strutture, g=g, voci=voci,
                           ha_sale=bool(servizi.sale_della(st)), oggi=date.today(), sezione='esportazioni',
                           data_menu=g.isoformat())


@bp.route('/esportazioni/<periodo>/<parte>/<iso>.xlsx')
def scarica(periodo, parte, iso):
    if periodo not in dict(PERIODI) or parte not in dict(PARTI):
        abort(404)
    s = ses()
    st, _ = struttura_scelta(s)
    if st is None:
        return render_template('da_configurare.html'), 200
    g = data_da(iso, date.today())
    return scarica_excel(libro(s, st, periodo, parte, g), nome_file(periodo, parte, g))
