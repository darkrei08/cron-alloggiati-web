# Wayfinder map: Archivio locale delle ricevute Alloggiati Web

## Destination

Una specifica MVP implementabile per un prodotto open source, locale-first e professionale, che assista l'utente autorizzato nel collegamento ad Alloggiati Web, nel download delle ricevute disponibili, nell'archiviazione verificabile su filesystem/cartelle montate e nell'esecuzione via Docker. GUI locale, CLI e browser automation/API saranno definiti dalla specifica; il cloud multiutente e gli storage cloud nativi sono futuri.

La specifica deve distinguere ciò che il portale consente ufficialmente da ciò che non è verificabile o non va promesso, incluso il recupero di ricevute fino al 2020.

## Notes

- Dominio: credenziali Questura, Alloggiati Web, ricevute, conservazione documentale, privacy e automazione locale.
- Consultare: grilling, domain-modeling, research, engineering-excellence, tigerstyle, container-test-matrix, cognitive-doc-design e issue-ops quando si passerà all'esecuzione.
- Preferenze già espresse: Docker prima; GUI locale + CLI; vault locale cifrato; filesystem/cartella montata; prodotto pronto per uso professionale; cloud in una fase successiva.
- Nessuna credenziale reale deve entrare nel repository, nei log o nella memoria.

## Decisions so far

- Destinazione scelta: produrre prima una specifica MVP, non implementare subito.
- Perimetro iniziale: locale/Docker, con cloud multiutente rinviato.
- Storico: il recupero fino al 2020 è un obiettivo da verificare, non una promessa.
- Segreti: vault locale cifrato.
- Archivio: filesystem locale e cartella montata.
- Ricerca iniziale: il Web Service ufficiale documenta token WSKEY e ricevute fino a 30 giorni; il recupero fino al 2020 non è verificato e non sarà promesso.
- Ricerca iniziale: core locale con Web Service ufficiale; BrowserOS Neo è ammesso per test e assistenza interattiva autorizzata, ma non come dipendenza embedded Docker. Profili/sessioni sono segreti e non vanno versionati.
- Ricerca iniziale: gli esempi MIT/AGPL attribuiti a Federico Calicchia sono contestuali; non è stata trovata una raccomandazione generale verificata.
- Test Neo autorizzato completato: elenco ricevute e due download PDF verificati; nessun contenuto è stato aperto o copiato e nessun bypass è stato tentato.
- Manuali ufficiali revisionati: matrice 16x4, limite ricevute 30 giorni, Web Service `GenerateToken`/`Ricevuta`/`Tabella`, e supporto a più appartamenti per utenze abilitate.
- Contratto MVP chiuso nel ticket [04 - Confine MVP di archivio e operatività professionale](issues/04-mvp-archive-contract.md): profili multi-struttura/appartamento, PDF+manifest+hash, PostgreSQL, ZIP export, GUI/CLI/scheduler, Redis sessioni/realtime, backup cifrato, retention minima 5 anni, job idempotenti/resumable, AGPLv3 e vector search opt-in.
- Miglioramento implementativo: OpenAPI 3.1 + JSON Schema 2020-12 per il contratto statico, fixture di interazione e contract test provider/consumer prima dell'integrazione.
- Miglioramento implementativo: il worker SOAP deve rifiutare DTD/entity/external references, non abilitare `xml_huge_tree`, usare TLS verificato, timeout e limiti di risposta, e non registrare XML grezzo.
- Miglioramento implementativo: backend distingue prevenzione del doppio dispatch da esecuzione concorrente (`ShouldBeUnique` vs `WithoutOverlapping`), mantenendo PostgreSQL come autorità durevole.

## Not yet specified

- Quali date storiche oltre i 30 giorni siano eventualmente disponibili resta non verificato e non promesso.
- Verifica completa cross-platform e packaging nativo Windows, Flatpak/Linux e macOS oltre il bundle Docker Compose.
- Inventario finale delle licenze delle dipendenze, separazione del marchio e policy di redistribuzione AGPLv3.
- Threat model, GDPR, responsabilità dell'operatore e criteri di rilascio professionale.
- Dettagli di cifratura, audit e retention sincronizzata per il vector store opt-in delle ricevute.
- Cloud multiutente, provider cloud nativi, dashboard e procedure di supporto future.

## Out of scope

- Bypass di autenticazione, CAPTCHA, limiti temporali, controlli anti-automazione o autorizzazioni del portale.
- Acquisizione o uso di credenziali reali di terzi.
- Cloud multiutente e gestione centralizzata delle credenziali nella MVP.
- Pubblicazione o distribuzione di ricevute, dati ospiti o dati personali nel repository.

## Frontier

- [Implementation graph](implementation/README.md): six-repository implementation graph is defined and refined with contract/security controls.
- [06 - Repository topology and module stacks](implementation/06-repository-topology-and-stacks.md): resolved by the operator; six repositories reference pinned master contracts.
- [07 - Master contracts](implementation/07-master-contracts.md): ready; OpenAPI 3.1, JSON Schemas and six synthetic SOAP fixtures validate locally.
- Backend ticket 08 is ready at `cron-alloggiati-web-backend` commit `ea88c11`; worker ticket 09 is ready at `cron-alloggiati-web-worker` commit `6b993c4`.
- Frontend ticket 10 is ready at `cron-alloggiati-web-frontend` commit `d96ed01`; CLI ticket 11 is ready at `cron-alloggiati-web-cli` commit `0717825`.
- Infra ticket 12 is ready at `cron-alloggiati-web-infra` commit `9c3c723`, composing pins for backend `ea88c11`, worker `6b993c4`, frontend `d96ed01` and CLI `0717825`.
- Cross-platform ticket 14 is ready: Linux Compose health/cleanup and the Linux distribution shell matrix pass; Windows and macOS are explicitly not run from this Linux host.
- The MVP execution graph is complete through ticket 14. Optional vector search ticket 13 remains disabled and unimplemented.
- Ticket 15 realigns the worker with the published SOAP operations and records the authenticated live receipt test; credentials remain in the git-ignored `worker/.env.portal.test`.
- [16 - Execute one receipt job end to end from the GUI](implementation/16-full-stack-job-execution.md) is resolved: a real job reached `succeeded` from a browser click, the PDF/manifest/SHA-256 landed under `ARCHIVE_PATH`, a quiet window is `skipped`, and a re-run does not duplicate the archive.
- [16a - Receipt flow and Compose stack remediation plan](implementation/16a-receipt-flow-remediation-plan.md) records the audit and closes the three residual defects: cursor resume, the job id kept on a failed dispatch, and an asynchronous database queue worker; it also records the nginx upstream fix.
- Published for review as PR #1 (`dev` -> `main`) in this repository, with backend `ea88c11`, worker `6b993c4`, infra `9c3c723`, frontend `d96ed01` and cli `0717825` on their `dev` branches.
- [17 - Determinare il cooldown del refresh massivo delle ricevute su iOS](issues/17-ios-receipt-refresh-cooldown.md) is in progress: operator screenshot confirms an automatic retry floor of at least six hours per structure/date, with manual `Riprova` separate.
