# Cruscotto online, passo 3: dalla costruzione alla clinica — piano

> **Per chi esegue (agenti):** SOTTO-SKILL OBBLIGATORIA: superpowers:subagent-driven-development (consigliata) o
> superpowers:executing-plans, un compito alla volta. I passi usano le caselle (`- [ ]`).

**Obiettivo:** il cruscotto online arriva a chi lo usa: una versione del programma che lo porta dentro, spento; la
pagina su internet; una settimana di prova sul PC di Giovanni; poi, con il suo via, la versione per la clinica.

**Architettura:** il ramo `lavoro-cruscotto` ha dentro la 1.12.10 (`lavoro-accessi`) ed è la 1.12.11. La pagina pubblica
sono gli stessi file di `static/cruscotto_online/` con i quattro caratteri: uno strumento li mette in una cartella e
Giovanni li trascina su GitHub. Nessun permesso di GitHub passa da qui.

**Tecnologie:** quelle del passo 2; niente di nuovo.

**Progetto:** `docs/superpowers/specs/2026-12-13-cruscotto-fhir-design.md` (vale la nota in cima; della sezione 11 solo
«Dove sta cosa», senza FHIR, kit, elenco firmato e strumento del gruppo).

## Vincoli di tutto il lavoro

- Si pubblica solo con il via di Giovanni, ogni volta: la pagina su internet (Compito 4) e la versione (Compito 5) sono
  due via diversi. Prima, niente fusione nel ramo principale, niente tag, niente release.
- La versione nasce **non** segnata come ultima: la segna Giovanni quando vuole.
- Il cruscotto è spento finché non lo accende lui da *Configura → Cruscotto online*.
- Il permesso di GitHub lo crea Giovanni, lo incolla lui nel programma, e non passa mai da chat, file, registro o
  repository. Lo stesso per i collegamenti: di persona, con il QR.
- Mai dati veri nelle prove, nelle immagini e nei video. Le immagini del cruscotto si prendono con strutture inventate
  (Centro Nord, Centro Sud, Poliambulatorio Mare), non da `strumenti/demo.py`.
- Italiano semplice. Commit in italiano, per percorso.

## Punti da guardare in revisione

1. Chi aggiorna dalla 1.12.9 non deve vedere niente di diverso finché non accende il cruscotto (Compito 3).
2. Dagli altri PC della clinica (1.12.10) nessuno vede chiavi, collegamenti e incassi del cruscotto (Compito 1).
3. Una copia di sicurezza rimessa su un altro PC: le chiavi non si aprono, la pagina lo dice e si esce con «Cambia la
   chiave» (Compito 3).
4. La pagina pubblicata è diversa da quella del programma: chi la apre vede dati giusti o un messaggio, mai numeri
   sbagliati (Compito 2).
5. Il PC spento per giorni, poi riacceso: riparte da solo (Compito 4, settimana di prova).

---

### Compiti 1 e 2: fatti con il passo 2 (26 dicembre 2026)

- **La 1.12.10 e il cruscotto insieme, versione 1.12.11** (12f9575, abf3cf9, 8e402a1, 3df1c35): la fusione, le cinque
  rotte e le notifiche del cruscotto nel censimento degli accessi (solo dal PC principale), le licenze, la novità, la
  guida «I numeri del gruppo sul telefono» con immagine e video, `strumenti/prova_cruscotto_installato.py`.
- **La pagina pronta da pubblicare** (c3f111a): `python strumenti/pagina_cruscotto.py CARTELLA` mette in una cartella
  nuova gli stessi file che mostra il programma, le licenze e un `README.md`.
- **La rilettura finale** (293fa7f, 756bdbe, edca187): due controlli da capo, programma e pagina, e un terzo sulla
  correzione. La cosa più seria: la chiave finiva scritta sui fogli stampati dalla pagina.

### Compito 3: eseguibile e Setup, provati su Windows — fatto (26 dicembre 2026)

Si rifà solo se cambia il programma. Il commit provato è 5e1e438.

- Le due versioni costruite in Wine (`strumenti/wine/`); la 1.12.11 sopra la 1.12.9 pubblicata, con dati inventati:
  copia di sicurezza, tabelle uguali riga per riga, `prove_installato.py`, cruscotto spento, nessuna notifica in più.
- `strumenti/prova_cruscotto_installato.py`: sul programma installato, senza rete, salva, accende, chiede un invio;
  chiavi e permesso con DPAPI nel database, niente di segreto nel registro; poi il database copiato su un altro profilo
  di Windows: la pagina dice che le chiavi non si aprono, e «Cambia la chiave» rimette tutto a posto.
- «Prove su Windows» lanciato a mano sul ramo: tutto verde.

### Compito 4: su internet, con Giovanni (il suo primo via)

- I passi di Giovanni su GitHub sono in fondo a questo piano.
- **Dal 27 dicembre 2026 la pagina è in linea**, con il suo primo via e senza dati: fatti i passi da 1 a 5. I file
  pubblicati sono uguali a quelli del programma; la pagina chiede il collegamento con la chiave, senza errori nel
  browser e senza chiamare altri siti. Mancano il permesso (passo 6), il primo invio e la settimana di prova.
- Prima, sul PC della clinica: quanto ci mette *Aggiorna* con due anni di dati veri (qui 8 secondi; la pagina aspetta
  fino a 30). Oltre i 10 si dà più tempo al solo file dello storico.
- D28: un account solo, quello di Giovanni, non il secondo «delle macchine» del progetto. Perché: il permesso di un
  proprietario non va approvato, i passi sono la metà, e il permesso apre comunque solo `dati-1`. Se sbagliata: chi
  trova `dati-1` vede il suo nome utente; si rimedia con un secondo account e un permesso nuovo in Configura.
- D29: i file della pagina li trascina lui dal browser. Perché: non serve nessun programma con un permesso sulla pagina.
  Se sbagliata: a ogni pagina nuova sono due minuti di mano.
- D30, al posto di D29: Giovanni ha chiesto di fare tutto a Claude, che per questo ha un accesso all'organizzazione. Se
  resta, chi lo usa può cambiare la pagina e prendere le chiavi di chi la apre (D16). Quindi, prima dei numeri veri:
  l'accesso si toglie (su GitHub, nell'organizzazione: **Settings** → **GitHub Apps**), i file della pagina si
  confrontano di nuovo con quelli del programma, e le chiavi della prova si cambiano.
- D31: sul suo PC la prova gira dai sorgenti del ramo, non dall'eseguibile. In una cartella: il Python ufficiale
  «embeddable» 3.13 (`python`, con `Lib\site-packages`, `..\programma` e `import site` in `python313._pth`), le
  librerie di `requirements.txt` con pip, `gestionale-animata` del ramo (`programma`), poi
  `strumenti/prepara_prova_cruscotto.py CARTELLA --org NOME`: dati inventati, «Avvia la prova», «Ferma la prova».
  Perché: il PC scarica tutto da solo, da siti pubblici; l'eseguibile, 75 MB, andrebbe passato a mano. Se sbagliata: un
  difetto del solo eseguibile non si vede in questa settimana; quello è già provato in Wine (Compito 3).
- Primo invio dal suo PC, con il programma di prova e i dati inventati; il telefono; un secondo telefono con il
  collegamento Reparto.
- Una settimana: ogni giorno cinque minuti, la pagina accanto al Riepilogo del periodo. Che cosa si guarda: gli stessi
  numeri; i dati nuovi ogni mezz'ora; la sera «giornata finita»; il PC spento → «in ritardo» e poi «ferma»; domenica e
  festivi senza allarmi; la pagina salvata sulla schermata Home del telefono si riapre con i numeri.
- Prima di mettere numeri veri, la persona della privacy legge la sezione 9 del progetto.

### Compito 5: la versione per la clinica (il suo secondo via)

- Fusione nel ramo principale, `pubblica.yml` da lì, casella «ultima» spenta; controllo di `latest`; Giovanni la segna
  ultima quando vuole; in clinica si accende da *Configura → Cruscotto online*.

---

## I passi su GitHub, una volta sola (circa 20 minuti)

Scritti dalle pagine ufficiali di GitHub lette il 25/12/2026. Il sito è in inglese: i nomi dei pulsanti sono quelli
veri. `NOME` è il nome che dai all'organizzazione: si vede nell'indirizzo della pagina, quindi meglio un nome che non
dica quale clinica è.

1. **L'organizzazione.** Su github.com, con il tuo account: la tua foto in alto a destra → **Settings** →
   **Organizations** → **New organization** → il piano **Free** → il nome, la tua email → nessun invito.
2. **Il posto dei numeri.** Apri `https://github.com/new?owner=NOME&name=dati-1&visibility=public`, metti **Add README**
   su **On**, poi **Create repository**.
3. **Il posto della pagina.** Lo stesso con `https://github.com/new?owner=NOME&name=cruscotto&visibility=public`.
4. **I file della pagina.** In `cruscotto`: **Add file** → **Upload files** → trascini quello che c'è nella cartella che
   ti preparo (anche la cartella `fonts`) → **Commit changes**.
5. **La pagina va online.** In `cruscotto`: **Settings** → **Pages** → sotto **Source** scegli **Deploy from a branch**
   → ramo **main**, cartella **/ (root)** → **Save**. Dopo qualche minuto (al massimo dieci) l'indirizzo
   `https://NOME.github.io/cruscotto/` dice che serve il collegamento con la chiave: è giusto così.
6. **Il permesso per il programma.** Apri
   `https://github.com/settings/personal-access-tokens/new?name=Cruscotto&target_name=NOME&expires_in=366&contents=write`.
   Controlla che **Resource owner** sia la tua organizzazione. In **Repository access** scegli **Only select
   repositories** → `dati-1`. Poi **Generate token** e copia il codice: si vede una volta sola.
7. **Nel programma.** *Configura → Cruscotto online*: il nome dell'organizzazione, il codice, **Salva**. Poi **Accendi**
   e **Manda adesso**. Quando dice che i numeri sono partiti, mostri il collegamento e lo inquadri con il telefono.
8. Cancelli il codice dagli appunti di Windows: Win+V → **Cancella tutto**.

Una volta all'anno il permesso scade: il programma lo dice 30 giorni prima, e si rifanno solo i passi 6, 7 (Salva) e 8.

### Da sapere prima di dire sì
- Chi trova `NOME/dati-1` vede che ogni mezz'ora arriva un file chiuso. Negli invii c'è scritto «Cruscotto», ma
  nell'attività del progetto si vede il tuo nome utente di GitHub. I numeri no: senza la chiave non si aprono. Un
  secondo account solo per la macchina nasconderebbe il tuo nome, ma sono altri dieci minuti e un'altra email: si può
  fare anche dopo, cambiando solo il permesso.
- I file vecchi possono restare leggibili a chi conosce il loro codice, sempre chiusi. Cambiare la chiave protegge
  quelli nuovi, non quelli già mandati.
- GitHub non promette che la pagina risponda sempre. Se non risponde, il programma in clinica va avanti come ogni
  giorno.

### Quello che solo il sito vero può confermare
- Il primo invio sopra il README; la riscrittura del ramo (`force`), che su un progetto nuovo dovrebbe essere permessa.
- L'autore fisso degli invii («Cruscotto»), che GitHub dovrebbe accettare com'è.
- L'intestazione con la scadenza del permesso, da cui il programma prende la data dell'avviso.
- I nomi dei pulsanti il giorno in cui lo si fa.
