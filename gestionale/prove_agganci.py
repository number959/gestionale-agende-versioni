# -*- coding: utf-8 -*-
"""Gli agganci dei moduli (M1, «Fondamenta dei moduli», secondo passo, 28/11/2026): il programma fa le stesse cose di
prima, anche se adesso le notifiche della campanella e le parti delle esportazioni le registrano i moduli (agganci.py).

Come prove_110.py con le funzioni della 1.9.1, qui sotto ci sono le funzioni di prima copiate ferme (dal commit d3fc35f,
il programma prima della M1): la raccolta delle notifiche (segreteria.notifiche_di), la tabella delle aree delle notifiche
(accessi.AREA_NOTIFICHE), il libro delle esportazioni (esportazioni.libro, con i suoi aiuti) e, dalla revisione della M1,
il popup dell'aggiornamento (aggiornamenti.popup_aggiornamento, che riconosceva la dashboard dal nome «live.»). Con git e
quel commit, la prova controlla che le copie siano fedeli, e che le funzioni spostate nel nucleo (gli interventi e le
sale in servizi.py, le voci della checklist in modelli.py, il titolo del periodo, i nomi dei giorni e dei mesi in
calendario.py) siano le stesse di prima, nome per nome.

Le copie non si cambiano per far passare la prova. Un passo che cambia apposta una notifica o un foglio (la M6 aggiunge
alle notifiche un campo con il testo senza il nome) fa così:
- un campo NUOVO di una notifica si scrive in CAMPI_NUOVI, con il passo e il perché: il confronto lo toglie dalle
  notifiche di oggi (e controlla che nelle copie ferme non ci sia, così non nasconde un campo di prima cambiato);
- una PARTE nuova della campanella (il cruscotto online, 1.12.11) si scrive in PARTI_NUOVE con le sue chiavi: le aree
  delle altre si confrontano senza di lei, le sue con quelle scritte lì;
- un campo di prima che cambia valore, o un foglio delle esportazioni che cambia apposta: quel passo chiude il confronto
  con d3fc35f e lo rifà con il suo commit di partenza (COMMIT_DI_PRIMA e le copie prese da lì), e lo scrive in
  piano/ESECUZIONE.md con il cambiamento voluto (come fa confronta_rami.py con cambiamenti_approvati.txt).

- le notifiche: sui dati di prova di demo.py (strumenti/dati_prova.py), in tanti momenti inventati (giorni prima e dopo,
  la mezzanotte, le 18 della fine giornata), per ogni struttura e senza, con e senza le notifiche di backup,
  aggiornamenti e autoriparazione (e con l'autoriparazione che si rompe): le notifiche di oggi uguali a quelle della
  funzione di prima, nello stesso ordine, campo per campo; la pagina /notifiche.json con l'orologio fermo uguale; le aree
  delle notifiche (quelle che legge accessi.py dalle parti registrate) uguali alla tabella di prima; ogni parte fa solo
  notifiche con le sue chiavi;
- le esportazioni: i nove file (giorno, settimana e mese × ambulatori, sala, tutto insieme) per ogni struttura, in più
  settimane e mesi, uguali a quelli del libro di prima cella per cella (valore, formato, carattere, fondo, bordi,
  allineamento), con celle unite, larghezze, altezze, impostazioni di stampa e nomi dei fogli;
- le regole di agganci.py (un nome di un modulo solo, chiavi che non si pestano, un posto solo nella campanella, una
  parte delle esportazioni solo in un posto della pagina o in fondo);
- ogni parte della campanella chiama per nome la funzione del suo file (chi la sostituisce cambia la campanella, come
  quando le chiamava tutte segreteria.notifiche_di);
- il popup dell'aggiornamento e il database del programma (comune.registra_database) come prima.
Ogni confronto ha il suo gemello: con le parti in un altro ordine, una parte in meno o una che cambia una cella (anche
solo il carattere), il confronto se ne accorge. Dati inventati.

    python prove_agganci.py
    PROVE_SOLO=a_notifiche python prove_agganci.py
"""
import ast
import inspect
import json
import logging
import os
import shutil
import subprocess
import sys
import tempfile
import traceback
from datetime import date, datetime, time, timedelta
from io import BytesIO

from prove_dove import dove

CARTELLA = os.path.dirname(os.path.abspath(__file__))
PROVVISORIA = tempfile.mkdtemp(prefix='prove_agganci_')
os.environ['LOCALAPPDATA'] = os.path.join(PROVVISORIA, 'localappdata')
sys.path.insert(0, CARTELLA)
sys.path.insert(0, os.path.join(CARTELLA, 'strumenti'))
logging.getLogger().setLevel(logging.CRITICAL)

from flask import url_for  # noqa: E402
from openpyxl import Workbook, load_workbook  # noqa: E402
from sqlalchemy import select  # noqa: E402

import app as A  # noqa: E402
import accessi  # noqa: E402
import agganci  # noqa: E402
import ambulatori  # noqa: E402
import autoripara  # noqa: E402
import aggiornamenti  # noqa: E402
import backup  # noqa: E402
import comune  # noqa: E402
import cruscotto_invio  # noqa: E402
import dati_prova  # noqa: E402
import esportazioni  # noqa: E402
import calendario  # noqa: E402
import invii  # noqa: E402
import pazienti  # noqa: E402
import sala  # noqa: E402
import segreteria  # noqa: E402
import servizi  # noqa: E402
import viste  # noqa: E402
from comune import giorno_breve, json_sicuro  # noqa: E402
from modelli import Attivita, Risorsa, Struttura  # noqa: E402
from segreteria import aperti_del_giorno, appunti_aperti, giorni_da_chiudere  # noqa: E402

A.app.config['TESTING'] = True
COMMIT_DI_PRIMA = 'd3fc35f'         # il programma prima della M1 (le copie ferme vengono da lì)
OGGI = date(2026, 12, 1)            # un martedì: i dati di prova si fanno intorno a questo giorno
esiti, _area = [], ['']
SOLO = [x for x in os.environ.get('PROVE_SOLO', '').split(',') if x]


def area(nome):
    _area[0] = nome


def prova(nome, f):
    if SOLO and f.__name__ not in SOLO:
        return
    try:
        esiti.append(('OK', _area[0], nome, f() or ''))
    except AssertionError as e:
        esiti.append(('ROTTO', _area[0], nome, '%s · %s' % (dove(e), str(e)[:1200] or 'asserzione fallita')))
    except Exception:
        esiti.append(('ERRORE', _area[0], nome, traceback.format_exc().strip().splitlines()[-1]))


# I campi nuovi delle notifiche, aggiunti apposta da un passo dopo la M1 (vedi sopra): {campo: 'passo: perché'}. Vuoto
# fino alla M6.
CAMPI_NUOVI = {}
# Le parti della campanella nate dopo le copie ferme (vedi sopra): {nome: le sue chiavi}
PARTI_NUOVE = {'cruscotto online': (('cruscotto-', 'sistema', None),)}       # 1.12.11 (cruscotto_invio.py)

# ============================================================== le copie ferme (d3fc35f)
# segreteria.notifiche_di com'era prima della M1: tutte le notifiche in una funzione sola. Copiata e non cambiata.
def notifiche_di(s, struttura_id, adesso=None):
    """Le notifiche a scomparsa: cose da fare scadute, conferme del prossimo
    giorno, giornate da chiudere, backup. Ognuna ha una chiave che cambia
    quando cambia il contenuto: chiusa una volta, ricompare solo se c'e'
    qualcosa di nuovo."""
    adesso = adesso or datetime.now()
    oggi = adesso.date()
    uscita = []
    for x in s.scalars(select(Attivita).where(Attivita.fatto_il == None, Attivita.per_il <= oggi)
                       .order_by(Attivita.per_il, Attivita.id).limit(5)):
        chi = x.paziente.etichetta if x.paziente else ''
        uscita.append({
            'chiave': 'cosa-%d-%s' % (x.id, x.per_il.isoformat()),
            'titolo': 'Da fare' + (' (dal %s)' % x.per_il.strftime('%d/%m') if x.per_il < oggi else ''),
            'testo': x.testo + (' — %s' % chi if chi else ''),
            'link': url_for('pazienti.scheda', pid=x.paziente_id) if x.paziente_id else url_for('segreteria.cose_da_fare'),
            'azioni': [{'etichetta': 'Fatto', 'url': url_for('segreteria.cosa_fatta', xid=x.id, azione='fatto')},
                       {'etichetta': 'Domani', 'url': url_for('segreteria.cosa_fatta', xid=x.id, azione='rimanda')}],
            'livello': 'normale'})
    vicini = [x for x in appunti_aperti(s, struttura_id) if x.giorno and x.giorno <= oggi + timedelta(days=1)]
    if vicini:
        passati = [x for x in vicini if x.giorno < oggi]
        uscita.append({
            'chiave': 'appunti-%s-%s' % (oggi.isoformat(), '-'.join(str(x.id) for x in vicini[:20])),
            'titolo': 'Da confermare',
            'testo': '%d appunt%s da confermare fino a domani%s.' % (
                len(vicini), 'o' if len(vicini) == 1 else 'i',
                (' (%d dei giorni scorsi)' % len(passati)) if passati else ''),
            'link': url_for('segreteria.da_confermare'), 'azioni': [], 'livello': 'normale'})
    if struttura_id:
        prossimo = servizi.prossimo_giorno_con_appuntamenti(s, oggi, struttura_id)
        if prossimo and prossimo > oggi:
            da_confermare = len(servizi.elenco_giorno(s, prossimo, struttura_id, ('PRENOTATO',)))
            if da_confermare:
                uscita.append({
                    'chiave': 'conferme-%s-%d' % (prossimo.isoformat(), da_confermare),
                    'titolo': 'Conferme',
                    'testo': '%s: %d appuntament%s da confermare.' % (
                        giorno_breve(prossimo).capitalize(), da_confermare, 'o' if da_confermare == 1 else 'i'),
                    'link': url_for('viste.conferme', data=prossimo.isoformat(), struttura=struttura_id),
                    'azioni': [], 'livello': 'normale'})
        arretrati = giorni_da_chiudere(s, struttura_id, adesso)
        if arretrati:
            primo = min(arretrati)
            n = sum(arretrati.values())
            uscita.append({
                'chiave': 'chiudere-%s-%d' % (oggi.isoformat(), n),
                'titolo': 'Giornate da chiudere',
                'testo': '%d appuntament%s dei giorni scorsi ancora da segnare arrivat%s o non presentat%s.' % (
                    n, 'o' if n == 1 else 'i', 'o' if n == 1 else 'i', 'o' if n == 1 else 'i'),
                'link': url_for('segreteria.chiusura', iso=primo.isoformat(), struttura=struttura_id),
                'azioni': [], 'livello': 'normale'})
        if adesso.hour >= 18:
            aperti = aperti_del_giorno(s, oggi, struttura_id, adesso)
            if aperti:
                uscita.append({
                    'chiave': 'chiudi-oggi-%s-%d' % (oggi.isoformat(), len(aperti)),
                    'titolo': 'Fine giornata',
                    'testo': '%d appuntament%s di oggi da chiudere.' % (len(aperti), 'o' if len(aperti) == 1 else 'i'),
                    'link': url_for('segreteria.chiusura', iso=oggi.isoformat(), struttura=struttura_id),
                    'azioni': [], 'livello': 'normale'})
    if struttura_id:
        uscita += sala.notifiche(s, struttura_id, adesso)
    import invii
    uscita += invii.notifiche(s, adesso)
    import aggiornamenti
    uscita += aggiornamenti.notifiche(s, adesso)
    allarme = backup.allarme(adesso)
    if allarme:
        uscita.append({'chiave': 'backup-%s' % oggi.isoformat(), 'titolo': 'Backup', 'testo': allarme,
                       'link': url_for('viste.impostazioni'), 'azioni': [], 'livello': 'errore'})
    # 1.11: quello che il programma ha riparato da solo, e i problemi di adesso
    try:
        import autoripara
        uscita += autoripara.notifiche(adesso, url_for('autoriparazione'))
    except Exception:
        logging.exception('notifiche dell\'autoriparazione')
    return uscita


# accessi.AREA_NOTIFICHE com'era prima della M1 (con SISTEMA = 'sistema')
SISTEMA = 'sistema'
AREA_NOTIFICHE = (('cosa-', 'segreteria', 'segreteria.cose_da_fare'), ('appunti-', 'segreteria', None),
                  ('conferme-', 'segreteria', None), ('chiudere-', 'segreteria', None),
                  ('chiudi-oggi-', 'segreteria', None), ('checklist-', 'sala', None), ('letti-', 'sala', None),
                  ('invii-errore-', 'comunicazioni', None), ('novita-', 'guida', None),
                  ('aggiornamenti-', SISTEMA, None), ('aggiornamento-', SISTEMA, None), ('backup-', SISTEMA, None),
                  ('autoripara-', SISTEMA, None))


# esportazioni.libro com'era prima della M1, con i suoi aiuti (_nuovo_foglio, titolo_periodo, intervallo): i fogli li
# chiedeva tutti ad ambulatori.py. Copiati e non cambiati; girano in uno spazio loro (_ESPORTAZIONI_DI_PRIMA), dove
# «ambulatori» è il file di oggi (che ha ancora tutti quei nomi).
ESPORTAZIONI_DI_PRIMA = r'''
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
        return 'settimana ' + ambulatori.titolo_periodo(primo, ultimo)
    return '%s %d' % (servizi.MESI[primo.month - 1], primo.year)


def _nuovo_foglio(wb):
    """Il primo foglio vuoto del libro appena creato, poi uno nuovo per volta."""
    ws = wb.active
    if len(wb.worksheets) == 1 and ws.max_row == 1 and ws['A1'].value is None and ws.title == 'Sheet':
        return ws
    return wb.create_sheet()


def libro(s, st, periodo, parte, g, adesso=None):
    """Il libro Excel di un'esportazione: un Workbook, oppure i byte del planning del giorno."""
    adesso = adesso or datetime.now()
    primo, ultimo = intervallo(periodo, g)
    # in «tutto insieme» i fogli della sala ci sono se la struttura ha sale, o interventi nel periodo (in sale spente)
    con_sala = parte == 'sala' or bool(ambulatori.sale_della(st)) or bool(ambulatori.interventi_periodo(s, st, primo, ultimo))
    # in ogni file anche il foglio «Per medico»: appuntamenti e interventi di ogni medico, giorno per giorno (1.12.5)
    parti_medico = {'ambulatori': ['amb'], 'sala': ['sala'], 'tutto': ['amb'] + (['sala'] if con_sala else [])}[parte]

    def per_medico(wb_):
        ambulatori.foglio_per_medico(wb_.create_sheet(), st, ambulatori.attivita_per_medico(s, st, primo, ultimo),
                                     parti_medico, titolo_periodo(periodo, g), adesso)
    if periodo == 'giorno':
        dati = BytesIO()
        # dagli altri PC (accessi.py, «Statistiche e report», predefinito del 22/11): importi solo con la Cassa, nomi,
        # telefoni ed email dei pazienti solo con Pazienti o Agenda; le colonne tolte, non vuote. Settimana e mese non
        # hanno né pazienti né importi
        servizi.esporta_giorno(s, g, st.id, dati, parte=parte, in_piu=per_medico, con_cassa=accessi.puo('cassa'),
                               con_pazienti=accessi.puo('pazienti') or accessi.puo('agenda'))
        return dati
    wb = Workbook()
    if periodo == 'settimana':
        vista = ambulatori.matrice(s, primo, st)
        if parte in ('ambulatori', 'tutto'):
            ws = ambulatori.foglio_matrice(_nuovo_foglio(wb), st, vista, adesso)
            if parte == 'tutto':
                ws.title = 'Ambulatori'
        if parte in ('sala', 'tutto') and con_sala:
            ambulatori.foglio_sala_settimana(_nuovo_foglio(wb), st, vista, adesso)
            ambulatori.foglio_interventi(_nuovo_foglio(wb), st, ambulatori.interventi_periodo(s, st, primo, ultimo),
                                         titolo_periodo(periodo, g))
    else:
        vista = ambulatori.programmazione(s, primo.year, primo.month, st)
        if parte in ('ambulatori', 'tutto'):
            ambulatori.fogli_programmazione(wb, st, vista, adesso, con_sala=(parte == 'tutto'))
        if parte in ('sala', 'tutto') and con_sala:
            ambulatori.foglio_sala_mese(_nuovo_foglio(wb), st, ambulatori.sala_del_mese(s, st, primo, ultimo), adesso)
            ambulatori.foglio_turni_sala(_nuovo_foglio(wb), st, vista, adesso)
            ambulatori.foglio_interventi(_nuovo_foglio(wb), st, ambulatori.interventi_periodo(s, st, primo, ultimo),
                                         titolo_periodo(periodo, g))
    per_medico(wb)
    wb.active = 0
    return wb
'''
_ESPORTAZIONI_DI_PRIMA = {'ambulatori': ambulatori, 'servizi': servizi, 'accessi': accessi,
                          'calendario': esportazioni.calendario, 'Workbook': Workbook, 'BytesIO': BytesIO,
                          'datetime': datetime, 'timedelta': timedelta}
exec(compile(ESPORTAZIONI_DI_PRIMA, 'prove_agganci.py (esportazioni di prima)', 'exec'), _ESPORTAZIONI_DI_PRIMA)
libro_di_prima = _ESPORTAZIONI_DI_PRIMA['libro']


# aggiornamenti.popup_aggiornamento com'era prima della M1 (riconosceva la dashboard dal nome delle sue pagine, «live.»,
# e così il nucleo conosceva Ambulatori e dashboard); gira con i nomi di aggiornamenti.py di adesso
POPUP_DI_PRIMA = r'''
def popup_aggiornamento(s, endpoint, adesso=None):
    """Il popup «E' disponibile un aggiornamento» con «Clicca qui per installare» (1.12.6, richiesta di Giovanni).
    Solo nel programma installato con il Setup (altrove «Aggiorna adesso» non si puo'), con una versione piu' nuova
    gia' scaricata e integra, non mentre parte, non nella dashboard (anche quella vista dagli altri PC), nelle stampe e
    nella pagina degli aggiornamenti; «Piu' tardi» lo rimanda di ORE_RIMANDO ore. None se non va mostrato."""
    adesso = adesso or datetime.now()
    if not endpoint or endpoint.startswith(('live.', 'aggiornamenti.', 'static', 'guida.')) or 'stampa' in endpoint:
        return None
    if not installato():
        return None
    vista = dict(stato)
    m, pronto = vista['disponibile'], vista['pronto']
    if not m or not pronto or vista.get('partito') or vista.get('in_corso') \
            or novita.confronta(m['versione'], VERSIONE) <= 0 or not os.path.exists(pronto):
        return None
    versione, _, quando = leggi_impostazione(s, CHIAVE_RIMANDO, '').partition('|')
    if versione == m['versione']:
        try:
            if adesso - datetime.fromisoformat(quando) < timedelta(hours=ORE_RIMANDO):
                return None
        except ValueError:
            pass
    voci = [x for v in novita_del_manifesto(m) for x in v.get('voci', [])]
    return {'versione': m['versione'], 'novita': [x.get('titolo', '') for x in voci[:4] if x.get('titolo')],
            'altre': max(0, len(voci) - 4)}
'''


def popup_di_prima(s, endpoint, adesso=None):
    spazio = dict(vars(aggiornamenti))         # i nomi di aggiornamenti.py di adesso (anche quelli sostituiti dalla prova)
    exec(compile(POPUP_DI_PRIMA, 'prove_agganci.py (popup di prima)', 'exec'), spazio)
    return spazio['popup_aggiornamento'](s, endpoint, adesso)


# ============================================================== il confronto con git
def _sorgente_di_prima(file):
    """Il file com'era al commit di prima (None senza git o senza quel commit)."""
    radice = os.path.dirname(CARTELLA)
    try:
        r = subprocess.run(['git', 'show', '%s:%s/%s' % (COMMIT_DI_PRIMA, os.path.basename(CARTELLA), file)],
                           cwd=radice, capture_output=True, timeout=30)
    except (OSError, subprocess.SubprocessError):
        return None
    return r.stdout.decode('utf-8') if r.returncode == 0 else None


def _funzioni(sorgente):
    return {n.name: n for n in ast.parse(sorgente).body if isinstance(n, (ast.FunctionDef, ast.ClassDef))}


def _impronta(nodo, rinomina=None, senza_modulo=()):
    """La forma di una funzione: senza docstring e senza commenti, con il nome «f», i nomi di rinomina cambiati e
    «modulo.nome» scritto «nome» per i moduli di senza_modulo (una funzione spostata dentro quel modulo)."""
    rinomina = rinomina or {}
    nodo = ast.parse(ast.unparse(nodo)).body[0]
    if nodo.body and isinstance(nodo.body[0], ast.Expr) and isinstance(getattr(nodo.body[0], 'value', None), ast.Constant):
        nodo.body = nodo.body[1:]
    nodo.name = 'f'

    class Rinomina(ast.NodeTransformer):
        def visit_Attribute(self, n):
            self.generic_visit(n)
            if isinstance(n.value, ast.Name) and n.value.id in senza_modulo:
                return ast.copy_location(ast.Name(id=rinomina.get(n.attr, n.attr), ctx=n.ctx), n)
            return n

        def visit_Name(self, n):
            n.id = rinomina.get(n.id, n.id)
            return n
    return ast.dump(Rinomina().visit(nodo), annotate_fields=False)


def a_copie_fedeli():
    """Le copie ferme qui sopra sono quelle del commit di prima (d3fc35f), e le funzioni spostate nel nucleo sono le
    stesse di prima, nome per nome: sala.interventi e sala.ha_sale in servizi.py, ambulatori.sale_della,
    interventi_periodo e titolo_periodo in servizi.py, sala.voci_checklist in modelli.py; i nomi di sempre portano lì."""
    import modelli
    prima = {f: _sorgente_di_prima(f) for f in ('segreteria.py', 'esportazioni.py', 'accessi.py', 'sala.py',
                                                 'ambulatori.py', 'aggiornamenti.py', 'servizi.py')}
    # i nomi dei giorni e dei mesi (revisione della M1): servizi.py li prende da calendario.py, le stesse liste
    for nome in ('GIORNI', 'MESI'):
        assert getattr(servizi, nome) is getattr(calendario, nome), 'servizi.%s non porta a calendario.%s' % (nome, nome)
    if any(v is None for v in prima.values()):
        return 'senza git o senza il commit %s: confronto dei sorgenti saltato' % COMMIT_DI_PRIMA
    qui = _funzioni(inspect.getsource(sys.modules[__name__]))
    assert _impronta(_funzioni(prima['segreteria.py'])['notifiche_di']) == _impronta(qui['notifiche_di']), \
        'la copia di notifiche_di non è quella di prima'
    vecchie = _funzioni(prima['esportazioni.py'])
    ferme = _funzioni(ESPORTAZIONI_DI_PRIMA)
    for nome in ('intervallo', 'titolo_periodo', '_nuovo_foglio', 'libro'):
        assert _impronta(vecchie[nome]) == _impronta(ferme[nome]), 'la copia di esportazioni.%s non è quella di prima' % nome
    tabella = next(n.value for n in ast.parse(prima['accessi.py']).body if isinstance(n, ast.Assign)
                   and any(getattr(t, 'id', None) == 'AREA_NOTIFICHE' for t in n.targets))
    assert eval(compile(ast.Expression(tabella), 'accessi', 'eval'), {'SISTEMA': SISTEMA}) == AREA_NOTIFICHE, \
        'la copia di AREA_NOTIFICHE non è quella di prima'
    assert _impronta(_funzioni(prima['aggiornamenti.py'])['popup_aggiornamento']) == \
        _impronta(_funzioni(POPUP_DI_PRIMA)['popup_aggiornamento']), 'la copia del popup non è quella di prima'
    # i nomi dei giorni e dei mesi, da servizi.py a calendario.py (revisione della M1): le stesse liste
    for nome in ('GIORNI', 'MESI'):
        valore = next(n.value for n in ast.parse(prima['servizi.py']).body if isinstance(n, ast.Assign)
                      and any(getattr(t, 'id', None) == nome for t in n.targets))
        assert ast.literal_eval(valore) == getattr(calendario, nome), 'servizi.%s di prima non è calendario.%s' % (
            nome, nome)
    # le funzioni spostate
    di_sala, di_ambulatori = _funzioni(prima['sala.py']), _funzioni(prima['ambulatori.py'])
    nuove = _funzioni(inspect.getsource(servizi))
    spostate = (
        (di_sala['interventi'], nuove['interventi_in_sala'], {'TIPO_SALA': 'SALA'}, ()),
        (di_sala['ha_sale'], nuove['ha_sale'], {'TIPO_SALA': 'SALA'}, ()),
        (di_ambulatori['sale_della'], nuove['sale_della'], {'TIPO_SALA': 'SALA'}, ()),
        (di_ambulatori['interventi_periodo'], nuove['interventi_periodo'], {'TIPO_SALA': 'SALA'}, ()),
        (di_ambulatori['titolo_periodo'], nuove['titolo_periodo'], {'_dal': 'dal_giorno', '_al': 'al_giorno'},
         ('servizi',)),
        (di_sala['voci_checklist'], _funzioni(inspect.getsource(modelli))['voci_checklist'],
         {'MASSIMO_VOCI': 'MASSIMO_VOCI_CHECKLIST'}, ()),
    )
    for vecchia, nuova, rinomina, senza in spostate:
        corpo = ast.parse(ast.unparse(nuova)).body[0]
        # voci_checklist in modelli.py importa json da sé (modelli.py non lo importa in testa): la riga in più si toglie
        corpo.body = [x for x in corpo.body if not (isinstance(x, ast.Import) and [a.name for a in x.names] == ['json'])]
        assert _impronta(vecchia, rinomina, senza) == _impronta(corpo), 'spostata e cambiata: %s' % vecchia.name
    assert sala.interventi is servizi.interventi_in_sala and sala.ha_sale is servizi.ha_sale
    assert sala.voci_checklist is modelli.voci_checklist and sala.MASSIMO_VOCI == 10
    assert ambulatori.sale_della is servizi.sale_della and ambulatori.interventi_periodo is servizi.interventi_periodo
    assert ambulatori.titolo_periodo is servizi.titolo_periodo
    _vede_la_differenza()
    return 'copie fedeli (notifiche_di, AREA_NOTIFICHE, libro e i suoi aiuti, popup); %d funzioni spostate uguali a ' \
        'prima, e i nomi dei giorni e dei mesi' % len(spostate)


def _vede_la_differenza():
    """Gemello delle impronte: una funzione con una riga cambiata ha un'impronta diversa, e la stessa con un'altra
    docstring o un altro nome no."""
    a = ast.parse('def x(s):\n    """uno"""\n    return s + 1\n').body[0]
    b = ast.parse('def y(s):\n    """due"""\n    return s + 1\n').body[0]
    c = ast.parse('def x(s):\n    return s + 2\n').body[0]
    assert _impronta(a) == _impronta(b) and _impronta(a) != _impronta(c)


# ============================================================== il mondo
def mondo():
    """I dati di prova di demo.py intorno a OGGI (le cose da fare, gli appunti, gli interventi con le checklist, i posti
    letto, i messaggi non partiti), in una cartella temporanea."""
    percorso = os.path.join(PROVVISORIA, 'agganci.db')
    S = dati_prova.fai_dati(percorso, oggi=OGGI, adesso=datetime.combine(OGGI, time(9, 0)))
    A.Sessione = S
    A._registro = None
    viste._sessionmaker = lambda: S
    return S


S = mondo()
_s = S()
STRUTTURE = [x for x in _s.scalars(select(Struttura.id).order_by(Struttura.id))]
_s.close()


class Scena(object):
    """Le notifiche che non vengono dai dati (backup, aggiornamenti, autoriparazione), accese per un momento: le
    funzioni sostituite sono le stesse per la copia di prima e per il programma di oggi."""
    def __init__(self, numero):
        self.numero = numero
        self.prima = {}

    def cambia(self, modulo, nome, valore):
        self.prima[(modulo, nome)] = getattr(modulo, nome)
        setattr(modulo, nome, valore)

    def __enter__(self):
        if self.numero == 1:
            self.cambia(backup, 'allarme', lambda adesso=None: 'L\'ultima copia di sicurezza è di tre giorni fa.')
            self.cambia(aggiornamenti, 'installato', lambda: True)
            self.cambia(aggiornamenti, 'indirizzo_configurato', lambda fabbrica=None: '')
            self.cambia(aggiornamenti, 'leggi_fallito', lambda s: {'quando': '2026-11-30 10:00'})
            self.cambia(aggiornamenti, 'stato', dict(aggiornamenti.stato, disponibile={'versione': '99.0'}, pronto=True))
            self.cambia(aggiornamenti, 'novita_da_annunciare', lambda s, adesso=None: [('1.14', ['una', 'due'])])
            self.cambia(autoripara, 'eventi', lambda dal=None: [
                {'tipo': 'database', 'quando': datetime(2026, 11, 30, 8, 15), 'livello': 'ok', 'testo': 'Riparato.'},
                {'tipo': 'danneggiati', 'quando': datetime(2026, 11, 30, 9), 'livello': 'ok', 'testo': 'Tolti.'}])
            self.cambia(autoripara, 'problemi_attuali', lambda: [('errore', 'Poco spazio sul disco.')])
        elif self.numero == 2:
            def si_rompe(*a, **k):
                raise RuntimeError('autoriparazione rotta (finta)')
            self.cambia(autoripara, 'notifiche', si_rompe)
        return self

    def __exit__(self, *a):
        for (modulo, nome), valore in self.prima.items():
            setattr(modulo, nome, valore)


def momenti():
    """I momenti inventati: dieci giorni intorno a OGGI, a ore diverse (la mezzanotte, la mattina, le 17:59 e le 18 della
    fine giornata, l'ultimo minuto)."""
    for giorni in range(-3, 8):
        for ora in (time(0, 0), time(7, 30), time(12, 0), time(17, 59), time(18, 0), time(23, 59)):
            yield datetime.combine(OGGI + timedelta(days=giorni), ora)


def notifiche_di_oggi(s, sid, adesso):
    return segreteria.notifiche_di(s, sid, adesso)


def senza_campi_nuovi(lista, campi=None):
    """Le notifiche senza i campi aggiunti apposta da un passo dopo la M1 (CAMPI_NUOVI)."""
    campi = CAMPI_NUOVI if campi is None else campi
    return [{k: v for k, v in n.items() if k not in campi} for n in lista]


def confronta_notifiche(funzione=notifiche_di_oggi, scene=(0, 1, 2)):
    """Le notifiche di funzione e della copia di prima in ogni momento, per ogni struttura (e senza, 0 e None), in ogni
    scena: (quante risposte, quante notifiche, le chiavi viste per inizio, le differenze)."""
    risposte, quante, viste_, diverse = 0, 0, set(), []
    with A.app.test_request_context('/'):
        for numero in scene:
            with Scena(numero):
                for adesso in momenti():
                    for sid in STRUTTURE + [0, None]:
                        s = S()
                        try:
                            prima = notifiche_di(s, sid, adesso)
                            dopo = funzione(s, sid, adesso)
                        finally:
                            s.close()
                        risposte += 1
                        quante += len(prima)
                        viste_ |= {next((i for i, _, _ in AREA_NOTIFICHE if n['chiave'].startswith(i)), '?')
                                   for n in prima}
                        assert not [n for n in prima if set(CAMPI_NUOVI) & set(n)], 'un campo «nuovo» c\'era già'
                        dopo = senza_campi_nuovi(dopo)
                        if json.dumps(prima, sort_keys=False, default=repr) != json.dumps(dopo, sort_keys=False,
                                                                                         default=repr):
                            diverse.append((numero, adesso.isoformat(), sid, prima, dopo))
    return risposte, quante, viste_, diverse


# ============================================================== le notifiche


def a_notifiche():
    """Le notifiche della campanella sono quelle della funzione di prima, nello stesso ordine e campo per campo, in
    ogni momento inventato, per ogni struttura e senza, con e senza backup, aggiornamenti e autoriparazione (anche
    rotta), e di ogni tipo."""
    risposte, quante, viste_, diverse = confronta_notifiche()
    assert not diverse, '%d risposte diverse; la prima: scena %s, %s, struttura %s\nprima %s\ndopo  %s' % (
        (len(diverse),) + diverse[0][:3] + tuple(json.dumps(x, ensure_ascii=False, default=repr)[:600]
                                                 for x in diverse[0][3:]))
    tutte = {i for i, _, _ in AREA_NOTIFICHE}
    assert viste_ == tutte, 'tipi di notifica mai visti (la prova non li confronta): %s' % sorted(tutte - viste_)
    return '%d risposte, %d notifiche, tutte uguali; %d tipi di notifica, tutti visti' % (risposte, quante, len(tutte))


def g_notifiche():
    """Gemello di a_notifiche: con due parti scambiate di posto, una parte in meno o una che cambia una parola, il
    confronto trova la differenza (solo nei momenti con quelle notifiche, e la scena 1 le ha tutte). Un campo nuovo
    (quello della M6) si vede, finché non si scrive in CAMPI_NUOVI; scritto lì, una parola cambiata si vede ancora."""
    originali = list(agganci.NOTIFICHE)
    casi = 0
    try:
        for cambio in ('scambiate', 'senza la sala', 'una parola', 'un campo nuovo'):
            agganci.NOTIFICHE[:] = originali
            if cambio == 'un campo nuovo':
                # il campo della M6, senza scriverlo in CAMPI_NUOVI: si vede; scritto lì, no (e una parola cambiata sì)
                segr = next(p for p in originali if p['modulo'] == 'segreteria')

                def con_il_campo(s, sid, adesso, f=segr['funzione']):
                    return [dict(n, testo_senza_nome=n['testo'].split(' — ')[0]) for n in f(s, sid, adesso)]
                agganci.NOTIFICHE[:] = [dict(p, funzione=con_il_campo) if p is segr else p for p in originali]
                assert confronta_notifiche(scene=(1,))[3], 'un campo nuovo non scritto non si vede'
                CAMPI_NUOVI['testo_senza_nome'] = 'M6: il testo senza il nome (prova)'
                try:
                    assert not confronta_notifiche(scene=(1,))[3], 'un campo nuovo scritto in CAMPI_NUOVI si vede'

                    def e_una_parola(s, sid, adesso, f=con_il_campo):
                        return [dict(n, testo=n['testo'] + '!') for n in f(s, sid, adesso)]
                    agganci.NOTIFICHE[:] = [dict(p, funzione=e_una_parola) if p is segr else p for p in originali]
                    diverse = confronta_notifiche(scene=(1,))[3]
                finally:
                    CAMPI_NUOVI.clear()
                assert diverse, 'con un campo nuovo scritto, una parola cambiata non si vede'
                casi += 1
                continue
            if cambio == 'scambiate':
                agganci.NOTIFICHE[0], agganci.NOTIFICHE[1] = agganci.NOTIFICHE[1], agganci.NOTIFICHE[0]
            elif cambio == 'senza la sala':
                agganci.NOTIFICHE[:] = [p for p in originali if p['modulo'] != 'sala']
            else:
                invii_ = next(p for p in originali if p['modulo'] == 'comunicazioni')

                def cambiata(s, sid, adesso, f=invii_['funzione']):
                    return [dict(n, testo=n['testo'] + '!') for n in f(s, sid, adesso)]
                agganci.NOTIFICHE[:] = [dict(p, funzione=cambiata) if p is invii_ else p for p in originali]
            diverse = confronta_notifiche(scene=(1,))[3]
            assert diverse, '%s: il confronto non vede la differenza' % cambio
            casi += 1
    finally:
        agganci.NOTIFICHE[:] = originali
    return '%d cambi visti' % casi


def a_pagina_notifiche():
    """La pagina /notifiche.json con l'orologio fermo (anche quello di agganci.py) risponde come la funzione di prima
    passata da json_sicuro, per ogni struttura, senza struttura e con una che non c'è."""
    C = A.app.test_client()
    prima_dt = (segreteria.datetime, agganci.datetime)
    fatte = 0
    try:
        for adesso in (datetime.combine(OGGI, time(9, 0)), datetime.combine(OGGI, time(18, 30)),
                       datetime.combine(OGGI + timedelta(days=2), time(23, 59))):
            class Fermo(datetime):
                @classmethod
                def now(cls, tz=None):
                    return adesso
            segreteria.datetime = agganci.datetime = Fermo
            for sid in STRUTTURE + [None, 999]:
                r = C.get('/notifiche.json' + ('?struttura=%d' % sid if sid else ''))
                atteso_sid = sid if sid in STRUTTURE else STRUTTURE[0]
                with A.app.test_request_context('/'):
                    s = S()
                    atteso = json.loads(json_sicuro(notifiche_di(s, atteso_sid, adesso)).get_data(as_text=True))
                    s.close()
                assert r.status_code == 200 and r.get_json() == atteso, (adesso, sid, r.get_json(), atteso)
                fatte += 1
    finally:
        segreteria.datetime, agganci.datetime = prima_dt
    return '%d risposte uguali' % fatte


def chiavi_di_prima():
    """Le chiavi delle parti registrate, come agganci.chiavi_notifiche(), senza quelle nate dopo (PARTI_NUOVE)."""
    return tuple(c for p in agganci.NOTIFICHE if p['nome'] not in PARTI_NUOVE for c in p['chiavi'])


def a_aree_notifiche():
    """Le aree delle notifiche, che accessi.py legge dalle parti registrate (agganci.chiavi_notifiche), sono quelle
    della tabella di prima, nello stesso ordine; area_notifica e pagina_notifica danno lo stesso per ogni chiave. Le
    parti nate dopo (PARTI_NUOVE) hanno le chiavi e le aree scritte lì."""
    assert chiavi_di_prima() == AREA_NOTIFICHE, chiavi_di_prima()
    nuove = {p['nome']: p['chiavi'] for p in agganci.NOTIFICHE if p['nome'] in PARTI_NUOVE}
    assert nuove == PARTI_NUOVE, nuove
    for inizio, dove_, pagina in (c for chiavi in nuove.values() for c in chiavi):
        assert (accessi.area_notifica(inizio + 'x'), accessi.pagina_notifica(inizio + 'x')) == (dove_, pagina), inizio

    def area_di_prima(chiave, tabella=AREA_NOTIFICHE):
        return next((a for i, a, _ in tabella if (chiave or '').startswith(i)), SISTEMA)

    def pagina_di_prima(chiave, tabella=AREA_NOTIFICHE):
        return next((p or accessi.PRIMA_PAGINA.get(a) for i, a, p in tabella if (chiave or '').startswith(i)), None)
    chiavi = [i + resto for i, _, _ in AREA_NOTIFICHE for resto in ('', '1-2026-12-01', 'x')] + \
        ['', None, 'nuova-cosa-1', 'cos', 'backup', 'aggiornament-', 'chiudi-', 'invii-']
    for k in chiavi:
        assert accessi.area_notifica(k) == area_di_prima(k), k
        assert accessi.pagina_notifica(k) == pagina_di_prima(k), k
    # gemello: una tabella con un'area cambiata dà un'altra risposta
    cambiata = tuple((i, 'agenda' if i == 'letti-' else a, p) for i, a, p in AREA_NOTIFICHE)
    assert area_di_prima('letti-x', cambiata) != accessi.area_notifica('letti-x')
    return '%d chiavi: stesse aree e stesse pagine' % len(chiavi)


def a_parti_con_le_loro_chiavi():
    """Ogni parte fa solo notifiche con le sue chiavi (quelle con cui l'ha registrata, che dicono l'area), in ogni
    momento e scena. Gemello: una parte che dichiara una chiave sola, delle due che fa, si vede."""
    fuori, viste_ = [], 0
    with A.app.test_request_context('/'):
        for numero in (0, 1):
            with Scena(numero):
                for adesso in momenti():
                    for sid in STRUTTURE:
                        s = S()
                        for p in agganci.NOTIFICHE:
                            for n in p['funzione'](s, sid, adesso):
                                viste_ += 1
                                if not any(n['chiave'].startswith(i) for i, _, _ in p['chiavi']):
                                    fuori.append((p['nome'], n['chiave']))
                        s.close()
    assert not fuori, 'notifiche con le chiavi di un\'altra parte: %s' % fuori[:5]
    della_sala = next(p for p in agganci.NOTIFICHE if p['modulo'] == 'sala')
    with A.app.test_request_context('/'):
        s = S()
        fatte = [n['chiave'] for adesso in momenti() for sid in STRUTTURE
                 for n in della_sala['funzione'](s, sid, adesso)]
        s.close()
    assert any(k.startswith('letti-') for k in fatte) and any(k.startswith('checklist-') for k in fatte), \
        'gemello: la Sala non fa i due tipi'
    assert [k for k in fatte if not k.startswith('checklist-')], 'gemello: con la sola checklist- si vedrebbe'
    return '%d notifiche, ognuna con una chiave della sua parte' % viste_


def a_regole_agganci():
    """agganci.py rifiuta un nome già di un altro modulo, una chiave che si pesta con quella di un'altra parte (anche
    solo l'inizio), un posto già preso nella campanella, una parte senza chiavi o senza area; lo stesso modulo che
    registra di nuovo la sua parte la sostituisce (non la raddoppia). Lo stesso per le esportazioni, che rifiutano anche
    una parte (non in fondo) con un nome che la pagina non ha."""
    notifiche, parti = list(agganci.NOTIFICHE), list(agganci.ESPORTAZIONI)
    rifiutati = []
    try:
        for argomenti, motivo in (
                (('cassa', 'sala', len, (('incasso-', 'cassa', None),), 99), 'è già del modulo sala'),
                (('cassa', 'cassa', len, (('letti-del-', 'cassa', None),), 99), 'si pestano'),
                (('cassa', 'cassa', len, (('let', 'cassa', None),), 99), 'si pestano'),
                (('cassa', 'cassa', len, (('incasso-', 'cassa', None),), 20), 'ordine 20 già preso'),
                (('cassa', 'cassa', len, (), 99), 'vuole le sue chiavi'),
                (('cassa', 'cassa', len, (('incasso-', '', None),), 99), 'vuole le sue chiavi'),
                (('', 'cassa', len, (('incasso-', 'cassa', None),), 99), 'vuole il suo modulo')):
            try:
                agganci.registra_notifiche(*argomenti)
            except ValueError as e:
                if motivo in str(e):
                    rifiutati.append(motivo)
        assert len(rifiutati) == 7 and agganci.NOTIFICHE == notifiche, (rifiutati, len(agganci.NOTIFICHE))
        della_sala = next(p for p in notifiche if p['modulo'] == 'sala')
        agganci.registra_notifiche('sala', 'sala', della_sala['funzione'], della_sala['chiavi'], 20)
        assert len(agganci.NOTIFICHE) == len(notifiche) and chiavi_di_prima() == AREA_NOTIFICHE
        try:
            agganci.registra_esportazione('cassa', 'sala', len)
        except ValueError as e:
            assert 'è già del modulo ambulatori' in str(e)
            rifiutati.append('esportazione di un altro')
        agganci.registra_esportazione('ambulatori', 'sala', parti[1]['scrivi'])
        assert agganci.ESPORTAZIONI == parti and list(agganci.parti_esportazione()) == ['ambulatori', 'sala',
                                                                                         'per medico']
        # revisione della M1: una parte con un nome che la pagina non ha non comparirebbe mai, si rifiuta; in fondo va bene
        try:
            agganci.registra_esportazione('ambulatori', 'finto', len)
        except ValueError as e:
            assert 'non è un posto della pagina' in str(e), e
            rifiutati.append('posto che la pagina non ha')
        assert 'finto' not in agganci.parti_esportazione()
        agganci.registra_esportazione('ambulatori', 'finto in fondo', len, in_fondo=True)
        assert 'finto in fondo' in agganci.parti_esportazione()
        assert list(agganci.POSTI_ESPORTAZIONI) == [p for p, _ in esportazioni.PARTI if p != 'tutto']
    finally:
        agganci.NOTIFICHE[:] = notifiche
        agganci.ESPORTAZIONI[:] = parti
    return '%d rifiuti, ognuno per il suo motivo; la stessa parte registrata di nuovo si sostituisce' % len(rifiutati)


# ============================================================== le esportazioni


def foto_del_libro(libro):
    """Tutto quello che si vede di un file Excel, riaperto come lo apre chi lo scarica: per ogni foglio nome, stato,
    misure, celle unite, righe ferme, larghezze e altezze, stampa (verso, carta, adattamento, margini, testata e piede,
    righe da ripetere, area) e ogni cella con valore, formato, carattere, fondo, bordi, allineamento e protezione."""
    dati = BytesIO()
    if hasattr(libro, 'save'):
        libro.save(dati)
    else:
        dati = BytesIO(libro.getvalue())
    wb = load_workbook(dati)
    fogli = []
    for ws in wb.worksheets:
        ps = ws.page_setup
        stampa = (ps.orientation, ps.paperSize, ps.fitToWidth, ps.fitToHeight, ps.scale,
                  ws.sheet_properties.pageSetUpPr.fitToPage if ws.sheet_properties.pageSetUpPr else None,
                  repr(ws.page_margins), ws.print_title_rows, ws.print_title_cols, str(ws.print_area),
                  ws.print_options.horizontalCentered, ws.print_options.gridLines,
                  tuple((p.left.text, p.center.text, p.right.text) for p in (ws.oddHeader, ws.oddFooter)))
        celle = []
        for riga in ws.iter_rows():
            for c in riga:
                v = c.value
                celle.append((c.coordinate, type(v).__name__, v.isoformat() if hasattr(v, 'isoformat') else v,
                              c.number_format, repr(c.font), repr(c.fill), repr(c.border), repr(c.alignment),
                              repr(c.protection)))
        fogli.append(dict(nome=ws.title, stato=ws.sheet_state, misure=ws.dimensions, ferme=ws.freeze_panes,
                          unite=sorted(str(r) for r in ws.merged_cells.ranges),
                          colonne=sorted((k, d.width, d.hidden) for k, d in ws.column_dimensions.items()),
                          righe=sorted((k, d.height, d.hidden) for k, d in ws.row_dimensions.items()),
                          stampa=stampa, celle=celle, condizionali=len(ws.conditional_formatting),
                          validazioni=len(ws.data_validations.dataValidation)))
    return dict(attivo=wb.index(wb.active), nomi=wb.sheetnames, fogli=fogli)


def primo_punto(a, b):
    """Dove due foto sono diverse, in breve."""
    if a['nomi'] != b['nomi'] or a['attivo'] != b['attivo']:
        return 'fogli %s (attivo %s) invece di %s (attivo %s)' % (b['nomi'], b['attivo'], a['nomi'], a['attivo'])
    for x, y in zip(a['fogli'], b['fogli']):
        for k in x:
            if x[k] != y[k]:
                if k == 'celle':
                    for c1, c2 in zip(x[k], y[k]):
                        if c1 != c2:
                            return 'foglio %s, cella %s: %r invece di %r' % (x['nome'], c1[0], c2, c1)
                    return 'foglio %s: %d celle invece di %d' % (x['nome'], len(y[k]), len(x[k]))
                return 'foglio %s, %s: %r invece di %r' % (x['nome'], k, str(y[k])[:300], str(x[k])[:300])
    return '(uguali)'


def giorni_da_esportare():
    """Giorni da esportare: questa settimana e la prossima, un giorno del mese prima e uno del mese dopo."""
    return (OGGI, OGGI + timedelta(days=3), OGGI + timedelta(days=8), OGGI - timedelta(days=20), OGGI + timedelta(days=35))


class OrologioFermo(object):
    """L'orologio fermo nei file che scrivono i fogli: la riga «Esportato il …» di un foglio che non riceve l'ora la
    prende da datetime.now(), e fra il libro di prima e quello di oggi può scattare un minuto."""
    MODULI = (comune, servizi, ambulatori, esportazioni)

    def __init__(self, adesso):
        fermo = adesso

        class Fermo(datetime):
            @classmethod
            def now(cls, tz=None):
                return fermo
        self.fermo, self.prima = Fermo, {}

    def __enter__(self):
        for m in self.MODULI:
            self.prima[m] = m.datetime
            m.datetime = self.fermo
        return self

    def __exit__(self, *a):
        for m, valore in self.prima.items():
            m.datetime = valore


def confronta_esportazioni(libro_nuovo=None, strutture=None, giorni=None):
    """Ogni esportazione (periodo × parte) per ogni struttura e giorno: (quante, quanti fogli, quante celle, diverse)."""
    libro_nuovo = libro_nuovo or esportazioni.libro
    adesso = datetime.combine(OGGI, time(10, 17))
    fatte, fogli, celle, diverse = 0, 0, 0, []
    with A.app.test_request_context('/'), OrologioFermo(adesso):
        for sid in strutture or STRUTTURE:
            for g in giorni or giorni_da_esportare():
                for periodo, _ in esportazioni.PERIODI:
                    for parte, _ in esportazioni.PARTI:
                        s = S()
                        st = s.get(Struttura, sid)
                        prima = foto_del_libro(libro_di_prima(s, st, periodo, parte, g, adesso))
                        s.close()
                        s = S()
                        st = s.get(Struttura, sid)
                        dopo = foto_del_libro(libro_nuovo(s, st, periodo, parte, g, adesso))
                        s.close()
                        fatte += 1
                        fogli += len(prima['fogli'])
                        celle += sum(len(f['celle']) for f in prima['fogli'])
                        if prima != dopo:
                            diverse.append((sid, g.isoformat(), periodo, parte, primo_punto(prima, dopo)))
    return fatte, fogli, celle, diverse


def b_esportazioni():
    """Le nove esportazioni, per ogni struttura e per giorni di settimane e mesi diversi, sono quelle del libro di prima,
    cella per cella (valore, formato, carattere, fondo, bordi, allineamento) e foglio per foglio (nomi, celle unite,
    larghezze, altezze, stampa), anche con le sale spente (con i loro interventi). E ci sono i fogli della sala, delle due
    parti e quello per medico."""
    fatte, fogli, celle, diverse = confronta_esportazioni()
    assert not diverse, '%d esportazioni diverse; la prima: struttura %s, %s, %s %s: %s' % ((len(diverse),) + diverse[0])
    # e con le sale spente: gli interventi restano, e i fogli della sala ci sono ancora nel file di tutto insieme
    s = S()
    sale = [r for r in s.scalars(select(Risorsa).where(Risorsa.tipo == servizi.SALA, Risorsa.attiva == True))]
    con_sale, ids = sorted({r.struttura_id for r in sale}), [r.id for r in sale]
    assert sale, 'nei dati di prova non ci sono sale operatorie'
    for r in sale:
        r.attiva = False
    s.commit()
    s.close()
    try:
        spente = confronta_esportazioni(strutture=con_sale, giorni=giorni_da_esportare()[:3])
    finally:
        s = S()
        for r in s.scalars(select(Risorsa).where(Risorsa.id.in_(ids))):
            r.attiva = True
        s.commit()
        s.close()
    assert not spente[3], 'con le sale spente, %d esportazioni diverse; la prima: %s' % (len(spente[3]), spente[3][0])
    fatte, fogli, celle = fatte + spente[0], fogli + spente[1], celle + spente[2]
    # che il confronto abbia guardato tutte le parti: nel file di tutto insieme della settimana, con la sala
    with A.app.test_request_context('/'):
        s = S()
        st = next(s.get(Struttura, sid) for sid in STRUTTURE if servizi.sale_della(s.get(Struttura, sid)))
        nomi = foto_del_libro(esportazioni.libro(s, st, 'settimana', 'tutto', OGGI))['nomi']
        s.close()
    assert nomi[0] == 'Ambulatori' and len(nomi) >= 4 and any('medico' in n.lower() for n in nomi), nomi
    return '%d esportazioni, %d fogli, %d celle, tutte uguali (tutto insieme della settimana: %s)' % (
        fatte, fogli, celle, ', '.join(nomi))


def g_esportazioni():
    """Gemello di b_esportazioni: con la sala prima degli ambulatori nel file di tutto insieme, senza il foglio per medico,
    o con la parte della sala che cambia solo il carattere di una cella, il confronto trova la differenza."""
    from openpyxl.styles import Font
    originali = list(agganci.ESPORTAZIONI)
    casi = []
    try:
        for cambio in ('sala prima', 'senza per medico', 'carattere'):
            agganci.ESPORTAZIONI[:] = originali
            libro_nuovo = None
            if cambio == 'sala prima':
                def libro_nuovo(s, st, periodo, parte, g, adesso=None):
                    if parte != 'tutto' or periodo == 'giorno':
                        return esportazioni.libro(s, st, periodo, parte, g, adesso)
                    return _tutto_al_contrario(s, st, periodo, g, adesso)
            elif cambio == 'senza per medico':
                agganci.ESPORTAZIONI[:] = [p for p in originali if not p['in_fondo']]
            else:
                della_sala = next(p for p in originali if p['nome'] == 'sala')

                def in_corsivo(wb, c, f=della_sala['scrivi']):
                    f(wb, c)
                    wb.worksheets[-1]['A1'].font = Font(name='Calibri', size=14, italic=True)
                agganci.ESPORTAZIONI[:] = [dict(p, scrivi=in_corsivo) if p is della_sala else p for p in originali]
            diverse = confronta_esportazioni(libro_nuovo)[3]
            assert diverse, '%s: il confronto non vede la differenza' % cambio
            casi.append('%s (%d file)' % (cambio, len(diverse)))
    finally:
        agganci.ESPORTAZIONI[:] = originali
    return 'visti: ' + ', '.join(casi)


def _tutto_al_contrario(s, st, periodo, g, adesso):
    """Il file di tutto insieme con la sala prima degli ambulatori (per il gemello)."""
    primo, ultimo = esportazioni.intervallo(periodo, g)
    c = dict(s=s, st=st, periodo=periodo, parte='tutto', g=g, primo=primo, ultimo=ultimo, adesso=adesso,
             titolo=esportazioni.titolo_periodo(periodo, g))
    parti = agganci.parti_esportazione()
    wb = Workbook()
    for nome in ('sala', 'ambulatori'):
        parti[nome]['scrivi'](wb, c)
    parti['per medico']['scrivi'](wb, c, ['ambulatori', 'sala'])
    wb.active = 0
    return wb


# ============================================================== la revisione della M1
# le parti della campanella e la funzione che ognuna chiama per nome nel suo file
PER_NOME = (('segreteria', segreteria, 'notifiche_della_segreteria'), ('sala', sala, 'notifiche'),
            ('comunicazioni', invii, 'notifiche'), ('aggiornamenti', aggiornamenti, 'notifiche'),
            ('cruscotto online', cruscotto_invio, 'notifiche'),
            ('copie di sicurezza', viste, 'notifiche_delle_copie'), ('autoriparazione', A, 'notifiche_dell_autoriparazione'))


def _cambia_per_nome():
    """[(nome della parte, la campanella cambia?)]: per ogni parte, la funzione del suo file sostituita con una che dà
    una notifica sentinella; la campanella la mostra se la parte la chiama per nome."""
    esito = []
    with A.app.test_request_context('/'):
        for nome, modulo, funzione in PER_NOME:
            prima = getattr(modulo, funzione)
            sentinella = {'chiave': 'sentinella-' + nome}
            setattr(modulo, funzione, lambda *a, **k: [sentinella])
            s = S()
            try:
                uscita = agganci.notifiche(s, STRUTTURE[0], datetime.combine(OGGI, time(9, 0)))
            finally:
                s.close()
                setattr(modulo, funzione, prima)
            esito.append((nome, sentinella in uscita))
    return esito


def a_per_nome():
    """Ogni parte della campanella chiama per nome la funzione del suo file: chi la sostituisce (una prova, un passo dopo)
    cambia anche la campanella, come quando le chiamava tutte segreteria.notifiche_di (revisione della M1: Sala e
    Segreteria registravano la funzione stessa, fissata quando il file si carica). Gemello: una parte registrata con la
    funzione stessa non cambia, e si vede."""
    assert [p['nome'] for p in agganci.NOTIFICHE] == [x[0] for x in PER_NOME], [p['nome'] for p in agganci.NOTIFICHE]
    fisse = [n for n, cambia in _cambia_per_nome() if not cambia]
    assert not fisse, 'parti che non chiamano per nome la loro funzione: %s' % fisse
    originali = list(agganci.NOTIFICHE)
    try:
        agganci.NOTIFICHE[:] = [dict(p, funzione=sala.notifiche) if p['nome'] == 'sala' else p for p in originali]
        assert dict(_cambia_per_nome())['sala'] is False, 'gemello: la funzione fissata sembra chiamata per nome'
    finally:
        agganci.NOTIFICHE[:] = originali
    return '%d parti, tutte chiamate per nome; gemello visto' % len(PER_NOME)


def a_popup():
    """Il popup dell'aggiornamento compare nelle stesse pagine di prima (revisione della M1: la dashboard sono le pagine
    del Modo schermo del censimento, non più quelle che cominciano con «live.», un nome di Ambulatori e dashboard nel
    nucleo): per ogni pagina del programma, con un aggiornamento pronto e senza, la risposta è quella della funzione di
    prima. Gemello: senza la regola del Modo schermo le pagine della dashboard danno un'altra risposta."""
    pronto = os.path.join(PROVVISORIA, 'setup-finto.exe')
    with open(pronto, 'wb') as f:
        f.write(b'finto')
    pagine = sorted({r.endpoint for r in A.app.url_map.iter_rules()}) + [None, '']

    def confronta(cambi):
        prima = {k: getattr(aggiornamenti, k) for k in cambi}
        for k, v in cambi.items():
            setattr(aggiornamenti, k, v)
        diverse, mostrato = [], 0
        s = S()
        try:
            for e in pagine:
                a, b = popup_di_prima(s, e), aggiornamenti.popup_aggiornamento(s, e)
                mostrato += a is not None
                if a != b:
                    diverse.append(e)
        finally:
            s.close()
            for k, v in prima.items():
                setattr(aggiornamenti, k, v)
        return diverse, mostrato
    pronto_ = {'installato': lambda: True, 'novita_del_manifesto': lambda m: [],
               'stato': dict(aggiornamenti.stato, disponibile={'versione': '99.0'}, pronto=pronto, partito=False,
                             in_corso=False)}
    diverse, mostrato = confronta(pronto_)
    assert not diverse, 'pagine con il popup diverso da prima: %s' % diverse
    assert 0 < mostrato < len(pagine), mostrato
    assert confronta({}) == ([], 0), 'senza aggiornamento pronto il popup non c\'è'
    vera = accessi.area_di
    accessi.area_di = lambda endpoint: accessi.SISTEMA
    try:
        diverse, _ = confronta(pronto_)
    finally:
        accessi.area_di = vera
    assert {'live.pagina', 'live.statistiche'} <= set(diverse), 'gemello: %s' % diverse
    return '%d pagine, il popup in %d come prima (e in nessuna senza aggiornamento); gemello visto' % (len(pagine),
                                                                                                    mostrato)


def a_database():
    """Il database del programma lo dice viste.py a comune.py e a pazienti.py (comune.registra_database; revisione della
    M1: prima lo importavano, e i file si chiamavano a vicenda): comune.percorso_database e cartella_effettiva danno
    quello di viste.py, anche quando una prova cambia viste._sessionmaker o le sue funzioni, e comune.cartella_dati è la
    cartella di sempre (senza fabbrica, quella predefinita). Gemello: registrato con le funzioni stesse, il cambio di
    viste.percorso_database non si vedrebbe."""
    import modelli
    s = S()
    vera = viste.percorso_database
    try:
        assert comune.percorso_database() == viste.percorso_database() and comune.percorso_database()[0]
        assert comune.cartella_effettiva(s, 'x/agende.db') == viste.cartella_effettiva(s, 'x/agende.db')
        assert comune.cartella_dati() == os.path.dirname(viste.percorso_database()[0])
        fabbrica = viste._sessionmaker
        viste._sessionmaker = None
        try:
            assert comune.percorso_database() == (None, None)
            assert comune.cartella_dati() == os.path.dirname(modelli.percorso_db())
        finally:
            viste._sessionmaker = fabbrica
        viste.percorso_database = lambda: (os.path.join('finto', 'agende.db'), None)
        assert comune.cartella_dati() == 'finto'
        viste.percorso_database = vera
        salvato = dict(comune._DATABASE)
        try:
            comune.registra_database(viste.percorso_database, viste.cartella_effettiva)
            viste.percorso_database = lambda: (os.path.join('finto', 'agende.db'), None)
            assert comune.cartella_dati() != 'finto', 'gemello: la funzione fissata sembra chiamata per nome'
        finally:
            comune._DATABASE.update(salvato)
    finally:
        viste.percorso_database = vera
        s.close()
    return 'percorso, cartella delle copie e cartella dei dati come viste.py, anche cambiati; gemello visto'


area('le copie di prima')
prova('le copie di prima sono fedeli, e le funzioni spostate nel nucleo sono le stesse', a_copie_fedeli)
area('notifiche: le parti dei moduli, come prima')
prova('le notifiche delle parti registrate sono quelle di prima, in ogni momento, struttura e scena', a_notifiche)
prova('gemello: parti scambiate, una parte in meno, una parola cambiata, un campo nuovo', g_notifiche)
prova('/notifiche.json con l\'orologio fermo come la funzione di prima', a_pagina_notifiche)
prova('le aree delle notifiche (dalle parti registrate) sono quelle della tabella di prima', a_aree_notifiche)
prova('ogni parte fa solo notifiche con le sue chiavi', a_parti_con_le_loro_chiavi)
prova('agganci.py rifiuta nomi, chiavi e posti già presi; una parte registrata di nuovo si sostituisce', a_regole_agganci)
prova('ogni parte della campanella chiama per nome la funzione del suo file', a_per_nome)
area('il nucleo senza i nomi dei moduli e senza giri')
prova('il popup dell\'aggiornamento nelle stesse pagine di prima (la dashboard dal Modo schermo)', a_popup)
prova('il database del programma da viste.py a comune.py e pazienti.py, come prima', a_database)
area('esportazioni: le parti dei moduli, come prima')
prova('le nove esportazioni sono quelle del libro di prima, cella per cella', b_esportazioni)
prova('gemello: la sala prima degli ambulatori, senza il foglio per medico, un carattere cambiato', g_esportazioni)

for esito, gruppo, nome, dettaglio in esiti:
    print('%-6s [%s] %s %s' % (esito, gruppo, nome, dettaglio))
rotte = [e for e in esiti if e[0] != 'OK']
print('%d prove totali, %d superate, %d da sistemare' % (len(esiti), len(esiti) - len(rotte), len(rotte)))
shutil.rmtree(PROVVISORIA, ignore_errors=True)
sys.exit(1 if rotte else 0)
