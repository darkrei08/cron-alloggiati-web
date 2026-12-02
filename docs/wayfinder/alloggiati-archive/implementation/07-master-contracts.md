# 07 - Publish master contracts and synthetic fixtures

Type: task
Status: ready
Blocked by: none; 06 resolved
Repository: cron-alloggiati-web (master docs)

## Scope

Add versioned `contracts/` artifacts to the master repository: OpenAPI 3.1 document, JSON Schema 2020-12 definitions for job state and archive manifests, safe error vocabulary, synthetic SOAP request/response fixtures and module integration rules. Keep fixtures synthetic and secret-free. OpenAPI is the broad normative contract; interaction fixtures are the first executable compatibility evidence.

## Acceptance

- OpenAPI and JSON Schemas validate with documented commands;
- API and job payloads identify their contract version;
- SOAP fixtures cover token generation, authentication test, table lookup, receipt download, expiry and service errors;
- fixture validation rejects DTD/entity/external-reference content;
- archive manifest fixture contains no guest data or credentials;
- consumers can pin a master revision and run contract validation locally;
- the handoff records exact validation commands and the pinned commit.

## Handoff

- Repository and owner: `cron-alloggiati-web` master documentation repository.
- Branch: `dev`.
- Local commit: pending at the time of this handoff; remote push follows local verification.
- Remote push/PR: deferred until the local commit passes the repository gate.
- Changed paths: `contracts/openapi.json`, `contracts/schemas/`, `contracts/fixtures/`, `contracts/errors.md`, `contracts/validate.py`, this ticket and the implementation research note.
- Checks: PASS `python3 contracts/validate.py`; PASS `python3 -m json.tool contracts/openapi.json`; PASS `python3 -m json.tool contracts/schemas/job-state.schema.json`; PASS `python3 -m json.tool contracts/schemas/archive-manifest.schema.json`; PASS `git diff --check`.
- Application tests: NOT RUN; no runtime module was changed.
- Next action: commit the contract slice, publish it on `dev`, then unblock backend and worker tickets.
