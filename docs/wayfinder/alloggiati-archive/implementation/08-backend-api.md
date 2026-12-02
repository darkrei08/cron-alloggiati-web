# 08 - Implement backend API and metadata store

Type: task
Status: in_progress
Blocked by: 07 ready at master commit 6d492d6
Repository: cron-alloggiati-web-backend

## Scope

Create a separate Laravel API repository consuming the master contracts. Own PostgreSQL migrations and APIs for structure profiles, apartment associations, job creation/status, archive search, audit events and local sessions. Use the pinned OpenAPI contract and RFC 9457-style safe error responses. Distinguish duplicate dispatch prevention (`ShouldBeUnique`) from execution overlap prevention (`WithoutOverlapping`) and configure lock expiry/retry attempts explicitly. Do not implement portal SOAP retrieval in this repository.

## Acceptance

- API behavior matches the pinned OpenAPI contract;
- PostgreSQL is authoritative for profiles, jobs and audit;
- credentials are represented only by a vault reference, never returned by the API;
- job state supports pending/running/succeeded/skipped/permanent_failure and resume metadata;
- duplicate dispatch and concurrent execution are tested as separate behaviors;
- contract tests pass without live credentials or receipt files;
- API health endpoint exposes no secrets.
