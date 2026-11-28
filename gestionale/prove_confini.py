# -*- coding: utf-8 -*-
"""La prova dei confini fra i moduli (M1, «Fondamenta dei moduli», primo passo, 28/11/2026; gli agganci dal secondo
passo, lo stesso giorno).

L'elenco dei moduli è moduli.py: il nucleo e gli otto moduli, con i loro file, modelli, file statici, aree e agganci. La
regola: un modulo usa il nucleo come vuole, un altro modulo solo con un aggancio; il nucleo non usa nessun modulo. Gli
agganci sono tre: le voci del menu (in menu.py, ognuna con il suo modulo: menu.py le può nominare solo lì), le parti
della campanella e quelle delle esportazioni (registrate in agganci.py, del nucleo: nessun legame). I legami che oggi
non rispettano la regola sono scritti, uno per riga, in confini.txt (uguale nelle due cartelle), ognuno con il passo del
piano in cui si scioglie (M2, M3…: dopo la M1 non ce n'è più nessuno della M1).

Come si trovano i legami, leggendo i sorgenti (senza far girare le pagine):
- nei file Python (ast): «import x», «from x import y», importlib.import_module('x') e __import__('x'), anche dentro
  le funzioni, con i nomi che il file usa di x; ogni testo scritto nel file che è il nome di una pagina (url_for, voci
  del menu, articoli della guida, confronti con request.endpoint…), di un modello di pagina (render_template), di una
  funzione dei modelli (la condizione di una voce del menu) o di un file statico di un modulo;
- nei modelli (l'albero di Jinja): include, extends, import (e ogni testo che è il nome di un modello), url_for con il
  nome di una pagina, url_for('static', filename=…) di un file di un modulo, le funzioni e i filtri dei modelli che
  dà un altro modulo (per esempio ci_sono_sale, della Sala).
Non sono legami le tabelle che descrivono aree e moduli (TABELLE qui sotto): il censimento di accessi.py e le sue
compagne dicono le aree delle pagine, e la prova le confronta con i moduli (le pagine fuori posto); MODULI di moduli.py
è l'elenco stesso. Dove un nome è calcolato (url_for con una variabile) il lettore non lo vede: quei punti sono contati
in PUNTI_CALCOLATI, con da dove vengono i nomi, e uno nuovo fa cadere la prova.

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
  si può spegnere (per esempio Segreteria → Sala al più tardi M7); un giro oltre il passo del primo dei suoi moduli
  (la M10 se è tutto nel nucleo);
- gli agganci: ogni voce, linguetta, voce della tendina e collegamento nascosto di menu.py ha il suo modulo, quello
  dell'area della sua pagina, e la sua condizione è del suo modulo; ogni pagina del censimento ha un modulo; le voci
  dei moduli in moduli.py sono quelle di menu.py; le parti registrate in agganci.py sono quelle di moduli.py, ognuna
  registrata da un file del suo modulo, con le aree delle sue notifiche (e le pagine a cui portano) del suo modulo; il
  programma non importa moduli.py;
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
import sys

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
from jinja2 import meta, nodes  # noqa: E402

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
STATICI = statici()
STATICI_DEI_MODULI = {s for m in M.MODULI for s in m['statici']}


# =================================================================== gli usi
Uso = collections.namedtuple('Uso', 'da tipo a nome riga')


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
    la funzione è proprio l'uso di un altro file). Quelli delle funzioni dentro di lei contano anche qui (basta così)."""
    a = funzione.args
    nomi = {x.arg for x in a.posonlyargs + a.args + a.kwonlyargs}
    nomi |= {x.arg for x in (a.vararg, a.kwarg) if x is not None}
    if not isinstance(funzione, ast.Lambda):
        for n in ast.walk(funzione):
            if isinstance(n, ast.Name) and isinstance(n.ctx, (ast.Store, ast.Del)):
                nomi.add(n.id)
            elif isinstance(n, (ast.Global, ast.Nonlocal)):
                nomi -= set(n.names)
    return nomi


def usi_python(nome_file, testo, programma=None):
    """Gli usi di un file Python: import (con i nomi usati) e testi che nominano pagine, modelli, funzioni dei modelli o
    file statici. Il file che usa è nome_file; «a» è il file, la pagina, il modello, la funzione o il file statico usato."""
    programma = PROGRAMMA if programma is None else programma
    albero = ast.parse(testo, filename=nome_file)
    usi = []
    importati = {}                       # nome locale -> file importato (import x, import x as y)
    genitori = {id(c): n for n in ast.walk(albero) for c in ast.iter_child_nodes(n)}

    def importa(modulo, riga, nomi, locale=None):
        if not modulo:
            return
        bersaglio = modulo.split('.')[0] + '.py'
        if bersaglio not in programma or bersaglio == nome_file:
            return
        if locale:
            importati[locale] = bersaglio
        for n in nomi:
            usi.append(Uso(nome_file, 'importa', bersaglio, n, riga))
        if not nomi:
            usi.append(Uso(nome_file, 'importa', bersaglio, None, riga))
    for n in ast.walk(albero):
        if isinstance(n, ast.Import):
            for a in n.names:
                importa(a.name, n.lineno, (), a.asname or a.name.split('.')[0])
        elif isinstance(n, ast.ImportFrom) and n.level == 0:
            importa(n.module, n.lineno, [a.name for a in n.names])
        elif isinstance(n, ast.Call):
            f = n.func
            chiamata = f.attr if isinstance(f, ast.Attribute) else getattr(f, 'id', None)
            if chiamata in ('import_module', '__import__') and n.args and isinstance(n.args[0], ast.Constant) \
                    and isinstance(n.args[0].value, str):
                importa(n.args[0].value, n.lineno, ('(importlib)',))

    locali = {}

    def coperto(nodo, nome):
        """Il nome, in questo punto, è una variabile di una funzione (cassa=True, «cassa, x = …»), non il file importato."""
        su = genitori.get(id(nodo))
        while su is not None:
            if isinstance(su, FUNZIONE):
                if id(su) not in locali:
                    locali[id(su)] = _locali(su)
                if nome in locali[id(su)]:
                    return True
            su = genitori.get(id(su))
        return False
    # i nomi usati dei file importati con «import x»: x.qualcosa; x da solo (passato a qualcuno) vale «tutto il modulo»
    attributi = set()
    for n in ast.walk(albero):
        if isinstance(n, ast.Attribute) and isinstance(n.value, ast.Name) and n.value.id in importati:
            attributi.add(id(n.value))
            if not coperto(n, n.value.id):
                usi.append(Uso(nome_file, 'importa', importati[n.value.id], n.attr, n.lineno))
    for n in ast.walk(albero):
        if isinstance(n, ast.Name) and n.id in importati and id(n) not in attributi and isinstance(n.ctx, ast.Load) \
                and not coperto(n, n.id):
            usi.append(Uso(nome_file, 'importa', importati[n.id], '(tutto il modulo)', n.lineno))
    # i testi: nomi di pagine, modelli, file statici dei moduli; le funzioni dei modelli solo come argomento di una
    # chiamata (la condizione di una voce del menu), non come chiave di un dizionario che si chiama allo stesso modo
    fuori = _dentro_le_tabelle(albero, nome_file)
    for n in ast.walk(albero):
        if isinstance(n, ast.Constant) and isinstance(n.value, str) and id(n) not in fuori:
            su = genitori.get(id(n))
            argomento = isinstance(su, ast.keyword) or (isinstance(su, ast.Call) and n in su.args)
            usi.extend(_testo(nome_file, n.value, n.lineno, funzioni=argomento))
    return [u for u in usi if not (u.tipo == 'importa' and u.nome is None and
                                   any(x.a == u.a and x.tipo == 'importa' and x.nome for x in usi))]


def _testo(da, valore, riga, funzioni=True):
    uscita = []
    if valore in PAGINE:
        uscita.append(Uso(da, 'pagina', valore, None, riga))
    if valore in HTML or valore in MODELLI_FINTI:
        uscita.append(Uso(da, 'modello', valore, None, riga))
    if funzioni and valore in FUNZIONI:
        uscita.append(Uso(da, 'funzione dei modelli', valore, None, riga))
    if valore in STATICI_DEI_MODULI:
        uscita.append(Uso(da, 'file statico', valore, None, riga))
    return uscita


MODELLI_FINTI = set()                    # i modelli in più delle prove gemelle


def usi_modello(nome, testo):
    """Gli usi di un modello: i testi (pagine, modelli, file statici), le funzioni e i filtri dei modelli."""
    albero = A.app.jinja_env.parse(testo, name=nome)
    usi = []
    for n in albero.find_all(nodes.Const):
        if isinstance(n.value, str):
            usi.extend(_testo(nome, n.value, n.lineno))
    for nome_var in meta.find_undeclared_variables(albero):
        if nome_var in FUNZIONI:
            riga = next((x.lineno for x in albero.find_all(nodes.Name) if x.name == nome_var), 0)
            usi.append(Uso(nome, 'funzione dei modelli', nome_var, None, riga))
    for n in albero.find_all(nodes.Filter):
        if n.name in FUNZIONI:
            usi.append(Uso(nome, 'funzione dei modelli', n.name, None, n.lineno))
    return usi


_GIA_LETTI = {}                          # (file, testo, …) -> usi: i gemelli rileggono solo i file che cambiano


def tutti_gli_usi(py=None, html=None):
    py = PY if py is None else py
    html = HTML if html is None else html
    programma = frozenset(py)
    finti = frozenset(MODELLI_FINTI)
    usi = []
    for nome, testo in sorted(py.items()):
        chiave = ('py', nome, testo, programma, finti)
        if chiave not in _GIA_LETTI:
            _GIA_LETTI[chiave] = usi_python(nome, testo, programma)
        usi += _GIA_LETTI[chiave]
    for nome, testo in sorted(html.items()):
        chiave = ('html', nome, testo, finti)
        if chiave not in _GIA_LETTI:
            _GIA_LETTI[chiave] = usi_modello(nome, testo)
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


def modulo_di(uso, di, chi):
    """Il modulo della parte «da» (chi='da') o «a» (chi='a') di un uso."""
    x = getattr(uso, chi)
    if chi == 'da' or uso.tipo == 'importa':
        return di['file'].get(x) or di['modello'].get(x)
    if uso.tipo == 'pagina':
        return di['file'].get(PAGINE.get(x))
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
        if u.tipo == 'importa' and u.da.endswith('.py'):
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


def a_vicenda(usi, giro):
    """Le coppie di file del giro che si importano direttamente l'uno con l'altro (per il resoconto)."""
    archi = {(u.da, u.a) for u in usi if u.tipo == 'importa'}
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
        # uno di soli file del nucleo nella M10, il nucleo ripulito
        passi = [di['passo'].get(di['file'].get(f)) for f in chiave[1]]
        passi = [p for p in passi if p]
        return min(passi, key=_passo) if passi else 'M10'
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
    return problemi


def agganci_dichiarati(elenco, di, voci=None, notifiche=None, esportazioni=None):
    """{chiave: (None, modulo)}: i legami che gli agganci permettono, e i problemi degli agganci. Le parti delle
    notifiche e delle esportazioni non fanno legami (chi le registra usa agganci.py, del nucleo): qui si controlla solo
    che dicano lo stesso di moduli.py. Le voci del menu sì: menu.py (nucleo) nomina le pagine dei moduli, e lo può fare
    solo nelle voci con il modulo di quella pagina (il file della pagina è di quel modulo), e così una condizione
    (ci_sono_sale, della Sala) solo nelle voci del suo modulo."""
    voci = voci_del_menu() if voci is None else voci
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
    # (None: tutti i nomi, il modulo, quante voci lo nominano: menu.py non lo può nominare più volte, fuori dalle voci)
    uscita = {}
    condizioni = collections.defaultdict(list)
    for _, _, endpoint, condizione, modulo in voci:
        if isinstance(condizione, str):
            condizioni[condizione].append(modulo)
        if endpoint and modulo and modulo != M.NUCLEO and di['file'].get(PAGINE.get(endpoint)) == modulo:
            chiave = ('menu.py', 'pagina', endpoint)
            uscita[chiave] = (None, modulo, uscita.get(chiave, (0, 0, 0))[2] + 1)
    for condizione, moduli_ in condizioni.items():
        di_chi = di['file'].get(FUNZIONI.get(condizione))
        if set(moduli_) == {di_chi} and di_chi != M.NUCLEO:
            uscita[('menu.py', 'funzione dei modelli', condizione)] = (None, di_chi, len(moduli_))
    return uscita, problemi


def confronta(trovati, giri_trovati, testo_elenco, di, elenco_moduli=None, voci=None, notifiche=None,
              esportazioni=None):
    """I problemi fra i legami trovati e l'elenco (più gli agganci). Torna (problemi, righe dell'elenco)."""
    elenco_moduli = M.MODULI if elenco_moduli is None else elenco_moduli
    righe, problemi = leggi_elenco(testo_elenco)
    agganci, problemi_agganci = agganci_dichiarati(elenco_moduli, di, voci, notifiche, esportazioni)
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
    for chiave, scritte in sorted(righe.items(), key=lambda x: x[1][0].numero):
        for riga in scritte:
            if chiave not in presenti:
                problemi.append('NON C\'È PIÙ (confini.txt:%d): %s (si è sciolto: la riga va tolta)'
                                % (riga.numero, scrivi_riga(riga.passo, chiave, riga.nomi)))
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
GIRI = giri(USI)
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
    conto = collections.Counter((u.tipo, 'py' if u.da.endswith('.py') else 'html') for u in USI)
    attesi = [('importa', 'py'), ('pagina', 'py'), ('pagina', 'html'), ('modello', 'py'), ('modello', 'html'),
              ('funzione dei modelli', 'py'), ('funzione dei modelli', 'html'), ('file statico', 'html')]
    mancano = [a for a in attesi if not conto[a]]
    assert not mancano, 'il lettore non vede nessun uso di: %s' % mancano
    chiavi = {(u.da, u.tipo, u.a) for u in USI}
    for a in (('personale.py', 'importa', 'calendario.py'), ('base.html', 'modello', '_menu.html'),
              ('personale_turni.html', 'file statico', 'turni.js'), ('esportazioni.py', 'modello', 'esportazioni.html')):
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
    """Quanti url_for, render_template e import con il nome calcolato ci sono in ogni file: {(file, chiamata): quanti}."""
    py = PY if py is None else py
    html = HTML if html is None else html
    conto = collections.Counter()
    for nome, testo in py.items():
        for n in ast.walk(ast.parse(testo)):
            if isinstance(n, ast.Call):
                chiamata = n.func.attr if isinstance(n.func, ast.Attribute) else getattr(n.func, 'id', None)
                if chiamata in CHIAMATE_CON_NOME and n.args and not (isinstance(n.args[0], ast.Constant)
                                                                     and isinstance(n.args[0].value, str)):
                    conto[(nome, chiamata)] += 1
    for nome, testo in html.items():
        albero = A.app.jinja_env.parse(testo)
        for n in albero.find_all(nodes.Call):
            if isinstance(n.node, nodes.Name) and n.node.name == 'url_for' and n.args \
                    and not isinstance(n.args[0], nodes.Const):
                conto[(nome, 'url_for')] += 1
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
    return '%d punti, tutti scritti con da dove vengono i nomi' % sum(trovati.values())


# ----------------------------------------------------------------- i gemelli dei confini
def _con(py_in_piu=None, html_in_piu=None, elenco=None, moduli_=None, voci=None, notifiche=None, esportazioni=None):
    """I problemi della prova con sorgenti cambiati (solo in memoria): file Python e modelli in più o cambiati, un
    elenco o un moduli.py diversi, voci del menu o parti registrate diverse."""
    py = dict(PY)
    py.update(py_in_piu or {})
    html = dict(HTML)
    html.update(html_in_piu or {})
    MODELLI_FINTI.update(set(html) - set(HTML))
    try:
        usi = tutti_gli_usi(py, html)
    finally:
        MODELLI_FINTI.clear()
    di = mappa_dei_moduli(moduli_)
    trovati = {**legami(usi, di), **fuori_posto(di)}
    return confronta(trovati, giri(usi), TESTO_ELENCO if elenco is None else elenco, di, moduli_, voci, notifiche,
                     esportazioni)[0]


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
             '\nimport importlib\nimportlib.import_module("personale")\n')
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
    assert limite(('giro', ('comune.py', 'servizi.py')), DI) == 'M10'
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
    _vede(_con(moduli_=con, voci=con_la_voce('turni')), 'AGGANCIO CHE NON C\'È', 'menu.py pagina personale.mese')
    # gemello: la stessa linguetta del nucleo (una pagina dei Turni) non è un aggancio, è un legame nuovo
    _vede(_con(sorgente, voci=con_la_voce('nucleo')), 'NUOVO', 'menu.py\tpagina\tpersonale.mese')
    # menu.py che nomina la pagina o la condizione di un modulo anche fuori dalle sue voci (la riga piccola di un'altra
    # voce che chiama da sé ci_sono_sale) cade, anche se la voce del modulo c'è
    fuori = {'menu.py': PY['menu.py'] + "\ndef _sotto(vale):\n    return vale('ci_sono_sale')\n"}
    _vede(_con(fuori), 'FUORI DALLE VOCI', 'ci_sono_sale')
    fuori = {'menu.py': sorgente['menu.py'] + "\ndef _sotto(vale):\n    return url_for('personale.mese')\n"}
    _vede(_con(fuori, moduli_=con, voci=con_la_voce('turni')), 'FUORI DALLE VOCI', 'personale.mese')
    return 'voce di un modulo che permette il suo legame; modulo sbagliato o mancante; non in menu.py; condizione ' \
           'di un altro; legame che non si vede; voce del nucleo; pagina e condizione nominate fuori dalle voci'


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
    )
    for nome, n, e, atteso in casi:
        problemi = problemi_delle_parti(M.MODULI, DI, n, e)
        assert any(atteso in p for p in problemi), '%s: non visto (%s)' % (nome, problemi)
    assert sala.notifiche in [p['funzione'] for p in AG.NOTIFICHE]
    return '%d casi visti' % len(casi)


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

for esito, nome, dettaglio in esiti:
    print('%-6s %s %s' % (esito, nome, dettaglio))
if '--resoconto' in sys.argv:
    resoconto()
rotte = [e for e in esiti if e[0] != 'OK']
print('%d prove totali, %d superate, %d da sistemare' % (len(esiti), len(esiti) - len(rotte), len(rotte)))
sys.exit(1 if rotte else 0)
