# -*- coding: utf-8 -*-
"""I moduli del programma (M1, «Fondamenta dei moduli», piano/piano/s4.md): il nucleo, sempre acceso, e gli otto
moduli che dalla M2 in poi si potranno spegnere uno alla volta.

Per ognuno:
- codice e nome (il nome è quello che vedrà la segreteria nella pagina dei moduli, M2);
- passo: il passo del piano in cui il modulo va nella sua cartella e si può spegnere (M2 Turni e Cassa, M3 Dove si
  fa, M4 Comunicazioni, M5 Statistiche e report, M6 Ambulatori e dashboard, M7 Sala, M9 Segreteria); il nucleo non ne
  ha, perché non si spegne mai;
- file: i suoi file Python; modelli: i suoi modelli di pagina (templates/); statici: i suoi file di static/ (quelli che
  non sono scritti qui sono del nucleo);
- aree: le aree di accessi.py che gli appartengono (accessi.CODICI_AREE e, per il nucleo e la dashboard, le categorie
  di accessi.CATEGORIE). Le aree di accessi.py e i moduli dicono la stessa cosa: un'area sta in un modulo solo, e ogni
  pagina di un'area sta in un file di quel modulo (le eccezioni di oggi sono nell'elenco dei legami da sciogliere,
  confini.txt). Lo controlla prove_confini.py, che confronta le due liste: la fonte delle aree resta accessi.py (nomi e
  descrizioni per la pagina «Aree e accessi», il censimento delle pagine), qui c'è solo a quale modulo va ognuna;
- agganci (dalla M1, secondo passo): quello che il modulo porta nelle parti degli altri, diviso per tipo:
  - menu: le pagine delle sue voci, linguette, voci della tendina e collegamenti nascosti, che dicono il loro modulo
    (modulo=…, quello dell'area della pagina: le Esportazioni in Excel sono di Statistiche e report anche sotto la voce
    Ambulatori). Oggi stanno tutte in menu.py; un modulo le può registrare anche dal suo file, con registra_voce e
    registra_linguetta (dalla M2, quando va nella sua cartella). Il nucleo non le scrive, sono tutte le altre;
  - notifiche: i nomi delle sue parti della campanella, che registra in agganci.py (agganci.registra_notifiche, con
    le chiavi delle notifiche e la loro area);
  - esportazioni: i nomi delle sue parti delle esportazioni in Excel, che registra in agganci.py
    (agganci.registra_esportazione): un posto della pagina (agganci.POSTI_ESPORTAZIONI) o una parte in fondo.
  prove_confini.py vuole che moduli.py, menu.py e agganci.py dicano lo stesso, che chi registra una parte sia un file
  del suo modulo, che le aree delle sue notifiche siano del suo modulo, e permette a menu.py di nominare le pagine e la
  condizione (ci_sono_sale) di un modulo solo nelle voci di quel modulo.

La regola dei confini (prove_confini.py): un modulo usa il nucleo come vuole; un altro modulo solo con un aggancio; il
nucleo nessun modulo. Ogni legame di oggi che non la rispetta è scritto in confini.txt (uguale nelle due cartelle) con il
passo in cui si scioglie; uno nuovo non scritto, o uno scritto che non c'è più, fa cadere la prova.

Il programma non importa ancora questo file (lo legge solo prove_confini.py): è solo l'elenco. Niente si spegne prima
della M2, e il programma resta identico.
"""

NUCLEO = 'nucleo'

# i passi del piano dei moduli, in ordine (M1 questo, M10 il nucleo ripulito)
PASSI = ('M1', 'M2', 'M3', 'M4', 'M5', 'M6', 'M7', 'M8', 'M9', 'M10')

# i tipi di aggancio (M1: «le sue voci del menu, le sue notifiche, le sue parti nelle esportazioni»)
TIPI_AGGANCIO = ('menu', 'notifiche', 'esportazioni')


def _agganci(**tipi):
    sconosciuti = set(tipi) - set(TIPI_AGGANCIO)
    if sconosciuti:
        raise ValueError('tipi di aggancio sconosciuti: %s' % sorted(sconosciuti))
    return {t: tuple(tipi.get(t, ())) for t in TIPI_AGGANCIO}


def modulo(codice, nome, passo, file, modelli=(), statici=(), aree=(), agganci=None):
    return dict(codice=codice, nome=nome, passo=passo, file=tuple(file), modelli=tuple(modelli),
                statici=tuple(statici), aree=tuple(aree), agganci=agganci or _agganci())


# Le notifiche del nucleo (aggiornamenti.py, cruscotto_invio.py, viste.py per le copie, app.py per l'autoriparazione):
# anche loro sono parti registrate, come quelle dei moduli
NOTIFICHE_DEL_NUCLEO = ('aggiornamenti', 'cruscotto online', 'copie di sicurezza', 'autoriparazione')


MODULI = (
    # il nucleo: strutture, stanze, medici, prestazioni, pazienti, agenda, copie di sicurezza, autoriparazione,
    # aggiornamenti, impostazioni, guida, accessi (e la cornice: menu, barra, campanella, ricerca rapida). Anche il
    # cruscotto online (dalla 1.12.11): le sue pagine e le sue notifiche sono del Sistema. Dalla tappa 3
    # della base (unita il 29/11/2026) anche la campanella degli avvisi (_campanella.html, static/avvisi.js, che fa
    # anche i messaggi in basso), la domanda nella pagina (_domanda.html, static/domande.js) e il riquadro dei tasti
    # rapidi (_tasti.html, che prima era _notifiche.html): sono della cornice, in ogni pagina. I file di static/ del
    # nucleo non si scrivono (sono del nucleo tutti quelli che un modulo non nomina)
    modulo(NUCLEO, 'Nucleo', None,
           file=('accessi.py', 'agganci.py', 'aggiornamenti.py', 'anagrafiche.py', 'app.py', 'autoripara.py', 'backup.py',
                 'calendario.py', 'codice_fiscale.py', 'comune.py', 'cruscotto.py', 'cruscotto_busta.py',
                 'cruscotto_configura.py', 'cruscotto_invio.py', 'cruscotto_online.py', 'documenti.py', 'guida.py',
                 'importa.py', 'marchio.py', 'menu.py', 'modelli.py', 'moduli.py', 'novita.py', 'pazienti.py',
                 'prova.py', 'seed.py', 'servizi.py', 'viste.py'),
           modelli=('_barra.html', '_campanella.html', '_domanda.html', '_icone.html', '_linguette.html', '_marchio.html',
                    '_menu.html', '_nota_giorno.html', '_pezzi.html', '_popup_aggiornamento.html', '_stato.html',
                    '_tasti.html', '_utente_rete.html',
                    'accessi.html', 'accesso.html', 'accesso_password.html', 'agenda_medico.html', 'aggiornamenti.html',
                    'aggiornamento_in_corso.html', 'aiuto.html', 'aiuto_articolo.html', 'aiuto_stampa.html',
                    'anagrafiche.html', 'appuntamento.html', 'autoriparazione.html', 'base.html', 'codici_fiscali.html',
                    'cruscotto_online.html', 'da_configurare.html', 'disponibilita.html', 'elenco.html', 'griglia.html',
                    'importa.html',
                    'importa_anteprima.html', 'importa_esito.html', 'impostazioni.html', 'mese.html', 'moduli.html',
                    'modulo.html', 'novita.html', 'oggi.html', 'paziente.html', 'pazienti.html', 'promemoria.html',
                    'scheda.html', 'serie.html', 'settimana.html', 'sposta.html', 'sposta_avvisi.html',
                    'sposta_blocco.html', 'stampa.html', 'stampa_modulo.html', 'unisci.html'),
           # Agenda, Pazienti, Anagrafiche (configura) e Guida, e le pagine che non sono di un'area: sempre aperte,
           # di chi è entrato, del solo PC principale (il Sistema), e le trasversali (notifiche, ricerca rapida)
           aree=('agenda', 'pazienti', 'configura', 'guida', 'libero', 'utente', 'sistema', 'trasversale'),
           agganci=_agganci(notifiche=NOTIFICHE_DEL_NUCLEO)),
    modulo('turni', 'Turni', 'M2',
           file=('personale.py',),
           modelli=('_personale_barra.html', '_personale_cella.html', '_personale_scelta.html',
                    '_personale_schema.html', 'personale_giorno.html', 'personale_persona.html',
                    'personale_persone.html', 'personale_tipi.html', 'personale_turni.html'),
           statici=('turni.js',),
           aree=('turni',),
           agganci=_agganci(menu=('personale.turni',))),
    modulo('cassa', 'Cassa', 'M2',
           file=('cassa.py', 'tariffari.py'),
           modelli=('cassa.html', 'cassa_mese.html', 'listino.html', 'tariffari.html', 'tariffari_anteprima.html',
                    'tariffario.html', 'tariffario_stampa.html'),
           aree=('cassa',),
           agganci=_agganci(menu=('cassa.cassa_giorno',))),
    modulo('dove', 'Dove si fa', 'M3',
           file=('dovesifa.py',),
           modelli=('_dove_risultati.html', '_dove_scheda.html', 'dove.html', 'dove_anteprima.html',
                    'dove_registro.html', 'dove_stampa.html', 'dove_struttura.html', 'dove_strutture.html'),
           statici=('dove.js',),
           aree=('dove',),
           agganci=_agganci(menu=('dovesifa.pagina', 'dovesifa.strutture'))),
    modulo('comunicazioni', 'Comunicazioni (email e WhatsApp)', 'M4',
           file=('invii.py',),
           modelli=('invii.html', 'regola_email.html'),
           aree=('comunicazioni',),
           agganci=_agganci(menu=('invii.pagina',), notifiche=('comunicazioni',))),
    # anche la pianificazione mensile delle sale operatorie (report_sale.py, dal 28/11/2026: le sue pagine sono dell'area
    # statistiche, come le esportazioni), con il suo pezzo di pagina, i comandi che la Sala mostra in «Stampa e scarica»
    modulo('statistiche', 'Statistiche e report', 'M5',
           file=('esportazioni.py', 'report_sale.py'),
           modelli=('_pianificazione_sale.html', 'esportazioni.html', 'riepilogo_medici.html', 'statistiche.html'),
           aree=('statistiche',),
           # la voce Statistiche e, sotto la voce Ambulatori, la linguetta delle Esportazioni in Excel
           agganci=_agganci(menu=('esportazioni.pagina', 'viste.statistiche'))),
    # anche il Modo schermo (la categoria «schermo» di accessi.py: le pagine della dashboard sotto /riepilogo-live)
    modulo('ambulatori', 'Ambulatori e dashboard', 'M6',
           file=('ambulatori.py', 'live.py'),
           modelli=('ambulatori_mese.html', 'ambulatori_riepilogo.html', 'ambulatori_settimana.html',
                    'riepilogo_live.html'),
           aree=('ambulatori', 'schermo'),
           # le parti delle esportazioni: anche quella della sala operatoria, che oggi scrive ambulatori.py (i fogli stanno
           # lì e usano la sua matrice e la sua programmazione). Va alla Sala (e «per medico» al nucleo o a Statistiche)
           # nel primo dei passi M6 e M7 che si fa: con Ambulatori spento e la Sala accesa le esportazioni della Sala
           # resterebbero vuote (piano/piano/s4.md, M6)
           agganci=_agganci(menu=('ambulatori.mese', 'ambulatori.riepilogo', 'ambulatori.settimana', 'live.pagina'),
                            esportazioni=('ambulatori', 'sala', 'per medico'))),
    modulo('sala', 'Sala operatoria', 'M7',
           file=('sala.py',),
           modelli=('chirurghi.html', 'lista_operatoria.html', 'posti_letto.html', 'sala.html'),
           aree=('sala',),
           agganci=_agganci(menu=('sala.giornata',), notifiche=('sala',))),
    modulo('segreteria', 'Segreteria', 'M9',
           file=('segreteria.py',),
           modelli=('attesa.html', 'attesa_per.html', 'attesa_scheda.html', 'chiusura.html', 'conferme.html',
                    'cose_da_fare.html', 'da_confermare.html'),
           aree=('segreteria',),
           agganci=_agganci(menu=('segreteria.attesa', 'segreteria.chiusura', 'segreteria.cose_da_fare',
                                  'segreteria.da_confermare', 'viste.conferme'),
                            notifiche=('segreteria',))),
)

PER_CODICE = {m['codice']: m for m in MODULI}


def modulo_del_file(nome):
    """Il codice del modulo di un file Python (per esempio 'sala.py'), None se non è di nessuno."""
    return next((m['codice'] for m in MODULI if nome in m['file']), None)


def modulo_del_modello(nome):
    """Il codice del modulo di un modello di pagina (per esempio 'sala.html'), None se non è di nessuno."""
    return next((m['codice'] for m in MODULI if nome in m['modelli']), None)


def modulo_dello_statico(nome):
    """Il codice del modulo di un file di static/ (il percorso dentro static/, con «/»): del nucleo se non è scritto."""
    return next((m['codice'] for m in MODULI if nome in m['statici']), NUCLEO)


def modulo_dell_area(area):
    """Il codice del modulo di un'area o di una categoria di accessi.py, None se non è di nessuno."""
    return next((m['codice'] for m in MODULI if area in m['aree']), None)
