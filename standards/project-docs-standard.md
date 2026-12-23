# Project Docs Standard

## Purpose

`project-docs/` is a canonical, workflow-oriented documentation system designed for new threads and new agents.

The system is built around one primary requirement:

- a future thread should be able to read a small, well-chosen subset of documents, understand the project structure, and then jump directly into the requested unit of work

## Core Model

The standard uses a two-level structure:

- top level: `workflow`
- inside each workflow: `task-pack`

### Workflow

A workflow is a stable, reusable workstream in the project.

Examples:

- target selection
- data ingestion
- application material generation
- QA and bug repair
- deployment
- evaluation

A workflow is not a thread, a date, or a one-off bug.

### Task-Pack

A task-pack is a bounded unit of work inside a workflow that a future thread may need to resume.

Examples:

- one company application
- one school outreach batch
- one migration pass
- one bugfix cluster
- one integration task

A task-pack is not the whole workflow. It is the specific slice someone may be asked to continue.

## Design Principles

### 1. Canonical docs over chat history

The source of truth must live in `project-docs/`, not in raw thread history.

### 2. Workflow-first organisation

A new thread usually needs to understand:

- what part of the system they are entering
- how that part works
- what is currently active

This is why workflow is the primary unit, not date or thread.

### 3. Task-level restartability

Inside a workflow, the docs must show which specific unit of work is active and where to continue.

### 4. Separate stable knowledge from raw capture

Raw handoffs are useful, but they are not the main interface. Stable facts, decisions, and root causes must be promoted into canonical docs.

### 5. Keep only high-value information

Canonical docs should preserve:

- system frame
- workflow contracts
- current state
- decision rationale
- root causes
- high-value failure patterns
- file entry points

Canonical docs should not preserve:

- complete terminal transcripts
- every command ever run
- every speculative idea
- low-signal time-order logs

## Canonical Directory Shape

```text
project-docs/
  README.md
  00-system-overview/
    overview.md
    repo-map.md
    reading-paths.md
    workflow-registry.md
  01-<workflow-name>/
    overview.md
    how-to-start.md
    inputs-and-outputs.md
    current-state.md
    decision-log.md
    root-causes.md
    task-packs/
      <task-pack>.md
  02-<workflow-name>/
    ...
  06-handoffs-and-doc-maintenance/
    overview.md
    handoff-policy.md
    compaction-policy.md
    handoff-template.md
    compact-report-template.md
    archive-index.md
    handoffs/
    compact-reports/
    archive/
      handoffs/
  07-worked-example/
    ...
```

## Root Files

### `project-docs/README.md`

This is the main entry point.

It must answer:

- what the project is
- how the docs are organised
- what a new thread should read first
- how to choose the right workflow

## System Overview Files

### `00-system-overview/overview.md`

Explains the project at system level:

- goals
- boundaries
- major subsystems
- main workflows
- what success looks like

### `00-system-overview/repo-map.md`

Maps major project directories and important files to their responsibilities.

### `00-system-overview/reading-paths.md`

Gives scenario-based reading sequences.

Examples:

- "If you need to resume workflow X, read these 3 files first."
- "If you need to debug Y, start here."

### `00-system-overview/workflow-registry.md`

Tracks the workflow map as it evolves.

It should distinguish between:

- `formal` workflows
- `emerging` workflows
- recently promoted, merged, or retired workflows

This file is especially important for projects that start with only a few coarse workflows and grow new workstreams later.

## Workflow Files

Every workflow should contain the following canonical files.

### `overview.md`

Defines:

- workflow goal
- scope
- boundaries
- upstream/downstream dependencies
- what belongs here and what does not

### `how-to-start.md`

This is the workflow entrypoint for a new thread.

It should tell the reader:

- what to read first
- what to check before doing work
- what common mistakes to avoid
- which files matter most

### `inputs-and-outputs.md`

Defines the key contracts:

- expected inputs
- produced outputs
- important invariants
- verification rules when relevant

### `current-state.md`

Tracks:

- active task-packs
- recent important updates
- stable facts relevant to current work
- open questions
- next actions

### `decision-log.md`

Stores durable project decisions.

Each decision should preserve:

- what was decided
- why it was decided
- what alternative was rejected when relevant
- what files or workflows the decision affects

### `root-causes.md`

Stores recurring or expensive failure mechanisms.

Each root-cause entry should preserve:

- symptom
- direct cause
- root cause
- fix pattern
- prevention rule

### `task-packs/<task-pack>.md`

Each task-pack doc should preserve:

- scope
- current status
- confirmed facts
- decisions relevant to that pack
- root causes relevant to that pack
- open questions
- next actions
- relevant files

## Controller Pass Rule

Do not assume a persistent controller thread exists.

Instead, any new thread may begin with a lightweight **controller pass**:

- read `AGENTS.md`
- read `project-docs/`
- inspect key code, outputs, and artifacts
- check the relevant task-pack's inputs and evidence before relying on its results
- determine current state
- decide whether to execute directly or split work further

This keeps the standard compatible with projects where threads are opened ad hoc rather than through a permanent orchestration layer.

## Workflow Lifecycle Rule

Projects may begin with only a small number of coarse workflows.

This is acceptable.

Use these lifecycle states:

- `emerging`
- `active`
- `stable`

A new work area should stay `emerging` until it has enough evidence to justify becoming a formal workflow.

Promote it when one or more of the following become true:

- it recurs
- it has a distinct input/output contract
- it has independent decisions or root causes
- it is likely to be resumed separately in future threads

Otherwise, keep it as:

- an entry in `workflow-registry.md`
- or a task-pack under the nearest stable workflow

## Task-Pack Granularity Rule

Task-packs should default to a **bounded delivery unit**.

Good examples:

- one feature increment
- one bugfix cluster
- one migration batch
- one documentation rewrite batch

Avoid making a task-pack:

- an entire long-lived subsystem
- a micro-task that is too small to be worth restarting separately

The goal is restartability without over-fragmentation.

## Handoffs And Maintenance

`06-handoffs-and-doc-maintenance/` exists to support the canonical docs, not replace them.

### Raw handoffs are for:

- thread capture
- incremental facts
- temporary open questions
- candidate decisions
- candidate root causes

### Compact reports are for:

- documenting what promotion pass happened
- showing what was updated
- showing what was archived

## Optional External State Rule

Important project state may sometimes live outside the repository, for example in issue trackers, planning tools, or operational systems.

When that happens:

- `project-docs/` should summarize and point to that state
- it should not pretend to replace it fully

The documentation layer should remain the restart and orientation interface, even when some source state is external.

## Update Policy

### Update canonical workflow docs when:

- a stable fact becomes reusable
- a decision will matter to future threads
- a root cause is understood well enough to prevent recurrence
- a task-pack state materially changes

### Capture raw handoff when:

- a thread is ending
- substantial context would otherwise be lost
- a future thread may need to resume work soon

### Compact handoffs when:

- handoffs accumulate
- repeated information appears
- canonical docs are drifting behind active work

## Reading Order Policy

A future thread should usually read in this order:

1. `project-docs/README.md`
2. `00-system-overview/reading-paths.md`
3. the relevant workflow `overview.md`
4. the workflow `how-to-start.md`
5. the workflow `current-state.md`
6. the relevant `task-packs/<task-pack>.md`
7. only then raw handoffs if needed

## Freshness Metadata Rule

Every active-state file should include metadata:

- `Status`
- `Last Updated`
- `Owner`
- optional `Next Review`

At minimum, require this for:

- workflow `current-state.md`
- active task-pack docs

Recommended for:

- `decision-log.md`
- `root-causes.md`

## Staleness Rule

If `current-state.md` is older than the workflow's expected review window, treat it as potentially stale and verify it against:

- active task-packs
- recent raw handoffs
- recent compact reports

## Dependency and Verification Rule

For results that other work will reuse, record direct references once in the owning task-pack.
Add only the sections that apply. Existing packs need no backfill.
An omitted section means nothing was recorded. It gives no assurance of validity.

### Scope and acceptance

- At scoping, preserve hard requirements that could be lost across threads under optional `## Acceptance Criteria`. Use one testable bullet per condition or link to its authoritative source. Reuse workflow rules by reference.
- Before acceptance and delivery, match each applicable condition to evidence for the actual deliverable. Identify gaps in `Next Actions`. A changed requirement triggers review of affected results even if their files are unchanged.
- In task-pack metadata, `Status` tracks work progress. Optional `Validity: needs-review` flags unresolved reliance on a result, including after completion. Absence of the flag never implies approval. Read legacy `Status: needs-review` as a review flag. Restore progress only when known, without guessing or bulk migration.

### Task-pack reference format

Use the exact headings and field names below. Each `- Ref:` starts a record.
Indent its remaining fields by two spaces. Keep each value on one line.

```markdown
## Depends On

- Ref: results/table-2.csv
  Revision: run:042
- Ref: project-docs/01-analysis/decision-log.md#DEC-003

## Verified By

- Ref: reviews/abstract.md
  Revision: review:17
  Target: report/abstract.md
  Target Revision: git:4bc72ea
  Method: Compare the abstract with Table 2 and its population definition.
  Result: pass
```

- `Depends On` identifies inputs that could change the result. Keep navigation hints in `Relevant Files`.
- `Verified By` identifies evidence for acceptance. Include `Method` and `Result` (`pass`, `fail`, or `inconclusive`) per check. Link existing verification records where possible. Keep planned checks in `Next Actions`.
- Use repository-relative paths with `/`, optionally followed by `#` and an exact entry ID. Use the full path of a task-pack for its whole deliverable or the specific artifact path for one output. Use a stable URI for external records.
- `Revision` is optional and applies to the preceding reference. Use an existing immutable `kind:id` such as `git:<commit>` or `run:<id>` when available. Omit unknown versions. Never substitute HEAD for uncommitted content.
- In `Verified By`, optional `Target` uses the same locator format as `Ref` for the item checked. `Target Revision` uses the same version format as `Revision` and requires `Target`. Use one record per target when a check covers several versions or outputs. Reuse the evidence reference.
- Compare the target actually being accepted with the checked version. If the version is missing or different, establish applicability from the evidence or recheck before relying on a pass.

### Comparing candidates

Only when comparing alternatives, use these optional bullets under workflow `current-state.md` → `Stable Facts`.

```markdown
- Accepted Baseline: run:042
- Current Candidate: run:057
- Selection Criterion: Lowest final optimality gap under the same evaluation budget.
```

Use distinct immutable references. Keep the accepted baseline in use while valid. Promote a candidate only after it meets the acceptance criteria and wins under the agreed comparison rule. Clear the candidate when the comparison closes. If the baseline loses support, flag it for review without promoting an unverified candidate.

### Independent review before acceptance

When independent review is required, use a reviewer who has not seen the candidate. After submission and before acceptance, give them only original requirements, evaluation criteria and necessary source inputs. Defer solution-bearing summaries and handoffs.

1. Derive and record the expected result or testable properties in the review evidence before opening the candidate.
2. Inspect the exact target version. Record the observed result, comparison method, discrepancies and verdict in the same evidence.
3. Link the evidence under `Verified By`. A self-check or prior exposure cannot satisfy an independent review requirement. Keep that requirement open if no independent reviewer is available.

### Reviewing changes

1. On restart and before delivery, check the references in scope against the versions actually used and confirm the evidence still supports the result. Inspect unversioned inputs directly. A recent update date alone cannot establish validity.
2. When an input changes or evidence becomes invalid, search both sections for its path and relevant entries. Check input changes for their effect on the result. For lost evidence, check whether independent evidence still satisfies the acceptance criteria. A historical `pass` alone cannot justify acceptance.
3. Follow affected outputs and task-pack references downstream across workflows, including completed packs. Stop at unaffected results. Derive consumers from forward references without maintaining reverse lists.
4. For unresolved impact, add `Validity: needs-review` without changing progress. Name the affected result and reason in `Current Status`. Qualify affected facts and link the pack once under the workflow's `current-state.md` → `Next Actions`. Keep unrelated work moving.
5. Before accepting the affected result, confirm it still holds or repeat the necessary checks. Record the outcome and refresh only verified references. Remove the flag and reminder once all review issues for that pack are resolved. Reassess downstream results separately.

### Read-only state checks

The scaffold validator checks structure. For an adopted tree with task-packs, run the separate state checker from this package using Python 3.10+.

```bash
python -X utf8 -B scripts/check_project_state.py /path/to/target/project-docs
python -X utf8 -B scripts/check_project_state.py /path/to/target/project-docs --format json
```

The checker reads `<workflow>/task-packs/*.md` using the exact field format above. The reserved `07-worked-example` is excluded unless you pass `--include-example` (Python keyword `include_example=True`). Paths start at the parent of `project-docs`. Use the same spelling and case everywhere. An entry fragment matches an exact Markdown heading, including its body through the next heading of equal or higher rank. A whole-file pin covers every entry.

- Use `git:<commit>` for locally available commits or `sha256:<64 hex digits>` for file or entry bytes. The working copy includes uncommitted changes. Byte comparisons include line endings and ignore Git clean filters. After checking the actual content, the JSON check's `current` value can serve as a SHA-256 pin. Never refresh pins merely to clear a warning.
- Missing files or entries, invalid records, changed content, failed or inconclusive evidence, and explicit review flags seed the review list. Missing pins or targets, unavailable Git history, opaque IDs such as `run:042`, and external URIs are reported as unknown. Resolve them separately. No remote lookup is required.
- A reference to a pack consumes its whole result. To consume only one output, cite its exact artifact path. A check's `Target` identifies that output by default. When only one output depends on an input, add optional `  For: results/a.csv` beneath that input's `- Ref:`. The same field can override the affected output of a check. Repeat records for distinct outputs. Unscoped issues, including manual pack flags, affect all outputs identified by `For` or `Target`. The checker cannot infer ownership from prose.

The report is advisory and never writes back. Exit 0 means no recorded review triggers (unknowns may remain), 1 means review items exist, 2 means invocation or scan failure, including no task-packs. None certifies delivery.

JSON schema version 1 exposes `packs` (progress, validity, criteria and references), `consumers` (reverse edges), `checks` (matched, unknown or review), `findings` (direct reasons and propagation), `review` (affected pack paths) and `summary`. Call `check_project_state(project_docs_root: Path)` for the same data in Python. Use `schema_version` to distinguish future contracts. Acceptance decisions and baseline selection remain explicit human or agent steps.

## Structured Template Rule

The following files should use repeatable field-based schemas, not loose prose:

- `current-state.md`
- `decision-log.md`
- `root-causes.md`
- task-pack docs

Use stable entry blocks so these files remain searchable, comparable, and compactable over time.

## Decision Log Rule

Decision logs are for durable reasoning, not all choices.

Log a decision when:

- it changes workflow behaviour
- it affects future architecture or documentation
- the same question is likely to reappear

## Root Cause Rule

A root cause is not the same as a symptom.

Good root causes explain why the issue existed at system/process level, not only what line failed.

## Naming Rule

Workflow directories should be ordered and explicit:

- `01-target-selection`
- `02-contact-data-preparation`
- `03-outreach-material-generation`

Task-pack names should be short, bounded, and operational.

## Safe Default

When uncertain:

- promote less, not more
- keep raw detail in handoff
- keep canonical docs concise
- preserve the reading path for a future thread
