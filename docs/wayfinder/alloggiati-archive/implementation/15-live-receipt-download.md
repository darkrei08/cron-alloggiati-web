# 15 - Live receipt download: align the worker and verify one real run

Type: task
Status: live verification complete; ticket 16 is the only remaining overall blocker
Blocked by: ticket 16 full-stack implementation; credentials remain local and git-ignored
Repositories: `cron-alloggiati-web-worker` (code and test), this repository (SOAP fixtures)

## Scope

Make the official `GenerateToken` / `Authentication_Test` / `Ricevuta` path usable
against the published service, and add an operator-run test that downloads the
receipts of the last 30 complete days into the canonical archive. Credentials live
only in a git-ignored local file.

## Defects corrected

The worker could not have authenticated against the real service:

- `GenerateToken` sent `Username` and `Posizione`; the published operation takes
  `Utente`, `Password` and `WsKey`. The device-code matrix belongs to the browser
  login and is never sent to the service.
- `Authentication_Test`, `Tabella` and `Ricevuta` did not send `Utente`, and
  `Ricevuta` sent `Data` as `YYYY-MM-DD` instead of `YYYY-MM-DDT00:00:00`.
- The SOAP body element carried no `AlloggiatiService` namespace and the
  `SOAPAction` header lacked the `AlloggiatiService/` prefix.
- Parsers required `<Errore>` and `<Token>`, but the published responses use
  `<ErroreDettaglio>` and `<token>`, and `Ricevuta` returns `<PDF>` beside
  `RicevutaResult` with no protocol or schedine fields.
- The synthetic fixtures encoded the same wrong shapes, so the suite was green
  against a service that does not exist.

## Secret file

`worker/.env.portal.test` is git-ignored; `worker/.env.portal.test.example` documents
it. Required keys are `ALLOGGIATI_UTENTE`, `ALLOGGIATI_PASSWORD` and
`ALLOGGIATI_WSKEY`; optional keys set the archive directory, structure UUID and the
pause between calls. The WSKEY is generated in the authenticated portal area and is
not the device-code matrix. Request fields are redacted from tracebacks, and the test
never prints credential values.

## Test

`worker/tests/test_portal_live.py` reads and validates the token, requests
`Tabella` for `ListaAppartamenti` (reported, not fatal when the account has no apartment
capability) and requests every date in the official window through `Ricevuta`. It checks that the bytes start with `%PDF-` *before* archiving, writes the PDF
with `ArchiveWriter` (PDF, manifest and SHA-256 sidecar) and asserts that at least one
receipt arrived. The manifest can therefore never mark a non-PDF as verified. Rejected
days are reported with their safe error codes. The test is skipped for every run
without a filled secret file, so no automated suite contacts the portal.

## Live protocol probe (no credentials used)

One request per operation was sent to `service.asmx` with a non-existent user and a
synthetic token. The endpoint accepted every envelope (`HTTP 200`, no SOAP fault), so
the namespace, `SOAPAction`, field names and `Data` format are correct, and the real
error shape is now known:

- `GenerateToken`: `<result><esito>false</esito><ErroreCod>1</ErroreCod>
  <ErroreDes>UTENTE_INESISTENTE</ErroreDes><ErroreDettaglio/></result>`, with no
  `GenerateTokenResult` element at all;
- `Authentication_Test`, `Tabella`, `Ricevuta`: `<esito>false</esito><ErroreCod>9</ErroreCod>
  <ErroreDes>ERRORE_AUTENTICAZIONE</ErroreDes><ErroreDettaglio>...</ErroreDettaglio>`, and
  `Ricevuta` returns no `PDF` element.

`ErroreCod` is now preferred over `ErroreDettaglio` (a non-zero code is stable, the
detail is untrusted), so a live rejection reports `1` or `9` and never the portal text.
The four captured payloads are fixtures, with a test for each.

## Review hardening

- The authoritative WS manual (`MANUALEWS.pdf`, rev. 01) documents
  `EsitoOperazioneServizio` as `<esito>`, `<ErroreCod>`, `<ErroreDes>`,
  `<ErroreDettaglio>`; the earlier `?op=` pages showed only the detail. SOAP faults,
  non-empty `ErroreDettaglio`, a non-zero `ErroreCod`/`Errore`, `<esito>false</esito>`
  and a missing result element are now errors. A detail wins over a code instead of
  being masked, and `Authentication_Test` can no longer return success for an empty body.
- `Tabella` is documented as a `;`-separated CSV whose first row is the header
  `IDAPP;Descrizione;COMUNE;PROV;Indirizzo;Proprietario`. The parser now uses the
  `csv` module (quoted separators and newlines stay inside a field) and skips the
  header by requiring a numeric `IDAPP`.
- Line-wrapped base64 in `<PDF>` is accepted; a malformed payload still fails.
- `Tabella` parses the documented `CSV` response (falling back to the older
  synthetic `Elemento` list).
- Redaction moved to `redaction.py`: credentials, tokens, SOAP fields, response
  payloads and PDF bytes all render as `<redacted>`, including under
  `pytest --showlocals`, so stack locals and request objects no longer expose them.

## Acceptance

- documented request fields, namespace and SOAPAction are asserted by unit tests;
- documented response shapes parse, and service error detail is never surfaced;
- the live test is skipped without credentials and downloads into a git-ignored path;
- no credential value appears in test output, tracebacks or the repository.

## Verification

- PASS worker `/tmp/alloggiati-worker-test-venv/bin/python -m pytest -q` (33 passed, 1 skipped);
- PASS offline window tests: archive the returned PDF, skip empty days, reject non-PDF
  bytes before any file is written;
- PASS fault, `ErroreCod` precedence, `esito` false, missing-result (four operations),
  wrapped-base64 and CSV `Tabella` header/quoted-separator tests;
- PASS four captured live error payloads, each asserting the safe code and that the
  portal description is absent from the exception;
- PASS request-shape tests for `Authentication_Test` and `Tabella`;
- PASS `python3 -m compileall -q src tests`;
- PASS `python3 contracts/validate.py` with the realigned fixtures;
- PASS live wiring probe with synthetic credentials and a refused endpoint: the test
  reached the network and failed with `PortalTransportError` without printing values;
- PASS redaction check under `pytest --showlocals`: zero occurrences of the synthetic
  credential values in the failing output;
- PASS authenticated live run on 2026-12-03T08:55:53Z: from `worker/`,
  `/tmp/alloggiati-worker-test-venv/bin/python -m pytest -q tests/test_portal_live.py -s`
  completed with 3 passed in 38.57s; the captured output contained no credential values.
- PASS the live run used the published worker `471914f`, infra pin `99c76f0` and master
  commit `749fd9b`; the secret file was present and complete but was not staged or read into
  repository output.
- PASS final GUI check on the built bundle served with a contract-shaped stub API in
  headless Chromium: structures and apartments render, the date window is
  `today-30 .. yesterday`, job creation shows `pending`, refresh shows `Succeeded`,
  archive search returns the entry, an out-of-window start date is rejected and
  disables submission, no console errors.
- PASS successful `GenerateToken`/`Tabella`/`Ricevuta` responses and receipt PDF archive
  were exercised by the authenticated live test; ticket 16 remains the only blocker for the
  complete GUI -> backend -> worker flow.

## Handoff

- Worker changes: `src/alloggiati_worker/adapter.py`, `src/alloggiati_worker/soap.py`,
  new `src/alloggiati_worker/redaction.py`, `tests/test_soap.py`, `tests/test_worker.py`,
  new `tests/test_portal_live.py`, `.gitignore`, `.env.portal.test.example`, `README.md`.
- Fixtures realigned in this repository: `contracts/fixtures/soap/generate-token-response.xml`,
  `authentication-test-response.xml`, `ricevuta-response.xml`,
  `ricevuta-empty-response.xml`, `service-error-response.xml`,
  `tabella-response.xml`; copied to `worker/contracts/fixtures/soap/`.
- Next action: fill `worker/.env.portal.test` locally and run
  `python -m pytest -q tests/test_portal_live.py -s`; record the live result without
  committing the secret file.
