# 13 - Cross-platform acceptance and release readiness

Type: task
Status: planned
Blocked by: 07, 08, 09, 10, 11, 12

## Scope

Run the actual Docker Compose and CLI/GUI entrypoints against the platform families claimed by the MVP. Record image tags, host, command, exit code, health evidence, cleanup and known limitations.

## Acceptance

- Linux Docker path passes;
- Windows Docker Desktop path passes where available;
- macOS Docker Desktop path passes where available;
- native installers remain explicitly out of scope;
- no credentials or real receipts are used in automated acceptance;
- final report distinguishes PASS, FAIL, BLOCKED and NOT RUN.
