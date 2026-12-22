# Agent Guide

Paths only. Read a file when the task needs it, not up front.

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

## Project docs: read before changing related code
- Handoff (taste, rejected ideas, stage status): `product/handoff.md`
- Product spec: `product/spec.md`
- Glossary (use these terms exactly): `CONTEXT.md`
- Architecture: `architecture/containers.mmd`, `architecture/decisions.md` (read before changing structure; propose a superseding AD-xx, never silently override), one flowchart per feature in `architecture/features/` (the file headers link the visual Artifact)
- Decisions: `docs/adr/`
- Build roadmap: `build/tasks.json` · log: `build/progress.md`

## Never
- Remove code marked `why:` or covered by an ADR without asking.
- Mark a task done without evidence.
