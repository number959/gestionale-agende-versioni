"""Le grandezze di 11.2 con il riempimento di A11: per «oggi» e «storico» il file d'esempio, il pacchetto in JSON
compatto, il pacchetto riempito (multiplo di 4096 o 65.536 byte) e la busta vera (HPKE + timbro, JSON compatto),
con le funzioni di busta/chiudi.py. In piu' una stima dello storico con 10 e 20 stanze, copiando gli strati della
stanza 1 (solo per la grandezza: le somme non tornano). Solo dati inventati.
Uso: python3 -I grandezze.py <cartella esempi>   (serve cryptography)"""
import copy
import json
import sys
from decimal import Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / 'busta'))   # con -I la cartella non e' nel percorso
from chiudi import BLOCCO, busta, compatto, riempi, testo          # noqa: E402
from cryptography.hazmat.primitives.asymmetric import ec            # noqa: E402

LETTURA, TIMBRO = ec.generate_private_key(ec.SECP256R1()), ec.generate_private_key(ec.SECP384R1())


def misura(pacchetto, file, struttura='centro-nord'):
    testa = {'formato': 'cruscotto-busta/1', 'struttura': struttura, 'pubblico': 'direzione', 'generazione': 1,
             'file': file, 'creato': '2026-12-11T10:30:40+01:00', 'prossimo': '2026-12-11T11:00:00+01:00',
             'fine_giornata': '2026-12-11T19:30:00+01:00', 'elenco': 7}
    if file == 'storico':
        del testa['fine_giornata']
    return len(riempi(pacchetto, file)), len(testo(busta(pacchetto, testa, LETTURA.public_key(), TIMBRO)))


def con_stanze(b, n):
    """Copia gli strati della stanza 1 fino ad avere n stanze."""
    b = copy.deepcopy(b)
    aggiunti = 0
    for e in b['entry']:
        for g in e['resource'].get('group', []):
            for d in g.get('stratifier', []):
                nuovi = []
                for st in d['stratum']:
                    cod = [c['value']['coding'][0] for c in st['component']
                           if c['value']['coding'][0]['system'].endswith('/CodeSystem/stanza')]
                    if cod and cod[0]['code'].endswith('.1'):
                        for k in range(3, n + 1):
                            x = copy.deepcopy(st)
                            for c in x['component']:
                                cc = c['value']['coding'][0]
                                if cc['system'].endswith('/CodeSystem/stanza'):
                                    cc['code'], cc['display'] = cc['code'][:-2] + '.%d' % k, 'Ambulatorio %d' % k
                            nuovi.append(x)
                d['stratum'] += nuovi
                aggiunti += len(nuovi)
    return b, aggiunti


def riga(nome, n_file, p, file, struttura='centro-nord'):
    r, bu = misura(p, file, struttura)
    return '%-42s %9s %9d %9d (%2d x %5d) %9d' % (nome, n_file, len(p), r, r // BLOCCO[file], BLOCCO[file], bu)


def main():
    E = Path(sys.argv[1])
    print('%-42s %9s %9s %24s %9s' % ('', 'file', 'compatto', 'riempito', 'busta'))
    for nome, file, struttura in [('Bundle-centro-nord-direzione-oggi.json', 'oggi', 'centro-nord'),
                                  ('Bundle-centro-sud-prova-oggi.json', 'oggi', 'centro-sud'),
                                  ('Bundle-centro-nord-direzione-storico.json', 'storico', 'centro-nord')]:
        grezzo = (E / nome).read_bytes()
        b = json.loads(grezzo, parse_float=Decimal)
        p = compatto(b)
        assert json.loads(p, parse_float=Decimal) == b
        print(riga(nome, len(grezzo), p, file, struttura))
        if file == 'storico':
            for n in (10, 20):
                b2, agg = con_stanze(b, n)
                print(riga('  stima con %d stanze (+%d strati)' % (n, agg), '-', compatto(b2), file))
    print('(byte; «riempito» e «busta» con A11; la busta e\' JSON compatto con intestazione, sigillo e firma)')


main()
