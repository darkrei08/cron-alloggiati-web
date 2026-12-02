# 09 - Implement worker, official SOAP adapter and archive

Type: task
Status: planned
Blocked by: 07
Repository: cron-alloggiati-web-worker

## Scope

Create a separate Python worker repository consuming the pinned contracts. Own WSKEY generation/validation, `Tabella`, `Ricevuta`, official 30-day validation, vault access, PDF bytes, canonical filesystem archive, manifests, hashes, bounded retry/backoff, resume and encrypted mounted-folder backup. Communicate job state through the backend contract; do not write an alternative metadata authority.

## Acceptance

- SOAP fixtures from the master pass deterministically;
- dates outside the official window are rejected locally;
- raw credentials, cookies and tokens are never logged or persisted in manifests;
- repeated work is idempotent and interrupted jobs resume;
- PDF, manifest and SHA-256 sidecar are written atomically;
- backup verification detects corruption;
- no live credentials are used in automated tests.
