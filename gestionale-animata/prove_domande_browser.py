# -*- coding: utf-8 -*-
"""Le domande nella pagina, nel browser (tappa 3 della base, 28/11/2026), sul gestionale di prova di strumenti/demo.py:

    python strumenti/demo.py --porta 5001
    python prove_domande_browser.py http://127.0.0.1:5001

Fino alla 1.12 le domande «Eliminare…?» erano le finestrelle del browser (confirm). Dalla tappa 3 sono nella pagina:
una sola finestra (<dialog id="domanda">, _domanda.html) e un solo controllo (static/domande.js).

L'elenco delle domande la prova lo prende dal codice: ogni data-conferma dei modelli (templates/*.html; per scheda.html
i sette testi di anagrafiche.py) e le due chiedi() di static/turni.js. Alla fine ognuna deve essere stata fatta qui, con
un «Sì» che ha cambiato davvero i dati. Per ognuna, sui dati di prova, su qualcosa che la prova prepara da sé (una cosa
da fare, un appuntamento lontano, un medico, una copia del database…) così i dati di prova restano come erano:
- il clic sul bottone non manda niente e apre la domanda con il testo di sempre (data-conferma), il sì con il suo verbo
  (data-conferma-si) e il no «No, torna indietro», con il fuoco sul no;
- «No, torna indietro» ed Esc non mandano niente, chiudono la domanda, rimettono il fuoco sul bottone, e il dato è
  ancora com'era (lo si chiede al programma);
- con il sì parte una richiesta sola, all'indirizzo del modulo, con gli stessi campi che il browser manderebbe premendo
  quel bottone (anche il suo nome e valore: «Elimina» di un appuntamento resta azione=elimina, non diventa «Salva»)
  più risposta=si; la pagina dopo ha il messaggio di sempre, verde e senza «Non è stato cambiato niente», e il dato è
  cambiato (cancellato, annullato, spostato, importato, rimesso…);
- in un modulo fermato dalla prova dopo il sì (un invio che non cambia pagina) il segno non resta e un altro clic chiede
  di nuovo;
- con un modulo «solo guardare» (data-solo-guardare) nessuna domanda;
- la domanda sta nello schermo e niente la copre, a 1366×657, 1024, 683 e 390 px;
- con la domanda aperta i tasti rapidi (frecce, G, E, D, N, T, ?) non fanno niente;
- Tab e Maiusc+Tab passano da un bottone all'altro e non escono dalla domanda (dalla grafica nuova: da solo il browser
  portava il fuoco fuori; gemello: senza l'ascolto di domande.js il controllo lo vede);
- Turni: le due domande di chiedi(): sostituire e togliere più di 8 celle piene (no, Esc, sì, Ctrl+Z dopo) e copiare la
  settimana prima (no, Esc, sì), in un anno lontano, che alla fine torna vuoto;
- la checklist rifiutata: un messaggio rosso in basso, che resta finché si chiude (prima: una finestrella del browser);
- nessuna finestrella del browser in tutto il giro (prepara_domande), nessun errore JavaScript.
La domanda dei file rovinati (Controllo del programma) vuole due file messi da parte nella cartella del gestionale di
prova: la prova li mette se quella cartella è su questo PC (strumenti/demo.py lanciato qui), altrimenti lo dice e la
lascia a prove_domande.py (senza browser), che le fa tutte anche senza il segno risposta=si.
Le due domande del Cruscotto online (dall'unione con la 1.12.11) sono le sole che lasciano qualcosa nei dati di prova:
una chiave del Reparto e le righe negli «Ultimi invii» (senza organizzazione non può partire niente)."""
import os
import random
import re
import sys
from datetime import date, datetime, timedelta
from html import unescape
from urllib.parse import parse_qsl

from playwright.sync_api import sync_playwright

from aiuti_browser import (NO, domanda_aperta, indirizzo_di_prova, messaggi, messaggi_scritti,  # noqa: E402
                           messaggio_in_basso, prepara_domande, rispondi, zona_messaggi)

B = indirizzo_di_prova(sys.argv)   # mai la porta 5000, quella del programma vero
QUI = os.path.dirname(os.path.abspath(__file__))
esiti = []
OGGI = date.today()
CASO = random.Random()
SEGNO = '%04d' % CASO.randint(1000, 9999)           # nei nomi di quello che la prova crea, per ritrovarlo
NON_CAMBIATO = 'Non è stato cambiato niente'
GIORNI = ['lunedì', 'martedì', 'mercoledì', 'giovedì', 'venerdì', 'sabato', 'domenica']


def ok(n, c, d=''):
    esiti.append(bool(c))
    print(('OK ' if c else 'KO ') + n, '' if c else d)


# ---------------------------------------------------------------- l'elenco delle domande, dal codice
DOMANDA_NEL_MODELLO = re.compile(r'''\sdata-conferma=(?:"([^"]*)"|'([^']*)')''')


def espressioni(testo):
    """Le espressioni (intere) che un testo di data-conferma di un modello diventa nella pagina: le parti di Jinja
    («{{ m.codice }}», «{{ 'Eliminare %s?' % p.etichetta }}») diventano «.+»; «{{ conferma_elimina }}» di scheda.html
    sono i sette testi che le passa anagrafiche.py (conferma='…')."""
    testo = unescape(testo).strip()
    if testo == '{{ conferma_elimina }}':
        sorgente = open(os.path.join(QUI, 'anagrafiche.py'), encoding='utf-8').read()
        return [re.escape(x) for x in re.findall(r"""conferma=['"](Eliminare[^'"]*)['"]""", sorgente)]
    m = re.fullmatch(r"""\{\{\s*(['"])(.*?)\1\s*%.*\}\}""", testo, re.S)
    if m:
        return ['.+'.join(re.escape(x) for x in re.split(r'%[sd]', m.group(2)))]
    pezzi = re.split(r'\{\{.*?\}\}', testo)
    if not ''.join(pezzi).strip():
        # tutto Jinja, in una forma che la prova non sa leggere: un testo che nessuna domanda può avere (cade)
        return ['(?!)illeggibile: ' + re.escape(testo)]
    return ['.+'.join(re.escape(x) for x in pezzi)]


def domande_del_codice():
    """[(modello, espressione)] di ogni data-conferma dei modelli, nell'ordine dei file."""
    cartella = os.path.join(QUI, 'templates')
    uscita = []
    for nome in sorted(os.listdir(cartella)):
        if not nome.endswith('.html'):
            continue
        t = open(os.path.join(cartella, nome), encoding='utf-8').read()
        for tag in re.findall(r'''<(?:button|form)\b(?:[^>"']|"[^"]*"|'[^']*')*>''', t):
            m = DOMANDA_NEL_MODELLO.search(tag)
            if m:
                uscita += [(nome, e) for e in espressioni(m.group(1) if m.group(1) is not None else m.group(2))]
    return uscita


def chiedi_di_turni():
    """Le domande delle chiedi() di static/turni.js: per ognuna, gli inizi delle sue frasi (i testi fra apici del primo
    argomento che cominciano con la maiuscola: «Togliere i turni di », «Sostituire i turni già messi in »…)."""
    t = open(os.path.join(QUI, 'static', 'turni.js'), encoding='utf-8').read()
    uscita = []
    for pezzo in t.split('window.chiedi(')[1:]:
        primo = pezzo.split(', {')[0]
        uscita.append([x for x in re.findall(r"'([^']*)'", primo) if x[:1].isupper()])
    return uscita


# ---------------------------------------------------------------- leggere e mandare
# I campi che il browser manderebbe premendo quel bottone (FormData con il bottone premuto), il testo e il verbo
LEGGI = r"""(b) => {
  const f = b.form || b.closest('form');
  const premuto = b.tagName === 'FORM' ? null : b;
  return {campi: [...new FormData(f, premuto)].filter(([k, v]) => typeof v === 'string').map(([k, v]) => [k, v]),
          testo: (premuto && premuto.getAttribute('data-conferma')) || f.getAttribute('data-conferma'),
          verbo: (premuto && premuto.getAttribute('data-conferma-si')) || f.getAttribute('data-conferma-si'),
          azione: (premuto && premuto.getAttribute('formaction')) ? premuto.formAction : f.action,
          segno: !!f.querySelector('[name="risposta"]')};
}"""
FUOCO = "(b) => document.activeElement === b"
SUL_NO = "() => document.activeElement && document.activeElement.textContent.trim() === %r" % NO


def campi_mandati(r):
    """[(nome, valore)] dei campi di testo di una richiesta POST (urlencoded o multipart; i file no)."""
    tipo = r.headers.get('content-type', '')
    corpo = r.post_data_buffer or b''
    if 'multipart/form-data' not in tipo:
        return parse_qsl(corpo.decode('utf-8'), keep_blank_values=True)
    m = re.search(r'boundary=(?:"([^"]+)"|([^;\s]+))', tipo)
    confine = (m.group(1) or m.group(2)).encode()
    uscita = []
    for parte in corpo.split(b'--' + confine)[1:]:
        if parte.startswith(b'--'):
            break
        testa, _, valore = parte[2:].partition(b'\r\n\r\n')
        nome = re.search(rb'name="([^"]*)"', testa)
        if nome and b'filename=' not in testa:
            uscita.append((nome.group(1).decode('utf-8'), valore[:-2].decode('utf-8')))
    return uscita


def bottone_di(pg, sel):
    """Il bottone da premere per la domanda: quello con data-conferma, o il primo bottone d'invio del modulo con
    data-conferma."""
    el = pg.locator(sel).first
    if not el.count():
        return el
    if el.evaluate("e => e.tagName") == 'FORM':
        return el.locator('button[type="submit"], button:not([type]), input[type="submit"]').first
    return el


def nessun_invio(pg, fai, attesa=500):
    """Le richieste POST partite mentre si fa fai() (e nel mezzo secondo dopo)."""
    partite = []
    ascolta = lambda r: partite.append(r.url) if r.method == 'POST' else None
    pg.on('request', ascolta)
    try:
        fai()
        pg.wait_for_timeout(attesa)
    finally:
        pg.remove_listener('request', ascolta)
    return partite


def pagina(pg, url):
    """Il testo della pagina url (chiesto dalla prova, fuori dalla scheda: i messaggi in sospeso li prende lei)."""
    return pg.request.get(B + url).text()


def manda(pg, url, campi=None, file=None, json=None):
    """Una richiesta POST della prova per preparare i dati (come un modulo della pagina). Torna la risposta."""
    if json is not None:
        return pg.request.post(B + url, data=json, headers={'Content-Type': 'application/json'})
    if file:
        return pg.request.post(B + url, multipart=dict(campi or {}, **file))
    return pg.request.post(B + url, form=campi or {})


def nuovo(pg, elenco, schema, fai):
    """Il numero di quello che fai() crea: quello che compare nell'elenco (la pagina elenco, l'espressione schema con
    un gruppo) dopo fai() e non c'era prima. Deve essere uno solo."""
    prima = set(re.findall(schema, pagina(pg, elenco)))
    fai()
    dopo = set(re.findall(schema, pagina(pg, elenco)))
    assert len(dopo - prima) == 1, 'nuovi in %s: %s' % (elenco, sorted(dopo - prima))
    return (dopo - prima).pop()


def non_c_e(pg, url):
    """True se la pagina url non c'è più (404)."""
    return pg.request.get(B + url).status == 404


FATTE = []          # (modello, testo della domanda) di ogni domanda con il sì che ha cambiato i dati


def prova_domanda(pg, nome, modello, url, sel, fatto, dopo, spunta=False, atteso=None):
    """Il giro completo di una domanda (vedi in testa), sulla pagina url, per il pezzo sel. fatto() dice se il cambio
    c'è (prima no; dopo il no e dopo Esc ancora no; dopo il sì sì); dopo è un pezzo della pagina dopo il sì; atteso,
    se la prova lo sa, il testo intero della domanda (con i nomi che ha scelto lei: l'apostrofo di D'Esempio). Torna
    quello che ha letto del bottone (campi, testo, verbo), o None se la domanda non c'è."""
    pg.goto(B + url)
    b = bottone_di(pg, sel)
    if not b.count():
        ok('%s: la domanda c\'è nella pagina %s' % (nome, url), False, sel)
        return None
    if spunta:                                  # Ripristina: la spunta «confermo», obbligatoria, come la segreteria
        modulo = pg.locator(sel).first
        if modulo.evaluate("e => e.tagName") != 'FORM':
            modulo = b.locator('xpath=ancestor::form[1]')
        caselle = modulo.locator('input[type="checkbox"][required]')
        for i in range(caselle.count()):
            caselle.nth(i).check()
    prima = b.evaluate(LEGGI)
    gia = fatto()
    # il no
    with rispondi(pg, si=False) as d:
        partite = nessun_invio(pg, lambda: b.click())
    ok('%s: la domanda di sempre, il sì «%s»; con «No, torna indietro» niente parte, il fuoco torna al bottone'
       % (nome, prima['verbo']),
       d.nella_pagina and d.testo == prima['testo'] and d.verbo == prima['verbo'] and not partite
       and (atteso is None or d.testo == atteso)
       and domanda_aperta(pg).count() == 0 and b.evaluate(FUOCO), (d.testo, prima['testo'], atteso, d.verbo, partite))
    # Esc, e il fuoco sul no all'apertura
    partite = nessun_invio(pg, lambda: b.click(), attesa=150)
    aperta = domanda_aperta(pg)
    sul_no = aperta.count() == 1 and pg.evaluate(SUL_NO)
    partite += nessun_invio(pg, lambda: pg.keyboard.press('Escape'))
    ok('%s: all\'apertura il fuoco è sul no; Esc chiude, niente parte, il fuoco torna al bottone' % nome,
       sul_no and not partite and domanda_aperta(pg).count() == 0 and b.evaluate(FUOCO), (sul_no, partite))
    ok('%s: prima, dopo il no e dopo Esc il dato è com\'era' % nome, not gia and not fatto(), gia)
    # il sì: la richiesta vera, guardata mentre parte
    mandate = []
    ascolta = lambda r: mandate.append(r) if r.method == 'POST' else None
    pg.on('request', ascolta)
    try:
        with pg.expect_navigation(timeout=20000):
            with rispondi(pg) as d:
                b.click()
        pg.wait_for_load_state()
    finally:
        pg.remove_listener('request', ascolta)
    attesi = sorted([tuple(x) for x in prima['campi']] + [('risposta', 'si')])
    arrivati = sorted(campi_mandati(mandate[0])) if len(mandate) == 1 else None
    ok('%s: con il sì una richiesta sola, all\'indirizzo del modulo, con i campi del bottone premuto e risposta=si' % nome,
       d.nella_pagina and len(mandate) == 1 and mandate[0].url == prima['azione'] and arrivati == attesi,
       ([m.url for m in mandate], prima['azione'], arrivati, attesi))
    scritti = messaggi(pg)
    rossi = messaggi_scritti(pg, 'errore').count()
    testo_pagina = ' '.join(pg.get_by_role('main').inner_text().split())
    cambiato = fatto()
    ok('%s: la pagina dopo il sì dice «%s…», nessun messaggio rosso, e il dato è cambiato' % (nome, dopo),
       dopo in testo_pagina and not rossi and NON_CAMBIATO not in scritti and cambiato,
       (scritti[:200], testo_pagina[:200], rossi, cambiato))
    if cambiato and d.testo:
        FATTE.append((modello, d.testo))
    return prima


def prova_segno_che_non_resta(pg, nome, url, sel):
    """Il sì in un modulo che non cambia pagina (la prova ferma l'invio, l'ultima a sentire «submit»): parte un invio
    solo, con risposta=si; il segno non resta nel modulo e un altro clic chiede di nuovo."""
    pg.goto(B + url)
    b = bottone_di(pg, sel)
    if not b.count():
        ok('%s: la domanda c\'è nella pagina %s' % (nome, url), False, sel)
        return None
    prima = b.evaluate(LEGGI)
    pg.evaluate("""() => { window.__inviati = [];
      window.addEventListener('submit', (e) => { window.__inviati.push([...new FormData(e.target, e.submitter)]
        .filter(([k, v]) => typeof v === 'string')); e.preventDefault(); }); }""")
    with rispondi(pg) as d:
        b.click()
    pg.wait_for_timeout(300)
    pg.wait_for_load_state()
    inviati = pg.evaluate("() => window.__inviati || null")
    if inviati is None or not b.count():      # la pagina è cambiata: il modulo è partito senza l'evento «submit»
        ok('%s: dopo il sì fermato la pagina resta (il modulo parte con requestSubmit, non con submit())' % nome, False,
           pg.url)
        return None
    dopo = b.evaluate(LEGGI)
    with rispondi(pg, si=False) as d2:
        b.click()
    ok('%s: dopo il sì fermato, un invio solo con risposta=si; il segno non resta, un altro clic chiede di nuovo' % nome,
       d.nella_pagina and len(inviati) == 1 and ['risposta', 'si'] in inviati[0] and not dopo['segno']
       and d2.testo == prima['testo'], (inviati, dopo['segno'], d2.testo))
    return prima


# ---------------------------------------------------------------- le domande una per una (preparano i loro dati)
def d_ripristina(pg):
    """Ripristina: una copia fatta adesso («Fai un backup adesso»), poi una cosa da fare; la copia rimessa non ce
    l'ha. Per prima: rimette il database com'era a quel momento."""
    pg.goto(B + '/impostazioni')
    with pg.expect_navigation():
        pg.locator('form:has(input[name="azione"][value="backup_ora"]) button').click()
    testo = 'Dopo la copia (prova delle domande %s)' % SEGNO
    manda(pg, '/cose-da-fare', {'testo': testo, 'per_il': OGGI.isoformat()})
    prova_domanda(pg, 'impostazioni: Ripristina la copia appena fatta', 'impostazioni.html', '/impostazioni',
                  'form[data-conferma^="Rimettere la copia del "]', lambda: testo not in pagina(pg, '/cose-da-fare'),
                  'Ripristinata la copia del', spunta=True)


def d_importa_documento_paziente(pg):
    """Importa da Excel (una rubrica con un paziente inventato), poi un documento della sua scheda e la scheda."""
    cognome = 'Domandini%s' % SEGNO
    rubrica = ('Cognome;Nome;Telefono;Email\r\n%s;Ugo;33312%s0;ugo.domandini@example.it\r\n' % (cognome, SEGNO)).encode('cp1252')
    pg.goto(B + '/importa')
    pg.locator('input[type="file"][name="file"]').set_input_files(
        files=[{'name': 'rubrica-domande.csv', 'mimeType': 'text/csv', 'buffer': rubrica}])
    pg.locator('select[name="tipo"]').select_option('pazienti')
    with pg.expect_navigation():
        pg.locator('form:has(input[name="file"]) button[type="submit"]').first.click()
    anteprima = pg.url[len(B):]
    trovato = lambda: re.search(r'href="(/pazienti/\d+)"[^>]*>[^<]*%s' % cognome, pagina(pg, '/pazienti?q=' + cognome))
    prova_domanda(pg, 'importazione: Importa', 'importa_anteprima.html', anteprima,
                  'button[data-conferma^="Importare adesso?"]', lambda: bool(trovato()), 'Importazione completata')
    m = trovato()
    if not m:
        ok('il paziente importato c\'è', False)
        return
    scheda = m.group(1)
    pdf = b'%PDF-1.4\n% prova delle domande\n1 0 obj <<>> endobj\ntrailer <<>>\n%%EOF\n'
    did = nuovo(pg, scheda, r'/documenti/(\d+)/elimina', lambda: manda(
        pg, scheda + '/documenti', {'descrizione': 'Documento delle domande'},
        {'file': {'name': 'domande.pdf', 'mimeType': 'application/pdf', 'buffer': pdf}}))
    prova_domanda(pg, 'documento del paziente: Elimina', 'paziente.html', scheda,
                  'form[action="/documenti/%s/elimina"] button[data-conferma]' % did,
                  lambda: non_c_e(pg, '/documenti/%s' % did), 'liminat')
    prova_domanda(pg, 'scheda del paziente: Elimina', 'paziente.html', scheda,
                  'button[data-conferma="Eliminare questa scheda?"]', lambda: non_c_e(pg, scheda), 'liminat')


def d_cosa_da_fare(pg):
    testo = 'Richiamare la signora Esempietti (prova delle domande %s)' % SEGNO
    xid = nuovo(pg, '/cose-da-fare', r'/cose-da-fare/(\d+)/elimina',
                lambda: manda(pg, '/cose-da-fare', {'testo': testo, 'per_il': OGGI.isoformat()}))
    prova_domanda(pg, 'cosa da fare: Elimina', 'cose_da_fare.html', '/cose-da-fare',
                  'form[action="/cose-da-fare/%s/elimina"] button[data-conferma]' % xid,
                  lambda: testo not in pagina(pg, '/cose-da-fare'), 'Cose da fare')


def d_appunto(pg):
    testo = 'Appunto delle domande %s' % SEGNO
    xid = nuovo(pg, '/da-confermare', r'/da-confermare/(\d+)/elimina',
                lambda: manda(pg, '/da-confermare', {'testo': testo, 'cognome': 'Provolo', 'struttura': '1',
                                                    'torna': '/da-confermare'}))
    prova_domanda(pg, 'appunto da confermare: Elimina', 'da_confermare.html', '/da-confermare',
                  'form[action="/da-confermare/%s/elimina"] button[data-conferma]' % xid,
                  lambda: testo not in pagina(pg, '/da-confermare'), 'Da confermare')


def d_attesa(pg):
    xid = nuovo(pg, '/attesa', r'href="/attesa/(\d+)"',
                lambda: manda(pg, '/attesa/nuova', {'paziente_id': '1', 'note': 'prova delle domande %s' % SEGNO,
                                                   'struttura': '1'}))
    prova_domanda(pg, 'lista d\'attesa: Togli la richiesta', 'attesa_scheda.html', '/attesa/%s' % xid,
                  'button[data-conferma="Togliere la richiesta dalla lista?"]',
                  lambda: 'href="/attesa/%s"' % xid not in pagina(pg, '/attesa'), 'olt')


def d_registro_dove(pg):
    gid = re.findall(r'/dove-si-fa/strutture/(\d+)', pagina(pg, '/dove-si-fa/strutture'))[0]
    r = manda(pg, '/dove-si-fa/indirizza', json={'gruppo': gid, 'canale': 'telefono',
                                                 'note': 'prova delle domande %s' % SEGNO})
    iid = r.json()['id']
    sel = 'form[action="/dove-si-fa/indirizzati/%d/togli"] button[data-conferma]' % iid
    prova_domanda(pg, 'registro di Dove si fa: Togli la riga', 'dove_registro.html', '/dove-si-fa/registro', sel,
                  lambda: '/dove-si-fa/indirizzati/%d/togli' % iid not in pagina(pg, '/dove-si-fa/registro'), 'olt')


def d_togli_turno_ambulatori(pg):
    """La «×» della pianificazione della settimana, su un turno messo dalla prova con il «+», in una settimana lontana."""
    lunedi = OGGI - timedelta(days=OGGI.weekday()) + timedelta(weeks=CASO.randint(60, 90))
    url = '/ambulatori/settimana/%s?struttura=1' % lunedi.isoformat()
    pg.goto(B + url)
    cella = pg.locator('#matrice-ambulatori td.libera:has(details.metti)').first
    chiave = cella.get_attribute('data-cella')
    cella.locator('details.metti summary').click()
    modulo = cella.locator('details.metti form')
    modulo.wait_for(state='visible')
    modulo.locator('select[name=operatore]').select_option(label='Galasso')
    stanza = cella.evaluate("c => c.closest('tr').querySelector('th').textContent.trim()")
    with pg.expect_navigation():
        modulo.locator('button[type=submit]').click()
    sel = 'td[data-cella="%s"] button[data-conferma^="Togliere "]' % chiave
    prova_domanda(pg, 'pianificazione della settimana: la «×» (Togli)', 'ambulatori_settimana.html', url, sel,
                  lambda: 'data-conferma="Togliere ' not in (re.search(r'<td[^>]*data-cella="%s".*?</td>' % chiave,
                                                                       pagina(pg, url), re.S) or [''])[0],
                  'Turno tolto', atteso='Togliere Galasso da %s il %s, da questa settimana in poi? Le settimane già '
                                        'fatte restano come erano.' % (stanza, GIORNI[date.fromisoformat(
                                            chiave.split('_')[1]).weekday()]))


def d_tipo_turno(pg):
    usati = set(re.findall(r'data-conferma="Eliminare il tipo ([^"?]+)\?"', pagina(pg, '/personale/tipi')))
    codice = next(c for c in ('QD', 'QE', 'QF', 'QG', 'QH') if c not in usati)
    tid = nuovo(pg, '/personale/tipi', r'\?tipo=(\d+)', lambda: manda(pg, '/personale/tipi', {
        'azione': 'nuovo_tipo', 'codice': codice, 'nome': 'Prova delle domande %s' % SEGNO, 'categoria': 'LAVORO',
        'colore': '#b8eae0', 'ora_inizio': '07:00', 'ora_fine': '14:00', 'pausa_min': '0', 'attivo': '1'}))
    prova_domanda(pg, 'tipo di turno: Elimina', 'personale_tipi.html', '/personale/tipi?tipo=%s' % tid,
                  'form[data-conferma^="Eliminare il tipo "]',
                  lambda: not re.search(r'\?tipo=%s\b' % tid, pagina(pg, '/personale/tipi')), 'liminat',
                  atteso='Eliminare il tipo %s?' % codice)


def d_persona(pg):
    pid = nuovo(pg, '/personale/persone', r'/personale/persone/(\d+)', lambda: manda(
        pg, '/personale/persone/nuova', {'cognome': "D'Esempio", 'nome': 'Domanda%s' % SEGNO, 'ruolo': 'OSS',
                                         'attiva': '1'}))
    prova_domanda(pg, 'persona dei turni (con l\'apostrofo): Elimina', 'personale_persona.html',
                  '/personale/persone/%s' % pid, 'form.elimina-persona[data-conferma]',
                  lambda: '/personale/persone/%s"' % pid not in pagina(pg, '/personale/persone'), 'liminat',
                  atteso="Eliminare D'Esempio Domanda%s?" % SEGNO)


def d_regola_e_allegato(pg):
    pdf = b'%PDF-1.4\n% allegato delle domande\n%%EOF\n'
    rid = nuovo(pg, '/invii', r'/invii/regole/(\d+)', lambda: manda(pg, '/invii/regole/nuova', {
        'azione': 'salva', 'nome': 'Regola delle domande %s' % SEGNO, 'oggetto': 'Prova', 'testo': 'Prova',
        'prestazioni': '1'},                   # spenta (senza «attiva»): non manda niente
        {'allegati': {'name': 'domande.pdf', 'mimeType': 'application/pdf', 'buffer': pdf}}))
    url = '/invii/regole/%s' % rid
    allegati = re.findall(r'/invii/allegati/(\d+)', pagina(pg, url))
    if len(allegati) != 1:
        ok('la regola della prova ha il suo allegato', False, allegati)
        return
    prova_domanda(pg, 'regola email: Togli l\'allegato', 'regola_email.html', url,
                  'button[data-conferma="Togliere questo allegato dall\'email?"]',
                  lambda: '/invii/allegati/%s' % allegati[0] not in pagina(pg, url), 'olt')
    prova_domanda(pg, 'regola email: Elimina', 'regola_email.html', url, 'button[form="elimina-regola"][data-conferma]',
                  lambda: '/invii/regole/%s"' % rid not in pagina(pg, '/invii'), 'liminat')


def d_modulo(pg):
    mid = nuovo(pg, '/moduli', r'/moduli/(\d+)', lambda: manda(
        pg, '/moduli/nuovo', {'nome': 'Modulo delle domande %s' % SEGNO, 'testo': 'Prova'}))
    prova_domanda(pg, 'modulo da stampare: Elimina', 'modulo.html', '/moduli/%s' % mid,
                  'button[data-conferma="Eliminare il modulo?"]',
                  lambda: '/moduli/%s"' % mid not in pagina(pg, '/moduli'), 'liminat')


def d_tariffario(pg):
    tid = nuovo(pg, '/cassa/tariffari', r'/cassa/tariffari/(\d+)"', lambda: manda(
        pg, '/cassa/tariffari', {'azione': 'nuovo', 'nome': "Tariffario dell'esempio %s" % SEGNO}))
    prova_domanda(pg, 'tariffario (con l\'apostrofo): Elimina', 'tariffario.html', '/cassa/tariffari/%s' % tid,
                  'form[data-conferma^="Eliminare il tariffario"]',
                  lambda: '/cassa/tariffari/%s"' % tid not in pagina(pg, '/cassa/tariffari'), 'liminat',
                  atteso="Eliminare il tariffario «Tariffario dell'esempio %s»? Le prenotazioni già fatte restano con "
                         "i loro prezzi." % SEGNO)


def opzioni(t, nome):
    m = re.search(r'<select[^>]*name="%s"[^>]*>(.*?)</select>' % nome, t, re.S)
    return re.findall(r'<option value="([^"]+)"[^>]*>([^<]*)', m.group(1)) if m else []


def giorno_lontano(settimane):
    g = OGGI + timedelta(weeks=settimane)
    return g + timedelta(days=(1 - g.weekday()) % 7)          # un martedì


def prenota(pg, giorno, ora='09:00', **altri):
    """Un appuntamento della prova in un giorno lontano: torna il suo numero."""
    modulo = pagina(pg, '/appuntamento?giorno=%s&ora=%s&risorsa=1' % (giorno.isoformat(), ora))
    galasso = next(v for v, t in opzioni(modulo, 'operatore') if t.startswith('Galasso'))
    campi = dict({'struttura': '1', 'paziente_id': '1', 'risorsa': '1', 'operatore': galasso,
                  'prestazione': opzioni(modulo, 'prestazione')[0][0], 'data': giorno.isoformat(), 'ora': ora}, **altri)
    return nuovo(pg, '/giorno/%s?struttura=1' % giorno.isoformat(), r'/appuntamento/(\d+)',
                 lambda: manda(pg, '/appuntamento', campi))


def elimina_appuntamento(pg, aid):
    """Pulizia, senza domanda (come la manda la pagina dopo il sì)."""
    manda(pg, '/appuntamento/%s' % aid, {'azione': 'elimina', 'risposta': 'si'})


def d_appuntamento(pg):
    """Un appuntamento di Galasso per una paziente con l'email, in un giorno lontano: l'email della sua regola va in
    coda (Annulla il messaggio), poi si paga e si annulla il pagamento dalla Cassa e dall'appuntamento, poi Elimina."""
    giorno = giorno_lontano(CASO.randint(30, 50))
    aid = prenota(pg, giorno)
    url = '/appuntamento/%s' % aid
    riga = 'tr:has(a[href^="/appuntamento/%s"])' % aid
    invii = lambda: re.search(r'<tr>(?:(?!</tr>).)*?/appuntamento/%s#messaggi.*?</tr>' % aid, pagina(pg, '/invii'), re.S)
    if invii() and 'Annullare questo messaggio?' in invii().group(0):
        prova_domanda(pg, 'messaggio in coda: Annulla il messaggio', 'invii.html', '/invii',
                      riga + ' button[data-conferma="Annullare questo messaggio?"]',
                      lambda: 'Annullare questo messaggio?' not in invii().group(0), 'annullato')
    else:
        ok('l\'appuntamento della prova mette in coda l\'email della regola di Galasso', False,
           invii().group(0)[:300] if invii() else 'nessun messaggio')
    pagato = lambda: 'Annullare il pagamento?' in pagina(pg, url)
    for dove_, modello, da in (('dalla Cassa', 'cassa.html', '/cassa/%s?struttura=1' % OGGI.isoformat()),
                               ('dall\'appuntamento', 'appuntamento.html', url)):
        manda(pg, '/appuntamento/%s/pagamento' % aid, {'metodo': 'CONTANTI', 'importo': '80,00', 'torna': url})
        if not pagato():
            ok('l\'appuntamento della prova si paga', False)
            break
        prova_domanda(pg, 'pagamento %s: Annulla il pagamento' % dove_, modello, da,
                      'form[action="/appuntamento/%s/pagamento"] button[data-conferma="Annullare il pagamento?"]' % aid,
                      lambda: not pagato(), 'Pagamento annullato')
    prima = prova_domanda(pg, 'appuntamento: Elimina', 'appuntamento.html', url,
                          'button[name="azione"][value="elimina"][data-conferma]', lambda: non_c_e(pg, url),
                          'liminat')
    ok('«Elimina» dell\'appuntamento manda azione=elimina (con form.submit() sarebbe diventato «Salva»)',
       prima and ['azione', 'elimina'] in prima['campi'], prima and prima['campi'][:6])


def d_serie(pg):
    giorno = giorno_lontano(CASO.randint(52, 70))
    aid = prenota(pg, giorno, '10:00', ripeti='1', ripeti_ogni='1', ripeti_unita='settimane', ripeti_volte='3')
    codice = re.search(r'/serie/([\w-]+)', pagina(pg, '/appuntamento/%s' % aid))
    if not codice:
        ok('l\'appuntamento ripetuto della prova è una serie', False)
        return
    url = '/serie/%s' % codice.group(1)
    ids = sorted(set(re.findall(r'/appuntamento/(\d+)', pagina(pg, url))), key=int)
    prova_domanda(pg, 'serie: Disdici questo e i successivi', 'serie.html', url,
                  'form[data-conferma="Disdire questo e tutti i successivi della serie?"]',
                  lambda: 'Disdire questo e tutti i successivi' not in pagina(pg, url), 'isdett')
    ok('la serie della prova ha tre appuntamenti, ora tutti disdetti', len(ids) == 3, ids)
    for x in ids:
        elimina_appuntamento(pg, x)


def d_sposta(pg):
    """Lo spostamento a blocchi di un appuntamento della prova di Galasso, in un giorno lontano: va al primo posto
    libero dopo il periodo, nei suoi turni di ogni settimana."""
    giorno = giorno_lontano(CASO.randint(75, 95))
    aid = prenota(pg, giorno, '08:30')
    galasso = next(v for v, t in opzioni(pagina(pg, '/sposta'), 'medico') if t.startswith('Galasso'))
    url = '/sposta?medico=%s&dal=%s&al=%s' % (galasso, giorno.isoformat(), giorno.isoformat())
    data_di = lambda: re.search(r'name="data" value="([^"]+)"', pagina(pg, '/appuntamento/%s' % aid)).group(1)
    if 'name="scelti" value="%s"' % aid not in pagina(pg, url):
        ok('lo spostamento propone un posto per l\'appuntamento della prova', False, url)
    else:
        prova_domanda(pg, 'spostamento a blocchi: Sposta i selezionati', 'sposta_blocco.html', url,
                      'button[data-conferma="Spostare gli appuntamenti selezionati?"]',
                      lambda: data_di() != giorno.isoformat(), 'postat')
    elimina_appuntamento(pg, aid)


def d_anagrafiche(pg):
    """I sette rami di scheda.html, ognuno su una scheda nuova della prova."""
    lontano = (OGGI + timedelta(days=CASO.randint(500, 700))).isoformat()
    crea = [
        ('medico', '/anagrafiche/medici/nuovo', r'/anagrafiche/medici/(\d+)',
         {'cognome': 'Eliminabile%s' % SEGNO, 'nome': 'Medico', 'colore': '#154381', 'attivo': '1'}),
        ('stanza', '/anagrafiche/stanze/nuova', r'/anagrafiche/stanze/(\d+)',
         {'nome': 'Stanza delle domande %s' % SEGNO, 'tipo': 'AMBULATORIO', 'struttura': '1', 'ordine': '99',
          'attiva': '1'}),
        ('prestazione', '/anagrafiche/prestazioni/nuova', r'/anagrafiche/prestazioni/(\d+)',
         {'nome': 'Prestazione delle domande %s' % SEGNO, 'durata': '30'}),
        ('struttura', '/anagrafiche/strutture/nuova', r'/anagrafiche/strutture/(\d+)',
         {'nome': 'Struttura delle domande %s' % SEGNO, 'colore': '#154381', 'sezione_orario': '1',
          'ora_apertura': '08:00', 'ora_chiusura': '20:00', 'passo': '30', 'giorno_0': '1'}),
        ('chiusura', '/anagrafiche/chiusure/nuova', r'/anagrafiche/chiusure/(\d+)',
         {'struttura': '1', 'dal': lontano, 'al': lontano, 'motivo': 'Prova delle domande %s' % SEGNO}),
    ]
    numeri = {}
    for tipo, indirizzo, schema, campi in crea:
        numeri[tipo] = nuovo(pg, '/anagrafiche', schema, lambda: manda(pg, indirizzo, campi))
    # il turno e l'assenza del medico nuovo (prima di eliminarlo)
    numeri['turno'] = nuovo(pg, '/anagrafiche', r'/anagrafiche/turni/(\d+)', lambda: manda(
        pg, '/anagrafiche/turni/nuovo', {'ripetizione': 'giorno', 'operatore': numeri['medico'], 'risorsa': '1',
                                         'data_singola': lontano, 'giorno': '0', 'ora_inizio': '15:00',
                                         'ora_fine': '17:00', 'valido_da': lontano, 'passo': '0'}))
    numeri['assenza'] = nuovo(pg, '/anagrafiche', r'/anagrafiche/assenze/(\d+)', lambda: manda(
        pg, '/anagrafiche/assenze/nuova', {'operatore': numeri['medico'], 'dal': lontano, 'al': lontano,
                                           'motivo': 'Prova delle domande'}))
    percorsi = {'medico': 'medici', 'stanza': 'stanze', 'prestazione': 'prestazioni', 'turno': 'turni',
                'struttura': 'strutture', 'assenza': 'assenze', 'chiusura': 'chiusure'}
    for tipo in ('turno', 'assenza', 'medico', 'stanza', 'prestazione', 'chiusura', 'struttura'):
        url = '/anagrafiche/%s/%s' % (percorsi[tipo], numeri[tipo])
        prova_domanda(pg, 'anagrafiche, %s: Elimina' % tipo, 'scheda.html', url,
                      'button[name="azione"][value="elimina"][data-conferma]',
                      lambda: url + '"' not in pagina(pg, '/anagrafiche') and url + '?' not in pagina(pg, '/anagrafiche'),
                      'liminat')


def d_utente(pg):
    nome = 'Domanda Fintini %s' % SEGNO
    uid = nuovo(pg, '/configura/accessi', r'id="utente-([\w-]+)"', lambda: manda(
        pg, '/configura/accessi', {'azione': 'nuovo', 'nome': nome, 'password': 'scala di legno chiaro'}))
    prova_domanda(pg, 'utente degli altri PC: Togli', 'accessi.html', '/configura/accessi?aperto=%s' % uid,
                  '#utente-%s button[data-conferma]' % uid,
                  lambda: 'id="utente-%s"' % uid not in pagina(pg, '/configura/accessi'), 'tolto',
                  atteso='Togliere l’utente %s? Non potrà più entrare dagli altri PC.' % nome)


def d_cruscotto(pg):
    """Le due domande di Configura → Cruscotto online (1.12.11): «Cambia la chiave» del Reparto (cambia il numero della
    chiave) e «Togli i dati da internet» (una riga in più negli «Ultimi invii»). Solo su un cruscotto senza
    organizzazione, com'è nei dati di prova: così niente può andare su internet. Restano la chiave e le due righe."""
    url = '/configura/cruscotto-online'
    assert 'name="org" value=""' in pagina(pg, url), 'questo cruscotto ha un\'organizzazione: non sono i dati di prova'
    chiave = lambda: re.search(r'Reparto \(senza incassi\)</b>(.*?)</div>', pagina(pg, url), re.S).group(1)
    invii = lambda: re.findall(r'<tr><td style="white-space:nowrap">.*?</tr>', pagina(pg, url), re.S)
    chiave_prima = chiave()
    prova_domanda(pg, 'cruscotto online: Cambia la chiave', 'cruscotto_online.html', url,
                  'button[value="cambia"][data-conferma*=" del Reparto?"]', lambda: chiave() != chiave_prima,
                  'Chiave nuova per il Reparto', atteso='Cambiare la chiave del Reparto? Il collegamento di adesso non '
                                                        'aprirà più i dati nuovi: quello nuovo va dato di persona.')
    invii_prima = invii()
    prova_domanda(pg, 'cruscotto online: Togli i dati da internet', 'cruscotto_online.html', url,
                  'button[value="togli"][data-conferma]', lambda: invii() != invii_prima,
                  'I dati si tolgono da internet adesso', atteso='Togliere i dati da internet? Il cruscotto si '
                                                                 'spegne, e i collegamenti non mostrano più niente '
                                                                 'finché non lo riaccendi.')


def d_file_rovinati(pg):
    """Svuota i file rovinati: due file messi da parte nel 2020, nella cartella del gestionale di prova (se è qui)."""
    m = re.search(r'<code>([^<]+\.db)</code>', pagina(pg, '/autoriparazione'))
    percorso = unescape(m.group(1)) if m else ''
    if not percorso or not os.path.isfile(percorso):
        print('-- file rovinati: il database del gestionale di prova non è su questo PC (%s): la domanda la fa '
              'prove_domande.py' % (percorso or 'non trovato'))
        return False
    sys.path.insert(0, QUI)
    import backup
    cartella = os.path.join(backup.cartella_predefinita(percorso), backup.DANNEGGIATI)
    os.makedirs(cartella, exist_ok=True)
    nomi = ['danneggiato-2020-01-0%d_000000.db' % k for k in (1, 2)]
    for n in nomi:
        with open(os.path.join(cartella, n), 'wb') as f:
            f.write(b'rovinato per la prova delle domande')
    prova_domanda(pg, 'Controllo del programma: Cancella i file rovinati', 'autoriparazione.html', '/autoriparazione',
                  '#svuota-danneggiati button[data-conferma]',
                  lambda: not any(os.path.exists(os.path.join(cartella, n)) for n in nomi), 'Tolti 2 file rovinati')
    return True


# ---------------------------------------------------------------- Turni: le due chiedi()
def d_turni(pg):
    mese = date(OGGI.year + 9, CASO.randint(1, 12), 1).strftime('%Y-%m')
    pg.goto(B + '/personale/turni/mese/' + mese)
    nomi = pg.locator('#griglia-turni tbody[data-ruolo="INFERMIERE"] tr.riga-persona th.nome-col a').all_inner_texts()
    riga_p = pg.locator('#griglia-turni tr.riga-persona', has=pg.locator('th.nome-col a', has_text=nomi[0].split()[0])).first
    celle = riga_p.locator('td.cella')

    def scegli_nove():
        celle.nth(0).click()
        pg.keyboard.press('Escape')
        for _ in range(8):
            pg.keyboard.press('Shift+ArrowRight')

    def quieta():
        pg.wait_for_function("() => !document.querySelector('.in-attesa')", timeout=8000)

    def codici():
        return [celle.nth(i).locator('.turno b').all_inner_texts() for i in range(9)]
    scegli_nove()
    pg.keyboard.press('r')
    pg.keyboard.press('Enter')
    quieta()
    ok('Turni: nove celle con R (vuote prima: nessuna domanda)', codici() == [['R']] * 9, codici())
    scegli_nove()
    with rispondi(pg, si=False) as d:
        partite = nessun_invio(pg, lambda: (pg.keyboard.press('m'), pg.keyboard.press('Enter')))
    ok('Turni: sostituire nove celle piene chiede «Sostituire i turni già messi in 9 celle?», con il no niente',
       d.testo == 'Sostituire i turni già messi in 9 celle? (Ctrl+Z annulla)' and d.verbo == 'Sostituisci'
       and not partite and codici() == [['R']] * 9, (d.testo, d.verbo, partite))
    scegli_nove()
    with rispondi(pg) as d:
        pg.keyboard.press('m')
        pg.keyboard.press('Enter')
    quieta()
    ok('Turni: con il sì le nove celle hanno M', d.testo and codici() == [['M']] * 9, codici())
    if d.testo and codici() == [['M']] * 9:
        FATTE.append(('turni.js', d.testo))
    scegli_nove()
    with rispondi(pg, si=False, esc=True) as d:
        partite = nessun_invio(pg, lambda: pg.keyboard.press('Delete'))
    ok('Turni: Canc su nove celle chiede «Togliere i turni di 9 celle?», Esc vale no', d.testo ==
       'Togliere i turni di 9 celle? (Ctrl+Z annulla)' and d.verbo == 'Togli' and not partite and codici() == [['M']] * 9,
       (d.testo, partite))
    pg.keyboard.press('Control+z')                  # con la domanda chiusa Ctrl+Z torna a valere: rimette R
    quieta()
    ok('Turni: dopo la domanda Ctrl+Z annulla l\'ultima modifica (M → R)', codici() == [['R']] * 9, codici())
    scegli_nove()
    with rispondi(pg) as d:
        pg.keyboard.press('Delete')
    quieta()
    ok('Turni: con il sì le celle sono vuote (il mese della prova torna come prima)', codici() == [[]] * 9, codici())
    if d.testo and codici() == [[]] * 9:
        FATTE.append(('turni.js', d.testo))

    # «Copia la settimana prima» (chiedi, poi f.submit()), in una settimana lontana: due turni R della settimana prima
    lunedi = date(OGGI.year + 9, CASO.randint(1, 12), 10)
    lunedi -= timedelta(days=lunedi.weekday())
    url = '/personale/turni/settimana/%s' % lunedi.isoformat()
    pid = re.search(r'data-k="(\d+)_', pagina(pg, url)).group(1)
    prima_sett = ['%s_%s' % (pid, (lunedi - timedelta(days=7 - k)).isoformat()) for k in (0, 1)]
    questa = ['%s_%s' % (pid, (lunedi + timedelta(days=k)).isoformat()) for k in (0, 1)]
    r = manda(pg, '/personale/turni/cambia', json={'azione': 'metti', 'celle': prima_sett, 'tipo': 'R'})
    ok('Turni: due R nella settimana prima (preparati dalla prova)', r.ok, r.status)
    pg.goto(B + url)

    def nella_settimana():
        return [pg.locator('td.cella[data-k="%s"] .turno b' % k).all_inner_texts() for k in questa]

    def copia(fai):
        pg.mouse.move(2, 500)
        b = pg.get_by_role('button', name='Strumenti', exact=True)
        if b.get_attribute('aria-expanded') != 'true':
            b.click()
        voce = pg.get_by_role('menuitem', name=re.compile('^Copia la settimana prima'))
        voce.wait_for(state='visible', timeout=5000)
        fai(voce)
    with rispondi(pg, si=False) as d:
        partite = nessun_invio(pg, lambda: copia(lambda v: v.click()))
    ok('Turni: «Copia la settimana prima» chiede «Copiare qui i turni…?» con il sì «Copia»; con il no niente',
       d.nella_pagina and (d.testo or '').startswith('Copiare qui i turni della settimana prima?') and d.verbo == 'Copia'
       and not partite and nella_settimana() == [[], []], (d.testo, d.verbo, partite, nella_settimana()))
    with rispondi(pg, si=False, esc=True) as d:
        partite = nessun_invio(pg, lambda: copia(lambda v: v.click()))
    ok('Turni: la copia con Esc: niente', d.testo and not partite and nella_settimana() == [[], []], (d.testo, partite))
    with pg.expect_navigation():
        with rispondi(pg) as d:
            copia(lambda v: v.click())
    ok('Turni: la copia con il sì: «Copiati 2 turni», e le due celle hanno R',
       'Copiati 2 turni' in messaggi(pg) and nella_settimana() == [['R'], ['R']], (messaggi(pg)[:200], nella_settimana()))
    if d.testo and nella_settimana() == [['R'], ['R']]:
        FATTE.append(('turni.js', d.testo))
    r = manda(pg, '/personale/turni/cambia', json={'azione': 'togli', 'celle': prima_sett + questa})
    ok('Turni: le quattro celle della prova di nuovo vuote', r.ok, r.status)


def s_cosa_della_prova(pg):
    testo = 'Prova del segno %s' % SEGNO
    return nuovo(pg, '/cose-da-fare', r'/cose-da-fare/(\d+)/elimina',
                 lambda: manda(pg, '/cose-da-fare', {'testo': testo, 'per_il': OGGI.isoformat()}))


def s_segno(pg, xid):
    """Il segno non resta (un invio fermato dalla prova)."""
    prova_segno_che_non_resta(pg, 'cosa da fare', '/cose-da-fare',
                              'form[action="/cose-da-fare/%s/elimina"] button[data-conferma]' % xid)


def s_solo_guardare(pg, xid):
    """Solo guardare: nessuna domanda."""
    pg.goto(B + '/cose-da-fare')
    sotto = pg.evaluate("""(sel) => { const b = document.querySelector(sel); if (!b) { return 'bottone non trovato'; }
      const f = b.form;
      f.setAttribute('data-solo-guardare', 'Per prova: solo guardare.');
      f.addEventListener('submit', (e) => e.preventDefault(), true);      // come fa gestionale.js per questi moduli
      f.requestSubmit(b); return !!document.querySelector('dialog#domanda[open]'); }""",
                        'form[action="/cose-da-fare/%s/elimina"] button[data-conferma]' % xid)
    ok('un modulo «solo guardare» non fa la domanda', sotto is False, sotto)


def s_tab(pg, xid):
    """Il tasto Tab resta fra i due bottoni della domanda."""
    def giro():
        visti = []
        for tasto in ('Tab', 'Tab', 'Shift+Tab', 'Shift+Tab'):
            pg.keyboard.press(tasto)
            visti.append(pg.evaluate("() => document.activeElement.getAttribute('data-risposta')"))
        return visti
    pg.goto(B + '/cose-da-fare')
    pg.click('form[action="/cose-da-fare/%s/elimina"] button[data-conferma]' % xid)
    r = giro()                                                      # si comincia dal no, che ha il fuoco
    ok('nella domanda Tab e Maiusc+Tab passano da un bottone all\'altro', r == ['si', 'no', 'si', 'no'], r)
    pg.evaluate("() => addEventListener('keydown', (e) => { if (e.key === 'Tab') { e.stopPropagation(); } }, true)")
    r = giro()
    ok('gemello: senza l\'ascolto di domande.js il fuoco esce dalla domanda, e il controllo lo vede', None in r, r)


def s_schermo(pg, xid):
    """La domanda nello schermo, niente la copre; i tasti rapidi fermi."""
    pg.goto(B + '/cose-da-fare')
    try:
        for larga, alta in ((1366, 657), (1024, 657), (683, 657), (390, 844)):
            pg.set_viewport_size({'width': larga, 'height': alta})
            b = pg.locator('form[action="/cose-da-fare/%s/elimina"] button[data-conferma]' % xid)
            b.scroll_into_view_if_needed()
            b.click()
            r = pg.evaluate("""() => { const d = document.getElementById('domanda'), q = d.getBoundingClientRect();
              const bottoni = [...d.querySelectorAll('button')];
              return {aperta: d.open, dentro: q.left >= 0 && q.top >= 0 && q.right <= innerWidth && q.bottom <= innerHeight,
                      scoperti: bottoni.every(x => { const c = x.getBoundingClientRect();
                        return d.contains(document.elementFromPoint(c.left + c.width / 2, c.top + c.height / 2)); }),
                      testo: d.contains(document.elementFromPoint(q.left + q.width / 2, q.top + 30))}; }""")
            ok('a %d×%d la domanda sta nello schermo e niente la copre' % (larga, alta), all(r.values()), r)
            if larga == 1366:
                url = pg.url
                for tasto in ('ArrowRight', 'ArrowLeft', 'g', 'e', 'd', 'n', 't', '?'):
                    pg.keyboard.press(tasto)
                pg.wait_for_timeout(500)
                ok('con la domanda aperta frecce, G, E, D, N, T e ? non fanno niente', pg.url == url and
                   pg.locator('#aiuto-tasti').is_hidden() and
                   domanda_aperta(pg).count() == 1, pg.url)
            pg.keyboard.press('Escape')
    finally:
        pg.set_viewport_size({'width': 1366, 'height': 900})
        manda(pg, '/cose-da-fare/%s/elimina' % xid, {'risposta': 'si'})          # pulizia
        pagina(pg, '/cose-da-fare')


def s_checklist(pg, err):
    """La checklist rifiutata: rosso in basso, resta finché si chiude."""
    casella = None
    for settimana in range(5):
        pg.goto(B + '/sala/%s?giorni=7' % (OGGI + timedelta(days=7 * settimana)).isoformat())
        if pg.locator('form.checklist input[type="checkbox"]').count():
            casella = pg.locator('form.checklist input[type="checkbox"]').first
            break
    if casella is None:
        ok('la checklist c\'è nei dati di prova', False)
        return
    pg.route('**/checklist', lambda r: r.abort())
    try:
        prima = casella.is_checked()
        nessun_invio(pg, lambda: casella.click(), attesa=100)
        testo, rosso = messaggio_in_basso(pg)
        pg.wait_for_timeout(6500)
        zona = zona_messaggi(pg)                 # dalla tappa 3 la zona dei messaggi di tutti, in basso
        allarme = zona.get_by_role('alert') if zona.count() else None
        visibile = bool(allarme and allarme.count() and allarme.first.is_visible() and allarme.first.bounding_box()['width'] > 50)
        ok('checklist non salvata: messaggio rosso in basso, ancora lì dopo 6 secondi, la casella com\'era',
           testo == 'Checklist non salvata: il programma non risponde. Riprovare.' and rosso and visibile
           and casella.is_checked() == prima, (testo, rosso, visibile))
        x = zona.get_by_role('alert').get_by_role('button', name='Chiudi il messaggio')
        if x.count():
            x.first.click()
        ok('… e si chiude con la ×', x.count() == 0 and zona.get_by_role('alert').count() == 0 and visibile)
    finally:
        pg.unroute('**/checklist')
        err[:] = [e for e in err if 'Failed to load resource' not in e and 'ERR_FAILED' not in e]


def sezione(nome, fai, *argomenti):
    """Una parte della raccolta: se si ferma con un errore, la prova cade e le altre parti vanno avanti."""
    try:
        return fai(*argomenti)
    except Exception as e:
        ok('%s: fatta fino in fondo' % nome, False, repr(e)[:300])
        return None


with sync_playwright() as p:
    br = p.chromium.launch(executable_path=os.environ.get('CHROMIUM') or None)
    ctx = br.new_context(viewport={'width': 1366, 'height': 900}, locale='it-IT')
    ctx.add_init_script("try { localStorage.setItem('guida-benvenuto','2'); localStorage.setItem('guida-viste', '{\"*\":1}'); } catch (e) {}")
    pg = ctx.new_page()
    pg.set_default_timeout(10000)            # un pezzo che manca fa cadere la prova presto, non dopo 30 secondi
    pg.set_default_navigation_timeout(30000)
    domande = prepara_domande(pg)            # subito: ogni finestrella del browser passa da qui (nessuna è attesa)
    err = []
    pg.on('pageerror', lambda e: err.append(str(e)))
    pg.on('console', lambda m: err.append(m.text) if m.type == 'error' else None)

    # ------------------------------------------------ le domande, una per una, con il sì vero
    giro = [d_ripristina, d_importa_documento_paziente, d_cosa_da_fare, d_appunto, d_attesa, d_registro_dove,
            d_togli_turno_ambulatori, d_tipo_turno, d_persona, d_regola_e_allegato, d_modulo, d_tariffario,
            d_appuntamento, d_serie, d_sposta, d_anagrafiche, d_utente, d_cruscotto, d_file_rovinati, d_turni]
    rovinati = True
    for fai in giro:
        try:
            esito = fai(pg)
            if fai is d_file_rovinati:
                rovinati = esito
        except Exception as e:                      # una preparazione non riuscita: la prova cade, le altre vanno avanti
            ok('%s: preparata e fatta' % fai.__name__, False, repr(e)[:300])
            if domanda_aperta(pg).count():
                pg.keyboard.press('Escape')

    # ------------------------------------------------ ognuna delle domande del codice, fatta con il sì
    del_codice = domande_del_codice()
    turni_js = chiedi_di_turni()
    mancano = [(m, e) for m, e in del_codice
               if not any(m2 == m and re.fullmatch(e, t) for m2, t in FATTE)
               and not (m == 'autoriparazione.html' and not rovinati)]
    ok('ogni domanda dei modelli (%d, dal codice) fatta qui con il sì che ha cambiato i dati' % len(del_codice),
       len(del_codice) >= 30 and not mancano, mancano)
    fuori = [(m, t) for m, t in FATTE if m != 'turni.js' and not any(m2 == m and re.fullmatch(e, t) for m2, e in del_codice)]
    ok('nessuna domanda fatta qui fuori dall\'elenco del codice', not fuori, fuori)
    di_turni = [t for m, t in FATTE if m == 'turni.js']
    ok('le chiedi() di turni.js (%d, dal codice) fatte qui con il sì, ogni loro frase: %s' % (
       len(turni_js), ', '.join(x.strip() for c in turni_js for x in c)),
       len(turni_js) == 2 and all(c and all(any(t.startswith(x) for t in di_turni) for x in c) for c in turni_js)
       and all(any(t.startswith(x) for c in turni_js for x in c) for t in di_turni), (turni_js, di_turni))

    xid = sezione('la cosa da fare della prova', s_cosa_della_prova, pg)
    if xid:
        sezione('il segno non resta', s_segno, pg, xid)
        sezione('solo guardare', s_solo_guardare, pg, xid)
        sezione('il tasto Tab nella domanda', s_tab, pg, xid)
        sezione('la domanda nello schermo', s_schermo, pg, xid)
    sezione('la checklist rifiutata', s_checklist, pg, err)

    ok('nessun errore JavaScript', not err, err[:3])
    ok('nessuna finestrella del browser in tutto il giro', not domande.inattese and not domande.viste, domande.viste)
    br.close()
print('\n%d prove nel browser, %d superate' % (len(esiti), sum(esiti)))
sys.exit(0 if all(esiti) else 1)
