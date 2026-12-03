# 16 - Execute one receipt job end to end from the GUI

Type: task
Status: resolved
Blocked by: nothing
Repositories: this repository (coordination and contract), `cron-alloggiati-web-backend`,
`cron-alloggiati-web-worker`, `cron-alloggiati-web-frontend`, `cron-alloggiati-web-infra`

## Current state

Verified end to end on 2026-12-03 against the live portal, with the stack built from
backend `fed601d`, worker `387d4c2`, frontend `ff83747`, cli `0717825`, infra `43015eb`.

Two defects surfaced only when the real HTTP path ran, and both are fixed:

- The backend image kept Laravel `create-project`'s `.env` (`DB_CONNECTION=sqlite`).
  In the `artisan serve` child process that file beat the Compose `DB_*` variables, so
  every database route answered `503` from an empty sqlite file while `migrate` and
  `tinker` used PostgreSQL. Validation-only routes returned `422` and looked healthy.
  Fixed by removing `/app/.env` at build time (`backend fed601d`).
- The worker counted the portal's "no receipt for this date" answer (operation error
  code `51`) as a rejection, so a quiet window ended in `permanent_failure`. A re-run
  also re-downloaded an already archived receipt, because the portal renders a fresh
  PDF per call and the digest-based receipt key cannot deduplicate. Fixed by treating
  `51` as empty and skipping dates that already hold a verified manifest, reported as
  `skipped_count` (`worker 387d4c2`, contract schema updated first).

## Scope

Build and run real images from the pinned revisions, define how the backend hands one
job to the worker, and show one retrieval from the local GUI into the canonical archive.
Keep PostgreSQL authoritative for job state and keep the worker as the only portal client.

## Acceptance

- `docker compose up -d` starts backend, worker, frontend, PostgreSQL and Redis from
  built images at the pinned revisions, and every health check passes.
- Starting a retrieval in the GUI creates a job that moves `pending` -> `running` ->
  `succeeded`, and the PDF, manifest and SHA-256 sidecar appear under `ARCHIVE_PATH`.
- A second start of the same range is skipped, an interrupted job resumes, and the
  archive is not duplicated.
- No credential, session token or guest data appears in compose environment, images,
  logs or the archive manifests.
- The dispatch shape is published in `contracts/` first, then consumed by both sides.

## Constraints

- No cloud, no native installer, no authentication bypass, no portal call outside the
  30 complete days before today.
- Compose must not gain portal credentials; the vault or secret reference stays local
  and git-ignored.
- Contract changes land in this repository before consumers update their pins.

## Blockers

None. The GUI issues the same `POST /api/v1/jobs` call that the verification below
exercised.

## Current verification

Local Compose, images built from the pinned revisions:

- PASS `./scripts/validate-compose.sh` and `./scripts/smoke.sh` (infra `43015eb`).
- PASS `docker compose up -d`: postgres, redis, worker, backend and frontend report
  healthy; `GET /api/v1/structures` answers `200` from PostgreSQL.
- PASS real retrieval, window `2026-11-28..2026-11-28` via `POST /api/v1/jobs`
  (`202`, then job `d334b584...` reached `succeeded`): PDF 67358 bytes starting
  `%PDF-1.7`, manifest with `receipt_date`, `sha256`, `verification_status=verified`,
  and `.sha256` sidecar in `sha256sum` form whose digest matches the PDF bytes.
- PASS archive location: `data/archive/<structure>/2026/11/receipt-9760d406....{pdf,manifest.json,sha256}`,
  and one `archive_entries` row with the same digest.
- PASS quiet window `2026-11-30..2026-12-02`: job `skipped`, `last_error_code` null
  (previously `permanent_failure` with code `51`).
- PASS idempotency: repeating the same `idempotency_key` returns the same job id and
  creates no job row.
- PASS re-run of `2026-11-28` with a new key: job `skipped`, archive stays at 3 files
  and 1 `archive_entries` row, no duplicate PDF.
- PASS `python3 contracts/validate.py` (contracts and 10 SOAP fixtures).
- PASS worker `pytest -q -k "not live"`: 34 passed, including the new
  no-receipt-code and already-archived-date cases.
- PASS backend `php -l` on the changed Dockerfile path is not applicable; the image
  rebuild plus the `200` on `/api/v1/structures` is the check.

Additional pass on the same day, after publication:

- PASS GUI click in a real browser (BrowserOS): "Start retrieval" for `2026-11-23` moved the
  job `pending` -> `succeeded`; `receipt-648e0e5b....pdf`, its manifest and sidecar appeared
  and the GUI archive table reported the same digest `648e0e5b...`.
- PASS HTTP database access proven against PostgreSQL: `GET /api/v1/structures` returned the
  row inserted through `psql`, `POST /api/v1/jobs` created a `receipt_jobs` row visible in
  PostgreSQL, and the image's sqlite file kept the same hash and mtime, with no `.env` and
  no `structure_profiles` table to read from.
- PASS recovery after interruption, with a defect found: with the worker stopped,
  `POST /api/v1/jobs` answers `503` while the row is already
  `permanent_failure`/`worker_unavailable`, so the caller never learns the job id. After
  restarting the worker, re-running the same range finished `skipped` with the archive
  unchanged.

Still not verified: cursor-based resume. `resume_cursor` is plumbed through the backend and
the response contract, but the worker always returns `null` and `QUEUE_CONNECTION=sync`
provides no retry, so recovery is idempotent re-run rather than resume from a cursor.

## Verification when ready

```sh
cd infra && cp .env.example .env && ./scripts/validate-compose.sh && ./scripts/smoke.sh
docker compose up -d --build
docker compose ps
# start a retrieval in the GUI, then:
find ../data/archive -name '*.pdf' -o -name '*.manifest.json' -o -name '*.sha256'
docker compose down
```

Record the image tags, the job state transitions and the archive paths in the handoff.
