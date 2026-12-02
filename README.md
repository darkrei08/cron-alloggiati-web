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

## Documentation

- [MVP specification](docs/wayfinder/alloggiati-archive/spec.md)
- [implementation ticket graph](docs/wayfinder/alloggiati-archive/implementation/README.md)
- [research and evidence](docs/wayfinder/alloggiati-archive/research/)
- [shared contracts](contracts/README.md)

## License

Application source is intended for AGPLv3 distribution. Portal content, receipts, credentials and guest data are not project source and must never be committed.
