# 09 - Implement worker, official SOAP adapter and archive

Type: task
Status: ready
Blocked by: none; 07 ready at master commit 6d492d6
Repository: cron-alloggiati-web-worker

## Scope

Create a separate Python worker repository consuming the pinned contracts. Own WSKEY generation/validation, `Tabella`, `Ricevuta`, official 30-day validation, vault access, PDF bytes, canonical filesystem archive, manifests, hashes, bounded retry/backoff, resume and encrypted mounted-folder backup. Use explicit SOAP XML protections (`forbid_dtd`, `forbid_entities`, `forbid_external`) and keep huge-tree parsing disabled. Require TLS verification, bounded connect/read timeouts, response-size limits and safe error mapping. Communicate job state through the backend contract; do not write an alternative metadata authority.

## Acceptance

- SOAP fixtures from the master pass deterministically;
- dates outside the official window are rejected locally;
- raw credentials, cookies, tokens and raw SOAP bodies are never logged or persisted in manifests;
- DTDs, entities and external XML references are rejected by deterministic tests;
- repeated work is idempotent and interrupted jobs resume;
- PDF, manifest and SHA-256 sidecar are written atomically;
- backup verification detects corruption;
- no live credentials are used in automated tests.

## Handoff

- Repository: `cron-alloggiati-web-worker`.
- Branch and commits: `dev`, `c7382a9` (`feat: add secure receipt archive worker`), cleanup `0b2f3dc` and `94f1d9e`.
- Remote: pushed to `origin/dev`; no PR opened.
- Contract pin: master commit `6d492d6`.
- Checks: PASS isolated test install from `pyproject.toml`; PASS `/tmp/alloggiati-worker-test-venv/bin/python -m pytest -q` (10 tests); PASS `python3 -m compileall -q src tests`; PASS `python3 -m py_compile src/alloggiati_worker/*.py tests/*.py`; PASS `git diff --check`.
- Host note: `python3 -m pytest -q` was BLOCKED because pytest is not installed globally; the isolated test environment passed.
- Safety: no live portal, credentials or real receipt data used.
- Next action: frontend/CLI can consume the worker contract boundary; infra can compose this worker after child revisions are pinned.
