# 13 - Add optional isolated vector indexing

Type: task
Status: reopened (threat model recorded, engine implemented, route shipped behind a default-off flag)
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
2. **Search queries are not recorded, only counted.** The audit holds result count, duration
   and time; the query text stays unlogged by design, so an investigation cannot reconstruct
   what was searched.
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

## Exposure (backend `GET /api/v1/search`)

- `VECTOR_SEARCH_ENABLED` gates the route; unset or `false` answers `404 search_disabled`.
- `structure_profiles.vector_search_enabled` gates one structure; a non opted-in structure
  answers `403 search_disabled`, so the flag alone never exposes anything.
- `vector_search_audits` records structure, result count, duration and time, and a check
  constraint caps the count. No query text, no document content.
- The backend forwards to the worker's `/internal/v1/search` with the shared token; an index
  that was never built answers `404 index_unavailable`.
- `VECTOR_ROOT` is a separate bind mount (`data/vectors`), never inside the canonical archive.
- Deployment maps `VECTOR_PATH` to `/var/lib/alloggiati/vectors` (`VECTOR_ROOT` inside the worker). `VECTOR_PATH` must point to an encrypted volume; the application does not configure or verify host encryption. The vector root and per-structure directories are mode `0700`; index files are mode `0600`.

Verified live on the Compose stack: flag off `404`, flag on with no opt-in `403`, opted in
`200` with ranked chunks in 0.29 s, missing query `422`, unknown structure `404`, absent index
`404 index_unavailable`, and one audit row per successful search. The opt-in and the flag were
returned to their defaults afterwards.

## GUI surface (frontend `5e7ad7d`)

A fourth panel, "Content search", sends the trimmed query to the route and renders date, score,
match excerpt and a truncated hash. A disabled feature is a notice, not an error: `search_disabled`
reads "Content search is not enabled for this structure", `index_unavailable` reads "The content
index for this structure has not been built yet", and only a transport failure uses the error
state with a retry.

Verified on the Compose stack: the served bundle carries the panel, both notices and the route
path; with the flag on and the structure opted in the same origin answered `200` with two hits;
after restoring the defaults the same request answered `404 search_disabled` and the opt-in
returned to false.

## Decision still required: encryption at rest for `VECTOR_ROOT`

The current operator instruction is to retain the index and protect its filesystem permissions,
without changing the host's encryption configuration. Restrictive permissions do not encrypt
the file; `VECTOR_PATH` must be on an encrypted volume before real receipt text is retained.

Three options, cheapest first. The choice is the operator's because it changes the deployment.

1. **Encrypted host volume (recommended).** Keep the index plaintext and require `data/vectors`
   to live on a LUKS-encrypted filesystem, documented in the onboarding guide. Cost: none in
   code, one paragraph in the docs and a check that the path is not on the root filesystem.
2. **Harness-level encryption.** Encrypt the JSON payload with a key from the vault before
   writing, decrypt on read. Cost: key handling in the worker, a rotation path, and the search
   path now needs the vault unlocked, so a missed unlock turns search into an error.
3. **Drop the index.** Serve content search only through a rebuild per query. Cost: seconds per
   search on a large archive, and the threat model stops needing its first two controls.

The engine stays as it is until that decision lands; the flag defaults to false, so nothing is
exposed in the meantime.

## Still required before the feature is complete

1. The encryption decision above.
2. Deletion and retention hooks that remove the index with the structure.
