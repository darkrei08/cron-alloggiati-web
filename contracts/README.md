# Shared contracts

This directory is the contract boundary for the Alloggiati Archive polyrepo workspace.

Current artifacts:

- `openapi.json`: OpenAPI 3.1 broad API contract;
- `schemas/job-state.schema.json`: JSON Schema 2020-12 job state;
- `schemas/archive-manifest.schema.json`: JSON Schema 2020-12 archive manifest;
- `schemas/worker-dispatch-request.schema.json` and `schemas/worker-dispatch-response.schema.json`: internal backend-to-worker dispatch contract;
- `errors.md`: safe problem codes and operator-facing error rules;
- `fixtures/soap/`: six synthetic SOAP responses;
- `fixtures/archive-manifest.json`: synthetic manifest example;
- `validate.py`: standard-library validation and XML hardening smoke check.

Validate the contract without installing dependencies:

```sh
python3 contracts/validate.py
python3 -m json.tool contracts/openapi.json >/dev/null
python3 -m json.tool contracts/schemas/job-state.schema.json >/dev/null
python3 -m json.tool contracts/schemas/archive-manifest.schema.json >/dev/null
python3 -m json.tool contracts/schemas/worker-dispatch-request.schema.json >/dev/null
python3 -m json.tool contracts/schemas/worker-dispatch-response.schema.json >/dev/null
```

Contract changes land in this master repository first. Child repositories pin a master commit and must pass contract validation before updating their submodule reference. Real credentials, portal session state, receipts and guest data are forbidden in fixtures. OpenAPI describes the broad shape; later consumer/provider interaction tests must verify concrete requests and responses.
