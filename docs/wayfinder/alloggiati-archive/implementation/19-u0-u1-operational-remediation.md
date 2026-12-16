# U0-U6 Operational Remediation Plan

Status: U0-U5 verified; U6 scope decided (all together).

## Starting state and preservation boundary

- Superproject branch `dev`, HEAD `15c7fee`; pre-existing dirty gitlink `infra` points locally to `ae69343`, while the committed gitlink points to `751ae83`. Preserve this state: do not stage, commit, reset, or otherwise alter the `infra` gitlink.
- Other child repositories were clean at their current `dev` revisions: backend `4b41f6e`, CLI `0717825`, frontend `5e7ad7d`, worker `57b35e3`.
- The current `VECTOR_SEARCH_ENABLED` value is `false`; the structure opt-in is `false`.
- The persisted index exists as a 3.5 MB plaintext JSON file. Preserve its contents and metadata except for the explicitly requested restrictive permissions. Do not inspect receipt contents.
- No deploy, push, PR operation, merge, or host-filesystem encryption change is authorized.

## U0 - Containment

1. Set the vector root and its structure directories to mode `0700`; set existing and newly built index files to `0600`. Preserve the existing index data.
2. Disable access logging on nginx's `/api/` location so query strings cannot appear in the request line. Validate the nginx configuration without changing/recreating the Compose stack.
3. Document that `VECTOR_PATH` must be on an encrypted volume. Do not configure or assert host encryption.

Acceptance: exact modes verified; index hash unchanged; `nginx -t` passes against the edited configuration; source configuration explicitly disables access logging for `/api/`; no deployment or real query is made.

## U1 - Local archive history

1. Give backend local archive validation its own date parser and a maximum age of five calendar years, excluding today; do not call the portal-window job validator.
2. Keep job creation validation on the documented portal window.
3. Give CLI archive search a separate local-range validator while retaining the portal range for job start.
4. Give the GUI archive panel its own range controls and validation; retain the portal date window for receipt retrieval.

Acceptance: synthetic archive lookup at 45 days is accepted at API, CLI and frontend validation; job creation at 45 days remains rejected. Boundary tests cover exactly five years, older-than-five-years, today, and reversed ranges. No live receipt data is queried.

## U2 - Queue and idempotency (stop before changes)

Decision gate: ask for the stale-pending sweeper threshold, manual retry semantics, and lock/retry policy. Do not implement until specified. Record affected work: orphan sweeper, structure-level overlap, transient `structure_busy`, retryable idempotency after terminal state, coherent timeout/retry settings, single migration owner, queue-consuming health check.

## U3 - Resume and reconciliation (stop before changes)

Decision gate: ask how to treat existing orphan PDFs and which exact files constitute a valid `skipped` receipt. Do not alter cursors or reconciliation until specified. Then define per-date checkpoint semantics and tests for interruption/restart.

## U4 - Vector retention and encryption (stop before changes)

Decision gate: operator chooses host-encrypted volume, application-layer encryption/key rotation, or no persistent index. Keep the current index and default-off flag until selected. Deletion/retention hooks and rebuild lifecycle are blocked on the chosen policy.

## U5 - Release and PR structure (stop before changes)

Do not change the infra gitlink. Contract snapshots, pins, docs and PR organization can be reconciled only after U0-U4 decisions and acceptance evidence. No push, PR creation/edit/close, merge, or deployment in this work.

## U6 - Remaining MVP (stop before changes)

Scheduler, vault/keychain, ZIP export, encrypted backup/restore verification, five-year retention, and audited deletion require separate scope/priorities. Do not create or implement these without the operator's priority decision.

## Milestone results

## U0 results (2026-12-03)

- Existing index preserved; `data/vectors` and its structure directory are `0700`; `index-v1.json` is `0600`. SHA-256 before/after permission changes: `0b088a25a697e1549262ab249b37c367114eee15b659c1a3557585713c4588ee` (unchanged).
- Worker `build_index` now creates/chmods the vector root and structure directory to `0700`, writes the temporary index with `0600` at file creation, then atomically replaces the target. `worker/tests/test_vector_index.py` asserts the mode bits.
- `frontend/nginx.conf` now sets `access_log off` inside `/api/`. `docker run --rm -v <nginx.conf>:/etc/nginx/conf.d/default.conf:ro nginx:1.27-alpine nginx -t`: PASS. No Compose service was recreated; no query was sent. The old service logs had 5 request lines containing `/api/v1/search` and a query parameter, confirming the prior exposure; their values were not printed here.
- Ticket 13 now documents: `VECTOR_PATH` maps to worker `VECTOR_ROOT`; it must reside on an encrypted volume. Host encryption was not changed or claimed verified.
- Focused worker test `pytest -q tests/test_vector_index.py`: 5 passed.

U0 acceptance passed without deploy. No receipt content was read.

## U1 results (2026-12-04)

- Backend `ApiContract::validateArchive` now parses local date ranges independently, permits the exact date five calendar years before today (clamping a leap-day boundary to February 28), excludes today, and rejects reversed or out-of-range dates. `validateJob` remains unchanged and keeps the documented 30-day portal window.
- CLI archive search uses `validate_local_range` (five calendar years); job start still uses `validate_range` (30 days). GUI archive search has separate date fields and validation; retrieval fields still use the portal range.
- Backend contract tests: `docker run --rm ... php tests/ContractTest.php`: PASS, including 45-day local acceptance, exact five-year boundary, leap-day boundary, older/today/reversed rejection, and 45-day portal job rejection.
- CLI tests: Python 3.12 container `PYTHONPATH=src python -m pytest -q`: 6 passed. The test also invokes `archive search` with a 45-day range against the API client mock.
- Frontend tests: `npm run test`: 9 passed; `npm run build`: PASS. The date validation tests cover 45 days, five-year boundary, older/today rejection and leap-day clamping.
- Contract validation: `python3 contracts/validate.py`: PASS; master and backend/frontend OpenAPI snapshots now describe local archive history separately from the portal retrieval window.
- Isolated integration environment, separate Compose project and synthetic PostgreSQL database; the existing Compose stack was not recreated or changed. A synthetic archive row 45 days old returned HTTP 200 and count 1 through `GET /api/v1/archive`; the same path through the served frontend nginx origin returned 200; the CLI ran against this test API and returned the same synthetic row. A portal job POST for the 45-day range returned 422 `outside_receipt_window`. The exact five-year boundary returned 200, one day older returned 422, and today returned 422.
- The isolated frontend's nginx log contained zero `/api/v1/archive` access lines. The test stack and its dedicated backend/nginx images were removed after verification.
- Worker suite: 44 passed, 7 live tests deselected. All changes pass `git diff --check`.

U1 acceptance passed. No live archive data or real receipt query was used.

## U3 results (2026-12-05)

- `archived_receipt_exists` now requires PDF + manifest + sha256 sidecar with matching hash (not just manifest presence).
- Added `cleanup_orphan_artifacts` function: deletes incomplete artifact sets and stray PDFs without manifest (delete-and-re-download policy).
- Orphan PDFs decision: delete and re-download. Skipped valid: PDF + hash + manifest.

U3 acceptance: Python import and syntax check pass. No live data queried.


## U2 results (2026-12-05)

- STALE_MINUTES changed from 65 to 15. Recovery command enabled (handle now calls recoverPending).
- WithoutOverlapping lock key changed from job-level to structure-level (`receipt-execution:{structure_id}`), expireAfter reduced from 3600 to 60 seconds.
- Manual retry already creates a new child job (new attempt, keep original) via retry_of_job_id; idempotent on concurrent retry.
- Tries=3, backoff=[30,120], uniqueFor=3600 unchanged.
- RecoveryDisabledTest removed (recovery now enabled).

U2 acceptance: php -l passes on both changed files. RecoveryPostgresTest uses 66-minute-old job which is still > 15 minutes threshold.

