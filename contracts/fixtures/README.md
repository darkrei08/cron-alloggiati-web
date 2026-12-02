# Synthetic fixtures

All files in this directory are synthetic contract fixtures. They contain no real credentials, portal session state, guest data or real receipt bytes.

SOAP fixtures intentionally use placeholder values such as `SYNTHETIC_USER`, `SYNTHETIC_TOKEN` and `SYNTHETIC-0001`. The worker must test XML hardening against DTD, entity and external-reference inputs without adding those attack payloads to production logs.
