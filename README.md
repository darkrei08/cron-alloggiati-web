# Alloggiati Archive

Local-first open-source software for authorized retrieval and preservation of Alloggiati Web receipt PDFs.

This repository is the documentation and integration superproject. It owns the product specification, versioned contracts, implementation tickets, security decisions and release composition. Runtime code lives in independent repositories checked out as submodules.

## Workspace

```text
cron-alloggiati-web/
├── docs/wayfinder/alloggiati-archive/  specification, research and tickets
├── contracts/                          API, job and fixture contracts
├── backend/                            Laravel API and metadata store
├── worker/                             Python portal/archive worker
├── frontend/                           Vue local GUI
├── cli/                                Python/Typer CLI
└── infra/                              Docker Compose and local orchestration
```

Clone the complete workspace after the repositories are published:

```sh
git clone --recurse-submodules https://github.com/darkrei08/cron-alloggiati-web.git
cd cron-alloggiati-web
git submodule update --init --recursive
```

The official portal's documented receipt window is 30 days excluding the current day. The product does not promise recovery of older receipts and does not bypass authentication, CAPTCHA, rate limits or portal controls. BrowserOS Neo is an optional operator-assisted validation adapter, not a runtime dependency.

## Architecture

![Alloggiati Archive workspace architecture: an operator uses the local GUI or the CLI, both call the Laravel backend API, the backend dispatches jobs to the Python archive worker which retrieves receipts from the official Alloggiati Web SOAP service and writes the canonical filesystem archive, PostgreSQL holds metadata, jobs and audit, Redis holds sessions and realtime events, and an encrypted backup mirrors the archive plus a PostgreSQL dump; every module pins the master contracts](docs/archify/cron-alloggiati-web.svg)

This master repository holds no runtime code: it owns the specification, the shared contracts and the tickets, while backend, worker, frontend, CLI and infra are submodules pinned per release. The runtime is a local Docker Compose stack bound to `127.0.0.1`, with PostgreSQL as the only durable metadata, job and audit store. SOAP retrieval is limited to the portal's 30-day window and never bypasses authentication, CAPTCHA or rate limits.

## Documentation

- [MVP specification](docs/wayfinder/alloggiati-archive/spec.md)
- [implementation ticket graph](docs/wayfinder/alloggiati-archive/implementation/README.md)
- [research and evidence](docs/wayfinder/alloggiati-archive/research/)
- [shared contracts](contracts/README.md)

## License

Application source is intended for AGPLv3 distribution. Portal content, receipts, credentials and guest data are not project source and must never be committed.
