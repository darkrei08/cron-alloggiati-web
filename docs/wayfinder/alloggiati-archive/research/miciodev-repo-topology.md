# MicioDev repository topology evidence

Date checked: 2026-12-02
Source access: authenticated `gh` CLI against the public `micio86dev` GitHub profile.

## Observed patterns

- `micio86dev/lead-radar` is a root/superproject repository. Its README says the root owns Compose, documentation, CI orchestration, scripts and environment examples, and contains no application source.
- `lead-radar-backend` and `lead-radar-frontend` are independent GitHub repositories with their own histories and are tracked by the root through `.gitmodules`.
- `micio86dev/expenses-manager` uses the same pattern with `backend` and `frontend` submodules. Its root owns `contracts/openapi.yaml`, docs, Compose, scripts and the integration workflow.
- `micio86dev/voxtranslate` also uses submodules, but keeps substantial application code in the root. It is a valid multi-repository pattern but not the closest fit for this project.
- The profile lists independent repositories such as `lead-radar`, `lead-radar-backend`, `lead-radar-frontend`, `expenses-manager`, `expenses-manager-backend`, `expenses-manager-frontend`, `voxtranslate`, `voxtranslate-dashboard`, `voxtranslate-website` and `voxtranslate-n8n`.

## Decision for Alloggiati Archive

Use the `lead-radar`/`expenses-manager` pattern:

```text
cron-alloggiati-web/                 master repository
  contracts/                         normative API/job/fixture contracts
  docs/                              specification, decisions, operations
  backend/                           Git submodule -> separate backend repo
  worker/                            Git submodule -> separate worker repo
  frontend/                          Git submodule -> separate frontend repo
  cli/                               Git submodule -> separate CLI repo
  infra/                             Git submodule -> separate Compose repo
```

The child repositories are physically checked out inside the master directory, but they are not folders tracked as ordinary source. The master tracks each child as a Git gitlink and records the child repository URL and pinned commit in `.gitmodules` and the index. Each child can also be cloned and developed independently. An external sibling checkout is optional, not required.

For this project, the master must contain no runtime source. It owns contracts, docs, orchestration, CI and environment examples. Child repositories must consume a pinned master contract revision. The project branch convention remains `dev` even though the observed MicioDev examples commonly use `main` or `develop`.

## Commands after child repositories exist

```bash
git submodule add <child-remote> backend
git submodule add <child-remote> worker
git submodule add <child-remote> frontend
git submodule add <child-remote> cli
git submodule add <child-remote> infra
git clone --recurse-submodules <master-remote>
git submodule update --init --recursive
```

Do not create the child remotes or publish code until the operator explicitly authorizes remote repository creation/publication.
