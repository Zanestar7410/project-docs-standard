# Task Pack: Example Bugfix Cluster

## Metadata

- Status: completed
- Validity: needs-review
- Last Updated: 2026-04-13
- Owner: project-docs-standard-example
- Scope: Check whether new threads reach current state before task details.

## Acceptance Criteria

- Both default and restart routes must reach workflow current state before task details (DEC-001).

## Current Status

- The default route passed review. The earlier check did not cover the revised task-pack restart route.

## Depends On

- Ref: project-docs/07-worked-example/decision-log.md#DEC-001
- Ref: project-docs/00-system-overview/reading-paths.md

## Verified By

- Ref: project-docs/07-worked-example/root-causes.md#RC-001
  Target: project-docs/README.md
  Method: Inspect the default reading order for current state before task details.
  Result: pass

## Confirmed Facts

- The default route lists workflow current state before the relevant task-pack.

## Decisions

- Keep the example small and focused on restartability.

## Root Causes

- The previous package version described good rules but did not enforce them strongly enough.

## Open Questions

- Does the revised restart route also follow DEC-001?

## Next Actions

- Check the restart route against DEC-001 and record the result before closing this review.

## Relevant Files

- `project-docs/00-system-overview/reading-paths.md`

## Source Handoffs

- `example-handoff.md`
