# 16a - Receipt flow and Compose stack remediation plan

Type: task
Status: resolved
Blocked by: nothing
Repositories: this repository (coordination and contract), `cron-alloggiati-web-backend`,
`cron-alloggiati-web-worker`, `cron-alloggiati-web-infra`, `cron-alloggiati-web-frontend`,
`cron-alloggiati-web-cli`

## Audit of the starting state (2026-12-03)

Every component sits on `dev` with a clean or fully committed working tree; no branch was
checked out on `main`.

| Repository | HEAD | vs `origin/dev` | Local commits not published |
| --- | --- | --- | --- |
| superproject | `68b69c2` | 1 ahead | `68b69c2` |
| backend | `fed601d` | 1 ahead | `fed601d` |
| worker | `387d4c2` | 1 ahead | `387d4c2` |
| infra | `43015eb` | 1 ahead | `43015eb` |
| frontend | `ff83747` | in sync | none, but not recorded by the superproject |
| cli | `0717825` | in sync | none, but not recorded by the superproject |

## Corrections already present (reuse as-is, do not rewrite)

1. `backend fed601d` - the runtime image no longer ships Laravel `create-project`'s `.env`.
   That file pinned `DB_CONNECTION=sqlite` and won over the Compose `DB_*` variables inside
   the `artisan serve` child process, so database routes answered `503` from an empty sqlite
   file while `migrate` and `tinker` used PostgreSQL.
2. `worker 387d4c2` - portal operation error code `51` is an empty day, not a rejection, and
   a date that already holds a verified manifest is skipped instead of re-downloaded (the
   portal renders a fresh PDF per call, so the digest key cannot deduplicate).
3. `infra 43015eb` - Compose pins the two fixed revisions.
4. superproject `68b69c2` - `skipped_count` added to the published dispatch response schema
   and ticket 16 rewritten with the live evidence.

## Residual defects

1. **Interrupted-job resume is not implemented.** `resume_cursor` is plumbed through the
   backend model, controller and worker response, but the worker always returns `null`, and
   `QUEUE_CONNECTION=sync` means a failed dispatch is not retried by a queue worker. Ticket
   16 acceptance asked for resume; what exists is recovery by idempotent re-run.
2. **Superproject gitlinks are stale.** `frontend ff83747` and `cli 0717825` are published in
   their own repositories but the superproject still records older revisions, so a fresh
   `git submodule update` would not reproduce the tested runtime.
3. **No queue worker in Compose.** With `sync`, one slow portal retrieval blocks the whole
   HTTP request and a retry policy cannot apply.

## Verifications missing before this pass

1. No browser GUI click had ever been exercised; only the API call behind it.
2. No proof that an HTTP database route read PostgreSQL rather than the sqlite file.
3. No interruption/recovery reproduction.

## Steps of this pass

1. Re-run each existing fix's own test: contracts validator, worker `pytest -k "not live"`,
   infra `validate-compose.sh` and `smoke.sh`, backend image rebuild.
2. Bring the stack up from the pinned images and prove an HTTP route reads and writes
   PostgreSQL, comparing against the sqlite file's inode/mtime/hash so it stays untouched.
3. Drive a real browser click on the GUI and record the job state transition.
4. Reproduce an interruption: dispatch with the worker stopped, restart it, and re-run the
   same range. Record what recovers (idempotent re-run) and what does not (cursor resume).
5. Publish component commits first, then the superproject, then open `dev` -> `main`.
6. Record evidence here and in the ticket map; leave ticket 13 blocked.

## Results (2026-12-03)

Every step above ran on the Linux host against the live portal, with the stack built from
backend `fed601d`, worker `387d4c2`, frontend `ff83747`, cli `0717825`, infra `4dc1683`.

| Check | Command | Result |
| --- | --- | --- |
| Contracts | `python3 contracts/validate.py` | PASS, contracts + 10 SOAP fixtures |
| Worker tests | `pytest -q tests/ -k "not live"` | PASS 34 |
| Compose config and smoke | `infra/scripts/validate-compose.sh`, `smoke.sh` | PASS both |
| Stack | `docker compose up -d` | PASS, backend/frontend/worker/postgres/redis healthy |
| HTTP read from PostgreSQL | `GET /api/v1/structures` | `200`, returns the structure inserted through `psql` |
| HTTP write to PostgreSQL | `POST /api/v1/jobs` (`202`) then `psql` | `receipt_jobs` row present in PostgreSQL |
| sqlite untouched | `sha256sum` and `ls -l --full-time` on `/app/database/database.sqlite` | identical hash and mtime; `/app/.env` absent; the sqlite schema has no `structure_profiles` table |
| GUI click | BrowserOS on the frontend, "Start retrieval" `2026-11-23` | job `pending` -> `succeeded`; `receipt-648e0e5b....pdf` + manifest + sidecar; the GUI archive table shows the same digest |
| Recovery after interruption | worker stopped, dispatch (job kept in `permanent_failure`/`worker_unavailable`), worker restarted, same range re-run | `skipped`; archive stayed at 6 files and 2 `archive_entries` rows |

Corrections made in this pass: `infra 4dc1683` aligns `components.lock` with the tested
revisions, and the superproject commit `c462b46` records the published `cli`, `frontend` and
`infra` revisions so a fresh submodule update reproduces the stack.

Post-publication follow-up: the image still carried the scaffold `database/database.sqlite`
file, so a missing `DB_*` variable would have written there instead of failing. `backend
d432114` removes it (image rebuilt, `SQLITE_ABSENT` and `ENV_ABSENT` inside the container,
`migrate` reports nothing to run, `GET /api/v1/structures` still returns the PostgreSQL row),
`infra 9633975` pins it, and the backend can now only reach the Compose PostgreSQL settings.

### Residual defects, recorded rather than fixed

All three were closed in the second pass below; this table keeps the original audit.
1. Cursor resume does not exist: the worker always returns `resume_cursor: null` and
   `QUEUE_CONNECTION=sync` provides no retry, so recovery is idempotent re-run only.
2. When the worker is down, `POST /api/v1/jobs` answers `503` while the job row is already
   `permanent_failure`/`worker_unavailable`; the operator never receives the job id.
3. Compose has no queue worker service, so one retrieval blocks the HTTP request.

### Not executed

- Windows and macOS runtime; the cross-platform matrix remains Linux only.
- The browser reached the GUI through a temporary extra host port mapping used for the test
  and removed afterwards; the compose file still publishes the GUI on loopback only.


### Residual defects closed in a second pass (2026-12-03)

Published as backend `ea88c11`, worker `6b993c4`, frontend `d96ed01`, infra `9c3c723`.

1. **Cursor resume exists now.** The dispatch request accepts an optional `resume_cursor`
   (published in `contracts/schemas/worker-dispatch-request.schema.json`), the backend sends
   the stored value on every retry, and the worker starts after it and returns the newest
   date it processed. Verified live against the portal: a request with `resume_cursor`
   `2026-11-27` for `2026-11-27..2026-11-29` skipped `2026-11-28`, counted `2026-11-29` as
   empty, and answered `resume_cursor: 2026-11-29`; worker tests cover the parser bounds, the
   resume start and the cursor direction.
2. **The caller keeps the job id when dispatch fails.** `POST /api/v1/jobs` now returns the
   persisted job instead of `503`. Verified with `QUEUE_CONNECTION=sync` and the worker
   stopped: `202` with the job id, `state: permanent_failure`,
   `last_error_code: worker_unavailable`.
3. **Dispatch is asynchronous.** A `queue` service consumes the Laravel database queue
   (`php artisan queue:work database --tries=3 --backoff=30,120`), so the HTTP request no
   longer blocks on a portal retrieval and the retry policy applies. The database driver was
   chosen over Redis because the backend image ships neither `ext-redis` nor `predis`.
   Verified: `POST` answered `202` in 0.08 s, the job moved `pending` -> `running` ->
   `skipped`, the `jobs` table drained to zero rows, and `resume_cursor` was persisted.

A fourth defect surfaced while testing and is fixed: nginx cached the backend IP at startup,
so every backend re-creation left the GUI on `502` until the frontend restarted. The frontend
now resolves the backend per request through the Docker DNS (`resolver 127.0.0.11 valid=10s`);
after a forced backend re-creation the GUI answered `200` without touching the frontend.

Remaining, not fixed here: the OAuth-free portal test still uses one local vault file, and
`skipped_count`/`resume_cursor` have no GUI surface yet.

## Acceptance

- Every command above exits 0, or the failure is recorded as a defect rather than hidden.
- The HTTP database route returns rows that exist in PostgreSQL and not in sqlite.
- The GUI click produces a job that reaches a terminal state.
- `dev` is published for every component, the superproject pins the published revisions, and
  one pull request `dev` -> `main` is open without a merge.
