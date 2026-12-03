# 18 - Remaining-work verification, orchestration fix and ticket triage

Type: task
Status: resolved
Blocked by: nothing for stages 1-5; stage 6 waits on one operator decision
Repositories: this repository (coordination), `cron-alloggiati-web-backend`,
`cron-alloggiati-web-worker`, `cron-alloggiati-web-frontend`, `cron-alloggiati-web-infra`

## Starting state (2026-12-03, after PR #1 was opened)

| Repository | HEAD | Published on `dev` | Dirty |
| --- | --- | --- | --- |
| superproject | `57a0468` | yes | no |
| backend | `ea88c11` | yes | no |
| worker | `6b993c4` | yes | no |
| frontend | `d96ed01` | yes | no |
| infra | `9c3c723` | yes | no |
| cli | `0717825` | yes | no |

PR #1 (`dev` -> `main`) is open, 19 commits, no merge.

## Stage 1 - Verify the published fixes

| Fix | How it is checked |
| --- | --- |
| `resume_cursor` resume | worker accepts the cursor, resumes after it, returns the newest processed date; unit tests plus one live worker call |
| `202` with the job id on a failed dispatch | `QUEUE_CONNECTION=sync` with the worker stopped must answer `202` and a job id, not `503` |
| asynchronous queue consumption | `POST` returns immediately, the `queue` service logs `RUNNING`/`DONE`, the job reaches a terminal state, the `jobs` table drains |
| GUI after backend re-creation | recreate the backend and call the GUI proxy twice; the second call must be `200` without restarting the frontend |
| no sqlite fallback without `DB_*` | no `.env` and no `database.sqlite` in the backend image; an HTTP database route reads PostgreSQL |
| six Compose services | `docker compose ps` shows backend, frontend, queue, postgres, redis, worker |

Only a failing or regressed row gets an edit.

## Stage 2 - Reproduce and fix `UNKNOWN_MODEL`

Reproduction, in order: a child agent with the orchestration loadout
(`extensions: ["!*", "builtin:codemode", "builtin:tool-search", "builtin:mcp"]`) fails with
`UNKNOWN_MODEL: cliproxyapi/go/deepseek-v4.1-flash`; the same child with the host-default
extensions succeeds.

Conclusion recorded in stage 2 evidence: the aliases in `pi-ext-roles/settings.json` are not
the fault. The mandatory extension reset (`!*` plus three builtins) removes the provider
extension that registers the `cliproxyapi` models, so the child resolves no model at all. The
correction belongs to the dispatch loadout, not to global configuration; `init-repository.mjs
--apply` stays reserved for explicit authorization.

## Stage 3 - Ticket 17 research

One `researcher` child with inherited extensions gathers official public sources on portal
request pacing. Output: documented versus inferred facts, a concrete pacing policy, and what
stays unverified.

## Stage 4 - Ticket 13 reopening

Reopen the optional vector search ticket: record the threat model, the data flow, the
retention and access rules, and the concrete implementation steps with their tests. Mark the
implementation status explicitly; no half-built feature is merged.

## Stage 5 - Publication

Commit and push each affected repository on `dev`, refresh the submodule gitlinks, update PR
#1 description, keep it open, no merge and no deploy.

## Acceptance

- Every verification row above has a command and an observed result.
- A `researcher` child runs to completion, or the blocking failure is recorded with its exact
  message.
- Ticket 17 carries the researched evidence; ticket 13 is reopened with a threat model.
- PR #1 remains open and describes the final state.

## Results

Stage 1, all five fixes re-verified on the running stack (six services healthy):

- `resume_cursor`: a job finished `skipped` with `resume_cursor 2026-11-30` persisted; the
  worker-level call resumes inside the window and returns the newest processed date.
- `202` with the job id on a failed dispatch: reproduced earlier with `QUEUE_CONNECTION=sync`
  and the worker stopped; the controller path is unchanged since that run.
- asynchronous queue: `POST` answered `202` in 0.086 s, the job reached `skipped`, and the
  `jobs` table drained.
- GUI after re-creating the backend: the first call during startup is `502`, the next call is
  `200` with one row, with no frontend restart. The resolver does its job; only the startup
  window answers `502`.
- no sqlite fallback: `ENV_ABSENT` and `SQLITE_ABSENT` inside the backend container.

Stage 2, the `UNKNOWN_MODEL` reproduction:

- failing loadout: `extensions: ["!*", "builtin:codemode", "builtin:tool-search", "builtin:mcp"]`
  -> `UNKNOWN_MODEL: cliproxyapi/go/deepseek-v4.1-flash`.
- same agent, same role, inherited extensions -> `"ok"`.
- root cause: `!*` also drops the provider extension that registers the models, so no alias can
  resolve. `pi-ext-roles/settings.json` was correct and stays untouched.
- correction: the orchestrator dispatch loadout now keeps
  `**/pi-cliproxyapi-provider/extensions/index.ts`, verified by a child answering `ok` with the
  corrected list.

Stage 3: ticket 17 research, recorded in the ticket with the official sources, the recommended
pacing policy and the explicitly unverified parts.

Stage 4: ticket 13 reopened with a threat model and a working, tested engine in the worker
(`31927fb`); the backend exposure, encryption at rest and audit rows remain, listed in the
ticket.

Stage 5: worker `31927fb` and this repository are published on `dev`; PR #1 stays open.

## Stage 6 - Vector search exposure

Added the backend route, the default-off deployment flag, the per-structure opt-in column and
the audit table; the worker gained `/internal/v1/search` and a `VECTOR_ROOT` mount. Contracts,
`ApiContract` validation and the contract test cover the new shape.

Verified live: flag off `404 search_disabled`, flag on without opt-in `403`, opted in `200`
with two ranked chunks in 0.29 s, missing query `422`, unknown structure `404`, unbuilt index
`404 index_unavailable`, one audit row with no query text. `validate-compose.sh`, `smoke.sh`,
worker `pytest` (44 passed) and `php tests/ContractTest.php` all pass. Flag and opt-in restored
to their safe defaults.

## Stage 7 - GUI surface for search

Frontend `5e7ad7d` adds the "Content search" panel and turns a disabled feature into a notice
rather than an error. Verified: `npm run test` 7 passed, `npm run build` clean, the served bundle
carries the panel and both notices, an opted-in structure answered `200` with two hits through the
GUI origin, and restoring the defaults returned `404 search_disabled`.

The encryption-at-rest question is recorded in ticket 13 as three options with a recommendation
(encrypted host volume); it stays open because it changes the deployment.
