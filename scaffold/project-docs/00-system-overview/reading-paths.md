# Reading Paths

## Purpose

Give a future thread a fast route to the right subset of docs.

## Default Path

1. Read `project-docs/README.md`
2. Read the relevant workflow `overview.md`
3. Read the workflow `how-to-start.md`
4. Read the workflow `current-state.md`
5. Read the relevant task-pack doc
6. Read raw handoffs only if needed

## Example Reading Path Template

### If you need to continue workflow `<workflow-name>`

1. `project-docs/<workflow>/overview.md`
2. `project-docs/<workflow>/how-to-start.md`
3. `project-docs/<workflow>/current-state.md`

### If you need to resume task-pack `<task-pack-name>`

1. `project-docs/<workflow>/current-state.md`
2. `project-docs/<workflow>/task-packs/<task-pack>.md`
3. `project-docs/<workflow>/decision-log.md`
4. `project-docs/<workflow>/root-causes.md`

### If you need raw thread history

1. `project-docs/06-handoffs-and-doc-maintenance/overview.md`
2. the most recent promoted or active handoff
