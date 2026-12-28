# -*- coding: utf-8 -*-
"""Tutte le prove automatiche di questa cartella, una dopo l'altra, con il
riepilogo alla fine. Va su Windows e su Linux, con il Python da cui si lancia
(quello con le librerie del programma; per il browser anche Playwright):

    python strumenti/tutte_le_prove.py                     prove senza browser
    python strumenti/tutte_le_prove.py --browser URL       anche quelle nel browser
    python strumenti/tutte_le_prove.py --solo prove_17,campagna
    python strumenti/tutte_le_prove.py --browser URL --solo-browser   solo quelle nel browser

Le prove nel browser girano su un gestionale di prova gia' avviato con i dati
finti (per esempio: python strumenti/demo.py --porta 5001), MAI su quello
vero: salvano pazienti e prenotazioni. prove_16_browser.py cambia l'indirizzo
degli aggiornamenti del gestionale su cui gira, per questo va per ultima.

Una prova e' andata se esce senza errori e la sua riga finale lo dice
(«0 da sistemare», «N prove nel browser, N superate», «N / N», «Nessun
guasto»): alcune delle prove piu' vecchie escono con 0 anche quando qualcosa
non va, per questo si guarda la riga finale. I registri restano in una
cartella temporanea, detta alla fine. Ogni giro ha la sua cartella per i file
temporanei: le due versioni si possono provare anche nello stesso momento."""
import argparse
import os
import re
import subprocess
import sys
import tempfile
import time

QUI = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

SENZA_BROWSER = ['prove_indirizzi.py', 'prove_accessi.py', 'prove_canarino.py', 'prove_pagine.py', 'prove_mattoni.py', 'prove_senza_menu.py', 'prove_menu.py', 'prove_confini.py', 'prove_agganci.py', 'prove_domande.py', 'prove_live_json.py', 'prove_dati_prova.py', 'prove_prova.py', 'prove.py', 'prove2.py', 'prove100.py', 'prove200.py', 'prove_14.py', 'prove_143.py',
                 'prove_145.py', 'prove_146.py', 'prove_anagrafiche.py', 'prove_funzioni.py', 'prove_guida.py',
                 'prove_personalizzazione.py', 'prove_15.py', 'prove_16.py', 'prove_17.py', 'prove_18.py',
                 'prove_19.py', 'prove_191.py', 'prove_110.py', 'prove_autoriparazione.py', 'prove_111.py', 'prove_111_importa.py', 'prove_111_turni.py',
                 'prove_112.py', 'prove_112_excel.py', 'prove_report_sale.py', 'prove_cerca_dati_veri.py',
                 'prove_tariffari.py', 'prove_cruscotto_online.py', 'prove_cruscotto_invio.py', 'campagna.py']
# in quest'ordine: prima quelle che non cambiano niente, per ultima quella che cambia l'indirizzo degli aggiornamenti
NEL_BROWSER = ['prove_guida_browser.py', 'prove_sicurezza_browser.py', 'prove_mattoni_browser.py', 'prove_animazioni.py', 'prove_icone_animate.py',
               'prove_tendine_browser.py', 'prove_cornice_browser.py', 'prove_avvisi_browser.py', 'prove_15_browser.py', 'prove_17_browser.py', 'prove_18_browser.py',
               'prove_19_browser.py', 'prove_191_browser.py', 'prove_110_browser.py', 'prove_112_browser.py',
               'prove_tariffari_browser.py', 'prove_domande_browser.py', 'prove_accessi_browser.py', 'prove_report_sale_browser.py',
               'prove_cruscotto_online_browser.py',
               'prove_16_browser.py']
# Gli aiuti che le raccolte importano: non scrivono la riga finale e non si lanciano da soli. Ogni altro prove*.py della
# cartella, e ogni file che scrive la riga finale di una raccolta, sta in SENZA_BROWSER o in NEL_BROWSER (revisione
# dell'unione con l'accesso dagli altri PC: una riga persa risolvendo un conflitto qui non la vedeva nessuno, e le prove
# restavano tutte verdi). Lo controllano fuori_elenco(), qui all'inizio di ogni giro completo, e prove_mattoni.py.
AIUTI = ['prove_cornice.py', 'prove_dove.py', 'prove_gemelli.py', 'prove_messaggi.py', 'prove_pdf.py']
# le righe finali che giudica() sa leggere, come le scrivono le raccolte («N / M» anche con print(n, '/', m))
RIGA_FINALE = re.compile(r"da sistemare|prove nel browser, |'%d / %d'|'/', len\(|Nessun guasto")


def senza_porta_vera(nome):
    """Una raccolta nel browser che legge l'indirizzo lo prende solo da aiuti_browser.indirizzo_di_prova(sys.argv), che si ferma
    senza indirizzo o con la porta 5000: fino alla tappa 1 della base, lanciate senza argomento, andavano sulla 5000,
    cioè sul programma vero, e ci salvavano dati."""
    with open(os.path.join(QUI, nome), encoding='utf-8') as f:
        testo = f.read()
    if re.search(r"['\"]https?://[^'\"]*:5000", testo):
        return False
    # chi non legge l'indirizzo (prove_mattoni_browser.py avvia da sé il catalogo su una porta libera) va bene così
    return 'indirizzo_di_prova(sys.argv)' in testo or not re.search(r'sys\.argv\[1', testo)


def fuori_elenco(cartella=QUI, senza_browser=None, nel_browser=None, aiuti=None):
    """Quello che non torna fra i file di prova della cartella e i tre elenchi qui sopra (vuoto se tutto torna): una
    raccolta che nessun elenco lancia (ogni prove*.py che non è un aiuto, e ogni .py che scrive la riga finale di una
    raccolta), un aiuto che scrive la riga finale, un nome in due elenchi, un nome lanciato che non scrive la riga finale
    (giudica() non lo saprebbe leggere), un aiuto che non c'è. I nomi dei due elenchi che mancano nella cartella vanno
    bene: NEL_BROWSER ha anche le prove della sola animata."""
    senza_browser = SENZA_BROWSER if senza_browser is None else senza_browser
    nel_browser = NEL_BROWSER if nel_browser is None else nel_browser
    aiuti = AIUTI if aiuti is None else aiuti
    problemi = []
    tutti = list(senza_browser) + list(nel_browser) + list(aiuti)
    for n in sorted({x for x in tutti if tutti.count(x) > 1}):
        problemi.append('%s è scritto in più di un elenco' % n)
    lanciati = set(senza_browser) | set(nel_browser)
    for n in sorted(os.listdir(cartella)):
        percorso = os.path.join(cartella, n)
        if not n.endswith('.py') or not os.path.isfile(percorso):
            continue
        with open(percorso, encoding='utf-8', errors='replace') as f:
            riga_finale = bool(RIGA_FINALE.search(f.read()))
        if n in aiuti:
            if riga_finale:
                problemi.append('%s è fra gli aiuti, ma scrive la riga finale di una raccolta' % n)
        elif n in lanciati:
            if not riga_finale:
                problemi.append('%s si lancia, ma non scrive la riga finale di una raccolta' % n)
        elif n.startswith('prove') or riga_finale:
            problemi.append('%s non è in SENZA_BROWSER né in NEL_BROWSER (né fra gli AIUTI): non si lancerebbe mai' % n)
    for n in aiuti:
        if not os.path.exists(os.path.join(cartella, n)):
            problemi.append('%s è fra gli aiuti, ma nella cartella non c\'è' % n)
    return problemi


def giudica(nome, codice, uscita):
    """(andata, riga da mostrare) dalla riga finale della prova e dal codice d'uscita."""
    righe = [r.strip() for r in uscita.splitlines() if r.strip()]
    if nome == 'campagna.py':
        casi = next((r for r in righe if r.startswith('totale casi eseguiti')), '')
        casi = ' '.join(casi.split()[-1:]) + ' casi' if casi else ''
        if 'Nessun guasto' in uscita and 'raggiunte' not in uscita:
            nota = ' (tempo finito prima di tutti i casi)' if 'budget di tempo esaurito' in uscita else ''
            return codice == 0, ('%s, nessun guasto%s' % (casi, nota)).strip(', ')
        guasti = next((r for r in righe if 'cause distinte di guasto' in r), 'guasti trovati')
        return False, ('%s, %s' % (casi, guasti.rstrip(':'))).strip(', ')
    for r in reversed(righe):
        m = re.match(r'^(\d+) prove(?: totali)?, (?:\d+ superate, )?(\d+) da sistemare$', r)
        if m:
            return codice == 0 and m.group(2) == '0', r
        m = re.match(r'^(\d+) prove nel browser, (\d+) superate$', r)
        if m:
            return codice == 0 and m.group(1) == m.group(2), r
        m = re.match(r'^(\d+) / (\d+)$', r)
        if m:
            return codice == 0 and m.group(1) == m.group(2), '%s / %s prove' % (m.group(1), m.group(2))
    return False, 'nessun riepilogo (uscita %s): %s' % (codice, righe[-1][:120] if righe else 'nessun testo')


def main():
    try:
        sys.stdout.reconfigure(errors='replace')
    except AttributeError:
        pass
    p = argparse.ArgumentParser(description='Tutte le prove automatiche, con il riepilogo.')
    p.add_argument('--browser', metavar='URL', help='anche le prove nel browser, su questo gestionale DI PROVA')
    p.add_argument('--solo', metavar='NOMI', help='solo queste prove, separate da virgole (anche senza .py)')
    p.add_argument('--solo-browser', action='store_true',
                   help='solo le prove nel browser (con --browser), per chi ha gia\' fatto le altre')
    p.add_argument('--limite', type=int, default=1800, help='secondi al massimo per una prova (predefinito 1800)')
    a = p.parse_args()

    if a.solo_browser and not a.browser:
        print('--solo-browser vuole anche --browser URL')
        return 2
    if a.browser and re.search(r':5000(?:/|$)', a.browser.strip()):
        print('La porta 5000 è quella del programma vero: le prove nel browser salvano dati e vanno solo su un '
              'gestionale di prova (python strumenti/demo.py --porta 5001).')
        return 2
    elenco = [] if a.solo_browser else [(n, []) for n in SENZA_BROWSER]
    if a.browser:
        elenco += [(n, [a.browser.rstrip('/')]) for n in NEL_BROWSER]
    elenco = [(n, x) for n, x in elenco if os.path.exists(os.path.join(QUI, n))]
    if a.solo:
        voluti = {s.strip() if s.strip().endswith('.py') else s.strip() + '.py' for s in a.solo.split(',') if s.strip()}
        sconosciuti = voluti - {n for n, _ in elenco}
        if sconosciuti:
            print('Prove sconosciute in questa cartella%s: %s' % (
                '' if a.browser else ' (per quelle nel browser serve --browser URL)', ', '.join(sorted(sconosciuti))))
            return 2
        elenco = [(n, x) for n, x in elenco if n in voluti]

    giro = tempfile.mkdtemp(prefix='gestionale-prove-%s-' % os.path.basename(QUI))
    temporanei = os.path.join(giro, 'temporanei')
    os.makedirs(temporanei)
    ambiente = dict(os.environ, TMPDIR=temporanei, TEMP=temporanei, TMP=temporanei,
                    PYTHONIOENCODING='utf-8', PYTHONUTF8='1',
                    GESTIONALE_PROVE_RIGIDE=os.environ.get('GESTIONALE_PROVE_RIGIDE', '1'))
    print('Prove di %s con Python %s (registri in %s)\n' % (QUI, sys.version.split()[0], giro), flush=True)
    risultati = []
    inizio_tutto = time.monotonic()
    if not a.solo:
        # prima di tutto: ogni raccolta della cartella è in un elenco (altrimenti non si lancerebbe, senza dirlo)
        problemi = fuori_elenco()
        if problemi:                        # conta solo se non torna: «N prove lanciate» resta il numero delle raccolte
            risultati.append((False, 'elenco delle raccolte'))
        print('%s %-28s     0 s  %s' % ('KO' if problemi else 'OK', 'elenco delle raccolte',
                                       '; '.join(problemi) if problemi else 'ogni raccolta della cartella si lancia'),
              flush=True)
    for nome, argomenti in elenco:
        inizio = time.monotonic()
        registro = os.path.join(giro, nome.replace('.py', '.log'))
        if argomenti and not senza_porta_vera(nome):
            risultati.append((False, nome))
            print('KO %-28s     0 s  non prende l\'indirizzo da aiuti_browser.indirizzo_di_prova (che rifiuta la '
                  'porta 5000): non lanciata' % nome, flush=True)
            continue
        try:
            r = subprocess.run([sys.executable, nome] + argomenti, cwd=QUI, env=ambiente, timeout=a.limite,
                               stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
            codice, uscita = r.returncode, r.stdout.decode('utf-8', 'replace')
        except subprocess.TimeoutExpired as e:
            codice, uscita = 'tempo scaduto', (e.stdout or b'').decode('utf-8', 'replace')
        with open(registro, 'w', encoding='utf-8') as f:
            f.write(uscita)
        andata, riga = giudica(nome, codice if codice != 'tempo scaduto' else -1, uscita)
        if codice == 'tempo scaduto':
            andata, riga = False, 'oltre %d secondi, fermata' % a.limite
        secondi = time.monotonic() - inizio
        risultati.append((andata, nome))
        print('%s %-28s %5.0f s  %s' % ('OK' if andata else 'KO', nome, secondi, riga), flush=True)
    rotte = [n for ok, n in risultati if not ok]
    print('\n%d prove lanciate in %.0f s: %s' % (len(risultati), time.monotonic() - inizio_tutto,
                                                'tutte andate.' if not rotte else 'da guardare ' + ', '.join(rotte)))
    if rotte:
        print('I registri delle prove sono in %s' % giro)
    return 1 if rotte else 0


if __name__ == '__main__':
    sys.exit(main())
