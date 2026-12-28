# -*- coding: utf-8 -*-
"""Le domande nella pagina e il segno risposta=si (tappa 3 della base, 28/11/2026).

Fino alla 1.12 le domande «Eliminare…?», «Annullare il pagamento?», «Togliere…?» erano le finestrelle del browser
(confirm, e un alert per la checklist). Dalla tappa 3 sono nella pagina: un bottone o un modulo con
data-conferma="<testo>" chiede nella finestra <dialog id="domanda"> di base.html (static/domande.js), e solo dopo il
«Sì» il modulo parte, con risposta=si. Le richieste che cancellano o cambiano dati senza quel segno non toccano niente
e lo dicono (comune.NON_CAMBIATO). Qui, senza browser:

- nessun confirm( né alert( nei modelli e negli script: lo stesso controllo di «grep -rn 'confirm(\\|alert('
  templates static/*.js», sugli stessi file (gemelli: un testo che li ha si vede, role="alert" no, e in una cartella
  finta un modello in una sottocartella e uno script si vedono);
- l'elenco delle domande (ELENCO): ogni data-conferma dei modelli è una di queste, con il suo verbo del sì, e ognuna
  c'è; le due di Turni stanno in static/turni.js con chiedi(); ogni modello con una domanda ha la cornice, cioè la
  finestra (gemello: una domanda tolta, una in più, un modello senza menu); la tabella «Le domande, una per una» del
  LEGGIMI le ha tutte, ognuna alla sua riga;
- per ognuna delle 25 richieste che cancellano o cambiano dati (CASI), sui dati di prova di strumenti/demo.py: la
  pagina ha la finestra e la domanda con il testo di sempre; il modulo letto dalla pagina, mandato come lo manda il
  browser ma senza risposta=si, non cambia niente nel database (e nei file rovinati), e dice NON_CAMBIATO in rosso;
  lo stesso modulo con risposta=si fa quello che faceva prima del «Sì». Il gemello di ogni caso è proprio la
  richiesta con il segno: se non cambiasse niente nemmeno lei, il controllo «senza segno non cambia niente» sarebbe
  cieco. I mutanti (il controllo tolto da una delle richieste, il segno messo nel modulo) sono nel LEGGIMI.
- le due fuori (l'importazione da Excel, che fa prima la copia di sicurezza, e le due di Turni, con Ctrl+Z) non
  vogliono il segno; il «Togli» di Dove si fa chiesto da dove.js in JSON (l'«Annulla» subito dopo «Segna») nemmeno.
- l'elenco dei controlli dal codice, non scritto a mano: ogni chiamata a senza_risposta() o risposto_si() nei file del
  programma (lette con ast) ha fermato almeno una delle richieste senza segno dei casi qui sopra (la prova le segna
  mentre girano), e ogni domanda dell'elenco con il segno è stata fermata dalla pagina del programma scritta
  nell'elenco (request.endpoint); gemelli: una chiamata nuova senza caso, una domanda senza fermata, si vedono;
- la checklist non salvata (gestionale.js): il messaggio rosso in basso con avvisa(…, 'errore'), il motivo del
  programma o «il programma non risponde», la casella com'era, nessuna finestrella (gemello: la forma della 1.12);
- la campanella e /notifiche.json: ogni pagina con la cornice ha la campanella con il pannello vuoto (lo riempie lo
  script) e l'indirizzo degli avvisi della sua struttura; ogni avviso del programma ha i campi che static/avvisi.js
  scrive (chiave, titolo, testo, link, livello, azioni con etichetta e indirizzo), e «Fatto» e «Domani» rispondono
  alla richiesta della campanella (gemello: un avviso senza titolo si vede). Che il pannello mostri proprio quegli
  avvisi lo prova prove_avvisi_browser.py.

    python prove_domande.py
"""
import ast
import json
import os
import re
import shutil
import sqlite3
import sys
import tempfile
from datetime import date, datetime, time, timedelta
from html import unescape
from html.parser import HTMLParser

from werkzeug.datastructures import MultiDict

from prove_dove import dove

CARTELLA = os.path.dirname(os.path.abspath(__file__))
PROVVISORIA = tempfile.mkdtemp(prefix='prove-domande-')
os.environ['LOCALAPPDATA'] = os.path.join(PROVVISORIA, 'localappdata')      # mai la cartella vera del programma

import app as A  # noqa: E402
import accessi  # noqa: E402
import autoripara  # noqa: E402
import backup  # noqa: E402
import comune  # noqa: E402
import prove_messaggi as PM  # noqa: E402
import viste  # noqa: E402
from modelli import (Appuntamento, Appunto, Assenza, Attesa, Attivita, AllegatoRegola, Chiusura, Documento,  # noqa: E402
                     Indirizzato, Invio, ModuloStampa, Operatore, Paziente, Persona, Prestazione, RegolaEmail, Risorsa,
                     Struttura, Tariffario, TipoTurno, Turno, leggi_impostazione)
from sqlalchemy import select  # noqa: E402
from strumenti import dati_prova  # noqa: E402

A.app.config['TESTING'] = True
PM.segui(A.app)
DB = os.path.join(PROVVISORIA, 'domande.db')
S = dati_prova.fai_dati(DB)
A.Sessione = S
A._registro = None
viste._sessionmaker = lambda: S
accessi.prepara_registro(PROVVISORIA)
accessi.sessioni.carica(PROVVISORIA)
C = PM.segna(A.app.test_client())
CASA = {'Sec-Fetch-Site': 'same-origin'}
esiti = []

# ---------------------------------------------------------------- la spia dei controlli del segno
# Ogni volta che senza_risposta() o risposto_si() ferma una richiesta (senza risposta=si) si segnano il file e la riga
# di chi l'ha chiamata e la pagina del programma (request.endpoint). Le funzioni si cambiano in comune e in ogni modulo
# del programma che le ha prese con «from comune import …» (accessi.py le prende dentro la funzione: da comune).
FERMATE = []                     # (file, riga, endpoint)


def spia(nome, vera):
    def f():
        esito = vera()
        fermata = esito if nome == 'senza_risposta' else not esito
        chi = sys._getframe(1)
        file_ = os.path.basename(chi.f_code.co_filename)
        if fermata and file_ != 'comune.py':              # senza_risposta chiama risposto_si: quella non conta
            from flask import request
            FERMATE.append((file_, chi.f_lineno, request.endpoint))
        return esito
    f.vera = vera
    return f


for _nome in ('senza_risposta', 'risposto_si'):
    _vera = getattr(comune, _nome)
    for _m in list(sys.modules.values()):
        _file = getattr(_m, '__file__', None) or ''
        if os.path.dirname(os.path.abspath(_file)) == CARTELLA and getattr(_m, _nome, None) is _vera:
            setattr(_m, _nome, spia(_nome, _vera))


def prova(nome, f):
    try:
        esiti.append(('OK', nome, f() or ''))
    except AssertionError as e:
        esiti.append(('ROTTO', nome, '%s · %s' % (dove(e), str(e) or 'asserzione fallita')))
    except Exception as e:
        esiti.append(('ERRORE', nome, '%s · %r' % (dove(e), e)))


# ---------------------------------------------------------------- l'elenco delle domande
# (modello, testo della domanda: un'espressione intera, verbo del sì, cosa fa, richiesta del programma o None se resta
# fuori dal segno). Le 25 del piano (piano/ricognizioni/cornice/bozze/domande.tsv: 23 nei modelli e 2 in turni.js), più
# il «Togli» di un utente degli altri PC, arrivato con accessi.py, e le due del cruscotto online (1.12.11); l'alert
# della checklist è un messaggio rosso in basso.
ELENCO = [
    ('autoriparazione.html', r'Cancellare .+ file rovinati messi da parte da più di .+ giorni \(.*\)\? Quelli più recenti '
     r'restano\. Non si può tornare indietro\.', 'Cancella i file', 'cancella i file rovinati vecchi', 'autoriparazione'),
    ('cassa.html', r'Annullare il pagamento\?', 'Annulla il pagamento', 'toglie il pagamento', 'cassa.pagamento'),
    ('cose_da_fare.html', r'Eliminare\?', 'Elimina', 'cancella la cosa da fare', 'segreteria.cosa_fatta'),
    ('regola_email.html', r"Togliere questo allegato dall'email\?", 'Togli', "cancella l'allegato", 'invii.regola'),
    ('regola_email.html', r'Eliminare questa regola\? Le email già partite restano nel registro\.', 'Elimina',
     'cancella la regola e annulla i suoi invii in coda', 'invii.regola'),
    ('attesa_scheda.html', r'Togliere la richiesta dalla lista\?', 'Togli', "cancella la richiesta della lista d'attesa",
     'segreteria.attesa_scheda'),
    ('dove_registro.html', r'Togliere questa riga dal registro\?', 'Togli', 'cancella la riga del registro',
     'dovesifa.togli'),
    ('importa_anteprima.html', r'Importare adesso\? Prima viene fatto un backup del database\.', 'Importa',
     'importa rubrica o agende, dopo la copia di sicurezza', None),
    ('personale_tipi.html', r'Eliminare il tipo .+\?', 'Elimina', 'cancella il tipo di turno (o lo spegne se è usato)',
     'personale.tipi_turno'),
    ('impostazioni.html', r'Rimettere la copia del .+\? Gli appuntamenti inseriti dopo quella '
     r'data spariscono \(il database attuale resta comunque fra le copie\)\.', 'Ripristina',
     'rimette una copia del database', 'viste.ripristina'),
    ('serie.html', r'Disdire questo e tutti i successivi della serie\?', 'Disdici',
     'disdice questo e i successivi della serie', 'segreteria.serie'),
    ('invii.html', r'Annullare questo messaggio\?', 'Annulla il messaggio', 'annulla un messaggio in coda',
     'invii.pagina'),
    ('appuntamento.html', r'Eliminare questo appuntamento\? Se il paziente ha disdetto, meglio segnarlo come Disdetto: '
     r'resta nello storico\.', 'Elimina', "cancella l'appuntamento", 'appuntamento'),
    ('appuntamento.html', r'Annullare il pagamento\?', 'Annulla il pagamento', 'toglie il pagamento', 'cassa.pagamento'),
    ('paziente.html', r'Eliminare questa scheda\?', 'Elimina', 'cancella il paziente', 'pazienti.scheda'),
    ('paziente.html', r'Eliminare il documento\?', 'Elimina', 'cancella il documento', 'documenti.elimina_documento'),
    ('personale_persona.html', r'Eliminare .+\?', 'Elimina', 'cancella la persona (se non ha turni)', 'personale.persona'),
    ('sposta_blocco.html', r'Spostare gli appuntamenti selezionati\?', 'Sposta', 'sposta gli appuntamenti scelti',
     'segreteria.sposta_blocco'),
    ('modulo.html', r'Eliminare il modulo\?', 'Elimina', 'cancella il modulo da stampare', 'documenti.modulo'),
    ('ambulatori_settimana.html', r'Togliere .+ da .+ il .+, da questa settimana in poi\? Le settimane già fatte '
     r'restano come erano\.', 'Togli', 'toglie il turno (o lo chiude la domenica prima)', 'ambulatori.togli'),
    ('tariffario.html', r'Eliminare il tariffario «.+»\? Le prenotazioni già fatte restano con i loro prezzi\.',
     'Elimina', 'cancella il tariffario', 'tariffari.scheda'),
    ('da_confermare.html', r"Eliminare l'appunto\?", 'Elimina', "cancella l'appunto", 'segreteria.appunto_azione'),
    ('scheda.html', r'Eliminare (questo medico|questa stanza|questa prestazione|questo turno|questa struttura|questa '
     r'assenza|questa chiusura)\?.*', 'Elimina', 'cancella medico, stanza, prestazione, turno, struttura, assenza o '
     'chiusura', 'anagrafiche'),
    ('accessi.html', r'Togliere l’utente .+\? Non potrà più entrare dagli altri PC\.', 'Togli',
     'toglie un utente degli altri PC', 'accessi.pagina'),
    ('cruscotto_online.html', r'Cambiare la chiave .+\? Il collegamento di adesso non aprirà più i dati nuovi: quello '
     r'nuovo va dato di persona\.', 'Cambia la chiave', 'cambia la chiave di un collegamento del cruscotto online',
     'cruscotto_configura.pagina'),
    ('cruscotto_online.html', r'Togliere i dati da internet\? Il cruscotto si spegne, e i collegamenti non mostrano '
     r'più niente finché non lo riaccendi\.', 'Togli i dati', 'toglie i dati del cruscotto online e lo spegne',
     'cruscotto_configura.pagina'),
]
# le due domande di Turni, fatte da uno script con chiedi() (fuori dal segno: c'è Ctrl+Z)
DOMANDE_TURNI = ["'Togliere i turni di '", "'Sostituire i turni già messi in '",
                 "'Copiare qui i turni della settimana prima? Le celle già piene restano come sono.'"]

DOMANDA_NEL_MODELLO = re.compile(r'''\sdata-conferma=(?:"([^"]*)"|'([^']*)')''')
VERBO_NEL_MODELLO = re.compile(r'''\sdata-conferma-si=(?:"([^"]*)"|'([^']*)')''')
FINESTRELLE = re.compile(r'\b(confirm|alert)\s*\(')
BLOCCO_MENU_VUOTO = re.compile(r'{%-?\s*block\s+menu\s*-?%}\s*{%-?\s*endblock\s*-?%}')
BLOCCO_DOMANDA_VUOTO = re.compile(r'{%-?\s*block\s+domanda\s*-?%}\s*{%-?\s*endblock\s*-?%}')


def modelli():
    cartella = os.path.join(CARTELLA, 'templates')
    return {n: open(os.path.join(cartella, n), encoding='utf-8').read() for n in sorted(os.listdir(cartella))
            if n.endswith('.html')}


FINESTRELLE = ('confirm(', 'alert(')         # come «grep -rn 'confirm(\|alert(' templates static/*.js»


def file_del_grep(cartella=CARTELLA):
    """{nome: testo} dei file che legge «grep -rn 'confirm(\\|alert(' templates static/*.js»: tutto templates, anche
    nelle sottocartelle e non solo .html, e i .js di static (senza le sottocartelle)."""
    testi = {}
    for radice, _, nomi in os.walk(os.path.join(cartella, 'templates')):
        for n in nomi:
            percorso = os.path.join(radice, n)
            testi[os.path.relpath(percorso, cartella).replace(os.sep, '/')] = open(
                percorso, encoding='utf-8', errors='replace').read()
    statica = os.path.join(cartella, 'static')
    for n in sorted(os.listdir(statica)):
        if n.endswith('.js') and os.path.isfile(os.path.join(statica, n)):
            testi['static/' + n] = open(os.path.join(statica, n), encoding='utf-8', errors='replace').read()
    return testi


def finestrelle(testi):
    """[(file, riga, testo)] delle righe con confirm( o alert(, come le scrive grep (role="alert" non ha la parentesi)."""
    uscita = []
    for nome, t in sorted(testi.items()):
        for n, riga in enumerate(t.splitlines(), 1):
            if any(x in riga for x in FINESTRELLE):
                uscita.append((nome, n, riga.strip()[:120]))
    return uscita


def p_nessuna_finestrella():
    """«grep -rn 'confirm(\\|alert(' templates static/*.js» senza risultati (fino alla 1.12: 25 confirm( e 1 alert()."""
    testi = file_del_grep()
    trovate = finestrelle(testi)
    assert not trovate, trovate[:5]
    assert len([n for n in testi if n.endswith('.js')]) >= 6 and len(testi) >= 95, len(testi)
    return '%d file (%d script), nessuna riga con confirm( o alert(' % (len(testi), len([n for n in testi if n.endswith('.js')]))


def g_finestrelle():
    """I gemelli: lo stesso controllo vede le forme di prima, e non role="alert"; in una cartella finta legge anche un
    modello in una sottocartella e uno script, non un .js dentro una cartella di static (grep static/*.js non ci va)."""
    prima = {'a.html': '<button onclick="return confirm(\'Eliminare?\')">',
             'b.js': "if (f && window.confirm('Copiare?')) {", 'c.js': "  alert(e && e.motivo ? 'x' : 'y');",
             'd.html': '<p role="alert" hidden></p>', 'e.html': "onsubmit='return confirm({{ x|tojson }})'"}
    assert [x[0] for x in finestrelle(prima)] == ['a.html', 'b.js', 'c.js', 'e.html'], finestrelle(prima)
    finta = tempfile.mkdtemp(prefix='finestrelle-', dir=PROVVISORIA)
    for nome, testo in (('templates/x.html', '<p role="alert">ok</p>'), ('templates/sotto/y.txt', 'return confirm(1)'),
                        ('static/z.js', 'window.alert("no")'), ('static/guida/w.js', 'confirm(2)')):
        os.makedirs(os.path.dirname(os.path.join(finta, nome)), exist_ok=True)
        with open(os.path.join(finta, nome), 'w', encoding='utf-8') as f:
            f.write(testo)
    visti = [x[0] for x in finestrelle(file_del_grep(finta))]
    assert visti == ['static/z.js', 'templates/sotto/y.txt'], visti


def domande_nei_modelli(testi):
    """[(modello, testo, verbo)] di ogni data-conferma dei modelli (il testo come lo scrive il modello, con Jinja)."""
    uscita = []
    for nome, t in testi.items():
        for tag in re.findall(r'''<(?:button|form)\b(?:[^>"']|"[^"]*"|'[^']*')*>''', t):
            m = DOMANDA_NEL_MODELLO.search(tag)
            if m:
                v = VERBO_NEL_MODELLO.search(tag)
                uscita.append((nome, m.group(1) if m.group(1) is not None else m.group(2),
                               (v.group(1) if v.group(1) is not None else v.group(2)) if v else None))
    return uscita


def esempi(testo):
    """Il testo di una domanda come lo legge chi la riceve, con le parti di Jinja scritte «X» (.+ nell'elenco):
    «{{ 'Eliminare %s?' % p.etichetta }}» è «Eliminare X?»; «{{ conferma_elimina }}» di scheda.html sono i testi che
    gli passa anagrafiche.py (conferma='…')."""
    testo = unescape(testo).strip()
    if testo == '{{ conferma_elimina }}':
        sorgente = open(os.path.join(CARTELLA, 'anagrafiche.py'), encoding='utf-8').read()
        return re.findall(r"""conferma=['"](Eliminare[^'"]*)['"]""", sorgente)
    m = re.fullmatch(r"""\{\{\s*(['"])(.*?)\1\s*%.*\}\}""", testo, re.S)
    if m:
        testo = re.sub(r'%[sd]', 'X', m.group(2))
    return [re.sub(r'{{.*?}}', 'X', testo)]


def confronta_elenco(testi, elenco=ELENCO):
    """Cosa non torna fra i data-conferma dei modelli e l'elenco (vuoto: tutto torna)."""
    problemi = []
    trovate = domande_nei_modelli(testi)
    usate = set()
    for nome, testo, verbo in trovate:
        tutti = esempi(testo)
        voce = [i for i, e in enumerate(elenco) if e[0] == nome and tutti and
                all(re.fullmatch(e[1], x) for x in tutti)]
        if len(voce) != 1:
            problemi.append('domanda fuori elenco: %s %r' % (nome, testo[:80]))
            continue
        usate.add(voce[0])
        if verbo != elenco[voce[0]][2]:
            problemi.append('%s %r: il sì dice %r, non %r' % (nome, testo[:40], verbo, elenco[voce[0]][2]))
    for i, e in enumerate(elenco):
        if i not in usate:
            problemi.append('domanda dell\'elenco sparita: %s %r' % (e[0], e[1][:60]))
    for nome in sorted({n for n, _, _ in trovate}):
        if BLOCCO_MENU_VUOTO.search(testi[nome]) or BLOCCO_DOMANDA_VUOTO.search(testi[nome]):
            problemi.append('%s fa una domanda ma non ha la finestra (senza menu o senza il blocco «domanda»)' % nome)
    return problemi, trovate


def tabella_del_leggimi():
    with open(os.path.join(CARTELLA, 'LEGGIMI.md'), encoding='utf-8') as f:
        return f.read().split('**Le domande, una per una**')[1].split('\n\n**')[0]


def confronta_tabella(testi, tabella):
    """I `modello.html:riga` che non tornano fra le domande dei modelli e la tabella (vuoto: tutto torna)."""
    vere = {'%s:%d' % (nome, n) for nome, t in testi.items() for n, riga in enumerate(t.split('\n'), 1)
            if 'data-conferma=' in riga and nome != '_domanda.html'}        # la finestra, che ne parla in un commento
    return sorted(vere ^ set(re.findall(r'`(\w+\.html:\d+)`', tabella)))


def p_elenco():
    """Ogni data-conferma dei modelli è una domanda dell'elenco, con il suo verbo; ognuna dell'elenco c'è; i modelli
    con una domanda hanno la cornice, quindi la finestra; le due di Turni sono in turni.js, con chiedi(); la tabella del
    LEGGIMI dice quante sono e a che riga sta ognuna."""
    problemi, trovate = confronta_elenco(modelli())
    assert not problemi, problemi
    tabella = tabella_del_leggimi()
    assert not confronta_tabella(modelli(), tabella), confronta_tabella(modelli(), tabella)
    assert tabella.startswith(' (%d nei modelli, 2 in `turni.js`' % len(trovate)), tabella[:60]
    turni = open(os.path.join(CARTELLA, 'static', 'turni.js'), encoding='utf-8').read()
    for pezzo in DOMANDE_TURNI:
        assert pezzo in turni, pezzo
    assert turni.count('window.chiedi(') == 2, turni.count('window.chiedi(')
    base = modelli()['base.html']
    assert '{% block domanda %}{% include "_domanda.html" %}{% endblock %}' in base
    assert base.index('{%- if _menu %}\n{% include "_tasti.html" %}') < base.index('{% block domanda %}')
    fuori = [e for e in ELENCO if e[4] is None]
    return '%d domande nei modelli (%d con il segno nel server, %d fuori) e 2 in turni.js' % (
        len(trovate), len(ELENCO) - len(fuori), len(fuori))


def g_elenco():
    """Il gemello: una domanda tolta, una in più, un verbo cambiato, una domanda in un modello senza menu si vedono;
    così una riga che manca nella tabella del LEGGIMI."""
    testi = modelli()
    senza = dict(testi, **{'serie.html': testi['serie.html'].replace(' data-conferma=', ' data-x=')})
    assert any('sparita' in p and 'serie.html' in p for p in confronta_elenco(senza)[0]), confronta_elenco(senza)[0]
    piu = dict(testi, **{'oggi.html': testi['oggi.html'] + '<button data-conferma="Eliminare tutto?">X</button>'})
    assert any('fuori elenco' in p and 'oggi.html' in p for p in confronta_elenco(piu)[0])
    verbo = dict(testi, **{'modulo.html': testi['modulo.html'].replace('data-conferma-si="Elimina"', 'data-conferma-si="Sì"')})
    assert any('il sì dice' in p for p in confronta_elenco(verbo)[0])
    senza_menu = dict(testi, **{'modulo.html': '{% block menu %}{% endblock %}' + testi['modulo.html']})
    assert any('non ha la finestra' in p for p in confronta_elenco(senza_menu)[0])
    tabella = tabella_del_leggimi()
    una = re.search(r'`(\w+\.html:\d+)`', tabella).group(1)
    assert confronta_tabella(testi, tabella.replace('`%s`' % una, '')) == [una], una


# ---------------------------------------------------------------- i moduli letti dalla pagina, come li manda il browser
class Pagina(HTMLParser):
    """I moduli della pagina con i loro campi, e i pezzi con data-conferma (bottoni e moduli)."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.moduli = []                 # {'attr': {...}, 'campi': [(tag, attr)], 'testi': {indice: testo}}
        self.domande = []                # (attr del pezzo, indice del modulo o id del modulo, tag)
        self.fuori = []                  # campi fuori dai moduli con form="id": (id, tag, attr)
        self._modulo = None
        self._area = None                # [attr, testo] della textarea aperta
        self._tendina = None
        self.finestra = 0

    def handle_starttag(self, tag, attrs):
        a = {k: (v if v is not None else '') for k, v in attrs}
        if tag == 'dialog' and a.get('id') == 'domanda':
            self.finestra += 1
        if tag == 'form':
            self._modulo = {'attr': a, 'campi': []}
            self.moduli.append(self._modulo)
            if 'data-conferma' in a:
                self.domande.append((a, len(self.moduli) - 1, 'form'))
            return
        if tag in ('input', 'button', 'select', 'textarea', 'option'):
            if tag == 'option':
                if self._tendina is not None:
                    self._tendina[1].append(a)
                return
            campo = [tag, a, []] if tag == 'select' else [tag, a]
            if tag == 'select':
                self._tendina = campo[1:]
                campo = [tag, a, self._tendina[1]]
            if tag == 'textarea':
                self._area = [a, '']
                campo = [tag, a, self._area]
            if a.get('form'):
                self.fuori.append((a['form'], campo))
            elif self._modulo is not None:
                self._modulo['campi'].append(campo)
            if tag == 'button' and 'data-conferma' in a:
                self.domande.append((a, a.get('form') or (len(self.moduli) - 1 if self._modulo is not None else None),
                                     'button'))

    def handle_endtag(self, tag):
        if tag == 'form':
            self._modulo = None
        elif tag == 'select':
            self._tendina = None
        elif tag == 'textarea':
            self._area = None

    def handle_data(self, data):
        if self._area is not None:
            self._area[1] += data

    def modulo(self, chi):
        if isinstance(chi, int):
            m = self.moduli[chi]
        else:
            m = next(x for x in self.moduli if x['attr'].get('id') == chi)
        campi = list(m['campi']) + [c for i, c in self.fuori if i == m['attr'].get('id')]
        return m['attr'], campi


def dati_del_modulo(campi, premuto, spunte=()):
    """I campi come li manda il browser: hidden e testo con il valore, caselle e scelte solo se spuntate (o in
    spunte), le tendine con la scelta, le aree di testo, e fra i bottoni solo quello premuto."""
    d = MultiDict()
    for c in campi:
        tag, a = c[0], c[1]
        nome = a.get('name')
        if not nome or 'disabled' in a:
            continue
        if tag == 'input':
            tipo = (a.get('type') or 'text').lower()
            if tipo in ('submit', 'button', 'image', 'reset', 'file'):
                if tipo == 'submit' and a is premuto:
                    d.add(nome, a.get('value', ''))
                continue
            if tipo in ('checkbox', 'radio'):
                if 'checked' in a or nome in spunte:
                    d.add(nome, a.get('value', 'on'))
                continue
            d.add(nome, a.get('value', ''))
        elif tag == 'button':
            if a is premuto:
                d.add(nome, a.get('value', ''))
        elif tag == 'select':
            scelte = c[2]
            scelta = [o for o in scelte if 'selected' in o] or scelte[:1]
            for o in scelta:
                d.add(nome, o.get('value', ''))
        elif tag == 'textarea':
            d.add(nome, c[2][1].lstrip('\n'))
    return d


def leggi_domanda(pagina, testo, azione=None, campo=None, id_modulo=None):
    """(attr del pezzo, indirizzo, metodo, campi) della domanda con quel testo (un'espressione intera) nella pagina;
    con più domande uguali (le righe di una tabella) quella del modulo che va ad azione, o che ha il campo
    (nome, valore), o con quell'id."""
    p = Pagina()
    p.feed(pagina)
    trovate = []
    for a, dove_, tag in p.domande:
        if not re.fullmatch(testo, a['data-conferma']):
            continue
        attr_m, campi = p.modulo(dove_)
        if tag == 'form':
            bottoni = [c[1] for c in campi if c[0] == 'button' and (c[1].get('type') or 'submit') == 'submit']
            premuto = bottoni[0] if bottoni else None
        else:
            premuto = a
        indirizzo = (premuto or {}).get('formaction') or attr_m.get('action') or ''
        valori = {(c[1].get('name'), c[1].get('value')) for c in campi if c[0] == 'input'}
        if (azione is None or azione in indirizzo) and (campo is None or tuple(campo) in valori) and \
                (id_modulo is None or attr_m.get('id') == id_modulo):
            trovate.append((a, premuto, indirizzo, (attr_m.get('method') or 'get').lower(), campi))
    assert len(trovate) == 1, 'domande %r trovate: %d (pagina con %d domande: %s)' % (
        testo, len(trovate), len(p.domande), [x[0]['data-conferma'][:40] for x in p.domande][:6])
    assert p.finestra == 1, 'la finestra delle domande c\'è %d volte' % p.finestra
    return trovate[0]


# ---------------------------------------------------------------- lo stato del programma: database e file rovinati
def stato():
    """Il database riga per riga (iterdump di SQLite) e i file rovinati messi da parte."""
    con = sqlite3.connect(DB)
    try:
        righe = list(con.iterdump())
    finally:
        con.close()
    cartella = os.path.join(backup.cartella_predefinita(DB), backup.DANNEGGIATI)
    file_ = sorted(os.listdir(cartella)) if os.path.isdir(cartella) else []
    return righe, file_


def differenze(prima, dopo):
    a, b = set(prima[0]), set(dopo[0])
    return sorted(a - b)[:3] + sorted(b - a)[:3] + ([('file', prima[1], dopo[1])] if prima[1] != dopo[1] else [])


def uno(modello, **dove_):
    s = S()
    try:
        q = select(modello)
        for k, v in dove_.items():
            q = q.where(getattr(modello, k) == v)
        return s.scalars(q.order_by(modello.id)).first()
    finally:
        s.close()


def aggiungi(*oggetti):
    s = S()
    try:
        s.add_all(oggetti)
        s.commit()
        return [o.id for o in oggetti]
    finally:
        s.close()


def c_esiste(modello, oid):
    s = S()
    try:
        return s.get(modello, oid) is not None
    finally:
        s.close()


def via(modello, oid):
    """Il controllo «fatto» per una cancellazione: l'oggetto non c'è più."""
    return lambda: not c_esiste(modello, oid)


OGGI = date.today()
PRIMA_STRUTTURA = 1


# ------------------------------------------------------------- i 25 casi (uno per richiesta, più i rami di scheda.html)
def caso_svuota():
    cartella = os.path.join(backup.cartella_predefinita(DB), backup.DANNEGGIATI)
    os.makedirs(cartella, exist_ok=True)
    for nome in ('danneggiato-2020-01-01_000000.db', 'danneggiato-2020-01-02_000000.db'):
        with open(os.path.join(cartella, nome), 'wb') as f:
            f.write(b'rovinato')
    return dict(pagina='/autoriparazione', testo=ELENCO[0][1], verbo='Cancella i file',
                fatto=lambda: not os.listdir(cartella))


def caso_annulla_pagamento(pagina_cassa):
    def p():
        s = S()
        a = s.scalars(select(Appuntamento).where(Appuntamento.pagato_cent != None).order_by(Appuntamento.id)).first()
        aid, giorno = a.id, a.inizio.date().isoformat()
        s.close()

        def fatto():
            s2 = S()
            try:
                return s2.get(Appuntamento, aid).pagato_cent is None
            finally:
                s2.close()
        pagina = '/cassa/%s?struttura=%d' % (giorno, PRIMA_STRUTTURA) if pagina_cassa else '/appuntamento/%d' % aid
        return dict(pagina=pagina, testo=r'Annullare il pagamento\?', verbo='Annulla il pagamento',
                    azione='/appuntamento/%d/pagamento' % aid, fatto=fatto)
    return p


def caso_cosa_da_fare():
    x, = aggiungi(Attivita(testo='Richiamare la signora Esempietti (prova delle domande)', per_il=OGGI))
    return dict(pagina='/cose-da-fare', testo=r'Eliminare\?', verbo='Elimina', azione='/cose-da-fare/%d/elimina' % x,
                fatto=via(Attivita, x))


def caso_allegato():
    s = S()
    g = s.scalars(select(AllegatoRegola).order_by(AllegatoRegola.id)).first()
    gid, rid = g.id, g.regola_id
    s.close()
    return dict(pagina='/invii/regole/%d' % rid, testo=r"Togliere questo allegato dall'email\?", verbo='Togli',
                id_modulo='togli-%d' % gid, fatto=via(AllegatoRegola, gid))


def caso_regola():
    rid, = aggiungi(RegolaEmail(nome='Regola delle domande (prova)', oggetto='Prova', testo='Prova'))
    return dict(pagina='/invii/regole/%d' % rid, testo=ELENCO[4][1], verbo='Elimina', fatto=via(RegolaEmail, rid))


def caso_attesa():
    pid = uno(Paziente).id
    xid, = aggiungi(Attesa(paziente_id=pid, note='prova delle domande'))
    return dict(pagina='/attesa/%d' % xid, testo=r'Togliere la richiesta dalla lista\?', verbo='Togli',
                fatto=via(Attesa, xid))


def caso_registro_dove():
    x = uno(Indirizzato)
    mese = x.quando.strftime('%Y-%m')
    return dict(pagina='/dove-si-fa/registro?mese=%s' % mese, testo=r'Togliere questa riga dal registro\?',
                verbo='Togli', azione='/dove-si-fa/indirizzati/%d/togli' % x.id, fatto=via(Indirizzato, x.id))


def caso_tipo_turno():
    tid, = aggiungi(TipoTurno(codice='QD', nome='Prova delle domande', categoria='LAVORO', attivo=True))
    return dict(pagina='/personale/tipi?tipo=%d' % tid, testo=r'Eliminare il tipo QD\?', verbo='Elimina',
                fatto=via(TipoTurno, tid))


def caso_ripristina():
    s = S()
    cartella = viste.cartella_effettiva(s, DB)
    s.close()
    finale = backup.esegui(DB, cartella)
    copia = os.path.basename(finale)
    # dopo la copia, un paziente nuovo: la copia rimessa non lo ha
    pid, = aggiungi(Paziente(cognome='Dopolacopia', nome='Ada'))
    return dict(pagina='/impostazioni', testo=ELENCO[9][1],
                verbo='Ripristina', spunte=('conferma',), campo=('nome', copia), fatto=via(Paziente, pid))


def caso_serie():
    s = S()
    a = s.scalars(select(Appuntamento).where(Appuntamento.paziente_id != None).order_by(Appuntamento.id)).first()
    base = dict(risorsa_id=a.risorsa_id, operatore_id=a.operatore_id, paziente_id=a.paziente_id,
                prestazione_id=a.prestazione_id)
    s.close()
    inizio = datetime.combine(OGGI + timedelta(days=200), time(9, 0))
    ids = aggiungi(*[Appuntamento(inizio=inizio + timedelta(days=7 * k), fine=inizio + timedelta(days=7 * k, minutes=30),
                                  stato='PRENOTATO', serie='d0ad0a00', **base) for k in range(3)])

    def fatto():
        s2 = S()
        try:
            return [s2.get(Appuntamento, i).stato for i in ids] == ['DISDETTO'] * 3
        finally:
            s2.close()
    return dict(pagina='/serie/d0ad0a00', testo=r'Disdire questo e tutti i successivi della serie\?', verbo='Disdici',
                campo=('dal', str(ids[0])), fatto=fatto)


def caso_invio():
    a = uno(Appuntamento)
    xid, = aggiungi(Invio(canale='EMAIL', motivo='PROMEMORIA', destinatario='prova.domande@example.it',
                          appuntamento_id=a.id, stato='DA_INVIARE', prossimo=datetime.now() + timedelta(days=30)))

    def fatto():
        s = S()
        try:
            return s.get(Invio, xid).stato == 'ANNULLATO'
        finally:
            s.close()
    return dict(pagina='/invii', testo=r'Annullare questo messaggio\?', verbo='Annulla il messaggio',
                campo=('invio', str(xid)), fatto=fatto)


def caso_appuntamento():
    a = uno(Appuntamento)
    inizio = datetime.combine(OGGI + timedelta(days=210), time(10, 0))
    aid, = aggiungi(Appuntamento(inizio=inizio, fine=inizio + timedelta(minutes=30), stato='PRENOTATO',
                                 risorsa_id=a.risorsa_id, operatore_id=a.operatore_id))
    return dict(pagina='/appuntamento/%d' % aid, testo=ELENCO[12][1], verbo='Elimina', fatto=via(Appuntamento, aid))


def caso_paziente():
    pid, = aggiungi(Paziente(cognome='Senzappuntamenti', nome='Ugo'))
    return dict(pagina='/pazienti/%d' % pid, testo=r'Eliminare questa scheda\?', verbo='Elimina',
                fatto=via(Paziente, pid))


def caso_documento():
    d = uno(Documento)
    return dict(pagina='/pazienti/%d' % d.paziente_id, testo=r'Eliminare il documento\?', verbo='Elimina',
                azione='/documenti/%d/elimina' % d.id, fatto=via(Documento, d.id))


def caso_persona():
    pid, = aggiungi(Persona(cognome="D'Esempio", nome='Domanda', ruolo='OSS', attiva=True))
    return dict(pagina='/personale/persone/%d' % pid, testo=r"Eliminare D'Esempio Domanda\?", verbo='Elimina',
                fatto=via(Persona, pid))


def caso_sposta():
    s = S()
    # un medico con appuntamenti attivi nei prossimi giorni e i turni per spostarli
    adesso = datetime.now()
    a = s.scalars(select(Appuntamento).where(Appuntamento.inizio > adesso + timedelta(days=1),
                                             Appuntamento.stato == 'PRENOTATO', Appuntamento.paziente_id != None)
                  .order_by(Appuntamento.inizio)).first()
    medico, giorno, aid, prima = a.operatore_id, a.inizio.date(), a.id, a.inizio
    s.close()

    def fatto():
        s2 = S()
        try:
            return s2.get(Appuntamento, aid).inizio != prima
        finally:
            s2.close()
    return dict(pagina='/sposta?medico=%d&dal=%s&al=%s' % (medico, giorno.isoformat(), giorno.isoformat()),
                testo=r'Spostare gli appuntamenti selezionati\?', verbo='Sposta', fatto=fatto)


def caso_modulo():
    mid, = aggiungi(ModuloStampa(nome='Modulo delle domande (prova)', testo='Prova', firma=False))
    return dict(pagina='/moduli/%d' % mid, testo=r'Eliminare il modulo\?', verbo='Elimina', fatto=via(ModuloStampa, mid))


def caso_togli_turno():
    s = S()
    st = s.get(Struttura, PRIMA_STRUTTURA)
    stanza = next(r for r in st.risorse if r.attiva and r.tipo != 'SALA_OPERATORIA') if hasattr(st, 'risorse') else None
    s.close()
    lunedi = OGGI - timedelta(days=OGGI.weekday()) + timedelta(days=21)
    oid, = aggiungi(Operatore(cognome='Domandini', nome='Ivo', attivo=True))
    tid, = aggiungi(Turno(operatore_id=oid, risorsa_id=stanza.id, giorno_settimana=2, ora_inizio=time(15, 0),
                          ora_fine=time(19, 0), valido_da=lunedi + timedelta(days=2), valido_a=lunedi + timedelta(days=2)))
    return dict(pagina='/ambulatori/settimana/%s?struttura=%d' % (lunedi.isoformat(), PRIMA_STRUTTURA),
                testo=r'Togliere Domandini Ivo da .+, da questa settimana in poi\? Le settimane già fatte restano come '
                      r'erano\.', verbo='Togli', fatto=via(Turno, tid))


def caso_tariffario():
    tid, = aggiungi(Tariffario(nome="Tariffario dell'esempio (domande)"))
    return dict(pagina='/cassa/tariffari/%d' % tid, testo=ELENCO[20][1], verbo='Elimina', fatto=via(Tariffario, tid))


def caso_appunto():
    xid, = aggiungi(Appunto(testo='Appunto delle domande (prova)', struttura_id=PRIMA_STRUTTURA, cognome='Provolo'))
    return dict(pagina='/da-confermare', testo=r"Eliminare l'appunto\?", verbo='Elimina',
                azione='/da-confermare/%d/elimina' % xid, fatto=via(Appunto, xid))


def caso_scheda(tipo):
    def p():
        if tipo == 'medico':
            oid, = aggiungi(Operatore(cognome='Eliminabile', nome='Medico', attivo=True))
            return dict(pagina='/anagrafiche/medici/%d' % oid, testo=r'Eliminare questo medico\?.*', verbo='Elimina',
                        fatto=via(Operatore, oid))
        if tipo == 'stanza':
            rid, = aggiungi(Risorsa(nome='Stanza delle domande', struttura_id=PRIMA_STRUTTURA))
            return dict(pagina='/anagrafiche/stanze/%d' % rid, testo=r'Eliminare questa stanza\?', verbo='Elimina',
                        fatto=via(Risorsa, rid))
        if tipo == 'prestazione':
            pid, = aggiungi(Prestazione(nome='Prestazione delle domande'))
            return dict(pagina='/anagrafiche/prestazioni/%d' % pid, testo=r'Eliminare questa prestazione\?',
                        verbo='Elimina', fatto=via(Prestazione, pid))
        if tipo == 'turno':
            s = S()
            r = s.scalars(select(Risorsa).where(Risorsa.struttura_id == PRIMA_STRUTTURA).order_by(Risorsa.id)).first()
            rid = r.id
            s.close()
            oid, = aggiungi(Operatore(cognome='Turnista', nome='Domanda', attivo=True))
            tid, = aggiungi(Turno(operatore_id=oid, risorsa_id=rid, giorno_settimana=5, ora_inizio=time(16, 0),
                                  ora_fine=time(18, 0), valido_da=OGGI + timedelta(days=300)))
            return dict(pagina='/anagrafiche/turni/%d' % tid, testo=r'Eliminare questo turno\?.*', verbo='Elimina',
                        fatto=via(Turno, tid))
        if tipo == 'struttura':
            sid, = aggiungi(Struttura(nome='Struttura delle domande', attiva=True))
            return dict(pagina='/anagrafiche/strutture/%d' % sid, testo=r'Eliminare questa struttura\?.*',
                        verbo='Elimina', fatto=via(Struttura, sid))
        if tipo == 'assenza':
            x = uno(Assenza)
            return dict(pagina='/anagrafiche/assenze/%d' % x.id, testo=r'Eliminare questa assenza\?.*',
                        verbo='Elimina', fatto=via(Assenza, x.id))
        x = uno(Chiusura)
        return dict(pagina='/anagrafiche/chiusure/%d' % x.id, testo=r'Eliminare questa chiusura\?.*', verbo='Elimina',
                    fatto=via(Chiusura, x.id))
    return p


def caso_utente():
    r = C.post('/configura/accessi', data={'azione': 'nuovo', 'nome': 'Domanda Fintini', 'password': 'scala di legno chiaro'},
               headers=CASA)
    assert r.status_code == 302, r.status_code
    PM.avvisi(C)
    s = S()
    uid = next(u['id'] for u in accessi.configurazione(s)['utenti'] if u['nome'] == 'Domanda Fintini')
    s.close()

    def fatto():
        s2 = S()
        try:
            return all(u['id'] != uid for u in accessi.configurazione(s2)['utenti'])
        finally:
            s2.close()
    return dict(pagina='/configura/accessi?aperto=%s' % uid, testo=r'Togliere l’utente Domanda Fintini\? Non potrà più '
                r'entrare dagli altri PC\.', verbo='Togli', fatto=fatto)


def caso_cruscotto(testo, verbo, chiave, valore):
    """Una domanda del cruscotto online (Configura): fatto quando l'impostazione vale quello che scrive il «Sì»."""
    def p():
        def fatto():
            s = S()
            try:
                return leggi_impostazione(s, 'cruscotto_' + chiave) == valore
            finally:
                s.close()
        return dict(pagina='/configura/cruscotto-online', testo=testo, verbo=verbo, fatto=fatto)
    return p


CASI = [
    ('svuota i file rovinati (Controllo del programma)', caso_svuota),
    ('annulla il pagamento dalla Cassa', caso_annulla_pagamento(True)),
    ('elimina una cosa da fare', caso_cosa_da_fare),
    ("togli l'allegato di una regola email", caso_allegato),
    ('elimina una regola email', caso_regola),
    ("togli una richiesta dalla lista d'attesa", caso_attesa),
    ('togli una riga del registro di Dove si fa', caso_registro_dove),
    ('elimina un tipo di turno', caso_tipo_turno),
    ('ripristina una copia', caso_ripristina),
    ('disdici la serie', caso_serie),
    ('annulla un messaggio in coda', caso_invio),
    ('elimina un appuntamento', caso_appuntamento),
    ("annulla il pagamento dall'appuntamento", caso_annulla_pagamento(False)),
    ('elimina la scheda di un paziente', caso_paziente),
    ('elimina un documento del paziente', caso_documento),
    ('elimina una persona dei turni', caso_persona),
    ('sposta gli appuntamenti a blocchi', caso_sposta),
    ('elimina un modulo da stampare', caso_modulo),
    ('togli un medico dalla pianificazione della settimana', caso_togli_turno),
    ('elimina un tariffario', caso_tariffario),
    ('elimina un appunto', caso_appunto),
] + [('elimina dalle anagrafiche: %s' % t, caso_scheda(t))
     for t in ('medico', 'stanza', 'prestazione', 'turno', 'struttura', 'assenza', 'chiusura')] + [
    ('togli un utente degli altri PC', caso_utente),
    ('cambia la chiave del cruscotto online', caso_cruscotto(r'Cambiare la chiave del Reparto\?.*', 'Cambia la chiave',
                                                             'generazione_reparto', '1')),
    ('togli i dati del cruscotto online da internet', caso_cruscotto(ELENCO[25][1], 'Togli i dati', 'togli', '1')),
]


PROVATE = []                     # (testo della domanda, [fermate della richiesta senza segno]) di ogni caso


def manda(attr, premuto, indirizzo, metodo, campi, pagina, caso, con_segno):
    assert metodo == 'post', metodo
    dati = dati_del_modulo(campi, premuto, caso.get('spunte', ()))
    if caso.get('campo'):
        nome, valore = caso['campo']
        assert valore in dati.getlist(nome), (nome, valore, dati.getlist(nome))
    assert 'risposta' not in dati, 'il segno è già nel modulo: lo deve mettere solo il «Sì» (static/domande.js)'
    if con_segno:
        dati.add(*comune.RISPOSTA_SI)
    return C.post(indirizzo or pagina, data=dati, headers=CASA)


def controlla_caso(fai):
    def p():
        caso = fai()
        r = C.get(caso['pagina'])
        assert r.status_code == 200, (caso['pagina'], r.status_code)
        PM.avvisi(C)
        pagina = r.get_data(as_text=True)
        attr, premuto, indirizzo, metodo, campi = leggi_domanda(pagina, caso['testo'], caso.get('azione'),
                                                                caso.get('campo'), caso.get('id_modulo'))
        assert attr.get('data-conferma-si') == caso['verbo'], (attr.get('data-conferma-si'), caso['verbo'])
        assert not caso['fatto'](), 'già fatto prima della prova'
        # senza il segno: niente cambia, e lo dice in rosso
        prima = stato()
        da = len(FERMATE)
        r = manda(attr, premuto, indirizzo, metodo, campi, caso['pagina'], caso, False)
        fermate = FERMATE[da:]
        PROVATE.append((attr['data-conferma'], fermate))
        dopo = stato()
        rossi = PM.avvisi(C, r, 'errore')
        assert r.status_code in (200, 302), r.status_code
        assert prima == dopo, 'senza risposta=si è cambiato: %s' % (differenze(prima, dopo),)
        assert comune.NON_CAMBIATO in rossi, rossi or PM.avvisi(C)
        assert fermate, 'nessun controllo del segno ha fermato la richiesta'
        assert not caso['fatto']()
        # il gemello: lo stesso modulo con il segno fa quello che faceva prima del «Sì»
        r = manda(attr, premuto, indirizzo, metodo, campi, caso['pagina'], caso, True)
        tutti = PM.avvisi(C, r)
        assert r.status_code in (200, 302), r.status_code
        assert caso['fatto'](), 'con risposta=si non è cambiato: %s' % tutti[:200]
        assert comune.NON_CAMBIATO not in tutti, tutti
        assert stato() != dopo
        return '%s → %s' % (caso['pagina'].split('?')[0], (indirizzo or caso['pagina']).split('?')[0])
    return p


def p_fuori_dal_segno():
    """Restano fuori dal segno l'importazione (fa prima la copia di sicurezza: nessun controllo in importa.py) e il
    «Togli» di Dove si fa chiesto da dove.js in JSON, l'«Annulla» subito dopo «Segna» (gemello: lo stesso indirizzo dal
    modulo del registro senza segno non toglie niente)."""
    import importa
    sorgente = open(importa.__file__, encoding='utf-8').read()
    assert 'senza_risposta' not in sorgente and 'risposto_si' not in sorgente
    s = S()
    x = s.scalars(select(Indirizzato).order_by(Indirizzato.id.desc())).first()
    xid = x.id
    s.close()
    prima = stato()
    C.post('/dove-si-fa/indirizzati/%d/togli' % xid, data={'torna': '/dove-si-fa/registro'}, headers=CASA)
    assert stato() == prima and comune.NON_CAMBIATO in PM.avvisi(C, None, 'errore'), 'gemello: dal modulo senza segno'
    r = C.post('/dove-si-fa/indirizzati/%d/togli' % xid, json={}, headers=dict(CASA, **{'X-Richiesta': 'dove'}))
    assert r.status_code == 200 and r.get_json() == {'tolto': xid} and not c_esiste(Indirizzato, xid), r.status_code


def p_notifica_senza_segno():
    """«Elimina» di una cosa da fare chiesto come una notifica (X-Richiesta: notifica, il JSON della campanella, che ha
    solo Fatto e Domani): senza segno non cambia niente e lo dice nel JSON, senza un messaggio in sospeso."""
    x, = aggiungi(Attivita(testo='Notifica delle domande (prova)', per_il=OGGI))
    prima = stato()
    r = C.post('/cose-da-fare/%d/elimina' % x, headers=dict(CASA, **{'X-Richiesta': 'notifica'}))
    assert r.status_code == 200 and r.get_json() == {'ok': False, 'errore': comune.NON_CAMBIATO}, r.get_data()[:200]
    assert stato() == prima and PM.avvisi(C) == ''
    r = C.post('/cose-da-fare/%d/fatto' % x, headers=dict(CASA, **{'X-Richiesta': 'notifica'}))
    assert r.get_json() == {'ok': True}, 'gemello: Fatto della campanella non vuole il segno'


def chiamate_del_codice(testi):
    """{(file, riga)} delle chiamate a senza_risposta() e risposto_si() nei sorgenti (con ast: anche comune.x())."""
    uscita = set()
    for nome, sorgente in testi.items():
        for n in ast.walk(ast.parse(sorgente)):
            if isinstance(n, ast.Call):
                f = n.func
                chiamata = f.id if isinstance(f, ast.Name) else f.attr if isinstance(f, ast.Attribute) else None
                if chiamata in ('senza_risposta', 'risposto_si'):
                    uscita.add((nome, n.lineno))
    return uscita


def sorgenti_del_programma():
    """{file: testo} dei file .py del programma (non le prove, non comune.py che le definisce)."""
    return {n: open(os.path.join(CARTELLA, n), encoding='utf-8').read() for n in sorted(os.listdir(CARTELLA))
            if n.endswith('.py') and not n.startswith(('prove', 'campagna', 'aiuti_browser')) and n != 'comune.py'}


def confronta_controlli(chiamate, provate, elenco=ELENCO):
    """Cosa non torna fra le chiamate del codice, le fermate dei casi e l'elenco (vuoto: tutto torna)."""
    problemi = []
    fermate = {(f, r) for _, ff in provate for f, r, _ in ff}
    for f, r in sorted(chiamate - fermate):
        problemi.append('%s:%d controlla il segno, ma nessun caso lo prova' % (f, r))
    for f, r in sorted(fermate - chiamate):
        problemi.append('%s:%d ha fermato una richiesta, ma il codice non lo dice' % (f, r))
    coperte = set()
    for testo, ff in provate:
        pagine = {e for _, _, e in ff}
        voci = [i for i, e in enumerate(elenco) if e[4] and re.fullmatch(e[1], unescape(testo))]
        giuste = [i for i in voci if any(p == elenco[i][4] or p.startswith(elenco[i][4] + '.') for p in pagine)]
        if not giuste:
            problemi.append('la domanda %r è stata fermata da %s, non dalla pagina dell\'elenco (%s)' % (
                testo[:50], sorted(pagine), [elenco[i][4] for i in voci]))
        coperte.update(giuste)
    for i, e in enumerate(elenco):
        if e[4] and i not in coperte:
            problemi.append('la domanda %r (%s) non è stata fermata senza il segno' % (e[1][:50], e[4]))
    return problemi


def p_un_controllo_per_richiesta():
    """L'elenco dei controlli del segno preso dal codice: ogni chiamata a senza_risposta() o risposto_si() nei file del
    programma ha fermato una delle richieste senza segno dei casi; ognuna delle domande dell'elenco con il segno è stata
    fermata dalla sua pagina (request.endpoint); e i casi sono 31 (le 25 domande, sette rami di scheda.html, la cassa da
    due pagine)."""
    chiamate = chiamate_del_codice(sorgenti_del_programma())
    problemi = confronta_controlli(chiamate, PROVATE)
    assert not problemi, problemi
    assert len(CASI) == 31 and len(PROVATE) == 31, (len(CASI), len(PROVATE))
    return '%d chiamate in %d file, tutte provate; %d domande con il segno' % (
        len(chiamate), len({f for f, _ in chiamate}), len([e for e in ELENCO if e[4]]))


def g_un_controllo_per_richiesta():
    """I gemelli: ast trova le chiamate anche come comune.x(); una chiamata nuova senza caso, una domanda dell'elenco
    senza fermata e una fermata da un'altra pagina si vedono."""
    finto = {'x.py': 'if senza_risposta():\n    pass\nok = comune.risposto_si()\nsenza_risposta\n'}
    assert chiamate_del_codice(finto) == {('x.py', 1), ('x.py', 3)}, chiamate_del_codice(finto)
    chiamate = chiamate_del_codice(sorgenti_del_programma())
    nuova = chiamate | {('segreteria.py', 99999)}
    assert any('99999' in p for p in confronta_controlli(nuova, PROVATE))
    senza = [x for x in PROVATE if not re.fullmatch(ELENCO[10][1], x[0])]          # la serie
    assert any('non è stata fermata' in p and 'segreteria.serie' in p for p in confronta_controlli(chiamate, senza))
    altra = [(t_, [(f, r, 'viste.impostazioni') for f, r, _ in ff]) if re.fullmatch(r'Eliminare\?', t_) else (t_, ff)
             for t_, ff in PROVATE]
    assert any('non dalla pagina dell' in p for p in confronta_controlli(chiamate, altra))


# ---------------------------------------------------------------- la checklist e la campanella
def blocco_checklist(sorgente):
    """Il pezzo della checklist pre-operatoria di gestionale.js (fino al pezzo dopo)."""
    i = sorgente.index('checklist pre-operatoria')
    return sorgente[i:sorgente.index('/* ----', i)]


def problemi_checklist(pezzo):
    problemi = []
    for atteso in ("window.avvisa(e && e.motivo ? 'Checklist non salvata: ' + e.motivo",
                   "'Checklist non salvata: il programma non risponde. Riprovare.', 'errore')",
                   'casella.checked = !casella.checked', "e.motivo = d && d.errore"):
        if atteso not in pezzo:
            problemi.append('manca: %s' % atteso)
    if any(x in pezzo for x in FINESTRELLE):
        problemi.append('una finestrella del browser')
    return problemi


def p_checklist():
    """La checklist non salvata (gestionale.js) è un messaggio rosso in basso: avvisa(…, 'errore') con il motivo che dice
    il programma (il JSON «errore», dagli altri PC «solo guardare») o «il programma non risponde», e la casella torna
    com'era. Il programma: con una voce che c'è risponde il JSON del conto (niente messaggio); con una che non c'è 400,
    senza JSON (il messaggio dice «il programma non risponde»)."""
    pezzo = blocco_checklist(open(os.path.join(CARTELLA, 'static', 'gestionale.js'), encoding='utf-8').read())
    assert not problemi_checklist(pezzo), problemi_checklist(pezzo)
    s = S()
    import sala
    voci = sala.voci_checklist(s)
    a = s.scalars(select(Appuntamento).join(Risorsa, Appuntamento.risorsa_id == Risorsa.id)
                  .where(Risorsa.tipo == 'SALA_OPERATORIA').order_by(Appuntamento.id)).first()
    aid = a.id
    s.close()
    fetch = dict(CASA, **{'X-Richiesta': 'fetch'})
    r = C.post('/appuntamento/%d/checklist' % aid, data={'voce': voci[0], 'fatto': '1'}, headers=fetch)
    assert r.status_code == 200 and set(r.get_json()) >= {'fatte', 'totale', 'completa'}, r.get_data()[:200]
    r = C.post('/appuntamento/%d/checklist' % aid, data={'voce': 'una voce che non c\'è', 'fatto': '1'}, headers=fetch)
    assert r.status_code == 400 and r.get_json(silent=True) is None, r.status_code
    C.post('/appuntamento/%d/checklist' % aid, data={'voce': voci[0], 'fatto': '0'}, headers=fetch)
    PM.avvisi(C)


def g_checklist():
    """Il gemello: la checklist della 1.12 (la finestrella del browser) e un messaggio senza il rosso si vedono."""
    vecchio = "casella.checked = !casella.checked;\n alert(e && e.motivo ? 'Checklist non salvata: ' + e.motivo : 'x');"
    assert problemi_checklist(vecchio)
    pezzo = blocco_checklist(open(os.path.join(CARTELLA, 'static', 'gestionale.js'), encoding='utf-8').read())
    assert problemi_checklist(pezzo.replace("Riprovare.', 'errore')", "Riprovare.', 'ok')"))


CAMPI_AVVISO = {'chiave': str, 'titolo': str, 'testo': str, 'link': str, 'livello': str, 'azioni': list}


def problemi_avvisi(lista):
    """Cosa manca agli avvisi di /notifiche.json perché static/avvisi.js li scriva come sono."""
    problemi = []
    if not isinstance(lista, list):
        return ['non è un elenco']
    for n in lista:
        for k, tipo in CAMPI_AVVISO.items():
            if not isinstance(n.get(k), tipo) or (k in ('chiave', 'titolo') and not n.get(k)):
                problemi.append('%r: %s' % (n.get('chiave'), k))
        if n.get('livello') not in ('normale', 'errore'):
            problemi.append('%r: livello %r' % (n.get('chiave'), n.get('livello')))
        for x in n.get('azioni') or []:
            if not (isinstance(x, dict) and x.get('etichetta') and str(x.get('url', '')).startswith('/')):
                problemi.append('%r: azione %r' % (n.get('chiave'), x))
    return problemi


def p_campanella():
    """La campanella mostra quello che dice /notifiche.json: in una pagina di ogni struttura c'è la campanella
    (data-cornice) con il pannello id="notifiche" vuoto (lo riempie lo script, mai il programma) e l'indirizzo degli
    avvisi di quella struttura; ogni avviso ha i campi che avvisi.js scrive (e solo quelli che legge: chiave, titolo,
    testo, link, livello, azioni), e le sue azioni («Fatto», «Domani») rispondono alla richiesta della campanella
    (X-Richiesta: notifica) con {"ok": true}."""
    script = open(os.path.join(CARTELLA, 'static', 'avvisi.js'), encoding='utf-8').read()
    for k in CAMPI_AVVISO:
        assert 'n.%s' % k in script, 'avvisi.js non legge %s' % k
    assert 'x.etichetta' in script and "'X-Richiesta': 'notifica'" in script
    s = S()
    strutture = [x.id for x in s.scalars(select(Struttura).where(Struttura.attiva == True).order_by(Struttura.id))]
    s.close()
    visti = 0
    for sid in strutture:
        t = C.get('/giorno/%s?struttura=%d' % (OGGI.isoformat(), sid)).get_data(as_text=True)
        PM.avvisi(C)
        campanella = re.search(r'<div[^>]*data-cornice="campanella".*?</div>', t, re.S)
        assert campanella, 'struttura %d: la campanella non c\'è' % sid
        pannello = re.search(r'<section[^>]*id="notifiche"[^>]*>(.*?)</section>', campanella.group(0), re.S)
        indirizzo = unescape(re.search(r'<section[^>]*id="notifiche"[^>]*data-indirizzo="([^"]+)"',
                                       campanella.group(0)).group(1))
        assert pannello and '<li' not in pannello.group(1), 'struttura %d: il pannello ha già degli avvisi' % sid
        assert indirizzo.startswith('/notifiche.json') and 'struttura=%d' % sid in indirizzo, indirizzo
        lista = C.get(indirizzo).get_json()
        assert not problemi_avvisi(lista), problemi_avvisi(lista)
        visti += len(lista)
        assert all(set(n) <= set(CAMPI_AVVISO) for n in lista), [sorted(n) for n in lista][:2]
    lista = C.get('/notifiche.json?struttura=%d' % strutture[0]).get_json()
    azioni = [x for n in lista for x in n['azioni']]
    assert {x['etichetta'] for x in azioni} >= {'Fatto', 'Domani'}, azioni
    for x in azioni[:2]:
        r = C.post(x['url'], headers=dict(CASA, **{'X-Richiesta': 'notifica'}))
        assert r.status_code == 200 and r.get_json() == {'ok': True}, (x, r.status_code)
    return '%d strutture, %d avvisi, azioni %s' % (len(strutture), visti, sorted({x['etichetta'] for x in azioni}))


def g_campanella():
    """Il gemello: un avviso senza titolo, con un livello sconosciuto o un'azione senza indirizzo si vede."""
    buono = {'chiave': 'a', 'titolo': 'Da fare', 'testo': 'x', 'link': '/', 'livello': 'normale',
             'azioni': [{'etichetta': 'Fatto', 'url': '/cose-da-fare/1/fatto'}]}
    assert not problemi_avvisi([buono])
    assert problemi_avvisi([dict(buono, titolo='')]) and problemi_avvisi([dict(buono, livello='rosso')])
    assert problemi_avvisi([dict(buono, azioni=[{'etichetta': 'Fatto'}])]) and problemi_avvisi({'a': 1})


prova('nessun confirm( né alert( nei modelli e negli script', p_nessuna_finestrella)
prova('gemello: le finestrelle di prima si vedono', g_finestrelle)
prova("l'elenco delle domande: testi, verbi del sì, la finestra in ogni pagina", p_elenco)
prova("gemello: una domanda tolta, una in più, un verbo cambiato, una senza la finestra", g_elenco)
for nome, fai in CASI:
    prova('%s: senza risposta=si non cambia niente, con il segno sì' % nome, controlla_caso(fai))
prova("fuori dal segno: l'importazione e il JSON di dove.js", p_fuori_dal_segno)
prova('la notifica di una cosa da fare senza segno', p_notifica_senza_segno)
prova('ogni controllo del segno nel codice provato, e ogni domanda fermata dalla sua pagina', p_un_controllo_per_richiesta)
prova('gemello: una chiamata senza caso, una domanda senza fermata, una fermata da un\'altra pagina', g_un_controllo_per_richiesta)
prova('la checklist non salvata: messaggio rosso in basso, nessuna finestrella', p_checklist)
prova('gemello: la checklist della 1.12 e un messaggio non rosso si vedono', g_checklist)
prova('la campanella e /notifiche.json: pannello vuoto, indirizzo della struttura, i campi di avvisi.js', p_campanella)
prova('gemello: un avviso senza titolo o con un\'azione senza indirizzo si vede', g_campanella)

shutil.rmtree(PROVVISORIA, ignore_errors=True)
for esito, nome, dettaglio in esiti:
    print('%-6s %s %s' % (esito, nome, dettaglio))
rotte = [e for e in esiti if e[0] != 'OK']
print('%d prove totali, %d superate, %d da sistemare' % (len(esiti), len(esiti) - len(rotte), len(rotte)))
sys.exit(1 if rotte else 0)
