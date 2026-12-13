# Scrive gli esempi FHIR R4 (4.0.1) del progetto del cruscotto: le definizioni 1.0.0 (2 CodeSystem, 9 Measure,
# 4 StructureDefinition) e i tre pacchetti buoni. Dati inventati (Centro Nord, Centro Sud), seme fisso; i conti
# sono controllati qui con assert (giorni = settimana e mese, minuti occupati <= minuti di turno, ...).
# I negativi li scrive crea_negativi.py, partendo dai pacchetti buoni scritti qui.
# Uso: python3 -I crea_esempi.py <cartella esempi>
import json
import random
import re
import sys
import uuid
from datetime import date, timedelta
from pathlib import Path

BASE = 'https://cruscotto.prova.invalid/fhir'   # provvisoria: una costante sola, decisa con la domanda 1
VERSIONE = '1.0.0'
CS = BASE + '/CodeSystem/cruscotto'
STANZE = BASE + '/CodeSystem/stanza'
POP = 'http://terminology.hl7.org/CodeSystem/measure-population'
UCUM = 'http://unitsofmeasure.org'
ISO4217 = 'urn:iso:std:iso:4217'
DATA_DEF = '2026-12-13'

STATI = [('fatto', 'Fatto'), ('non-presentato', 'Non presentato'), ('disdetto', 'Disdetto'),
         ('da-segnare', 'Da segnare'), ('da-fare', 'Da fare')]
METODI = [('contanti', 'Contanti'), ('pos', 'POS / carta'), ('bonifico', 'Bonifico'), ('assegno', 'Assegno'),
          ('altro', 'Altro')]


def cc(system, code, display=None):
    c = {'system': system, 'code': code}
    if display:
        c['display'] = display
    return {'coding': [c]}


def u5(testo):
    return 'urn:uuid:' + str(uuid.uuid5(uuid.NAMESPACE_URL, testo))


# ------------------------------------------------------------------ definizioni
def codesystem_cruscotto():
    def c(code, display, definition, figli=None):
        x = {'code': code, 'display': display, 'definition': definition}
        if figli:
            x['concept'] = figli
        return x
    concetti = [
        c('appuntamenti', 'Appuntamenti', 'Appuntamenti degli ambulatori (sale operatorie escluse), contati per data '
          'dell\'appuntamento.'),
        c('minuti-turno', 'Minuti di turno', 'Minuti in cui una stanza ha almeno un medico di turno; i turni della '
          'stessa stanza si uniscono, mai contati due volte.'),
        c('minuti-occupati', 'Minuti occupati', 'La parte dei minuti di turno coperta da appuntamenti che tengono il '
          'posto (fatti, non presentati, da segnare, da fare; mai i disdetti).'),
        c('mezze-giornate', 'Mezze giornate', 'Mezze giornate di apertura di una stanza: la mattina finisce alle 14, '
          'il pomeriggio comincia alle 14.'),
        c('mezze-libere', 'Mezze giornate libere', 'Mezze giornate di apertura senza nessun medico in turno.'),
        c('interventi', 'Interventi', 'Interventi delle sale operatorie, contati per data dell\'intervento.'),
        c('da-confermare', 'Da confermare', 'Appuntamenti non ancora confermati del prossimo giorno con appuntamenti, '
          'in tutte le stanze della struttura, sale operatorie comprese.'),
        c('incassi', 'Incassi', 'Pagamenti registrati in cassa, per data del pagamento: quanti e la loro somma in euro. '
          'Solo i soldi entrati: storni e rimborsi non si sottraggono.'),
        c('stanza', 'Stanza', 'Divisione per stanza (ambulatorio). Il valore e\' un codice del sistema delle stanze: '
          'codice della struttura, un punto, la chiave stabile della stanza; il nome della stanza va in display.'),
        c('stato', 'Stato dell\'appuntamento', 'Divisione per stato; i valori sono i cinque codici qui sotto e '
          'sommano sempre al totale.', [
            c('fatto', 'Fatto', 'Arrivo del paziente segnato, anche se la visita non e\' finita.'),
            c('non-presentato', 'Non presentato', 'Segnato come non presentato.'),
            c('disdetto', 'Disdetto', 'Disdetto.'),
            c('da-segnare', 'Da segnare', 'Orario di fine passato, senza arrivo, non presentato o disdetta segnati.'),
            c('da-fare', 'Da fare', 'Orario di fine non ancora passato, senza arrivo, non presentato o disdetta.')]),
        c('metodo', 'Metodo di pagamento', 'Divisione per metodo di pagamento; i valori sono i codici qui sotto.', [
            c('contanti', 'Contanti', 'Pagamento in contanti.'),
            c('pos', 'POS / carta', 'Pagamento con carta o bancomat.'),
            c('bonifico', 'Bonifico', 'Pagamento con bonifico.'),
            c('assegno', 'Assegno', 'Pagamento con assegno.'),
            c('altro', 'Altro', 'Ogni altro metodo, o metodo non indicato.')]),
    ]
    conta = sum(1 + len(x.get('concept', [])) for x in concetti)
    return {
        'resourceType': 'CodeSystem', 'id': 'cruscotto', 'language': 'it', 'url': CS, 'version': VERSIONE,
        'name': 'CodiciCruscotto',
        'title': 'Codici del cruscotto', 'status': 'draft', 'experimental': True, 'date': DATA_DEF,
        'publisher': 'Gestionale Agende',
        'description': 'I codici dei pacchetti del cruscotto: che cosa si conta (misure e gruppi), per che cosa si '
                       'divide (stanza, stato, metodo) e i valori degli stati e dei metodi. Solo numeri: nessun codice '
                       'descrive un paziente. Un codice non cambia mai significato: se cambia il modo di contare, '
                       'nasce un codice nuovo.',
        'caseSensitive': True, 'hierarchyMeaning': 'grouped-by', 'content': 'complete', 'count': conta,
        'concept': concetti}


def codesystem_stanza():
    return {
        'resourceType': 'CodeSystem', 'id': 'stanza', 'language': 'it', 'url': STANZE, 'version': VERSIONE,
        'name': 'StanzeCruscotto', 'title': 'Stanze delle strutture del cruscotto', 'status': 'draft',
        'experimental': True, 'date': DATA_DEF, 'publisher': 'Gestionale Agende',
        'description': 'Ogni struttura scrive da se\' i codici delle sue stanze: il codice della struttura, un punto e '
                       'una chiave stabile della stanza fatta di lettere minuscole, cifre e trattini (nel Gestionale '
                       'Agende il numero della stanza nel programma, per esempio centro-nord.3). Il codice non cambia '
                       'se la stanza cambia nome; il nome sul cruscotto va in display: da 1 a 40 caratteri fra '
                       'lettere (anche accentate), cifre, spazio e .,\'()/- (regola C12).',
        'caseSensitive': True, 'content': 'not-present'}


def criteri(testo):
    return {'language': 'text/plain', 'expression': testo}


def pop_def(codice, display, descrizione, testo):
    return {'code': cc(POP, codice, display), 'description': descrizione, 'criteria': criteri(testo)}


def popolazione_def(descrizione, testo):
    """cohort: solo la popolazione iniziale."""
    return [pop_def('initial-population', 'Initial Population', descrizione, testo)]


def popolazioni_cv(descrizione, testo, osservazione, testo_osservazione):
    """continuous-variable (R4): popolazione iniziale, popolazione della misura (la stessa) e osservazione di ogni
    membro; il punteggio e' la somma delle osservazioni (Measure.rateAggregation)."""
    return [pop_def('initial-population', 'Initial Population', descrizione, testo),
            pop_def('measure-population', 'Measure Population', 'Uguale alla popolazione iniziale.', testo),
            pop_def('measure-observation', 'Measure Observation', osservazione, testo_osservazione)]


COMP_STANZA = {'code': cc(CS, 'stanza', 'Stanza'), 'description': 'La stanza.',
               'criteria': criteri('Il codice della stanza nel sistema ' + STANZE + ', con il nome sul cruscotto in '
                                   'display (da 1 a 40 caratteri).')}
COMP_STATO = {'code': cc(CS, 'stato', 'Stato dell\'appuntamento'),
              'description': 'Lo stato all\'istante di MeasureReport.date.',
              'criteria': criteri('fatto: arrivo segnato (FHIR arrived, checked-in, fulfilled); non-presentato: '
                                  'noshow; disdetto: cancelled; da-segnare: booked o pending con orario di fine '
                                  'passato; da-fare: booked o pending con orario di fine non ancora passato.')}
COMP_METODO = {'code': cc(CS, 'metodo', 'Metodo di pagamento'), 'description': 'Il metodo del pagamento.',
               'criteria': criteri('Il metodo registrato in cassa: contanti, pos, bonifico, assegno; ogni altro '
                                   'metodo, o nessuno, e\' altro.')}
CRIT_APPUNTAMENTI = ('Appuntamenti con inizio in un giorno del periodo, in una stanza della struttura che non e\' una '
                     'sala operatoria, in qualsiasi stato. In FHIR R4: Appointment con status booked, pending, '
                     'arrived, checked-in, fulfilled, noshow o cancelled; mai proposed, waitlist o entered-in-error.')
MEZZE_CON_MEDICO = ('Mezze giornate (mattina fino alle 14, pomeriggio dopo) dei giorni aperti del periodo in cui la '
                    'stanza ha almeno un turno di un medico.')
PAGAMENTI = ('Pagamenti registrati in cassa con data di pagamento nel periodo: solo i soldi entrati, storni e rimborsi '
             'non si sottraggono.')
IMPORTO = 'Importo del pagamento in centesimi interi, diviso 100.'


def misura(ident, nome, titolo, descrizione, scoring, gruppi):
    nomi_scoring = {'cohort': 'Cohort', 'continuous-variable': 'Continuous Variable'}
    m = {
        'resourceType': 'Measure', 'id': ident, 'language': 'it', 'url': BASE + '/Measure/' + ident,
        'version': VERSIONE, 'name': nome, 'title': titolo, 'status': 'draft', 'experimental': True,
        'subjectCodeableConcept': cc('http://hl7.org/fhir/resource-types', 'Location'),
        'date': DATA_DEF, 'publisher': 'Gestionale Agende', 'description': descrizione,
        'scoring': cc('http://terminology.hl7.org/CodeSystem/measure-scoring', scoring, nomi_scoring[scoring])}
    if scoring == 'continuous-variable':
        m['rateAggregation'] = 'somma delle osservazioni'
    m['group'] = gruppi
    return m


def gruppo_def(codice, display, descrizione, pop, divisione=None):
    g = {'code': cc(CS, codice, display), 'description': descrizione, 'population': pop}
    if divisione:
        ident, componenti = divisione
        g['stratifier'] = [{'id': ident, 'component': componenti}]
    return g


def misure():
    solo_numeri = ' Solo numeri: nessun dato dei pazienti.'
    m = []
    m.append(misura(
        'appuntamenti', 'Appuntamenti', 'Appuntamenti per stato',
        'Conta gli appuntamenti degli ambulatori della struttura (sale operatorie escluse) con inizio nei giorni di '
        'MeasureReport.period e li divide in cinque stati che sommano sempre al totale: fatto (arrivo segnato, anche '
        'con la visita in corso), non presentato, disdetto, da segnare (orario di fine passato senza esito segnato), '
        'da fare (orario di fine non ancora passato). Gli stati valgono all\'istante di MeasureReport.date. Un '
        'rapporto per giorno: oggi (pending) e ogni giorno passato (complete), anche a zero quando la struttura e\' '
        'chiusa. Ogni stato c\'e\' sempre, anche a zero; nei giorni passati «da fare» e\' zero.'
        + solo_numeri, 'cohort',
        [gruppo_def('appuntamenti', 'Appuntamenti', 'Gli appuntamenti del giorno, divisi per stato.',
                    popolazione_def('Gli appuntamenti del giorno negli ambulatori.', CRIT_APPUNTAMENTI),
                    ('per-stato', [COMP_STATO]))]))
    m.append(misura(
        'appuntamenti-stanze', 'AppuntamentiStanze', 'Appuntamenti per stanza e stato',
        'Gli stessi appuntamenti della misura appuntamenti, per una settimana (dal lunedi\') o un mese (dal primo), '
        'divisi per stanza e stato. Ci sono tutte le stanze del periodo (anche una stanza spenta dopo, se nel periodo '
        'aveva appuntamenti), ognuna con tutti e cinque gli stati, anche a zero. La somma delle stanze da\' il totale '
        'della struttura per stato. Il periodo arriva al piu\' tardi a ieri, quindi «da fare» e\' zero.' + solo_numeri,
        'cohort',
        [gruppo_def('appuntamenti', 'Appuntamenti', 'Gli appuntamenti del periodo, per stanza e stato.',
                    popolazione_def('Gli appuntamenti del periodo negli ambulatori.', CRIT_APPUNTAMENTI),
                    ('per-stanza-e-stato', [COMP_STANZA, COMP_STATO]))]))
    m.append(misura(
        'occupazione-stanze', 'OccupazioneStanze', 'Minuti di turno e minuti occupati delle stanze',
        'Per una settimana o un mese: i minuti di turno delle stanze e la parte coperta dagli appuntamenti, in minuti '
        '(UCUM min), in tutto e stanza per stanza. L\'occupazione (minuti occupati diviso minuti di turno) la calcola '
        'chi legge, dalle somme, mai come media di percentuali. In tutti e due i gruppi la popolazione e\' quella delle '
        'mezze giornate con almeno un medico in turno (mezze giornate meno libere della misura mezze-giornate), '
        'l\'osservazione sono i minuti di ogni mezza giornata e il punteggio la loro somma. Sale operatorie escluse.'
        + solo_numeri, 'continuous-variable',
        [gruppo_def('minuti-turno', 'Minuti di turno',
                    'Punteggio: i minuti di turno, con i turni della stessa stanza uniti. Conteggio: le mezze giornate '
                    'con almeno un medico in turno.',
                    popolazioni_cv('Le mezze giornate di apertura con almeno un medico in turno.', MEZZE_CON_MEDICO,
                                   'I minuti di turno della stanza in quella mezza giornata.',
                                   'Minuti coperti dai turni dei medici, con i turni della stessa stanza uniti (mai '
                                   'contati due volte).'),
                    ('turno-per-stanza', [COMP_STANZA])),
         gruppo_def('minuti-occupati', 'Minuti occupati',
                    'Punteggio: i minuti di turno coperti da appuntamenti che tengono il posto. Conteggio: le mezze '
                    'giornate con almeno un medico in turno, come nel gruppo minuti-turno.',
                    popolazioni_cv('Le mezze giornate di apertura con almeno un medico in turno.', MEZZE_CON_MEDICO,
                                   'I minuti di turno di quella mezza giornata coperti da appuntamenti che tengono il '
                                   'posto.',
                                   'Parte dei minuti di turno coperta da appuntamenti negli stati fatto, non '
                                   'presentato, da segnare o da fare (mai i disdetti); due appuntamenti che si '
                                   'sovrappongono non contano doppio.'),
                    ('occupati-per-stanza', [COMP_STANZA]))]))
    m.append(misura(
        'mezze-giornate', 'MezzeGiornate', 'Mezze giornate delle stanze, e quante senza medico',
        'Per una settimana o un mese: le mezze giornate di apertura di ogni stanza nei giorni aperti (mattina fino alle '
        '14, pomeriggio dopo) e quante di queste senza nessun medico in turno («libere»). Un giorno di chiusura non conta; '
        'in un giorno fuori dall\'apertura normale (per esempio una domenica con un turno) contano solo le mezze giornate '
        'con un turno. '
        'Sale operatorie escluse. Non riguardano pazienti.', 'cohort',
        [gruppo_def('mezze-giornate', 'Mezze giornate', 'Le mezze giornate di apertura, per stanza.',
                    popolazione_def('Le mezze giornate di apertura delle stanze.',
                                    'Per ogni giorno aperto del periodo e ogni stanza: la mattina e il pomeriggio.'),
                    ('mezze-per-stanza', [COMP_STANZA])),
         gruppo_def('mezze-libere', 'Mezze giornate libere', 'Le mezze giornate senza nessun medico, per stanza.',
                    popolazione_def('Le mezze giornate di apertura senza nessun medico in turno.',
                                    'Le mezze giornate del gruppo mezze-giornate in cui la stanza non ha nessun '
                                    'turno.'),
                    ('libere-per-stanza', [COMP_STANZA]))]))
    m.append(misura(
        'mezze-prossime', 'MezzeProssime', 'Mezze giornate dei prossimi 8 giorni, e quante senza medico',
        'Per 8 giorni, oggi e i 7 dopo (MeasureReport.period: da oggi a oggi + 7, fine compresa): le mezze giornate di '
        'apertura delle stanze non ancora passate e quante di queste senza nessun medico in turno («libere»), come '
        'nella pagina Riepilogo live. Solo '
        'il totale della struttura: mai per stanza, mai per giorno. Sale operatorie escluse. Non riguardano pazienti. '
        'Status sempre pending.', 'cohort',
        [gruppo_def('mezze-giornate', 'Mezze giornate', 'Le mezze giornate di apertura non ancora passate.',
                    popolazione_def('Le mezze giornate di apertura del periodo non ancora passate.',
                                    'Per ogni giorno del periodo e ogni stanza: la mattina e il pomeriggio non chiusi; '
                                    'di oggi solo quelli non ancora finiti.')),
         gruppo_def('mezze-libere', 'Mezze giornate libere', 'Di queste, quelle senza nessun medico in turno.',
                    popolazione_def('Le mezze giornate del gruppo mezze-giornate senza nessun medico in turno.',
                                    'Le mezze giornate del gruppo mezze-giornate in cui la stanza non ha nessun '
                                    'turno.'))]))
    m.append(misura(
        'interventi', 'Interventi', 'Interventi di sala operatoria per stato',
        'Per una settimana o un mese: gli interventi delle sale operatorie della struttura con inizio nel periodo, nei '
        'cinque stati della misura appuntamenti. Solo il totale della struttura: mai per sala, mai per giorno.'
        + solo_numeri, 'cohort',
        [gruppo_def('interventi', 'Interventi', 'Gli interventi del periodo, divisi per stato.',
                    popolazione_def('Gli interventi del periodo.',
                                    'Appuntamenti con inizio nel periodo in una sala operatoria della struttura, in '
                                    'qualsiasi stato (come per la misura appuntamenti).'),
                    ('per-stato', [COMP_STATO]))]))
    m.append(misura(
        'da-confermare', 'DaConfermare', 'Appuntamenti da confermare del prossimo giorno',
        'Gli appuntamenti non ancora confermati del prossimo giorno con appuntamenti (MeasureReport.period e\' quel '
        'giorno), in tutte le stanze della struttura, sale operatorie comprese, come il Riepilogo live. Status sempre '
        'pending.' + solo_numeri,
        'cohort',
        [gruppo_def('da-confermare', 'Da confermare', 'Gli appuntamenti da confermare di quel giorno.',
                    popolazione_def('Gli appuntamenti da confermare.',
                                    'Appuntamenti del giorno prenotati e non ancora confermati dal paziente (nel '
                                    'Gestionale Agende lo stato PRENOTATO; in FHIR di solito pending).'))]))
    m.append(misura(
        'incassi', 'Incassi', 'Incassi del giorno',
        'Per un giorno passato: i pagamenti registrati in cassa con data di pagamento in quel giorno (conteggio) e la '
        'loro somma in euro (punteggio: Quantity con system urn:iso:std:iso:4217 e code EUR, al massimo due decimali, '
        'calcolata dai centesimi interi). Solo i soldi entrati: storni e rimborsi non si sottraggono. Solo per chi '
        'vede gli incassi.' + solo_numeri, 'continuous-variable',
        [gruppo_def('incassi', 'Incassi', 'Conteggio: i pagamenti. Punteggio: la loro somma in euro.',
                    popolazioni_cv('I pagamenti del giorno.', PAGAMENTI, 'L\'importo di ogni pagamento, in euro.',
                                   IMPORTO))]))
    m.append(misura(
        'incassi-metodo', 'IncassiMetodo', 'Incassi per metodo di pagamento',
        'Per una settimana o un mese: come la misura incassi, divisi per metodo (contanti, pos, bonifico, assegno, '
        'altro). Ogni metodo c\'e\' sempre, anche a zero. Solo i soldi entrati: storni e rimborsi non si sottraggono. '
        'Solo per chi vede gli incassi.' + solo_numeri, 'continuous-variable',
        [gruppo_def('incassi', 'Incassi', 'Conteggio: i pagamenti. Punteggio: la loro somma in euro.',
                    popolazioni_cv('I pagamenti del periodo.', PAGAMENTI, 'L\'importo di ogni pagamento, in euro.',
                                   IMPORTO),
                    ('per-metodo', [COMP_METODO]))]))
    return m


ZERO = {'max': '0'}
# campi di ogni risorsa che il pacchetto non usa mai (8.1): un posto in meno dove puo' finire un dato
COMUNI = ('id', 'meta', 'implicitRules', 'language', 'text', 'contained', 'extension', 'modifierExtension')


def elemento(ident, regola):
    e = {'id': ident, 'path': re.sub(r':[^.]+', '', ident)}
    ultimo = ident.rsplit('.', 1)[-1]
    if ':' in ultimo:
        e['sliceName'] = ultimo.split(':', 1)[1]
    e.update(regola)
    return e


def zero(*percorsi):
    return [(p, ZERO) for p in percorsi]


def profilo(ident, nome, titolo, descrizione, tipo, elementi):
    return {
        'resourceType': 'StructureDefinition', 'id': ident, 'url': BASE + '/StructureDefinition/' + ident,
        'version': VERSIONE, 'name': nome, 'title': titolo, 'status': 'draft', 'experimental': True,
        'date': DATA_DEF, 'publisher': 'Gestionale Agende', 'description': descrizione, 'fhirVersion': '4.0.1',
        'kind': 'resource', 'abstract': False, 'type': tipo,
        'baseDefinition': 'http://hl7.org/fhir/StructureDefinition/' + tipo, 'derivation': 'constraint',
        'differential': {'element': [elemento(p, regola) for p, regola in elementi]}}


def profili():
    sd = BASE + '/StructureDefinition/'
    organizzazione = profilo(
        'organizzazione-cruscotto', 'OrganizzazioneCruscotto', 'Struttura del cruscotto (Organization)',
        'La struttura che manda il pacchetto: solo identificativo, active, tipo (prov) e nome sul cruscotto. Niente '
        'indirizzo, telefono, email, contatti, alias o altri campi, anche se il programma li ha: con uno di questi il '
        'pacchetto non e\' valido.', 'Organization',
        zero(*('Organization.' + c for c in COMUNI)) + [
            ('Organization.identifier', {'min': 1, 'max': '1'}),
            ('Organization.type', {'max': '1'}),
            ('Organization.type.text', ZERO),
            ('Organization.name', {'min': 1}),
        ] + zero('Organization.alias', 'Organization.telecom', 'Organization.address', 'Organization.partOf',
                 'Organization.contact', 'Organization.endpoint'))
    luogo = profilo(
        'luogo-cruscotto', 'LuogoCruscotto', 'Sede della struttura del cruscotto (Location)',
        'La sede della struttura, soggetto dei rapporti: solo identificativo (il codice della struttura), status, '
        'nome, mode (instance), physicalType (si) e la struttura che la gestisce. Niente descrizione, indirizzo, '
        'telefono, posizione, orari o altri campi: con uno di questi il pacchetto non e\' valido.', 'Location',
        zero(*('Location.' + c for c in COMUNI)) + [
            ('Location.identifier', {'min': 1, 'max': '1'}),
            ('Location.operationalStatus', ZERO),
            ('Location.name', {'min': 1}),
        ] + zero('Location.alias', 'Location.description', 'Location.type', 'Location.telecom', 'Location.address',
                 'Location.physicalType.text', 'Location.position') + [
            ('Location.managingOrganization', {'min': 1}),
        ] + zero('Location.partOf', 'Location.hoursOfOperation', 'Location.availabilityExceptions',
                 'Location.endpoint'))
    G = 'MeasureReport.group'
    S = G + '.stratifier.stratum'
    rapporto = profilo(
        'rapporto-cruscotto', 'RapportoCruscotto', 'Rapporto del cruscotto (MeasureReport)',
        'Un MeasureReport con soli numeri: riassuntivo (summary), della sede di una struttura (subject = Location) '
        'mandato dalla struttura (reporter = Organization), con codice per ogni gruppo e popolazione e il punteggio di '
        'ogni gruppo; al massimo una divisione per gruppo, con lo stesso id che ha nella Measure, senza codice, e ogni '
        'strato con le sue componenti. Nelle misure continuous-variable ogni gruppo e ogni strato hanno anche la '
        'popolazione measure-population, con lo stesso conteggio della popolazione iniziale. Vietati: id, meta, '
        'lingua, testo narrativo, testo libero nei codici, estensioni a ogni livello, risorse contenute, '
        'evaluatedResource e subjectResults.', 'MeasureReport',
        zero(*('MeasureReport.' + c for c in COMUNI)) + [
            ('MeasureReport.identifier', {'min': 1}),
            ('MeasureReport.type', {'fixedCode': 'summary'}),
            ('MeasureReport.subject', {'min': 1, 'type': [
                {'code': 'Reference', 'targetProfile': ['http://hl7.org/fhir/StructureDefinition/Location']}]}),
            ('MeasureReport.subject.identifier', {'min': 1}),
            ('MeasureReport.date', {'min': 1}),
            ('MeasureReport.reporter', {'min': 1, 'type': [
                {'code': 'Reference', 'targetProfile': ['http://hl7.org/fhir/StructureDefinition/Organization']}]}),
            ('MeasureReport.reporter.identifier', {'min': 1}),
            ('MeasureReport.period.start', {'min': 1}),
            ('MeasureReport.period.end', {'min': 1}),
            ('MeasureReport.improvementNotation', ZERO),
            (G, {'min': 1}),
        ] + zero(G + '.extension', G + '.modifierExtension') + [
            (G + '.code', {'min': 1}),
            (G + '.code.text', ZERO),
            (G + '.population', {'min': 1}),
        ] + zero(G + '.population.extension', G + '.population.modifierExtension') + [
            (G + '.population.code', {'min': 1}),
            (G + '.population.code.text', ZERO),
            (G + '.population.count', {'min': 1}),
        ] + zero(G + '.population.count.extension', G + '.population.subjectResults') + [
            (G + '.measureScore', {'min': 1}),
            (G + '.measureScore.extension', ZERO),
            (G + '.stratifier', {'max': '1'}),
            (G + '.stratifier.id', {'min': 1, 'short': 'Lo stesso id della divisione nella Measure'}),
        ] + zero(G + '.stratifier.extension', G + '.stratifier.modifierExtension', G + '.stratifier.code') + [
            (S, {'min': 1}),
        ] + zero(S + '.extension', S + '.modifierExtension', S + '.value') + [
            (S + '.component', {'min': 1}),
        ] + zero(S + '.component.extension', S + '.component.modifierExtension', S + '.component.code.text',
                 S + '.component.value.text') + [
            (S + '.population', {'min': 1}),
        ] + zero(S + '.population.extension', S + '.population.modifierExtension') + [
            (S + '.population.code', {'min': 1}),
            (S + '.population.code.text', ZERO),
            (S + '.population.count', {'min': 1}),
        ] + zero(S + '.population.count.extension', S + '.population.subjectResults', S + '.measureScore.extension',
                 'MeasureReport.evaluatedResource'))
    pacchetto = profilo(
        'pacchetto-cruscotto', 'PacchettoCruscotto', 'Pacchetto del cruscotto (Bundle)',
        'Il pacchetto che un gestionale manda al cruscotto: un Bundle di tipo collection con identificativo nuovo a '
        'ogni invio e ora, e dentro solo una Organization (la struttura, profilo organizzazione-cruscotto), una '
        'Location (la sua sede, profilo luogo-cruscotto) e i MeasureReport (profilo rapporto-cruscotto). In meta solo '
        'il profilo. Qualsiasi altra risorsa, per esempio Patient o Appointment, rende il pacchetto non valido.',
        'Bundle',
        zero('Bundle.id') + [
            ('Bundle.meta', {'min': 1}),
        ] + zero('Bundle.meta.extension', 'Bundle.meta.versionId', 'Bundle.meta.lastUpdated', 'Bundle.meta.source') + [
            ('Bundle.meta.profile', {'min': 1, 'max': '1'}),
        ] + zero('Bundle.meta.security', 'Bundle.meta.tag', 'Bundle.implicitRules', 'Bundle.language') + [
            ('Bundle.identifier', {'min': 1}),
            ('Bundle.type', {'fixedCode': 'collection'}),
            ('Bundle.timestamp', {'min': 1}),
            ('Bundle.link', ZERO),
            ('Bundle.entry', {'min': 3, 'slicing': {
                'discriminator': [{'type': 'type', 'path': 'resource'}], 'rules': 'closed',
                'description': 'Per tipo di risorsa: una Organization, una Location, almeno un MeasureReport.'}}),
            ('Bundle.entry.link', ZERO),
            ('Bundle.entry.fullUrl', {'min': 1}),
        ] + zero('Bundle.entry.search', 'Bundle.entry.request', 'Bundle.entry.response') + [
            ('Bundle.entry:organizzazione', {'min': 1, 'max': '1'}),
            ('Bundle.entry:organizzazione.resource', {'min': 1, 'type': [
                {'code': 'Organization', 'profile': [sd + 'organizzazione-cruscotto']}]}),
            ('Bundle.entry:luogo', {'min': 1, 'max': '1'}),
            ('Bundle.entry:luogo.resource', {'min': 1, 'type': [
                {'code': 'Location', 'profile': [sd + 'luogo-cruscotto']}]}),
            ('Bundle.entry:rapporto', {'min': 1}),
            ('Bundle.entry:rapporto.resource', {'min': 1, 'type': [
                {'code': 'MeasureReport', 'profile': [sd + 'rapporto-cruscotto']}]}),
            ('Bundle.signature', ZERO),
        ])
    return pacchetto, rapporto, organizzazione, luogo


# ------------------------------------------------------------------ pacchetti
def minuti(n):
    return {'value': n, 'unit': 'min', 'system': UCUM, 'code': 'min'}


def euro(centesimi):
    # mai float per i soldi: dai centesimi interi al testo con due decimali; scrivi() lo rende numero JSON
    return {'value': '%d.%02d' % divmod(centesimi, 100), 'unit': 'EUR', 'system': ISO4217, 'code': 'EUR'}


def pop(n, cv=False):
    """cohort: solo initial-population; continuous-variable: anche measure-population, con lo stesso conteggio."""
    p = [{'code': cc(POP, 'initial-population'), 'count': n}]
    if cv:
        p.append({'code': cc(POP, 'measure-population'), 'count': n})
    return p


class Struttura:
    def __init__(self, codice, nome, stanze):
        self.codice, self.nome, self.stanze = codice, nome, stanze    # stanze: {chiave: nome}
        self.id_org = {'system': BASE + '/sid/struttura', 'value': codice}
        self.id_loc = {'system': BASE + '/sid/luogo', 'value': codice}
        self.org = u5('%s|%s' % (self.id_org['system'], codice))   # fullUrl stabile: uuid5 dell'identificativo
        self.loc = u5('%s|%s' % (self.id_loc['system'], codice))

    def stanza(self, chiave):
        return cc(STANZE, '%s.%s' % (self.codice, chiave), self.stanze[chiave])


def tipo_e_inizio(tipo, inizio):
    return '%s/%s' % (tipo, inizio.isoformat())


def rapporto(st, mis, tipo, inizio, da, a, quando, oggi, gruppi):
    """status: pending se il periodo di calendario (giorno, settimana, mese) non e' finito prima di oggi."""
    fine_cal = {'giorno': inizio,
                'settimana': inizio + timedelta(days=6), 'sette-giorni': inizio + timedelta(days=7),
                'mese': (inizio.replace(day=28) + timedelta(days=4)).replace(day=1) - timedelta(days=1)}[tipo]
    valore = '%s/%s/%s' % (st.codice, mis, tipo_e_inizio(tipo, inizio))
    ident = {'system': BASE + '/sid/rapporto', 'value': valore}
    mr = {
        'resourceType': 'MeasureReport', 'identifier': [ident],
        'status': 'complete' if fine_cal < oggi else 'pending', 'type': 'summary',
        'measure': '%s/Measure/%s|%s' % (BASE, mis, VERSIONE),
        'subject': {'reference': st.loc, 'identifier': st.id_loc, 'display': st.nome + ' - sede'},
        'date': quando,
        'reporter': {'reference': st.org, 'identifier': st.id_org, 'display': st.nome},
        'period': {'start': da.isoformat(), 'end': a.isoformat()}, 'group': gruppi}
    return u5('%s|%s' % (ident['system'], valore)), mr


def strato(componenti, n, punteggio=None):
    """cohort: solo il conteggio; continuous-variable (con punteggio): le due popolazioni e il punteggio."""
    s = {'component': [{'code': cc(CS, dim), 'value': valore} for dim, valore in componenti],
         'population': pop(n, cv=punteggio is not None)}
    if punteggio is not None:
        s['measureScore'] = punteggio
    return s


def g_stati(codice, display, conti, ident='per-stato'):
    tot = sum(conti[s] for s, _ in STATI)
    return {'code': cc(CS, codice, display), 'population': pop(tot), 'measureScore': {'value': tot},
            'stratifier': [{'id': ident, 'stratum': [strato([('stato', cc(CS, s, d))], conti[s]) for s, d in STATI]}]}


def pacchetto(st, identificativo, ora, rapporti):
    voci = [
        {'fullUrl': st.org, 'resource': {
            'resourceType': 'Organization', 'identifier': [st.id_org], 'active': True,
            'type': [cc('http://terminology.hl7.org/CodeSystem/organization-type', 'prov', 'Healthcare Provider')],
            'name': st.nome}},
        {'fullUrl': st.loc, 'resource': {
            'resourceType': 'Location', 'identifier': [st.id_loc], 'status': 'active', 'name': st.nome + ' - sede',
            'mode': 'instance',
            'physicalType': cc('http://terminology.hl7.org/CodeSystem/location-physical-type', 'si', 'Site'),
            'managingOrganization': {'reference': st.org, 'identifier': st.id_org, 'display': st.nome}}},
    ] + [{'fullUrl': url, 'resource': r} for url, r in rapporti]
    urls = [v['fullUrl'] for v in voci]
    assert len(urls) == len(set(urls)), 'fullUrl ripetuto'
    return {'resourceType': 'Bundle',
            'meta': {'profile': ['%s/StructureDefinition/pacchetto-cruscotto|%s' % (BASE, VERSIONE)]},
            'identifier': {'system': 'urn:ietf:rfc:3986', 'value': u5('esempio|' + identificativo)},
            'type': 'collection', 'timestamp': ora, 'entry': voci}


CENTRO_NORD = Struttura('centro-nord', 'Centro Nord', {'1': 'Ambulatorio 1', '2': 'Ambulatorio 2'})
CENTRO_SUD = Struttura('centro-sud', 'Centro Sud', {'1': 'Ambulatorio 1', '2': 'Ambulatorio 2', '3': 'Ambulatorio 3'})
OGGI = date(2026, 12, 11)          # venerdi'
CHIUSI = {date(2026, 12, 8)}        # festa: struttura chiusa
IMPORTI = [5000, 6000, 7000, 8000, 9000, 10000, 12000, 15000, 3750, 8250, 11225]   # centesimi, multipli di 25


def giorni_inventati(st):
    """Numeri inventati, giorno per giorno, dal primo del mese scorso a ieri: per stanza e stato, minuti, mezze
    giornate, interventi della sala, pagamenti per metodo."""
    rng = random.Random(20261211)
    primo = (OGGI.replace(day=1) - timedelta(days=1)).replace(day=1)
    g, uscita = primo, {}
    while g < OGGI:
        aperto = g.weekday() < 5 and g not in CHIUSI
        d = {'stanze': {}, 'sala': {s: 0 for s, _ in STATI}, 'cassa': {m: [0, 0] for m, _ in METODI}}
        for k in st.stanze:
            r = {'stati': {s: 0 for s, _ in STATI}, 'turno': 0, 'occupati': 0, 'mezze': 0, 'libere': 0,
                 'n_turno': 0}
            for meta, scelte in (('mattina', (240, 300, 360)), ('pomeriggio', (180, 240, 300))):
                if not aperto:
                    continue
                r['mezze'] += 1
                if rng.random() > 0.75:
                    r['libere'] += 1
                    continue
                turno = rng.choice(scelte)
                n = rng.randint(2, turno // 45)
                tiene = 0
                for _ in range(n):
                    x = rng.random()
                    s = 'fatto' if x < 0.86 else 'non-presentato' if x < 0.91 else 'disdetto' if x < 0.98 else 'da-segnare'
                    r['stati'][s] += 1
                    tiene += s != 'disdetto'
                r['turno'] += turno
                r['occupati'] += min(turno, tiene * 30)
                r['n_turno'] += 1
            # B21: le mezze giornate con un medico (conteggio dei due gruppi dei minuti) = mezze - libere
            assert r['occupati'] <= r['turno'] and r['libere'] <= r['mezze'] and r['n_turno'] == r['mezze'] - r['libere']
            d['stanze'][k] = r
        if aperto and g.weekday() in (1, 3):            # la sala opera il martedi' e il giovedi'
            for _ in range(rng.randint(1, 3)):
                d['sala']['fatto' if rng.random() < 0.85 else 'disdetto'] += 1
        if aperto:
            for m, (lo, hi) in (('contanti', (0, 4)), ('pos', (2, 8)), ('bonifico', (0, 2)), ('assegno', (0, 1))):
                for _ in range(rng.randint(lo, hi)):
                    d['cassa'][m][0] += 1
                    d['cassa'][m][1] += rng.choice(IMPORTI)
        uscita[g] = d
        g += timedelta(days=1)
    return uscita


def somma_periodo(giorni, da, a):
    t = {'stanze': {}, 'sala': {s: 0 for s, _ in STATI}, 'cassa': {m: [0, 0] for m, _ in METODI}}
    for g, d in giorni.items():
        if not (da <= g <= a):
            continue
        for k, r in d['stanze'].items():
            x = t['stanze'].setdefault(k, {'stati': {s: 0 for s, _ in STATI}, 'turno': 0, 'occupati': 0, 'mezze': 0,
                                           'libere': 0, 'n_turno': 0})
            for s in x['stati']:
                x['stati'][s] += r['stati'][s]
            for c in ('turno', 'occupati', 'mezze', 'libere', 'n_turno'):
                x[c] += r[c]
        for s in t['sala']:
            t['sala'][s] += d['sala'][s]
        for m in t['cassa']:
            t['cassa'][m][0] += d['cassa'][m][0]
            t['cassa'][m][1] += d['cassa'][m][1]
    return t


def rapporti_periodo(st, tipo, inizio, a, quando, t):
    """I cinque rapporti di una settimana o di un mese (fino a 'a', compreso)."""
    k_stanze = list(st.stanze)
    ap = {'code': cc(CS, 'appuntamenti', 'Appuntamenti'),
          'population': pop(sum(sum(t['stanze'][k]['stati'].values()) for k in k_stanze)),
          'stratifier': [{'id': 'per-stanza-e-stato', 'stratum': [
              strato([('stanza', st.stanza(k)), ('stato', cc(CS, s, d))], t['stanze'][k]['stati'][s])
              for k in k_stanze for s, d in STATI]}]}
    ap['measureScore'] = {'value': ap['population'][0]['count']}
    ap = {k: ap[k] for k in ('code', 'population', 'measureScore', 'stratifier')}

    def g_minuti(codice, display, ident, chiave):
        # conteggio: le mezze giornate con almeno un medico (mezze - libere), uguale nei due gruppi (B21)
        return {'code': cc(CS, codice, display), 'population': pop(sum(t['stanze'][k]['n_turno'] for k in k_stanze), True),
                'measureScore': minuti(sum(t['stanze'][k][chiave] for k in k_stanze)),
                'stratifier': [{'id': ident, 'stratum': [
                    strato([('stanza', st.stanza(k))], t['stanze'][k]['n_turno'], minuti(t['stanze'][k][chiave]))
                    for k in k_stanze]}]}

    def g_mezze(codice, display, ident, chiave):
        tot = sum(t['stanze'][k][chiave] for k in k_stanze)
        return {'code': cc(CS, codice, display), 'population': pop(tot), 'measureScore': {'value': tot},
                'stratifier': [{'id': ident, 'stratum': [
                    strato([('stanza', st.stanza(k))], t['stanze'][k][chiave]) for k in k_stanze]}]}

    cassa = t['cassa']
    inc = {'code': cc(CS, 'incassi', 'Incassi'), 'population': pop(sum(v[0] for v in cassa.values()), True),
           'measureScore': euro(sum(v[1] for v in cassa.values())),
           'stratifier': [{'id': 'per-metodo', 'stratum': [
               strato([('metodo', cc(CS, m, d))], cassa[m][0], euro(cassa[m][1])) for m, d in METODI]}]}
    return [
        rapporto(st, 'appuntamenti-stanze', tipo, inizio, inizio, a, quando, OGGI, [ap]),
        rapporto(st, 'occupazione-stanze', tipo, inizio, inizio, a, quando, OGGI, [
            g_minuti('minuti-turno', 'Minuti di turno', 'turno-per-stanza', 'turno'),
            g_minuti('minuti-occupati', 'Minuti occupati', 'occupati-per-stanza', 'occupati')]),
        rapporto(st, 'mezze-giornate', tipo, inizio, inizio, a, quando, OGGI, [
            g_mezze('mezze-giornate', 'Mezze giornate', 'mezze-per-stanza', 'mezze'),
            g_mezze('mezze-libere', 'Mezze giornate libere', 'libere-per-stanza', 'libere')]),
        rapporto(st, 'interventi', tipo, inizio, inizio, a, quando, OGGI,
                 [g_stati('interventi', 'Interventi', t['sala'])]),
        rapporto(st, 'incassi-metodo', tipo, inizio, inizio, a, quando, OGGI, [inc]),
    ]


def oggi_cn():
    quando = '2026-12-11T10:30:00+01:00'
    oggi = {'fatto': 8, 'non-presentato': 1, 'disdetto': 1, 'da-segnare': 0, 'da-fare': 4}
    assert sum(oggi.values()) == 14
    lunedi = date(2026, 12, 14)
    dc = {'code': cc(CS, 'da-confermare', 'Da confermare'), 'population': pop(9), 'measureScore': {'value': 9}}
    return pacchetto(CENTRO_NORD, 'centro-nord-direzione-oggi', quando, [
        rapporto(CENTRO_NORD, 'appuntamenti', 'giorno', OGGI, OGGI, OGGI, quando, OGGI,
                 [g_stati('appuntamenti', 'Appuntamenti', oggi)]),
        rapporto(CENTRO_NORD, 'da-confermare', 'giorno', lunedi, lunedi, lunedi, quando, OGGI, [dc]),
        rapporto(CENTRO_NORD, 'mezze-prossime', 'sette-giorni', OGGI, OGGI, OGGI + timedelta(days=7), quando, OGGI, [
            {'code': cc(CS, 'mezze-giornate', 'Mezze giornate'), 'population': pop(24), 'measureScore': {'value': 24}},
            {'code': cc(CS, 'mezze-libere', 'Mezze giornate libere'), 'population': pop(5), 'measureScore': {'value': 5}}])])


def oggi_cs():
    quando = '2026-12-11T09:30:00+01:00'      # in ritardo rispetto a Centro Nord (10:30): lo schizzo di 6.7
    oggi = {'fatto': 6, 'non-presentato': 0, 'disdetto': 2, 'da-segnare': 1, 'da-fare': 9}
    sabato = date(2026, 12, 12)
    dc = {'code': cc(CS, 'da-confermare', 'Da confermare'), 'population': pop(5), 'measureScore': {'value': 5}}
    return pacchetto(CENTRO_SUD, 'centro-sud-prova-oggi', quando, [
        rapporto(CENTRO_SUD, 'appuntamenti', 'giorno', OGGI, OGGI, OGGI, quando, OGGI,
                 [g_stati('appuntamenti', 'Appuntamenti', oggi)]),
        rapporto(CENTRO_SUD, 'da-confermare', 'giorno', sabato, sabato, sabato, quando, OGGI, [dc]),
        rapporto(CENTRO_SUD, 'mezze-prossime', 'sette-giorni', OGGI, OGGI, OGGI + timedelta(days=7), quando, OGGI, [
            {'code': cc(CS, 'mezze-giornate', 'Mezze giornate'), 'population': pop(36), 'measureScore': {'value': 36}},
            {'code': cc(CS, 'mezze-libere', 'Mezze giornate libere'), 'population': pop(7), 'measureScore': {'value': 7}}])])


def storico_cn():
    quando = '2026-12-11T07:30:00+01:00'
    giorni = giorni_inventati(CENTRO_NORD)
    ieri = OGGI - timedelta(days=1)
    rapporti = []
    for g, d in sorted(giorni.items()):               # ogni giorno passato, anche chiuso (a zero): appuntamenti per stato e incassi
        stati = {s: sum(r['stati'][s] for r in d['stanze'].values()) for s, _ in STATI}
        rapporti.append(rapporto(CENTRO_NORD, 'appuntamenti', 'giorno', g, g, g, quando, OGGI,
                                 [g_stati('appuntamenti', 'Appuntamenti', stati)]))
        rapporti.append(rapporto(CENTRO_NORD, 'incassi', 'giorno', g, g, g, quando, OGGI, [
            {'code': cc(CS, 'incassi', 'Incassi'), 'population': pop(sum(v[0] for v in d['cassa'].values()), True),
             'measureScore': euro(sum(v[1] for v in d['cassa'].values()))}]))
    lunedi = OGGI - timedelta(days=OGGI.weekday())
    primo = OGGI.replace(day=1)
    primo_scorso = (primo - timedelta(days=1)).replace(day=1)
    periodi = [('settimana', lunedi, ieri), ('settimana', lunedi - timedelta(days=7), lunedi - timedelta(days=1)),
               ('mese', primo, ieri), ('mese', primo_scorso, primo - timedelta(days=1))]
    for tipo, inizio, a in periodi:
        t = somma_periodo(giorni, inizio, a)
        # i giorni sommano al periodo (stessa regola che ricontrolla la pagina)
        for s, _ in STATI:
            assert sum(r['stati'][s] for r in t['stanze'].values()) == sum(
                sum(r['stati'][s] for r in d['stanze'].values()) for g, d in giorni.items() if inizio <= g <= a)
        rapporti += rapporti_periodo(CENTRO_NORD, tipo, inizio, a, quando, t)
    return pacchetto(CENTRO_NORD, 'centro-nord-direzione-storico', quando, rapporti)


# ------------------------------------------------------------------ scrittura
def formatta(x, rientro=0, larghezza=120):
    corto = json.dumps(x, ensure_ascii=False)
    if rientro + len(corto) <= larghezza or not isinstance(x, (dict, list)) or not x:
        return corto
    dentro = ' ' * (rientro + 2)
    if isinstance(x, dict):
        righe = ['%s%s: %s' % (dentro, json.dumps(k), formatta(v, rientro + 2, larghezza)) for k, v in x.items()]
        return '{\n' + ',\n'.join(righe) + '\n' + ' ' * rientro + '}'
    righe = [dentro + formatta(v, rientro + 2, larghezza) for v in x]
    return '[\n' + ',\n'.join(righe) + '\n' + ' ' * rientro + ']'


def scrivi(percorso, risorsa):
    testo = formatta(risorsa)
    testo = re.sub(r'"value": "(\d+\.\d\d)"', r'"value": \1', testo)   # euro: da testo a numero JSON, 2 decimali
    json.loads(testo)
    percorso.write_text(testo + '\n', encoding='utf-8')


if __name__ == '__main__':
    E = Path(sys.argv[1])
    for r in [codesystem_cruscotto(), codesystem_stanza(), *misure(), *profili()]:
        scrivi(E / 'definizioni' / ('%s-%s.json' % (r['resourceType'], r['id'])), r)
    oggi, storico, sud = oggi_cn(), storico_cn(), oggi_cs()
    scrivi(E / 'Bundle-centro-nord-direzione-oggi.json', oggi)
    scrivi(E / 'Bundle-centro-nord-direzione-storico.json', storico)
    scrivi(E / 'Bundle-centro-sud-prova-oggi.json', sud)
    print('rapporti nello storico:', len(storico['entry']) - 2)
    print('scritto in', E)
