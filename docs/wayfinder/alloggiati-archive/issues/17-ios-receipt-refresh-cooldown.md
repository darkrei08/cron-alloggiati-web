# 17 - Determinare il cooldown del refresh massivo delle ricevute su iOS

Type: research
Status: in_progress
Blocked by: none; ticket 15 può fornire evidenza live opzionale, ma non è necessaria per la prima ricerca

## Question

Capire quale meccanismo produce nell'app iOS **Alloggiati App - Aiuto x Host** il comportamento percepito come cooldown durante `Controlla tutti` o il recupero automatico delle ricevute, distinguendo:

1. ritardo locale tra chiamate `Ricevuta`;
2. cache e skip delle date già verificate;
3. attesa perché la ricevuta diventa disponibile dal giorno successivo;
4. retry/backoff su errori transitori;
5. limite o throttling del Web Service ufficiale;
6. scheduling foreground/background di iOS.

La decisione deve stabilire quale comportamento implementare nel nostro worker/backend/frontend senza copiare codice proprietario, senza reverse engineering non autorizzato e senza aumentare il carico sul portale.

## Evidence currently available

Le fonti pubbliche confermano il comportamento funzionale, non un intervallo tecnico preciso in minuti:

- [App Store Italia](https://apps.apple.com/it/app/alloggiati-app-aiuto-x-host/id6757504486): l'app usa i Web Service ufficiali, supporta ricevute PDF e le note di versione indicano recupero automatico all'apertura, nuovi tentativi quando le ricevute non sono pronte e promemoria dal giorno successivo all'invio.
- [Guida Alloggiati App](https://alloggiatiapp.semproxlab.it/app/guida.html): descrive `Controlla tutti` come controllo automatico delle ricevute mancanti su più giorni, badge/reminder e distinzione tra ultimi 30 giorni e archivio storico.
- [FAQ Alloggiati App](https://alloggiatiapp.it/app/faq.html): dichiara che l'app usa credenziali e WSKEY per i Web Service ufficiali e che la disponibilità delle ricevute dipende dal servizio esterno.
- [Sito del produttore](https://semproxlab.it/index.html): identifica il prodotto e il produttore indipendente dalla Polizia di Stato.
- Manuali ufficiali già archiviati nel progetto: il portale espone le ricevute disponibili entro la finestra documentata di 30 giorni escluso il giorno corrente.

**Non verificato:** un valore documentato come `cooldown = N minuti`, un header `Retry-After`, un rate limit pubblico o la logica interna del binario iOS.

## New evidence from the operator screenshot

Screenshot supplied by the operator: `/root/.cache/pi-tmp/heeler.nI03C8zy/stage-d3f99954-dd20-43f7-8e25-a68f9648dfda/image.jpg`.

For structure **Battista10**, the receipt screen shows:

- `Cerca ricevute negli ultimi 30 giorni` with `Date da verificare nel periodo: 28`;
- an explicit explanation that the count is dates to verify, not missing receipts, and includes days without submissions and submissions made outside the app;
- pending receipts for submissions made in the app are rechecked from the day after sending;
- if a receipt is unavailable, the app retries **after at least 6 hours**, at the next app opening or when iOS permits background activity;
- manual per-date `Riprova` is available, so the six-hour rule is an automatic retry floor, not necessarily a hard manual-action lock;
- each date keeps a last-check state, for example `Nessuna ricevuta all'ultimo controllo` and `Controllato 14 h e 44 min`;
- an already saved receipt is shown as `Salvata` with an `Apri` action.

This is enough to replace the earlier unknown with a product requirement: automatic retries must not occur more often than six hours per structure/date, while an explicit manual retry may be a separate operator action. The screenshot does not prove whether the six-hour timer is enforced by iOS scheduling, the app, or the portal.

## Decision to resolve

Scegliere una politica di recupero verificabile e configurabile:

- una sola coda per struttura/WSKEY, con `WithoutOverlapping` e nessun parallelismo sulle date della stessa struttura;
- `next_attempt_at`, `last_attempt_at`, contatore tentativi e cursore persistiti in PostgreSQL;
- skip delle date già archiviate e verificate;
- skip locale di oggi e delle date fuori dalla finestra ufficiale;
- pausa minima configurabile tra richieste `Ricevuta`, con default prudente e jitter;
- cooldown automatico di almeno 6 ore per la coppia struttura/data quando l'ultimo controllo non ha prodotto una ricevuta;
- azione manuale `Riprova` separata, auditabile e non usata dal job automatico per aggirare il cooldown;
- exponential backoff con cap per errori transitori, senza retry per errori permanenti;
- ripresa dopo restart dal cursore senza ripartire con un burst;
- frontend/CLI che mostrano stato e prossimo tentativo, senza promettere un tempo di disponibilità del portale;
- eventuale intervallo diverso per struttura solo dopo evidenza autorizzata e misurabile.

Il valore di default non va inventato come fatto sull'app concorrente. Va trattato come parametro operativo locale, documentato e modificabile senza ricompilare.

## Implementation locations to evaluate

- `worker/src/alloggiati_worker/adapter.py`: trasporto, timeout, classificazione degli errori e contatore delle chiamate `Ricevuta`.
- `worker/src/alloggiati_worker/`: nuovo scheduler/pacing boundary, clock iniettato e fake transport per test deterministici; stato per data con `last_checked_at`, `next_auto_check_at` ed esito `saved`/`empty`/`error`.
- `backend/database/migrations/` e `backend/app/Models/ReceiptJob.php`: cursore, ultimo tentativo, `next_attempt_at`, tentativi e stato durevole.
- `backend/app/Jobs/ProcessReceiptJob.php`: lock per struttura, retry/backoff e dispatch idempotente.
- `contracts/schemas/job-state.schema.json` e `contracts/openapi.json`: campi di stato e prossimo tentativo esposti ai client.
- `frontend/src/App.vue` e `frontend/src/api.ts`: countdown/stato non bloccante, retry esplicito e messaggi accessibili.
- `cli/src/alloggiati_cli/cli.py`: output dello stato e comando di retry senza spam di richieste.

## Research and validation plan

1. Documentare ciò che è osservabile dalle fonti pubbliche senza dichiarare un cooldown non dimostrato.
2. Cercare nei manuali Web Service ufficiali eventuali codici di errore, limiti o indicazioni di retry.
3. Usare fixture e fake clock per dimostrare: almeno una pausa tra chiamate, nessuna concorrenza per struttura, backoff con cap e ripresa senza duplicati.
4. Se l'utente autorizza un test live, usare una sola struttura e una finestra minima, registrando solo timestamp, operazione, status/codice e dimensione risposta; mai token, password, cookie, XML grezzo o dati ospite.
5. Non catturare, distribuire o decompilare il binario proprietario iOS senza autorizzazione esplicita e senza verificare i termini applicabili.

## Acceptance

- La decisione distingue fatti pubblici, screenshot dell'operatore, ipotesi e valori scelti dal nostro prodotto.
- Il cooldown automatico di 6 ore per struttura/data è esplicito nei test e nella documentazione; il retry manuale è distinto.
- Il worker non esegue richieste massivamente concorrenti per una struttura.
- Test con clock/transport sintetici dimostrano pacing, backoff, skip delle date verificate e resume.
- Un restart non genera un burst né duplica PDF canonici.
- UI e CLI espongono il prossimo tentativo senza esporre segreti.
- La documentazione non attribuisce all'app iOS un cooldown numerico non verificato.
- Nessun test automatico contatta il portale senza il file segreto locale previsto dal ticket 15.

## Out of scope

- Bypass di rate limit, CAPTCHA, autenticazione, disponibilità temporale o controlli anti-automazione.
- Copia del comportamento proprietario dell'app o reverse engineering non autorizzato.
- Parallelizzazione aggressiva per ridurre il tempo di recupero.
- Promessa di recupero di ricevute oltre la disponibilità ufficiale del portale.

## Research result (2026-12-03)

One `researcher` session gathered the public sources the acceptance asked for.

**Officially documented**

- `MANUALEWS.pdf` rev. 01 24/01/2022, page 17: `Ricevuta` accepts dates inside the last 30
  days excluding the current one and answers with `esito`, `ErroreCod`, `ErroreDes`,
  `ErroreDettaglio`. `GenerateToken` returns `issued`/`expires` (example 60 minutes).
  No rate limit, quota, concurrency cap, `Retry-After` or cooldown appears anywhere in it.
  https://alloggiatiweb.poliziadistato.it/PortaleAlloggiati/Download/Manuali/MANUALEWS.pdf
- `manuale.pdf` page 23: a WSKEY can be generated once a day; page 4: three wrong codes force a
  new login; page 16: the receipt list only covers the last 30 days.
  https://alloggiatiweb.poliziadistato.it/PortaleAlloggiati/Download/Manuali/manuale.pdf
- `FAQ.aspx`: 30-day download window, five-year retention, no request quota.
  https://alloggiatiweb.poliziadistato.it/PortaleAlloggiati/FAQ.aspx

**Observed or inferred**

- The "at least six hours" floor exists only in the operator's in-app screenshot; the app site
  and the App Store notes state no interval, so it is not publicly attributable to the portal.
- Six hours is also the official submission deadline for stays under 24 hours: different
  concept, never conflated.
- Our live runs see HTTP 200 with `esito=false` and an `ErroreCod`; no `429` has ever appeared.

**Pacing policy this supports**

Serial per structure, one date per call, 1.5-3 s jittered delay, at most 30 calls per run;
reuse the token until `expires` minus five minutes; six-hour automatic cooldown per
structure/date after an empty answer, with manual `Riprova` separate and audited; backoff
1 s / 5 s / 15 s / 60 s / 300 s capped at five attempts; no retry on authentication or
permanent codes; skip today, future dates and dates that already hold a verified manifest;
resume from the cursor with a 30 s startup spread; never auto-regenerate the WSKEY.

**Still unverified**

Whether the portal enforces server-side throttling and at which threshold, whether the six
hours are enforced by the app, iOS scheduling or the portal, and any `429`/`Retry-After`
behaviour. Absence of documentation is not absence of throttling.
