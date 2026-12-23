# Project Docs Authoring Playbook

## Goal

This playbook explains how to create and maintain `project-docs/` in a live project.

## Step 1: Identify Stable Workflows

Do not start by copying old directory names blindly.

Instead, identify stable workflows by asking:

- what work repeats?
- what work has a distinct input/output contract?
- what work may be resumed by a future thread?
- what work has different success criteria from other work?

Use 4-8 workflows for most medium-sized projects.

If everything feels like one workflow, the project may still be too early-stage for this structure.

Early-stage projects may start with only 2-3 coarse workflows.
That is acceptable. Do not force artificial splits too early.

## Step 2: Create `00-system-overview`

Before filling workflow details, create:

- `overview.md`
- `repo-map.md`
- `reading-paths.md`
- `workflow-registry.md`

This gives future threads enough orientation to pick the correct workflow.

## Step 3: Create Workflow Directories

For each stable workflow, create:

- `overview.md`
- `how-to-start.md`
- `inputs-and-outputs.md`
- `current-state.md`
- `decision-log.md`
- `root-causes.md`
- `task-packs/`

## Step 4: Write Only High-Value Content First

Fill the docs in this priority order:

1. `README.md`
2. `00-system-overview/reading-paths.md`
3. each workflow `overview.md`
4. each workflow `how-to-start.md`
5. `inputs-and-outputs.md`
6. active task-pack docs
7. `current-state.md`
8. `decision-log.md`
9. `root-causes.md`

## Step 5: Create Task-Packs Only When Needed

Do not pre-create dozens of task-packs.

Create a task-pack when:

- the work unit is active
- it is likely to be resumed later
- it has its own decisions, files, or unresolved questions

Keep task-packs at bounded-delivery-unit scale. Avoid using them for either giant long-lived domains or trivial micro-steps.

## Step 6: Maintain Canonical Docs During Work

Use this rule:

- capture raw handoff at thread boundary
- compact handoffs into canonical docs when the information becomes reusable

Before doing either, a new thread may first perform a lightweight controller pass:

- read `AGENTS.md`
- read `project-docs/`
- inspect key code and outputs
- check relevant task-pack references and unresolved reviews
- decide whether to execute directly or split work further

Do not wait until the project is "done." This system is designed for active projects.

## What To Write In Each File

### `README.md`

Write:

- one-paragraph project definition
- workflow list
- fastest reading paths

### `overview.md`

Write:

- what this workflow does
- where it starts and ends
- what it depends on

### `how-to-start.md`

Write:

- first three documents to read
- first three files to inspect
- common traps

### `inputs-and-outputs.md`

Write:

- what comes in
- what must come out
- how quality is checked

### `current-state.md`

Write:

- metadata
- active task-packs
- recent meaningful updates
- open questions
- next actions

### `decision-log.md`

Write:

- metadata
- only durable decisions
- enough rationale for a future thread to not reopen the same debate blindly

### `root-causes.md`

Write:

- metadata
- recurring failure modes
- prevention rules, not just fixes

### `task-pack.md`

Write:

- metadata
- exact scope
- current status
- relevant files
- what is still blocked

For a reusable result, use the [task-pack reference format](project-docs-standard.md#task-pack-reference-format).
Record only direct inputs and actual checks. Omit unused sections. Update the record when the result or its basis changes.

- At planning, capture hard requirements in `Acceptance Criteria` when scope alone leaves room for ambiguity.
- During experiments, keep the baseline and candidate separate in `Stable Facts` until the agreed comparison is complete.
- After submission, if independent review is required, route the reviewer directly to original inputs. Record expectations before revealing the candidate, then compare and link the review. Keep routine self-checks lightweight.
- At acceptance, check the exact `Target` and `Target Revision` covered by each report. A report's own revision identifies only the evidence.
- On reopening a completed result, keep `Status: completed` and add `Validity: needs-review` until the issue is resolved.

For example, an abstract that says "Group A did better" depends on Table 2 even without a number.
If the table changes, check whether the comparison still holds for the stated population.
If only the review is withdrawn, seek replacement evidence. Recompute the table only if its own validity is in doubt.
Keep the last checked revision until review finishes.

In `current-state.md`, use one temporary `Next Actions` item such as
`- [Review] [Abstract](task-packs/abstract.md) — check the comparison population.`
Keep the evidence and reasoning in the pack. Remove the reminder after resolution.

When the [state checker](project-docs-standard.md#read-only-state-checks) is available, run it on restart, after material changes and before delivery. Read direct findings first, then trace downstream references. Check unknowns against original sources. Record only unresolved issues in canonical docs. Do not copy the report into every pack.

For example, if one run produces two charts and only chart A depends on a calibration file, add the following to the producer's `Depends On` section. A consumer of chart B should cite chart B directly. Omit `For` for shared inputs.

```markdown
- Ref: inputs/calibration.csv
  Revision: git:4bc72ea
  For: charts/a.svg
```

## What Not To Preserve

Do not preserve the following in canonical docs unless they are essential:

- full shell transcripts
- all command outputs
- all intermediate ideas
- every failed attempt
- low-signal chronology

## Handoff Writing Rule

Raw handoffs should be written for capture quality, not for final polish.

They should preserve:

- confirmed facts
- open questions
- candidate decisions
- candidate root causes
- relevant files
- next actions

They should not try to replace workflow docs.

## Compaction Rule

Compaction should:

- pull stable facts into `current-state.md`
- pull durable decisions into `decision-log.md`
- pull real failure mechanisms into `root-causes.md`
- update task-pack docs with current state and relevant files
- archive handoffs that no longer carry unresolved questions

## Review Rule

Review docs using these questions:

- can a new thread find the right workflow quickly?
- can a new thread identify the right task-pack quickly?
- are decisions distinct from status notes?
- are root causes distinct from bug symptoms?
- are the relevant files easy to find?

If not, simplify and sharpen.

## Freshness Rule

For every active workflow and active task-pack, update:

- `Status`
- `Last Updated`
- `Owner`
- `Next Review` when appropriate

If these fields are missing, the document should be treated as weak operational state.
