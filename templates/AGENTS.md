# Agent Guide

Mostly paths. Read a file when the task needs it, not up front. The exception is the docs for the area you are changing: always read those first.

## Commands
- Test: `<cmd>`
- Typecheck: `<cmd>`
- Lint: `<cmd>`
- Run app: `<cmd>`

## Rules: read before writing code
- `.agents/rules/engineering-principles.md`
- `.agents/rules/code-quality.md`
- `.agents/rules/documentation.md`
- `.agents/rules/security.md`: when touching server/API code, auth, input, data access
- `.agents/rules/performance.md`: when touching UI, queries, endpoints, jobs, caching

## Docs come first
- **Before planning or changing anything,** read the docs below that cover the area, so past decisions are considered. Search `docs/` and `architecture/` for the feature or file names; don't read everything. Name the docs you read in the plan, or say none cover it.
- **If a doc conflicts with the plan, the request, the code or another doc, stop and raise it** before writing code: quote both sides, say which looks current and why, and ask which one wins. Never pick silently.
- **Update the docs in the same change** as the code. When a decision changes, record the new one and why, and mark the old one superseded. A change that leaves a doc wrong isn't done.

## Project docs
- Handoff (taste, rejected ideas, stage status): `product/handoff.md`
- Product spec: `product/spec.md`
- Glossary (use these terms exactly): `CONTEXT.md`
- Architecture: `architecture/containers.mmd`, `architecture/decisions.md` (read before changing structure; propose a superseding AD-xx, never silently override), one flowchart per feature in `architecture/features/` (the file headers link the visual Artifact)
- Decisions: `docs/adr/`
- Past changes (goal, decision, rejected options): `docs/features/<slug>/`, `docs/fixes/<slug>/`
- Build roadmap: `build/tasks.json` · log: `build/progress.md`

## Never
- Remove code marked `why:` or covered by an ADR without asking.
- Mark a task done without evidence.
