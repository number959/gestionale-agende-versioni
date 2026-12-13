"""CONTROLLO DI RIFERIMENTO PER IL COSTRUTTORE: le regole C1-C13 del cruscotto (sezione 8.6 del progetto).

Non e' il codice del programma. Serve a chi costruisce cruscotto_formato.py (Python) e la pagina (JavaScript): sugli
stessi file devono dare lo stesso codice di regola di questo controllo. Scritto da zero, solo libreria standard.

Regole lette dal progetto: 8.1 (campi), 8.3 (misure, divisioni, popolazioni), 8.4 (identificativi, periodi, ore),
8.6 (C1-C13), con le correzioni B26-B36: in meta solo profile; misura riconosciuta da indirizzo e versione maggiore;
measure-population nelle misure continuous-variable; C9 anche con i minuti (conteggio = mezze giornate - libere) e
«da fare» = 0 nei giorni passati; C10 euro con al massimo due decimali, controllati in centesimi; C12 da 1 a 40
caratteri, lettere anche accentate.

Uso:
  python3 -I controlla.py <cartella definizioni> <pacchetto.json> <struttura> <livello> <file> [creato]
      livello: direzione | reparto ; file: oggi | storico ; creato: ora della busta (per C7). Esce con 1 se ci sono
      errori.
  python3 -I controlla.py --tutti <cartella esempi>
      i vettori di prova (VETTORI), i pacchetti buoni Bundle-<struttura>-<pubblico>-<file>.json (0 errori, 0 note) e i
      negativi di negativi/attesi.json (ogni errore con la regola attesa, e il messaggio atteso). Esce con 1 se qualcosa
      non torna.
"""
import json
import re
import sys
from datetime import date, datetime, timedelta
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

MP = 'http://terminology.hl7.org/CodeSystem/measure-population'
UCUM = 'http://unitsofmeasure.org'
ISO4217 = 'urn:iso:std:iso:4217'
STATI = ['fatto', 'non-presentato', 'disdetto', 'da-segnare', 'da-fare']
METODI = ['contanti', 'pos', 'bonifico', 'assegno', 'altro']
PERIODICHE = ['appuntamenti-stanze', 'occupazione-stanze', 'mezze-giornate', 'interventi', 'incassi-metodo']
TIPI = {'appuntamenti': {'giorno'}, 'incassi': {'giorno'}, 'da-confermare': {'giorno'},
        'mezze-prossime': {'sette-giorni'}, **{m: {'settimana', 'mese'} for m in PERIODICHE}}
FILE = {'oggi': {'appuntamenti', 'da-confermare', 'mezze-prossime'},
        'storico': {'appuntamenti', 'incassi', *PERIODICHE}}
SOLDI = {'incassi', 'incassi-metodo'}
CON_STATI = {'appuntamenti', 'appuntamenti-stanze', 'interventi'}
MASSIMO_CONTEGGIO = 100000
MASSIMO_CENTESIMI = 10000000 * 100
RE_DATA = re.compile(r'^\d{4}-\d{2}-\d{2}$')
RE_ISTANTE = re.compile(r'^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(\.\d+)?([+-]\d{2}:\d{2}|Z)$')
RE_UUID = re.compile(r'^urn:uuid:[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$')
# C3: i soli campi ammessi (8.1, 8.4 e B26/B32). Piu' stretto dei profili: chiude anche Identifier, Coding, Period.
CAMPI = {
    'Bundle': {'resourceType', 'meta', 'identifier', 'type', 'timestamp', 'entry'},
    'meta': {'profile'},
    'entry': {'fullUrl', 'resource'},
    'Organization': {'resourceType', 'identifier', 'active', 'type', 'name'},
    'Location': {'resourceType', 'identifier', 'status', 'name', 'mode', 'physicalType', 'managingOrganization'},
    'MeasureReport': {'resourceType', 'identifier', 'status', 'type', 'measure', 'subject', 'date', 'reporter',
                      'period', 'group'},
    'group': {'code', 'population', 'measureScore', 'stratifier'},
    'population': {'code', 'count'},
    'stratifier': {'id', 'stratum'},
    'stratum': {'component', 'population', 'measureScore'},
    'component': {'code', 'value'},
    'ref': {'reference', 'identifier', 'display'},
    'identifier': {'system', 'value'},
    'codice': {'coding'},
    'coding': {'system', 'code', 'display'},
}
# Vettori di prova di C10 (euro) e C12 (testi): gli stessi per Python e JavaScript (B36).
VETTORI = {
    'euro_buoni': ['460', '460.00', '460.0', '684.5', '684.50', '0', '0.01', '1694.75', '10000000'],
    'euro_cattivi': ['684.501', '-1', '10000000.01', '"460"', 'true', 'null'],
    'testi_buoni': ['Unità operativa', 'Ambulatorio 1', "Sala d'attesa (piano 1)", 'Centro Nord - sede',
                    'POS / carta', 'Città, sede 2', 'A' * 40],
    'testi_cattivi': ['', 'A' * 41, 'trappola@esempio.invalid', 'Tel 0000 000000', 'Visita delle 10.30',
                      'TRPFTZ00A00Z000Z', 'IT00X0000000000', 'Nome‮nascosto', 'Riga\nnuova', 'Euro €',
                      'à con accento staccato', 'Numero ²'],
}


def fine_mese(d):
    return (d.replace(day=28) + timedelta(days=4)).replace(day=1) - timedelta(days=1)


def leggi_definizioni(cartella):
    d = {'misure': {}, 'codici': {}}
    for f in sorted(Path(cartella).glob('*.json')):
        r = json.loads(f.read_text(encoding='utf-8'))
        if r['resourceType'] == 'Measure':
            gruppi = []
            for g in r['group']:
                gruppi.append({'code': g['code']['coding'][0]['code'],
                               'strat': [(s.get('id'), [c['code']['coding'][0]['code'] for c in s['component']])
                                         for s in g.get('stratifier', [])]})
            d['misure'][r['id']] = {'url': r['url'], 'version': r['version'],
                                    'scoring': r['scoring']['coding'][0]['code'], 'gruppi': gruppi}
        elif r['resourceType'] == 'CodeSystem' and r['id'] == 'cruscotto':
            d['cs'] = r['url']
            d['base'] = r['url'].rsplit('/CodeSystem/', 1)[0]

            def giu(concetti, padre):
                for c in concetti:
                    d['codici'][c['code']] = (padre, c['display'])
                    giu(c.get('concept', []), c['code'])
            giu(r['concept'], None)
        elif r['resourceType'] == 'CodeSystem' and r['id'] == 'stanza':
            d['stanze'] = r['url']
    return d


def testo_ok(t):
    """C12: da 1 a 40 caratteri fra lettere (anche accentate: str.isalpha, in JavaScript /\\p{L}/u), cifre 0-9, spazio
    e .,'()/- ; niente che sembri un telefono, un codice fiscale, un IBAN o un orario (un'email non passa: niente @)."""
    if not isinstance(t, str) or not 1 <= len(t) <= 40:
        return 'serve da 1 a 40 caratteri'
    for ch in t:
        if not (ch.isalpha() or '0' <= ch <= '9' or ch in " .,'()/-"):
            return 'carattere non ammesso U+%04X' % ord(ch)
    if re.search(r'\d[\d .-]{6,}\d', t):
        return 'sembra un telefono'
    if re.search(r'[A-Za-z]{6}\d{2}[A-Za-z]\d{2}[A-Za-z]\d{3}[A-Za-z]', t):
        return 'sembra un codice fiscale'
    if re.search(r'IT\d{2}[A-Z]\d{10}', t.replace(' ', '')):
        return 'sembra un IBAN'
    if re.search(r'\b\d{1,2}[.:]\d{2}\b', t):
        return 'sembra un orario'
    return None


def centesimi(v):
    """C10: un euro e' un numero JSON con al massimo due decimali: round(v x 100) differisce da v x 100 per meno di
    0,001 (in JavaScript Math.round). Restituisce i centesimi interi, o None. 460 e 460.00 vanno bene tutti e due."""
    if type(v) not in (int, Decimal):        # type(): True e False non sono numeri
        return None
    c = Decimal(v) * 100
    r = c.to_integral_value(rounding=ROUND_HALF_UP)
    return int(r) if abs(r - c) < Decimal('0.001') else None


class Controllo:
    def __init__(self, defs, struttura, livello, file, creato=None):
        self.d, self.st, self.livello, self.file = defs, struttura, livello, file
        self.creato = datetime.fromisoformat(creato) if creato else None
        self.errori, self.note = [], []

    def e(self, regola, dove, msg):
        self.errori.append((regola, dove, msg))

    def n(self, regola, dove, msg):
        self.note.append((regola, dove, msg))

    def campi(self, nome, ogg, dove):
        if not isinstance(ogg, dict):
            self.e('C3', dove, 'non è un oggetto')
            return False
        extra = set(ogg) - CAMPI[nome]
        if extra:
            self.e('C3', dove, 'campi non ammessi: %s' % ', '.join(sorted(extra)))
        return True

    def identificativo(self, ident, dove):
        """Un Identifier con solo system e value: restituisce (system, value)."""
        if not self.campi('identifier', ident, dove):
            return None, None
        return ident.get('system'), ident.get('value')

    def codifica(self, cc, dove, system=None, display=True):
        """Un CodeableConcept con un solo coding (C8), senza text (C3): restituisce il coding, o None."""
        if not isinstance(cc, dict):
            self.e('C8', dove, 'codice mancante')
            return None
        self.campi('codice', cc, dove)
        if not isinstance(cc.get('coding'), list) or len(cc['coding']) != 1:
            self.e('C8', dove, 'serve un solo coding')
            return None
        c = cc['coding'][0]
        if not self.campi('coding', c, dove + '.coding'):
            return None
        if system and c.get('system') != system:
            self.e('C8', dove, 'sistema %r, atteso %r' % (c.get('system'), system))
        if display and not c.get('display'):
            self.e('C8', dove, 'manca il display')
        if c.get('display') is not None:
            p = testo_ok(c['display'])
            if p:
                self.e('C12', dove, 'display %r: %s' % (c['display'], p))
        return c

    # ------------------------------------------------------------------ numeri (C10)
    def intero(self, v, dove, massimo):
        if type(v) is not int or v < 0:
            self.e('C10', dove, 'non è un intero >= 0: %s' % (v,))
            return None
        if v > massimo:
            self.e('C10', dove, '%d oltre il massimo %d' % (v, massimo))
        return v

    def punteggio(self, ms, tipo, dove, massimo_minuti):
        """Il punteggio come intero: conteggio, minuti o centesimi."""
        if not isinstance(ms, dict):
            self.e('C9', dove, 'manca il punteggio')
            return None
        if tipo == 'cohort':
            if set(ms) != {'value'}:
                self.e('C9', dove, 'cohort: il punteggio ha solo value, senza unità')
                return None
            return self.intero(ms['value'], dove, MASSIMO_CONTEGGIO)
        if tipo == 'min':
            if set(ms) != {'value', 'unit', 'system', 'code'} or (ms['unit'], ms['system'], ms['code']) != ('min', UCUM, 'min'):
                self.e('C8', dove, 'minuti: serve una Quantity con unit min, system UCUM e code min')
            return self.intero(ms.get('value'), dove, massimo_minuti)
        if tipo == 'EUR':
            if set(ms) != {'value', 'unit', 'system', 'code'} or (ms['unit'], ms['system'], ms['code']) != ('EUR', ISO4217, 'EUR'):
                self.e('C8', dove, 'euro: serve una Quantity con unit EUR, system ISO 4217 e code EUR')
            c = centesimi(ms.get('value'))
            if c is None:
                self.e('C10', dove, 'euro non è un numero con al massimo due decimali: %s' % (ms.get('value'),))
                return None
            if c < 0 or c > MASSIMO_CENTESIMI:
                self.e('C10', dove, 'euro fuori da 0 - 10.000.000: %s' % ms.get('value'))
            return c
        raise ValueError(tipo)

    # ------------------------------------------------------------------ pacchetto
    def pacchetto(self, grezzo):
        if len(grezzo) > 2 * 1024 * 1024:
            self.e('C1', 'pacchetto', 'oltre 2 MB')
            return
        try:
            b = json.loads(grezzo.decode('utf-8'), parse_float=Decimal)
        except (UnicodeDecodeError, ValueError) as ex:
            self.e('C1', 'pacchetto', 'non è JSON UTF-8: %s' % ex)
            return
        B = self.d['base']
        if not isinstance(b, dict) or b.get('resourceType') != 'Bundle' or b.get('type') != 'collection':
            self.e('C1', 'Bundle', 'non è un Bundle collection')
            return
        prof = (b.get('meta') or {}).get('profile') if isinstance(b.get('meta'), dict) else None
        m = re.match(r'^%s/StructureDefinition/pacchetto-cruscotto\|(\d+)\.\d+\.\d+$' % re.escape(B),
                     prof[0] if isinstance(prof, list) and len(prof) == 1 and isinstance(prof[0], str) else '')
        if not m or m.group(1) != '1':
            self.e('C1', 'Bundle.meta.profile', 'profilo di un formato non conosciuto: %r' % (prof,))
            return
        ts = b.get('timestamp')
        if not isinstance(ts, str) or not RE_ISTANTE.match(ts):
            self.e('C1', 'Bundle.timestamp', 'manca o senza fuso: %r' % (ts,))
            return
        ident = b.get('identifier')
        s, v = self.identificativo(ident, 'Bundle.identifier') if isinstance(ident, dict) else (None, None)
        if s != 'urn:ietf:rfc:3986' or not RE_UUID.match(v or ''):
            self.e('C1', 'Bundle.identifier', 'serve system urn:ietf:rfc:3986 e un urn:uuid')
        self.campi('Bundle', b, 'Bundle')
        self.campi('meta', b['meta'], 'Bundle.meta')
        self.ts = datetime.fromisoformat(ts.replace('Z', '+00:00'))
        self.oggi = date.fromisoformat(ts[:10])   # il giorno nel fuso scritto (Europe/Rome per chi scrive)
        self.ieri = self.oggi - timedelta(days=1)
        # C2
        voci = b.get('entry') if isinstance(b.get('entry'), list) else []
        tipi = [(v.get('resource') or {}).get('resourceType') if isinstance(v, dict) else None for v in voci]
        estranei = sorted({str(t) for t in tipi} - {'Organization', 'Location', 'MeasureReport'})
        if estranei:
            self.e('C2', 'Bundle.entry', 'risorse non ammesse: %s' % ', '.join(estranei))
            return
        if tipi.count('Organization') != 1 or tipi.count('Location') != 1 or tipi.count('MeasureReport') < 1:
            self.e('C2', 'Bundle.entry', 'servono una Organization, una Location e almeno un MeasureReport')
            return
        urls = [v.get('fullUrl') for v in voci]
        for i, u in enumerate(urls):
            if not isinstance(u, str) or not RE_UUID.match(u):
                self.e('C2', 'entry[%d].fullUrl' % i, 'serve un urn:uuid: %r' % (u,))
        if len(set(map(str, urls))) != len(urls):
            self.e('C13', 'Bundle.entry', 'fullUrl ripetuti')
        for i, v in enumerate(voci):
            self.campi('entry', v, 'entry[%d]' % i)
        self.per_url = {v.get('fullUrl'): v['resource'] for v in voci}
        org = next(v for v in voci if v['resource']['resourceType'] == 'Organization')
        loc = next(v for v in voci if v['resource']['resourceType'] == 'Location')
        self.org_e_luogo(org, loc)
        self.ids, self.letti = [], []           # letti: (misura, tipo, inizio, fine, status, gruppi letti)
        for i, v in enumerate(voci):
            if v['resource']['resourceType'] == 'MeasureReport':
                self.rapporto(v['resource'], 'entry[%d]' % i, org, loc)
        dup = sorted({x for x in self.ids if self.ids.count(x) > 1})
        if dup:
            self.e('C13', 'MeasureReport', 'identificativi ripetuti: %s' % ', '.join(dup))
        self.giorni_e_periodi()
        self.minuti_e_mezze()

    def riferimento(self, ref, dove, voce, sistema):
        if not isinstance(ref, dict):
            self.e('C4', dove, 'manca il riferimento')
            return
        self.campi('ref', ref, dove)
        r = voce['resource']
        if ref.get('reference') != voce['fullUrl']:
            self.e('C4', dove, 'reference %r non punta alla risorsa del pacchetto' % ref.get('reference'))
        s, v = self.identificativo(ref.get('identifier'), dove + '.identifier')
        if (s, v) != (sistema, self.st):
            self.e('C4', dove, 'identifier diverso da quello della struttura')
        if ref.get('display') != r.get('name'):
            self.e('C8', dove, 'display diverso dal nome della risorsa')

    def org_e_luogo(self, org, loc):
        B = self.d['base']
        o, l = org['resource'], loc['resource']
        self.campi('Organization', o, 'Organization')
        self.campi('Location', l, 'Location')
        for nome, r, sistema in (('Organization', o, B + '/sid/struttura'), ('Location', l, B + '/sid/luogo')):
            ids = r.get('identifier')
            sv = self.identificativo(ids[0], nome + '.identifier') if isinstance(ids, list) and len(ids) == 1 else None
            if sv != (sistema, self.st):
                self.e('C4', nome + '.identifier', 'atteso %s = %s (la struttura della busta)' % (sistema, self.st))
        if not isinstance(o.get('type'), list) or len(o['type']) != 1 or \
                (self.codifica(o['type'][0], 'Organization.type') or {}).get('code') != 'prov':
            self.e('C3', 'Organization.type', 'atteso un solo tipo, prov')
        if l.get('mode') != 'instance' or (self.codifica(l.get('physicalType'), 'Location.physicalType') or {}).get('code') != 'si':
            self.e('C3', 'Location', 'attesi mode instance e physicalType si')
        for dove, t in (('Organization.name', o.get('name')), ('Location.name', l.get('name'))):
            p = testo_ok(t)
            if p:
                self.e('C12', dove, '%r: %s' % (t, p))
        self.riferimento(l.get('managingOrganization'), 'Location.managingOrganization', org, B + '/sid/struttura')

    # ------------------------------------------------------------------ rapporto
    def rapporto(self, r, dove, org, loc):
        D, B = self.d, self.d['base']
        self.campi('MeasureReport', r, dove)
        # C5: misura riconosciuta da indirizzo e versione maggiore (B31, B32)
        m = re.match(r'^%s/Measure/([a-z0-9-]+)\|(\d+)\.(\d+)\.(\d+)$' % re.escape(B), str(r.get('measure', '')))
        mis = m.group(1) if m else None
        if not m or mis not in D['misure'] or m.group(2) != D['misure'][mis]['version'].split('.')[0]:
            self.e('C5', dove, 'misura non riconosciuta (%r): va in «Altri numeri», fuori dalle somme' % r.get('measure'))
            return
        dm = D['misure'][mis]
        dove = '%s %s' % (dove, mis)
        if r.get('type') != 'summary':
            self.e('C3', dove, 'type deve essere summary')
        self.riferimento(r.get('subject'), dove + '.subject', loc, B + '/sid/luogo')
        self.riferimento(r.get('reporter'), dove + '.reporter', org, B + '/sid/struttura')
        # C7
        dt = r.get('date')
        if not isinstance(dt, str) or not RE_ISTANTE.match(dt):
            self.e('C7', dove, 'date senza fuso: %r' % (dt,))
        else:
            t = datetime.fromisoformat(dt.replace('Z', '+00:00'))
            if t != self.ts:
                self.e('C7', dove, 'date %s diversa dal timestamp del Bundle' % dt)
            if self.creato and abs((t - self.creato).total_seconds()) > 120:
                self.e('C7', dove, 'date %s a più di 2 minuti dal creato della busta' % dt)
        # C6: periodo, status, identificativo
        p = r.get('period')
        if not isinstance(p, dict) or set(p) != {'start', 'end'} or \
                not all(RE_DATA.match(str(p.get(k, ''))) for k in ('start', 'end')):
            self.e('C6', dove, 'period: solo date, con inizio e fine: %r' % (p,))
            return
        da, a = date.fromisoformat(p['start']), date.fromisoformat(p['end'])
        ids = r.get('identifier')
        sv = self.identificativo(ids[0], dove + '.identifier') if isinstance(ids, list) and len(ids) == 1 else (None, None)
        if sv[0] != B + '/sid/rapporto' or not isinstance(sv[1], str):
            self.e('C6', dove, 'serve un solo identificativo nel sistema %s/sid/rapporto' % B)
            return
        val = sv[1]
        self.ids.append(val)
        parti = val.split('/')
        if len(parti) != 4 or parti[0] != self.st or parti[1] != mis or parti[3] != p['start']:
            self.e('C6', dove, 'identificativo %r non è <struttura>/<misura>/<tipo>/<inizio>' % val)
            return
        tipo = parti[2]
        dove = '%s %s dal %s' % (dove, tipo, da)
        if tipo not in TIPI[mis]:
            self.e('C6', dove, 'tipo %r non ammesso per %s' % (tipo, mis))
            return
        stato = r.get('status')
        atteso, forma = None, None
        O, I = self.oggi, self.ieri
        if tipo == 'giorno':
            if a != da:
                forma = 'un giorno: inizio = fine'
            elif mis == 'appuntamenti':
                atteso = 'pending' if da == O else 'complete'
                if da > O:
                    forma = 'appuntamenti di un giorno futuro'
            elif mis == 'incassi':
                atteso = 'complete'
                if da >= O:
                    forma = 'incassi solo dei giorni passati'
            elif mis == 'da-confermare':
                atteso = 'pending'
                if not O < da <= O + timedelta(days=14):
                    forma = 'da confermare: un giorno fra domani e oggi + 14'
        elif tipo == 'sette-giorni':
            atteso = 'pending'
            if da != O or a != O + timedelta(days=7):
                forma = 'da oggi a oggi + 7 (8 giorni)'
        elif tipo == 'settimana':
            if da.weekday() != 0:
                forma = 'la settimana comincia il lunedì'
            elif da + timedelta(days=6) < O:
                atteso = 'complete'
                if a != da + timedelta(days=6):
                    forma = 'settimana finita: fino alla domenica'
            else:
                atteso = 'pending'
                if a != I or da > I:
                    forma = 'settimana in corso: fino a ieri, e solo se ha giorni finiti'
        elif tipo == 'mese':
            if da.day != 1:
                forma = 'il mese comincia il primo'
            elif fine_mese(da) < O:
                atteso = 'complete'
                if a != fine_mese(da):
                    forma = 'mese finito: fino all\'ultimo giorno'
            else:
                atteso = 'pending'
                if a != I or da > I:
                    forma = 'mese in corso: fino a ieri, e solo se ha giorni finiti'
        if forma:
            self.e('C6', dove, 'periodo %s..%s: %s' % (da, a, forma))
        if atteso and stato != atteso:
            self.e('C6', dove, 'status %r, deve essere %r' % (stato, atteso))
        # C11: misure del file e del pubblico
        if mis not in FILE[self.file] or (mis == 'appuntamenti' and (da == O) != (self.file == 'oggi')):
            self.e('C11', dove, 'misura %s (%s) non va nel file %s' % (mis, tipo, self.file))
        if self.livello == 'reparto' and mis in SOLDI:
            self.e('C11', dove, 'incassi in un pacchetto di livello Reparto')
        # C8, C9, C10 sui gruppi
        letti = self.gruppi(r.get('group'), dm, dove, (a - da).days + 1)
        self.letti.append((mis, tipo, da, a, stato, letti, dove))

    def popolazioni(self, pops, cv, dove):
        """cohort: solo initial-population; continuous-variable: initial-population e measure-population, con lo stesso
        conteggio (B29). Restituisce il conteggio, o None."""
        attese = ['initial-population', 'measure-population'] if cv else ['initial-population']
        if not isinstance(pops, list):
            self.e('C8', dove, 'manca population')
            return None
        conti = {}
        for i, p in enumerate(pops):
            if not self.campi('population', p, '%s.population[%d]' % (dove, i)):
                return None
            c = self.codifica(p.get('code'), '%s.population[%d].code' % (dove, i), MP, display=False)
            conti[c.get('code') if c else None] = self.intero(p.get('count'), '%s.population[%d].count' % (dove, i),
                                                               MASSIMO_CONTEGGIO)
        if sorted(conti) != attese or len(pops) != len(attese):
            self.e('C8', dove, 'popolazioni %s, la misura vuole %s' % (sorted(map(str, conti)), ' e '.join(attese)))
            return None
        if cv and None not in conti.values() and conti['measure-population'] != conti['initial-population']:
            self.e('C9', dove, 'measure-population %d diversa da initial-population %d'
                   % (conti['measure-population'], conti['initial-population']))
        return conti['initial-population']

    def gruppi(self, gruppi, dm, dove, giorni):
        D = self.d
        cv = dm['scoring'] == 'continuous-variable'
        unita = ('EUR' if any(g['code'] == 'incassi' for g in dm['gruppi']) else 'min') if cv else None
        attesi = {g['code']: g for g in dm['gruppi']}
        gruppi = gruppi if isinstance(gruppi, list) else []
        visti = [(((g.get('code') or {}).get('coding') or [{}])[0] if isinstance(g, dict) else {}).get('code')
                 for g in gruppi]
        if sorted(map(str, visti)) != sorted(attesi):
            self.e('C8', dove, 'gruppi %s, la misura ha %s' % (visti, sorted(attesi)))
        letti = {}
        for gi, g in enumerate(gruppi):
            dg = '%s.group[%d]' % (dove, gi)
            if not self.campi('group', g, dg):
                continue
            c = self.codifica(g.get('code'), dg + '.code', D['cs'])
            if not c or c.get('code') not in attesi or c['code'] in letti:
                continue
            gd = attesi[c['code']]
            n = self.popolazioni(g.get('population'), cv, dg)
            if n is None:
                continue
            strati, n_stanze = [], 1
            stratificatori = g.get('stratifier', [])
            if gd['strat']:
                if not isinstance(stratificatori, list) or len(stratificatori) != 1:
                    self.e('C8', dg, 'serve una sola divisione, trovate %d' % len(stratificatori or []))
                elif self.campi('stratifier', stratificatori[0], dg + '.stratifier[0]'):
                    sid, comps = gd['strat'][0]
                    s = stratificatori[0]
                    if s.get('id') != sid:
                        self.e('C8', dg, 'divisione %r, la misura ha %r' % (s.get('id'), sid))
                    strati = self.strati(s.get('stratum'), comps, dg, cv, unita, giorni)
                    n_stanze = max(1, len({k.get('stanza') for k, _, _ in strati}))
            elif stratificatori:
                self.e('C8', dg, 'questa misura non ha divisioni')
            v = self.punteggio(g.get('measureScore'), unita or 'cohort', dg + '.measureScore', giorni * 1440 * n_stanze)
            if not cv and v is not None and v != n:
                self.e('C9', dg, 'cohort: punteggio %s diverso dal conteggio %s' % (v, n))
            if strati and all(x is not None for _, x, _ in strati):
                sn = sum(x for _, x, _ in strati)
                if sn != n:
                    self.e('C9', dg, 'gli strati sommano %d, il totale è %d' % (sn, n))
            if strati and cv and v is not None and all(y is not None for _, _, y in strati):
                sv = sum(y for _, _, y in strati)
                if sv != v:
                    self.e('C9', dg, 'i punteggi degli strati sommano %d, il totale è %d (%s)' % (
                        sv, v, 'centesimi' if unita == 'EUR' else 'minuti'))
            letti[c['code']] = (n, v, strati)
        # minuti occupati <= minuti di turno; libere <= mezze (totali e stanza per stanza)
        for alto, basso, i in (('minuti-turno', 'minuti-occupati', 1), ('mezze-giornate', 'mezze-libere', 0)):
            if alto in letti and basso in letti:
                ta, tb = letti[alto][i], letti[basso][i]
                if None not in (ta, tb) and tb > ta:
                    self.e('C9', dove, '%s (%s) oltre %s (%s)' % (basso, tb, alto, ta))
                sa = {k.get('stanza'): (y if i else x) for k, x, y in letti[alto][2]}
                for k, x, y in letti[basso][2]:
                    if k.get('stanza') in sa and None not in ((y if i else x), sa[k.get('stanza')]) and \
                            (y if i else x) > sa[k.get('stanza')]:
                        self.e('C9', dove, '%s oltre %s nella stanza %s' % (basso, alto, k.get('stanza')))
        return letti

    def strati(self, strati, comps, dg, cv, unita, giorni):
        D = self.d
        letti, chiavi = [], []
        for si, s in enumerate(strati if isinstance(strati, list) else []):
            ds = '%s.stratum[%d]' % (dg, si)
            if not self.campi('stratum', s, ds):
                continue
            chiave = {}
            for ci, c in enumerate(s.get('component') or []):
                dc = '%s.component[%d]' % (ds, ci)
                if not self.campi('component', c, dc):
                    continue
                cc = self.codifica(c.get('code'), dc + '.code', D['cs'], display=False)
                if not cc:
                    continue
                dim = cc.get('code')
                if dim == 'stanza':
                    vv = self.codifica(c.get('value'), dc + '.value', D['stanze'])
                    if vv and not re.match(r'^%s\.[a-z0-9-]+$' % re.escape(self.st), str(vv.get('code', ''))):
                        self.e('C8', dc, 'stanza %r non comincia con il codice della struttura' % vv.get('code'))
                elif dim in ('stato', 'metodo'):
                    vv = self.codifica(c.get('value'), dc + '.value', D['cs'])
                    if vv and D['codici'].get(vv.get('code'), (None,))[0] != dim:
                        self.e('C8', dc, '%r non è un valore di %s nel CodeSystem' % (vv.get('code'), dim))
                else:
                    self.e('C8', dc, 'componente %r sconosciuta' % dim)
                    continue
                chiave[dim] = vv.get('code') if vv else None
            if sorted(chiave) != sorted(comps):
                self.e('C8', ds, 'componenti %s, la misura ha %s' % (sorted(chiave), sorted(comps)))
            chiavi.append(tuple(sorted(chiave.items())))
            x = self.popolazioni(s.get('population'), cv, ds)      # None: illeggibile, le somme lo saltano
            y = None
            if cv:
                y = self.punteggio(s.get('measureScore'), unita, ds + '.measureScore', giorni * 1440)
            elif 'measureScore' in s:
                self.e('C9', ds, 'strato cohort con punteggio: ha solo il conteggio')
            letti.append((chiave, x, y))
        if len(set(chiavi)) != len(chiavi):
            self.e('C8', dg, 'strati ripetuti')
        # ogni strato c'e' sempre, anche a zero: tutte le combinazioni dei valori
        valori = {'stato': STATI, 'metodo': METODI}
        stanze = sorted({k.get('stanza') for k, _, _ in letti if 'stanza' in k}, key=str)
        attese = [()]
        for dim in sorted(comps):
            attese = [t + ((dim, v),) for t in attese for v in (stanze if dim == 'stanza' else valori[dim])]
        mancano = set(attese) - set(chiavi)
        if mancano:
            self.e('C8', dg, 'strati mancanti (ci sono sempre, anche a zero): %s' % sorted(mancano, key=str)[:5])
        return letti

    # ------------------------------------------------------------------ fra rapporti (C9)
    def giorni_e_periodi(self):
        """I giorni di un periodo sommano al periodo, stato per stato e per gli incassi; nei giorni passati «da fare» = 0."""
        def leggibile(l, gruppo, punteggio=False):
            return gruppo in l and all(x is not None for _, x, _ in l[gruppo][2]) and \
                (not punteggio or l[gruppo][1] is not None)
        # un giorno con un gruppo illeggibile (gia' scartato per un'altra regola) non entra nelle somme
        giorni_app = {da: l for m, t, da, a, s, l, d in self.letti
                      if m == 'appuntamenti' and t == 'giorno' and leggibile(l, 'appuntamenti')}
        giorni_inc = {da: l for m, t, da, a, s, l, d in self.letti if m == 'incassi' and leggibile(l, 'incassi', True)}
        for m, t, da, a, s, l, dove in self.letti:
            if m in CON_STATI and a < self.oggi:
                for codice, (n, v, strati) in l.items():
                    fare = sum(x or 0 for k, x, _ in strati if k.get('stato') == 'da-fare')
                    if fare:
                        self.e('C9', dove, '%d «da fare» in giorni già passati: deve essere 0' % fare)
            if t not in ('settimana', 'mese'):
                continue
            g = [da + timedelta(days=i) for i in range((a - da).days + 1)]
            if m == 'appuntamenti-stanze' and 'appuntamenti' in l:
                if not all(x in giorni_app for x in g) or not leggibile(l, 'appuntamenti'):
                    self.n('C9', dove, 'mancano giorni di appuntamenti: somma non controllabile')
                    continue
                for st in STATI:
                    per = sum(x for k, x, _ in l['appuntamenti'][2] if k.get('stato') == st)
                    gg = sum(x for gi in g for k, x, _ in giorni_app[gi]['appuntamenti'][2] if k.get('stato') == st)
                    if per != gg:
                        self.e('C9', dove, '%s: i giorni fanno %d, il periodo %d' % (st, gg, per))
            if m == 'incassi-metodo' and 'incassi' in l:
                if not all(x in giorni_inc for x in g) or l['incassi'][1] is None:
                    self.n('C9', dove, 'mancano giorni di incassi: somma non controllabile')
                    continue
                n_g = sum(giorni_inc[gi]['incassi'][0] for gi in g)
                v_g = sum(giorni_inc[gi]['incassi'][1] for gi in g)
                if (n_g, v_g) != l['incassi'][:2]:
                    self.e('C9', dove, 'incassi: i giorni fanno %d pagamenti e %d centesimi, il periodo %d e %d'
                           % (n_g, v_g, *l['incassi'][:2]))

    def minuti_e_mezze(self):
        """B34: per stanza e periodo, conteggio di minuti-turno = conteggio di minuti-occupati = mezze - libere."""
        per = {(m, t, da): l for m, t, da, a, s, l, d in self.letti}
        for m, t, da, a, s, l, dove in self.letti:
            if m != 'occupazione-stanze' or 'minuti-turno' not in l or 'minuti-occupati' not in l:
                continue
            tu, oc = l['minuti-turno'], l['minuti-occupati']
            mz = per.get(('mezze-giornate', t, da))
            if mz and all(g in mz and all(x is not None for _, x, _ in mz[g][2]) for g in ('mezze-giornate', 'mezze-libere')):
                con_medico = mz['mezze-giornate'][0] - mz['mezze-libere'][0]
                tot = {k.get('stanza'): x for k, x, _ in mz['mezze-giornate'][2]}
                lib = {k.get('stanza'): x for k, x, _ in mz['mezze-libere'][2]}
            else:
                self.n('C9', dove, 'manca mezze-giornate dello stesso periodo: mezze - libere non controllabile')
                con_medico, tot, lib = None, None, None
            for nome, (n, v, strati) in (('minuti-turno', tu), ('minuti-occupati', oc)):
                if nome == 'minuti-occupati' and n != tu[0]:
                    self.e('C9', dove, 'conteggio di minuti-occupati %d diverso da quello di minuti-turno %d' % (n, tu[0]))
                if con_medico is not None and n != con_medico:
                    self.e('C9', dove, 'conteggio di %s %d, mezze giornate con un medico (mezze - libere) %d'
                           % (nome, n, con_medico))
                for k, x, _ in strati:
                    st = k.get('stanza')
                    if tot is not None and x is not None and x != tot.get(st, 0) - lib.get(st, 0):
                        self.e('C9', dove, 'stanza %s: conteggio di %s %d, mezze - libere %d'
                               % (st, nome, x, tot.get(st, 0) - lib.get(st, 0)))


# ------------------------------------------------------------------ uso
def controlla_file(defs, percorso, struttura, livello, file, creato=None):
    c = Controllo(defs, struttura, livello, file, creato)
    c.pacchetto(Path(percorso).read_bytes())
    return c


def stampa(c, nome):
    for r, d, m in c.errori:
        print('  ERRORE %s · %s · %s' % (r, d, m))
    for r, d, m in c.note:
        print('  nota   %s · %s · %s' % (r, d, m))
    print('%s: %d errori, %d note' % (nome, len(c.errori), len(c.note)))


def prova_vettori():
    """B36: i vettori di prova di C10 e C12; restituisce quanti non tornano."""
    sbagli = 0
    for chiave, buono in (('euro_buoni', True), ('euro_cattivi', False)):
        for t in VETTORI[chiave]:
            c = centesimi(json.loads(t, parse_float=Decimal))
            ok = c is not None and 0 <= c <= MASSIMO_CENTESIMI
            sbagli += ok != buono
            print('  euro  %-14s %s %s' % (t, 'buono  ' if ok else 'scartato', '' if ok == buono else '  <-- NON TORNA'))
    for chiave, buono in (('testi_buoni', True), ('testi_cattivi', False)):
        for t in VETTORI[chiave]:
            p = testo_ok(t)
            sbagli += (p is None) != buono
            print('  testo %-30s %s %s' % (repr(t)[:30], 'buono' if p is None else 'scartato: ' + p,
                                            '' if (p is None) == buono else '  <-- NON TORNA'))
    return sbagli


def tutti(cartella):
    E = Path(cartella)
    defs = leggi_definizioni(E / 'definizioni')
    sbagli = 0
    print('== vettori di prova (C10 euro, C12 testi)')
    sbagli += prova_vettori()
    print('\n== pacchetti buoni: attesi 0 errori e 0 note')
    for f in sorted(E.glob('Bundle-*.json')):
        struttura, pubblico, file = f.stem[len('Bundle-'):].rsplit('-', 2)
        ts = json.loads(f.read_text(encoding='utf-8'))['timestamp']
        creato = (datetime.fromisoformat(ts) + timedelta(seconds=40)).isoformat()   # la busta, 40 secondi dopo
        c = controlla_file(defs, f, struttura, 'reparto' if pubblico == 'reparto' else 'direzione', file, creato)
        stampa(c, f.name)
        sbagli += bool(c.errori or c.note)
    print('\n== negativi: ogni errore con la regola attesa, e il messaggio atteso')
    attesi = json.loads((E / 'negativi' / 'attesi.json').read_text(encoding='utf-8'))
    regole = {}
    for nome, a in attesi.items():
        c = controlla_file(defs, E / 'negativi' / nome, a['struttura'], a['livello'], a['file'], a['creato'])
        trovate = sorted({r for r, _, _ in c.errori})
        ok = trovate == [a['regola']] and any(a['messaggio'] in m for _, _, m in c.errori)
        sbagli += not ok
        regole.setdefault(a['regola'], []).append(nome)
        primo = next((m for r, _, m in c.errori if a['messaggio'] in m), c.errori[0][2] if c.errori else '-')
        print('%-4s %-48s atteso %-4s trovato %-10s %d errori · %s' % (
            'ok' if ok else 'NO', nome, a['regola'], ','.join(trovate) or '-', len(c.errori), primo))
    print('\nnegativi per regola:', ', '.join('%s %d' % (r, len(v)) for r, v in
                                             sorted(regole.items(), key=lambda x: int(x[0][1:]))))
    mancano = [r for r in ('C%d' % i for i in range(1, 14)) if r not in regole]
    if mancano:
        print('regole senza negativo:', mancano)
        sbagli += 1
    print('\nRISULTATO: %s' % ('tutto torna' if not sbagli else '%d cose non tornano' % sbagli))
    return 1 if sbagli else 0


def main():
    if len(sys.argv) == 3 and sys.argv[1] == '--tutti':
        return tutti(sys.argv[2])
    if len(sys.argv) not in (6, 7):
        print(__doc__)
        return 2
    c = controlla_file(leggi_definizioni(sys.argv[1]), *sys.argv[2:])
    stampa(c, Path(sys.argv[2]).name)
    return 1 if c.errori else 0


if __name__ == '__main__':
    sys.exit(main())
