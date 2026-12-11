# Ticket 14 - Cross-platform acceptance report

Date: 2026-12-02

## Linux host: PASS

Host: Linux, Docker Engine `26.1.5+dfsg1`, Docker Compose `2.26.1-4`.

Commands run from `cron-alloggiati-web-infra`:

```sh
./scripts/validate-compose.sh
./scripts/smoke.sh
docker compose -f compose.yaml --env-file <temporary-env> up -d --wait
docker compose -f compose.yaml --env-file <temporary-env> ps
docker compose -f compose.yaml --env-file <temporary-env> down --remove-orphans
```

Evidence (all commands exited with code `0`):

- Compose configuration is valid.
- Smoke checks pass with all six services present, health gates and explicit archive/encrypted-backup mounts.
- The actual temporary stack reached healthy PostgreSQL, Redis and frontend states; backend, worker and CLI placeholders started.
- PostgreSQL and Redis showed container ports only, with no host publication. Frontend was bound to `127.0.0.1:5173`.
- Cleanup completed; no `alloggiati-archive-*` containers remained.

The stack used temporary directories for PostgreSQL, Redis, archive and encrypted-backup data. No real receipts or credentials were used.

## Linux distribution shell matrix: PASS

The two repository scripts were parsed in read-only containers using the exact pinned image tags below. This verifies POSIX shell syntax on each family; the host run above verifies actual Docker Compose behavior.

| Family | Image | Result | Evidence |
|---|---|---|---|
| Alpine/musl | `alpine:3.20` | PASS | `sh -n scripts/validate-compose.sh; sh -n scripts/smoke.sh` |
| Debian | `debian:13` | PASS | same commands |
| Fedora/RHEL family | `fedora:41` | PASS | same commands |
| Arch | `archlinux:latest` | PASS | same commands |
| openSUSE | `opensuse/tumbleweed:latest` | PASS | same commands |

Each row used `docker run --rm -v "$infra:/w:ro" -w /w <image> sh -ceu 'sh -n scripts/validate-compose.sh; sh -n scripts/smoke.sh'` and exited with code `0`. No containers were left behind.

## Unavailable platforms

- Windows Docker Desktop: NOT RUN. This host is Linux and has no Windows container engine.
- macOS Docker Desktop: NOT RUN. No macOS host or runner is available.
- Native Windows/macOS installers and Flatpak: NOT CLAIMED by the MVP; native packaging remains out of scope.

## Release limitations

- The Compose stack is a wiring scaffold because the backend, worker and CLI repositories do not yet ship Dockerfiles/runtime images; their services are explicit placeholders. Nginx serves a frontend placeholder page.
- Full Laravel/PostgreSQL application integration and live portal retrieval remain unverified.
- Optional vector search ticket 13 is disabled and was not required for this acceptance.
