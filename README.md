# Project Docs Standard

[中文说明](./README.zh-CN.md) | English

`project-docs-standard` is a lightweight documentation operating kit for single-repository software projects that want a durable project memory layer without introducing heavy process.

It is built for projects that use:

- `AGENTS.md` as the persistent rules layer
- `project-docs/` as the persistent project memory and restart layer

## What It Solves

This repository helps projects:

- restart work in new Codex/Claude threads without rereading large chat histories
- organize project memory by `workflow -> task-pack`
- preserve current state, decisions, and root causes
- support both early-stage projects with coarse workflows and later-stage projects with more refined workflows
- keep raw handoffs separate from canonical project docs

## Core Model

The standard uses:

- `workflow` as the main organizational unit
- `task-pack` as the bounded delivery and restart unit

It also supports:

- early-stage projects with only 2-3 coarse workflows
- `emerging` workflows that are not yet mature enough to deserve top-level directories
- ad hoc new threads through a lightweight `controller pass`
- optional external project state sources when some operational truth lives outside the repository

## What This Repository Includes

- canonical standard:
  - [`standards/project-docs-standard.md`](./standards/project-docs-standard.md)
- authoring playbook:
  - [`standards/project-docs-authoring-playbook.md`](./standards/project-docs-authoring-playbook.md)
- migration playbook:
  - [`standards/project-docs-migration-playbook.md`](./standards/project-docs-migration-playbook.md)
- copyable scaffold:
  - [`scaffold/project-docs/`](./scaffold/project-docs/)
- worked example:
  - [`scaffold/project-docs/07-worked-example/`](./scaffold/project-docs/07-worked-example/)
- bilingual execution prompt for new Codex/Claude threads:
  - [`execution-prompt-bilingual.md`](./execution-prompt-bilingual.md)
- lightweight validator:
  - [`scripts/validate_project_docs_scaffold.py`](./scripts/validate_project_docs_scaffold.py)
- adoption checklist:
  - [`checklists/adoption-checklist.md`](./checklists/adoption-checklist.md)
- validator tests:
  - [`tests/test_validate_project_docs_scaffold.py`](./tests/test_validate_project_docs_scaffold.py)

## Quick Start

1. Copy [`scaffold/project-docs/`](./scaffold/project-docs/) into the target project root.
2. Rename `01-workflow-template/` into the first real workflow name.
3. Fill `00-system-overview/` first.
4. Start with a lightweight controller pass:
   - inspect code, outputs, `AGENTS.md`, and `project-docs/`
   - decide whether to execute directly or split work further
5. Add workflow directories only for stable or clearly recurring workstreams.
6. Keep emerging work areas in `00-system-overview/workflow-registry.md` until they justify promotion.
7. Update `current-state.md` before handing the docs to a future thread.
8. Run the validator against the adopted `project-docs/` tree.

## Validate An Adopted Tree

```bash
python scripts/validate_project_docs_scaffold.py /path/to/target/project-docs
```

Expected behavior:

- the raw scaffold should fail validation until it is instantiated
- an adopted and cleaned `project-docs/` tree should pass

## Check Recorded Dependencies

For projects with task-packs, run the read-only checker from this package on restart, after important changes and before delivery. It uses Python 3.10+ and the standard library. Git is needed only for Git pins.

```bash
python -X utf8 -B scripts/check_project_state.py /path/to/target/project-docs
```

Add `--format json` for the versioned report and current SHA-256 fingerprints. The reserved `07-worked-example` is skipped unless you add `--include-example`. Exit 0 means no review triggers, 1 means review needed, 2 means a usage or scan error. Inspect unknowns even on exit 0. See [field format and limitations](standards/project-docs-standard.md#read-only-state-checks).

## Execution Prompt For New Threads

If you want a new Codex/Claude thread to instantiate project docs for another project, use:

- [`execution-prompt-bilingual.md`](./execution-prompt-bilingual.md)

That file contains:

- an English execution prompt
- a Chinese translation
- placeholder instructions for package path and target project root

## Repository Layout

```text
project-docs-standard/
  README.md
  README.zh-CN.md
  LICENSE
  CONTRIBUTING.md
  PUBLISHING.md
  execution-prompt-bilingual.md
  checklists/
  scaffold/
  scripts/
  standards/
  tests/
```

## Validator And Checklist Usage

By default:

- copy only `scaffold/project-docs/` into the target project
- keep the validator and checklist in this repository
- run the validator from this repository against the adopted target tree

If a team wants the validator to travel with the adopting project, they may copy `scripts/` and `checklists/` as well, but that is optional.

## When This Standard Fits

Use this standard when the target project has at least one of the following:

- repeated workflows
- multiple threads or agents
- meaningful restart cost
- recurring bugs or decisions worth preserving
- a need to understand both the system and a specific active work unit

## When This Standard Is Too Heavy

Do not use this full structure for:

- one-off throwaway scripts
- tiny single-file experiments
- ad hoc exploration with no stable workflow boundaries

In those cases, a short `README.md` plus one active handoff file is usually enough.

## License

This repository is licensed under the [MIT License](./LICENSE).
