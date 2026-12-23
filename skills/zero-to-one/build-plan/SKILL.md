---
name: build-plan
description: Turn product/spec.md, CONTEXT.md and the architecture `.mmd` files into a build roadmap of small, verifiable vertical-slice tasks in build/tasks.json, approved by the user before any code. Use after architecture-design (and optionally prototyping) when the user wants to plan the build, break work into tasks, or start execution. Pairs with build-task, which executes one task per session.
---

# Build Plan

Output: `build/tasks.json` (the roadmap, the agent's source of truth) and `build/progress.md` (session log). No code.

## 1. Inputs
- Read `product/handoff.md` first if it exists. Anything under Taste or Rejected that affects a task goes into that task: build sessions may not see why otherwise.
- Read `product/spec.md`, `CONTEXT.md`, `architecture/containers.mmd`, `architecture/features/*.mmd`, `architecture/decisions.md`, `prototype/` if present, any design artifacts the user links (claude.ai artifact URLs: read with the Artifact tool), and the repo. Use glossary terms in every title.
- Record every design artifact URL under Project docs in `AGENTS.md`, so a later session can find it.
- Ask only about gaps that change the breakdown (stack, test tooling, deploy target). Never invent requirements.

## 2. Slice
Follow the vertical-slice rules of `/to-tickets` (Pocock): each task cuts a narrow but complete path through every layer, is demoable on its own, fits one fresh session, and prefactoring comes first. One task = one PR; there is no size cap. Wide refactors use expand → migrate → contract.

- **Task 01 is always the walking skeleton + verification harness:** the thinnest end-to-end path (UI → API → DB) deployed or runnable, plus the commands that prove it works (test, typecheck, lint, an e2e/browser check). Every later task reuses these. Verification is infrastructure, not an afterthought. Task 01 also sets the guardrails:
  - Copy from the `templates/` folder of this skills repo (three levels above this skill's real path) into the project root: `AGENTS.md`, `CLAUDE.md` (`@AGENTS.md`), and `rules/` as `.agents/rules/`. Don't overwrite existing files; merge into them. Fill in the commands in `AGENTS.md`.
  - Add a `PostToolUse` hook (matcher `Edit|Write`) in `.claude/settings.json` that runs the project's lint and typecheck on the edited file and exits 2 with the errors on failure, so Claude fixes them immediately.
  - Lockfile committed; dependency advisory check and secret scan in CI.
- Order by the spec's build order and risk: riskiest unknown early.
- Every `FR-xx` lands in at least one task; every `J-xx` is covered end to end by the end of the list. A requirement with no task is a gap: ask.

## 3. Task shape
```json
{
  "id": "T03",
  "title": "Editor can save a draft and see it after reload",
  "refs": ["FR-04", "J-02"],
  "blockedBy": ["T01"],
  "context": [
    "architecture/features/drafts.mmd: J-02 flow",
    "architecture/decisions.md: AD-03",
    "https://claude.ai/artifact/<id>#editor (design: Editor view)"
  ],
  "acceptance": ["Draft persists across reload", "Save shows 'Saved' within 1s"],
  "verify": ["npm test -- drafts", "npm run e2e -- drafts.spec.ts"],
  "passes": false
}
```
- `context`: the exact architecture and UI design pointers the task builds against, so `build-task` reads them instead of guessing. Use the `.mmd` file plus the item (feature flow, container, AD-xx in `decisions.md`, coverage line). Use the design screen: the prototype file or artifact URL with its view anchor, or an artboard path for a canvas artifact. Point at the specific item, never the whole document. Every task with UI names at least one design pointer. Every task that touches a container, flow or stored entity names its architecture section.
- `acceptance`: user-visible behaviour, testable, no file paths. Position is identity: build-task cites them as `AC-1`, `AC-2`… in PRs, so once a task is started only append, never reorder or delete.
- Self-contained: `build-task` runs in a fresh session and sees only the task and the repo. Write out any concrete data a task names, such as seed rows, default lists, thresholds or copy. A count with a range ("the 9 default Blocks, Start through Wind down") is a gap. If the data lives only in a design artifact or the conversation, put it in the task. If it isn't anywhere, ask.
- `verify`: commands that return pass/fail. "Looks right" is not a verify step; if a check can't be automated, write the exact manual step.
- `passes` starts `false`. Only `build-task` flips it, and only after the user approves.

## 4. Approve
Show the list as a table: `id | title | blockedBy | refs | verify`. Ask: granularity right? edges right? anything to merge or split? Iterate until approved.

## 5. Write
- `build/tasks.json` (array, dependency order).
- `build/progress.md`: one header line, empty log.
- Add the test/typecheck/lint commands to `AGENTS.md` once known.
- Update `product/handoff.md`, if it exists, per `~/.claude/skills/next/handoff.md`.

## Updates
Scope change later: add or edit tasks here, never mid-`build-task`. Don't delete tasks that already pass.
