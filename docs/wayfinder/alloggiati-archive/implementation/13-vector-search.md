# 13 - Add optional isolated vector indexing

Type: task
Status: planned
Blocked by: 09
Repository: cron-alloggiati-web-worker or a separately approved vector repository

## Scope

Add full-PDF/manual indexing only after a threat model and explicit per-structure opt-in. Keep vector data encrypted, isolated, auditable and retention-synchronized. This ticket must not block retrieval, archive integrity or backup.

## Acceptance

- feature is disabled by default;
- opt-in is explicit per structure and reversible;
- tokens, cookies, passwords and unrelated tenant data are excluded;
- vector access and deletion are audited;
- disabling the vector component leaves download and archive workflows functional.
