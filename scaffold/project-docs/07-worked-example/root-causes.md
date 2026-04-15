# Root Causes

## Metadata

- Status: active
- Last Updated: 2026-04-13
- Owner: project-docs-standard-example

## Root Cause Entries

### RC-001

- Date: 2026-04-13
- Status: confirmed
- Owner: project-docs-standard-example
- Symptom: New threads enter the right workflow but still start from stale assumptions.
- Direct Cause: They read overview and how-to-start but skip current operational state.
- Root Cause: The onboarding route treated static structure as more important than live state.
- Fix Pattern: Make `current-state.md` mandatory in the default reading path.
- Prevention: Keep reading paths and workflow guides aligned with active-state requirements.
- Verification: package review and worked example update
- Source: `project-docs-standard-assessment.md`
