# 07 - Scaffold foundation and Compose services

Type: task
Status: planned
Blocked by: 06

## Scope

Create the selected application skeleton, Docker Compose services for GUI/API, worker, PostgreSQL and Redis, local mounted archive/backup directories, health checks, non-secret environment examples and English contributor documentation.

## Acceptance

- clean checkout starts with documented Compose commands;
- health checks cover application, PostgreSQL and Redis;
- no real credentials or receipt files are included;
- CLI and worker entrypoints are placeholders with smoke tests;
- all changes stay within foundation/config/docs/tests.
