#!/bin/sh
# Rifa' gli esempi e tutte le prove, e scrive i risultati in esiti/ (un file per prova).
# Variabili (con il valore di partenza):
#   PY          python con cryptography 51.0.1, per busta e grandezze            [python3]
#   PY50        python con cryptography 50.0.1, per rifare la busta con la 50    [vuoto: salta]
#   PYFHIR      python con fhir.resources 6.4.0                                  [vuoto: salta]
#   CFRG        test-vectors.json del CFRG (RFC 9180)                            [vuoto: salta i vettori]
#   VALIDATORE  la cartella del validatore HL7 (vedi valida_hl7.sh)
# Uso: sh script/prove.sh   (si puo' lanciare da qualsiasi cartella)
F=$(cd "$(dirname "$0")/.." && pwd); cd "$F" || exit 2
PY=${PY:-python3}
T=$(mktemp -d)
trap 'rm -rf "$T"' EXIT
testa() { echo "# $1"; echo "# $(date '+%Y-%m-%d %H:%M') - comando: $2"; echo; }
male() { echo "!! uscito con codice $1"; }

python3 -I script/crea_esempi.py esempi || exit 1
python3 -I script/crea_negativi.py esempi || exit 1

{ testa 'validatore HL7 sui buoni: 2 CodeSystem, 9 Measure, 4 StructureDefinition, 3 Bundle' \
        'sh script/valida_hl7.sh <uscita> esempi/definizioni/*.json esempi/Bundle-*.json'
  sh script/valida_hl7.sh "$T/buoni.json" esempi/definizioni/*.json esempi/Bundle-*.json > "$T/buoni.log" 2>&1 || male $?
  grep -m1 "FHIR Validation tool" "$T/buoni.log"
  python3 -I script/conta_hl7.py "$T/buoni.json"
  echo; echo; testa 'variante: i 3 Bundle con -language it (le note sui display in inglese spariscono)' \
                   'sh script/valida_hl7.sh <uscita> -language it esempi/Bundle-*.json'
  sh script/valida_hl7.sh "$T/buoni-it.json" -language it esempi/Bundle-*.json > "$T/buoni-it.log" 2>&1 || male $?
  python3 -I script/conta_hl7.py "$T/buoni-it.json"; } > esiti/validatore-buoni.txt

{ testa 'validatore HL7 sui negativi (esempi/negativi, con attesi.json)' \
        'sh script/valida_hl7.sh <uscita> esempi/negativi/negativo-*.json'
  sh script/valida_hl7.sh "$T/negativi.json" esempi/negativi/negativo-*.json > "$T/negativi.log" 2>&1 || male $?
  grep -m1 "FHIR Validation tool" "$T/negativi.log"
  python3 -I script/conta_hl7.py "$T/negativi.json" esempi/negativi/attesi.json; } > esiti/validatore-negativi.txt

{ testa 'controllo di riferimento C1-C13 (controlla.py): vettori, buoni e negativi' \
        'python3 -I script/controlla.py --tutti esempi'
  python3 -I script/controlla.py --tutti esempi || male $?; } > esiti/controlla.txt

{ testa 'busta: chiude in Python (cryptography), apre in Node (WebCrypto), vettori CFRG' \
        'python -I script/busta/chiudi.py esempi <cartella>; node script/busta/apri.mjs <cartella> [CFRG]'
  echo "node $(node --version)"
  if [ -n "$CFRG" ]; then echo "vettori CFRG: $(basename "$CFRG"), sha256 $(sha256sum "$CFRG" | cut -c1-64)"; fi
  for P in "$PY" ${PY50:+"$PY50"}; do
    echo; echo "== chiude con cryptography $("$P" -I -c 'import cryptography; print(cryptography.__version__)'): python -I script/busta/chiudi.py"
    rm -rf "$T/busta"
    "$P" -I script/busta/chiudi.py esempi "$T/busta" || male $?
    echo; echo "== apre: node script/busta/apri.mjs"
    node script/busta/apri.mjs "$T/busta" ${CFRG:+"$CFRG"} || male $?
  done; } > esiti/busta.txt

{ testa 'grandezze di oggi e storico (compatto, riempito, busta) e stima con 10 e 20 stanze' \
        'python -I script/grandezze.py esempi'
  "$PY" -I script/grandezze.py esempi || male $?; } > esiti/grandezze.txt

if [ -n "$PYFHIR" ]; then
  { testa 'fhir.resources: legge i file (non conosce i nostri profili e le nostre regole)' \
          'python -I script/leggi_fhir_resources.py <definizioni, buoni, negativi>'
    "$PYFHIR" -I script/leggi_fhir_resources.py esempi/definizioni/*.json esempi/Bundle-*.json \
      esempi/negativi/negativo-*.json || male $?; } > esiti/fhir-resources.txt
fi
rm -rf script/__pycache__ script/busta/__pycache__
grep -l '^!! uscito' esiti/*.txt && echo "qualche prova e' uscita male: vedi i file qui sopra"
echo "prove finite: risultati in $F/esiti"
