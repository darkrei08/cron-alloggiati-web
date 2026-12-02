# 01 - Vincoli ufficiali di Alloggiati Web e recupero storico

Type: research
Status: resolved
Blocked by:

## Question

Quali sono, secondo fonti ufficiali e verificabili, i flussi supportati da Alloggiati Web per login, WSKEY, matrice/codici, download e recupero delle ricevute? Qual è il limite temporale documentato o osservabile? Quali condizioni d'uso, rate limit, anti-automation e vincoli di conservazione devono entrare nella specifica? Separare fatti, testimonianze non ufficiali e ipotesi; non tentare bypass.

## Answer

Le fonti ufficiali consultate descrivono il Web Service SOAP `https://alloggiatiweb.poliziadistato.it/service/service.asmx`, con `GenerateToken` usando utente, password e WSKEY, seguito da `Ricevuta` con data `YYYY-MM-DDT00:00:00`. Il metodo restituisce il PDF in Base64 e accetta le date degli ultimi 30 giorni, escluso il giorno corrente. La FAQ ufficiale indica che le ricevute restano scaricabili per 30 giorni e devono essere conservate digitalmente per 5 anni. Il recupero fino al 2020 non è quindi una capacità ufficialmente verificata: la specifica non lo prometterà e non implementerà bypass. Le pagine ufficiali non bastano da sole a definire un'automazione browser; il flusso dovrà rispettare autorizzazione, limiti e risposte del servizio.

Fonti: `research/portal-wskey.md` e `research/portal-retention.md`, con manuale WS, manuale utente, FAQ e decreto ministeriale ufficiali.
