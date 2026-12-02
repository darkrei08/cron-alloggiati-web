# 04 - Confine MVP di archivio e operatività professionale

Type: grilling
Status: resolved
Blocked by: 01, 02, 03

## Question

Dopo le ricerche, fissare con l'utente il contratto della MVP: struttura dei profili e delle ricevute, formato dei file, manifest/checksum/audit, retention e backup, job manuale o schedulato, interazione per la matrice, errori e resume, criteri di sicurezza e supporto. La decisione deve lasciare una specifica abbastanza precisa da poter essere implementata senza inventare requisiti.

Prerequisiti verificati: il manuale ufficiale conferma 16 gruppi di 4 codici, tre tentativi errati con nuovo login, ricevute PDF solo negli ultimi 30 giorni, Web Service `GenerateToken` + `Ricevuta`, tabelle CSV e supporto ufficiale a più appartamenti per utenze abilitate.

## Answer

Il contratto MVP è chiuso così:

- **Profili**: più strutture e più appartamenti, con credenziali, WSKEY e archivio separati per struttura; un solo utente locale, niente cloud multiutente.
- **Fonte archivio**: PDF originale immutabile + manifest JSON + SHA-256. PostgreSQL è l'unico indice/metastore e conserva metadati, stato job e audit. ZIP è un export ricostruibile, non la fonte primaria.
- **Operatività**: avvio manuale dalla GUI, CLI schedulabile e scheduler configurabile dalla GUI; un job engine condiviso.
- **Runtime**: Docker Compose con GUI web locale, CLI, worker e PostgreSQL; Redis è incluso per sessioni/realtime. Il Web Service ufficiale resta il percorso di download; BrowserOS Neo è adattatore opzionale per test/assistenza, non dipendenza del core.
- **Segreti**: portachiavi OS per password/WSKEY, fallback a vault cifrato con passphrase; matrice richiesta durante il flusso e mai persistita.
- **Conservazione**: minimo 5 anni con estensione; nessuna cancellazione automatica prima della scadenza. Cancellazioni manuali con audit.
- **Backup**: mirror cifrato su cartella montata con PDF, manifest e dump PostgreSQL; verifica hash e indicazione dell'ultima copia valida.
- **Job**: idempotente e resumable. Chiave struttura+data+protocollo/hash; skip dei file già verificati; retry limitati con backoff; errore permanente visibile; ripresa dal punto interrotto.
- **Vector search**: disponibile opt-in per singola struttura su PDF ricevute completi e manuali. Richiede cifratura separata, accesso controllato, retention sincronizzata, audit e threat model; non è necessario al percorso di download.
- **Licenza**: AGPLv3 per il codice; licenze e avvisi delle dipendenze inventariati separatamente; marchio e ricevute esclusi dal repository.
- **Limite storico**: il prodotto non promette date oltre i 30 giorni documentati. Il recupero fino al 2020 resta non verificato e nessun bypass è ammesso.

Questa decisione lascia una specifica implementabile senza aggiungere servizi o comportamenti non richiesti.
