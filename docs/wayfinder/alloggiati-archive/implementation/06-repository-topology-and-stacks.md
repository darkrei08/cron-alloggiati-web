# 06 - Resolve repository topology and module stacks

Type: decision
Status: resolved
Decision: confirmed by operator

## Decision

Use six separate repositories:

1. `cron-alloggiati-web` - master documentation/control repository;
2. `cron-alloggiati-web-backend` - Laravel/PHP API and PostgreSQL-facing metadata service;
3. `cron-alloggiati-web-worker` - Python retrieval/archive worker;
4. `cron-alloggiati-web-frontend` - Vue/TypeScript local GUI;
5. `cron-alloggiati-web-cli` - Python/Typer operator CLI;
6. `cron-alloggiati-web-infra` - Docker Compose and local orchestration.

Each module consumes a pinned revision of the master `contracts/` directory. The master repository contains no runtime code. All repositories use `dev` as the integration branch.

## Rationale

This honors the operator requirement to keep modules and repositories separate while preserving one normative source for API, job and fixture contracts. The split adds coordination cost, so contract-first changes and pinned revisions are mandatory.

This follows the observed MicioDev `lead-radar` and `expenses-manager` pattern: the root/superproject owns documentation, contracts, Compose and orchestration, while independent backend/frontend repositories are checked out as Git submodules with their own histories. The Alloggiati project extends that pattern with worker, CLI and infra repositories.

## Rejected alternatives

- One Laravel monolith: smallest codebase, rejected because the operator explicitly wants separate modules/repositories.
- Laravel plus one SPA repository: fewer repositories, rejected because worker and CLI ownership would remain coupled to the backend.
- Separate contract repository: deferred; the master repository already owns the normative documentation and contract files.

## Acceptance

- topology and stack are recorded in `spec.md`;
- every module has a bounded owner and validation command;
- contract-first sequencing is recorded in `implementation/README.md`;
- no runtime implementation starts before ticket 07 publishes the first contract revision.
