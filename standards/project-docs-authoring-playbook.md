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
