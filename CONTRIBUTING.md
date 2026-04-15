# Contributing

## Scope

This repository is a reusable documentation standard, not a target project.

Changes should improve one or more of the following:

- clarity of the standard
- adoption quality
- scaffold completeness
- validation quality
- restartability for human and agent users

## Preferred Change Types

- tightening the standard where drift is likely
- improving scaffold usability
- improving validation coverage
- improving worked examples
- improving migration guidance

## Before Editing

1. Read:
   - `README.md`
   - `standards/project-docs-standard.md`
   - the relevant scaffold files
2. Decide whether the change belongs in:
   - the standard
   - the scaffold
   - the validator
   - the worked example
3. Keep the package lightweight. Do not turn it into a heavy governance framework.

## Validation

Run:

```bash
python tests/test_validate_project_docs_scaffold.py
```

If you change scaffold requirements, update:

- `scripts/validate_project_docs_scaffold.py`
- `tests/test_validate_project_docs_scaffold.py`

## Design Rules

- Prefer conservative additions over broad abstractions.
- Keep the standard suitable for personal or small-team use.
- Support projects that begin with coarse workflows and evolve later.
- Distinguish clearly between canonical docs and raw handoffs.
- Prefer field-based templates when consistency matters.

## Publishing Changes

If a change affects repository presentation or release readiness, also review:

- `README.md`
- `PUBLISHING.md`
