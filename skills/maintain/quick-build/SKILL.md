---
name: quick-build
description: Single-agent, lower-token alternative to build-task. Builds one change end to end with one agent, from a plain prompt or a task in build/tasks.json: plan with acceptance criteria and touchpoints (the user approves), then a fresh session that commits the plan as the change's spec doc, acceptance tests first, then TDD, evidence, a PR body that uac-check passes, then a review by the read-only task-reviewer agent (review-pr, uac-check, e2e run for real, up to 3 rounds), then open the PR. One prompt = one PR. Use when the user invokes /quick-build <what they want> (or "quick-build T03"); plain prompts don't trigger it. For the multi-agent version use build-task.
---

# Quick Build

One agent plans, builds and proves the change, in short sessions: one to plan, a fresh one to build. Two helpers run apart: `verifier` runs the suites and returns only failures, and `task-reviewer` reviews code it never saw you write. Done means proven, reviewed by someone who didn't write it, and up as a PR. The user's merge is the approval.

`SK` = this skill's dir. `BT` = `~/.claude/skills/build-task` (shared `uac-check`, `ci-gate`, commit and PR formats). `B` = base branch: `B=$(git ls-remote --exit-code --heads origin dev >/dev/null && echo dev || gh repo view --json defaultBranchRef -q .defaultBranchRef.name)`. `D` = `$(git rev-parse --path-format=absolute --git-common-dir)/quick-build/<slug>` (shared by every worktree, never committed): `plan.md`, `pr.md`, `review-<R>.md`, `progress.md` (only after a mid-build handoff). `SPEC` = `docs/features/<slug>/<slug>-spec.md` (feat) or `docs/fixes/<slug>/<slug>-spec.md` (fix): the committed plan, the change's permanent doc and the spec review-pr grades. Review model = `review=<model>` from the args (`sonnet`, `opus`), else the one pinned in `task-reviewer`; suggest `review=opus` in the plan when it touches auth, billing or migrations. If the repo has `.agents/rules/issues-and-prs.md` or its own PR template, commit style or branch naming, those win over this skill.

**Phase beacon.** When the Paseo `update_workspace` tool is available, send `update_workspace({ metadata: { "quick-build": { task: "<slug>", step, state, note, at: "<ISO time>" } } })` at each **⟶** and whenever you stop to ask (`state: waiting`). `step`: `plan build verify review pr done`. `state`: `running waiting failed done`. Skip silently without the tool.

## Fresh sessions
Every step rereads the whole chat, so a long chat is the main cost. Hand off to a fresh session twice: once the plan is approved (always), and mid-build when the context reaches 150K tokens. Approving the plan is the go for both; don't ask again.

**Check the size** after each green slice, before §4 and before each review round:
```bash
tail -n 200 ~/.claude/projects/*/"$CLAUDE_CODE_SESSION_ID".jsonl | jq -r 'select(.type=="assistant") | .message.usage // empty | .input_tokens + .cache_creation_input_tokens + .cache_read_input_tokens' | tail -1
```
150000 or more → finish the slice, commit it, write `D/progress.md` and hand off. No number → carry on. `progress.md`, under 40 lines: the step to resume at (and review round), criteria done and left, decisions and why, failed attempts, what the user said, issue number, anything uncommitted.

**Hand off** with the args `<slug>`, plus `review=<model>` if it was given. First match wins:
- `start_session` tool (load it with ToolSearch if deferred): `initiation: "user_asked"`, `context: "fresh"`, `prompt`: `Invoke the quick-build skill with args: <args>. The plan is approved.`, `background`: one or two factual lines on the change. `use_worktree: false` when already in a linked worktree, else `true`. Give the user the session link.
- `paseo`: open a terminal in the worktree's workspace (§2.2 makes one if there is none): `T=$(paseo terminal create --workspace <workspaceId> --name "<slug> build" --json | jq -r .id) && paseo terminal send-keys "$T" 'claude "/quick-build <args>"' Enter`.
- Neither: print `cd <worktree> && claude "/quick-build <args>"` for the user to run in a new terminal (§2.2 makes the worktree if there is none).

Then stop: two sessions on one worktree overwrite each other.

## 1. Plan
Args = a slug whose `D/plan.md` exists → it's approved already (a handoff). `D/progress.md` exists too → read it, `cd` to the branch's worktree and resume at its step. Otherwise go to §2.
No such plan → **⟶** `plan/running` and plan per [plan.md](plan.md): investigate read-only, then show the plan in full. **⟶** `plan/waiting`. Revise on feedback until the user approves, then write only the doc part (above the `---` line) to `D/plan.md` (with `#<N>` on its Related line if the prompt named a GitHub issue: the next session never sees the prompt), settle §2.1 with the user, and hand off (Fresh sessions). No approval, no build.

**Roadmap task already approved** (its entry in `build/tasks.json` has `approved`): show the plan, but don't wait. Go on as if the user had approved it, unless one of these is true: Open questions isn't `none`; an assumption in the task turned out ❌; or the plan needs something the task doesn't name that the user would want to decide (a new paid service, a destructive or irreversible data change, a change to what users can do). Then ask only about that.

## 2. Workspace
1. Guardrails: `.claude/settings.json` has a lint/typecheck `PostToolUse` hook and CI runs tests. Missing → say which and ask whether to go on. Settled before the handoff, so don't ask twice.
2. `git fetch origin`. Branch `<Type>/<slug>` (`feat/…` or `fix/…` from the plan). Never build in the main checkout.
   - **Already in a linked worktree** (`git rev-parse --git-dir` ≠ `--git-common-dir`) with a clean tree: `git switch <branch>` if it exists, else `git switch -c <branch> origin/$B`. With `$PASEO_WORKSPACE_ID` set: `paseo workspace rename "$PASEO_WORKSPACE_ID" "<slug> · <title>"`.
   - **Otherwise, with `paseo`:** `paseo workspace create --path <main checkout> --isolation worktree --mode branch-off --new-branch <branch> --base origin/$B --worktree-slug <slug> --title "<slug> · <title>" --json` (branch exists → `--mode checkout-branch --branch <branch>`). Copy gitignored env files the app needs into its `cwd`. Report the workspace title.
   - **No `paseo`:** `git worktree add -b <branch> ../<repo>-<slug> origin/$B`, copy the env files, work only there.
3. **Commit the spec:** copy `D/plan.md` to `SPEC` and commit it alone as `docs(<slug>): spec`. From here `SPEC` is the plan.
4. A GitHub issue number `N` on the spec's Related line goes in the PR body.

## 3. Build
**⟶** `build/running`.
1. Read `.agents/rules/` (paths in `AGENTS.md`): always engineering-principles, code-quality, documentation; `security.md` for server/API, auth, input or data access; `performance.md` for UI, queries, endpoints, jobs or caching. No `.agents/rules/` → follow the repo's own conventions and the code around the change.
2. **Acceptance tests first.** One black-box test per `AC-i` and `MNB-i`, as the Test plan says (an MNB already covered by an existing test needs none). Run them: AC tests must fail for the right reason, MNB tests must pass. Commit them alone as `test(<slug>): acceptance tests`. Never weaken them later; if one is wrong, stop and tell the user.
3. **Then TDD** at the plan's unit seams via `mattpocock-skills:tdd` (invoke it; the seams are already approved). One slice at a time (a roadmap task's `steps`, in order) until every acceptance test is green, checking the context size after each.
4. Commit per `BT/references/commits.md`. Fix lint and typecheck errors from the hook before moving on.
5. **Keep the spec true.** If the code ends up differing from its Decision, Touchpoints, Verify or Rollout, update those sections in the same commit. Never change its Acceptance criteria or Must not break.
6. Stay inside the plan; note anything else for the PR's follow-ups. After two failed fixes on the same problem, stop, report the wrong assumption and ask.

## 4. Evidence and PR body
**⟶** `verify/running`; failures → **⟶** `verify/failed` ("<n> failures") while you fix them.
1. Run every Verify command plus the full suite, typecheck and lint. Send these, with the worktree path, to the `verifier` agent so the logs stay out of your context (not installed → run them yourself); run single tests yourself during TDD. Run the app and walk each criterion for real (`/run`, or a browser check for UI). Collect output, not claims. A criterion with no evidence is not met.
2. Task from `build/tasks.json`: set its `passes: true` (change nothing else) and append date, id, what shipped and notes to `build/progress.md`. Commit these.
3. Write `D/pr.md` per `BT/references/pr-format.md` (its Review section: rounds, the review model, follow-ups), starting from `BT/uac-check SPEC --skeleton`. `BT/uac-check SPEC D/pr.md` must print `OK`.

## 5. Review by a fresh agent
Check the context size first (Fresh sessions). Rounds `R` = 1–3. **⟶** `review/running` ("round R/3"). Note `HEAD0=$(git rev-parse HEAD)`, then send the `task-reviewer` agent this brief, filled in, with nothing added: no summaries, no hints. Pass `model` only when the args had `review=<model>`. Never review it yourself; agent not installed → tell the user and stop.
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
- `VERDICT: CHANGES` → **⟶** `review/failed`. Fix only its Blocking items, rerun §4 (uac-check `OK` again), commit `fix(<slug>): …`, then the next round.
- No verdict, or still CHANGES after round 3 → show the last review and stop. Never skip a blocker.

## 6. PR
On `VERDICT: APPROVED`:
1. Append to `D/pr.md`: `## Review` with rounds, the review model, and the review's 🟡 notes and UNVERIFIED items as follow-ups.
2. `git push -u origin HEAD`, then `gh pr create --base "$B" --title "<feat|fix>(<slug>): <what this PR does>" --body-file D/pr.md`.
3. Post the last review's review-pr report (from `<!-- review-pr -->` to before `VERDICT:`, with the PR number filled in) as a PR comment: `gh pr comment <pr> --body-file -`. A later `/review-pr` edits that same comment.
4. **CI gate:** **⟶** `pr/running` ("waiting for CI") and follow `BT/references/ci-gate.md`.
5. `GREEN` → **⟶** `pr/done` ("#<pr>"), otherwise `pr/failed` with the result. Delete `D/progress.md` if it exists. Report the gate's result first, then the PR URL and the follow-ups. Stop. The next change starts in a fresh session.

## Never
Build without an approved plan. Change the spec's criteria or weaken an acceptance test. Review your own work. Open a PR without uac-check `OK` and an APPROVED review. Call a PR ready unless ci-gate says `GREEN`. Merge it.
