# Official Alloggiati Web manual review

Sources downloaded from the authenticated `Guide.aspx` page and reviewed with local `pypdf` extraction:

- `MANUALEALBERGHI.pdf` / Guida Servizio Alloggiati Web, 35 pages
- `MANUALEWS.pdf` / WS_ALLOGGIATI, Rev. 01, 24/01/2022, 21 pages
- `MANUALEPASSAGGIO.pdf` / migration to device codes, 4 pages

Official source page: https://alloggiatiweb.poliziadistato.it/AlloggiatiWeb/Guide.aspx

## Facts relevant to the MVP

1. **Authentication**
   - The user guide describes username + password followed by a randomly requested position from a device-code sheet containing 16 groups of 4 digits (User Guide, pp. 3-5).
   - Three wrong device-code attempts force username and password entry again (p. 5).
   - The migration guide confirms the device-code system replaces the old digital certificate flow.

2. **Receipt download**
   - The portal receipt page lists only days on which transmissions occurred and exposes date, number of submitted records, protocol and a PDF download action (User Guide, p. 19).
   - The guide states downloadable receipts are limited to the last 30 days and are digitally signed with a Police QR control code (p. 19).
   - The Web Service method `Ricevuta` accepts user, temporary token and a date; the manual explicitly limits the date to the last 30 days excluding the current day and returns a PDF byte array (WS manual, p. 17).

3. **Official Web Service**
   - Service endpoint: `https://alloggiatiweb.poliziadistato.it/service/service.asmx`; WSDL: `...?wsdl` (WS manual, p. 4).
   - `GenerateToken` uses username, password and WSKEY and returns a temporary token with issued/expiry timestamps (p. 7).
   - `Authentication_Test` validates the token (p. 8).
   - `Tabella` returns semicolon-separated CSV reference tables; for apartment-management accounts it also returns the active apartment list and IDs (p. 18).
   - Apartment-management accounts have methods to test/send records for one apartment or a file containing multiple apartment IDs; adding or disabling apartments is also exposed (pp. 11-16).

4. **Browser automation constraints**
   - The user guide explicitly says not to use browser Back/Forward buttons and to use the procedure's own controls (p. 15). The product should prefer the official Web Service for supported operations and keep browser automation narrow and visible.

## Product consequences

- MVP can implement receipt archival through `GenerateToken` + `Ricevuta`, with an explicit 30-day server-side window and no 2020 promise.
- The matrix is an interactive authentication input, not a credential to persist by default.
- The archive record should keep receipt date, protocol, number of schedine, source URL/operation, download timestamp, file hash and verification status without storing guest data in logs.
- Multi-apartment support is an official account capability, but should remain behind the MVP boundary until the archive contract is agreed.
- Do not use the example credentials printed in the official manuals; they are documentation examples and must never be treated as secrets or test accounts.
