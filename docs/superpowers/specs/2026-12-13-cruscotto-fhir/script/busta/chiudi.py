"""La busta del cruscotto come la descrive il progetto (10.1-10.5, con A2, A11, B44-B47): la parte che chiude (il PC).
Chiude i pacchetti d'esempio con HPKE (RFC 9180, modo base, DHKEM P-256 + HKDF-SHA256 + AES-256-GCM; info = i byte
dell'intestazione), dopo averli riempiti di spazi fino al multiplo di 4096 byte («oggi») o di 65.536 («storico»);
timbra con ECDSA P-384/SHA-384 (r||s, 96 byte) il testo «intestazione.sigillo»; fa l'elenco firmato con la lista
`file` ({percorso: sha256} di tutti i file dello spazio cruscotto tranne elenco.json) e controlla l'albero come fa un
PC (A2). Prepara anche i casi che la pagina deve rifiutare. Solo chiavi finte, nate qui; dati inventati.
Uso: python3 -I chiudi.py <cartella esempi> <cartella uscita>   (poi: node apri.mjs <cartella uscita> [vettori CFRG])"""
import base64
import copy
import hashlib
import json
import shutil
import sys
from decimal import Decimal
from pathlib import Path

import cryptography
from cryptography.hazmat.primitives import hashes, hpke, serialization
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.primitives.asymmetric.utils import decode_dss_signature, encode_dss_signature

BLOCCO = {'oggi': 4096, 'storico': 65536}       # A11
MASSIMO_PACCHETTO = 2 * 1024 * 1024               # B45: contato prima del riempimento
MASSIMO_INTESTAZIONE = 4096
SUITE = hpke.Suite(hpke.KEM.P256, hpke.KDF.HKDF_SHA256, hpke.AEAD.AES_256_GCM)


def b64u(b):
    return base64.urlsafe_b64encode(b).rstrip(b'=').decode('ascii')


def da_b64u(t):
    return base64.urlsafe_b64decode(t + '=' * (-len(t) % 4))


def testo(x):
    """Buste ed elenchi si scrivono in JSON compatto (solo ASCII: sono base64url)."""
    return json.dumps(x, separators=(',', ':'))


def compatto(x):
    """JSON compatto in UTF-8; i numeri letti come Decimal restano con le loro cifre (684.50 resta 684.50)."""
    def testo(o):
        if isinstance(o, dict):
            return '{' + ','.join(json.dumps(k, ensure_ascii=False) + ':' + testo(v) for k, v in o.items()) + '}'
        if isinstance(o, list):
            return '[' + ','.join(testo(v) for v in o) + ']'
        return str(o) if isinstance(o, Decimal) else json.dumps(o, ensure_ascii=False)
    return testo(x).encode('utf-8')


def spki(chiave_pubblica):
    return chiave_pubblica.public_bytes(serialization.Encoding.DER, serialization.PublicFormat.SubjectPublicKeyInfo)


def impronta(spki_der):
    """B44: SHA-256 dello SPKI DER, primi 100 bit in base32 RFC 4648 (20 caratteri), in gruppi di 4."""
    t = base64.b32encode(hashlib.sha256(spki_der).digest()).decode('ascii')[:20]
    return '-'.join(t[i:i + 4] for i in range(0, 20, 4))


def firma(privata, testo_ascii):
    """ECDSA P-384 con SHA-384; Python da' il DER, la busta vuole r||s di 96 byte (48 + 48, zeri davanti)."""
    r, s = decode_dss_signature(privata.sign(testo_ascii, ec.ECDSA(hashes.SHA384())))
    return r.to_bytes(48, 'big') + s.to_bytes(48, 'big')


def verifica(pubblica, firma96, testo_ascii):
    der = encode_dss_signature(int.from_bytes(firma96[:48], 'big'), int.from_bytes(firma96[48:], 'big'))
    pubblica.verify(der, testo_ascii, ec.ECDSA(hashes.SHA384()))


def riempi(pacchetto, file):
    """A11: spazi in fondo fino al multiplo del blocco; il JSON resta valido. Il limite di 2 MB vale prima."""
    assert len(pacchetto) <= MASSIMO_PACCHETTO, 'pacchetto oltre 2 MB'
    return pacchetto + b' ' * (-len(pacchetto) % BLOCCO[file])


def busta(pacchetto, intestazione, lucchetto, timbro, riempito=True):
    testa = compatto(intestazione)
    assert len(testa) <= MASSIMO_INTESTAZIONE
    chiaro = riempi(pacchetto, intestazione['file']) if riempito else pacchetto
    sigillo = SUITE.encrypt(chiaro, lucchetto, info=testa)        # 65 byte usa-e-getta + cifrato + tag di 16
    t, c = b64u(testa), b64u(sigillo)
    return {'intestazione': t, 'sigillo': c, 'firma': b64u(firma(timbro, (t + '.' + c).encode('ascii')))}


def elenco(contenuto, timbro_gruppo):
    """B46: la firma e' sui byte ASCII del testo base64url di «contenuto», cosi' come e' scritto."""
    testo = b64u(compatto(contenuto))
    return {'contenuto': testo, 'firma': b64u(firma(timbro_gruppo, testo.encode('ascii')))}


def lista_file(cartella):
    """A2: {percorso: sha256 esadecimale minuscolo} di tutti i file dello spazio, tranne elenco.json."""
    return {p.relative_to(cartella).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted(cartella.rglob('*')) if p.is_file() and p.relative_to(cartella).as_posix() != 'elenco.json'}


def albero_uguale(cartella, attesi):
    """Il controllo del PC (A2): l'albero e' uguale alla lista `file` dell'elenco firmato? Restituisce le differenze."""
    visti = lista_file(cartella)
    return sorted(['in piu\': ' + p for p in set(visti) - set(attesi)] + ['manca: ' + p for p in set(attesi) - set(visti)]
                  + ['diverso: ' + p for p in set(visti) & set(attesi) if visti[p] != attesi[p]])


def spazio_finto(S, esempi):
    """Uno spazio cruscotto finto: pagina, .nojekyll, README, fhir/ con le definizioni, kit/."""
    if S.exists():
        shutil.rmtree(S)
    (S / 'fhir').mkdir(parents=True)
    (S / 'kit').mkdir()
    (S / 'index.html').write_text('<!doctype html><title>Cruscotto (pagina finta di prova)</title>\n', encoding='utf-8')
    (S / '.nojekyll').write_bytes(b'')
    (S / 'README.md').write_text('Spazio finto per la prova della busta.\n', encoding='utf-8')
    for f in sorted((esempi / 'definizioni').glob('*.json')):
        shutil.copy(f, S / 'fhir' / f.name)
    (S / 'fhir' / 'index.html').write_text('<!doctype html><title>Definizioni</title>\n', encoding='utf-8')
    (S / 'kit' / 'regole.md').write_text('# Regole C1-C13 (finto)\n', encoding='utf-8')


def main():
    E, U = Path(sys.argv[1]), Path(sys.argv[2])
    U.mkdir(parents=True, exist_ok=True)
    def leggi(nome):
        return json.loads((E / nome).read_text(encoding='utf-8'), parse_float=Decimal)
    oggi_json = leggi('Bundle-centro-nord-direzione-oggi.json')
    oggi, storico = compatto(oggi_json), compatto(leggi('Bundle-centro-nord-direzione-storico.json'))
    assert b'684.50' in storico or b'.50,' in storico or b'.00,' in storico, 'euro con due decimali persi'
    gruppo, gruppo_falso = ec.generate_private_key(ec.SECP384R1()), ec.generate_private_key(ec.SECP384R1())
    nord, sud = ec.generate_private_key(ec.SECP384R1()), ec.generate_private_key(ec.SECP384R1())
    direzione, reparto = ec.generate_private_key(ec.SECP256R1()), ec.generate_private_key(ec.SECP256R1())

    def punto(k):   # 65 byte: 0x04 || X || Y
        return k.public_key().public_bytes(serialization.Encoding.X962, serialization.PublicFormat.UncompressedPoint)

    def scalare(k):  # B47: 32 byte con gli zeri davanti, sempre 43 caratteri
        return k.private_numbers().private_value.to_bytes(32, 'big')

    spazio_finto(U / 'spazio', E)
    contenuto = {
        'formato': 'cruscotto-elenco/1', 'versione': 7, 'creato': '2026-12-11T09:00:00+01:00',
        'gruppo': {'timbro': b64u(spki(gruppo.public_key()))},
        'pubblici': [
            {'codice': 'direzione', 'nome': 'Direzione', 'livello': 'direzione', 'generazione': 1,
             'chiave_pubblica': b64u(punto(direzione))},
            {'codice': 'reparto', 'nome': 'Reparto', 'livello': 'reparto', 'generazione': 1,
             'chiave_pubblica': b64u(punto(reparto))}],
        'strutture': [
            {'codice': 'centro-nord', 'stato': 'in-servizio', 'timbro': b64u(spki(nord.public_key())),
             'dati': 'https://raw.githubusercontent.com/esempio/dati-1/main/centro-nord/', 'pubblici': ['direzione', 'reparto']},
            {'codice': 'centro-sud', 'stato': 'in-prova', 'timbro': b64u(spki(sud.public_key())),
             'dati': 'https://raw.githubusercontent.com/esempio/dati-2/main/centro-sud/', 'pubblici': ['prova']}],
        'file': lista_file(U / 'spazio'),
        'ritmo_oggi_minuti': 30}
    el = elenco(contenuto, gruppo)
    (U / 'spazio' / 'elenco.json').write_text(testo(el), encoding='ascii')
    testa = {'formato': 'cruscotto-busta/1', 'struttura': 'centro-nord', 'pubblico': 'direzione', 'generazione': 1,
             'file': 'oggi', 'creato': '2026-12-11T10:30:40+01:00', 'prossimo': '2026-12-11T11:00:00+01:00',
             'fine_giornata': '2026-12-11T19:30:00+01:00', 'elenco': 7}
    testa_st = {'formato': 'cruscotto-busta/1', 'struttura': 'centro-nord', 'pubblico': 'direzione', 'generazione': 1,
                'file': 'storico', 'creato': '2026-12-11T07:30:05+01:00', 'prossimo': '2026-12-12T07:30:00+01:00',
                'elenco': 7}
    buona = busta(oggi, testa, direzione.public_key(), nord)
    # lo stesso pacchetto con «da confermare» da 9 a 10: la busta deve avere la stessa grandezza (A11)
    dieci_json = copy.deepcopy(oggi_json)
    g = next(v['resource'] for v in dieci_json['entry'] if v['resource']['resourceType'] == 'MeasureReport'
             and '/da-confermare/' in v['resource']['identifier'][0]['value'])['group'][0]
    assert g['population'][0]['count'] == 9 and g['measureScore']['value'] == 9
    g['population'][0]['count'] = g['measureScore']['value'] = 10
    dieci = compatto(dieci_json)

    casi = {'buona': buona, 'dieci': busta(dieci, testa, direzione.public_key(), nord),
            'storico': busta(storico, testa_st, direzione.public_key(), nord)}
    s = bytearray(da_b64u(buona['sigillo'])); s[100] ^= 1                          # un byte del sigillo
    casi['byte-cambiato'] = {**buona, 'sigillo': b64u(bytes(s))}
    t = buona['intestazione']                                                       # un carattere dell'intestazione
    casi['carattere-cambiato'] = {**buona, 'intestazione': t[:10] + ('A' if t[10] != 'A' else 'B') + t[11:]}
    casi['timbro-altra-struttura'] = busta(oggi, testa, direzione.public_key(), sud)
    casi['chiave-altro-pubblico'] = busta(oggi, {**testa, 'pubblico': 'reparto'}, reparto.public_key(), nord)
    casi['lucchetto-altro-pubblico'] = busta(oggi, testa, reparto.public_key(), nord)
    s = bytearray(da_b64u(buona['sigillo'])); s[-1] ^= 1                           # sigillo cambiato e rifirmato
    tt, cc = buona['intestazione'], b64u(bytes(s))
    casi['sigillo-cambiato-rifirmato'] = {'intestazione': tt, 'sigillo': cc, 'firma': b64u(firma(nord, (tt + '.' + cc).encode()))}
    t2 = b64u(compatto({**testa, 'creato': '2026-12-11T10:31:00+01:00'}))         # intestazione cambiata e rifirmata
    casi['intestazione-cambiata-rifirmata'] = {'intestazione': t2, 'sigillo': buona['sigillo'],
                                               'firma': b64u(firma(nord, (t2 + '.' + buona['sigillo']).encode()))}
    casi['senza-riempimento'] = busta(oggi, testa, direzione.public_key(), nord, riempito=False)
    for nome, b in casi.items():
        (U / ('busta-%s.json' % nome)).write_text(testo(b), encoding='ascii')
    (U / 'elenco.json').write_text(testo(el), encoding='ascii')
    (U / 'elenco-firmato-da-altri.json').write_text(testo(elenco(contenuto, gruppo_falso)), encoding='ascii')
    x = bytearray(da_b64u(el['contenuto'])); x[30] ^= 1
    (U / 'elenco-cambiato.json').write_text(testo({**el, 'contenuto': b64u(bytes(x))}), encoding='ascii')
    vecchio = dict(contenuto, pagina=[hashlib.sha256(b'<!doctype html>').hexdigest()]); del vecchio['file']
    (U / 'elenco-con-pagina.json').write_text(testo(elenco(vecchio, gruppo)), encoding='ascii')
    collegamenti = {'direzione': '#p=direzione.1&k=' + b64u(scalare(direzione)),
                    'reparto': '#p=reparto.1&k=' + b64u(scalare(reparto))}
    prova = {'timbro_gruppo_meta': b64u(spki(gruppo.public_key())), 'collegamenti': collegamenti,
             'impronte_python': {'gruppo': impronta(spki(gruppo.public_key())),
                                 'centro-nord': impronta(spki(nord.public_key())),
                                 'centro-sud': impronta(spki(sud.public_key()))},
             'sha256': {'buona': hashlib.sha256(oggi).hexdigest(), 'dieci': hashlib.sha256(dieci).hexdigest(),
                        'storico': hashlib.sha256(storico).hexdigest()},
             'cryptography': cryptography.__version__}
    (U / 'prova.json').write_text(json.dumps(prova, indent=1), encoding='ascii')

    # ---------------------------------------------------------------- controlli dal lato Python
    righe = ['cryptography %s' % cryptography.__version__]

    def ok(cond, msg):
        assert cond, msg
        righe.append('ok  ' + msg)
    for nome, pac, file in (('buona', oggi, 'oggi'), ('dieci', dieci, 'oggi'), ('storico', storico, 'storico')):
        sig = da_b64u(casi[nome]['sigillo'])
        chiaro = SUITE.decrypt(sig, direzione, info=da_b64u(casi[nome]['intestazione']))
        verifica(nord.public_key(), da_b64u(casi[nome]['firma']),
                 (casi[nome]['intestazione'] + '.' + casi[nome]['sigillo']).encode())
        ok(len(chiaro) % BLOCCO[file] == 0 and chiaro.rstrip(b' ') == pac and len(sig) == 65 + len(chiaro) + 16,
           'busta %-8s pacchetto %7d byte, riempito %7d (%d x %d), sigillo %7d, busta %7d byte' % (
               nome, len(pac), len(chiaro), len(chiaro) // BLOCCO[file], BLOCCO[file], len(sig),
               len(testo(casi[nome]))))
    ok(len(oggi) != len(dieci) and len(testo(casi['buona'])) == len(testo(casi['dieci'])),
       'da 9 a 10: pacchetto %d -> %d byte, busta uguale: %d byte' % (len(oggi), len(dieci), len(testo(casi['dieci']))))
    try:
        SUITE.decrypt(da_b64u(buona['sigillo']), direzione, info=json.dumps(testa).encode())   # stessi dati, JSON diverso
        raise SystemExit('ERRORE: info diversa ma il sigillo si apre')
    except SystemExit:
        raise
    except Exception as ex:
        ok(True, 'intestazione riscritta in un altro JSON come info: il sigillo non si apre (%s)' % type(ex).__name__)
    ok(len(collegamenti['direzione'].split('k=')[1]) == 43, 'k= di 43 caratteri')
    ok(albero_uguale(U / 'spazio', contenuto['file']) == [], 'albero dello spazio uguale alla lista file (%d file)'
       % len(contenuto['file']))
    (U / 'spazio' / 'sw.js').write_text('// finto\n', encoding='utf-8')
    ok(albero_uguale(U / 'spazio', contenuto['file']) == ['in piu\': sw.js'], 'file in piu\' (sw.js): allarme')
    (U / 'spazio' / 'sw.js').unlink()
    (U / 'spazio' / 'index.html').write_text('<!doctype html><title>pagina falsa</title>\n', encoding='utf-8')
    ok(albero_uguale(U / 'spazio', contenuto['file']) == ['diverso: index.html'], 'pagina cambiata: allarme')
    (U / 'spazio' / 'fhir' / 'index.html').unlink()
    ok(albero_uguale(U / 'spazio', contenuto['file']) == ['diverso: index.html', 'manca: fhir/index.html'],
       'un file in meno: allarme')
    spazio_finto(U / 'spazio', E)                       # lo spazio torna com'era
    ok(albero_uguale(U / 'spazio', contenuto['file']) == [], 'spazio rifatto: di nuovo uguale alla lista file')
    righe.append('impronte %s' % prova['impronte_python'])
    righe.append('intestazione oggi %d byte, elenco %d byte' % (len(da_b64u(buona['intestazione'])), len(testo(el))))
    print('\n'.join(righe))


if __name__ == '__main__':
    main()
