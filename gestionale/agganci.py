# -*- coding: utf-8 -*-
"""Gli agganci dei moduli (M1, «Fondamenta dei moduli», secondo passo, 28/11/2026): il posto del nucleo dove ogni modulo
registra le sue parti, così il nucleo e gli altri moduli le usano senza importare il modulo.

Tre tipi di aggancio (moduli.TIPI_AGGANCIO). Due si registrano qui:
- le notifiche della campanella (registra_notifiche): ogni parte è una funzione (sessione, struttura_id, adesso) che dà
  la lista delle sue notifiche, con le chiavi che fa (l'inizio di ogni chiave, l'area di accessi.py di quelle notifiche
  e la pagina a cui portano se la loro non è disponibile per chi guarda da un altro PC) e il suo posto nella campanella
  (ordine). notifiche() le raccoglie tutte, nell'ordine: è la pagina /notifiche.json. accessi.py legge le aree da
  chiavi_notifiche(): l'area di una notifica la dice chi la fa;
- le parti delle esportazioni in Excel (registra_esportazione): ognuna scrive i suoi fogli nel libro che le passa
  esportazioni.py, con quello che le serve del libro (struttura, periodo, giorni…); quelle «in fondo» vanno in fondo a
  ogni file (il foglio «Per medico»).
Il terzo, le voci del menu, si scrive con menu.registra_voce e registra_linguetta: ogni voce, linguetta, voce della
tendina Aiuto e collegamento nascosto dice il suo modulo (modulo=…). Oggi stanno tutte in menu.py; un modulo le può
registrare anche dal suo file (dalla M2, quando va nella sua cartella).

Ogni modulo registra le sue parti quando il suo file si carica (app.py li carica tutti), e le scrive anche fra i suoi
agganci in moduli.py: prove_confini.py controlla che le due cose dicano lo stesso, che chi registra una parte sia un file
del suo modulo e che le aree delle sue notifiche siano del suo modulo. Dalla M2, con un modulo spento, le sue parti non
si useranno più (oggi sono tutte accese: il programma è quello di prima, prove_agganci.py lo confronta con le funzioni di
prima copiate ferme).

Questo file non importa niente del programma: lo possono usare tutti, nucleo e moduli, senza fare giri."""
from datetime import datetime

NOTIFICHE = []          # le parti delle notifiche, in ordine
ESPORTAZIONI = []       # le parti delle esportazioni, nell'ordine in cui si sono registrate


def _di_prima(elenco, modulo, nome, tipo):
    """La parte già registrata con quel nome (None se non c'è). Un nome è di un modulo solo; lo stesso modulo che la
    registra di nuovo (il suo file ricaricato) la sostituisce."""
    if not modulo or not nome:
        raise ValueError('una parte %s vuole il suo modulo e il suo nome' % tipo)
    prima = next((p for p in elenco if p['nome'] == nome), None)
    if prima is not None and prima['modulo'] != modulo:
        raise ValueError('la parte %s «%s» è già del modulo %s' % (tipo, nome, prima['modulo']))
    return prima


# ================================================================ notifiche
def registra_notifiche(modulo, nome, funzione, chiavi, ordine):
    """Aggiunge alla campanella le notifiche di un modulo. funzione(sessione, struttura_id, adesso) dà la sua lista: si
    passa una lambda che chiama per nome la funzione del file (lambda s, struttura_id, adesso: notifiche(s, struttura_id,
    adesso)), così chi sostituisce quella funzione nel suo file (una prova, un passo dopo) cambia anche la campanella,
    come quando le chiamava tutte segreteria.notifiche_di (prove_agganci.py lo controlla per ogni parte);
    chiavi: ((inizio della chiave, area, pagina se la sua non si apre, o None), …), una per ogni tipo di notifica che fa;
    ordine: il suo posto (le parti si raccolgono dalla più piccola). Rifiuta un inizio di chiave che si pesta con quello
    di un'altra parte (una chiave avrebbe due aree) e un ordine già preso. Torna la parte."""
    prima = _di_prima(NOTIFICHE, modulo, nome, 'delle notifiche')
    chiavi = tuple((inizio, area, pagina) for inizio, area, pagina in chiavi)
    if not chiavi or not all(inizio and area for inizio, area, _ in chiavi):
        raise ValueError('la parte delle notifiche «%s» vuole le sue chiavi, ognuna con la sua area' % nome)
    altre = [p for p in NOTIFICHE if p is not prima]
    pestate = sorted({(x[0], p['nome']) for p in altre for x in p['chiavi'] for c in chiavi
                      if x[0].startswith(c[0]) or c[0].startswith(x[0])})
    if pestate:
        raise ValueError('chiavi di «%s» che si pestano con quelle di altre parti: %s' % (nome, pestate))
    if any(p['ordine'] == ordine for p in altre):
        raise ValueError('ordine %r già preso nella campanella' % (ordine,))
    parte = dict(modulo=modulo, nome=nome, funzione=funzione, chiavi=chiavi, ordine=ordine)
    if prima is not None:
        NOTIFICHE.remove(prima)
    NOTIFICHE.append(parte)
    NOTIFICHE.sort(key=lambda p: p['ordine'])
    return parte


def notifiche(s, struttura_id, adesso=None):
    """Le notifiche a scomparsa della campanella: quelle di ogni parte registrata, nell'ordine (Segreteria, Sala,
    Comunicazioni, aggiornamenti, cruscotto online, copie di sicurezza, autoriparazione). Ognuna ha una chiave che
    cambia quando cambia il contenuto: chiusa una volta, ricompare solo se c'è qualcosa di nuovo."""
    adesso = adesso or datetime.now()
    uscita = []
    for parte in NOTIFICHE:
        uscita += parte['funzione'](s, struttura_id, adesso)
    return uscita


def chiavi_notifiche():
    """((inizio della chiave, area, pagina), …) di tutte le parti, nell'ordine: per accessi.area_notifica e
    pagina_notifica."""
    return tuple(c for parte in NOTIFICHE for c in parte['chiavi'])


# ============================================================ esportazioni
# I posti della pagina delle esportazioni (esportazioni.PARTI, senza «tutto insieme», che li unisce): una parte che non
# va in fondo si registra con uno di questi nomi, perché la pagina e i file mostrano solo questi. Un posto nuovo si
# scrive qui e in esportazioni.py (PARTI, PREFISSI, CONTENUTO e le parti di ogni file in libro): prove_agganci.py e
# prove_confini.py controllano che dicano lo stesso.
POSTI_ESPORTAZIONI = ('ambulatori', 'sala')


def registra_esportazione(modulo, nome, scrivi, in_fondo=False):
    """Aggiunge una parte alle esportazioni in Excel (esportazioni.py). Il nome è quello della parte nella pagina
    (POSTI_ESPORTAZIONI, cioè esportazioni.PARTI: «ambulatori», «sala»); scrivi(libro, c) scrive i suoi fogli, con c il
    dizionario del libro (sessione s, struttura st, periodo, parte scelta, g, primo, ultimo, adesso, titolo del periodo).
    Una parte «in fondo» va in fondo a ogni file, giorno compreso, con un nome qualsiasi, e riceve anche le parti che il
    file contiene: scrivi(libro, c, parti). Rifiuta (ValueError) una parte non in fondo con un nome che la pagina non ha:
    non comparirebbe mai (M1, revisione). Torna la parte."""
    if not in_fondo and nome not in POSTI_ESPORTAZIONI:
        raise ValueError('la parte delle esportazioni «%s» non è un posto della pagina (%s): un posto nuovo si scrive in '
                         'agganci.POSTI_ESPORTAZIONI e in esportazioni.py, oppure la parte va in fondo (in_fondo=True)'
                         % (nome, ', '.join(POSTI_ESPORTAZIONI)))
    prima = _di_prima(ESPORTAZIONI, modulo, nome, 'delle esportazioni')
    parte = dict(modulo=modulo, nome=nome, scrivi=scrivi, in_fondo=bool(in_fondo))
    if prima is not None:
        ESPORTAZIONI[ESPORTAZIONI.index(prima)] = parte
    else:
        ESPORTAZIONI.append(parte)
    return parte


def parti_esportazione():
    """{nome: parte} delle parti delle esportazioni, nell'ordine in cui si sono registrate."""
    return {parte['nome']: parte for parte in ESPORTAZIONI}
