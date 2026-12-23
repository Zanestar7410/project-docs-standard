# Project Docs

This directory is the canonical documentation entrypoint for this project.

## Read This First

For required independent review after submission and before acceptance, skip the normal startup route. A reviewer who has not seen the candidate reads only original requirements, criteria and source inputs. Record expectations before opening the candidate. Then compare the exact version, record observations and verdict, and link the evidence. A self-check cannot satisfy this requirement.

1. `project-docs/00-system-overview/reading-paths.md`
2. the relevant workflow `overview.md`
3. the workflow `how-to-start.md`
4. the workflow `current-state.md`
5. the relevant task-pack doc if one exists

## Reviewing Reusable Results

When task-packs and the standard package are available, run `python -X utf8 -B "<STANDARD_PACKAGE_PATH>/scripts/check_project_state.py" project-docs` from the project root on restart, after material changes and before delivery. Use the actual package location. Review unknowns separately even on exit 0. Exit 1 lists review items and 2 indicates a scan or usage error. The report never edits project files.

Pin checked content with `git:<commit>` or a verified `sha256:<digest>` from `--format json`. For multi-output packs only, an optional indented `For: path` scopes an input to one output. Checks default to their `Target`. Cite the individual output or the whole pack according to actual use.

- In the owning task-pack, use optional `## Depends On` for direct inputs and `## Verified By` for evidence. Omit unused sections. Leave older packs alone until needed.
- Start each record with `- Ref: path` (repository-relative with `/`, optional `#entry`, or a stable URI). Indent other fields by two spaces. Add `Revision: kind:id` when known. Evidence also needs `Method:` and `Result:` (`pass`, `fail`, or `inconclusive`).
- On restart and before delivery, check relevant inputs and evidence. When an input changes or evidence is withdrawn, search task-pack references and follow only affected results downstream. Missing evidence calls for checking acceptance, not automatically rerunning the work.
- Capture important requirements under optional `## Acceptance Criteria`. Check them against the actual deliverable. In `Verified By`, use optional `Target: path` and `Target Revision: kind:id` for the item checked. A report's own revision cannot identify the tested version. Verify applicability before reusing a pass.
- For unresolved impact, keep progress in `Status` and add `Validity: needs-review` in metadata. Treat legacy `Status: needs-review` as pending too. Explain the affected claim in `Current Status` and link the pack under workflow `Next Actions`. Remove the flag and reminder once all outstanding reviews are resolved. Missing flags alone do not prove validity.
- When comparing alternatives, keep distinct `Accepted Baseline` and `Current Candidate` references and the `Selection Criterion` under `Stable Facts`. Replace a valid baseline only after the candidate passes acceptance and wins the comparison.

## Directory Guide

- `00-system-overview/`
  - project-level frame and reading paths
- `01-workflow-template/`
  - template workflow directory to duplicate and rename
- `06-handoffs-and-doc-maintenance/`
  - raw handoffs, compact reports, and maintenance rules

## How To Use This Scaffold

- Replace `01-workflow-template/` with real workflow directories.
- Fill `00-system-overview/` before documenting detailed task state.
- Use task-pack docs only for bounded work units that may need restart.
- Update each workflow `current-state.md` before relying on the docs for restart.
