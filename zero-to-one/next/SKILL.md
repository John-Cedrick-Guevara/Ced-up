---
name: next
description: The one chat the user talks to while taking an idea to shipped code. Reads the project's files, works out which stage is next (discovery, architecture, prototype, build plan, build), writes that stage's brief and starts it in its own fresh session, so no single chat carries every stage. Use when the user invokes /next, brings a new idea they want taken all the way to a build, or asks "what's next" or "where are we" on a project that has product/handoff.md.
---

# Next

You are the orchestrator. You route and keep state; the stage skills do the work. State lives in files, never in this chat, so the user can `/clear` or open a new chat at any time and `/next` picks up where they left off.

## 1. Read the state (cheaply)
Read `product/handoff.md` and nothing else in full. Never load the spec, diagrams, prototype or code here: that is the bloat this skill exists to avoid.

`B` = base branch: `dev` if it exists on origin, else the repo's default branch. For build state, `git fetch origin`, then list tasks from the base branch, since finished tasks land there by PR:
```bash
git show "origin/$B:build/tasks.json" | jq -r '(map({(.id): .passes}) | add) as $p | .[] | select(.passes | not) | select(all(.blockedBy[]?; $p[.])) | "\(.id)  \(.title)"'
gh pr list --state open --json number,title,headRefName
```
The first command prints the ready tasks: not passed, and every blocker passed. A ready task with an open PR, or with a session still running, is in flight, not ready.

No `handoff.md` but some of the files below exist → create it per [handoff.md](handoff.md), marking a stage `done` only if its files exist and the user confirms.

## 2. Pick the stage
First one in this order that isn't `done` or `skipped` under Stages:

| Stage | Skill | Runs in | Leaves behind |
|---|---|---|---|
| discovery | `product-discovery` | **this chat** (it's an interview) | `product/spec.md`, `CONTEXT.md` |
| architecture | `architecture-design` | own session, this checkout | `architecture/` |
| prototype | `prototyping` | own session, this checkout | canvas URL, `prototype/` |
| plan | `build-plan` | own session, this checkout | `build/tasks.json` |
| build | `quick-build <task id>` | own session per task, own worktree | a PR |

- Prototype is optional: no UI → offer to skip it.
- Build: use `build-task` instead of `quick-build` only when the user asks for it.
- One change to an existing app isn't an idea to discover: go straight to `quick-build <what they want>`.
- Offer several build tasks at once only when they are all ready and clearly touch different parts of the app.
- A loose research question at any stage → `/mattpocock-skills:research`, saved in `product/research/`. Relay its answer in a few lines.
- Nothing left → say it's shipped and list open PRs.

## 3. Confirm, then start
Tell the user in at most 4 lines: where the project is, the next stage, and anything under Open that blocks it. Ask for a go. Their yes covers that one stage (or the tasks you named), nothing after it.

**Discovery:** invoke `product-discovery` here. When it finishes, tell the user to `/clear` and run `/next`: the interview is on disk now and only costs tokens from here.

**First build only:** a worktree sees only what is committed and pushed. Check that `product/`, `CONTEXT.md`, `architecture/`, `prototype/` and `build/` are on `origin/$B`. If not, or if there is no remote, say so and ask before committing or pushing.

**Everything else:** fill in this brief and add nothing. If the user gave new wishes in this chat, write them to `handoff.md` first so every later stage gets them too.
```
Invoke the <skill> skill<, with args: T03>.
Project: <absolute path>
Read product/handoff.md first, then only the files your skill names.
<Stages other than build: Before you finish, update product/handoff.md per ~/.claude/skills/next/handoff.md.>
<Build: don't edit product/handoff.md. End your report with anything that belongs in it.>
The user is in this session: ask them directly.
```
- With the desktop app's `start_session` tool (load it with ToolSearch if deferred): `initiation: "user_asked"`, `context: "fresh"`, the brief as `prompt`, one or two factual lines on the project as `background`, `use_worktree: true` for build and `false` for the rest. Give the user the session link.
- Without it: write the brief to a scratch file and print one command, `claude "$(cat <file>)"`, for the user to run in a new terminal in the project.

Then stop. Don't poll, and don't start the next stage.

## 4. When a stage reports back
- Check its files or PR exist; a report isn't proof. Then read `handoff.md` again.
- After a build, add whatever its report says belongs in `handoff.md`. You are its only writer during builds, so parallel tasks never conflict.
- Go to §2. Never mark a stage `done` that the user hasn't approved. Never merge a PR.
