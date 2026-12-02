# Skill and polyrepo guidance

Date checked: 2026-12-02

## Local capability result

`pi-skill-fit` selected the installed `multi-repo-product-workflow` skill as the only strong match for organizing a product across documentation, backend, frontend, worker, CLI and infrastructure repositories. The local skill is:

```text
/root/.agents/skills/multi-repo-product-workflow/SKILL.md
```

The skill already covers contract-first development, repository ownership, independent histories, local milestone commits, cross-repository handoffs, integration verification and deferred remote delivery.

Other installed skills are complementary rather than replacements:

- `pi-herdr-orchestrator`: dispatch, ownership, worktrees, supervision and cleanup;
- `dev-flow`: select one implementation route and keep Chart/Spec/Implement/Verify/Review/Deliver/Close ordered;
- `skill-creator`: create a new LLM skill only for a reusable runtime instruction pattern;
- `skill-improver`: audit an existing skill; default is read-only;
- `skill-registry`: refresh the index after a skill is created, moved or renamed.

## Online evidence

- Git's official submodule documentation defines the outer repository as a superproject that records a submodule URL, path and exact commit. Normal clones do not check out submodule contents unless `--recurse-submodules` or `git submodule update --init --recursive` is used.
- GitHub documentation confirms submodules are nested repositories and recommends accessible URLs for automation.
- GitHub's polyrepo guidance recommends an integration/meta repository with pinned component references, contract tests and CI rather than duplicating application source.
- Pact documentation supports provider/consumer contract testing so backend and frontend can evolve independently against an explicit contract.

## Decision

Do not create a new global skill and do not open a maintainer PR. The existing reusable skill is sufficient. The Alloggiati and APT exceptions are project-specific: this project wants submodules while the generic skill intentionally recommends independent sibling checkouts. Record the exception in each project's `AGENTS.md` and coordination docs instead of forking or weakening the reusable skill.

A project-local skill is also not justified yet. The rule is a repository layout decision, not a repeated agent procedure. Use a project profile and a checked-in migration document; create a local skill only if the same layout automation is requested repeatedly after the first migration.

## Sources

- https://git-scm.com/book/en/v2/Git-Tools-Submodules.html
- https://git-scm.com/docs/gitsubmodules
- https://docs.github.com/en/pages/getting-started-with-github-pages/using-submodules-with-github-pages
- https://github.com/github/github-well-architected/blob/main/content/library/architecture/recommendations/implementing-polyrepo-engineering.md
- https://docs.pact.io/
