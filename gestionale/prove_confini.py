# -*- coding: utf-8 -*-
"""La prova dei confini fra i moduli (M1, «Fondamenta dei moduli», primo passo, 28/11/2026; gli agganci dal secondo
passo, lo stesso giorno).

L'elenco dei moduli è moduli.py: il nucleo e gli otto moduli, con i loro file, modelli, file statici, aree e agganci. La
regola: un modulo usa il nucleo come vuole, un altro modulo solo con un aggancio; il nucleo non usa nessun modulo. Gli
agganci sono tre: le voci del menu (registra_voce e registra_linguetta, ognuna con il suo modulo: in menu.py, che le può
nominare solo lì, o nel file del loro modulo), le parti della campanella e quelle delle esportazioni (registrate in
agganci.py, del nucleo: nessun legame). I legami che oggi non rispettano la regola sono scritti, uno per riga, in
confini.txt (uguale nelle due cartelle), ognuno con il passo del piano in cui si scioglie (M2, M3…: dopo la M1 nessuno
della M1, e nessun giro di soli file del nucleo; PASSO_FATTO).

Come si trovano i legami, leggendo i sorgenti (senza far girare le pagine):
- nei file Python (ast): «import x», «from x import y», importlib.import_module('x') e __import__('x') (anche con
  name='x' e con un altro nome, from importlib import import_module as _carica), sys.modules['x'], anche dentro le
  funzioni, con i nomi che il file usa di x; anche passando da un file del nucleo che importa x (cruscotto.cassa,
  from importa import segreteria: un uso «via» quel file, che non fa giri); ogni testo scritto nel file che è il nome di
  una pagina (url_for, voci del menu, articoli della guida, confronti con request.endpoint…, anche fatto con una somma
  di testi scritti), di un gruppo di pagine («sala.», request.blueprint == 'sala': tutte le pagine della Sala, «sala.*»),
  di un modello di pagina (render_template), di una funzione dei modelli (la condizione di una voce del menu) o di un
  file statico di un modulo; ogni indirizzo scritto a mano in un testo che non è una docstring (redirect('/cassa'),
  '/personale/turni/giorno/' + iso, f'…{x}', '…/%s' % x), che il programma riconosce (url_map, in GET o in POST);
- nei modelli (l'albero di Jinja): include, extends, import (e ogni testo che è il nome di un modello), url_for con il
  nome di una pagina, url_for('static', filename=…) di un file di un modulo, le funzioni e i filtri dei modelli che
  dà un altro modulo (per esempio ci_sono_sale, della Sala), gli indirizzi scritti nell'HTML e negli script della pagina
  (href="/cassa", fetch('/personale/turni'), anche con dentro i {{ … }}), request.blueprint confrontato con un gruppo;
- nei file JavaScript di static/ (gestionale.js, turni.js, dove.js…): gli indirizzi scritti nei loro testi, senza i
  commenti (fetch('/…'), location, '/…/' + x, `/…/${x}`). Il JavaScript che non scrive indirizzi (una classe della
  pagina, un modulo cercato per nome) non si vede: è fra le cose da decidere del LEGGIMI e in un commento di confini.txt.
Una pagina è del modulo della sua area nel censimento di accessi.py, anche quando è fuori posto (scritta nel file di un
altro modulo): così un collegamento alle Conferme (Segreteria, scritte in viste.py) è un legame, uno alla pagina per
spostare (Agenda, scritta in segreteria.py) no; un file che nomina le sue pagine non fa legami. Un argomento con per
valore predefinito un file importato (def f(cassa=cassa)) resta quel file. Non sono legami le tabelle che descrivono
aree e moduli (TABELLE qui sotto): il censimento di accessi.py e le sue compagne dicono le aree delle pagine, e la prova
le confronta con i moduli (le pagine fuori posto); MODULI di moduli.py è l'elenco stesso. Dove un nome è calcolato
(url_for con una variabile, anche con endpoint=…, con un altro nome o passato senza chiamarlo; sys.modules[x]) il lettore
non lo vede: quei punti sono contati in PUNTI_CALCOLATI, con da dove vengono i nomi, e uno nuovo fa cadere la prova.

Cosa controlla:
- moduli.py: ogni file Python del programma (fuori dalle prove), ogni modello e ogni file statico scritto sta in un modulo
  solo, e c'è davvero; i passi e gli agganci sono scritti bene;
- le aree di accessi.py e i moduli dicono la stessa cosa (scelta della M1: una prova che le confronta, non una fonte
  sola, perché le aree di accessi.py sono dodici e i moduli nove, con nomi e descrizioni per la pagina «Aree e accessi»):
  ogni area e ogni categoria di accessi.py sta in un modulo solo, ogni area di un modulo c'è in accessi.py, e ogni
  pagina del censimento sta in un file del modulo della sua area; quelle che oggi non ci stanno («area») sono
  nell'elenco;
- i legami di oggi: ognuno trovato è un aggancio o sta nell'elenco, con gli stessi nomi; una riga dell'elenco che non
  trova più il suo legame fa cadere la prova (va tolta); i giri di file che si chiamano a vicenda (anche nel nucleo) sono
  nell'elenco, uno per riga, con tutti i loro file;
- il passo di ogni riga: un legame non può restare oltre il passo in cui uno dei suoi due moduli va nella sua cartella e
  si può spegnere (per esempio Segreteria → Sala al più tardi M7); un giro oltre il passo del primo dei suoi moduli; un
  giro di soli file del nucleo, anche dentro un giro più grande, si scioglie nella M1; nessuna riga di un passo finito
  (PASSO_FATTO, oggi la M1);
- gli agganci: ogni voce, linguetta, voce della tendina e collegamento nascosto di menu.py ha il suo modulo, quello
  dell'area della sua pagina, e la sua condizione è del suo modulo; ogni pagina del censimento ha un modulo; le voci
  dei moduli in moduli.py sono quelle di menu.py; le parti registrate in agganci.py sono quelle di moduli.py, ognuna
  registrata da un file del suo modulo, con le aree delle sue notifiche (e le pagine a cui portano) del suo modulo; una
  parte delle esportazioni non in fondo sta in un posto della pagina (esportazioni.PARTI, agganci.POSTI_ESPORTAZIONI); una
  voce di un modulo sta scritta in menu.py o in un file del suo modulo; il programma non importa moduli.py;
- ogni nome che un file del programma importa da un altro file del programma serve (a lui o a chi passa da lui): un
  import inutile è un legame finto; quelli di prima della M1 sono in NON_USATI_DI_PRIMA;
- ogni controllo ha il suo gemello (le prove «gemello: …»): un import finto fra due moduli, un url_for finto, un modello
  di un altro modulo, il nucleo che usa un modulo, un giro nuovo, un elenco con una voce in più o con un nome in più, un
  passo troppo tardi (anche di un giro), un file senza modulo, una pagina fuori posto nuova, una voce del menu con il suo
  modulo, con quello di un altro o senza, una parte registrata da un altro modulo o non scritta.

    python prove_confini.py              # la prova
    python prove_confini.py --resoconto  # anche l'elenco dei legami di oggi, con i numeri
    python prove_confini.py --proponi    # le righe da scrivere in confini.txt per i legami nuovi (il passo da decidere)
"""
import ast
import collections
import os
import re
import sys
from urllib.parse import urlsplit

from prove_dove import dove

CARTELLA = os.path.dirname(os.path.abspath(__file__))
ELENCO = os.path.join(CARTELLA, 'confini.txt')
sys.path.insert(0, os.path.join(CARTELLA, 'strumenti'))

import tutte_le_prove  # noqa: E402
import moduli as M  # noqa: E402
import accessi  # noqa: E402
import app as A  # noqa: E402
import agganci as AG  # noqa: E402
import menu as MENU  # noqa: E402
import esportazioni as ESP  # noqa: E402
from jinja2 import meta, nodes  # noqa: E402
from werkzeug.exceptions import HTTPException  # noqa: E402
from werkzeug.routing import RequestRedirect  # noqa: E402

# Le tabelle che descrivono aree e moduli, e per questo nominano le pagine, i modelli e i file statici di tutti: non sono
# legami (il nucleo non usa i moduli, li descrive). Quelle di accessi.py dicono le aree delle pagine, e la prova le
# confronta con i moduli (le pagine fuori posto); MODULI di moduli.py è l'elenco dei moduli. Una tabella nuova di
# questo tipo va scritta qui.
TABELLE = {'accessi.py': ('CENSIMENTO', 'SISTEMA_DENTRO', 'ANCHE_PER', 'PRIMA_PAGINA', 'REGISTRA_LETTURE',
                          'RICERCA_PAZIENTI', 'PAGINE_RICERCA_RAPIDA'),
           'moduli.py': ('MODULI',)}
# i file delle prove: possono usare tutto (aiuti_browser.py è l'aiuto delle prove nel browser)
PROVE = (set(tutte_le_prove.SENZA_BROWSER) | set(tutte_le_prove.NEL_BROWSER) | set(tutte_le_prove.AIUTI)
         | {'aiuti_browser.py'})
TIPI = ('importa', 'pagina', 'modello', 'funzione dei modelli', 'file statico')
# I punti in cui il nome di una pagina, di un modello o di un file da importare è calcolato, non scritto per intero: lì
# il lettore non vede niente, ma vede i nomi dove sono scritti (le tabelle da cui vengono). Quanti ce ne sono per file:
# uno nuovo si scrive qui, con da dove vengono i suoi nomi, oppure si scrive il nome per intero.
PUNTI_CALCOLATI = {
    ('accessi.py', 'url_for'): 2,                   # PRIMA_PAGINA e pagina_notifica: dalle tabelle delle aree e
                                                    # dalle chiavi delle notifiche (agganci.registra_notifiche)
    ('guida.py', 'url_for'): 1,                     # l'endpoint di un articolo: scritto negli ARTICOLI (letti)
    ('menu.py', 'url_for'): 1,                      # l'endpoint di una voce: scritto in registra_voce e registra_linguetta
    ('ambulatori_riepilogo.html', 'url_for'): 4,    # «vista»: scritta in ambulatori.py (live.statistiche, ambulatori.riepilogo)
    ('personale_turni.html', 'url_for'): 1,         # 'personale.' ~ vista: una pagina dei Turni stessi
}
CHIAMATE_CON_NOME = ('url_for', 'render_template', 'get_template', 'select_template', 'import_module', '__import__')
# il nome di ogni chiamata dato per parola chiave (url_for(endpoint=…), import_module(name=…)…)
PAROLA_DEL_NOME = {'url_for': 'endpoint', 'render_template': 'template_name_or_list', 'get_template': 'name',
                   'select_template': 'names', 'import_module': 'name', '__import__': 'name'}
# I passi del piano già finiti: in confini.txt non può restare nessuna riga loro (la M1 scioglie i suoi legami, e un
# giro di soli file del nucleo, che non aspetta nessun modulo, si scioglie nella M1). Si sposta avanti a ogni passo.
PASSO_FATTO = 'M1'
# Gli import di nomi del programma che il file non usa, già lì prima della M1 (d3fc35f): non fanno danni, ma un import
# che non serve è un legame finto (anche fra due moduli), e uno nuovo fa cadere la prova. Si tolgono nella M10.
NON_USATI_DI_PRIMA = {('anagrafiche.py', 'calendario.py', None),
                      ('cruscotto.py', 'comune.py', 'testo_excel'), ('segreteria.py', 'calendario.py', None),
                      ('viste.py', 'modelli.py', 'ETICHETTA_STATO')}

esiti = []


def prova(nome, f):
    try:
        esiti.append(('OK', nome, f() or ''))
    except AssertionError as e:
        esiti.append(('ROTTO', nome, '%s · %s' % (dove(e), str(e) or 'asserzione fallita')))
    except Exception as e:
        esiti.append(('ERRORE', nome, '%s · %r' % (dove(e), e)))


# =================================================================== i sorgenti
def e_una_prova(nome):
    return nome in PROVE or nome.startswith('prove')


def file_del_programma(cartella=CARTELLA):
    """I file Python del programma: quelli della cartella che non sono prove."""
    return sorted(n for n in os.listdir(cartella)
                  if n.endswith('.py') and os.path.isfile(os.path.join(cartella, n)) and not e_una_prova(n))


def leggi(percorso):
    with open(percorso, encoding='utf-8') as f:
        return f.read()


def sorgenti(cartella=CARTELLA):
    """{nome: testo} dei file Python del programma e dei modelli (questi con il nome del modello, «sala.html»)."""
    py = {n: leggi(os.path.join(cartella, n)) for n in file_del_programma(cartella)}
    cartella_modelli = os.path.join(cartella, 'templates')
    html = {n: leggi(os.path.join(cartella_modelli, n)) for n in sorted(os.listdir(cartella_modelli))
            if n.endswith('.html')}
    return py, html


def statici(cartella=CARTELLA):
    """I file di static/, con il percorso dentro static/ scritto con «/»."""
    radice = os.path.join(cartella, 'static')
    uscita = set()
    for dentro, _, nomi in os.walk(radice):
        for n in nomi:
            uscita.add(os.path.relpath(os.path.join(dentro, n), radice).replace(os.sep, '/'))
    return uscita


def sorgenti_js(cartella=CARTELLA):
    """{percorso dentro static/: testo} dei file JavaScript (gestionale.js, turni.js, dove.js…): anche loro chiedono
    pagine (fetch, location) e file statici, con gli indirizzi scritti nei loro testi."""
    radice = os.path.join(cartella, 'static')
    return {n: leggi(os.path.join(radice, n)) for n in sorted(statici(cartella)) if n.endswith('.js')}


def pagine_del_programma():
    """{nome della pagina (endpoint): il file Python in cui è scritta}, dal programma vero (app.view_functions). La pagina
    dei file statici è di Flask: conta come app.py, che la apre."""
    uscita = {}
    for regola in A.app.url_map.iter_rules():
        modulo = getattr(A.app.view_functions[regola.endpoint], '__module__', '') or ''
        uscita[regola.endpoint] = 'app.py' if modulo == '__main__' or modulo.startswith('flask') else modulo + '.py'
    return uscita


def funzioni_dei_modelli():
    """{nome: file Python che lo dà} per le funzioni e i filtri dei modelli: quelle dei context_processor (chiamati in
    una richiesta finta), le globali e i filtri aggiunti all'ambiente di Jinja. Quelle di Flask e di Jinja non ci sono."""
    uscita = {}

    def segna(nome, valore, modulo=None):
        modulo = modulo or getattr(valore, '__module__', '') or ''
        modulo = modulo.split('.')[0]
        if modulo + '.py' in PROGRAMMA:
            uscita.setdefault(nome, modulo + '.py')
    with A.app.test_request_context('/'):
        for funzione in A.app.template_context_processors[None]:
            for nome, valore in funzione().items():
                segna(nome, valore, getattr(funzione, '__module__', None))
    for nome, valore in A.app.jinja_env.globals.items():
        segna(nome, valore)
    for nome, valore in A.app.jinja_env.filters.items():
        segna(nome, valore)
    return uscita


PROGRAMMA = set(file_del_programma())
PAGINE = pagine_del_programma()
FUNZIONI = funzioni_dei_modelli()
PY, HTML = sorgenti()
JS = sorgenti_js()
STATICI = statici()
STATICI_DEI_MODULI = {s for m in M.MODULI for s in m['statici']}
# i gruppi di pagine (blueprint di Flask) e il file che li scrive: «sala.» davanti al nome di una pagina, o
# request.blueprint == 'sala', sono tutte le pagine della Sala
GRUPPI = {nome: b.import_name.split('.')[0] + '.py' for nome, b in A.app.blueprints.items()}


# =================================================================== gli usi
# via: il file del nucleo da cui passa un uso indiretto (live.py che usa cruscotto.cassa: un uso di cassa.py «via»
# cruscotto.py); None per gli usi diretti. I giri guardano solo quelli diretti
Uso = collections.namedtuple('Uso', 'da tipo a nome riga via', defaults=(None,))


def _dentro_le_tabelle(albero, nome_file):
    """Gli id dei nodi che stanno dentro le tabelle che descrivono aree e moduli in questo file (TABELLE)."""
    tabelle = TABELLE.get(nome_file, ())
    dentro = set()
    for n in ast.walk(albero):
        if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id in tabelle for t in n.targets):
            dentro.update(id(x) for x in ast.walk(n.value))
    return dentro


def tabelle_trovate(testo, nome_file):
    """I nomi delle TABELLE assegnati davvero in questo file (per il gemello: un nome vecchio non vale)."""
    albero = ast.parse(testo)
    return {t.id for n in ast.walk(albero) if isinstance(n, ast.Assign) for t in n.targets
            if isinstance(t, ast.Name) and t.id in TABELLE.get(nome_file, ())}


FUNZIONE = (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda)


def _locali(funzione):
    """I nomi locali di una funzione: gli argomenti e i nomi a cui assegna (non quelli che importa: un import dentro
    la funzione è proprio l'uso di un altro file). Quelli delle funzioni dentro di lei contano anche qui (basta così).
    Torna anche gli argomenti che hanno per valore predefinito un nome (def f(cassa=cassa), lambda c=sala: …): {argomento:
    nome}, perché quel nome si legge fuori dalla funzione (un file importato resta quel file)."""
    a = funzione.args
    nomi = {x.arg for x in a.posonlyargs + a.args + a.kwonlyargs}
    nomi |= {x.arg for x in (a.vararg, a.kwarg) if x is not None}
    posizionali = a.posonlyargs + a.args
    predefiniti = list(zip(posizionali[len(posizionali) - len(a.defaults):], a.defaults)) + \
        [(x, d) for x, d in zip(a.kwonlyargs, a.kw_defaults) if d is not None]
    da_fuori = {x.arg: d.id for x, d in predefiniti if isinstance(d, ast.Name)}
    if not isinstance(funzione, ast.Lambda):
        for n in ast.walk(funzione):
            if isinstance(n, ast.Name) and isinstance(n.ctx, (ast.Store, ast.Del)):
                nomi.add(n.id)
            elif isinstance(n, (ast.Global, ast.Nonlocal)):
                nomi -= set(n.names)
    return nomi, da_fuori


def _docstring(albero):
    """Gli id delle docstring (file, classi, funzioni): non sono testi del programma."""
    uscita = set()
    for n in ast.walk(albero):
        if isinstance(n, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)) and n.body \
                and isinstance(n.body[0], ast.Expr) and isinstance(n.body[0].value, ast.Constant) \
                and isinstance(n.body[0].value.value, str):
            uscita.add(id(n.body[0].value))
    return uscita


def in_testa(albero):
    """Gli import che il file fa fuori dalle funzioni e dalle classi (diventano nomi del file: altri li possono usare
    passando da lui): [(nodo, nome locale, file importato, nome importato o None per il file intero)]."""
    uscita = []

    def giu(nodo):
        for c in ast.iter_child_nodes(nodo):
            if isinstance(c, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef, ast.Lambda)):
                continue
            if isinstance(c, ast.Import):
                for a in c.names:
                    uscita.append((c, a.asname or a.name.split('.')[0], a.name.split('.')[0] + '.py', None))
            elif isinstance(c, ast.ImportFrom) and c.level == 0 and c.module:
                for a in c.names:
                    uscita.append((c, a.asname or a.name, c.module.split('.')[0] + '.py', a.name))
            giu(c)
    giu(albero)
    return uscita


def nomi_esposti(py, programma):
    """Per ogni file del nucleo, i nomi che prende da un altro file del programma con un import in testa: {file: {nome:
    (file da cui viene, nome là o None per il file intero)}}. Chi usa cruscotto.cassa usa la Cassa, anche se passa dal
    nucleo (e così chi fa «from importa import segreteria»)."""
    uscita = {}
    for nome, testo in py.items():
        if M.modulo_del_file(nome) != M.NUCLEO:
            continue
        chiave = ('esposti', nome, testo, programma)
        if chiave not in _GIA_LETTI:
            esposti = {}
            for _, locale, bersaglio, originale in in_testa(ast.parse(testo)):
                if bersaglio in programma and bersaglio != nome and locale != '*':
                    esposti[locale] = (bersaglio, originale)
            _GIA_LETTI[chiave] = esposti
        uscita[nome] = _GIA_LETTI[chiave]
    return uscita


def _risali(esposti, file, nome, visti=()):
    """Da file.nome (file del nucleo) a dove porta davvero: [(file, nome o None)], risalendo i file del nucleo uno dopo
    l'altro (cruscotto.cassa → cassa.py intero; importa.chiudi_appunto_prenotato → segreteria.py)."""
    dove_ = esposti.get(file, {}).get(nome)
    if dove_ is None or (file, nome) in visti:
        return []
    bersaglio, originale = dove_
    uscita = [(bersaglio, originale)]
    if originale is not None and bersaglio in esposti:
        uscita += _risali(esposti, bersaglio, originale, visti + ((file, nome),))
    return uscita


SEGNO = '\x00'          # al posto di una parte variabile di un indirizzo ({{ … }}, una variabile in una somma, %s)
_INDIRIZZO = re.compile(r'(?:^|(?<=[\s"\'=(,`]))(/[A-Za-z0-9_\-.~/%\x00]*)')
_SEGNAPOSTO = re.compile(r'%(?:\([^)]*\))?[-+ #0]*\d*(?:\.\d+)?[sdirf]|\{[^{}]*\}')
_ADATTATORE = A.app.url_map.bind('localhost')
_GIA_VISTI = {}


def dove_porta(percorso):
    """La pagina a cui porta un indirizzo scritto («/personale/turni», con SEGNO al posto delle parti variabili):
    ('pagina', nome) o ('file statico', nome dentro static/) o None. Il programma lo riconosce come le richieste vere
    (url_map), in GET o in POST; una parte variabile vale un pezzo qualsiasi, e un indirizzo che finisce con «/» anche
    con un pezzo dopo («'/personale/turni/giorno/' + iso»)."""
    if percorso in _GIA_VISTI:
        return _GIA_VISTI[percorso]
    pulito = percorso.split('?')[0].split('#')[0]
    candidati = [pulito.replace(SEGNO, '1')]
    if pulito.endswith('/'):
        candidati.append(candidati[0] + '1')
    trovato = None
    for c in candidati:
        for metodo in ('GET', 'POST'):
            for _ in range(2):          # un rimando (la «/» in fondo) si segue una volta
                try:
                    endpoint, argomenti = _ADATTATORE.match(c, method=metodo)
                except RequestRedirect as e:
                    c = urlsplit(e.new_url).path
                    continue
                except HTTPException:
                    break
                trovato = ('file statico', argomenti.get('filename')) if endpoint == 'static' else ('pagina', endpoint)
                break
            if trovato:
                break
        if trovato:
            break
    _GIA_VISTI[percorso] = trovato
    return trovato


def _indirizzi(da, testo, riga):
    """Gli usi degli indirizzi scritti in un testo (pagine e file statici dei moduli)."""
    uscita = []
    for m in _INDIRIZZO.finditer(testo):
        porta = dove_porta(m.group(1))
        if porta is None:
            continue
        tipo, a = porta
        if tipo == 'pagina' or a in STATICI_DEI_MODULI:
            uscita.append(Uso(da, tipo, a, None, riga + testo.count('\n', 0, m.start())))
    return uscita


def _testo_python(nodo):
    """Il testo di un'espressione che fa una stringa, con SEGNO al posto delle parti variabili, e se è tutto scritto
    (None se non è una stringa): 'a', f'a{x}', 'a' + x + 'b', 'a/%s' % x, 'a/{}'.format(x)."""
    if isinstance(nodo, ast.Constant):
        return (nodo.value, True) if isinstance(nodo.value, str) else None
    if isinstance(nodo, ast.JoinedStr):
        pezzi = [x.value if isinstance(x, ast.Constant) else SEGNO for x in nodo.values]
        return ''.join(str(p) for p in pezzi), all(isinstance(x, ast.Constant) for x in nodo.values)
    if isinstance(nodo, ast.BinOp) and isinstance(nodo.op, ast.Add):
        sinistra, destra = _testo_python(nodo.left), _testo_python(nodo.right)
        if sinistra is None and destra is None:
            return None
        sinistra, destra = sinistra or (SEGNO, False), destra or (SEGNO, False)
        return sinistra[0] + destra[0], sinistra[1] and destra[1]
    if isinstance(nodo, ast.BinOp) and isinstance(nodo.op, ast.Mod) and isinstance(nodo.left, ast.Constant) \
            and isinstance(nodo.left.value, str):
        return _SEGNAPOSTO.sub(SEGNO, nodo.left.value), False
    if isinstance(nodo, ast.Call) and isinstance(nodo.func, ast.Attribute) and nodo.func.attr == 'format' \
            and isinstance(nodo.func.value, ast.Constant) and isinstance(nodo.func.value.value, str):
        return _SEGNAPOSTO.sub(SEGNO, nodo.func.value.value), False
    return None


def _chiamate_con_nome(albero):
    """Gli altri nomi delle chiamate con il nome (from flask import url_for as _u; _carica = import_module) e i nomi
    del modulo sys: ({nome locale: chiamata}, {nomi di sys})."""
    alias, di_sys = {}, set()
    for n in ast.walk(albero):
        if isinstance(n, ast.ImportFrom) and n.level == 0 and n.module in ('flask', 'importlib', 'jinja2'):
            for a in n.names:
                if a.name in CHIAMATE_CON_NOME:
                    alias[a.asname or a.name] = a.name
        elif isinstance(n, ast.Import):
            for a in n.names:
                if a.name == 'sys':
                    di_sys.add(a.asname or 'sys')
    for n in ast.walk(albero):
        if isinstance(n, ast.Assign) and isinstance(n.value, ast.Name) \
                and alias.get(n.value.id, n.value.id) in CHIAMATE_CON_NOME:
            for t in n.targets:
                if isinstance(t, ast.Name):
                    alias[t.id] = alias.get(n.value.id, n.value.id)
    return alias, di_sys


def _nome_della_chiamata(f, alias):
    if isinstance(f, ast.Attribute):
        return f.attr
    if isinstance(f, ast.Name):
        return alias.get(f.id, f.id)
    return None


def _argomento_nome(n, chiamata):
    """L'argomento con il nome di una chiamata: il primo, o quello con la sua parola chiave."""
    if n.args:
        return n.args[0]
    return next((k.value for k in n.keywords if k.arg == PAROLA_DEL_NOME.get(chiamata)), None)


def usi_python(nome_file, testo, programma=None, esposti=None):
    """Gli usi di un file Python: import (con i nomi usati, anche passando da un file del nucleo) e testi che nominano
    pagine, gruppi di pagine, modelli, funzioni dei modelli o file statici, o che sono indirizzi di una pagina. Il file
    che usa è nome_file; «a» è il file, la pagina, il modello, la funzione o il file statico usato."""
    programma = PROGRAMMA if programma is None else programma
    esposti = {} if esposti is None else esposti
    albero = ast.parse(testo, filename=nome_file)
    usi = []
    importati = {}                       # nome locale -> (file importato, via): import x, import x as y
    genitori = {id(c): n for n in ast.walk(albero) for c in ast.iter_child_nodes(n)}
    alias, di_sys = _chiamate_con_nome(albero)

    def importa(modulo, riga, nomi, locale=None):
        if not modulo:
            return
        bersaglio = modulo.split('.')[0] + '.py'
        if bersaglio not in programma or bersaglio == nome_file:
            return
        if locale:
            importati[locale] = (bersaglio, None)
        for n in nomi:
            usi.append(Uso(nome_file, 'importa', bersaglio, n, riga))
        if not nomi:
            usi.append(Uso(nome_file, 'importa', bersaglio, None, riga))

    def indiretto(file, nome, riga, attributo=None):
        """Gli usi di file.nome quando file è del nucleo e nome viene da un altro file (anche il file intero)."""
        for bersaglio, originale in _risali(esposti, file, nome):
            if bersaglio == nome_file:
                continue
            usi.append(Uso(nome_file, 'importa', bersaglio, originale or attributo or '(tutto il modulo)', riga, file))

    for n in ast.walk(albero):
        if isinstance(n, ast.Import):
            for a in n.names:
                importa(a.name, n.lineno, (), a.asname or a.name.split('.')[0])
        elif isinstance(n, ast.ImportFrom) and n.level == 0:
            importa(n.module, n.lineno, [a.name for a in n.names])
            bersaglio = (n.module or '').split('.')[0] + '.py'
            for a in n.names:
                indiretto(bersaglio, a.name, n.lineno)
                for b, originale in _risali(esposti, bersaglio, a.name)[:1]:
                    if originale is None:            # from cruscotto import cassa: «cassa» qui è la Cassa
                        importati[a.asname or a.name] = (b, bersaglio)
        elif isinstance(n, ast.Call):
            chiamata = _nome_della_chiamata(n.func, alias)
            if chiamata in ('import_module', '__import__'):
                x = _argomento_nome(n, chiamata)
                if isinstance(x, ast.Constant) and isinstance(x.value, str):
                    importa(x.value, n.lineno, ('(importlib)',))
        elif isinstance(n, ast.Subscript) and isinstance(n.value, ast.Attribute) and n.value.attr == 'modules' \
                and isinstance(n.value.value, ast.Name) and n.value.value.id in di_sys \
                and isinstance(n.slice, ast.Constant) and isinstance(n.slice.value, str):
            importa(n.slice.value, n.lineno, ('(sys.modules)',))

    locali = {}

    def file_del_nome(nodo, nome):
        """Il file importato a cui porta il nome in questo punto, (file, via); None se lì il nome è una variabile di una
        funzione (cassa=True, «cassa, x = …»). Un valore predefinito e i decoratori si leggono fuori dalla funzione; un
        argomento con per valore predefinito un file importato (def f(cassa=cassa)) resta quel file."""
        su, prima, fuori_da = genitori.get(id(nodo)), nodo, None
        while su is not None:
            if isinstance(su, ast.arguments) and (any(prima is d for d in su.defaults)
                                                   or any(prima is d for d in su.kw_defaults if d is not None)):
                fuori_da = genitori.get(id(su))
            elif isinstance(su, FUNZIONE):
                salta = su is fuori_da or (not isinstance(su, ast.Lambda) and (any(prima is d for d in su.decorator_list)
                                                                             or prima is su.returns))
                if not salta:
                    if id(su) not in locali:
                        locali[id(su)] = _locali(su)
                    nomi, da_fuori = locali[id(su)]
                    if nome in da_fuori:
                        nome = da_fuori[nome]        # il valore predefinito: il nome si legge fuori da qui
                    elif nome in nomi:
                        return None
            prima, su = su, genitori.get(id(su))
        return importati.get(nome)
    # i nomi usati dei file importati con «import x»: x.qualcosa; x da solo (passato a qualcuno) vale «tutto il modulo»
    attributi = set()
    for n in ast.walk(albero):
        if isinstance(n, ast.Attribute) and isinstance(n.value, ast.Name):
            dove_ = file_del_nome(n, n.value.id)
            if dove_ is None:
                continue
            attributi.add(id(n.value))
            file, via = dove_
            usi.append(Uso(nome_file, 'importa', file, n.attr, n.lineno, via))
            if via is None:
                su = genitori.get(id(n))
                dopo = su.attr if isinstance(su, ast.Attribute) and su.value is n else None
                indiretto(file, n.attr, n.lineno, dopo)
    for n in ast.walk(albero):
        if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Load) and id(n) not in attributi:
            dove_ = file_del_nome(n, n.id)
            if dove_ is not None:
                usi.append(Uso(nome_file, 'importa', dove_[0], '(tutto il modulo)', n.lineno, dove_[1]))
    # i testi: nomi di pagine, gruppi di pagine, modelli, file statici dei moduli; le funzioni dei modelli solo come
    # argomento di una chiamata (la condizione di una voce del menu), non come chiave di un dizionario che si chiama
    # allo stesso modo; gli indirizzi delle pagine (non nelle docstring); le somme di testi scritti
    # ('sala.' + 'giornata') e i gruppi confrontati con request.blueprint
    fuori = _dentro_le_tabelle(albero, nome_file)
    docstring = _docstring(albero)
    for n in ast.walk(albero):
        if id(n) in fuori:
            continue
        if isinstance(n, ast.Constant) and isinstance(n.value, str):
            su = genitori.get(id(n))
            argomento = isinstance(su, ast.keyword) or (isinstance(su, ast.Call) and n in su.args)
            usi.extend(_testo(nome_file, n.value, n.lineno, funzioni=argomento))
        testo_ = _testo_python(n)
        if testo_ is not None and id(n) not in docstring:
            usi.extend(_indirizzi(nome_file, testo_[0], n.lineno))
            if testo_[1] and not isinstance(n, ast.Constant):
                usi.extend(_testo(nome_file, testo_[0], n.lineno))
        if isinstance(n, ast.Compare):
            lati = [n.left] + n.comparators
            if any(isinstance(x, ast.Attribute) and x.attr == 'blueprint' for x in lati):
                for x in lati:
                    for c in ([x] if isinstance(x, ast.Constant) else getattr(x, 'elts', [])):
                        if isinstance(c, ast.Constant) and c.value in GRUPPI:
                            usi.append(Uso(nome_file, 'pagina', c.value + '.*', None, n.lineno))
    return [u for u in usi if not (u.tipo == 'importa' and u.nome is None and
                                   any(x.a == u.a and x.tipo == 'importa' and x.nome for x in usi))]


def _testo(da, valore, riga, funzioni=True):
    uscita = []
    if valore in PAGINE:
        uscita.append(Uso(da, 'pagina', valore, None, riga))
    if valore.endswith('.') and valore[:-1] in GRUPPI:          # 'live.': tutte le pagine di quel gruppo
        uscita.append(Uso(da, 'pagina', valore + '*', None, riga))
    if valore in HTML or valore in MODELLI_FINTI:
        uscita.append(Uso(da, 'modello', valore, None, riga))
    if funzioni and valore in FUNZIONI:
        uscita.append(Uso(da, 'funzione dei modelli', valore, None, riga))
    if valore in STATICI_DEI_MODULI:
        uscita.append(Uso(da, 'file statico', valore, None, riga))
    return uscita


MODELLI_FINTI = set()                    # i modelli in più delle prove gemelle


def _testo_jinja(nodo):
    """Il testo di un pezzo di modello, con SEGNO al posto delle parti variabili, e se è tutto scritto: l'HTML scritto
    con dentro i {{ … }} (Output), 'a' ~ b (Concat)."""
    if isinstance(nodo, nodes.Output):
        pezzi = nodo.nodes
    elif isinstance(nodo, nodes.Concat):
        pezzi = nodo.nodes
    else:
        return None
    testo, scritto = '', True
    for p in pezzi:
        if isinstance(p, nodes.TemplateData):
            testo += p.data
        elif isinstance(p, nodes.Const) and isinstance(p.value, str):
            testo += p.value
        else:
            testo += SEGNO
            scritto = False
    return testo, scritto


def usi_modello(nome, testo):
    """Gli usi di un modello: i testi (pagine, modelli, file statici), le funzioni e i filtri dei modelli, gli indirizzi
    scritti nell'HTML e negli script della pagina (anche con dentro i {{ … }}), i gruppi confrontati con
    request.blueprint."""
    albero = A.app.jinja_env.parse(testo, name=nome)
    usi = []
    for n in albero.find_all(nodes.Const):
        if isinstance(n.value, str):
            usi.extend(_testo(nome, n.value, n.lineno))
            usi.extend(_indirizzi(nome, n.value, n.lineno))
    for n in albero.find_all((nodes.Output, nodes.Concat)):
        testo_, scritto = _testo_jinja(n)
        usi.extend(_indirizzi(nome, testo_, n.lineno))
        if scritto and isinstance(n, nodes.Concat):
            usi.extend(_testo(nome, testo_, n.lineno))
    for n in albero.find_all(nodes.Compare):
        lati = [n.expr] + [o.expr for o in n.ops]
        if any(isinstance(x, nodes.Getattr) and x.attr == 'blueprint' for x in lati):
            for x in lati:
                for c in ([x] if isinstance(x, nodes.Const) else getattr(x, 'items', [])):
                    if isinstance(c, nodes.Const) and c.value in GRUPPI:
                        usi.append(Uso(nome, 'pagina', c.value + '.*', None, n.lineno))
    for nome_var in meta.find_undeclared_variables(albero):
        if nome_var in FUNZIONI:
            riga = next((x.lineno for x in albero.find_all(nodes.Name) if x.name == nome_var), 0)
            usi.append(Uso(nome, 'funzione dei modelli', nome_var, None, riga))
    for n in albero.find_all(nodes.Filter):
        if n.name in FUNZIONI:
            usi.append(Uso(nome, 'funzione dei modelli', n.name, None, n.lineno))
    return usi


# i testi di un file JavaScript (fra apici, virgolette o accenti gravi), saltando i commenti; nei testi con gli accenti
# gravi un ${ … } è una parte variabile
_PEZZI_JS = re.compile(r"//[^\n]*|/\*.*?\*/|'(?:\\.|[^'\\\n])*'|\"(?:\\.|[^\"\\\n])*\"|`(?:\\.|[^`\\])*`", re.S)


def usi_js(nome, testo):
    """Gli usi di un file JavaScript di static/: gli indirizzi scritti nei suoi testi (fetch('/…'), location…). Il
    JavaScript che non scrive indirizzi (una classe, un modulo della pagina cercato per nome) qui non si vede: quello è
    fra le cose da decidere nel LEGGIMI."""
    usi = []
    for m in _PEZZI_JS.finditer(testo):
        pezzo = m.group(0)
        if pezzo.startswith('/'):
            continue                                        # un commento
        dentro = re.sub(r'\$\{[^}]*\}', SEGNO, pezzo[1:-1]) if pezzo[0] == '`' else pezzo[1:-1]
        usi.extend(_indirizzi(nome, dentro, testo.count('\n', 0, m.start()) + 1))
    return usi


_GIA_LETTI = {}                          # (file, testo, …) -> usi: i gemelli rileggono solo i file che cambiano


def tutti_gli_usi(py=None, html=None, js=None):
    py = PY if py is None else py
    html = HTML if html is None else html
    js = JS if js is None else js
    programma = frozenset(py)
    finti = frozenset(MODELLI_FINTI)
    esposti = nomi_esposti(py, programma)
    chiave_esposti = tuple(sorted((f, tuple(sorted(v.items()))) for f, v in esposti.items()))
    usi = []
    for nome, testo in sorted(py.items()):
        chiave = ('py', nome, testo, programma, finti, chiave_esposti)
        if chiave not in _GIA_LETTI:
            _GIA_LETTI[chiave] = usi_python(nome, testo, programma, esposti)
        usi += _GIA_LETTI[chiave]
    for nome, testo in sorted(html.items()):
        chiave = ('html', nome, testo, finti)
        if chiave not in _GIA_LETTI:
            _GIA_LETTI[chiave] = usi_modello(nome, testo)
        usi += _GIA_LETTI[chiave]
    for nome, testo in sorted(js.items()):
        chiave = ('js', nome, testo)
        if chiave not in _GIA_LETTI:
            _GIA_LETTI[chiave] = usi_js(nome, testo)
        usi += _GIA_LETTI[chiave]
    return usi


# =================================================================== moduli e legami
def mappa_dei_moduli(elenco=None):
    """Di quale modulo è ogni cosa: file Python, modelli, file statici e aree."""
    elenco = M.MODULI if elenco is None else elenco
    di = {'file': {}, 'modello': {}, 'statico': {}, 'area': {}, 'passo': {}}
    for m in elenco:
        di['passo'][m['codice']] = m['passo']
        for f in m['file']:
            di['file'].setdefault(f, m['codice'])
        for f in m['modelli']:
            di['modello'].setdefault(f, m['codice'])
        for f in m['statici']:
            di['statico'].setdefault(f, m['codice'])
        for a in m['aree']:
            di['area'].setdefault(a, m['codice'])
    return di


def modulo_della_pagina(endpoint, di, censimento=None):
    """Il modulo di una pagina: quello della sua area nel censimento di accessi.py (come per i modelli e le voci del
    menu; revisione della M1: prima quello del file, e così le pagine fuori posto contavano per il file che le scrive).
    Una pagina di più aree è del modulo del suo file se è una di quelle, altrimenti di quello della prima; una fuori dal
    censimento (o di un'area di nessuno) è del modulo del suo file. «sala.*» (un gruppo di pagine) è del file che lo
    scrive."""
    if endpoint.endswith('.*'):
        return di['file'].get(GRUPPI.get(endpoint[:-2]))
    censimento = accessi.CENSIMENTO if censimento is None else censimento
    del_file = di['file'].get(PAGINE.get(endpoint))
    area = censimento.get(endpoint)
    aree = [di['area'].get(a) for a in (area if isinstance(area, tuple) else (area,))] if area else []
    aree = [m for m in aree if m]
    if not aree or del_file in aree:
        return del_file
    return aree[0]


def modulo_di(uso, di, chi):
    """Il modulo della parte «da» (chi='da') o «a» (chi='a') di un uso."""
    x = getattr(uso, chi)
    if chi == 'da' and x.endswith('.js'):
        return di['statico'].get(x, M.NUCLEO)            # un file JavaScript: del nucleo se non è di un modulo
    if chi == 'da' or uso.tipo == 'importa':
        return di['file'].get(x) or di['modello'].get(x)
    if uso.tipo == 'pagina':
        if PAGINE.get(x) == uso.da:
            return modulo_di(uso, di, 'da')               # le pagine del file stesso (le sue route, i suoi url_for)
        return modulo_della_pagina(x, di)
    if uso.tipo == 'modello':
        return di['modello'].get(x)
    if uso.tipo == 'funzione dei modelli':
        return di['file'].get(FUNZIONI.get(x))
    if uso.tipo == 'file statico':
        return di['statico'].get(x, M.NUCLEO)
    return None


def legami(usi, di):
    """I legami che la regola non permette (modulo → altro modulo, nucleo → modulo): {(da, tipo, a): (nomi, righe)}."""
    trovati = collections.OrderedDict()
    for u in usi:
        da, a = modulo_di(u, di, 'da'), modulo_di(u, di, 'a')
        if da is None or a is None or da == a or a == M.NUCLEO:
            continue
        nomi, righe = trovati.setdefault((u.da, u.tipo, u.a), (set(), set()))
        if u.nome:
            nomi.add(u.nome)
        righe.add(u.riga)
    return {k: (tuple(sorted(v[0])), tuple(sorted(v[1]))) for k, v in trovati.items()}


def giri(usi):
    """I giri di file Python che si chiamano a vicenda (anche passando da altri): le componenti fortemente connesse
    con più di un file del grafo degli import. Una tupla ordinata di file per giro."""
    archi = collections.defaultdict(set)
    for u in usi:
        if u.tipo == 'importa' and u.da.endswith('.py') and u.via is None:
            archi[u.da].add(u.a)
    nodi = sorted(set(archi) | {a for v in archi.values() for a in v})
    indice, basso, pila, sulla_pila, uscita = {}, {}, [], set(), []
    contatore = [0]

    def visita(v):                       # Tarjan, ricorsivo: i file sono poche decine
        indice[v] = basso[v] = contatore[0]
        contatore[0] += 1
        pila.append(v)
        sulla_pila.add(v)
        for w in sorted(archi[v]):
            if w not in indice:
                visita(w)
                basso[v] = min(basso[v], basso[w])
            elif w in sulla_pila:
                basso[v] = min(basso[v], indice[w])
        if basso[v] == indice[v]:
            giro = []
            while True:
                w = pila.pop()
                sulla_pila.discard(w)
                giro.append(w)
                if w == v:
                    break
            if len(giro) > 1:
                uscita.append(tuple(sorted(giro)))
    for v in nodi:
        if v not in indice:
            visita(v)
    return sorted(uscita)


def giri_del_nucleo(usi, di):
    """I giri fatti di soli file del nucleo, anche quando stanno dentro un giro più grande che passa da un modulo
    (revisione della M1: accessi, comune, pazienti, servizi e viste si chiamavano a vicenda dentro il giro di 10 file,
    e la sua riga, con il passo del primo dei suoi moduli, li nascondeva)."""
    return giri([u for u in usi if u.tipo == 'importa' and di['file'].get(u.da) == M.NUCLEO
                 and di['file'].get(u.a) == M.NUCLEO])


def tutti_i_giri(usi, di):
    return sorted(set(giri(usi)) | set(giri_del_nucleo(usi, di)))


def a_vicenda(usi, giro):
    """Le coppie di file del giro che si importano direttamente l'uno con l'altro (per il resoconto)."""
    archi = {(u.da, u.a) for u in usi if u.tipo == 'importa' and u.via is None}
    return sorted({tuple(sorted((a, b))) for a, b in archi if a in giro and b in giro and (b, a) in archi})


def fuori_posto(di, censimento=None, pagine=None):
    """Le pagine del censimento che non stanno in un file del modulo della loro area: {(file, 'area', pagina): (aree,)}.
    Una pagina di più aree va bene se il suo file è del modulo di una di loro."""
    censimento = accessi.CENSIMENTO if censimento is None else censimento
    pagine = PAGINE if pagine is None else pagine
    uscita = {}
    for pagina, area in sorted(censimento.items()):
        aree = area if isinstance(area, tuple) else (area,)
        file = pagine.get(pagina)
        if file is None:
            continue                     # una pagina che non c'è: la guarda prove_accessi.py
        if di['file'].get(file) not in {di['area'].get(a) for a in aree}:
            uscita[(file, 'area', pagina)] = (tuple(sorted(aree)), ())
    return uscita


# =================================================================== l'elenco dei legami di oggi
Riga = collections.namedtuple('Riga', 'passo chiave nomi numero')


def leggi_elenco(testo):
    """Le righe di confini.txt: {chiave: [Riga, …]} e i problemi di scrittura. Un «importa» si può dividere in più righe
    con nomi diversi (per esempio la parte delle notifiche nella M1 e il resto più tardi); gli altri tipi una riga."""
    righe, problemi = {}, []
    for numero, riga in enumerate(testo.splitlines(), 1):
        if not riga.strip() or riga.lstrip().startswith('#'):
            continue
        pezzi = riga.split('\t')
        if len(pezzi) == 3 and pezzi[1] == 'giro':
            chiave, nomi = ('giro', tuple(sorted(pezzi[2].split()))), ()
        elif len(pezzi) in (4, 5) and pezzi[2] in TIPI + ('area',):
            chiave = (pezzi[1], pezzi[2], pezzi[3])
            nomi = tuple(sorted(pezzi[4].split())) if len(pezzi) == 5 else ()
        else:
            problemi.append('confini.txt:%d: la riga non è «passo, da, tipo, a (e i nomi)» separati da tab, con un tipo '
                            'fra %s, area e giro: %r' % (numero, ', '.join(TIPI), riga))
            continue
        if pezzi[0] not in M.PASSI:
            problemi.append('confini.txt:%d: passo sconosciuto %r (si scrive M1…M10)' % (numero, pezzi[0]))
        prima = righe.get(chiave, [])
        if prima and (chiave[0] == 'giro' or chiave[1] != 'importa' or not nomi
                      or any(not r.nomi or set(r.nomi) & set(nomi) for r in prima)):
            problemi.append('confini.txt:%d: la stessa riga (o gli stessi nomi) c\'è già alla riga %d'
                            % (numero, prima[0].numero))
            continue
        righe.setdefault(chiave, []).append(Riga(pezzi[0], chiave, nomi, numero))
    return righe, problemi


def scrivi_riga(passo, chiave, nomi):
    if chiave[0] == 'giro':
        return '%s\tgiro\t%s' % (passo, ' '.join(chiave[1]))
    return '\t'.join([passo] + list(chiave) + ([' '.join(nomi)] if nomi else []))


def _passo(p):
    return M.PASSI.index(p) if p in M.PASSI else len(M.PASSI)


def limite(chiave, di, nomi=()):
    """Il passo entro cui una riga si deve sciogliere: quello del primo dei suoi due moduli che si spegne (il nucleo non
    si spegne mai); un giro quello del primo dei suoi moduli, o la M10 se è tutto nel nucleo."""
    if chiave[0] == 'giro':
        # un giro che passa da un modulo si scioglie al più tardi quando il primo dei suoi moduli va nella sua cartella
        # (da lì il nucleo non lo importa più: quella riga «importa», con lo stesso passo o prima, lo toglie dal giro);
        # uno di soli file del nucleo nella M1, che scioglie i giri (non aspetta nessun modulo; revisione della M1: prima
        # la prova gli dava la M10, una regola che il piano non dice)
        passi = [di['passo'].get(di['file'].get(f)) for f in chiave[1]]
        passi = [p for p in passi if p]
        return min(passi, key=_passo) if passi else 'M1'
    da, tipo, a = chiave
    if tipo == 'area':
        moduli = [di['file'].get(da)] + [di['area'].get(x) for x in nomi]
    else:
        moduli = [modulo_di(Uso(da, tipo, a, None, 0), di, 'da'), modulo_di(Uso(da, tipo, a, None, 0), di, 'a')]
    passi = [di['passo'].get(m) for m in moduli if m]
    passi = [p for p in passi if p]
    return min(passi, key=_passo) if passi else None


def voci_del_menu():
    """Ogni voce di menu.py con il suo modulo: [(dove, parola, endpoint, condizione, modulo)] per le voci, le voci delle
    tendine (Aiuto), le linguette e i collegamenti nascosti."""
    uscita = []
    for v in MENU.VOCI:
        uscita.append(('voce %s' % v['chiave'], v['parola'], v['endpoint'], v['condizione'], v.get('modulo')))
        for x in v['tendina'] or []:
            uscita.append(('tendina %s' % v['chiave'], x['parola'], x.get('endpoint'), x.get('condizione'),
                           x.get('modulo')))
    for chiave, gruppo in MENU.LINGUETTE.items():
        for x in gruppo['voci']:
            uscita.append(('linguetta di %s' % chiave, x['parola'], x['endpoint'], x.get('condizione'), x.get('modulo')))
            for pagina in sorted(x.get('pagine') or ()):        # le pagine in cui si accende: sono sue anche loro
                uscita.append(('pagine della linguetta %s' % x['parola'], x['parola'], pagina, None, x.get('modulo')))
    for x in MENU.NASCOSTI:
        uscita.append(('nascosto', x['parola'], x.get('endpoint'), x.get('condizione'), x.get('modulo')))
    return uscita


def moduli_della_pagina(endpoint, di, censimento=None):
    """I moduli delle aree di una pagina (quelle del censimento di accessi.py); il nucleo per chi non porta a una pagina.
    None se la pagina non è nel censimento."""
    censimento = accessi.CENSIMENTO if censimento is None else censimento
    if not endpoint:
        return {M.NUCLEO}
    area = censimento.get(endpoint)
    if area is None:
        return None
    return {di['area'].get(a) for a in (area if isinstance(area, tuple) else (area,))}


def problemi_del_menu(voci, di, elenco, censimento=None):
    """Quello che non torna fra menu.py e moduli: una voce senza modulo, o con un modulo che non è quello dell'area della
    sua pagina; una condizione di un altro modulo; le voci che un modulo scrive in moduli.py diverse da quelle di menu.py."""
    problemi = []
    codici = {m['codice'] for m in elenco}
    for dove_, parola, endpoint, condizione, modulo in voci:
        nome = '%s «%s» (%s)' % (dove_, parola, endpoint or 'senza pagina')
        if not modulo:
            problemi.append('menu.py: %s senza modulo (modulo=…)' % nome)
            continue
        if modulo not in codici:
            problemi.append('menu.py: %s con un modulo sconosciuto: %s' % (nome, modulo))
            continue
        attesi = moduli_della_pagina(endpoint, di, censimento)
        if attesi is None:
            problemi.append('menu.py: %s porta a una pagina senza area nel censimento di accessi.py' % nome)
        elif modulo not in attesi:
            problemi.append('menu.py: %s è del modulo %s, ma la sua pagina è di un\'area di %s' % (
                nome, modulo, ', '.join(sorted(x or '(nessuno)' for x in attesi))))
        if isinstance(condizione, str):
            di_chi = di['file'].get(FUNZIONI.get(condizione))
            if di_chi not in (modulo, M.NUCLEO):
                problemi.append('menu.py: %s ha la condizione %s, che è del modulo %s' % (nome, condizione, di_chi))
    for m in elenco:
        if m['codice'] == M.NUCLEO:
            if m['agganci'].get('menu'):
                problemi.append('moduli.py, nucleo: le voci del nucleo non si scrivono (sono tutte le altre)')
            continue
        scritte = set(m['agganci'].get('menu', ()))
        in_menu = {endpoint for _, _, endpoint, _, modulo in voci if modulo == m['codice'] and endpoint}
        if scritte != in_menu:
            problemi.append('moduli.py, %s: le voci del menu scritte (%s) non sono quelle di menu.py con il suo modulo (%s)'
                            % (m['codice'], ', '.join(sorted(scritte)) or 'nessuna',
                               ', '.join(sorted(in_menu)) or 'nessuna'))
    return problemi


def problemi_delle_parti(elenco, di, notifiche=None, esportazioni=None):
    """Quello che non torna fra le parti registrate in agganci.py e moduli.py: una parte registrata da un file di un altro
    modulo, le aree delle sue notifiche di un altro modulo (o che non ci sono in accessi.py), la pagina a cui portano di
    un altro modulo, i nomi scritti in moduli.py diversi da quelli registrati."""
    notifiche = AG.NOTIFICHE if notifiche is None else notifiche
    esportazioni = AG.ESPORTAZIONI if esportazioni is None else esportazioni
    problemi = []
    aree = set(accessi.CODICI_AREE) | set(accessi.CATEGORIE)
    for tipo, parti, funzione in (('notifiche', notifiche, 'funzione'), ('esportazioni', esportazioni, 'scrivi')):
        for p in parti:
            file = (getattr(p[funzione], '__module__', '') or '').split('.')[0] + '.py'
            if di['file'].get(file) != p['modulo']:
                problemi.append('agganci.py: la parte %s «%s» del modulo %s è registrata da %s, che è del modulo %s'
                                % (tipo, p['nome'], p['modulo'], file, di['file'].get(file)))
            for inizio, area, pagina in p.get('chiavi', ()):
                if area not in aree:
                    problemi.append('agganci.py: le notifiche «%s…» di %s hanno un\'area che non c\'è in accessi.py: %s'
                                    % (inizio, p['nome'], area))
                elif di['area'].get(area) != p['modulo']:
                    problemi.append('agganci.py: le notifiche «%s…» di %s (modulo %s) hanno l\'area %s, del modulo %s'
                                    % (inizio, p['nome'], p['modulo'], area, di['area'].get(area)))
                if pagina is not None and p['modulo'] not in (moduli_della_pagina(pagina, di) or set()):
                    problemi.append('agganci.py: le notifiche «%s…» di %s portano a %s, che non è del modulo %s'
                                    % (inizio, p['nome'], pagina, p['modulo']))
        for m in elenco:
            scritte = set(m['agganci'].get(tipo, ()))
            registrate = {p['nome'] for p in parti if p['modulo'] == m['codice']}
            if scritte != registrate:
                problemi.append('moduli.py, %s: le parti %s scritte (%s) non sono quelle registrate in agganci.py (%s)'
                                % (m['codice'], tipo, ', '.join(sorted(scritte)) or 'nessuna',
                                   ', '.join(sorted(registrate)) or 'nessuna'))
        senza = sorted({p['modulo'] for p in parti} - {m['codice'] for m in elenco})
        if senza:
            problemi.append('agganci.py: parti %s di moduli che non ci sono: %s' % (tipo, ', '.join(senza)))
    # una parte delle esportazioni che non va in fondo sta in un posto della pagina (esportazioni.PARTI, senza «tutto
    # insieme»): altrimenti non comparirebbe mai (revisione della M1); agganci.POSTI_ESPORTAZIONI dice gli stessi posti
    posti = [p for p, _ in ESP.PARTI if p != 'tutto']
    for p in esportazioni:
        if not p['in_fondo'] and p['nome'] not in posti:
            problemi.append('agganci.py: la parte delle esportazioni «%s» del modulo %s non è un posto della pagina (%s): '
                            'non comparirebbe mai' % (p['nome'], p['modulo'], ', '.join(posti)))
    if list(AG.POSTI_ESPORTAZIONI) != posti:
        problemi.append('agganci.POSTI_ESPORTAZIONI (%s) non sono le parti della pagina di esportazioni.py (%s)'
                        % (', '.join(AG.POSTI_ESPORTAZIONI), ', '.join(posti)))
    return problemi


REGISTRA_MENU = {'registra_voce': 2, 'registra_linguetta': 1}     # la funzione e la posizione dell'endpoint


def voci_scritte(py=None):
    """{file: pagine delle voci e delle linguette che quel file registra (registra_voce, registra_linguetta, anche le
    pagine= di una linguetta)}: dove sta scritta ogni voce. Oggi tutte in menu.py; un modulo può registrare le sue dal
    suo file (dalla M2, quando va nella sua cartella)."""
    py = PY if py is None else py
    uscita = collections.defaultdict(set)
    for nome, testo in py.items():
        chiave = ('voci', nome, testo)
        if chiave not in _GIA_LETTI:
            trovate = set()
            for n in ast.walk(ast.parse(testo)):
                if isinstance(n, ast.Call):
                    f = n.func.attr if isinstance(n.func, ast.Attribute) else getattr(n.func, 'id', None)
                    if f in REGISTRA_MENU:
                        x = n.args[REGISTRA_MENU[f]] if len(n.args) > REGISTRA_MENU[f] else \
                            next((k.value for k in n.keywords if k.arg == 'endpoint'), None)
                        valori = [x] + [y for k in n.keywords if k.arg == 'pagine' for y in getattr(k.value, 'elts', [])]
                        trovate |= {v.value for v in valori if isinstance(v, ast.Constant) and isinstance(v.value, str)}
            _GIA_LETTI[chiave] = trovate
        if _GIA_LETTI[chiave]:
            uscita[nome] = _GIA_LETTI[chiave]
    return uscita


def agganci_dichiarati(elenco, di, voci=None, notifiche=None, esportazioni=None, usi=None, scritte=None):
    """{chiave: (None, modulo, quante voci)}: i legami che gli agganci permettono, e i problemi degli agganci. Le parti
    delle notifiche e delle esportazioni non fanno legami (chi le registra usa agganci.py, del nucleo): qui si controlla
    solo che dicano lo stesso di moduli.py. Le voci del menu sì, quando stanno in menu.py (nucleo), che nomina così le
    pagine dei moduli: lo può fare solo nelle voci con il modulo di quella pagina (quello della sua area), e così una
    condizione (ci_sono_sale, della Sala) solo nelle voci del suo modulo. Una voce che un modulo registra dal suo file
    (registra_voce o registra_linguetta: revisione della M1, prima la prova la voleva in menu.py) non fa legami; da un
    file di un altro modulo è un legame come gli altri. Una voce di un modulo che non sta scritta né in menu.py né in un
    file del suo modulo è un aggancio che non c'è (il lettore non la vede)."""
    voci = voci_del_menu() if voci is None else voci
    usi = USI if usi is None else usi
    scritte = voci_scritte() if scritte is None else scritte
    problemi = []
    for m in elenco:
        if set(m['agganci']) != set(M.TIPI_AGGANCIO):
            problemi.append('%s: gli agganci vanno divisi in %s' % (m['codice'], ', '.join(M.TIPI_AGGANCIO)))
        elif not all(isinstance(x, str) and x for v in m['agganci'].values() for x in v):
            problemi.append('%s: gli agganci sono nomi (pagine del menu, parti registrate in agganci.py)' % m['codice'])
    if problemi:
        return {}, problemi
    problemi += problemi_del_menu(voci, di, elenco)
    problemi += problemi_delle_parti(elenco, di, notifiche, esportazioni)
    nel_menu = {u.a for u in usi if u.da == 'menu.py' and u.tipo == 'pagina'}
    # (None: tutti i nomi, il modulo, quante voci lo nominano: menu.py non lo può nominare più volte, fuori dalle voci)
    uscita = {}
    condizioni = collections.defaultdict(list)
    for dove_, parola, endpoint, condizione, modulo in voci:
        in_menu = not endpoint or endpoint in nel_menu
        if isinstance(condizione, str) and in_menu:
            condizioni[condizione].append(modulo)
        if not endpoint or not modulo or modulo == M.NUCLEO or modulo_della_pagina(endpoint, di) != modulo:
            continue
        if in_menu:
            chiave = ('menu.py', 'pagina', endpoint)
            uscita[chiave] = (None, modulo, uscita.get(chiave, (0, 0, 0))[2] + 1)
        elif not any(endpoint in pagine for f, pagine in scritte.items() if di['file'].get(f) == modulo):
            problemi.append('AGGANCIO CHE NON C\'È (%s): %s «%s» (%s) non è scritta né in menu.py né in un file del suo '
                            'modulo (registra_voce, registra_linguetta): il lettore non la vede' % (
                                modulo, dove_, parola, endpoint))
    for condizione, moduli_ in condizioni.items():
        di_chi = di['file'].get(FUNZIONI.get(condizione))
        if set(moduli_) == {di_chi} and di_chi != M.NUCLEO:
            uscita[('menu.py', 'funzione dei modelli', condizione)] = (None, di_chi, len(moduli_))
    return uscita, problemi


def confronta(trovati, giri_trovati, testo_elenco, di, elenco_moduli=None, voci=None, notifiche=None,
              esportazioni=None, usi=None, scritte=None):
    """I problemi fra i legami trovati e l'elenco (più gli agganci). Torna (problemi, righe dell'elenco)."""
    elenco_moduli = M.MODULI if elenco_moduli is None else elenco_moduli
    righe, problemi = leggi_elenco(testo_elenco)
    agganci, problemi_agganci = agganci_dichiarati(elenco_moduli, di, voci, notifiche, esportazioni, usi, scritte)
    problemi += problemi_agganci
    for chiave, (nomi, righe_uso) in sorted(trovati.items()):
        # quello che resta da scrivere nell'elenco, tolto quello che permette un aggancio
        if chiave in agganci and len(agganci[chiave]) > 2 and len(righe_uso) > agganci[chiave][2]:
            problemi.append('FUORI DALLE VOCI: %s, in %d righe (%s) ma in %d voci del modulo %s: menu.py lo nomina solo '
                            'nelle voci di quel modulo' % (' '.join(chiave), len(righe_uso),
                                                          ', '.join(map(str, righe_uso)), agganci[chiave][2],
                                                          agganci[chiave][1]))
            continue
        if chiave in agganci:
            permessi = agganci[chiave][0]
            if permessi is not None and set(permessi) - set(nomi):
                problemi.append('AGGANCIO CHE NON C\'È (%s): %s non usa %s (va tolto da moduli.py)' % (
                    agganci[chiave][1], ' '.join(chiave), ', '.join(sorted(set(permessi) - set(nomi)))))
            restano = () if permessi is None else tuple(sorted(set(nomi) - set(permessi)))
            if not restano:
                for r in righe.get(chiave, []):
                    problemi.append('DOPPIO (confini.txt:%d): %s è un aggancio di %s' % (r.numero, ' '.join(chiave),
                                                                                       agganci[chiave][1]))
                continue
            nomi = restano
        scritte = righe.get(chiave, [])
        if not scritte:
            problemi.append('NUOVO: %s (non è un aggancio e non è nell\'elenco: scioglierlo, o scriverlo in confini.txt '
                            'con il suo passo)' % scrivi_riga('M?', chiave, nomi))
            continue
        scritti = {n for r in scritte for n in r.nomi}
        piu, via = sorted(set(nomi) - scritti), sorted(scritti - set(nomi))
        if piu or via:
            problemi.append('CAMBIATO (confini.txt:%s): %s%s%s' % (
                ', '.join(str(r.numero) for r in scritte), ' '.join(chiave),
                (' · usa anche ' + ', '.join(piu)) if piu else '', (' · non usa più ' + ', '.join(via)) if via else ''))
    for giro in giri_trovati:
        if ('giro', giro) not in righe:
            problemi.append('NUOVO: %s (un giro di file che si chiamano a vicenda: scioglierlo, o scriverlo)'
                            % scrivi_riga(limite(('giro', giro), di), ('giro', giro), ()))
    presenti = set(trovati) | {('giro', g) for g in giri_trovati}
    for chiave, scritte_ in sorted(righe.items(), key=lambda x: x[1][0].numero):
        for riga in scritte_:
            if chiave not in presenti:
                problemi.append('NON C\'È PIÙ (confini.txt:%d): %s (si è sciolto: la riga va tolta)'
                                % (riga.numero, scrivi_riga(riga.passo, chiave, riga.nomi)))
                continue
            if riga.passo in M.PASSI and _passo(riga.passo) <= _passo(PASSO_FATTO):
                problemi.append('GIÀ FATTO (confini.txt:%d): %s (il passo %s è finito: il legame va sciolto ora)'
                                % (riga.numero, scrivi_riga(riga.passo, chiave, riga.nomi), riga.passo))
                continue
            massimo = limite(chiave, di, riga.nomi)
            if massimo and riga.passo in M.PASSI and _passo(riga.passo) > _passo(massimo):
                problemi.append('TROPPO TARDI (confini.txt:%d): %s si scioglie entro %s, non %s' % (
                    riga.numero, scrivi_riga(riga.passo, chiave, riga.nomi), massimo, riga.passo))
    for chiave, (nomi, chi, *_) in sorted(agganci.items()):
        if chiave not in trovati:
            problemi.append('AGGANCIO CHE NON C\'È (%s): %s (la voce del menu c\'è, ma il lettore non vede il suo legame)'
                            % (chi, ' '.join(chiave)))
    return problemi, righe


# =================================================================== i controlli
DI = mappa_dei_moduli()
USI = tutti_gli_usi()
TROVATI = {**legami(USI, DI), **fuori_posto(DI)}
GIRI = tutti_i_giri(USI, DI)
TESTO_ELENCO = leggi(ELENCO) if os.path.exists(ELENCO) else ''


def problemi_dei_moduli(elenco, programma, modelli, statici_presenti, aree, categorie):
    """Quello che non torna in moduli.py: file, modelli e statici di nessuno, di due moduli o che non ci sono; aree."""
    problemi = []
    codici = [m['codice'] for m in elenco]
    if len(set(codici)) != len(codici) or M.NUCLEO not in codici:
        problemi.append('i codici dei moduli devono essere diversi, e il nucleo ci deve essere: %s' % codici)
    for m in elenco:
        if (m['codice'] == M.NUCLEO) != (m['passo'] is None) or (m['passo'] is not None and m['passo'] not in M.PASSI):
            problemi.append('%s: passo %r (il nucleo nessuno, un modulo uno di %s)' % (m['codice'], m['passo'],
                                                                                     ', '.join(M.PASSI)))
    for chiave, tutti, nome in (('file', programma, 'file Python'), ('modelli', modelli, 'modello'),
                                ('statici', statici_presenti, 'file statico'), ('aree', None, 'area')):
        conto = collections.Counter(x for m in elenco for x in m[chiave])
        for x, n in sorted(conto.items()):
            if n > 1:
                problemi.append('%s %s in %d moduli' % (nome, x, n))
            if tutti is not None and x not in tutti:
                problemi.append('%s %s scritto in moduli.py ma non c\'è' % (nome, x))
        if tutti is not None and chiave != 'statici':
            for x in sorted(set(tutti) - set(conto)):
                problemi.append('%s %s di nessun modulo (scriverlo in moduli.py)' % (nome, x))
    tutte = set(aree) | set(categorie)
    scritte = {a for m in elenco for a in m['aree']}
    for a in sorted(tutte - scritte):
        problemi.append('l\'area %s di accessi.py non è di nessun modulo' % a)
    for a in sorted(scritte - tutte):
        problemi.append('l\'area %s di moduli.py non c\'è in accessi.py' % a)
    return problemi


def p_moduli():
    problemi = problemi_dei_moduli(M.MODULI, PROGRAMMA, set(HTML), STATICI, accessi.CODICI_AREE, accessi.CATEGORIE)
    assert not problemi, '; '.join(problemi)
    assert len(M.MODULI) == 9, 'il nucleo e gli otto moduli: %d' % len(M.MODULI)
    # le funzioni di moduli.py (per la M2) dicono lo stesso di questa prova
    for f, m in DI['file'].items():
        assert M.modulo_del_file(f) == m, (f, M.modulo_del_file(f), m)
    for f, m in DI['modello'].items():
        assert M.modulo_del_modello(f) == m, (f, M.modulo_del_modello(f), m)
    for a, m in DI['area'].items():
        assert M.modulo_dell_area(a) == m and M.PER_CODICE[m]['codice'] == m, (a, M.modulo_dell_area(a), m)
    assert M.modulo_dello_statico('turni.js') == 'turni' and M.modulo_dello_statico('gestionale.js') == M.NUCLEO
    assert M.modulo_del_file('nuovo.py') is None and M.modulo_del_modello('nuovo.html') is None
    return '%d moduli più il nucleo: %d file Python, %d modelli, %d file statici dei moduli, %d aree e categorie' % (
        len(M.MODULI) - 1, len(PROGRAMMA), len(HTML), len(STATICI_DEI_MODULI),
        len(accessi.CODICI_AREE) + len(accessi.CATEGORIE))


def g_moduli():
    """Gemello di p_moduli: un file Python nuovo, un modello di due moduli, un'area di nessuno, un'area che non c'è, uno
    statico che non c'è, un passo sbagliato: ognuno si vede."""
    import copy
    casi = []
    casi.append(('file nuovo', M.MODULI, PROGRAMMA | {'nuovo.py'}, set(HTML), accessi.CODICI_AREE, 'nuovo.py di nessun'))
    doppio = copy.deepcopy(list(M.MODULI))
    doppio[1]['modelli'] += ('sala.html',)
    casi.append(('modello in due', doppio, PROGRAMMA, set(HTML), accessi.CODICI_AREE, 'sala.html in 2'))
    casi.append(('area di nessuno', M.MODULI, PROGRAMMA, set(HTML), accessi.CODICI_AREE + ('magazzino',),
                 'magazzino di accessi.py non è di nessun'))
    senza = copy.deepcopy(list(M.MODULI))
    senza[0]['aree'] += ('cucina',)
    casi.append(('area che non c\'è', senza, PROGRAMMA, set(HTML), accessi.CODICI_AREE, 'cucina di moduli.py non c\'è'))
    statico = copy.deepcopy(list(M.MODULI))
    statico[1]['statici'] += ('turni-vecchio.js',)
    casi.append(('statico che non c\'è', statico, PROGRAMMA, set(HTML), accessi.CODICI_AREE, 'turni-vecchio.js scritto'))
    passo = copy.deepcopy(list(M.MODULI))
    passo[2]['passo'] = 'M11'
    casi.append(('passo sbagliato', passo, PROGRAMMA, set(HTML), accessi.CODICI_AREE, "passo 'M11'"))
    for nome, elenco, programma, modelli, aree, atteso in casi:
        problemi = problemi_dei_moduli(elenco, programma, modelli, STATICI, aree, accessi.CATEGORIE)
        assert any(atteso in p for p in problemi), '%s: non visto (%s)' % (nome, problemi)
    return '%d casi visti' % len(casi)


def p_usi_letti():
    """Il lettore vede gli usi di ogni tipo, nei file Python e nei modelli, anche quelli permessi (il gemello di tutta la
    prova: se non vedesse niente, un elenco vuoto passerebbe); ci_sono_sale la dà la Sala; i giri li trova (su un grafo
    finto: a → b → c → a, e d fuori)."""
    conto = collections.Counter((u.tipo, u.da.rsplit('.', 1)[-1]) for u in USI)
    attesi = [('importa', 'py'), ('pagina', 'py'), ('pagina', 'html'), ('pagina', 'js'), ('modello', 'py'),
              ('modello', 'html'), ('funzione dei modelli', 'py'), ('funzione dei modelli', 'html'),
              ('file statico', 'html')]
    mancano = [a for a in attesi if not conto[a]]
    assert not mancano, 'il lettore non vede nessun uso di: %s' % mancano
    chiavi = {(u.da, u.tipo, u.a) for u in USI}
    for a in (('personale.py', 'importa', 'calendario.py'), ('base.html', 'modello', '_menu.html'),
              ('personale_turni.html', 'file statico', 'turni.js'), ('esportazioni.py', 'modello', 'esportazioni.html'),
              ('guida.js', 'pagina', 'guida.indice'), ('ambulatori.py', 'importa', 'modelli.py')):
        assert a in chiavi, 'il lettore non vede %s' % (a,)
    assert FUNZIONI.get('ci_sono_sale') == 'sala.py' and FUNZIONI.get('puo') == 'accessi.py', FUNZIONI
    finto = [Uso('a.py', 'importa', 'b.py', None, 1), Uso('b.py', 'importa', 'c.py', None, 1),
             Uso('c.py', 'importa', 'a.py', None, 1), Uso('c.py', 'importa', 'd.py', None, 1),
             Uso('d.html', 'importa', 'c.py', None, 1)]
    assert giri(finto) == [('a.py', 'b.py', 'c.py')], giri(finto)
    return '%d usi letti (%s), %d legami fuori regola, %d giri' % (
        len(USI), ', '.join('%s %d' % ('%s in %s' % k, n) for k, n in sorted(conto.items())), len(TROVATI), len(GIRI))


def p_pagine():
    """Le pagine lette dal programma stanno nei file che la prova conosce, e le tabelle delle aree ci sono davvero."""
    fuori = sorted({f for f in PAGINE.values() if f not in PROGRAMMA})
    assert not fuori, 'pagine in file che non sono del programma: %s' % fuori
    for nome_file, tabelle in TABELLE.items():
        mancano = set(tabelle) - tabelle_trovate(PY[nome_file], nome_file)
        assert not mancano, 'TABELLE: %s non ha %s' % (nome_file, sorted(mancano))
    # gemello: senza le tabelle delle aree il censimento di accessi.py diventerebbe un legame per ogni pagina
    salvate = dict(TABELLE)
    try:
        TABELLE.clear()
        senza = legami(usi_python('accessi.py', PY['accessi.py']), DI)
    finally:
        TABELLE.update(salvate)
    assert ('accessi.py', 'pagina', 'personale.turni') in senza, 'gemello: senza le tabelle il censimento non si vede'
    con = legami(usi_python('accessi.py', PY['accessi.py']), DI)
    assert ('accessi.py', 'pagina', 'personale.turni') not in con
    return '%d pagine, %d tabelle delle aree' % (len(PAGINE), sum(len(t) for t in TABELLE.values()))


def p_confini():
    problemi, righe = confronta(TROVATI, GIRI, TESTO_ELENCO, DI)
    assert not problemi, '\n       '.join([''] + problemi)
    return '%d righe nell\'elenco (%d legami), tutte trovate; nessun legame nuovo' % (
        sum(len(x) for x in righe.values()), len(righe))


def punti_calcolati(py=None, html=None):
    """Quanti url_for, render_template e import con il nome calcolato ci sono in ogni file: {(file, chiamata): quanti}.
    Il nome si cerca nel primo argomento o in quello con la sua parola chiave (url_for(endpoint=…), import_module(name=…),
    render_template(template_name_or_list=…)), anche con un altro nome (from flask import url_for as _u, {% set _u =
    url_for %}); uno tutto scritto ('sala.' + 'giornata', 'personale.' ~ 'giorno') il lettore lo vede e non conta. Contano
    anche url_for e import_module non chiamati (passati o assegnati: chi li riceve chiede un nome che non si vede) e
    sys.modules con un nome calcolato."""
    py = PY if py is None else py
    html = HTML if html is None else html
    conto = collections.Counter()
    for nome, testo in py.items():
        albero = ast.parse(testo)
        alias, di_sys = _chiamate_con_nome(albero)
        chiamate = set()
        for n in ast.walk(albero):
            if isinstance(n, ast.Call):
                chiamata = _nome_della_chiamata(n.func, alias)
                if chiamata in CHIAMATE_CON_NOME:
                    chiamate.add(id(n.func))
                    x = _argomento_nome(n, chiamata)
                    scritto = _testo_python(x) if x is not None else None
                    if not (scritto and scritto[1]):
                        conto[(nome, chiamata)] += 1
            elif isinstance(n, ast.Subscript) and isinstance(n.value, ast.Attribute) and n.value.attr == 'modules' \
                    and isinstance(n.value.value, ast.Name) and n.value.value.id in di_sys \
                    and not (isinstance(n.slice, ast.Constant) and isinstance(n.slice.value, str)):
                conto[(nome, 'sys.modules')] += 1
        for n in ast.walk(albero):
            if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Load) and id(n) not in chiamate \
                    and alias.get(n.id, n.id) in CHIAMATE_CON_NOME:
                conto[(nome, alias.get(n.id, n.id) + ' non chiamata')] += 1
    for nome, testo in html.items():
        albero = A.app.jinja_env.parse(testo)
        altri = {'url_for'} | {n.target.name for n in albero.find_all(nodes.Assign)
                               if isinstance(n.node, nodes.Name) and n.node.name == 'url_for'
                               and isinstance(n.target, nodes.Name)}
        chiamate = set()
        for n in albero.find_all(nodes.Call):
            if isinstance(n.node, nodes.Name) and n.node.name in altri:
                chiamate.add(id(n.node))
                x = n.args[0] if n.args else next((k.value for k in n.kwargs if k.key == 'endpoint'), None)
                scritto = isinstance(x, nodes.Const) or (isinstance(x, nodes.Concat) and _testo_jinja(x)[1])
                if not scritto:
                    conto[(nome, 'url_for')] += 1
        for n in albero.find_all(nodes.Name):
            if n.name == 'url_for' and n.ctx == 'load' and id(n) not in chiamate:
                conto[(nome, 'url_for non chiamata')] += 1
        for n in albero.find_all((nodes.Include, nodes.Extends, nodes.Import, nodes.FromImport)):
            if not isinstance(n.template, nodes.Const):
                conto[(nome, type(n).__name__.lower())] += 1
    return dict(conto)


def p_punti_calcolati():
    trovati = punti_calcolati()
    diversi = ['%s %s: %d (scritti %d)' % (k[0], k[1], trovati.get(k, 0), PUNTI_CALCOLATI.get(k, 0))
               for k in sorted(set(trovati) | set(PUNTI_CALCOLATI)) if trovati.get(k, 0) != PUNTI_CALCOLATI.get(k, 0)]
    assert not diversi, 'nomi calcolati che il lettore non vede (scrivere il nome per intero, o in PUNTI_CALCOLATI ' \
                        'da dove vengono): ' + '; '.join(diversi)
    # gemello: un url_for con il nome in una variabile, in Python e in un modello, e un include calcolato si vedono
    finti = punti_calcolati({'cassa.py': PY['cassa.py'] + '\ndef _x(dove):\n    return url_for(dove)\n'},
                            {'listino.html': HTML['listino.html'] + '{{ url_for(dove) }}{% include nome %}'})
    assert finti.get(('cassa.py', 'url_for')) == 1 and finti.get(('listino.html', 'url_for')) == 1 \
        and finti.get(('listino.html', 'include')) == 1, finti
    # revisione della M1: il nome dato con la parola chiave, url_for e import_module con un altro nome o non chiamati,
    # sys.modules con un nome calcolato; uno tutto scritto ('sala.' + 'giornata') non conta (il lettore lo vede)
    forme = (('def _x(dove):\n    return url_for(endpoint=dove)\n', 'url_for'),
             ('from flask import url_for as _indirizzo\ndef _x(dove):\n    return _indirizzo(dove)\n', 'url_for'),
             ('import importlib\ndef _x(nome):\n    return importlib.import_module(name=nome)\n', 'import_module'),
             ('from importlib import import_module as _carica\ndef _x(nome):\n    return _carica(nome)\n',
              'import_module'),
             ('def _x(nome):\n    return render_template(template_name_or_list=nome)\n', 'render_template'),
             ('def _x(f=url_for):\n    return f\n', 'url_for non chiamata'),
             ('_x = import_module\n', 'import_module non chiamata'),
             ('import sys as _sys\ndef _x(nome):\n    return _sys.modules[nome]\n', 'sys.modules'))
    for forma, chiamata in forme:
        finti = punti_calcolati({'cassa.py': PY['cassa.py'] + '\n' + forma}, {})
        assert finti.get(('cassa.py', chiamata)) == 1, (forma, finti)
    for forma, chiamata in (('{{ url_for(endpoint=dove) }}', 'url_for'),
                            ('{% set _u = url_for %}{{ _u(dove) }}', 'url_for'),
                            ('{% set _u = url_for %}', 'url_for non chiamata')):
        finti = punti_calcolati({}, {'listino.html': HTML['listino.html'] + forma})
        assert finti.get(('listino.html', chiamata)) == 1, (forma, finti)
    scritti = punti_calcolati({'cassa.py': PY['cassa.py'] + "\ndef _x():\n    return url_for('sala.' + 'giornata')\n"},
                              {'listino.html': HTML['listino.html'] + "{{ url_for('personale.' ~ 'giorno') }}"})
    assert not scritti.get(('cassa.py', 'url_for')) and not scritti.get(('listino.html', 'url_for')), scritti
    return '%d punti, tutti scritti con da dove vengono i nomi; gemelli: %d forme calcolate viste, quelle tutte ' \
        'scritte no' % (sum(trovati.values()), 3 + len(forme) + 3)


# ----------------------------------------------------------------- i gemelli dei confini
def _con(py_in_piu=None, html_in_piu=None, elenco=None, moduli_=None, voci=None, notifiche=None, esportazioni=None,
         js_in_piu=None):
    """I problemi della prova con sorgenti cambiati (solo in memoria): file Python, modelli e file JavaScript in più o
    cambiati, un elenco o un moduli.py diversi, voci del menu o parti registrate diverse."""
    py = dict(PY)
    py.update(py_in_piu or {})
    html = dict(HTML)
    html.update(html_in_piu or {})
    js = dict(JS)
    js.update(js_in_piu or {})
    MODELLI_FINTI.update(set(html) - set(HTML))
    try:
        usi = tutti_gli_usi(py, html, js)
    finally:
        MODELLI_FINTI.clear()
    di = mappa_dei_moduli(moduli_)
    trovati = {**legami(usi, di), **fuori_posto(di)}
    return confronta(trovati, tutti_i_giri(usi, di), TESTO_ELENCO if elenco is None else elenco, di, moduli_, voci,
                     notifiche, esportazioni, usi, voci_scritte(py))[0]


_BASE = []


def _nuovi(problemi):
    """I problemi che non c'erano già senza cambiare niente: così un gemello guarda solo quello che il suo cambio fa
    (e non cade anche lui se l'elenco di oggi ha già un problema, che lo dice p_confini)."""
    if not _BASE:
        _BASE.append(set(_con()))
    return [p for p in problemi if p not in _BASE[0]]


def _vede(problemi, *pezzi):
    problemi = _nuovi(problemi)
    trovati = [p for p in problemi if all(x in p for x in pezzi)]
    assert trovati, 'non visto: %s (problemi nuovi: %s)' % (' … '.join(pezzi), problemi or 'nessuno')
    return trovati


def g_import_finto():
    """Un import finto fra due moduli (Cassa → Turni) in ogni forma: import, import … as, from … import, dentro una
    funzione, importlib. Ognuno fa cadere la prova; un import del nucleo dalla Cassa no."""
    assert not any(k[0] == 'cassa.py' and k[2] == 'personale.py' for k in TROVATI), 'oggi la Cassa non usa i Turni'
    forme = ('\nimport personale\npersonale.turni\n', '\nimport personale as p\np.giorno\n',
             '\nfrom personale import riposi\n', '\ndef _x():\n    import personale\n    return personale.mese\n',
             '\nimport importlib\nimportlib.import_module("personale")\n',
             # revisione della M1: con la parola chiave, con un altro nome, da sys.modules
             '\nimport importlib\nimportlib.import_module(name="personale")\n',
             '\nfrom importlib import import_module as _carica\n_carica("personale")\n',
             '\nimport sys as _sys\n_sys.modules["personale"]\n')
    for forma in forme:
        _vede(_con({'cassa.py': PY['cassa.py'] + forma}), 'NUOVO', 'cassa.py\timporta\tpersonale.py')
    assert not _nuovi(_con({'cassa.py': PY['cassa.py'] + '\nimport calendario\ncalendario.lunedi_di\n'})), \
        'un modulo che usa il nucleo è permesso'
    return '%d forme viste; il nucleo resta permesso' % len(forme)


def g_url_for_finto():
    """Un url_for finto verso un altro modulo, in un modello e in un file Python; un file statico di un altro modulo."""
    modello = 'personale_turni.html'
    _vede(_con(html_in_piu={modello: HTML[modello] + "\n<a href=\"{{ url_for('cassa.listino') }}\">x</a>\n"}),
          'NUOVO', modello + '\tpagina\tcassa.listino')
    _vede(_con({'personale.py': PY['personale.py'] + "\ndef _x():\n    return url_for('sala.giornata', iso='x')\n"}),
          'NUOVO', 'personale.py\tpagina\tsala.giornata')
    _vede(_con(html_in_piu={'listino.html': HTML['listino.html'] + "\n{{ url_for('static', filename='turni.js') }}\n"}),
          'NUOVO', 'listino.html\tfile statico\tturni.js')
    # gemello: url_for verso una pagina del nucleo da un modulo è permesso
    assert not _nuovi(_con(html_in_piu={modello: HTML[modello] + "\n{{ url_for('pazienti.elenco') }}\n"}))
    return 'modello, Python e file statico visti; il nucleo resta permesso'


def g_modello_finto():
    """Un modello di un altro modulo: render_template, include ed extends; e una funzione dei modelli di un altro."""
    _vede(_con({'cassa.py': PY['cassa.py'] + "\ndef _x():\n    return render_template('sala.html')\n"}),
          'NUOVO', 'cassa.py\tmodello\tsala.html')
    _vede(_con(html_in_piu={'listino.html': HTML['listino.html'] + "\n{% include '_personale_cella.html' %}\n"}),
          'NUOVO', 'listino.html\tmodello\t_personale_cella.html')
    _vede(_con(html_in_piu={'nuovo_di_cassa.html': "{% extends 'dove.html' %}"},
               moduli_=_moduli_con('cassa', modelli=('nuovo_di_cassa.html',))),
          'NUOVO', 'nuovo_di_cassa.html\tmodello\tdove.html')
    _vede(_con(html_in_piu={'listino.html': HTML['listino.html'] + "\n{% if ci_sono_sale() %}x{% endif %}\n"}),
          'NUOVO', 'listino.html\tfunzione dei modelli\tci_sono_sale')
    return 'render_template, include, extends e funzione dei modelli visti'


def _moduli_con(codice, **in_piu):
    import copy
    elenco = copy.deepcopy(list(M.MODULI))
    for m in elenco:
        if m['codice'] == codice:
            for chiave, valore in in_piu.items():
                if chiave == 'agganci':
                    m['agganci'] = dict(m['agganci'], **valore)
                else:
                    m[chiave] = m[chiave] + tuple(valore)
    return elenco


def g_nucleo_dipende():
    """Il nucleo che usa un modulo cade (comune.py importa i Turni), e così un giro nuovo: calendario.py (nucleo)
    importato da personale.py che importa i Turni."""
    problemi = _con({'calendario.py': PY['calendario.py'] + '\ndef _x():\n    import personale\n    return personale.turni\n'})
    _vede(problemi, 'NUOVO', 'calendario.py\timporta\tpersonale.py')
    _vede(problemi, 'NUOVO', 'giro', 'calendario.py', 'personale.py')
    return 'il nucleo che usa un modulo e il giro nuovo visti'


def g_elenco():
    """L'elenco con una voce in più (un legame che non c'è), con un nome in più, senza una voce, con un passo troppo
    tardi, con una riga doppia, scritta male o con un passo sconosciuto, senza il giro: ognuno fa cadere la prova. Le
    righe cambiate si prendono dall'elenco di oggi, qualunque siano."""
    righe = [r for r in TESTO_ELENCO.splitlines() if r and not r.startswith('#')]
    assert righe, 'l\'elenco è vuoto'
    _vede(_con(elenco=TESTO_ELENCO + 'M2\tcassa.py\timporta\tpersonale.py\tturni\n'), 'NON C\'È PIÙ',
          'cassa.py\timporta\tpersonale.py')
    importa = next(r for r in righe if '\timporta\t' in r and len(r.split('\t')) == 5)
    _vede(_con(elenco=TESTO_ELENCO.replace(importa, importa + ' nome_finto')), 'CAMBIATO', 'non usa più nome_finto')
    _vede(_con(elenco=TESTO_ELENCO.replace(importa + '\n', '')), 'NUOVO', importa.split('\t', 1)[1].rsplit('\t', 1)[0])
    tardi, entro = next((r, limite(c, DI, n)) for r in righe for c, n in [_chiave_della_riga(r)]
                        if c[0] != 'giro' and _passo(limite(c, DI, n) or 'M10') < _passo('M10'))
    _vede(_con(elenco=TESTO_ELENCO.replace(tardi, 'M10' + tardi[tardi.index('\t'):])), 'TROPPO TARDI', 'entro ' + entro)
    _vede(_con(elenco=TESTO_ELENCO + importa + '\n'), 'la stessa riga')
    _vede(_con(elenco=TESTO_ELENCO + 'M2 cassa.py importa personale.py\n'), 'separati da tab')
    _vede(_con(elenco=TESTO_ELENCO.replace(importa, 'M0' + importa[importa.index('\t'):])), 'passo sconosciuto')
    fatti = 'voce in più, nome in più, voce che manca, passo tardi, doppia, scritta male, passo sconosciuto'
    giro = next((r for r in righe if '\tgiro\t' in r), None)
    if giro is not None:                    # quando i giri non ci saranno più
        _vede(_con(elenco=TESTO_ELENCO.replace(giro + '\n', '')), 'NUOVO', 'giro')
        chiave, nomi = _chiave_della_riga(giro)
        if limite(chiave, DI) != 'M10':
            _vede(_con(elenco=TESTO_ELENCO.replace(giro, 'M10' + giro[giro.index('\t'):])), 'TROPPO TARDI',
                  'giro', 'entro ' + limite(chiave, DI))
        fatti += ', giro tolto o troppo tardi'
    # il passo di un giro: quello del primo dei suoi moduli, la M10 se è tutto nel nucleo
    assert limite(('giro', ('comune.py', 'servizi.py')), DI) == 'M1'
    assert limite(('giro', ('cassa.py', 'comune.py', 'sala.py')), DI) == 'M2'
    assert limite(('giro', ('comune.py', 'segreteria.py')), DI) == 'M9'
    return fatti


def _chiave_della_riga(riga):
    righe, _ = leggi_elenco(riga)
    (chiave, scritte), = righe.items()
    return chiave, scritte[0].nomi


def g_aggancio():
    """Un aggancio del menu permette il suo legame: una linguetta finta dei Turni in menu.py (personale.mese), con
    modulo='turni' e scritta fra le voci dei Turni in moduli.py, non cade; con il modulo di un altro, o senza, cade (il
    legame è nuovo, e la voce è fuori posto); scritta in moduli.py e non in menu.py cade; una voce dei Turni con la
    condizione della Sala cade; una voce con il suo modulo di cui il lettore non vede il legame cade."""
    sorgente = {'menu.py': PY['menu.py'] + "\nregistra_linguetta('turni', 'personale.mese', 'Mese', modulo='turni')\n"}
    con = _moduli_con('turni', agganci={'menu': ('personale.turni', 'personale.mese')})
    voci = voci_del_menu()

    def con_la_voce(modulo, condizione=None):
        return voci + [('linguetta di turni', 'Mese', 'personale.mese', condizione, modulo)]
    problemi = _nuovi(_con(sorgente, moduli_=con, voci=con_la_voce('turni')))
    assert not problemi, 'l\'aggancio del menu non permette il suo legame: %s' % problemi
    _vede(_con(sorgente, moduli_=con, voci=con_la_voce('cassa')), 'NUOVO', 'menu.py\tpagina\tpersonale.mese')
    _vede(_con(sorgente, moduli_=con, voci=con_la_voce('cassa')), 'è del modulo cassa')
    _vede(_con(sorgente, moduli_=con, voci=con_la_voce(None)), 'senza modulo')
    _vede(_con(sorgente, moduli_=con, voci=con_la_voce(None)), 'NUOVO', 'menu.py\tpagina\tpersonale.mese')
    _vede(_con(sorgente, moduli_=con), 'le voci del menu scritte', 'personale.mese')
    _vede(_con(sorgente, moduli_=con, voci=con_la_voce('turni', 'ci_sono_sale')), 'condizione ci_sono_sale', 'sala')
    _vede(_con(sorgente, moduli_=con, voci=con_la_voce('turni', 'ci_sono_sale')), 'NUOVO',
          'menu.py\tfunzione dei modelli\tci_sono_sale')
    _vede(_con(moduli_=con, voci=con_la_voce('turni')), 'AGGANCIO CHE NON C\'È', 'personale.mese', 'non è scritta')
    # revisione della M1: la stessa voce registrata dal file del suo modulo (personale.py) va bene, senza legami; da un
    # file di un altro modulo (cassa.py) è un legame nuovo
    dal_modulo = "\nimport menu as _menu\n_menu.registra_linguetta('turni', 'personale.mese', 'Mese', modulo='turni')\n"
    problemi = _nuovi(_con({'personale.py': PY['personale.py'] + dal_modulo}, moduli_=con, voci=con_la_voce('turni')))
    assert not problemi, 'la voce registrata dal file del suo modulo non è permessa: %s' % problemi
    _vede(_con({'cassa.py': PY['cassa.py'] + dal_modulo}, moduli_=con, voci=con_la_voce('turni')), 'NUOVO',
          'cassa.py\tpagina\tpersonale.mese')
    # gemello: la stessa linguetta del nucleo (una pagina dei Turni) non è un aggancio, è un legame nuovo
    _vede(_con(sorgente, voci=con_la_voce('nucleo')), 'NUOVO', 'menu.py\tpagina\tpersonale.mese')
    # menu.py che nomina la pagina o la condizione di un modulo anche fuori dalle sue voci (la riga piccola di un'altra
    # voce che chiama da sé ci_sono_sale) cade, anche se la voce del modulo c'è
    fuori = {'menu.py': PY['menu.py'] + "\ndef _sotto(vale):\n    return vale('ci_sono_sale')\n"}
    _vede(_con(fuori), 'FUORI DALLE VOCI', 'ci_sono_sale')
    fuori = {'menu.py': sorgente['menu.py'] + "\ndef _sotto(vale):\n    return url_for('personale.mese')\n"}
    _vede(_con(fuori, moduli_=con, voci=con_la_voce('turni')), 'FUORI DALLE VOCI', 'personale.mese')
    return 'voce di un modulo che permette il suo legame; modulo sbagliato o mancante; non in menu.py; condizione ' \
           'di un altro; voce che non si vede; voce del nucleo; pagina e condizione nominate fuori dalle voci; voce ' \
           'registrata dal file del suo modulo (permessa) e da quello di un altro (legame)'


def p_menu_moduli():
    """Ogni voce, linguetta, voce della tendina e collegamento nascosto di menu.py ha il suo modulo, quello dell'area
    della sua pagina, e ogni pagina del censimento di accessi.py ha un modulo; le voci dei moduli sono quelle scritte in
    moduli.py."""
    voci = voci_del_menu()
    problemi = problemi_del_menu(voci, DI, M.MODULI)
    assert not problemi, '; '.join(problemi)
    senza = sorted(p for p in accessi.CENSIMENTO if None in moduli_della_pagina(p, DI))
    assert not senza, 'pagine del censimento senza modulo: %s' % senza
    conto = collections.Counter(v[4] for v in voci)
    return '%d voci del menu (%s); %d pagine del censimento, ognuna con il suo modulo' % (
        len(voci), ', '.join('%s %d' % (m['codice'], conto[m['codice']]) for m in M.MODULI if conto[m['codice']]),
        len(accessi.CENSIMENTO))


def g_menu_moduli():
    """Gemello di p_menu_moduli: una voce senza modulo, con un modulo sconosciuto, con il modulo di un'altra area (la
    Sala dei Turni), una voce del nucleo che porta a una pagina di un modulo, una pagina del censimento con un'area di
    nessuno: ognuna si vede."""
    voci = voci_del_menu()
    sala = next(i for i, v in enumerate(voci) if v[2] == 'sala.giornata')
    casi = []
    for modulo, atteso in ((None, 'senza modulo'), ('magazzino', 'modulo sconosciuto'), ('turni', 'è del modulo turni'),
                           ('nucleo', 'è del modulo nucleo')):
        cambiate = list(voci)
        cambiate[sala] = cambiate[sala][:4] + (modulo,)
        problemi = problemi_del_menu(cambiate, DI, M.MODULI)
        assert any(atteso in p for p in problemi), '%s: non visto (%s)' % (atteso, problemi)
        casi.append(atteso)
    censimento = dict(accessi.CENSIMENTO, **{'sala.giornata': 'magazzino'})
    assert None in moduli_della_pagina('sala.giornata', DI, censimento), 'un\'area di nessuno non si vede'
    assert None not in moduli_della_pagina('sala.giornata', DI), 'oggi la Sala ha il suo modulo'
    return '%d casi visti, e l\'area di nessuno' % len(casi)


def p_parti():
    """Le parti delle notifiche e delle esportazioni registrate in agganci.py sono quelle scritte in moduli.py, ognuna
    registrata da un file del suo modulo, con le aree delle sue notifiche del suo modulo; accessi.py legge da lì l'area di
    ogni notifica."""
    problemi = problemi_delle_parti(M.MODULI, DI)
    assert not problemi, '; '.join(problemi)
    assert [p['ordine'] for p in AG.NOTIFICHE] == sorted(p['ordine'] for p in AG.NOTIFICHE)
    for inizio, area, pagina in AG.chiavi_notifiche():
        assert accessi.area_notifica(inizio + 'x-1') == area, (inizio, area)
        assert accessi.pagina_notifica(inizio + 'x-1') == (pagina or accessi.PRIMA_PAGINA.get(area)), inizio
    assert accessi.area_notifica('nuova-cosa-1') == accessi.SISTEMA, 'gemello: una chiave di nessuna parte'
    # fino alla M2 il programma non importa moduli.py (è solo l'elenco)
    assert not [u for u in USI if u.tipo == 'importa' and u.a == 'moduli.py'], 'il programma importa moduli.py'
    return '%d parti delle notifiche (%s), %d delle esportazioni (%s)' % (
        len(AG.NOTIFICHE), ', '.join('%s: %s' % (p['modulo'], p['nome']) for p in AG.NOTIFICHE), len(AG.ESPORTAZIONI),
        ', '.join('%s: %s' % (p['modulo'], p['nome']) for p in AG.ESPORTAZIONI))


def g_parti():
    """Gemello di p_parti: una parte registrata da un file di un altro modulo, una non scritta in moduli.py, una scritta e
    non registrata, le notifiche con l'area di un altro modulo o di nessuno, o che portano a una pagina di un altro: ognuna
    si vede."""
    import sala
    notifiche, esportazioni = list(AG.NOTIFICHE), list(AG.ESPORTAZIONI)
    della_sala = next(p for p in notifiche if p['modulo'] == 'sala')
    della_segreteria = next(p for p in notifiche if p['modulo'] == 'segreteria')
    casi = (
        ('registrata da un altro', notifiche + [dict(della_sala, modulo='cassa', nome='cassa',
                                                     chiavi=(('incasso-', 'cassa', None),), ordine=99)], esportazioni,
         'registrata da sala.py, che è del modulo sala'),
        ('non scritta', notifiche + [dict(della_sala, nome='sala due', chiavi=(('sala-due-', 'sala', None),),
                                          ordine=98)], esportazioni, 'le parti notifiche scritte (sala)'),
        ('non registrata', [p for p in notifiche if p['modulo'] != 'sala'], esportazioni, 'non sono quelle registrate'),
        ('area di un altro', [dict(p, chiavi=(('checklist-', 'segreteria', None),)) if p is della_sala else p
                              for p in notifiche], esportazioni, 'hanno l\'area segreteria, del modulo segreteria'),
        ('area di nessuno', [dict(p, chiavi=(('checklist-', 'magazzino', None),)) if p is della_sala else p
                             for p in notifiche], esportazioni, 'area che non c\'è in accessi.py'),
        ('pagina di un altro', [dict(p, chiavi=(('cosa-', 'segreteria', 'sala.giornata'),)) if p is della_segreteria
                                else p for p in notifiche], esportazioni, 'portano a sala.giornata'),
        ('esportazione non scritta', notifiche, esportazioni + [dict(esportazioni[0], nome='cassa')],
         'le parti esportazioni scritte'),
        ('esportazione di un altro', notifiche, [dict(p, modulo='sala') if p['nome'] == 'sala' else p
                                                 for p in esportazioni], 'che è del modulo ambulatori'),
        ('esportazione fuori dalla pagina', notifiche, esportazioni + [dict(esportazioni[0], nome='finto')],
         'non è un posto della pagina'),
    )
    for nome, n, e, atteso in casi:
        problemi = problemi_delle_parti(M.MODULI, DI, n, e)
        assert any(atteso in p for p in problemi), '%s: non visto (%s)' % (nome, problemi)
    # una parte in fondo con un nome suo va bene (il foglio «Per medico»)
    in_fondo = esportazioni + [dict(esportazioni[0], nome='finto in fondo', in_fondo=True)]
    assert not [p for p in problemi_delle_parti(M.MODULI, DI, notifiche, in_fondo) if 'posto della pagina' in p]
    assert 'sala' in [p['funzione'].__module__ for p in AG.NOTIFICHE] and sala.__name__ == 'sala'
    return '%d casi visti; una parte in fondo con un nome suo va bene' % len(casi)


def g_fuori_posto():
    """Una pagina nuova fuori posto (una pagina dei Turni con l'area della Cassa); una di più aree va bene se una è la sua
    (Cassa o Turni), e non se nessuna (Cassa o Sala)."""
    di = DI
    censimento = dict(accessi.CENSIMENTO, **{'personale.turni': 'cassa'})
    nuove = fuori_posto(di, censimento)
    assert ('personale.py', 'area', 'personale.turni') in nuove, 'la pagina fuori posto non si vede'
    trovati = {**legami(USI, di), **nuove}
    _vede(confronta(trovati, GIRI, TESTO_ELENCO, di)[0], 'NUOVO', 'personale.py\tarea\tpersonale.turni')
    assert ('personale.py', 'area', 'personale.turni') not in fuori_posto(di), 'oggi i Turni sono al loro posto'
    # una pagina di più aree va bene se il suo file è del modulo di una di loro, e non se di nessuna
    assert ('personale.py', 'area', 'personale.turni') not in fuori_posto(
        di, dict(accessi.CENSIMENTO, **{'personale.turni': ('cassa', 'turni')}))
    assert ('personale.py', 'area', 'personale.turni') in fuori_posto(
        di, dict(accessi.CENSIMENTO, **{'personale.turni': ('cassa', 'sala')}))
    return 'pagina fuori posto nuova vista; una di più aree con la sua, al suo posto'


# ----------------------------------------------------------------- i gemelli della revisione della M1
def g_indirizzi():
    """Gli indirizzi scritti a mano verso le pagine di un altro modulo (revisione della M1): nei file JavaScript (fetch,
    anche con ${…}), negli script e negli href dei modelli (anche dal nucleo, anche con {{ … }} dentro), in un redirect,
    in una somma, in un f-string e con %s in Python; un file statico di un altro modulo chiamato per indirizzo. Gemelli: lo
    stesso indirizzo in un commento del JavaScript o in una docstring non conta, e uno verso il nucleo è permesso."""
    casi = (
        (dict(js_in_piu={'dove.js': JS['dove.js'] + "\nfetch('/cassa/listino');\n"}), 'dove.js\tpagina\tcassa.listino'),
        (dict(js_in_piu={'gestionale.js': JS['gestionale.js'] + "\nfetch('/posti-letto');\n"}),
         'gestionale.js\tpagina\tsala.posti_letto'),
        (dict(js_in_piu={'dove.js': JS['dove.js'] + "\nvar u = `/personale/turni/giorno/${iso}`;\n"}),
         'dove.js\tpagina\tpersonale.giorno'),
        (dict(js_in_piu={'dove.js': JS['dove.js'] + "\nlocation.href = '/personale/turni/giorno/' + iso;\n"}),
         'dove.js\tpagina\tpersonale.giorno'),
        (dict(html_in_piu={'cassa.html': HTML['cassa.html'] + "\n<script>fetch('/personale/turni');</script>\n"}),
         'cassa.html\tpagina\tpersonale.turni'),
        (dict(html_in_piu={'cassa.html': HTML['cassa.html'] + '\n<script src="/static/dove.js"></script>\n'}),
         'cassa.html\tfile statico\tdove.js'),
        (dict(html_in_piu={'cassa.html': HTML['cassa.html'] + '\n<a href="/personale/turni">x</a>\n'}),
         'cassa.html\tpagina\tpersonale.turni'),
        (dict(html_in_piu={'oggi.html': HTML['oggi.html'] + '\n<a href="/dove-si-fa/">x</a>\n'}),
         'oggi.html\tpagina\tdovesifa.pagina'),
        (dict(html_in_piu={'cassa.html': HTML['cassa.html'] + '\n<a href="/personale/turni/giorno/{{ iso }}">x</a>\n'}),
         'cassa.html\tpagina\tpersonale.giorno'),
        (dict(py_in_piu={'cassa.py': PY['cassa.py'] + "\ndef _x():\n    return redirect('/personale/turni')\n"}),
         'cassa.py\tpagina\tpersonale.turni'),
        (dict(py_in_piu={'cruscotto.py': PY['cruscotto.py'] + "\ndef _x(iso):\n    return '/personale/turni/giorno/' + iso\n"}),
         'cruscotto.py\tpagina\tpersonale.giorno'),
        (dict(py_in_piu={'cruscotto.py': PY['cruscotto.py'] + "\ndef _x(iso):\n    return f'/personale/turni/giorno/{iso}'\n"}),
         'cruscotto.py\tpagina\tpersonale.giorno'),
        (dict(py_in_piu={'cruscotto.py': PY['cruscotto.py'] + "\ndef _x(iso):\n    return '/personale/turni/giorno/%s' % iso\n"}),
         'cruscotto.py\tpagina\tpersonale.giorno'),
    )
    for cambio, atteso in casi:
        _vede(_con(**cambio), 'NUOVO', atteso)
    for cambio in (dict(js_in_piu={'dove.js': JS['dove.js'] + "\n// fetch('/cassa/listino');\n/* '/posti-letto' */\n"}),
                   dict(py_in_piu={'cassa.py': PY['cassa.py'] + "\ndef _x():\n    \"\"\"Come '/personale/turni'.\"\"\"\n"}),
                   dict(html_in_piu={'cassa.html': HTML['cassa.html'] + '\n<a href="/pazienti">x</a>\n'}),
                   dict(js_in_piu={'turni.js': JS['turni.js'] + "\nfetch('/oggi');\n"})):
        assert not _nuovi(_con(**cambio)), (cambio, _nuovi(_con(**cambio)))
    return '%d indirizzi visti (JavaScript, modelli, Python); commenti, docstring e il nucleo no' % len(casi)


def g_gruppi():
    """Un modulo riconosciuto dal nome delle sue pagine (revisione della M1: aggiornamenti.py faceva
    endpoint.startswith('live.')): il prefisso di un gruppo di pagine, request.blueprint confrontato con un gruppo (anche
    in una tupla e nei modelli), un nome di pagina fatto con una somma di testi scritti. Gemello: il prefisso di un
    gruppo del nucleo è permesso."""
    for codice, atteso in (("endpoint.startswith('sala.')", 'sala.*'), ("request.blueprint == 'sala'", 'sala.*'),
                           ("request.blueprint in ('cassa', 'viste')", 'cassa.*'),
                           ("endpoint == 'sala.' + 'giornata'", 'sala.giornata')):
        _vede(_con({'accessi.py': PY['accessi.py'] + '\ndef _x(endpoint, request):\n    return %s\n' % codice}),
              'NUOVO', 'accessi.py\tpagina\t' + atteso)
    _vede(_con(html_in_piu={'oggi.html': HTML['oggi.html'] + "{% if request.blueprint == 'sala' %}x{% endif %}"}),
          'NUOVO', 'oggi.html\tpagina\tsala.*')
    _vede(_con(html_in_piu={'oggi.html': HTML['oggi.html'] + "{% if request.endpoint.startswith('cassa.') %}x{% endif %}"}),
          'NUOVO', 'oggi.html\tpagina\tcassa.*')
    assert not _nuovi(_con({'accessi.py': PY['accessi.py'] + "\ndef _x(endpoint):\n    return endpoint.startswith('viste.')\n"}))
    assert modulo_della_pagina('live.*', DI) == 'ambulatori' and modulo_della_pagina('viste.*', DI) == M.NUCLEO
    return 'prefisso, request.blueprint (anche in una tupla e nei modelli) e nome fatto di pezzi visti; il nucleo no'


def g_via_nucleo():
    """Un modulo che usa un altro modulo passando da un file del nucleo che lo importa (revisione della M1): live.py con
    cruscotto.cassa, esportazioni.py con importa.segreteria, from cruscotto import cassa, from importa import un nome della
    Segreteria. Gemello: un nome che il file del nucleo scrive lui è del nucleo; e un uso indiretto non fa giri."""
    for file, codice, atteso in (
            ('live.py', '\ndef _x(s, giorno):\n    return cruscotto.cassa.incassi(s, giorno)\n',
             'live.py\timporta\tcassa.py\tincassi'),
            ('esportazioni.py', '\ndef _x():\n    import importa\n    return importa.segreteria.chiudi_appunto_prenotato\n',
             'esportazioni.py\timporta\tsegreteria.py\tchiudi_appunto_prenotato'),
            ('live.py', '\nfrom cruscotto import cassa as _c\ndef _x():\n    return _c.incassi\n',
             'live.py\timporta\tcassa.py'),
            ('live.py', '\nfrom cruscotto import struttura_scelta as _s\n', 'live.py\timporta\tcomune.py')):
        if atteso.endswith('comune.py'):
            continue                    # (comune è del nucleo: qui sotto, il gemello)
        _vede(_con({file: PY[file] + codice}), 'NUOVO', atteso)
    # il nucleo: cruscotto.servizi (un file del nucleo) non è un legame, e nemmeno una funzione di cruscotto.py
    assert not _nuovi(_con({'live.py': PY['live.py'] + '\ndef _x(s):\n    return cruscotto.servizi.oggi, cruscotto.oggi\n'}))
    usi = tutti_gli_usi(dict(PY, **{'live.py': PY['live.py'] + '\ndef _x(s, g):\n    return cruscotto.cassa.incassi(s, g)\n'}))
    assert [u for u in usi if u.da == 'live.py' and u.a == 'cassa.py' and u.via == 'cruscotto.py'], 'uso indiretto'
    assert not [g for g in giri(usi) if 'live.py' in g and 'cassa.py' in g], 'un uso indiretto ha fatto un giro'
    return 'quattro forme viste (attributo, import dentro la funzione, from … import, nome preso dal nucleo); il nucleo no'


def g_predefiniti():
    """Un argomento con per valore predefinito il file importato (def f(cassa=cassa), lambda sala=sala, def f(c=cassa)):
    i nomi che usa sono di quel file (revisione della M1: prima la variabile copriva il file); e un valore predefinito si
    legge fuori dalla funzione (def f(cassa=cassa.cassa_mese)). Gemello: un argomento con lo stesso nome e un altro valore
    (cassa=True) resta una variabile."""
    for codice, atteso in (('\ndef _x(cassa=cassa):\n    return cassa.cassa_mese\n', ('cassa.py', 'cassa_mese')),
                           ('\n_x = lambda sala=sala: sala.giornata\n', ('sala.py', 'giornata')),
                           ('\ndef _x(c=cassa):\n    return c.cassa_mese\n', ('cassa.py', 'cassa_mese')),
                           # il valore predefinito si legge fuori: qui «cassa» è ancora il file, non l'argomento
                           ('\ndef _x(cassa=cassa.cassa_mese):\n    return cassa\n', ('cassa.py', 'cassa_mese'))):
        _vede(_con({'cruscotto.py': PY['cruscotto.py'] + codice}), 'CAMBIATO', 'cruscotto.py importa ' + atteso[0],
              atteso[1])
    assert not _nuovi(_con({'cruscotto.py': PY['cruscotto.py'] + '\ndef _x(cassa=True):\n    return cassa.real\n'}))
    return 'quattro forme viste; cassa=True resta una variabile'


def g_pagine_per_area():
    """Una pagina conta per il modulo della sua area, anche fuori posto (revisione della M1): un collegamento nuovo alle
    Conferme (Segreteria, scritte in viste.py) dalla Cassa è un legame, uno alla pagina per spostare (Agenda, scritta in
    segreteria.py) no; un file che nomina le sue pagine (viste.py e le Conferme) non fa legami. Una pagina di più aree è
    del modulo del suo file se è una di loro, altrimenti di quello della prima."""
    _vede(_con(html_in_piu={'cassa.html': HTML['cassa.html'] + "{{ url_for('viste.conferme') }}"}), 'NUOVO',
          'cassa.html\tpagina\tviste.conferme')
    assert not _nuovi(_con(html_in_piu={'cassa.html': HTML['cassa.html'] + "{{ url_for('segreteria.sposta', aid=1) }}"}))
    assert not _nuovi(_con({'viste.py': PY['viste.py'] + "\ndef _x():\n    return url_for('viste.conferme')\n"}))
    assert modulo_della_pagina('viste.conferme', DI) == 'segreteria'
    assert modulo_della_pagina('segreteria.sposta', DI) == M.NUCLEO
    due = dict(accessi.CENSIMENTO, **{'personale.turni': ('cassa', 'turni')})
    assert modulo_della_pagina('personale.turni', DI, due) == 'turni'
    due = dict(accessi.CENSIMENTO, **{'personale.turni': ('cassa', 'sala')})
    assert modulo_della_pagina('personale.turni', DI, due) == 'cassa'
    return 'Conferme dalla Cassa: legame; spostare dalla Cassa e Conferme da viste.py: no; pagine di più aree'


def g_giri_del_nucleo():
    """Un giro di soli file del nucleo si vede anche dentro un giro più grande, e si scioglie nella M1, che è fatta
    (revisione della M1): comune.py che importa di nuovo viste.py fa un giro nuovo che non si può scrivere; una riga con
    il passo M1 è «già fatta»."""
    problemi = _vede(_con({'comune.py': PY['comune.py'] + '\ndef _x():\n    import viste\n    return viste.cartella_effettiva\n'}),
                     'NUOVO', 'giro', 'comune.py', 'viste.py')
    assert any(p.startswith('NUOVO: M1\tgiro\t') and 'comune.py' in p and 'viste.py' in p for p in problemi), problemi
    finto = [Uso('comune.py', 'importa', 'viste.py', None, 1), Uso('viste.py', 'importa', 'comune.py', None, 1),
             Uso('viste.py', 'importa', 'sala.py', None, 1), Uso('sala.py', 'importa', 'comune.py', None, 1)]
    assert tutti_i_giri(finto, DI) == [('comune.py', 'sala.py', 'viste.py'), ('comune.py', 'viste.py')], \
        tutti_i_giri(finto, DI)
    righe = [r for r in TESTO_ELENCO.splitlines() if r and not r.startswith('#') and '\timporta\t' in r]
    _vede(_con(elenco=TESTO_ELENCO.replace(righe[0], 'M1' + righe[0][righe[0].index('\t'):])), 'GIÀ FATTO')
    assert not [r for r in TESTO_ELENCO.splitlines() if r.startswith(PASSO_FATTO + '\t')]
    return 'giro del nucleo nuovo visto (anche dentro un giro più grande); una riga della M1 è già fatta'


def import_non_usati(py, programma, altri=None):
    """[(file, file importato, nome o None per il file intero)]: i nomi del programma che un file importa e non usa, né
    lui né chi passa da lui (le prove e gli altri file: cruscotto.py usa sala.ha_sale, che sala.py prende da
    servizi.py). altri: i testi degli altri file Python (le prove), che possono usarli."""
    altri = {} if altri is None else altri
    alberi = {n: ast.parse(t) for n, t in list(py.items()) + list(altri.items())}
    esterni = set()
    for n, albero in alberi.items():
        di_file = {}
        for x in ast.walk(albero):
            if isinstance(x, ast.Import):
                for a in x.names:
                    di_file[a.asname or a.name.split('.')[0]] = a.name.split('.')[0] + '.py'
            elif isinstance(x, ast.ImportFrom) and x.level == 0 and x.module:
                esterni.update((x.module.split('.')[0] + '.py', a.name) for a in x.names)
        for x in ast.walk(albero):
            if isinstance(x, ast.Attribute) and isinstance(x.value, ast.Name) and x.value.id in di_file:
                esterni.add((di_file[x.value.id], x.attr))
    uscita = []
    for n in py:
        albero = alberi[n]
        usati = {x.id for x in ast.walk(albero) if isinstance(x, ast.Name) and not isinstance(x.ctx, ast.Store)}
        for x in ast.walk(albero):
            if isinstance(x, ast.ImportFrom) and x.level == 0 and x.module and x.module.split('.')[0] + '.py' in programma:
                for a in x.names:
                    nome = a.asname or a.name
                    if a.name != '*' and nome not in usati and (n, nome) not in esterni:
                        uscita.append((n, x.module.split('.')[0] + '.py', a.name))
            elif isinstance(x, ast.Import):
                for a in x.names:
                    nome = a.asname or a.name.split('.')[0]
                    if a.name.split('.')[0] + '.py' in programma and nome not in usati and (n, nome) not in esterni:
                        uscita.append((n, a.name.split('.')[0] + '.py', None))
    return uscita


def _prove_e_strumenti():
    """I testi delle prove e degli strumenti (usano i nomi del programma anche passando da un file)."""
    uscita = {}
    for cartella in (CARTELLA, os.path.join(CARTELLA, 'strumenti')):
        for n in sorted(os.listdir(cartella)):
            percorso = os.path.join(cartella, n)
            if n.endswith('.py') and os.path.isfile(percorso) and (cartella != CARTELLA or n not in PROGRAMMA):
                uscita[os.path.relpath(percorso, CARTELLA)] = leggi(percorso)
    return uscita


def p_import_usati():
    """Ogni nome che un file del programma importa da un altro file del programma lo usa lui, o chi passa da lui
    (revisione della M1: sala.py importava ancora leggi_impostazione, che non serviva più; un import che non serve è un
    legame finto, e fra due moduli sarebbe una riga di confini.txt in più). Quelli di prima della M1 sono scritti in
    NON_USATI_DI_PRIMA. Gemello: sala.py che importa di nuovo leggi_impostazione si vede."""
    altri = _prove_e_strumenti()
    trovati = set(import_non_usati(PY, PROGRAMMA, altri))
    nuovi = sorted(trovati - NON_USATI_DI_PRIMA, key=str)
    assert not nuovi, 'import che il file non usa (toglierli): %s' % nuovi
    via = sorted(NON_USATI_DI_PRIMA - trovati, key=str)
    assert not via, 'in NON_USATI_DI_PRIMA ma ora usati o tolti (toglierli dall\'elenco): %s' % via
    finto = dict(PY, **{'sala.py': PY['sala.py'].replace('MASSIMO_NOTTI, scrivi_impostazione)',
                                                         'MASSIMO_NOTTI, leggi_impostazione, scrivi_impostazione)')})
    assert finto['sala.py'] != PY['sala.py']
    assert ('sala.py', 'modelli.py', 'leggi_impostazione') in import_non_usati(finto, PROGRAMMA, altri), \
        'gemello: l\'import inutile in sala.py non si vede'
    return 'nessun import nuovo che non serve (%d di prima della M1, scritti); gemello visto' % len(NON_USATI_DI_PRIMA)


# =================================================================== resoconto e proposte
def passo_proposto(chiave, nomi):
    """Il passo proposto per una riga nuova: al più tardi quello del primo dei due moduli che si spegne (un giro: il primo
    dei suoi moduli, la M10 se è tutto nel nucleo). Una voce del menu, una notifica o una parte delle esportazioni non
    vanno qui: sono agganci."""
    return limite(chiave, DI, nomi) or 'M?'


def resoconto():
    righe, _ = leggi_elenco(TESTO_ELENCO)
    tutte = [r for scritte in righe.values() for r in scritte]
    per_passo = collections.Counter(r.passo for r in tutte)
    per_tipo = collections.Counter('giro' if r.chiave[0] == 'giro' else r.chiave[1] for r in tutte)
    print('\nL\'elenco dei legami di oggi da sciogliere (confini.txt): %d righe, %d legami' % (len(tutte), len(righe)))
    print('  per passo: ' + ', '.join('%s %d' % (p, per_passo[p]) for p in M.PASSI if per_passo[p]))
    print('  per tipo:  ' + ', '.join('%s %d' % (t, per_tipo[t]) for t in TIPI + ('area', 'giro') if per_tipo[t]))
    coppie, posto = collections.Counter(), collections.Counter()
    for r in tutte:
        k = r.chiave
        if k[0] == 'giro':
            continue
        da = DI['file'].get(k[0]) or DI['modello'].get(k[0])
        if k[1] == 'area':
            posto[(da, '/'.join(sorted({DI['area'].get(x) for x in r.nomi if DI['area'].get(x)})))] += 1
        else:
            coppie[(da, modulo_di(Uso(k[0], k[1], k[2], None, 0), DI, 'a'))] += 1
    print('  chi usa chi (righe, senza le pagine fuori posto e i giri):')
    for (da, a), n in sorted(coppie.items(), key=lambda x: (-x[1], x[0])):
        print('    %-14s → %-14s %3d' % (da, a, n))
    print('  pagine fuori posto (nel file di un modulo, con l\'area di un altro):')
    for (da, a), n in sorted(posto.items(), key=lambda x: (-x[1], x[0])):
        print('    nei file di %-14s pagine di %-14s %3d' % (da, a, n))
    permessi = agganci_dichiarati(M.MODULI, DI)[0]
    print('  agganci: %d voci del menu dei moduli (permettono %d legami di menu.py), %d parti delle notifiche, %d delle '
          'esportazioni' % (sum(1 for v in voci_del_menu() if v[4] != M.NUCLEO), len(permessi), len(AG.NOTIFICHE),
                            len(AG.ESPORTAZIONI)))
    for giro in GIRI:
        print('  giro di %d file: %s' % (len(giro), ', '.join(giro)))
        print('    si importano a vicenda: %s' % '; '.join('%s ↔ %s' % c for c in a_vicenda(USI, giro)))


def proponi():
    righe, _ = leggi_elenco(TESTO_ELENCO)
    permessi = agganci_dichiarati(M.MODULI, DI)[0]
    nuove = []
    for chiave, (nomi, _) in sorted(TROVATI.items()):
        if chiave not in righe and chiave not in permessi:
            nuove.append(scrivi_riga(passo_proposto(chiave, nomi), chiave, nomi))
    for giro in GIRI:
        if ('giro', giro) not in righe:
            nuove.append(scrivi_riga('M1', ('giro', giro), ()))
    print('\n'.join(nuove) if nuove else '(nessuna riga nuova)')


if '--proponi' in sys.argv:
    proponi()
    sys.exit(0)

prova('moduli.py: ogni file, modello e area in un modulo solo, e i passi', p_moduli)
prova('gemello: un file nuovo, un modello in due moduli, un\'area di nessuno o che non c\'è, un passo sbagliato', g_moduli)
prova('il lettore dei sorgenti vede gli usi di ogni tipo, nei file Python e nei modelli, e i giri (su un grafo finto)',
      p_usi_letti)
prova('le pagine stanno nei file del programma e le tabelle delle aree ci sono (gemello: senza, il censimento è un '
      'legame)', p_pagine)
prova('i nomi calcolati (url_for con una variabile…) sono quelli scritti, con da dove vengono (gemello: uno nuovo)',
      p_punti_calcolati)
prova('i confini: ogni legame fuori regola è un aggancio o è nell\'elenco, e ogni riga dell\'elenco c\'è', p_confini)
prova('gemello: un import finto fra due moduli, in ogni forma', g_import_finto)
prova('gemello: un url_for finto, in un modello e in Python, e un file statico di un altro modulo', g_url_for_finto)
prova('gemello: render_template, include, extends e funzioni dei modelli di un altro modulo', g_modello_finto)
prova('gemello: il nucleo che usa un modulo, e un giro nuovo', g_nucleo_dipende)
prova('gemello: l\'elenco con una voce in più, un nome in più, una voce in meno, un passo troppo tardi…', g_elenco)
prova('gemello: una voce del menu con il suo modulo permette il suo legame, solo quella', g_aggancio)
prova('il menu: ogni voce ha il suo modulo, quello dell\'area della sua pagina, e ogni pagina del censimento ha un modulo',
      p_menu_moduli)
prova('gemello: una voce senza modulo, con un modulo sconosciuto o di un\'altra area, una pagina di un\'area di nessuno',
      g_menu_moduli)
prova('le parti delle notifiche e delle esportazioni registrate in agganci.py sono quelle di moduli.py, al loro posto',
      p_parti)
prova('gemello: parti registrate da un altro modulo, non scritte o non registrate, con l\'area o la pagina di un altro',
      g_parti)
prova('gemello: una pagina fuori posto nuova; una di più aree con la sua, al suo posto', g_fuori_posto)
prova('gemello: indirizzi scritti a mano verso un altro modulo, in JavaScript, nei modelli e in Python', g_indirizzi)
prova('gemello: un modulo riconosciuto dal nome delle sue pagine (prefisso, request.blueprint, nome fatto di pezzi)',
      g_gruppi)
prova('gemello: un modulo usato passando da un file del nucleo che lo importa', g_via_nucleo)
prova('gemello: un argomento con per valore predefinito il file importato', g_predefiniti)
prova('gemello: una pagina conta per il modulo della sua area, anche fuori posto', g_pagine_per_area)
prova('gemello: un giro di soli file del nucleo, anche dentro un giro più grande, e una riga di un passo finito',
      g_giri_del_nucleo)
prova('ogni nome importato da un file del programma serve (gemello: l\'import inutile di sala.py)', p_import_usati)

for esito, nome, dettaglio in esiti:
    print('%-6s %s %s' % (esito, nome, dettaglio))
if '--resoconto' in sys.argv:
    resoconto()
rotte = [e for e in esiti if e[0] != 'OK']
print('%d prove totali, %d superate, %d da sistemare' % (len(esiti), len(esiti) - len(rotte), len(rotte)))
sys.exit(1 if rotte else 0)
