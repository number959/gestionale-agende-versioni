# Scrive gli esempi sbagliati apposta (negativi/) e negativi/attesi.json: per ogni file la regola (C1-C13) e il
# messaggio che il controllo deve dare, con il contesto della busta (struttura, livello, file, creato).
# Parte dai pacchetti buoni gia' scritti da crea_esempi.py e cambia una cosa sola per file: ogni negativo deve far
# scattare una regola sola. I primi cinque sono quelli di prima (nomi uguali); gli altri, uno o piu' per regola,
# vengono da verifica/esempi/mie-negative, aggiornati alle regole nuove, piu' i due dei profili nuovi.
# Dati inventati (Centro Nord, «Trappola Fittizia»). Uso: python3 -I crea_negativi.py <cartella esempi>
import copy
import json
import re
import sys
from decimal import Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))   # con -I la cartella dello script non e' nel percorso
from crea_esempi import BASE, CS, VERSIONE, cc, formatta, u5   # noqa: E402

E = Path(sys.argv[1])
N = E / 'negativi'
OG = {'struttura': 'centro-nord', 'livello': 'direzione', 'file': 'oggi', 'creato': '2026-12-11T10:30:40+01:00'}
ST = {'struttura': 'centro-nord', 'livello': 'direzione', 'file': 'storico', 'creato': '2026-12-11T07:30:05+01:00'}
A_OGGI = 'centro-nord/appuntamenti/giorno/2026-12-11'


def leggi(nome):
    return json.loads((E / nome).read_text(encoding='utf-8'), parse_float=Decimal)   # 684.50 resta 684.50


def scrivi(percorso, b):
    def segna(x):          # i Decimal passano come testo segnato e tornano numeri, con le loro cifre
        if isinstance(x, Decimal):
            return 'DEC:' + str(x)
        if isinstance(x, dict):
            return {k: segna(v) for k, v in x.items()}
        if isinstance(x, list):
            return [segna(v) for v in x]
        return x
    testo = re.sub(r'"DEC:(-?\d+(?:\.\d+)?)"', r'\1', formatta(segna(b)))
    json.loads(testo)
    percorso.write_text(testo + '\n', encoding='utf-8')


def mr(b, valore):
    """Il rapporto con l'identificativo che finisce con valore."""
    return next(v['resource'] for v in b['entry'] if v['resource']['resourceType'] == 'MeasureReport'
                and v['resource']['identifier'][0]['value'].endswith(valore))


def strato(g, codici):
    return next(s for s in g['stratifier'][0]['stratum']
                if all(c['value']['coding'][0]['code'] in codici for c in s['component']))


def conta(x, n):
    """Cambia il conteggio di tutte le popolazioni (initial e, se c'e', measure)."""
    for p in x['population']:
        p['count'] = n


OGGI, STOR = leggi('Bundle-centro-nord-direzione-oggi.json'), leggi('Bundle-centro-nord-direzione-storico.json')
casi = {}


def caso(nome, base, contesto, regola, messaggio, cosa):
    b = copy.deepcopy(base)
    casi[nome + '.json'] = (b, dict(contesto, regola=regola, messaggio=messaggio, cosa=cosa))
    return b


# ---------------------------------------------------------------- i cinque di prima (nomi uguali)
b = caso('negativo-paziente', OGGI, OG, 'C2', 'risorse non ammesse: Patient',
         'un Patient (inventato) nel pacchetto')
b['entry'].append({'fullUrl': u5('paziente-finto'), 'resource': {
    'resourceType': 'Patient', 'name': [{'family': 'Trappola', 'given': ['Fittizia']}]}})
b = caso('negativo-due-divisioni', OGGI, OG, 'C8', 'serve una sola divisione, trovate 2',
         'due divisioni nello stesso gruppo')
g = mr(b, A_OGGI)['group'][0]
g['stratifier'].append(copy.deepcopy(g['stratifier'][0]))
g['stratifier'][1]['id'] = 'per-stato-bis'
b = caso('negativo-codice-nella-divisione', OGGI, OG, 'C3', 'campi non ammessi: code',
         'un code nella divisione del rapporto')
mr(b, A_OGGI)['group'][0]['stratifier'][0]['code'] = [cc(CS, 'stato')]
b = caso('negativo-testo-narrativo', OGGI, OG, 'C3', 'campi non ammessi: text',
         'testo narrativo nel rapporto, un posto dove puo\' finire di tutto')
mr(b, A_OGGI)['text'] = {'status': 'generated', 'div': '<div xmlns="http://www.w3.org/1999/xhtml">Trappola Fittizia</div>'}
r = next(v['resource'] for v in STOR['entry'] if v['resource']['resourceType'] == 'MeasureReport'
         and '/appuntamenti-stanze/' in v['resource']['identifier'][0]['value'])
n = r['group'][0]['population'][0]['count']
b = caso('negativo-somme', STOR, ST, 'C9', 'gli strati sommano %d, il totale è %d' % (n + 1, n),
         'uno strato di %s piu\' 1: le stanze non sommano al totale' % r['identifier'][0]['value'])
r = mr(b, r['identifier'][0]['value'])
r['group'][0]['stratifier'][0]['stratum'][0]['population'][0]['count'] += 1

# ---------------------------------------------------------------- C1 forma
b = caso('negativo-c1-ora-senza-fuso', OGGI, OG, 'C1', 'manca o senza fuso', 'Bundle.timestamp senza fuso orario')
b['timestamp'] = '2026-12-11T10:30:00'
b = caso('negativo-c1-formato-sconosciuto', OGGI, OG, 'C1', 'profilo di un formato non conosciuto',
         'profilo del pacchetto alla versione 2.0.0, che la pagina 1.x non conosce')
b['meta']['profile'] = ['%s/StructureDefinition/pacchetto-cruscotto|2.0.0' % BASE]
# ---------------------------------------------------------------- C3 campi (anche i due dei profili nuovi)
b = caso('negativo-c3-telefono-della-struttura', OGGI, OG, 'C3', 'campi non ammessi: telecom',
         'un telefono (finto) nella Organization: vietato da organizzazione-cruscotto')
b['entry'][0]['resource']['telecom'] = [{'system': 'phone', 'value': '+39 0000 000000'}]
b = caso('negativo-c3-descrizione-del-luogo', OGGI, OG, 'C3', 'campi non ammessi: description',
         'una descrizione nella Location: vietata da luogo-cruscotto')
b['entry'][1]['resource']['description'] = 'Oggi alle 10.30 visita di Trappola Fittizia'
b = caso('negativo-c3-meta-con-ora', OGGI, OG, 'C3', 'campi non ammessi: lastUpdated',
         'meta.lastUpdated: in meta c\'e\' solo profile')
b['meta'] = {'lastUpdated': b['timestamp'], **b['meta']}
# ---------------------------------------------------------------- C4 struttura
b = caso('negativo-c4-riferimento-fuori', OGGI, OG, 'C4', 'non punta alla risorsa del pacchetto',
         'reporter di un rapporto verso una risorsa che non e\' nel pacchetto')
mr(b, A_OGGI)['reporter']['reference'] = u5('una-struttura-che-non-c-e')
# ---------------------------------------------------------------- C5 misura
b = caso('negativo-c5-senza-versione', OGGI, OG, 'C5', 'misura non riconosciuta',
         'measure senza |1.0.0: misura non riconosciuta, va in «Altri numeri»')
mr(b, A_OGGI)['measure'] = BASE + '/Measure/appuntamenti'
# ---------------------------------------------------------------- C6 periodo
b = caso('negativo-c6-status', OGGI, OG, 'C6', "status 'complete', deve essere 'pending'",
         'oggi con status complete')
mr(b, A_OGGI)['status'] = 'complete'
b = caso('negativo-c6-identificativo-vecchio', OGGI, OG, 'C6', 'non è <struttura>/<misura>/<tipo>/<inizio>',
         'identificativo con un pezzo in piu\'')
mr(b, A_OGGI)['identifier'][0]['value'] += '/2026-12-11'
b = caso('negativo-c6-settimana-in-corso-complete', STOR, ST, 'C6', "status 'complete', deve essere 'pending'",
         'settimana in corso con status complete')
mr(b, 'interventi/settimana/2026-12-07')['status'] = 'complete'
b = caso('negativo-c6-settimana-dal-martedi', STOR, ST, 'C6', 'la settimana comincia il lunedì',
         'settimana che comincia il martedi\'')
r = mr(b, 'interventi/settimana/2026-12-07')
r['period']['start'] = '2026-12-08'
r['identifier'][0]['value'] = 'centro-nord/interventi/settimana/2026-12-08'
b = caso('negativo-c6-mese-fino-a-oggi', STOR, ST, 'C6', 'mese in corso: fino a ieri',
         'mese in corso che arriva a oggi invece che a ieri')
mr(b, 'interventi/mese/2026-12-01')['period']['end'] = '2026-12-11'
# ---------------------------------------------------------------- C7 ora
b = caso('negativo-c7-date-diversa', OGGI, OG, 'C7', 'diversa dal timestamp del Bundle',
         'date del rapporto 5 minuti dopo il timestamp (e oltre 2 minuti dal creato)')
mr(b, A_OGGI)['date'] = '2026-12-11T10:35:00+01:00'
b = caso('negativo-c7-senza-fuso', OGGI, OG, 'C7', 'date senza fuso', 'date del rapporto senza fuso orario')
mr(b, A_OGGI)['date'] = '2026-12-11T10:30:00'
# ---------------------------------------------------------------- C8 codici
b = caso('negativo-c8-stato-sconosciuto', OGGI, OG, 'C8', "'in-corso' non è un valore di stato",
         'uno stato che il CodeSystem non ha')
s = strato(mr(b, A_OGGI)['group'][0], ['da-fare'])
s['component'][0]['value']['coding'][0].update(code='in-corso', display='In corso')
b = caso('negativo-c8-stanza-di-altri', STOR, ST, 'C8', "stanza 'centro-sud.2' non comincia con il codice della struttura",
         'una stanza con il codice di un\'altra struttura')
for s in mr(b, 'appuntamenti-stanze/mese/2026-11-01')['group'][0]['stratifier'][0]['stratum']:
    v = s['component'][0]['value']['coding'][0]
    if v['code'] == 'centro-nord.2':
        v['code'] = 'centro-sud.2'
b = caso('negativo-c8-senza-display', OGGI, OG, 'C8', 'manca il display', 'codice del gruppo senza display')
del mr(b, A_OGGI)['group'][0]['code']['coding'][0]['display']
b = caso('negativo-c8-strato-a-zero-tolto', OGGI, OG, 'C8', 'strati mancanti',
         'tolto lo strato «da segnare», che era a zero')
g = mr(b, A_OGGI)['group'][0]
assert strato(g, ['da-segnare'])['population'][0]['count'] == 0
g['stratifier'][0]['stratum'].remove(strato(g, ['da-segnare']))
b = caso('negativo-c8-senza-measure-population', STOR, ST, 'C8',
         'la misura vuole initial-population e measure-population',
         'incassi di un giorno senza la population measure-population')
g = mr(b, 'incassi/giorno/2026-12-09')['group'][0]
g['population'] = [p for p in g['population'] if p['code']['coding'][0]['code'] != 'measure-population']
# ---------------------------------------------------------------- C9 somme
b = caso('negativo-c9-punteggio-cohort', OGGI, OG, 'C9', 'cohort: punteggio 15 diverso dal conteggio 14',
         'punteggio diverso dal conteggio in una misura cohort')
g = mr(b, A_OGGI)['group'][0]
assert g['population'][0]['count'] == 14
g['measureScore']['value'] = 15
b = caso('negativo-c9-occupati-oltre-turno', STOR, ST, 'C9', 'minuti-occupati oltre minuti-turno nella stanza centro-nord.1',
         'minuti occupati oltre i minuti di turno in una stanza')
r = mr(b, 'occupazione-stanze/settimana/2026-11-30')
t, o = r['group'][0], r['group'][1]
so, st_ = strato(o, ['centro-nord.1']), strato(t, ['centro-nord.1'])
diff = st_['measureScore']['value'] + 30 - so['measureScore']['value']
so['measureScore']['value'] += diff
o['measureScore']['value'] += diff
b = caso('negativo-c9-libere-oltre-mezze', OGGI, OG, 'C9', 'mezze-libere (30) oltre mezze-giornate (24)',
         'piu\' mezze giornate libere che mezze giornate')
g = mr(b, 'mezze-prossime/sette-giorni/2026-12-11')['group'][1]
conta(g, 30)
g['measureScore']['value'] = 30
b = caso('negativo-c9-giorno-non-somma-al-periodo', STOR, ST, 'C9', 'fatto: i giorni fanno',
         'un «fatto» in piu\' in un giorno, non nella settimana e nel mese')
g = mr(b, 'appuntamenti/giorno/2026-12-09')['group'][0]
conta(g, g['population'][0]['count'] + 1)
g['measureScore']['value'] += 1
strato(g, ['fatto'])['population'][0]['count'] += 1
b = caso('negativo-c9-turno-e-mezze', STOR, ST, 'C9', 'diverso da quello di minuti-turno',
         'conteggio di minuti-turno piu\' 1 (gruppo e stanza 1): non e\' piu\' mezze - libere')
g = mr(b, 'occupazione-stanze/mese/2026-11-01')['group'][0]
conta(g, g['population'][0]['count'] + 1)
s = strato(g, ['centro-nord.1'])
conta(s, s['population'][0]['count'] + 1)
b = caso('negativo-c9-da-fare-nel-passato', STOR, ST, 'C9', '«da fare» in giorni già passati',
         'ieri un appuntamento «da fare» al posto di un «fatto»')
g = mr(b, 'appuntamenti/giorno/2026-12-10')['group'][0]
assert strato(g, ['fatto'])['population'][0]['count'] > 0
strato(g, ['fatto'])['population'][0]['count'] -= 1
strato(g, ['da-fare'])['population'][0]['count'] += 1
# ---------------------------------------------------------------- C10 numeri
b = caso('negativo-c10-conteggio-negativo', OGGI, OG, 'C10', 'non è un intero >= 0: -1', 'conteggio negativo')
g = mr(b, 'da-confermare/giorno/2026-12-14')['group'][0]
conta(g, -1)
g['measureScore']['value'] = -1
b = caso('negativo-c10-conteggio-decimale', OGGI, OG, 'C10', 'non è un intero >= 0: 9.0',
         'conteggio scritto 9.0 invece di 9')
g = mr(b, 'da-confermare/giorno/2026-12-14')['group'][0]
conta(g, Decimal('9.0'))
g['measureScore']['value'] = Decimal('9.0')
g = mr(STOR, 'incassi/giorno/2026-12-04')['group'][0]
euro = g['measureScore']['value'] + Decimal('0.001')
b = caso('negativo-c10-euro-tre-decimali', STOR, ST, 'C10', 'euro non è un numero con al massimo due decimali: %s' % euro,
         'euro con tre decimali (%s): 684.5 e 460 invece vanno bene' % euro)
mr(b, 'incassi/giorno/2026-12-04')['group'][0]['measureScore']['value'] = euro
b = caso('negativo-c10-minuti-oltre-limite', STOR, ST, 'C10', '5761 oltre il massimo 5760',
         'minuti di una stanza oltre 4 giorni x 1440')
for g in mr(b, 'occupazione-stanze/settimana/2026-12-07')['group']:
    s = strato(g, ['centro-nord.1'])
    d = 4 * 1440 + 1 - s['measureScore']['value']
    s['measureScore']['value'] += d
    g['measureScore']['value'] += d
# ---------------------------------------------------------------- C11 pubblico
caso('negativo-c11-incassi-a-reparto', STOR, dict(ST, livello='reparto'), 'C11',
     'incassi in un pacchetto di livello Reparto',
     'lo storico buono, ma mandato a un pubblico di livello Reparto (il file e\' uguale a quello buono)')
b = caso('negativo-c11-da-confermare-nello-storico', STOR, ST, 'C11', 'misura da-confermare (giorno) non va nel file storico',
         '«da confermare» nel file storico')
v = copy.deepcopy(next(v for v in OGGI['entry'] if v['resource']['resourceType'] == 'MeasureReport'
                       and v['resource']['identifier'][0]['value'].endswith('da-confermare/giorno/2026-12-14')))
v['resource']['date'] = STOR['timestamp']
b['entry'].append(v)
# ---------------------------------------------------------------- C12 testi
for nome_file, nome, messaggio, cosa in (
        ('negativo-c12-email-nel-nome', 'Trappola Fittizia t@esempio.invalid', 'carattere non ammesso U+0040',
         'un\'email (finta) nel nome della struttura'),
        ('negativo-c12-nome-troppo-lungo', 'Centro Nord Poliambulatorio e Diagnostica', 'serve da 1 a 40 caratteri',
         'nome della struttura di 41 caratteri')):
    b = caso(nome_file, OGGI, OG, 'C12', messaggio, cosa)
    b['entry'][0]['resource']['name'] = nome
    for v in b['entry'][1:]:
        for k in ('managingOrganization', 'reporter'):
            if k in v['resource']:
                v['resource'][k]['display'] = nome
assert len('Centro Nord Poliambulatorio e Diagnostica') == 41
# ---------------------------------------------------------------- C13 doppioni
b = caso('negativo-c13-doppione', OGGI, OG, 'C13', 'identificativi ripetuti', 'lo stesso rapporto due volte')
v = copy.deepcopy(next(v for v in b['entry'] if v['resource']['resourceType'] == 'MeasureReport'))
v['fullUrl'] = 'urn:uuid:00000000-0000-5000-8000-000000000001'
b['entry'].append(v)

N.mkdir(exist_ok=True)
for vecchio in N.glob('*.json'):
    vecchio.unlink()
attesi = {}
for nome, (b, a) in casi.items():
    scrivi(N / nome, b)
    attesi[nome] = a
(N / 'attesi.json').write_text(json.dumps(attesi, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
regole = sorted({a['regola'] for a in attesi.values()}, key=lambda r: int(r[1:]))
print('%d negativi, regole: %s' % (len(casi), ' '.join(regole)))
assert regole == ['C%d' % i for i in range(1, 14)], 'manca un negativo per qualche regola'
assert VERSIONE == '1.0.0'
