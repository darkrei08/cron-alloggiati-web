# 12 - Compose the separate repositories

Type: task
Status: ready
Blocked by: none; 08, 09, 10, 11 ready at bcde95e, 94f1d9e, fbca469 and 6c33c66
Repository: cron-alloggiati-web-infra

## Scope

Create a separate infrastructure repository that pins backend, worker, frontend and CLI revisions. Provide Docker Compose, health checks, mounted archive/backup paths, non-secret environment examples, local development scripts and cleanup-safe test commands. Compose must expose no secret-bearing ports by default and must make the archive/backup mounts explicit.

## Acceptance

- clean checkout can start the full local stack with documented commands;
- PostgreSQL and Redis health checks gate dependent services;
- persistent data is stored only in explicit mounted directories;
- service versions are pinned and reproducible;
- no credentials or real receipt files are in the repository;
- Compose config validation and smoke tests pass;
- service health checks fail closed when PostgreSQL or Redis is unavailable;
- no default port exposes PostgreSQL, Redis, vault material or mounted archive files publicly.

## Handoff

- Repository: `cron-alloggiati-web-infra`.
- Branch and commit: `dev`, `20e6c32` (`feat: add local compose runtime scaffold`).
- Remote: pushed to `origin/dev`; no PR opened.
- Component pins: contracts `6d492d6`, backend `bcde95e`, worker `94f1d9e`, frontend `fbca469`, CLI `6c33c66`.
- Checks: PASS `./scripts/validate-compose.sh`; PASS `./scripts/smoke.sh`; PASS `git diff --check`.
- Runtime scope: Compose is a local wiring scaffold. Backend, worker and CLI use explicit placeholders because their repositories do not yet ship Dockerfiles/images; Nginx serves a frontend placeholder page.
- Safety: PostgreSQL and Redis have no host ports; GUI binds to `127.0.0.1`; archive and encrypted-backup mounts are explicit; no live data used.
- Next action: pin infra commit `20e6c32` in the master superproject, then run cross-platform acceptance against the documented commands.
