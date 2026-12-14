# gm – istruzioni per lavorare su questa repo

Sito personale "gm" (guardia medica) di Egest, gemello di egradeci7/sopravvivenza_farmaci.
Pubblicato su GitHub Pages, cifrato con password.

## Regole fisse
- `index.html` è SOLO la pagina cifrata. Il sorgente in chiaro non va mai nella repo, né il PDF del manuale (vedi .gitignore).
- Contenuti clinici (farmaci, indicazioni, dosaggi): solo dal manuale PDF che l'utente allega in chat. Nessuna altra fonte. Dato mancante → "Non indicato nel manuale".
- Ogni blocco farmaco finisce con una riga `{src:'Manuale, pp. X–Y'}`.
- Non modificare header, footer, interfaccia, colori (verde; "© 2026 LOKI" viola).
- A ogni aggiornamento: alzare numero di versione e data sia nell'header (`.ver`) sia nel footer, e il nome cache in `sw.js`.
- Escluso su richiesta dell'utente: tutto il capitolo Primo intervento (pp. 202–227), comprese le dosi pediatriche dei morsi.
- Numerazione versioni: parte da 1.x (la 0.6 è diventata 1.6); ogni pubblicazione +0.1.
- Lavoro a blocchi: prima piano (apparati/sistemi + pagine), conferma dell'utente, poi 2-3 schede per blocco, fermandosi dopo ogni blocco.

## Flusso tecnico
La password la fornisce l'utente in chat; non scriverla in nessun file.
```
export GM_PW='...'
python3 tools/crypt.py dec index.html /tmp/gm-src.html     # sorgente in chiaro (fuori dalla repo)
# modificare /tmp/gm-src.html: capitoli nella sezione CAPITOLI dello script (formato descritto nei commenti)
python3 tools/crypt.py enc /tmp/gm-src.html index.html
git add -A && git commit -m "Versione X.Y" && git push
```

## Anteprima su claude.ai
Dopo ogni blocco ripubblicare anche l'anteprima privata (artifact slug `b2294f1c-2b86-45d2-98b8-ac92faf345bb`):
la stessa pagina in chiaro, con `<meta name="claude:search" ...>` dopo `<title>`. È visibile solo al proprietario: non condividerla.

## Correzioni dell'utente (prevalgono sul testo del manuale)
- Indometacina nella pericardite: ogni 8 ore (il manuale riporta 9).
- Morfina: la fiala è da 10 mg; nello scompenso acuto ½ fiala (5 mg) EV, SC o IM in un'unica riga.
- Paracetamolo adulto e sopra i 12 anni: massimo 3 g nelle 24 ore, una dose ogni 6–8 ore (vale per tutte le schede).
- Paracetamolo pediatrico, massimo nelle 24 ore: 60 mg/kg sotto i 3 mesi, 80 mg/kg 3–12 mesi, 100 mg/kg sopra i 12 mesi (schema di p. 110).
- Asma ≤ 5 anni, forma lieve-moderata: salbutamolo 2–6 puff ogni 20 minuti nella prima ora.
- Scabbia: permetrina ripetibile dopo 7 giorni (testo, non la tabella). Pediculosi: malathion ripetuto dopo 8 giorni se serve (testo, non la tabella).
- Scarlattina > 40 kg: amoxicillina/clavulanico 875 + 125 mg 2 volte/die (il manuale scrive mg/kg/die, refuso).
- Impetigine nell'adulto: amoxicillina/clavulanico 1 g 3 volte/die per 7–14 giorni; claritromicina 250 mg ogni 12 ore per 7–14 giorni.
- Tolti su richiesta dell'utente (non reinserire): idrocortisone nel parto precipitoso; terlipressina; adrenalina SC nelle punture d'insetto (adulto e bambino: rimando all'adrenalina IM); metamizolo nella convulsione febbrile; rimando alla tabella oppioidi per fentanyl/buprenorfina/tramadolo/codeina; megestrolo; budesonide nel COVID; anticorpi monoclonali COVID; trimetoprim/sulfametossazolo nella prostatite.
