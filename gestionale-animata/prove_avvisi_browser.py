# -*- coding: utf-8 -*-
"""La campanella e i messaggi in basso, nel browser (tappa 3 della base, 28/11/2026), sul gestionale di prova di
strumenti/demo.py:

    python strumenti/demo.py --porta 5001
    python prove_avvisi_browser.py http://127.0.0.1:5001

Non salva niente: «Fatto» e «Domani» li ferma la prova (risponde lei, come farebbe il programma), e l'unico modulo
mandato rimette in Impostazioni il testo che c'era già.

La campanella (_campanella.html, static/avvisi.js), al posto delle notifiche a scomparsa di prima:
- il numero è quello degli avvisi di /notifiche.json non chiusi, rosso se fra loro c'è un avviso rosso; il nome del
  bottone lo dice ai lettori di schermo («Avvisi: 9, di cui 2 urgenti»); gemelli: con gli avvisi del programma cambiati
  dalla prova (nessun rosso, nessuno) il numero e il nome seguono, e il pannello dice «Nessun avviso.»; aperto, il
  pannello mostra proprio gli avvisi di /notifiche.json, uno per uno (titolo, testo, collegamento, bottoni), prima i
  rossi;
- il pannello si apre da solo nella prima pagina della scheda del browser, senza prendere il fuoco e con l'annuncio per
  i lettori di schermo; ricaricando non si riapre (al più una volta ogni 2 ore, e gli avvisi sono visti); dopo 2 ore sì;
  si richiude da solo dopo 15 secondi, non con il mouse sopra (uscito il mouse, dopo 6): con l'orologio della pagina
  mandato avanti;
- con un clic si apre (il fuoco va nel pannello), Esc lo chiude e rimette il fuoco sulla campanella, un clic fuori lo
  chiude, il tasto Tab che esce dalla campanella lo chiude;
- la × chiude un avviso, che resta chiuso ricaricando (sessionStorage, come prima) e torna in una scheda nuova;
- «Fatto» e «Domani» mandano la richiesta di prima (POST con X-Richiesta: notifica) e tolgono l'avviso; se il programma
  dice di no (dagli altri PC «solo guardare») l'avviso resta e il motivo è un messaggio rosso in basso; se non risponde,
  lo stesso con «il programma non risponde»;
- nel riepilogo live la campanella c'è ma nascosta e gli avvisi non si chiedono; nel Modo schermo e nei fogli da
  stampare non c'è (gemello: in una pagina normale c'è).
I messaggi in basso (avvisa di static/avvisi.js, la funzione unica):
- un messaggio del programma dopo un'azione sta in basso, al centro della colonna, con «Chiudi il messaggio»; dopo 6
  secondi sparisce dallo schermo ma resta nella zona «Messaggi», senza bottoni; un errore del programma resta; nessuno
  dei due torna ricaricando;
- dagli script: gli errori e gli avvisi gialli restano, gli «ok» spariscono dopo 6 secondi (non con il mouse sopra);
  al più 4 sullo schermo; un «ok» nuovo toglie dallo schermo l'«ok» di prima; il bottone dell'azione («Annulla») fa la
  sua cosa e toglie il messaggio;
- nelle pagine senza menu (il Modo schermo) i messaggi restano in cima, fermi, come prima.
Tutto si cerca per ruolo e nome con gli aiuti di aiuti_browser.py (campanella, pannello_avvisi, zona_messaggi…)."""
import json
import os
import re
import sys
from datetime import date, datetime, timedelta

from playwright.sync_api import sync_playwright

from aiuti_browser import (AVVISI, TESTO_DEL_MESSAGGIO, aspetta_la_campanella, avvisi_della_campanella,  # noqa: E402
                           campanella, campanella_libera, indirizzo_di_prova, messaggi_scritti, pannello_avvisi,
                           prepara_domande, zona_messaggi)

B = indirizzo_di_prova(sys.argv)   # mai la porta 5000, quella del programma vero
esiti = []
OGGI = date.today()
PAGINA = '/giorno/%s?struttura=1' % OGGI.isoformat()


def ok(n, c, d=''):
    esiti.append(bool(c))
    print(('OK ' if c else 'KO ') + n, '' if c else d)


NUOVA = "try { localStorage.setItem('guida-benvenuto','1'); localStorage.setItem('guida-viste', '{\"*\":1}'); } catch (e) {}"
SOTTO_IL_MOUSE = "(e) => e.matches(':hover')"
# il colore di sfondo del numero e quello di un gettone, letti dal browser (rgb)
SFONDO = "(e) => getComputedStyle(e).backgroundColor"
GETTONE = """(nome) => { const d = document.createElement('span'); d.style.background = 'var(' + nome + ')';
  document.body.appendChild(d); const c = getComputedStyle(d).backgroundColor; d.remove(); return c; }"""
NUMERO = "() => { const n = document.querySelector('[data-cornice=\"campanella\"] button > span[aria-hidden]'); return n && !n.hidden ? n.textContent : null; }"


def numero_rosso(pg):
    n = campanella(pg).locator('span[aria-hidden="true"]')
    return n.evaluate(SFONDO) == pg.evaluate(GETTONE, '--v-rosso-pieno')


def lista_del_programma(pg):
    return pg.evaluate("(u) => fetch(u).then(r => r.json())", pannello_avvisi(pg, anche_nascosto=True).get_attribute('data-indirizzo'))


def nome_atteso(lista):
    rossi = len([x for x in lista if x['livello'] == 'errore'])
    n = len(lista)
    if not n:
        return 'Avvisi: nessuno'
    if not rossi:
        return 'Avvisi: %d' % n
    if rossi == n:
        return 'Avvisi: 1, urgente' if n == 1 else 'Avvisi: %d, tutti urgenti' % n
    return 'Avvisi: %d, di cui %d %s' % (n, rossi, 'urgente' if rossi == 1 else 'urgenti')


def fuoco(pg):
    return pg.evaluate("document.activeElement ? (document.activeElement.id || document.activeElement.tagName) : null")


def aperto(pg):
    return pannello_avvisi(pg).count() == 1


def larghezza(loc):
    b = loc.bounding_box()
    return b['width'] if b else 0


with sync_playwright() as p:
    br = p.chromium.launch(executable_path=os.environ.get('CHROMIUM') or None)
    err = []
    domande = []

    def scheda(ctx, ferma=True):
        pg = ctx.new_page()
        if ferma:
            domande.append(prepara_domande(pg))     # anche: il pannello non si apre da solo (ferma_la_campanella)
        pg.on('pageerror', lambda e: err.append(str(e)))
        pg.on('console', lambda m: err.append(m.text) if m.type == 'error' else None)
        return pg

    ctx = br.new_context(viewport={'width': 1366, 'height': 657})
    ctx.add_init_script(NUOVA)

    # ------------------------------------------------ 1. il numero e il nome
    pg = scheda(ctx)
    pg.goto(B + PAGINA)
    ok('la campanella chiede gli avvisi e li conta', aspetta_la_campanella(pg))
    lista = lista_del_programma(pg)
    rossi = [x for x in lista if x['livello'] == 'errore']
    ok('i dati di prova hanno avvisi rossi e normali (%d, %d rossi)' % (len(lista), len(rossi)), rossi and len(rossi) < len(lista))
    ok('il numero è quello degli avvisi del programma', pg.evaluate(NUMERO) == str(len(lista)), (pg.evaluate(NUMERO), len(lista)))
    ok('il nome della campanella lo dice ai lettori di schermo: «%s»' % nome_atteso(lista),
       campanella(pg).get_attribute('aria-label') == nome_atteso(lista), campanella(pg).get_attribute('aria-label'))
    ok('il numero è rosso (ci sono avvisi rossi)', numero_rosso(pg))
    ok('chiuso, il pannello non si vede (per ruolo non c\'è) e la campanella dice che è chiuso',
       not aperto(pg) and pannello_avvisi(pg, anche_nascosto=True).count() == 1 and
       campanella(pg).get_attribute('aria-expanded') == 'false')
    # gemelli: gli avvisi del programma cambiati dalla prova (nessun rosso; nessuno)
    senza_rossi = [x for x in lista if x['livello'] != 'errore']
    pg.route('**/notifiche.json*', lambda r: r.fulfill(status=200, content_type='application/json', body=json.dumps(senza_rossi)))
    pg.reload()
    aspetta_la_campanella(pg)
    ok('gemello: senza avvisi rossi il numero segue e non è rosso, il nome senza «urgenti»',
       pg.evaluate(NUMERO) == str(len(senza_rossi)) and not numero_rosso(pg) and
       campanella(pg).get_attribute('aria-label') == 'Avvisi: %d' % len(senza_rossi),
       (pg.evaluate(NUMERO), numero_rosso(pg), campanella(pg).get_attribute('aria-label')))
    pg.unroute('**/notifiche.json*')
    pg.route('**/notifiche.json*', lambda r: r.fulfill(status=200, content_type='application/json', body='[]'))
    pg.reload()
    aspetta_la_campanella(pg)
    campanella(pg).click()
    ok('gemello: nessun avviso, niente numero, «Avvisi: nessuno» e nel pannello «Nessun avviso.»',
       pg.evaluate(NUMERO) is None and campanella(pg).get_attribute('aria-label') == 'Avvisi: nessuno' and
       pannello_avvisi(pg).get_by_text('Nessun avviso.').is_visible() and avvisi_della_campanella(pg).count() == 0,
       (pg.evaluate(NUMERO), campanella(pg).get_attribute('aria-label')))
    pg.unroute('**/notifiche.json*')
    pg.close()

    # ------------------------------------------------ 2. il pannello si apre da solo (con l'orologio della pagina)
    # qui il pannello si deve aprire da solo: prima di prepara_domande la scheda dice di essere libera (aiuti_browser,
    # campanella_libera). L'orologio vale per tutto il contesto del browser: un contesto a parte
    ctx_orologio = br.new_context(viewport={'width': 1366, 'height': 657})
    ctx_orologio.add_init_script(NUOVA)
    pg = scheda(ctx_orologio, ferma=False)
    pg.add_init_script("try { sessionStorage.setItem('prova-campanella-ferma', 'libera'); } catch (e) {}")
    domande.append(prepara_domande(pg))
    pg.clock.install(time=datetime.now())

    def vai(indirizzo):
        """La pagina, con l'orologio fermo: poi il tempo passa solo con run_for (la richiesta degli avvisi parte
        0,8 secondi dopo la pagina, l'annuncio 0,1 secondi dopo l'apertura)."""
        pg.goto(B + indirizzo)
        pg.clock.pause_at(datetime.fromtimestamp(pg.evaluate('Date.now()') / 1000 + 1))
        pg.clock.run_for(200)
        aspetta_la_campanella(pg)
        pg.clock.run_for(300)

    def viste():
        return json.loads(pg.evaluate("sessionStorage.getItem('notifiche-viste')") or '{}')

    def si_vedono():
        """Le chiavi degli avvisi che si vedono nel pannello aperto, nel loro ordine (dal titolo e dal testo)."""
        per_testo = {(n['titolo'], n['testo']): n['chiave'] for n in lista}
        return [per_testo.get((li.locator('b').inner_text(), li.get_by_role('link').inner_text()))
                for li in avvisi_della_campanella(pg).all()]

    def tutti_gli_avvisi():
        return pannello_avvisi(pg).get_by_role('button', name=re.compile(r'^Tutti gli avvisi \(\d+\)$'))

    ordine = [x['chiave'] for x in lista if x['livello'] == 'errore'] + [x['chiave'] for x in lista if x['livello'] != 'errore']
    vai(PAGINA)
    annuncio = pg.evaluate("() => document.getElementById('notifiche-annuncio').textContent")
    ok('nella prima pagina della scheda il pannello si apre da solo, senza prendere il fuoco, e lo annuncia',
       aperto(pg) and avvisi_della_campanella(pg).count() >= 1 and fuoco(pg) in ('BODY', None) and
       re.match(r'^\d+ avvis[oi] nuov[oi] nella campanella', annuncio), (aperto(pg), fuoco(pg), annuncio))
    primi = si_vedono()
    ok('aperto da solo mostra solo gli avvisi nuovi, al più 4, prima i rossi (come le notifiche di prima), e «Tutti gli '
       'avvisi (%d)»' % len(lista), len(lista) > 4 and primi == ordine[:4] and tutti_gli_avvisi().count() == 1 and
       tutti_gli_avvisi().inner_text() == 'Tutti gli avvisi (%d)' % len(lista), (primi, ordine[:4], tutti_gli_avvisi().count()))
    ok('aperto, gli avvisi che si vedono risultano visti, gli altri no', sorted(viste()) == sorted(primi), sorted(viste()))
    pg.mouse.move(400, 400)
    pg.clock.run_for(14000)
    ok('dopo 14 secondi è ancora aperto', aperto(pg))
    pg.clock.run_for(1500)
    ok('dopo 15 secondi si richiude da solo', not aperto(pg))
    # gli altri nuovi alle pagine dopo, 4 alla volta (come le notifiche di prima), finché sono stati visti tutti; un clic
    # sulla campanella chiude il pannello anche quando si è aperto da solo
    visti_poi, clic_chiude = [], None
    for _ in range(5):
        vai(PAGINA)
        if not aperto(pg):
            break
        visti_poi.append(si_vedono())
        if clic_chiude is None:
            campanella(pg).click()
            clic_chiude = not aperto(pg) and fuoco(pg) == 'campanella'
        else:
            pg.keyboard.press('Escape')
    ok('alle pagine dopo si apre da solo con gli altri nuovi, 4 alla volta, finché sono stati visti tutti',
       [k for v in [primi] + visti_poi for k in v] == ordine and all(1 <= len(v) <= 4 for v in visti_poi) and
       sorted(viste()) == sorted(ordine), (visti_poi, ordine))
    ok('un clic sulla campanella chiude il pannello aperto da solo (al primo clic), e il fuoco resta sulla campanella',
       clic_chiude, clic_chiude)
    ok('gemello: visti tutti, ricaricando non si riapre da solo', not aperto(pg))
    # gli avvisi visti più di 2 ore fa tornano nuovi, ma il pannello si apre da solo per loro al più una volta ogni 2 ore
    pg.evaluate("""(chiavi) => { const v = {}; chiavi.forEach(k => { v[k] = Date.now() - 2 * 3600 * 1000 - 60000; });
        sessionStorage.setItem('notifiche-viste', JSON.stringify(v));
        sessionStorage.setItem('campanella-da-sola', JSON.stringify(Date.now() - 3600 * 1000)); }""", ordine)
    vai(PAGINA)
    ok('gli avvisi visti più di 2 ore fa, con il pannello aperto da solo un\'ora fa: non si riapre (al più una volta '
       'ogni 2 ore)', not aperto(pg))
    pg.evaluate("sessionStorage.setItem('campanella-da-sola', JSON.stringify(Date.now() - 2 * 3600 * 1000 - 60000))")
    vai(PAGINA)
    ok('gemello: due ore dopo si apre di nuovo da solo, con loro', aperto(pg) and si_vedono() == ordine[:4], si_vedono())
    # con il mouse sopra resta; uscito il mouse, si richiude dopo 6 secondi
    pannello_avvisi(pg).hover()
    pg.clock.run_for(20000)
    ok('con il mouse sopra resta aperto (20 secondi)', aperto(pg))
    pg.mouse.move(400, 400)
    pg.clock.run_for(5000)
    ok('uscito il mouse, dopo 5 secondi è ancora aperto', aperto(pg))
    pg.clock.run_for(1500)
    ok('… e dopo 6 si richiude', not aperto(pg))
    # gemello: con gli avvisi già visti (da poco) e due ore passate dall'ultima volta, non si apre (niente di nuovo)
    pg.evaluate("""(chiavi) => { const v = {}; chiavi.forEach(k => { v[k] = Date.now(); });
        sessionStorage.setItem('notifiche-viste', JSON.stringify(v));
        sessionStorage.setItem('campanella-da-sola', JSON.stringify(Date.now() - 3 * 3600 * 1000)); }""", ordine)
    vai(PAGINA)
    ok('gemello: due ore dopo ma con gli avvisi già visti non si apre da solo', not aperto(pg))

    # un avviso nuovo che arriva dopo, con la richiesta ogni 5 minuti (la risposta del programma la cambia la prova):
    # prima dei 5 minuti il numero non cambia; dopo cresce, ed è rosso perché l'avviso nuovo è rosso; e il pannello si
    # apre da solo con lui, anche se si era aperto da poco: un avviso mai visto non passa inosservato
    senza_rossi = [x for x in lista if x['livello'] != 'errore']
    arrivato = {'chiave': 'prova-avviso-nuovo', 'titolo': 'Messaggi non partiti', 'livello': 'errore', 'azioni': [],
                'testo': 'Un avviso arrivato dopo, inventato dalla prova (Fittizi Mario).', 'link': '/invii'}
    risposta = {'lista': senza_rossi}
    pg.route('**/notifiche.json*', lambda r: r.fulfill(status=200, content_type='application/json',
                                                        body=json.dumps(risposta['lista'])))
    pg.evaluate("sessionStorage.setItem('campanella-da-sola', JSON.stringify(Date.now()))")
    vai(PAGINA)
    ok('(con gli avvisi già visti e il pannello aperto da solo adesso: chiuso, il numero non rosso)',
       not aperto(pg) and pg.evaluate(NUMERO) == str(len(senza_rossi)) and not numero_rosso(pg),
       (aperto(pg), pg.evaluate(NUMERO)))
    risposta['lista'] = senza_rossi + [arrivato]
    pg.clock.run_for(4 * 60 * 1000 + 50 * 1000)
    ok('gemello: prima dei 5 minuti la campanella non richiede gli avvisi (il numero è lo stesso, il pannello chiuso)',
       pg.evaluate(NUMERO) == str(len(senza_rossi)) and not numero_rosso(pg) and not aperto(pg), pg.evaluate(NUMERO))
    pg.clock.run_for(15 * 1000)
    for _ in range(50):                    # la risposta arriva con il tempo vero; poi l'annuncio, 0,1 secondi dopo
        if pg.evaluate(NUMERO) != str(len(senza_rossi)):
            break
        pg.wait_for_timeout(100)
    pg.clock.run_for(300)
    ok('dopo 5 minuti li richiede: il numero cresce ed è rosso (l\'avviso nuovo è rosso)',
       pg.evaluate(NUMERO) == str(len(senza_rossi) + 1) and numero_rosso(pg), pg.evaluate(NUMERO))
    ok('l\'avviso mai visto apre il pannello da solo anche entro le 2 ore, con lui solo, e lo annuncia',
       aperto(pg) and pannello_avvisi(pg).get_attribute('data-da-solo') is not None and
       [li.locator('b').inner_text() for li in avvisi_della_campanella(pg).all()] == ['Messaggi non partiti'] and
       pg.evaluate("() => document.getElementById('notifiche-annuncio').textContent").startswith('1 avviso nuovo'),
       (aperto(pg), avvisi_della_campanella(pg).count()))
    # «Tutti gli avvisi (N)» apre l'elenco intero, con il fuoco nel pannello
    riga_tutti = tutti_gli_avvisi().count() == 1
    if riga_tutti:
        tutti_gli_avvisi().click()
    ok('«Tutti gli avvisi (%d)» mostra l\'elenco intero, e il fuoco va nel pannello' % (len(senza_rossi) + 1),
       riga_tutti and avvisi_della_campanella(pg).count() == len(senza_rossi) + 1 and fuoco(pg) == 'notifiche' and
       pannello_avvisi(pg).get_attribute('data-da-solo') is None and tutti_gli_avvisi().count() == 0,
       (avvisi_della_campanella(pg).count(), fuoco(pg)))
    pg.keyboard.press('Escape')
    pg.unroute('**/notifiche.json*')

    # una domanda fatta con la tastiera mentre il pannello si è aperto da solo: Esc è della domanda (vale no), non del
    # pannello. Il pannello aperto da solo non si chiude con un tasto, solo con un clic fuori: con la tastiera si va su
    # «Elimina», Invio, ed Esc
    campanella_libera(pg)
    mandate = []
    pg.on('request', lambda q: mandate.append(q.url) if q.method == 'POST' else None)
    vai('/cose-da-fare')
    elimina = pg.get_by_role('main').get_by_role('button', name='Elimina', exact=True)
    ok('(Cose da fare: il pannello si è aperto da solo, e c\'è «Elimina»)', aperto(pg) and elimina.count() >= 1,
       (aperto(pg), elimina.count()))
    if elimina.count():
        elimina.first.focus()
        pg.keyboard.press('Enter')
        domanda_su = pg.get_by_role('alertdialog').count() == 1
        pg.keyboard.press('Escape')
        ok('con il pannello aperto da solo, Esc chiude la domanda fatta con la tastiera e non manda niente',
           domanda_su and pg.get_by_role('alertdialog').count() == 0 and not mandate and
           pg.evaluate("document.activeElement && document.activeElement.textContent.trim()") == 'Elimina',
           (domanda_su, pg.get_by_role('alertdialog').count(), mandate))
    # quanto restano gli «ok» (con l'orologio della pagina, il mouse lontano dai messaggi): 6 secondi i corti; i lunghi
    # 1 secondo in più ogni 15 caratteri oltre gli 80 (prima restavano in cima fino alla pagina dopo); almeno 9 secondi
    # quelli con un bottone, come «Annulla» dopo «Segna» in Dove si fa (prima 9 secondi)
    pg.keyboard.press('Escape')
    vai(PAGINA)
    if aperto(pg):
        pg.keyboard.press('Escape')
    pg.mouse.move(400, 200)
    LUNGO = ('Calcolato 1 codice fiscale dai dati (prima, la copia di sicurezza agende-2026-11-29_013325-prima-dei-'
             'codici-fiscali.db): vanno controllati sulla tessera sanitaria quando il paziente viene.')
    durate = {}
    for nome_, chiamata in (('corto', "window.avvisa('Salvato.', 'ok')"),
                            ('con Annulla', "window.avvisa('Segnato nel registro: prova di Fittizi Mario.', 'ok', "
                                            "{etichetta: 'Annulla', fai: function () {}})"),
                            ('lungo', "window.avvisa(%s, 'ok')" % json.dumps(LUNGO))):
        pg.evaluate('() => { %s; }' % chiamata)
        m = messaggi_scritti(pg, 'ok').last
        passati = 0
        while larghezza(m) > 1 and passati < 30000:
            pg.clock.run_for(500)
            passati += 500
        durate[nome_] = passati
    attesa_lungo = 6000 + -(-(len(LUNGO) - 80) // 15) * 1000
    ok('un «ok» corto sparisce dopo 6 secondi', 6000 <= durate['corto'] <= 6500, durate)
    ok('un «ok» con «Annulla» resta almeno 9 secondi (come in Dove si fa)', 9000 <= durate['con Annulla'] <= 9500, durate)
    ok('un «ok» lungo (%d caratteri) resta %d secondi, il tempo di leggerlo' % (len(LUNGO), attesa_lungo // 1000),
       attesa_lungo <= durate['lungo'] <= attesa_lungo + 500, durate)
    ctx_orologio.close()

    # ------------------------------------------------ 3. aprire e chiudere: clic, Esc, clic fuori, tasto Tab
    pg = scheda(ctx)
    pg.goto(B + PAGINA)
    ok('(la campanella ha chiesto gli avvisi)', aspetta_la_campanella(pg))
    campanella(pg).click()
    ok('un clic apre il pannello «%s»: il fuoco va nel pannello, la campanella dice che è aperto' % AVVISI,
       aperto(pg) and fuoco(pg) == 'notifiche' and campanella(pg).get_attribute('aria-expanded') == 'true',
       (aperto(pg), fuoco(pg)))
    ok('nel pannello ogni avviso è una voce dell\'elenco, con il collegamento e la × con il suo nome',
       avvisi_della_campanella(pg).count() == len(lista) and avvisi_della_campanella(pg).get_by_role('link').count() == len(lista) and
       pannello_avvisi(pg).get_by_role('button', name=re.compile(r"^Chiudi l'avviso «")).count() == len(lista),
       avvisi_della_campanella(pg).count())
    ok('prima gli avvisi rossi', [x.get_attribute('data-livello') for x in avvisi_della_campanella(pg).all()][:len(rossi)] ==
       ['errore'] * len(rossi))
    # quello che dice /notifiche.json, avviso per avviso: titolo, testo, collegamento, bottoni, nell'ordine (prima i
    # rossi, poi gli altri, ognuno nell'ordine del programma)
    attesi = [(n['titolo'], n['testo'], n['link'], [x['etichetta'] for x in n['azioni']])
              for n in [x for x in lista if x['livello'] == 'errore'] + [x for x in lista if x['livello'] != 'errore']]
    visti = pg.evaluate("""() => [...document.querySelectorAll('#notifiche li')].map(li => [
        li.querySelector('b').textContent, li.querySelector('a').textContent, li.querySelector('a').getAttribute('href'),
        [...li.querySelectorAll('button')].map(b => b.textContent.trim()).filter(t => t)])""")
    ok('il pannello mostra quello che dice /notifiche.json: titolo, testo, collegamento e bottoni di ogni avviso, '
       'nell\'ordine', [tuple(x[:3]) + (x[3],) for x in visti] == attesi, (visti[:3], attesi[:3]))
    pg.keyboard.press('Escape')
    ok('Esc chiude il pannello e rimette il fuoco sulla campanella',
       not aperto(pg) and fuoco(pg) == 'campanella' and campanella(pg).get_attribute('aria-expanded') == 'false', fuoco(pg))
    ok('il nome della campanella è anche nel suo title (si vede passandoci sopra con il mouse)',
       campanella(pg).get_attribute('title') == campanella(pg).get_attribute('aria-label') == nome_atteso(lista),
       (campanella(pg).get_attribute('title'), campanella(pg).get_attribute('aria-label')))
    campanella(pg).click()
    chiudi_tutto = pannello_avvisi(pg).get_by_role('button', name='Chiudi gli avvisi', exact=True)
    ok('in alto nel pannello la × «Chiudi gli avvisi», accanto al titolo', chiudi_tutto.count() == 1 and
       abs(chiudi_tutto.bounding_box()['y'] - pannello_avvisi(pg).get_by_role('heading', name=AVVISI).bounding_box()['y']) < 20)
    presente = chiudi_tutto.count() == 1
    if presente:
        chiudi_tutto.click()
    ok('… la × chiude il pannello e rimette il fuoco sulla campanella', presente and not aperto(pg) and
       fuoco(pg) == 'campanella', fuoco(pg))
    if aperto(pg):
        pg.keyboard.press('Escape')
    campanella(pg).click()
    pg.get_by_role('main').get_by_role('heading').first.click()
    ok('un clic fuori lo chiude', not aperto(pg))
    campanella(pg).click()
    campanella(pg).click()
    ok('un altro clic sulla campanella lo chiude', not aperto(pg))
    campanella(pg).click()
    for _ in range(60):                              # con il tasto Tab fino a uscire dalla campanella
        pg.keyboard.press('Tab')
        if not pg.evaluate("!!document.activeElement.closest('[data-cornice=\"campanella\"]')"):
            break
    ok('il tasto Tab passa per gli avvisi e, uscito dalla campanella, la chiude', not aperto(pg), fuoco(pg))

    # ------------------------------------------------ 4. la × chiude un avviso, anche ricaricando, non in un'altra scheda
    campanella(pg).click()
    primo = avvisi_della_campanella(pg).first
    titolo = primo.locator('b').inner_text()
    primo.get_by_role('button', name="Chiudi l'avviso «%s»" % titolo).click()
    ok('la × toglie l\'avviso, e il numero scende', avvisi_della_campanella(pg).count() == len(lista) - 1 and
       pg.evaluate(NUMERO) == str(len(lista) - 1), (avvisi_della_campanella(pg).count(), pg.evaluate(NUMERO)))
    ok('il fuoco va all\'avviso dopo', pg.evaluate("!!document.activeElement.closest('#notifiche')"), fuoco(pg))
    pg.reload()
    aspetta_la_campanella(pg)
    ok('ricaricando l\'avviso chiuso resta chiuso (finché la scheda è aperta)', pg.evaluate(NUMERO) == str(len(lista) - 1), pg.evaluate(NUMERO))
    altra = scheda(ctx)
    altra.goto(B + PAGINA)
    aspetta_la_campanella(altra)
    ok('gemello: in una scheda nuova torna', altra.evaluate(NUMERO) == str(len(lista)), altra.evaluate(NUMERO))
    altra.close()

    # ------------------------------------------------ 5. Fatto e Domani (la prova risponde al posto del programma)
    con_azioni = [x for x in lista if x.get('azioni')]
    ok('nei dati di prova ci sono avvisi con «Fatto» e «Domani» (cose da fare)', con_azioni)
    if con_azioni:
        mandate = []

        def rispondi_ok(r):
            mandate.append((r.request.method, r.request.url, r.request.headers.get('x-richiesta')))
            r.fulfill(status=200, content_type='application/json', body='{"ok": true}')
        pg.route('**/cose-da-fare/**', rispondi_ok)
        campanella(pg).click()
        voce = avvisi_della_campanella(pg).filter(has_text=con_azioni[0]['testo'][:20]).first
        prima = avvisi_della_campanella(pg).count()
        voce.get_by_role('button', name='Fatto', exact=True).click()
        pg.wait_for_timeout(300)
        atteso = con_azioni[0]['azioni'][0]['url']
        ok('«Fatto» manda la richiesta di prima (POST, X-Richiesta: notifica) e toglie l\'avviso',
           mandate and mandate[0][0] == 'POST' and mandate[0][1].endswith(atteso) and mandate[0][2] == 'notifica' and
           avvisi_della_campanella(pg).count() == prima - 1, (mandate, atteso, avvisi_della_campanella(pg).count()))
        pg.unroute('**/cose-da-fare/**')
        motivo = 'Per «Segreteria» questo utente può solo guardare: non si salva niente.'
        pg.route('**/cose-da-fare/**', lambda r: r.fulfill(status=403, content_type='application/json',
                                                             body=json.dumps({'errore': motivo})))
        voce = avvisi_della_campanella(pg).filter(has=pg.get_by_role('button', name='Domani', exact=True)).first
        prima = avvisi_della_campanella(pg).count()
        voce.get_by_role('button', name='Domani', exact=True).click()
        pg.wait_for_timeout(400)
        ultimo = messaggi_scritti(pg).last
        ok('«Domani» rifiutato dal programma: l\'avviso resta e il motivo è un messaggio rosso in basso',
           avvisi_della_campanella(pg).count() == prima and ultimo.evaluate(TESTO_DEL_MESSAGGIO) == 'Avviso non aggiornato: ' + motivo
           and ultimo.get_attribute('data-livello') == 'errore', (avvisi_della_campanella(pg).count(), ultimo.evaluate(TESTO_DEL_MESSAGGIO)))
        pg.unroute('**/cose-da-fare/**')
        pg.route('**/cose-da-fare/**', lambda r: r.abort())
        if not aperto(pg):
            campanella(pg).click()
        voce = avvisi_della_campanella(pg).filter(has=pg.get_by_role('button', name='Domani', exact=True)).first
        voce.get_by_role('button', name='Domani', exact=True).click()
        pg.wait_for_timeout(400)
        ok('gemello: il programma che non risponde, lo stesso con «il programma non risponde»',
           avvisi_della_campanella(pg).count() == prima and 'il programma non risponde' in messaggi_scritti(pg).last.evaluate(TESTO_DEL_MESSAGGIO))
        pg.unroute('**/cose-da-fare/**')
        err[:] = [e for e in err if 'Failed to load resource' not in e and 'ERR_FAILED' not in e]

        # con la tastiera, in una scheda nuova (tutti gli avvisi): Invio su «Fatto» e su «Domani» porta il fuoco
        # all'avviso dopo, nel pannello che resta aperto (prima il bottone si spegneva e il fuoco finiva sul body);
        # Esc poi chiude il pannello e rimette il fuoco sulla campanella. Il gemello è la ×, con Invio
        tk = scheda(ctx)
        tk.goto(B + PAGINA)
        aspetta_la_campanella(tk)
        tk.route('**/cose-da-fare/**', lambda r: r.fulfill(status=200, content_type='application/json', body='{"ok": true}'))
        DOVE_FUOCO = """() => { const a = document.activeElement; const li = a && a.closest('#notifiche li');
            return {nel_pannello: !!(a && a.closest('#notifiche')), tag: a ? a.tagName : null,
                    avviso: li ? li.querySelector('b').textContent + ' ' + li.querySelector('a').textContent.slice(0, 20) : null}; }"""
        esiti_tastiera = []
        for bottone, avviso_ in (('Fatto', con_azioni[0]), ('Domani', con_azioni[-1])):
            campanella(tk).focus()
            if pannello_avvisi(tk).count() == 0:
                tk.keyboard.press('Enter')
            voce = avvisi_della_campanella(tk).filter(has_text=avviso_['testo'][:20]).first
            prima = avvisi_della_campanella(tk).count()
            voce.get_by_role('button', name=bottone, exact=True).focus()
            tk.keyboard.press('Enter')
            tk.wait_for_timeout(400)
            dove_ = tk.evaluate(DOVE_FUOCO)
            esiti_tastiera.append((bottone, avvisi_della_campanella(tk).count() == prima - 1 and dove_['nel_pannello'] and
                                   dove_['avviso'] is not None and avviso_['testo'][:20] not in dove_['avviso'], dove_))
        for bottone, va, dove_ in esiti_tastiera:
            ok('«%s» con Invio: l\'avviso va via e il fuoco va all\'avviso dopo, nel pannello aperto (non sul body)' % bottone,
               va and aperto(tk), dove_)
        tk.keyboard.press('Tab')
        ok('… il tasto Tab dopo resta nel pannello', tk.evaluate(DOVE_FUOCO)['nel_pannello'] and aperto(tk), tk.evaluate(DOVE_FUOCO))
        tk.keyboard.press('Escape')
        ok('… ed Esc chiude il pannello e rimette il fuoco sulla campanella', not aperto(tk) and
           tk.evaluate("document.activeElement.id") == 'campanella', tk.evaluate("document.activeElement.id"))
        if not aperto(tk):
            campanella(tk).click()
        x = avvisi_della_campanella(tk).first.get_by_role('button', name=re.compile(r"^Chiudi l'avviso «"))
        if x.count():
            x.focus()
            tk.keyboard.press('Enter')
            tk.wait_for_timeout(200)
        ok('gemello: la × con Invio porta il fuoco all\'avviso dopo', x.count() and tk.evaluate(DOVE_FUOCO)['avviso'] is not None,
           tk.evaluate(DOVE_FUOCO))
        tk.unroute('**/cose-da-fare/**')
        tk.close()

    # ------------------------------------------------ 6. riepilogo live, Modo schermo, fogli da stampare
    richieste = []
    pg.on('request', lambda q: richieste.append(q.url) if '/notifiche' in q.url else None)
    pg.goto(B + '/riepilogo-live?struttura=1')
    pg.wait_for_timeout(1500)
    ok('riepilogo live: la campanella c\'è ma nascosta, e gli avvisi non si chiedono',
       pg.locator('[data-cornice="campanella"]').count() == 1 and campanella(pg).count() == 0 and not richieste,
       (campanella(pg).count(), richieste))
    pg.goto(B + '/riepilogo-live?struttura=1&schermo=1')
    pg.wait_for_timeout(1200)
    ok('Modo schermo: niente campanella e nessuna richiesta degli avvisi',
       pg.locator('[data-cornice="campanella"]').count() == 0 and not richieste, richieste)
    pg.goto(B + '/conferme')
    pg.wait_for_timeout(1200)
    ok('gemello: in una pagina normale la campanella c\'è e chiede gli avvisi', campanella(pg).count() == 1 and richieste, richieste)
    # i messaggi nelle pagine senza menu: in cima, fermi, come prima
    pg.goto(B + '/riepilogo-live?struttura=1&schermo=1')
    pg.evaluate("window.avvisa('Prova di un messaggio senza menu.', 'ok')")
    pg.wait_for_timeout(200)
    fermo = zona_messaggi(pg).evaluate("(z) => getComputedStyle(z).position")
    ok('nelle pagine senza menu i messaggi restano in cima, fermi', fermo != 'fixed', fermo)

    # ------------------------------------------------ 7. i messaggi del programma, in basso
    # la zona c'è anche vuota, così i lettori di schermo la conoscono prima del primo messaggio (gemello: nel Modo
    # schermo, senza menu, non c'è finché uno script non manda un messaggio)
    pg.goto(B + '/conferme')
    ok('nelle pagine con il menu la zona «Messaggi» c\'è anche vuota', zona_messaggi(pg).count() == 1 and messaggi_scritti(pg).count() == 0)
    pg.goto(B + '/riepilogo-live?struttura=1&schermo=1')
    ok('gemello: nel Modo schermo no', zona_messaggi(pg).count() == 0)
    pg.goto(B + '/impostazioni')
    campo = pg.locator('textarea[name="testo"]')
    campo.fill(campo.input_value())                       # lo stesso testo: niente cambia
    with pg.expect_navigation():
        campo.locator('xpath=ancestor::form').locator('button[type="submit"]').first.click()
    m = messaggi_scritti(pg).first
    b = m.bounding_box()
    lato = pg.locator('[data-cornice="menu"]').bounding_box()
    z = zona_messaggi(pg).bounding_box()
    ok('il messaggio del programma è in basso, al centro della colonna, con «Chiudi il messaggio»',
       b and b['y'] + b['height'] > 657 - 60 and abs(z['x'] - lato['x'] - lato['width']) < 1 and
       abs(b['x'] + b['width'] / 2 - (z['x'] + z['width'] / 2)) < 3 and
       m.get_by_role('button', name='Chiudi il messaggio').count() == 1, (b, z, lato))
    pg.wait_for_timeout(6500)
    ok('dopo 6 secondi sparisce dallo schermo ma resta nella zona «Messaggi», senza bottoni',
       messaggi_scritti(pg).count() == 1 and larghezza(m) <= 1 and m.get_by_role('button').count() == 0 and
       'Testo dei messaggi salvato' in zona_messaggi(pg).inner_text(), (larghezza(m), m.get_by_role('button').count()))
    pg.reload()
    ok('ricaricando non torna', messaggi_scritti(pg).count() == 0)
    pg.goto(B + '/pazienti/nuovo')
    pg.fill('#cognome', 'Fittizi')
    pg.fill('#telefono', '12-34')
    with pg.expect_navigation():
        pg.locator('form.modulo-paziente button.primario[type="submit"]').click()
    e = messaggi_scritti(pg, 'errore').first
    pg.wait_for_timeout(6500)
    ok('un errore del programma resta, dopo 6 secondi, rosso, in basso', e.count() == 1 and larghezza(e) > 50 and
       'errore' in (e.get_attribute('class') or ''), larghezza(e))
    x = e.get_by_role('button', name='Chiudi il messaggio')
    if x.count():
        x.click()
    ok('… e si chiude con la ×', x.count() == 0 and messaggi_scritti(pg).count() == 0)

    # ------------------------------------------------ 8. i messaggi degli script (Turni, Dove si fa, checklist)
    pg.goto(B + PAGINA)
    fatti = []
    pg.expose_function('fattoAnnulla', lambda: fatti.append(1))
    pg.evaluate("""() => { window.avvisa('Errore uno.', 'errore'); window.avvisa('Avviso giallo.', 'avviso');
        window.avvisa('Primo fatto.', 'ok', {etichetta: 'Annulla', fai: function () { window.fattoAnnulla(); }}); }""")
    pg.wait_for_timeout(200)
    ok('tre messaggi: rosso con role=alert, giallo e fatto', [x.get_attribute('data-livello') for x in messaggi_scritti(pg).all()] ==
       ['errore', 'avviso', 'ok'] and messaggi_scritti(pg, 'errore').first.get_attribute('role') == 'alert')
    pg.evaluate("() => window.avvisa('Secondo fatto.', 'ok')")
    pg.wait_for_timeout(100)
    primo = messaggi_scritti(pg, 'ok').first
    ok('un «ok» nuovo toglie dallo schermo l\'«ok» di prima (il suo Annulla non vale più)', larghezza(primo) <= 1 and
       pg.get_by_role('button', name='Annulla', exact=True).count() == 0, larghezza(primo))

    def sullo_schermo():
        return [x.evaluate(TESTO_DEL_MESSAGGIO) for x in messaggi_scritti(pg).all() if larghezza(x) > 1]
    pg.evaluate("() => { window.avvisa('Errore due.', 'errore'); window.avvisa('Errore tre.', 'errore'); }")
    pg.wait_for_timeout(100)
    ok('al più 4 sullo schermo: esce l\'«ok», gli errori e l\'avviso giallo restano (finché si chiudono)',
       sullo_schermo() == ['Errore uno.', 'Avviso giallo.', 'Errore due.', 'Errore tre.'], sullo_schermo())
    pg.evaluate("() => window.avvisa('Errore quattro.', 'errore')")
    pg.wait_for_timeout(100)
    ok('… anche con 5 errori nessuno sparisce da solo', sullo_schermo() == ['Errore uno.', 'Avviso giallo.', 'Errore due.',
                                                                           'Errore tre.', 'Errore quattro.'], sullo_schermo())
    pg.evaluate("() => window.avvisa('Errore due.', 'errore')")
    pg.wait_for_timeout(100)
    ok('lo stesso errore un\'altra volta prende il posto di quello di prima (in fondo), non si aggiunge',
       sullo_schermo() == ['Errore uno.', 'Avviso giallo.', 'Errore tre.', 'Errore quattro.', 'Errore due.'], sullo_schermo())
    pg.evaluate("""() => { window.avvisa('Nessun turno ha il codice «X»: prova.', 'errore', {posto: 'codice'});
        window.avvisa('Nessun turno ha il codice «K»: prova.', 'errore', {posto: 'codice'}); }""")
    pg.wait_for_timeout(100)
    ok('un messaggio con lo stesso posto (il codice sbagliato dei Turni) prende il posto di quello di prima',
       [t for t in sullo_schermo() if t.startswith('Nessun turno')] == ['Nessun turno ha il codice «K»: prova.'], sullo_schermo())
    pg.evaluate("() => window.avvisa('Quarto fatto.', 'ok')")
    pg.wait_for_timeout(100)
    ok('gemello: con tanti errori sullo schermo un «ok» nuovo si vede lo stesso', 'Quarto fatto.' in sullo_schermo(), sullo_schermo())
    secondo = messaggi_scritti(pg, 'ok').last
    secondo.hover()
    pg.wait_for_timeout(6800)
    ok('con il mouse sopra l\'«ok» non sparisce', larghezza(secondo) > 50)
    pg.mouse.move(300, 200)
    pg.wait_for_timeout(6500)
    gialli = messaggi_scritti(pg, 'avviso')
    ok('uscito il mouse sparisce dopo 6 secondi; gli errori e l\'avviso giallo restano', larghezza(secondo) <= 1 and
       all(larghezza(x) > 50 for x in messaggi_scritti(pg, 'errore').all() if x.get_attribute('data-andato') is None) and
       larghezza(gialli.first) > 50 and len(sullo_schermo()) == 6, sullo_schermo())
    pg.evaluate("() => window.avvisa('Terzo fatto.', 'ok', {etichetta: 'Annulla', fai: function () { window.fattoAnnulla(); }})")
    pg.get_by_role('button', name='Annulla', exact=True).click()
    pg.wait_for_timeout(200)
    ok('il bottone dell\'azione fa la sua cosa e toglie il messaggio', fatti == [1] and
       'Terzo fatto.' not in [x.evaluate(TESTO_DEL_MESSAGGIO) for x in messaggi_scritti(pg).all()], fatti)
    pg.close()
    ctx.close()

    ok('nessun errore JavaScript', not err, err[:3])
    inattese = [x for d in domande for x in d.inattese]
    ok('nessuna domanda del browser inattesa', not inattese, inattese)
    br.close()
print('\n%d prove nel browser, %d superate' % (len(esiti), sum(esiti)))
sys.exit(0 if all(esiti) else 1)
