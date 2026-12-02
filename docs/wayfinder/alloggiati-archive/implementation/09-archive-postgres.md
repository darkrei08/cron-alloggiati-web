# 09 - Implement canonical archive and PostgreSQL index

Type: task
Status: planned
Blocked by: 06, 07, 08

## Scope

Persist structure profiles, receipt metadata, immutable PDF artifacts, JSON manifests, SHA-256 sidecars, integrity results and audit events. Use PostgreSQL as the durable index and filesystem as canonical file storage.

## Acceptance

- schema supports multiple structures and official apartment IDs;
- canonical path is deterministic and traversal-safe;
- repeated downloads are idempotent by structure/date/protocol/hash;
- manifest and hash are written atomically with the PDF;
- verified artifacts can be searched by structure, date, protocol and hash;
- synthetic fixtures prove corruption detection and no guest data in logs.
