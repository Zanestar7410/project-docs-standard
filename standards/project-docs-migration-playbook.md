# Project Docs Migration Playbook

## Goal

This playbook explains how to migrate an existing project from scattered `docs/`, `memory/`, thread handoffs, and status notes into the canonical `project-docs/` system.

## Migration Strategy

Migrate in this order:

1. create the new `project-docs/` skeleton
2. map old material into workflows
3. promote stable knowledge first
4. move active work into task-packs
5. keep raw historical material only as maintenance input

Do not try to rewrite everything perfectly in one pass.

## Step 1: Inventory Existing Material

Collect the existing sources:

- project `README`
- `docs/`
- `memory/`
- handoff files
- reports
- root-level status notes

Classify each item as one of:

- system overview
- workflow contract
- active task state
- durable decision
- root cause / recurring failure
- raw handoff
- obsolete noise

## Step 2: Identify Workflows

Group old files by stable workstream, not by date.

Good examples:

- outreach generation
- application tailoring
- data preparation
- QA and layout repair

Bad examples:

- April work
- thread 17
- misc fixes

## Step 3: Create Canonical Docs First

Create:

- `project-docs/README.md`
- `00-system-overview/`
- `00-system-overview/workflow-registry.md`
- one directory per workflow

Do not start by copying old handoffs into the new tree unchanged.

## Step 4: Promote Stable Knowledge

Promote into canonical docs:

- stable workflow definitions
- important input/output contracts
- active task-packs
- key decisions
- root causes that are already understood

## Step 5: Convert Active Work Into Task-Packs

For active work, create task-pack docs and preserve:

- current status
- relevant files
- open questions
- next actions

Use one task-pack per bounded resumption unit.

If a work area is still too unstable to deserve its own formal workflow, record it in `workflow-registry.md` as `emerging` rather than forcing a premature workflow directory.

## Step 6: Preserve Raw History In Maintenance

Put raw handoffs under:

- `project-docs/06-handoffs-and-doc-maintenance/handoffs/`

Archive old handoffs after promotion if they no longer contain unresolved questions.

## Mapping Guide

### Old `docs/` playbooks

Usually map to:

- workflow `overview.md`
- `inputs-and-outputs.md`
- `how-to-start.md`

### Old `memory/synthesis`

Usually map to:

- `current-state.md`
- `decision-log.md`
- `root-causes.md`

depending on the content type

### Old raw handoffs

Usually map to:

- maintenance `handoffs/`

and only selected information should be promoted

### Old reports

Usually map to:

- task-pack docs
- workflow current state

if they describe active or reusable outcomes

## What To Drop

Drop or archive without promotion:

- redundant copies of the same summary
- low-value shell logs
- outdated "next steps" already completed
- noisy file inventories with no operational value

## Migration Review Checklist

After migration, verify:

- a new thread can find the right workflow
- a new thread can find the right task-pack
- active work is visible without reading raw handoffs
- key decisions are not buried in status notes
- root causes are not mixed with general summaries
- raw history exists only as supporting material

## Migration Acceptance Checks

Before calling migration complete, verify:

- no workflow still uses `01-workflow-template` as its live directory name
- maintenance directories exist
- active workflows include `current-state.md`
- active task-packs include next actions
- placeholder text is removed from adopted docs

## Safe Default

If you are unsure whether something belongs in canonical docs:

- keep it in maintenance handoffs first
- promote it later only if it proves reusable
