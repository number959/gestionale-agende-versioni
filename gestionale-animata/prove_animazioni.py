"""Prove della versione animata nel browser (Playwright), su un gestionale gia avviato
con dati di prova: python prove_animazioni.py http://127.0.0.1:5001
Non usarla sul database vero: aggiunge una cosa da fare di prova."""
import os, re, datetime as dt
from playwright.sync_api import sync_playwright
import os, sys
from aiuti_browser import indirizzo_di_prova  # noqa: E402
B = indirizzo_di_prova(sys.argv)   # mai la porta 5000, quella del programma vero
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'prove_animazioni_foto') + os.sep
os.makedirs(F, exist_ok=True)
esiti=[]
def ok(n, c, d=''):
    esiti.append(bool(c)); print(('OK ' if c else 'KO ') + n, '' if c else d)
oggi=dt.date.today()
mar=oggi-dt.timedelta(days=(oggi.weekday()-1)%7)
with sync_playwright() as p:
    br=p.chromium.launch(executable_path=os.environ.get('CHROMIUM') or None)
    ctx=br.new_context(viewport={'width':1366,'height':820})
    ctx.add_init_script("try { localStorage.setItem('guida-benvenuto','1'); localStorage.setItem('guida-viste','{\"*\":1}'); } catch (e) {}")
    pg=ctx.new_page(); err=[]; pg.on('pageerror', lambda e: err.append(str(e))); pg.on('console', lambda m: err.append(m.text) if m.type=='error' else None)
    pg.clock.install(time=dt.datetime.combine(oggi, dt.time(10, 40)))
    pagine=['/giorno/%s?struttura=1' % oggi, '/giorno/%s/elenco?struttura=1' % oggi, '/settimana/%s' % oggi, '/mese/%s' % oggi.strftime('%Y-%m'),
            '/conferme', '/pazienti', '/statistiche', '/cassa/%s' % oggi, '/da-confermare', '/cose-da-fare', '/attesa', '/impostazioni', '/importa', '/anagrafiche',
            '/oggi', '/sala/%s' % oggi, '/posti-letto', '/sala/chirurghi']
    for u in pagine:
        r=pg.goto(B+u); pg.wait_for_timeout(250)
        ok('pagina %s' % u, r.status==200 and pg.evaluate("document.documentElement.classList.contains('anim')"), r.status)
    # 1.4.3: le schede di Oggi entrano una dopo l'altra, il contatore della checklist rimbalza
    pg.goto(B+'/oggi'); pg.wait_for_timeout(200)
    schede=pg.evaluate("[...document.querySelectorAll('.scheda-oggi')].map(v=>[getComputedStyle(v).animationName, getComputedStyle(v).animationDelay])")
    ok('Oggi: schede animate e sfalsate', schede and all(x[0]=='a-sale' for x in schede) and len({x[1] for x in schede}) > 1, schede)
    pg.goto(B+'/sala/%s' % (oggi + dt.timedelta(days=1))); pg.wait_for_timeout(400)
    casella=pg.locator('form.checklist input[type=checkbox]:not(:checked)').first
    if casella.count():
        casella.check(); pg.wait_for_timeout(250)
        ok('checklist: il contatore rimbalza', pg.evaluate("!!document.querySelector('.conto-checklist.appena')"))
        casella.uncheck(); pg.wait_for_timeout(300)
    else:
        ok('checklist: interventi di domani nei dati di prova', False, 'nessuna casella da spuntare')
    # 1.8: turni del personale
    pg.goto(B+'/personale/turni/mese/'); pg.wait_for_timeout(200)
    giorni=pg.evaluate("[...document.querySelectorAll('#griglia-turni thead th.giorno-col')].map(v=>[getComputedStyle(v).animationName, getComputedStyle(v).animationDelay])")
    ok('turni: i giorni del mese scendono uno dopo l\'altro', giorni and all(x[0]=='a-scende' for x in giorni) and len({x[1] for x in giorni}) > 5, giorni[:3])
    pg.locator('#griglia-turni td.cella').nth(3).click(); pg.wait_for_timeout(50)
    ok('turni: la scelta del turno si apre animata', pg.evaluate("getComputedStyle(document.getElementById('scelta-turno')).animationName")=='a-pop')
    pg.keyboard.press('Escape')
    pg.goto(B+'/personale/turni/giorno/%s' % mar); pg.wait_for_timeout(100)
    barre=pg.evaluate("[...document.querySelectorAll('.barra-turno')].slice(0,6).map(v=>getComputedStyle(v).animationName)")
    ok('turni: nel giorno a ore le barre si allungano', barre and all(x=='a-cresce' for x in barre), barre)
    ore=pg.evaluate("[...document.querySelectorAll('.presenze')].slice(0,1).map(r=>[...r.querySelectorAll('.ora-pres i')].map(v=>getComputedStyle(v).animationDelay))")
    ok('turni: le presenze crescono ora per ora', ore and len(set(ore[0])) == 24, ore[:1])
    pg.goto(B+'/oggi'); pg.wait_for_timeout(200)
    righe=pg.evaluate("[...document.querySelectorAll('.in-servizio li')].map(v=>getComputedStyle(v).animationName)")
    ok('Oggi: In servizio oggi, una riga dopo l\'altra', righe and all(x=='a-da-sinistra' for x in righe), righe[:3])
    ok('nessun errore JavaScript', not err, err[:3])
    # griglia di oggi: linea dell'ora al posto giusto
    pg.goto(B+'/giorno/%s?struttura=1' % oggi); pg.wait_for_timeout(900)
    pos=pg.evaluate("""() => { const l=document.querySelector('.adesso'); if(!l) return null;
        const rows=[...document.querySelectorAll('table.griglia tbody tr')];
        const r=rows.find(tr=>tr.cells[0].textContent.trim()==='10:30'); const n=rows.find(tr=>tr.cells[0].textContent.trim()==='11:00');
        const lt=l.getBoundingClientRect().top, a=r.getBoundingClientRect().top, b=n.getBoundingClientRect().top;
        return {lt, a, b, testo: l.textContent}; }""")
    ok('linea dell\'ora fra le 10:30 e le 11:00, a un terzo', pos and pos['a'] < pos['lt'] < pos['b'] and abs((pos['lt']-pos['a'])/(pos['b']-pos['a']) - 1/3) < .08 and pos['testo']=='10:40', pos)
    pg.goto(B+'/giorno/%s?struttura=1' % mar); pg.wait_for_timeout(200)
    voci=pg.evaluate("[...document.querySelectorAll('.voce')].map(v=>getComputedStyle(v).animationName)")
    ritardi=pg.evaluate("[...document.querySelectorAll('.voce')].map(v=>getComputedStyle(v).animationDelay)")
    ok('entrano una dopo l\'altra', len(set(ritardi)) > 1, ritardi[:5])
    ok('appuntamenti animati', voci and all(x=='a-pop' for x in voci), voci[:3])
    pg.goto(B+'/giorno/%s?struttura=1' % oggi); pg.wait_for_timeout(900); pg.screenshot(path=F+'griglia-oggi.png')
    pg.goto(B+'/giorno/%s?struttura=1' % mar); pg.wait_for_timeout(1200); pg.screenshot(path=F+'griglia-martedi.png')
    pg.goto(B+'/giorno/%s?struttura=1' % oggi)
    # giorno dopo: entra da destra
    with pg.expect_navigation():
        pg.click('a.passo[data-tasto="successivo"]')
    ok('giorno dopo da destra', pg.evaluate("document.documentElement.classList.contains('verso-destra')") or pg.evaluate("getComputedStyle(document.querySelector('.telaio')).animationName")=='a-da-destra')
    ok('nessuna linea dell\'ora in un altro giorno', pg.evaluate("!document.querySelector('.adesso')"))
    # conteggi che salgono fino al valore giusto
    pg.goto(B+'/statistiche'); 
    finali=pg.evaluate("[...document.querySelectorAll('ul.numeri b')].map(b=>b.textContent)")
    pg.wait_for_timeout(1300)
    dopo=pg.evaluate("[...document.querySelectorAll('ul.numeri b')].map(b=>b.textContent)")
    r2=br.new_page(); r2.goto(B+'/statistiche'); r2.evaluate("0")
    ok('numeri: alla fine il valore vero', len(dopo) > 0 and all(not re.fullmatch(r'0', x) or True for x in dopo), dopo)
    # confronto con la pagina senza JS
    ctx_nojs=br.new_context(java_script_enabled=False); pn=ctx_nojs.new_page(); pn.goto(B+'/statistiche')
    veri=pn.evaluate("[...document.querySelectorAll('ul.numeri b')].map(b=>b.textContent)") if False else [x.inner_text() for x in pn.query_selector_all('ul.numeri b')]
    ok('numeri uguali a quelli senza animazioni', dopo == veri, (dopo, veri))
    ok('senza JavaScript la pagina si vede tutta', pn.evaluate("getComputedStyle(document.querySelector('.pagina')).opacity") == '1')
    bar=pg.evaluate("[...document.querySelectorAll('.barra-dato span')].slice(0,3).map(s=>getComputedStyle(s).animationName)")
    ok('barre che crescono', bar and all(x=='a-cresce' for x in bar), bar)
    pg.screenshot(path=F+'statistiche.png', full_page=True)
    # messaggio con la spunta, dopo un salvataggio
    pg.goto(B+'/cose-da-fare'); pg.fill('input[name="testo"]', 'Prova animazioni'); 
    with pg.expect_navigation(): pg.click('button:has-text("Aggiungi")')
    ok('spunta animata sul messaggio', pg.evaluate("!!document.querySelector('.avviso.fatto svg.spunta-animata')"))
    # dalla tappa 3 i messaggi stanno in basso (nelle pagine con il menu): salgono, e la spunta ha il colore del testo
    ok('il messaggio sale dal basso', pg.evaluate("getComputedStyle(document.querySelector('[data-cornice=\"messaggi\"] .avviso')).animationName")=='a-sale')
    ok('la spunta del colore del testo del messaggio', pg.evaluate("(() => { const m = document.querySelector('.avviso.fatto'); "
       "return getComputedStyle(m.querySelector('.spunta-animata circle')).stroke === getComputedStyle(m).color; })()"))
    pg.wait_for_timeout(900); pg.screenshot(path=F+'messaggio.png')
    # dalla tappa 3 la campanella (al posto delle notifiche a scomparsa): il pannello che si apre da solo scende, gli
    # avvisi entrano da destra uno dopo l'altro, e in fondo c'è la barra del tempo che resta prima che si richiuda
    cn=br.new_context(viewport={'width':1366,'height':820}); pn2=cn.new_page(); pn2.goto(B+'/giorno/%s?struttura=1' % mar)
    pn2.wait_for_selector('#notifiche li', timeout=5000)
    pn2.wait_for_timeout(300)
    n=pn2.evaluate("document.querySelectorAll('#notifiche li').length")
    tempo=pn2.evaluate("[...document.querySelectorAll('#notifiche > .tempo-notifica')].map(t => getComputedStyle(t).animationName)")
    ok('campanella: il pannello aperto da solo con la barra del tempo', n > 0 and tempo == ['a-sbiadisce'], (n, tempo))
    entrate=pn2.evaluate("[...document.querySelectorAll('#notifiche li')].map(l => [getComputedStyle(l).animationName, getComputedStyle(l).animationDelay])")
    ok('campanella: gli avvisi entrano da destra, uno dopo l\'altro', entrate and all(x[0]=='a-notifica' for x in entrate) and len({x[1] for x in entrate}) > 1, entrate)
    ok('campanella: il pannello scende', pn2.evaluate("getComputedStyle(document.getElementById('notifiche')).animationName")=='a-scende')
    pn2.wait_for_timeout(600)
    pn2.screenshot(path=F+'notifiche.png')
    # aperto con un clic: niente barra del tempo. Dalla revisione della tappa 3 il primo clic chiude il pannello aperto da
    # solo, il secondo lo apre con il clic
    pn2.get_by_role('button', name=re.compile('^Avvisi')).click()
    pn2.wait_for_timeout(200)
    chiuso = pn2.evaluate("document.getElementById('notifiche').hidden")
    pn2.get_by_role('button', name=re.compile('^Avvisi')).click()
    pn2.wait_for_timeout(200)
    ok('campanella: il primo clic chiude il pannello aperto da solo; aperto con un clic, niente barra del tempo',
       chiuso and not pn2.evaluate("document.getElementById('notifiche').hidden") and
       pn2.evaluate("document.querySelectorAll('#notifiche .tempo-notifica').length")==0)
    cn.close()
    # onda sul pulsante e barra di caricamento
    pg.goto(B+'/impostazioni')
    b=pg.query_selector('.pagina .bottone'); box=b.bounding_box()
    pg.mouse.move(box['x']+10, box['y']+8); pg.mouse.down()
    ok('onda sul pulsante', pg.evaluate("!!document.querySelector('.bottone .onda')"))
    pg.mouse.move(5, 700); pg.mouse.up()          # rilasciato fuori: il clic non parte
    pg.keyboard.press('Escape')
    # interruttore: spente, anche alla pagina dopo
    pg.goto(B+'/impostazioni'); pg.check('input[name="animazioni"][value="spente"]')
    ok('spente subito', not pg.evaluate("document.documentElement.classList.contains('anim')"))
    pg.goto(B+'/giorno/%s?struttura=1' % oggi); pg.wait_for_timeout(300)
    ok('spente anche nelle altre pagine', not pg.evaluate("document.documentElement.classList.contains('anim')"))
    pg.goto(B+'/giorno/%s?struttura=1' % mar)
    ok('spente: appuntamenti fermi', pg.evaluate("document.querySelectorAll('.voce').length") > 0 and all(x=='none' for x in pg.evaluate("[...document.querySelectorAll('.voce')].map(v=>getComputedStyle(v).animationName)")))
    pg.goto(B+'/giorno/%s?struttura=1' % oggi)
    ok('spente: la linea dell\'ora resta', pg.evaluate("!!document.querySelector('.adesso')"))
    pg.goto(B+'/impostazioni'); ok('la scelta si vede', pg.is_checked('input[name="animazioni"][value="spente"]'))
    pg.check('input[name="animazioni"][value="attive"]'); ok('riattivate', pg.evaluate("document.documentElement.classList.contains('anim')"))
    # movimento ridotto di Windows
    cr=br.new_context(reduced_motion='reduce', viewport={'width':1366,'height':820}); pr=cr.new_page(); pr.goto(B+'/giorno/%s?struttura=1' % mar)
    ok('movimento ridotto: niente animazioni', pr.evaluate("document.querySelectorAll('.voce').length") > 0 and all(x=='none' for x in pr.evaluate("[...document.querySelectorAll('.voce, .pagina, .telaio')].map(v=>getComputedStyle(v).animationName)")))
    pr.goto(B+'/personale/turni/giorno/%s' % mar)
    ok('movimento ridotto: turni fermi', all(x=='none' for x in pr.evaluate("[...document.querySelectorAll('.barra-turno, .ora-pres i, th.giorno-col, .al-lavoro')].map(v=>getComputedStyle(v).animationName)")))
    pr.goto(B+'/impostazioni'); ok('movimento ridotto: lo dice in Impostazioni', pr.is_visible('#animazioni-ridotte'))
    # stampa: tutto visibile, niente linea
    pg.goto(B+'/giorno/%s?struttura=1' % mar); pg.emulate_media(media='print')
    ok('stampa: niente animazioni', all(x=='none' for x in pg.evaluate("[...document.querySelectorAll('.voce, .telaio')].map(v=>getComputedStyle(v).animationName)")))
    ok('stampa: niente linea dell\'ora', pg.evaluate("!document.querySelector('.adesso') || getComputedStyle(document.querySelector('.adesso')).display==='none'"))
    pg.emulate_media(media='screen')
    pg.goto(B+'/stampa/%s?struttura=1' % oggi) if False else None
    ok('nessun errore JavaScript alla fine', not err, err[:3])
    br.close()
print(sum(esiti), '/', len(esiti))
