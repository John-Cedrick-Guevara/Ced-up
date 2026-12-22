# product/handoff.md

What the next session needs and can't get from the other files. Every stage reads it first. Discovery creates it, each planning stage updates it before finishing, and `/next` updates it during builds.

```md
# Handoff: <product name>

<One line: what it is and who it's for.>

## Stages
- discovery: done 2026-01-10
- architecture: doing
- prototype: skipped (no UI)
- plan: todo
- build: todo

## Taste
- <a preference the user stated, in their words: "no modals", "feels like Linear">

## Rejected
- <idea or approach>: <why the user said no>

## Why
- <reasoning behind a choice that would look odd without it; cite D-xx / AD-xx if it's recorded>

## Open
- <question or worry> (blocks: <stage>, or nothing)
```

Rules:
- `todo | doing | done | skipped`. `done` needs the user's approval. Build is `done` when every task in `build/tasks.json` passes.
- **Never copy** what `product/spec.md`, `CONTEXT.md`, `architecture/decisions.md` or `prototype/PREFERENCES.md` already hold. Point to the ID or file. Links to artifacts go in the file of the stage that made them.
- Only what the user said or decided. Your guesses go under Open.
- Stay under 60 lines: every session pays for each one. Edit and delete stale lines instead of appending a log.
