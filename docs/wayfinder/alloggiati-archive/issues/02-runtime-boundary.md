# 02 - Runtime locale, browser automation e interfacce ufficiali

Type: research
Status: resolved
Blocked by:

## Question

Confrontare per una MVP locale GUI + CLI + Docker: API/WSKEY ufficiale, Playwright con browser visibile, BrowserOS/Neo, Lightpanda e alternative headless. Verificare confini reali di esecuzione, sessione interattiva, persistenza dei segreti, supporto Windows/Linux/macOS e compatibilità con un worker Docker. Raccomandare un confine minimo senza dipendere da servizi cloud o da browser remoto.

## Answer

Il confine minimo raccomandato è un core locale con adattatore Web Service ufficiale per le operazioni documentate, più Playwright in sessione visibile soltanto per i passaggi interattivi autorizzati. BrowserOS/Neo e Lightpanda restano integrazioni opzionali da valutare, non dipendenze del core: la ricerca disponibile non prova che siano sostituibili al browser ufficiale o che funzionino come servizio locale Docker. Playwright documenta Docker per test/sviluppo, uso di utente non-root e profilo seccomp per siti non fidati; `storageState` e profili persistenti contengono credenziali riutilizzabili e non devono entrare nel repository. L'MVP dovrà usare un profilo dedicato, vault locale cifrato e sessione interattiva controllata dall'utente.

Fonte: `research/playwright-docker.md` e skill BrowserOS Neo disponibile in questa sessione.

## Follow-up decision

BrowserOS Neo può sostituire Playwright per i test e per l'automazione assistita dall'operatore durante questa fase: l'utente può prendere il controllo per login, matrice, CAPTCHA o approvazioni, e Neo può produrre screenshot/download verificabili. Non deve però essere una dipendenza del prodotto MVP: Neo è un browser dedicato collegato via MCP, con profilo persistente sulla macchina dell'utente, non un runtime embedded garantito dentro Docker e non una API stabile da distribuire a tutti gli utenti. Il prodotto manterrà quindi il Web Service ufficiale come percorso principale; Neo sarà un adattatore opzionale di test/assistenza, mentre Playwright potrà restare un fallback tecnico solo se servirà un browser self-contained nel prodotto.

La compatibilità completa Windows/Linux/macOS resta una verifica separata. Il test Neo richiede che il browser sia avviato e connesso al client; se la connessione manca, non si usano fallback silenziosi.
