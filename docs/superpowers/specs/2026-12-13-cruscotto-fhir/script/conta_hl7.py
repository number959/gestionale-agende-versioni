"""Conta errori, avvisi e note dell'uscita -output del validatore HL7 (un Bundle di OperationOutcome o uno solo):
per file e per tipo di messaggio (numeri, indirizzi e testi fra apici tolti).
Con negativi/attesi.json dice anche, per ogni negativo, se il validatore lo prende (almeno un errore) e con quali errori.
Uso: python3 -I conta_hl7.py <uscita .json> [attesi.json]"""
import collections
import json
import re
import sys


def esiti(path):
    d = json.load(open(path, encoding='utf-8'))
    oos = [e['resource'] for e in d['entry']] if d['resourceType'] == 'Bundle' else [d]
    for oo in oos:
        nome = next((x.get('valueString') for x in oo.get('extension', []) if x['url'].endswith('operationoutcome-file')),
                    '?')
        yield nome.replace('\\', '/').split('/')[-1], oo.get('issue', [])


def testo(i):
    return i.get('details', {}).get('text', i.get('diagnostics', ''))


def tipo(msg):
    m = re.sub(r"'[^']*'", "'…'", msg)
    m = re.sub(r'https?://\S+', 'URL', m)
    m = re.sub(r'\d+', 'N', m)
    return m[:160]


def errore(i):
    return i['severity'] in ('error', 'fatal')


if __name__ == '__main__':
    tot, tipi, per_file = collections.Counter(), collections.Counter(), {}
    for f, issues in esiti(sys.argv[1]):
        per_file[f] = issues
        tot.update('error' if errore(i) else i['severity'] for i in issues)
        tipi.update(('error' if errore(i) else i['severity'], tipo(testo(i))) for i in issues)
    for f, issues in per_file.items():
        c = collections.Counter('error' if errore(i) else i['severity'] for i in issues)
        print('%-52s errori %3d  avvisi %3d  note %3d' % (f, c['error'], c['warning'], c['information']))
    print('TOTALE: %d file, %d errori, %d avvisi, %d note' % (len(per_file), tot['error'], tot['warning'],
                                                                tot['information']))
    print('--- tipi (gravita\', quante volte, messaggio)')
    for (sev, t), n in sorted(tipi.items(), key=lambda x: (x[0][0], -x[1])):
        print('%-12s %5d  %s' % (sev, n, t))
    if len(sys.argv) > 2:
        attesi = json.load(open(sys.argv[2], encoding='utf-8'))
        print('\n--- negativi: li prende il validatore? (almeno un errore)')
        presi, per_regola = [], collections.defaultdict(lambda: [0, 0])
        for nome, a in sorted(attesi.items(), key=lambda x: (int(x[1]['regola'][1:]), x[0])):
            err = [i for i in per_file.get(nome, []) if errore(i)]
            per_regola[a['regola']][0] += 1
            if err:
                presi.append((nome, len(err)))
                per_regola[a['regola']][1] += 1
            print('%-4s %-46s %-3s errori %d%s' % (a['regola'], nome, 'si' if err else 'no', len(err),
                                                  ''.join('\n        · ' + testo(i)[:200] for i in err)))
        print('\nil validatore prende %d negativi su %d (%d errori in tutto)' % (
            len(presi), len(attesi), sum(n for _, n in presi)))
        print('per regola (presi / negativi): ' + ', '.join(
            '%s %d/%d' % (r, v[1], v[0]) for r, v in sorted(per_regola.items(), key=lambda x: int(x[0][1:]))))
        print('non li prende: ' + ', '.join(sorted(set(attesi) - {n for n, _ in presi})))
