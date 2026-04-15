# Handoff Policy

## Use Raw Handoffs For

- thread-boundary context capture
- confirmed facts not yet promoted
- unresolved questions
- candidate decisions
- candidate root causes
- relevant file pointers

## Do Not Use Raw Handoffs As

- the main new-thread entrypoint
- the canonical source of stable workflow knowledge

## Capture Rule

Create a raw handoff when:

- a thread is ending
- substantial context would otherwise be lost
- another thread may soon need to resume the work

## Minimum Fields

Each handoff should preserve:

- task
- workflow context
- current status
- confirmed facts
- open questions
- candidate decisions
- candidate root causes
- relevant files
- suggested next actions
