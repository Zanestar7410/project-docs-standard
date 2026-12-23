# Project Docs Adoption Checklist

## Setup

- [ ] `project-docs/` exists at the project root
- [ ] `01-workflow-template/` has been renamed
- [ ] `06-handoffs-and-doc-maintenance/handoffs/` exists
- [ ] `06-handoffs-and-doc-maintenance/compact-reports/` exists
- [ ] `06-handoffs-and-doc-maintenance/archive/handoffs/` exists

## Workflow Minimums

- [ ] every workflow has `overview.md`
- [ ] every workflow has `how-to-start.md`
- [ ] every workflow has `inputs-and-outputs.md`
- [ ] every workflow has `current-state.md`
- [ ] every workflow has `decision-log.md`
- [ ] every workflow has `root-causes.md`

## Active State

- [ ] every active workflow `current-state.md` includes `Status`
- [ ] every active workflow `current-state.md` includes `Last Updated`
- [ ] every active workflow `current-state.md` includes `Owner`
- [ ] active task-packs include `Next Actions`
- [ ] where used, `Depends On` and `Verified By` point to direct inputs and actual checks
- [ ] `Validity: needs-review` leaves progress intact and links from workflow `Next Actions`
- [ ] where applicable, acceptance evidence covers the selected version and required independent checks

## Hygiene

- [ ] no placeholder workflow directory names remain
- [ ] no obvious placeholder text remains in adopted docs
- [ ] default reading path includes workflow `current-state.md`
- [ ] raw handoffs are treated as support material, not canonical docs
