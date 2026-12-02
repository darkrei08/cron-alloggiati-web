# 14 - Cross-platform acceptance and release readiness

Type: task
Status: planned
Blocked by: 12, 13
Repository: cron-alloggiati-web-infra with master report

## Scope

Run the actual Compose and documented entrypoints for Linux, Windows Docker Desktop and macOS Docker Desktop where available. Record exact image tags, commands, exit codes, health evidence, cleanup and known limitations.

## Acceptance

- each claimed platform is marked PASS, FAIL, BLOCKED or NOT RUN;
- no native installer or Flatpak claim is made for the MVP;
- automated acceptance uses synthetic data only;
- the report includes cleanup evidence and unverified areas;
- all required contract, health and smoke checks are green before release readiness.
