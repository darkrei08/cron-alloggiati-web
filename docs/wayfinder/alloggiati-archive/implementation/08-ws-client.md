# 08 - Implement the official Alloggiati Web Service adapter

Type: task
Status: planned
Blocked by: 06, 07

## Scope

Implement `GenerateToken`, token validation, `Ricevuta` and `Tabella` against the official SOAP contract using synthetic fixtures. Enforce the last-30-days boundary and structure-scoped credentials. Do not implement browser scraping or bypass behavior in this ticket.

## Acceptance

- SOAP requests and responses are covered by deterministic fixtures;
- token expiry and service errors are mapped without logging secrets;
- dates outside the official window are rejected locally;
- PDF bytes are returned without being inspected or logged;
- `Tabella` can represent apartment IDs for enabled accounts;
- no live credentials are used in tests.
