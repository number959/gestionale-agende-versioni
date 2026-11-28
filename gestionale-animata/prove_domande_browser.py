# -*- coding: utf-8 -*-
"""Le domande nella pagina, nel browser (tappa 3 della base, 28/11/2026), sul gestionale di prova di strumenti/demo.py:

    python strumenti/demo.py --porta 5001
    python prove_domande_browser.py http://127.0.0.1:5001

Fino alla 1.12 le domande «Eliminare…?» erano le finestrelle del browser (confirm). Dalla tappa 3 sono nella pagina:
una sola finestra (<dialog id="domanda">, _domanda.html) e un solo controllo (static/domande.js). Qui, per ogni domanda
che i dati di prova mostrano (le pagine le trova la prova, dai collegamenti):
- il clic sul bottone non manda niente e apre la domanda con il testo di sempre (data-conferma), il sì con il suo verbo
  e il no «No, torna indietro», con il fuoco sul no;
- «No, torna indietro» ed Esc non mandano niente, chiudono la domanda e rimettono il fuoco sul bottone;
- con il sì parte una richiesta sola, con gli stessi campi che il browser manderebbe premendo quel bottone (anche il
  suo nome e valore: «Elimina» di un appuntamento resta azione=elimina, non diventa «Salva») più risposta=si; la
  richiesta qui non arriva al programma (la prova risponde 204), così i dati di prova restano come sono; dopo, il segno
  non resta nel modulo e un altro clic chiede di nuovo;
- con un modulo «solo guardare» (data-solo-guardare) nessuna domanda;
- la domanda sta nello schermo e niente la copre, a 1366×657, 1024, 683 e 390 px;
- con la domanda aperta i tasti rapidi (frecce, G, Ctrl+Invio) non cambiano pagina;
- una domanda vera fino in fondo: una cosa da fare aggiunta e poi eliminata con il sì (il messaggio, e non c'è più);
- Turni: le due domande di chiedi() (sostituire e togliere più di 8 celle piene) in un mese lontano: con il no niente,
  con il sì il cambio; alla fine il mese torna vuoto;
- la checklist rifiutata: un messaggio rosso in basso, che resta finché si chiude (prima: una finestrella del browser);
- nessuna finestrella del browser in tutto il giro (prepara_domande), nessun errore JavaScript.
Le domande che i dati di prova non mostrano (copie da rimettere, file rovinati, messaggi in coda, serie, utenti degli
altri PC, importazione) le prova senza browser prove_domande.py, e alcune con il sì vero le altre raccolte nel browser
(prove_112, prove_18, prove_tariffari, prove_accessi)."""
import os
import random
import re
import sys
from datetime import date, timedelta
from urllib.parse import parse_qsl

from playwright.sync_api import sync_playwright

from aiuti_browser import (NO, domanda_aperta, indirizzo_di_prova, messaggi, messaggio_in_basso, prepara_domande,  # noqa: E402
                           rispondi, zona_messaggi)

B = indirizzo_di_prova(sys.argv)   # mai la porta 5000, quella del programma vero
esiti = []
OGGI = date.today()


def ok(n, c, d=''):
    esiti.append(bool(c))
    print(('OK ' if c else 'KO ') + n, '' if c else d)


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


def prova_domanda(pg, url, sel, nome):
    """Il giro completo di una domanda (vedi in testa), sulla pagina url, per il pezzo sel."""
    pg.goto(B + url)
    b = bottone_di(pg, sel)
    if not b.count():
        ok('%s: la domanda c\'è nella pagina %s' % (nome, url), False, sel)
        return None
    if b.get_attribute('type') == 'checkbox':
        return None
    # una casella obbligatoria (Ripristina: «confermo») va spuntata come farebbe la segreteria
    modulo = pg.locator(sel).first
    if modulo.evaluate("e => e.tagName") != 'FORM':
        modulo = b.locator('xpath=ancestor::form[1]')
    obbligatorie = modulo.locator('input[type="checkbox"][required]')
    for i in range(obbligatorie.count()):
        obbligatorie.nth(i).check()
    prima = b.evaluate(LEGGI)
    # il no
    with rispondi(pg, si=False) as d:
        partite = nessun_invio(pg, lambda: b.click())
    ok('%s: la domanda di sempre, il sì «%s», niente parte con «No, torna indietro»' % (nome, prima['verbo']),
       d.nella_pagina and d.testo == prima['testo'] and d.verbo == prima['verbo'] and not partite
       and domanda_aperta(pg).count() == 0 and b.evaluate(FUOCO), (d.testo, prima['testo'], d.verbo, partite))
    # Esc, e il fuoco sul no all'apertura
    partite = nessun_invio(pg, lambda: b.click(), attesa=100)
    aperta = domanda_aperta(pg)
    sul_no = aperta.count() == 1 and pg.evaluate(SUL_NO)
    partite += nessun_invio(pg, lambda: pg.keyboard.press('Escape'))
    ok('%s: all\'apertura il fuoco è sul no; Esc chiude, niente parte, il fuoco torna al bottone' % nome,
       sul_no and not partite and domanda_aperta(pg).count() == 0 and b.evaluate(FUOCO), (sul_no, partite))
    # il sì: l'invio che parte si ferma nella pagina (un ascoltatore di prova, l'ultimo a sentire «submit») e si guarda
    pg.evaluate("""() => { window.__inviati = [];
      if (!window.__ferma) { window.__ferma = (e) => { window.__inviati.push([...new FormData(e.target, e.submitter)]
        .filter(([k, v]) => typeof v === 'string')); e.preventDefault(); };
        window.addEventListener('submit', window.__ferma); } }""")
    qui = pg.url
    with rispondi(pg) as d:
        b.click()
    pg.wait_for_timeout(300)
    pg.wait_for_load_state()
    # se la pagina è cambiata, il modulo è partito senza passare dall'evento «submit» (form.submit()): niente da guardare
    inviati = pg.evaluate("() => window.__inviati || null") if pg.url == qui else None
    mandate = [(prima['azione'], 'POST', x) for x in (inviati or [])]
    attesi = sorted([tuple(x) for x in prima['campi']] + [('risposta', 'si')])
    arrivati = sorted(tuple(x) for x in mandate[0][2]) if len(mandate) == 1 else None
    ok('%s: con il sì una richiesta sola, con i campi del bottone premuto e risposta=si' % nome,
       d.nella_pagina and len(mandate) == 1 and mandate[0][1] == 'POST' and arrivati == attesi,
       (mandate, attesi))
    if inviati is None:
        pg.goto(B + url)
        b = bottone_di(pg, sel)
    dopo = b.evaluate(LEGGI) if b.count() else None
    with rispondi(pg, si=False) as d2:
        b.click()
    ok('%s: dopo il sì il segno non resta nel modulo, e un altro clic chiede di nuovo' % nome,
       dopo is not None and not dopo['segno'] and d2.testo == prima['testo'], (dopo, d2.testo))
    return prima


def trova(pg, pagina, espressione):
    """Il primo indirizzo che corrisponde all'espressione fra i collegamenti di una pagina."""
    t = pg.request.get(B + pagina).text()
    m = re.search(espressione, t)
    return m.group(0) if m else None


with sync_playwright() as p:
    br = p.chromium.launch(executable_path=os.environ.get('CHROMIUM') or None)
    ctx = br.new_context(viewport={'width': 1366, 'height': 900}, locale='it-IT')
    ctx.add_init_script("try { localStorage.setItem('guida-benvenuto','1'); localStorage.setItem('guida-viste', '{\"*\":1}'); } catch (e) {}")
    pg = ctx.new_page()
    domande = prepara_domande(pg)            # subito: ogni finestrella del browser passa da qui (nessuna è attesa)
    err = []
    pg.on('pageerror', lambda e: err.append(str(e)))
    pg.on('console', lambda m: err.append(m.text) if m.type == 'error' else None)

    # ------------------------------------------------ le domande dei dati di prova, una per tipo
    lunedi = OGGI - timedelta(days=OGGI.weekday())
    giro = [
        ('cosa da fare: Elimina', '/cose-da-fare', 'button[data-conferma="Eliminare?"]'),
        ('appunto: Elimina', '/da-confermare', 'button[data-conferma="Eliminare l\'appunto?"]'),
        ('cassa: Annulla (il pagamento)', None, 'button[data-conferma="Annullare il pagamento?"]'),
        ('registro di Dove si fa: Togli', '/dove-si-fa/registro', 'button[data-conferma="Togliere questa riga dal registro?"]'),
        ('pianificazione della settimana: la «×»', '/ambulatori/settimana/%s?struttura=1' % lunedi.isoformat(),
         'button[data-conferma^="Togliere "]'),
        ('tipi di turno: Elimina', None, 'form[data-conferma^="Eliminare il tipo "]'),
        ('persona dei turni: Elimina', None, 'form.elimina-persona[data-conferma]'),
        ('lista d\'attesa: Elimina', None, 'button[data-conferma="Togliere la richiesta dalla lista?"]'),
        ('regola email: Togli l\'allegato', None, 'button[data-conferma="Togliere questo allegato dall\'email?"]'),
        ('regola email: Elimina', None, 'button[form="elimina-regola"][data-conferma]'),
        ('modulo da stampare: Elimina', None, 'button[data-conferma="Eliminare il modulo?"]'),
        ('tariffario: Elimina il tariffario', None, 'form[data-conferma^="Eliminare il tariffario"]'),
        ('documento del paziente: Elimina', None, 'button[data-conferma="Eliminare il documento?"]'),
        ('appuntamento: Elimina', None, 'button[name="azione"][value="elimina"][data-conferma]'),
        ('appuntamento: Annulla il pagamento', None, 'button[data-conferma="Annullare il pagamento?"]'),
        ('anagrafiche, medico: Elimina', None, 'button[name="azione"][value="elimina"][data-conferma]'),
        ('anagrafiche, assenza: Elimina', '/anagrafiche/assenze/1', 'button[name="azione"][value="elimina"][data-conferma]'),
        ('anagrafiche, chiusura: Elimina', '/anagrafiche/chiusure/1', 'button[name="azione"][value="elimina"][data-conferma]'),
        ('spostamento a blocchi: Sposta i selezionati', None, 'button[data-conferma="Spostare gli appuntamenti selezionati?"]'),
        ('impostazioni: Ripristina una copia', '/impostazioni', 'form[data-conferma^="Rimettere la copia del "]'),
    ]
    # gli indirizzi che dipendono dai dati di prova: dai collegamenti delle pagine
    tipo = trova(pg, '/personale/tipi', r'/personale/tipi\?tipo=\d+')
    persona = trova(pg, '/personale/persone', r'/personale/persone/\d+')
    attesa = trova(pg, '/attesa', r'/attesa/\d+')
    regola = trova(pg, '/invii', r'/invii/regole/\d+')
    modulo = trova(pg, '/moduli', r'/moduli/\d+')
    tariffario = trova(pg, '/cassa/tariffari', r'/cassa/tariffari/\d+')
    medico = trova(pg, '/anagrafiche', r'/anagrafiche/medici/\d+')
    # un appuntamento pagato (Elimina e Annulla il pagamento): dalla cassa di oggi
    # (la cassa del giorno con un pagamento: i dati di prova pagano gli arrivati della settimana)
    pagato = cassa = None
    for k in range(-7, 8):
        u = '/cassa/%s?struttura=1' % (lunedi + timedelta(days=k)).isoformat()
        t_ = pg.request.get(B + u).text()
        if 'data-conferma="Annullare il pagamento?"' in t_:
            cassa = u
            for a_ in sorted(set(re.findall(r'/appuntamento/\d+', t_))):
                if 'data-conferma="Annullare il pagamento?"' in pg.request.get(B + a_).text():
                    pagato = a_
                    break
            break
    con_documento = None
    for pid in range(1, 15):
        if 'data-conferma="Eliminare il documento?"' in pg.request.get(B + '/pazienti/%d' % pid).text():
            con_documento = '/pazienti/%d' % pid
            break
    # lo spostamento a blocchi: il medico con più appuntamenti prenotati nei prossimi 14 giorni
    sposta = None
    for oid in range(1, 12):
        u = '/sposta?medico=%d&dal=%s&al=%s' % (oid, (OGGI + timedelta(days=1)).isoformat(), (OGGI + timedelta(days=14)).isoformat())
        if 'data-conferma="Spostare gli appuntamenti selezionati?"' in pg.request.get(B + u).text():
            sposta = u
            break
    indirizzi = {'tipi di turno: Elimina': tipo, 'persona dei turni: Elimina': persona, 'lista d\'attesa: Elimina': attesa,
                 'regola email: Togli l\'allegato': regola, 'regola email: Elimina': regola, 'modulo da stampare: Elimina': modulo,
                 'tariffario: Elimina il tariffario': tariffario, 'cassa: Annulla (il pagamento)': cassa, 'documento del paziente: Elimina': con_documento,
                 'appuntamento: Elimina': pagato, 'appuntamento: Annulla il pagamento': pagato,
                 'anagrafiche, medico: Elimina': medico, 'spostamento a blocchi: Sposta i selezionati': sposta}
    viste = {}
    for nome, url, sel in giro:
        url = url or indirizzi.get(nome)
        if not url:
            ok('%s: i dati di prova la mostrano' % nome, False, 'indirizzo non trovato')
            continue
        if nome.startswith('impostazioni') and 'data-conferma="Rimettere la copia del ' not in pg.request.get(B + url).text():
            print('-- %s: nei dati di prova non ci sono copie (la prova senza browser la fa)' % nome)
            continue
        viste[nome] = prova_domanda(pg, url, sel, nome)
    ok('le domande viste nel browser: almeno 19 tipi diversi', len([v for v in viste.values() if v]) >= 19,
       sorted(viste))
    ok('il sì dice il verbo: Elimina, Annulla il pagamento, Togli, Sposta',
       {v['verbo'] for v in viste.values() if v} >= {'Elimina', 'Annulla il pagamento', 'Togli', 'Sposta'},
       {v['verbo'] for v in viste.values() if v})
    app = viste.get('appuntamento: Elimina')
    ok('«Elimina» dell\'appuntamento manda azione=elimina (con form.submit() sarebbe diventato «Salva»)',
       app and ['azione', 'elimina'] in app['campi'], app and app['campi'][:6])

    # ------------------------------------------------ solo guardare: nessuna domanda
    pg.goto(B + '/cose-da-fare')
    sotto = pg.evaluate("""() => { const b = document.querySelector('button[data-conferma="Eliminare?"]'); const f = b.form;
      f.setAttribute('data-solo-guardare', 'Per prova: solo guardare.');
      f.addEventListener('submit', (e) => e.preventDefault(), true);      // come fa gestionale.js per questi moduli
      f.requestSubmit(b); return !!document.querySelector('dialog#domanda[open]'); }""")
    ok('un modulo «solo guardare» non fa la domanda', sotto is False, sotto)

    # ------------------------------------------------ la domanda nello schermo, niente la copre; i tasti rapidi fermi
    pg.goto(B + '/cose-da-fare')
    for larga, alta in ((1366, 657), (1024, 657), (683, 657), (390, 844)):
        pg.set_viewport_size({'width': larga, 'height': alta})
        b = pg.locator('button[data-conferma="Eliminare?"]').first
        b.scroll_into_view_if_needed()
        b.click()
        r = pg.evaluate("""() => { const d = document.getElementById('domanda'), q = d.getBoundingClientRect();
          const bottoni = [...d.querySelectorAll('button')];
          return {dentro: q.left >= 0 && q.top >= 0 && q.right <= innerWidth && q.bottom <= innerHeight,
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
    pg.set_viewport_size({'width': 1366, 'height': 900})

    # ------------------------------------------------ una domanda vera fino in fondo
    pg.goto(B + '/cose-da-fare')
    testo = 'Prova delle domande nella pagina %d' % random.Random().randint(1000, 9999)
    pg.locator('form[data-guida="cose-da-fare-nuova"] input[name="testo"]').fill(testo)
    with pg.expect_navigation():
        pg.locator('form[data-guida="cose-da-fare-nuova"] button[type="submit"]').click()
    riga = pg.locator('tr', has_text=testo)
    ok('la cosa da fare della prova c\'è', riga.count() == 1)
    partite = []
    pg.on('request', lambda r: partite.append(dict(parse_qsl(r.post_data or ''))) if r.method == 'POST' else None)
    with pg.expect_navigation():
        with rispondi(pg) as d:
            riga.get_by_role('button', name='Elimina', exact=True).click()
    ok('Elimina con il sì: la richiesta vera con risposta=si, la cosa da fare non c\'è più, nessun «Non è stato '
       'cambiato niente»', d.testo == 'Eliminare?' and partite and partite[0].get('risposta') == 'si' and
       pg.locator('tr', has_text=testo).count() == 0 and 'Non è stato cambiato niente' not in messaggi(pg),
       (d.testo, partite, messaggi(pg)))

    # ------------------------------------------------ Turni: chiedi() per più di 8 celle piene, in un mese lontano
    mese = date(OGGI.year + 9, random.Random().randint(1, 12), 1).strftime('%Y-%m')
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

    # ------------------------------------------------ la checklist rifiutata: rosso in basso, resta finché si chiude
    casella = None
    for settimana in range(5):
        pg.goto(B + '/sala/%s?giorni=7' % (OGGI + timedelta(days=7 * settimana)).isoformat())
        if pg.locator('form.checklist input[type="checkbox"]').count():
            casella = pg.locator('form.checklist input[type="checkbox"]').first
            break
    if casella is None:
        ok('la checklist c\'è nei dati di prova', False)
    else:
        pg.route('**/checklist', lambda r: r.abort())
        prima = casella.is_checked()
        partite = nessun_invio(pg, lambda: casella.click(), attesa=100)
        testo, rosso = messaggio_in_basso(pg)
        pg.wait_for_timeout(6500)
        zona = zona_messaggi(pg)                 # dalla tappa 3 la zona dei messaggi di tutti, in basso
        allarme = zona.get_by_role('alert') if zona.count() else None
        visibile = bool(allarme and allarme.count() and allarme.first.is_visible() and allarme.first.bounding_box()['width'] > 50)
        ok('checklist non salvata: messaggio rosso in basso, ancora lì dopo 6 secondi, la casella com\'era',
           testo == 'Checklist non salvata: il programma non risponde. Riprovare.' and rosso and visibile
           and casella.is_checked() == prima, (testo, rosso, visibile))
        zona.get_by_role('button', name='Chiudi il messaggio').first.click()
        ok('… e si chiude con la ×', zona.get_by_role('alert').count() == 0)
        pg.unroute('**/checklist')
        err[:] = [e for e in err if 'Failed to load resource' not in e and 'ERR_FAILED' not in e]

    ok('nessun errore JavaScript', not err, err[:3])
    ok('nessuna finestrella del browser in tutto il giro', not domande.inattese and not domande.viste, domande.viste)
    br.close()
print('\n%d prove nel browser, %d superate' % (len(esiti), sum(esiti)))
