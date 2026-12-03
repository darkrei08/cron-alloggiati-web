# 11 - Implement the operator CLI

Type: task
Status: ready
Blocked by: none; 07 ready at master commit 6d492d6; 08 ready at backend commit bcde95e
Repository: cron-alloggiati-web-cli

## Scope

Create a separate Python/Typer CLI consuming the pinned backend contract. Provide profile listing, login/vault setup, date validation, job start/status, archive search, export request and backup verification commands. CLI output must be safe for terminals and logs.

## Acceptance

- commands use the same API contract as the GUI;
- secrets are entered interactively or through documented local secret references, never command-line arguments by default;
- date range and profile isolation are enforced;
- errors are non-zero and actionable without dumping response bodies containing secrets;
- synthetic contract tests pass.

## Handoff

- Repository: `cron-alloggiati-web-cli`.
- Branch and commit: `dev`, `6c33c66` (`feat: add safe operator CLI`).
- Remote: pushed to `origin/dev`; no PR opened.
- Contract pin: master commit `6d492d6`; target backend revision `bcde95e`.
- Checks: PASS 4 `unittest` tests; PASS CLI help; PASS `compileall`; PASS `py_compile`; PASS `git diff --check`.
- Safety: no portal credentials, live backend or real receipt data used; generated Python artifacts are ignored.
- Next action: pin CLI commit `6c33c66` in the master superproject after frontend ticket 10 is ready.
