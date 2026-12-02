# 05 - Accesso autorizzato per test del portale

Type: task
Status: resolved
Blocked by:

Requires: un account e una struttura autorizzati, forniti tramite login umano in BrowserOS Neo o prompt locale; mai in chat, ticket, repository, log o screenshot.

## Question

Preparare un test manuale e riproducibile sul portale con l'utente presente: avviare e connettere BrowserOS Neo, aprire una tab dedicata, far eseguire il login e la matrice all'utente, verificare solo le funzioni di download consentite e produrre screenshot redatti. Definire prima cosa non catturare e cancellare profili/sessioni dopo la prova. Se Neo non è disponibile, usare il prompt locale. Il test non deve provare bypass di autenticazione, CAPTCHA, limiti temporali o controlli anti-automazione.

## Answer

Test eseguito con BrowserOS Neo sulla sessione Alloggiati Web già autenticata dall'utente, senza inserire o leggere credenziali in chat. La pagina `Ricevute.aspx` ha mostrato due ricevute negli ultimi 30 giorni: 28/11/2026 con 4 schedine e 23/11/2026 con 2 schedine. Sono stati verificati due flussi di download consentiti:

- link ricevuta fornito dall'utente: `DwnFile.ashx?T=0&P=202600092049-MT` -> PDF scaricato, 67.358 byte, `/data/downloads/202600092049-MT (1).pdf`;
- link ufficiale "Scarica l'Ultima Ricevuta": `DwnFile.ashx?T=0&P=28/11/2026` -> PDF scaricato, 67.376 byte, `/data/downloads/28_11_2026.pdf`.

È stato catturato uno screenshot della pagina elenco ricevute per verifica visiva. Non sono stati aperti o copiati i PDF, non è stato eseguito alcun tentativo su date oltre il limite dichiarato e non sono state modificate pagine o dati del portale. Gli screenshot e i PDF restano sul computer/browser dell'utente e non vengono aggiunti al repository.
