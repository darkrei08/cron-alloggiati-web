# 13 - Add optional isolated vector indexing

Type: task
Status: reopened (threat model recorded, engine implemented, exposure pending)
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

## Threat model (2026-12-03)

Assets: receipt PDFs and their text (guest names, documents, stay dates), the derived index,
the vault credentials, and the audit trail.

| Threat | Impact | Control |
| --- | --- | --- |
| Index reaches a shared or cloud location | Guest data disclosure | Index lives under a dedicated `VECTOR_ROOT` outside the canonical archive; no cloud path in the default configuration |
| Index survives a receipt deletion | Retention violation | Rebuild-only index, no incremental appends; deleting the structure directory removes both |
| Search endpoint exposed to the LAN | Unauthenticated disclosure | Loopback-only GUI, no host port for the worker; the route is off unless the operator enables it |
| Query text used as a prompt or jumped into logs | Leak of what the operator searched | Query is not logged and not persisted; only counts and timings may be recorded |
| Index used as a covert second copy of the archive | Silent duplication | Manifest hash and receipt date are the only identity; the index stores extracted text, so it must be deleted together with the structure |
| Whole-archive crawl from one query | Bulk exfiltration | Per-structure scope, hard `limit`, positive-score threshold, no wildcard query |
| Stale index hides a deleted receipt | Wrong search result | Rebuild on demand; the receipt must still exist in the archive for its chunk to be listed |

Residual risks accepted for the engine, and what closes them later:

1. **The index is not encrypted.** It must sit on a volume the operator protects; encryption at
   rest needs a key source that the vault decision has not fixed yet.
2. **No audit table for search queries.** The GUI needs a surface first; adding audit rows is
   the next step when the backend route exists.
3. **Extraction is best effort.** A PDF whose streams are not literal or zlib cannot be indexed,
   and the engine reports it as skipped instead of guessing.

## Implementation (engine)

`worker/src/alloggiati_worker/vector_index.py`, dependency free, disabled by default because
nothing calls it until the operator wires an exposure:

- `pdf_text` reads literal strings plus zlib streams and refuses anything that is not a PDF.
- `chunk_text` splits at ~700 characters without breaking words.
- `embed` is a signed 512-bucket hashed bag of words, unit length; `cosine` ranks chunks. It is
  lexical, not semantic, and the ticket must not present it as an embedding model.
- `build_index` rebuilds from verified manifests only and writes
  `<VECTOR_ROOT>/<structure>/index-v1.json` atomically.
- `search` rejects an empty or oversized query and an out-of-range limit, and returns
  `receipt_date`, `sha256`, `chunk`, `score` and the matched text.

Tests: `worker/tests/test_vector_index.py`, five cases covering extraction, chunking, embedding
stability, index build with unverified skip, input validation and index isolation. All pass.

Real archive check inside the worker image, read-only mount of `data/archive`: 596 chunks
indexed from the two archived receipts, nothing skipped, and the query `ricevuta` returned both
receipt dates.

## Still required before the feature is usable

1. A backend route gated by an env flag and a per-structure opt-in column, default off.
2. Encryption at rest for `VECTOR_ROOT`, decided with the vault work.
3. Search audit rows and a GUI surface that shows the next allowed retry, not secrets.
4. Deletion and retention hooks that remove the index with the structure.
