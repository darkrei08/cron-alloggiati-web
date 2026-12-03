# 11 - Implement the operator CLI

Type: task
Status: in_progress
Blocked by: 07 ready at master commit 6d492d6; 08 ready at backend commit bcde95e
Repository: cron-alloggiati-web-cli

## Scope

Create a separate Python/Typer CLI consuming the pinned backend contract. Provide profile listing, login/vault setup, date validation, job start/status, archive search, export request and backup verification commands. CLI output must be safe for terminals and logs.

## Acceptance

- commands use the same API contract as the GUI;
- secrets are entered interactively or through documented local secret references, never command-line arguments by default;
- date range and profile isolation are enforced;
- errors are non-zero and actionable without dumping response bodies containing secrets;
- synthetic contract tests pass.
