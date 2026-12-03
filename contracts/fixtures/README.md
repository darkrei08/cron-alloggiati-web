# Synthetic fixtures

Contract fixtures. None contains real credentials, portal session state, guest data or
real receipt bytes.

Four fixtures are captured from the live service with a non-existent user and a
synthetic token (`generate-token-error-response.xml`, `authentication-error-response.xml`,
`tabella-error-response.xml`, `ricevuta-error-response.xml`), so they carry the real
`EsitoOperazioneServizio` shape and a generic service message. The rest are synthetic.

SOAP fixtures mirror the official WS manual (`MANUALEWS.pdf`, rev. 01): every result
carries `esito`, `ErroreCod`, `ErroreDes` and `ErroreDettaglio`; `GenerateTokenResult`
adds `issued`, `expires` and `token`; `Ricevuta` returns `PDF` beside `RicevutaResult`;
`Tabella` returns a `;`-separated `CSV` whose first row is the header
`IDAPP;Descrizione;COMUNE;PROV;Indirizzo;Proprietario`. The worker also rejects SOAP
faults, `<esito>false</esito>`, missing result elements and non-base64 PDFs, and
accepts line-wrapped base64.

SOAP fixtures intentionally use placeholder values such as `SYNTHETIC_USER`, `SYNTHETIC_TOKEN` and `SYNTHETIC-0001`. The worker must test XML hardening against DTD, entity and external-reference inputs without adding those attack payloads to production logs.
