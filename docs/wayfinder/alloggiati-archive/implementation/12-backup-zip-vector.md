# 12 - Implement backup, ZIP export and opt-in vector indexing

Type: task
Status: planned
Blocked by: 06, 07, 09, 10, 11

## Scope

Implement encrypted mounted-folder backup with PostgreSQL dump, hash verification, reconstructed ZIP export and opt-in vector indexing for full receipts plus manuals. Keep vector data isolated per structure and disabled by default.

## Acceptance

- backup reports the last valid copy and detects hash mismatch;
- ZIP export is reproducible and never replaces canonical files;
- vector indexing requires explicit per-structure opt-in;
- vector storage has separate access controls, retention and audit events;
- vector indexing does not block downloads when disabled or unavailable;
- no tokens, cookies or passwords enter backups, ZIPs or vector data.
