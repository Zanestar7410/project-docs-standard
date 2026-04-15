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
