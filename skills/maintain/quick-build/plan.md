# Plan

Read-only until the user approves: no edits, commits or installs. The user's prompt says *what* should happen; you decide *how*, from the code. Anything the prompt assumes or proposes is a hypothesis to confirm or refute against the code, never the source of truth. If the prompt points at a file (a plan, a ticket), read it and build on it. A task in `build/tasks.json`: slug = its id, Acceptance criteria = its `acceptance` copied verbatim in order, read its `context` pointers (architecture item, design screen; claude.ai artifact URLs via the Artifact tool) and build to them.

## Investigate
- Read `AGENTS.md`/`CLAUDE.md`/`CONTRIBUTING.md`, `CONTEXT.md` and the `.agents/rules/` that apply. Scope reading to the path in question, not the whole repo. To find where things live, send the built-in `Explore` subagent (pass `model: haiku`; it otherwise runs on yours) one question per area and keep only its `file:line` answers, then read those spots yourself.
- **Fix:** restate observed vs expected. Trace the real flow end to end to where it goes wrong. Reproduce if cheap (one failing test, command or curl). Hard or flaky → use `mattpocock-skills:diagnosing-bugs` instead of guessing.
- **Feature:** find the closest existing feature and how it's built (route → UI → service → data, tests). Copy that pattern; don't invent one. Reuse existing helpers, components and installed dependencies.
- Grep every caller of anything that would change. Odd code on the path → `git log -L` / `git blame` before calling it wrong.
- Flag what makes it bigger than it looks: schema or API contract changes (expand → migrate → contract), permissions, missing tests on touched code (characterization test first).
- Too big for one reviewable PR → propose the split under Open questions; don't plan all of it. A roadmap task is already sized: plan all of it, following its `steps` and using its `data` exactly, and raise a split only if the code shows it's much bigger than it looked.

## Output
The approved plan is committed as the change's permanent doc and review-pr grades against it. Write it for someone editing this code in a year: solid context, no chatter, about a page. Before planning, look in `docs/features/` and `docs/fixes/` for docs on the same area, read them, and link them under Related.

Show two parts, in exactly this shape. Omit a section marked (fix) when it doesn't apply. Touchpoints name files and symbols, not line numbers (lines rot).

```markdown
# <slug>: <one-line title>
Type: feat | fix · Branch: <feat|fix>/<slug> · <YYYY-MM-DD>
Related: <links to other docs/features or docs/fixes specs, or none>

## Feature goal
<feature: who can do what after this ships / fix: observed vs expected>

## Root cause (fix)
- <link in the chain> — `path` `symbol`: <what it proves>

## Decision
<chosen approach + why; pattern copied from `path`>. Rejected: <option — one-line reason> (at most 2)

## Touchpoints
- `path` `symbol` — <change>

## Acceptance criteria
- AC-1: <user-visible, checkable behaviour; no file paths>

## Must not break
- MNB-1: <adjacent behaviour that must keep working>

## Known risks
- <rabbit holes and unknowns that could blow up the size, and how we avoid them; or none>

## Test plan
- AC-1: <black-box acceptance test: where it lives, what it drives>
- MNB-1: <the existing test or check that proves it, or the new one>
- Unit seams: <public interfaces to TDD at>

## Verify
<exact commands: tests, lint, typecheck, e2e, how to run the app>

## Rollout
<migration, env var, flag, or "standard deploy">

## Rollback
<revert PR / flag off / what isn't reversible and why it's safe>

## Out of scope
- <excluded on purpose>
```

---
**For approval (not saved)**

| Prompt assumption | Verdict | Evidence |
|---|---|---|
| <quoted from the prompt> | ✅ / ❌ / ? | `path:line` or command output |

Open questions:
- none

- `<slug>`: kebab-case, ≤4 words. Keep it when revising a plan.
- Acceptance criteria and Must not break are the spec, checked by ID, numbered in order. Each one must be checkable by running something, and each needs a Test plan line.
- Open questions: only what the code can't answer and the user must decide. `none` means ready to approve.
- On feedback, show both parts again in full.
