---
name: build-plan
description: Turn product/spec.md, CONTEXT.md and the architecture `.mmd` files into a build roadmap of a few milestone-sized, verifiable vertical slices in build/tasks.json, approved once by the user before any code. Use after architecture-design (and optionally prototyping) when the user wants to plan the build, break work into tasks, or start execution. Pairs with build-task, which executes one task per session.
---

# Build Plan

Output: `build/tasks.json` (the roadmap, the agent's source of truth) and `build/progress.md` (session log). No code.

## 1. Inputs
- Read `product/handoff.md` first if it exists. Anything under Taste or Rejected that affects a task goes into that task: build sessions may not see why otherwise.
- Read `product/spec.md`, `CONTEXT.md`, `architecture/containers.mmd`, `architecture/features/*.mmd`, `architecture/decisions.md`, `prototype/` if present, any design artifacts the user links (claude.ai artifact URLs: read with the Artifact tool), and the repo. Use glossary terms in every title.
- Record every design artifact URL under Project docs in `AGENTS.md`, so a later session can find it.
- Ask only about gaps that change the breakdown (stack, test tooling, deploy target). Never invent requirements.

## 2. Slice
Follow the vertical-slice rules of `/to-tickets` (Pocock): each task cuts a complete path through every layer, is demoable on its own, and prefactoring comes first. One task = one PR. Wide refactors use expand → migrate → contract.

- **A task is a milestone, not a ticket:** one whole capability a user would notice ("Customers book and cancel"), about 8 acceptance criteria. Every task pays for its own plan, sessions, review and PR, so few beat many; but big PRs take more review rounds, so 10 is the limit, not the target. The small slices inside a task go in `steps`; each becomes a commit, not a task. Work in this order:
  1. **Write every criterion first, ungrouped.** Go through the spec requirement by requirement, then its goals, constraints and non-app deliverables (docs, deployment, data that must survive a restart), then `decisions.md`. Include the error, permission and empty states. Count them: that is the total.
  2. **Group them into about total ÷ 8 tasks, rounded up.** Keep criteria for the same screen, entity or flow together. A risky part (payments, sign-in, migrating existing data) gets its own task.
  3. **Even them out.** Over 10 → split by capability. Under 5 → merge into a neighbour.
  4. **Count again.** The tasks must hold the same total as step 1. Never drop, shorten or combine criteria to fit; add a task instead. Anything left out on purpose is named under "Left out" when you show the list.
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
  "steps": ["Draft table and save endpoint", "Editor saves and reloads a draft", "Saved and error states"],
  "acceptance": ["Draft persists across reload", "Save shows 'Saved' within 1s"],
  "verify": ["npm test -- drafts", "npm run e2e -- drafts.spec.ts"],
  "approved": "2027-01-04",
  "passes": false
}
```
(Shortened: a real task has 5–10 criteria.)
- `steps`: the small slices in build order, each leaving the app working. A guide for the builder, not a contract: the criteria are what is checked.
- `approved`: the date the user approved the list in §4. It lets the build start without asking again. Leave it out of any task the user hasn't approved, and remove it when a task's `steps` or `acceptance` change without the user's OK.
- `context`: the exact architecture and UI design pointers the task builds against, so `build-task` reads them instead of guessing. Use the `.mmd` file plus the item (feature flow, container, AD-xx in `decisions.md`, coverage line). Use the design screen: the prototype file or artifact URL with its view anchor, or an artboard path for a canvas artifact. Point at the specific item, never the whole document. Every task with UI names at least one design pointer. Every task that touches a container, flow or stored entity names its architecture section.
- `acceptance`: user-visible behaviour, testable, no file paths. One behaviour per line, about 25 words: a line that needs two tests is two criteria. Never pack lines to fit the count; let the task go over and split it instead. Long data (seed rows, default lists, exact copy) goes in `data`, an optional list of strings, and the criterion points to it. Position is identity: build-task cites them as `AC-1`, `AC-2`… in PRs, so once a task is started only append, never reorder or delete.
- Self-contained: `build-task` runs in a fresh session and sees only the task and the repo. Write out any concrete data a task names, such as seed rows, default lists, thresholds or copy, in `data`. A count with a range ("the 9 default Blocks, Start through Wind down") is a gap. If it lives only in a design artifact or the conversation, put it there too. If it isn't anywhere, ask.
- `verify`: commands that return pass/fail. "Looks right" is not a verify step; if a check can't be automated, write the exact manual step.
- `passes` starts `false`. Only `build-task` and `quick-build` flip it, in the PR that ships the task. Merging that PR is the user's approval.

## 4. Approve
Show the list as a table: `id | title | steps | criteria (count) | blockedBy | refs`, then the full acceptance criteria per task: this is the one approval before the builds, so the user must see what they approve. Say so: "Approving this lets each task build without asking again, unless something is unclear." Ask: anything to merge, split, reorder or reword? Iterate until approved.

Tasks run one at a time, in order. Name a pair that could run together only if neither blocks the other and they touch different parts of the app.

## 5. Write
- `build/tasks.json` (array, dependency order), with `approved` set to today on every task the user approved.
- `build/progress.md`: one header line, empty log.
- Add the test/typecheck/lint commands to `AGENTS.md` once known.
- Update `product/handoff.md`, if it exists, per `~/.claude/skills/next/handoff.md`.

## Updates
Scope change later: add or edit tasks here, never mid-`build-task`. Don't delete tasks that already pass. A roadmap of many small tasks can be regrouped: merge the ones not started into milestones by the §2 rules, keep passed and in-flight tasks as they are, point `blockedBy` at the new ids, and get it approved per §4.
