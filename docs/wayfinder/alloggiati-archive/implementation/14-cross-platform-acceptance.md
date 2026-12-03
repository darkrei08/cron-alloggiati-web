# 14 - Cross-platform acceptance and release readiness

Type: task
Status: ready
Blocked by: none; 12 ready at infra commit 20e6c32; 13 disabled by default
Repository: cron-alloggiati-web-infra with master report

## Scope

Run the actual Compose and documented entrypoints for Linux, Windows Docker Desktop and macOS Docker Desktop where available. Record exact image tags, commands, exit codes, health evidence, cleanup and known limitations.

## Acceptance

- each claimed platform is marked PASS, FAIL, BLOCKED or NOT RUN;
- no native installer or Flatpak claim is made for the MVP;
- automated acceptance uses synthetic data only;
- the report includes cleanup evidence and unverified areas;
- all required contract, health and smoke checks are green before release readiness.

## Handoff

- Report: [`14-cross-platform-report.md`](14-cross-platform-report.md).
- Master report commit: pending; infra component commit: `20e6c32`.
- Linux host Compose and cleanup: PASS.
- Linux shell matrix: PASS on `alpine:3.20`, `debian:13`, `fedora:41`, `archlinux:latest` and `opensuse/tumbleweed:latest`.
- Windows Docker Desktop: NOT RUN on this Linux host.
- macOS Docker Desktop: NOT RUN because no macOS runner is available.
- Native installers and Flatpak: NOT CLAIMED by the MVP.
- Remaining risk: component runtime images are placeholders; full application integration is not release-verified.
