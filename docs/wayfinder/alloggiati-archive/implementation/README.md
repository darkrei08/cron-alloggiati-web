# Implementation ticket graph

The current repository is the master documentation/control repository. Runtime modules are separate repositories and consume pinned revisions of `master/contracts/`.

## Planned order

1. `06-repository-topology-and-stacks.md` - resolved six-repository architecture
2. `07-master-contracts.md` - READY: OpenAPI 3.1, JSON Schemas and synthetic fixtures are implemented and validated in the master repo
3. `08-backend-api.md` - implement Laravel API, PostgreSQL schema, profiles, job state and audit
4. `09-worker-portal-archive.md` - implement Python worker, official SOAP adapter, vault, archive and backup
5. `10-frontend-gui.md` - implement Vue local GUI against the pinned backend contract
6. `11-cli.md` - implement Typer CLI against the pinned backend contract
7. `12-infra-compose.md` - compose the separate repositories for local operation
8. `13-vector-search.md` - optional isolated vector indexing, disabled by default
9. `14-cross-platform-acceptance.md` - validate Docker Compose and entrypoints across claimed platforms
10. `15-live-receipt-download.md` - align the worker with the published service operations and verify one live receipt download
11. `16-full-stack-job-execution.md` - connect GUI, backend, worker and real component images for one end-to-end job
12. `17-ios-receipt-refresh-cooldown.md` - research and specify automatic retry pacing from the iOS evidence

## Dependency graph

- `07` depends on `06`.
- `08` and `09` depend on `07` and are READY in separate repositories against master commit `6d492d6`; their handoffs record checks and runtime limits.
- `10` and `11` depend on `07` and the backend API contract; both are READY at frontend `fbca469` and CLI `6c33c66` against backend commit `bcde95e`.
- `12` depends on ready tickets `08`, `09`, `10` and `11` and is READY at infra commit `20e6c32`.
- `13` depends on `09` and explicit threat-model approval.
- `14` depends on `12` and all enabled modules; it is READY with the report in `14-cross-platform-report.md`. Ticket `13` remains optional and disabled.
- `15` depends on `09`; the worker corrections are published at `471914f`, and the opt-in live run waits for operator credentials in the git-ignored `worker/.env.portal.test`.
- `16` depends on `08`, `09`, `10` and `12`; it is planned because no component ships an image and the backend job handler is still empty.
- `17` is a research ticket based on public documentation and operator-provided iOS evidence; it can be resolved independently of live credentials.

One ticket owns one repository and one bounded responsibility. Contract and security improvements are recorded in [implementation-improvements.md](../research/implementation-improvements.md). No ticket may add cloud hosting, historical bypasses or guest-data logging.
