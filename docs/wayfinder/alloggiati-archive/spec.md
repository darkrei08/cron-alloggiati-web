# Alloggiati Archive MVP Specification

Status: implementation contract v1

## Goal

Build a local-first open-source application for authorized operators who need to retrieve and preserve Alloggiati Web receipt PDFs. The MVP runs through Docker Compose and provides a local GUI, CLI, worker and scheduler. It must not promise retrieval outside the official portal window.

## Product boundary

- One local user can manage multiple structure profiles.
- Each structure profile can contain the official apartment IDs available to that account.
- Credentials and archive data are isolated per structure.
- No cloud multi-user account, hosted dashboard or native installer is in the MVP.
- The official Alloggiati Web Web Service is the primary download path.
- BrowserOS Neo is an optional operator-assisted test/support adapter, never a core runtime dependency.
- No authentication bypass, CAPTCHA bypass, rate-limit bypass or historical endpoint bypass is allowed.

## Verified portal contract

The official manuals reviewed from the portal document:

- username/password plus one requested position from a device-code sheet of 16 groups of 4 digits;
- temporary WSKEY token generation through `GenerateToken`;
- token validation through `Authentication_Test`;
- receipt download through `Ricevuta` for the last 30 days excluding the current day;
- reference tables through `Tabella`, including apartment lists for enabled apartment-management accounts;
- PDF receipts signed with a Police QR control code;
- receipt rows only for dates with actual transmissions.

The application must enforce the 30-day boundary before calling the service. Retrieval through 2020 is not a supported or promised behavior.

## Repository topology

The current repository is the master documentation/control repository. Runtime modules are separate repositories under the local workspace and each references a pinned revision of `master/contracts/`:

- `backend`: Laravel/PHP API, PostgreSQL schema, profile/job/audit APIs and local session boundary;
- `worker`: Python service/CLI worker for WSKEY/SOAP retrieval, PDF archival, hashing, retries and backup;
- `frontend`: Vue/TypeScript local GUI consuming the backend contract;
- `cli`: Python/Typer operator CLI consuming the backend contract;
- `infra`: Docker Compose, health checks, mounted volumes and local development scripts.

The master repository contains no runtime code. It owns the normative specification, OpenAPI/job schemas, synthetic SOAP fixtures, security decisions and integration matrix. Each module has its own `dev` branch and release version. A module may not silently change a shared contract: contract changes land in the master first, then consumers update their pinned revision.

## Selected module stack

- Backend: Laravel 12, PHP 8.4, PostgreSQL and Redis.
- Worker: Python 3.13, `httpx`/SOAP client, PostgreSQL client and Redis client.
- Frontend: Vue 3, TypeScript and Vite.
- CLI: Python 3.13 and Typer.
- Infra: Docker Compose; native installers and Flatpak remain out of scope for the MVP.

The stacks are separate, but the service contract is shared and versioned in the master repository.

## Contract and security baseline

- OpenAPI 3.1 with JSON Schema 2020-12 is the normative broad API contract.
- Interaction fixtures and consumer/provider contract tests complement the static schema; neither side may silently widen the contract.
- SOAP XML parsing must reject DTDs, entities and external references. The worker must not enable huge-tree parser bypasses or log raw SOAP bodies.
- All portal requests use TLS verification, bounded connect/read timeouts, response-size limits and safe error mapping.
- Backend duplicate dispatch and execution overlap are separate concerns: use unique-job semantics for the former and explicit lock middleware for the latter.

## Runtime

Docker Compose contains:

- local GUI web application;
- CLI entrypoint;
- worker/job engine;
- PostgreSQL as the only durable metadata, job and audit store;
- Redis for local sessions and realtime events;
- mounted archive and encrypted-backup directories.

The selected stack must expose the same GUI, CLI and worker contracts without adding a second application core. Ticket 06 resolved the repository topology and module stacks; ticket 07 now publishes the machine-readable contract before runtime implementation.

## Archive contract

The canonical archive is filesystem-based:

```text
archive/<structure-id>/<year>/<month>/<receipt-key>.pdf
archive/<structure-id>/<year>/<month>/<receipt-key>.manifest.json
archive/<structure-id>/<year>/<month>/<receipt-key>.sha256
```

The manifest must include at least:

- structure profile identifier;
- receipt date;
- protocol number when available;
- schedine count when available;
- source operation and source URL template without session secrets;
- download timestamp;
- byte length;
- SHA-256;
- verification status;
- application version.

PostgreSQL stores the searchable index, profile metadata, job state, audit events and integrity results. ZIP files are reconstructed exports and never the canonical source.

No guest names, documents, cookies, tokens or passwords may enter logs, manifests, screenshots or the repository.

## Jobs and scheduling

The GUI and CLI invoke one shared job engine. The scheduler can be configured from the GUI and executed by the local worker. A job:

- enumerates allowed dates only inside the 30-day window;
- uses a structure-scoped idempotency key based on structure, receipt date, protocol and/or content hash;
- skips an already verified artifact;
- records `pending`, `running`, `succeeded`, `skipped` or `permanent_failure` state;
- retries transient failures with bounded backoff;
- prevents duplicate dispatch and concurrent execution as separate controls;
- exposes permanent failures and resumes from the last unfinished item;
- never sends or modifies guest records.

PostgreSQL remains authoritative for job state and audit. Redis is limited to session/realtime concerns and must not be the only copy of job state or hold long-lived secrets.

## Secrets

- Store username, password and WSKEY in the OS keychain where available.
- Provide a passphrase-encrypted vault fallback for Docker/headless environments.
- Request matrix positions interactively during login and discard them after use.
- Never persist raw matrix values by default.
- Never print secrets or session state.

## Retention and backup

- Minimum retention is five years with configurable extension.
- No automatic deletion before the retention boundary.
- Manual deletion requires explicit confirmation and an audit event.
- Backup mirrors PDFs and manifests to a mounted encrypted directory and includes a PostgreSQL dump.
- Backup verification checks hashes and reports the last valid backup.

## Optional vector search

Vector search is disabled by default and opt-in per structure. It may index complete receipt PDFs and official manuals, but only with:

- separate encryption and access control;
- retention synchronized with the source archive;
- audit events and an explicit threat model;
- no token, cookie or password content;
- a clear operator-facing warning that the vector index duplicates sensitive receipt data.

Vector search is never required for receipt download or legal preservation.

## License and repository hygiene

- Application code: AGPLv3.
- Dependency licenses and notices: inventoried before release.
- Brand, logos, official portal content, receipts and guest data: not licensed as project source and never committed.
- Test fixtures must be synthetic or officially published documentation examples with secrets removed.

## Acceptance gates

Before a ticket is READY:

1. focused tests pass;
2. `git diff --check` passes;
3. no secret or receipt data is present in the diff, logs or fixtures;
4. the worker can resume an interrupted job without duplicate canonical artifacts;
5. the official 30-day boundary is tested;
6. GUI and CLI exercise the same job engine;
7. Docker Compose config and health checks pass;
8. OpenAPI/JSON Schema and synthetic SOAP fixtures validate;
9. BrowserOS evidence, when used, is redacted and stays outside the repository.

## Out of scope

Native installers, Flatpak, hosted cloud, multi-user authentication, provider-native cloud uploads, recovery of receipts older than the official window, guest-data semantic search by default, and automated sending of lodging records.
