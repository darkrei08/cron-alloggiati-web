# 16 - Execute one receipt job end to end from the GUI

Type: task
Status: in progress
Blocked by: a runnable Laravel backend/frontend runtime and GUI integration verification
Repositories: this repository (coordination and contract), `cron-alloggiati-web-backend`,
`cron-alloggiati-web-worker`, `cron-alloggiati-web-frontend`, `cron-alloggiati-web-infra`

## Current state

The first dispatch slice is now implemented, but the GUI still does not have a runnable
backend/frontend runtime.

- `contracts/schemas/worker-dispatch-request.schema.json` and
  `worker-dispatch-response.schema.json` define the internal JSON boundary.
- `backend/app/Jobs/ProcessReceiptJob.php` sends one validated job to the worker and
  records safe job/archive metadata; portal access remains worker-only.
- `worker/src/alloggiati_worker/service.py` exposes authenticated `/health` and
  `/internal/v1/receipt-jobs`, with per-structure locking and mounted-vault credentials.
- `infra/compose.yaml` builds and health-checks the worker, mounts the vault read-only and
  pins backend `39df4e7`, worker `d3f05e1` and infra `a51d8da`.
- The backend service and frontend are still scaffold placeholders, so GUI evidence remains
  contract-stub evidence rather than a real backend/worker run.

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

- The dispatch contract is published at master `2b40f34`; backend `39df4e7`, worker
  `d3f05e1` and infra `a51d8da` consume the compatible shape.
- The backend has no installed Laravel dependencies or runnable application entrypoint in
  this workspace, so the queue job is syntax/contract-tested but not executed end to end.
- The frontend and backend images remain placeholders; GUI-to-worker success and archive
  search through the real API are not verified.

## Current verification

- PASS `python3 contracts/validate.py` and JSON validation for both dispatch schemas.
- PASS worker `pytest -q`: 39 passed; `compileall` passed.
- PASS backend `php -l app/Jobs/ProcessReceiptJob.php` and `php tests/ContractTest.php`.
- PASS worker Docker build with `.env.portal.test` and `.live-archive` excluded by `.dockerignore`.
- PASS `docker compose up -d --build`, worker health response, and `docker compose down`;
  this proves the worker Compose slice only, not the GUI flow.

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
