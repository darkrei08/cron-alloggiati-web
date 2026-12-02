# 08 - Implement backend API and metadata store

Type: task
Status: planned
Blocked by: 07
Repository: cron-alloggiati-web-backend

## Scope

Create a separate Laravel API repository consuming the master contracts. Own PostgreSQL migrations and APIs for structure profiles, apartment associations, job creation/status, archive search, audit events and local sessions. Do not implement portal SOAP retrieval in this repository.

## Acceptance

- API behavior matches the pinned OpenAPI contract;
- PostgreSQL is authoritative for profiles, jobs and audit;
- credentials are represented only by a vault reference, never returned by the API;
- job state supports pending/running/succeeded/skipped/permanent_failure and resume metadata;
- contract tests pass without live credentials or receipt files;
- API health endpoint exposes no secrets.
