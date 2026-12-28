#!/bin/sh
# Lancia il validatore HL7 7.0.10 sugli esempi, con le definizioni del progetto (esempi/definizioni).
# Sempre FHIR 4.0.1 e senza server di terminologia (-tx n/a).
# Uso: valida_hl7.sh <uscita .json> [opzioni del validatore, es. -language it] <file da validare> [altri file]
# Poi: python3 -I conta_hl7.py <uscita .json>   (errori, avvisi e note, per file e per tipo)
# Il validatore (bin/validator_cli.jar, home/ con i pacchetti, tmp/) sta in $VALIDATORE;
# se manca, nella cartella validatore/ tre livelli sopra questo script (cruscotto/validatore).
F=$(cd "$(dirname "$0")/.." && pwd)
V=${VALIDATORE:-$(cd "$F/../../validatore" 2>/dev/null && pwd)}
[ -f "$V/bin/validator_cli.jar" ] || { echo "validatore non trovato: imposta VALIDATORE" >&2; exit 2; }
[ $# -ge 2 ] || { echo "uso: valida_hl7.sh <uscita .json> <file...>" >&2; exit 2; }
OUT=$(cd "$(dirname "$1")" && pwd)/$(basename "$1"); shift
# i file diventano percorsi assoluti (il validatore parte da $V/tmp); le opzioni, come -language it, restano come sono
for x in "$@"; do [ -e "$x" ] && x="$(cd "$(dirname "$x")" && pwd)/$(basename "$x")"; set -- "$@" "$x"; shift; done
cd "$V/tmp" || exit 2
exec java -Xmx4g -Duser.home="$V/home" -Djava.io.tmpdir="$V/tmp" -jar "$V/bin/validator_cli.jar" \
  -version 4.0.1 -tx n/a -ig "$F/esempi/definizioni" -output "$OUT" "$@"
