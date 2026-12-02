# 07 - Publish master contracts and synthetic fixtures

Type: task
Status: planned
Blocked by: 06
Repository: cron-alloggiati-web (master docs)

## Scope

Add versioned `contracts/` artifacts to the master repository: backend OpenAPI skeleton, job-state schema, archive manifest schema, error vocabulary, synthetic SOAP request/response fixtures and module integration rules. Keep fixtures synthetic and secret-free.

## Acceptance

- schemas validate with documented commands;
- API and job payloads identify their contract version;
- SOAP fixtures cover token generation, authentication test, table lookup, receipt download, expiry and service errors;
- archive manifest fixture contains no guest data or credentials;
- consumers can pin a master revision and run contract validation locally.
