# 12 - Compose the separate repositories

Type: task
Status: in_progress
Blocked by: 08, 09, 10, 11 ready at bcde95e, 94f1d9e, fbca469 and 6c33c66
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
