# Legge ogni file con la libreria fhir.resources (modelli R4 4.0.1 nella 6.4.0) e dice se lo accetta o lo rifiuta.
# Serve a mostrare che la libreria legge soltanto: non conosce i nostri profili e le nostre regole (B39).
# Uso: python -I leggi_fhir_resources.py <file.json> ...
import json
import sys

import fhir.resources
from fhir.resources import get_fhir_model_class

print('fhir.resources', fhir.resources.__version__, '- FHIR', fhir.resources.__fhir_version__)
letti = rifiutati = 0
for nome in sys.argv[1:]:
    dati = json.load(open(nome, encoding='utf-8'))
    try:
        get_fhir_model_class(dati['resourceType']).parse_obj(dati)
        letti += 1
        print('letto     ', nome.replace('\\', '/').rsplit('/', 1)[-1])
    except Exception as errore:      # la libreria spiega cosa non va
        rifiutati += 1
        print('RIFIUTATO ', nome.replace('\\', '/').rsplit('/', 1)[-1], '·', str(errore).replace('\n', ' | ')[:300])
print('letti %d, rifiutati %d' % (letti, rifiutati))
