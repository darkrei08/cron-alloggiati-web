# Implementation improvements from standards research

Date checked: 2026-12-02

## Decisions applied to the ticket graph

1. **Static and interaction contracts**: use OpenAPI 3.1 with JSON Schema 2020-12 for resource shapes and validation. Add interaction fixtures now; add consumer/provider contract tests when the backend and clients exist. OpenAPI is the normative broad contract; Pact-style interaction testing is complementary, not a replacement.
2. **SOAP XML hardening**: the Python worker must use explicit XML protections (`forbid_dtd`, `forbid_entities`, `forbid_external`) and must not enable `xml_huge_tree` by default. Reject external XML references and never log raw SOAP bodies.
3. **Queue semantics**: Laravel backend jobs must distinguish duplicate dispatch prevention (`ShouldBeUnique`) from execution overlap prevention (`WithoutOverlapping`). Configure lock expiry and retry attempts explicitly; Redis locks must not become the durable job authority.
4. **Boundary checks**: worker requests require TLS verification, bounded connect/read timeouts, response-size limits and safe error mapping. The 30-day date boundary is checked before any network call.
5. **Contract-first sequencing**: ticket 07 lands schemas and synthetic fixtures in the master repository before backend/worker/client implementation. Child repositories pin the master commit and validate against it.

## Sources

- OWASP XML External Entity Prevention Cheat Sheet: https://cheatsheetseries.owasp.org/cheatsheets/XML_External_Entity_Prevention_Cheat_Sheet.html
- Laravel 12 Queues: https://laravel.com/docs/12.x/queues
- OpenAPI Specification 3.1: https://spec.openapis.org/oas/v3.1.html
- Pact documentation: https://docs.pact.io/
- Zeep settings and XML security: https://docs.python-zeep.org/en/latest/settings.html
