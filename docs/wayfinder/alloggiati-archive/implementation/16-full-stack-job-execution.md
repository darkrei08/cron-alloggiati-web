# 16 - Execute one receipt job end to end from the GUI

Type: task
Status: planned
Blocked by: an explicit backend/worker dispatch decision, component images, and an
authorized worker commit
Repositories: this repository (coordination and contract), `cron-alloggiati-web-backend`,
`cron-alloggiati-web-worker`, `cron-alloggiati-web-frontend`, `cron-alloggiati-web-infra`

## Current state

Receipt retrieval works only through the worker test; nothing connects the GUI to it.

- `backend/app/Jobs/ProcessReceiptJob.php`: `handle()` is empty and no component calls
  the worker, so a GUI job never produces an archive artifact.
- `infra/compose.yaml`: `backend`, `worker` and `cli` run `alpine` sleep placeholders and
  `frontend` serves an Nginx placeholder page; no component ships a Dockerfile.
- `infra/components.lock`: `worker` is now pinned at `471914f`; ticket 15 is published,
  but the runtime still has no real worker-facing service.
- Ticket 15 GUI evidence used a contract-shaped stub API, not a live backend and worker.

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

- Ticket 15 is committed at worker `471914f`, so the pin is available; the remaining
  blockers are the missing runtime images and the backend/worker dispatch implementation.
- The backend has no installed Laravel dependencies here, so `ProcessReceiptJob` cannot
  be executed or tested in this workspace.
- No component repository contains a Dockerfile yet.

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
