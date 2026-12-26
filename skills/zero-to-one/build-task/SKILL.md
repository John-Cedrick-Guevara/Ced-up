---
name: build-task
description: Multi-agent build of one change from a plain prompt. The main session orchestrates three subagents: task-planner (read-only, turns the prompt into a plan with acceptance criteria and touchpoints, which the user approves), task-builder (acceptance tests, then TDD, commits, PR body with evidence) and task-reviewer (read-only, different model: review-pr on the local branch, uac-check, runs the e2e and acceptance steps itself, up to 3 rounds). Then it opens the PR. Use only when the user invokes /build-task <what they want>; plain prompts stay single-agent.
---

# Build Task

You are the orchestrator. You never plan, write code or review: you route work between three subagents, keep state in files, and talk to the user. One prompt = one PR.

`SK` = this skill's dir. `B` = base branch: `B=$(git ls-remote --exit-code --heads origin dev >/dev/null && echo dev || gh repo view --json defaultBranchRef -q .defaultBranchRef.name)`. `D` = `$(git rev-parse --path-format=absolute --git-common-dir)/build-task/<slug>` (shared by every worktree, never committed): `plan.md` (the approved plan before it's committed), `pr.md`, `review-<R>.md`. `SPEC` = `docs/features/<slug>/<slug>-spec.md` (feat) or `docs/fixes/<slug>/<slug>-spec.md` (fix): the committed plan, the change's permanent doc and the spec review-pr grades. If the repo has `.agents/rules/issues-and-prs.md` or its own PR template, commit style or branch naming, those win over this skill.

**Briefs carry paths, never your opinion.** Each subagent starts with a fresh context. Send it only the fixed brief below, filled in. Never add summaries, hints or "I think X is done": that is the bias the split exists to avoid.

**Phase beacon.** When the Paseo `update_workspace` tool is available, send `update_workspace({ metadata: { "build-task": { task: "<slug>", step, state, note, at: "<ISO time>" } } })` at each **⟶** and whenever you stop to ask (`state: waiting`). `step`: `plan build review pr done`. `state`: `running waiting failed done`. Skip silently without the tool.

## 1. Plan
Args = a slug whose `D/plan.md` exists → it's approved already (a handoff); go to §2.
Otherwise **⟶** `plan/running` and send `task-planner` the user's prompt **word for word**:
```
Prompt:
<the user's /build-task text, verbatim>
```
Show the user the returned plan in full (both parts) and **⟶** `plan/waiting`. Feedback or Open questions answered → send `task-planner` again:
```
Prompt:
<verbatim>
Earlier plan:
<its text>
User feedback:
<verbatim>
```
Repeat until the user approves. Then write only the doc part (above the `---` line) to `D/plan.md`. No approval, no build.

**Roadmap task already approved** (its entry in `build/tasks.json` has `approved`): show the plan, but don't wait. Go on as if the user had approved it, unless one of these is true: Open questions isn't `none`; an assumption in the task turned out ❌; or the plan needs something the task doesn't name that the user would want to decide (a new paid service, a destructive or irreversible data change, a change to what users can do). Then ask only about that.

## 2. Workspace
1. Guardrails: `.claude/settings.json` has a lint/typecheck `PostToolUse` hook and CI runs tests. Missing → say which and ask whether to go on.
2. `git fetch origin`. Branch `<Type>/<slug>` (`feat/…` or `fix/…` from the plan).
   - **Already in a linked worktree** (`git rev-parse --git-dir` ≠ `--git-common-dir`) with a clean tree: `git switch <branch>` if it exists, else `git switch -c <branch> origin/$B`. With `$PASEO_WORKSPACE_ID` set: `paseo workspace rename "$PASEO_WORKSPACE_ID" "<slug> · <title>"`.
   - **Otherwise, with `paseo`:** `paseo workspace create --path <main checkout> --isolation worktree --mode branch-off --new-branch <branch> --base origin/$B --worktree-slug <slug> --title "<slug> · <title>" --json` (branch exists → `--mode checkout-branch --branch <branch>`). Copy gitignored env files the app needs into its `cwd`. Hand off: `T=$(paseo terminal create --workspace <workspaceId> --name "<slug> build" --json | jq -r .id) && paseo terminal send-keys "$T" 'claude "/build-task <slug>"' Enter`. Report the workspace title and stop.
   - **No `paseo`:** `git worktree add -b <branch> ../<repo>-<slug> origin/$B`, copy the env files, work only there.
3. **Commit the spec:** copy `D/plan.md` to `SPEC` in the worktree and commit it alone as `docs(<slug>): spec`. From here every agent reads `SPEC`.
4. If the prompt names a GitHub issue, note its number `N` for the PR body.

## 3. Build
**⟶** `build/running`. Send `task-builder`:
```
Slug: <slug>
Worktree: <absolute path>
Plan: <worktree>/SPEC
PR body: D/pr.md (Issue: #<N> or none)
Base: origin/$B
Build the plan.
```
`BLOCKED` → **⟶** `build/waiting`, show the user why, stop. `DONE` → §4.

## 4. Review
Rounds `R` = 1–3. **⟶** `review/running` ("round R/3"). Note `HEAD0=$(git rev-parse HEAD)`, then send `task-reviewer`:
```
Slug: <slug>
Worktree: <absolute path>
Branch: <branch>
Base: origin/$B
Plan: <worktree>/SPEC
PR body: D/pr.md
Round: R of 3
Prior review: D/review-<R-1>.md (or none)
```
Save its reply to `D/review-<R>.md`. Then `[ -z "$(git status --porcelain)" ] && [ "$(git rev-parse HEAD)" = "$HEAD0" ]`, else `git reset --hard $HEAD0 && git clean -fd`, discard that review, tell the user and stop.
- `VERDICT: CHANGES` → **⟶** `review/failed`, send `task-builder` the §3 brief with the last line `Fix the Blocking items in D/review-<R>.md.`, then the next round.
- No verdict, or CHANGES after round 3 → show the last review and stop. Never skip a blocker.

## 5. PR
On `VERDICT: APPROVED`:
1. Append to `D/pr.md`: `## Review` with rounds, `task-reviewer` (sonnet), and the review's 🟡 notes and UNVERIFIED items as follow-ups.
2. `git push -u origin HEAD`, then `gh pr create --base "$B" --title "<feat|fix>(<slug>): <what this PR does>" --body-file D/pr.md`.
3. Post the last review's review-pr report (from `<!-- review-pr -->` to before `VERDICT:`, with the PR number filled in) as a PR comment: `gh pr comment <pr> --body-file -`. A later `/review-pr` edits that same comment.
4. **CI gate:** **⟶** `pr/running` ("waiting for CI") and follow [references/ci-gate.md](references/ci-gate.md). `FAILED` → send `task-builder` the §3 brief with the last line `CI failed: <check link>. Fix the cause.`
5. `GREEN` → **⟶** `pr/done` ("#<pr>"), otherwise `pr/failed` with the result. Report the gate's result first, then the PR URL and the Follow-ups. Stop.

## Never
Write code, plans or reviews yourself. Build without an approved plan. Brief a subagent with anything but the templates above. Open a PR without uac-check `OK` and an APPROVED review. Call a PR ready unless ci-gate says `GREEN`. Merge it.
