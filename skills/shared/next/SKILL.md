---
name: next
description: Move work to a fresh session without losing context. Run mid-chat when it gets long or bloated, it saves what the chat knows (goal, decisions, findings, what the user said, next step) and opens a new session that continues from there. Run between stages, it works out which stage of the idea-to-code flow is next (discovery, architecture, prototype, build plan, build) and starts it in its own session. Use when the user invokes /next, says the chat is bloated or wants to continue in a new chat, brings a new idea they want taken all the way to a build, or asks "what's next" or "where are we" on a project that has product/handoff.md.
---

# Next

Moves work into a fresh session without losing context. Two cases:
- **Mid-work** (this chat holds research, decisions or half-done work): §1, save the chat and continue it in a new session.
- **Between stages** (a new chat, or the stage here is finished): §2 on, find the next stage and start it.

State lives in files. After a save, this chat can be closed or cleared.

## 1. Mid-work: save and continue
Applies when this chat holds anything a fresh session would need that isn't in a file yet. It works from any chat, including a stage's own session, and doesn't need the idea-to-code flow.

1. Write `product/session.md` per [session.md](session.md). If the project has `product/handoff.md`, also add lasting taste, rejected ideas and reasons there: `session.md` is replaced by the next save.
2. **Check it:** could someone who never saw this chat take the next step without asking the user anything already answered here? Fix what's missing.
3. Stage finished and approved by the user → mark it `done` in `handoff.md` and go to §2. Otherwise start the new session now, without asking: running `/next` was the go. Start it as in §4, always with `use_worktree: false` so it sees the same uncommitted files, and with this brief:
```
Continue work from an earlier chat.
Project: <absolute path of the current checkout>
Read product/session.md first, then only the files it points to that you need for the next step. If a detail is missing, search its Transcript instead of asking the user again.
<Skill set: Then invoke the <skill> skill and resume at "Where we are"; don't restart it.>
Tell the user in at most 3 lines where we are, then do the next step.
```
   Text after `/next` ("/next now prototype it") is what the new session should do: put it under Next step, and it wins over the stage order.
4. Tell the user what was saved in at most 3 lines, with the session link, so they can spot anything missing. Stop working here: two chats on the same files overwrite each other.

A new idea typed after `/next` in an otherwise empty chat isn't mid-work.

## 2. Between stages: read the state (cheaply)
You are the orchestrator here: you route, the stage skills do the work. Read `product/handoff.md` and nothing else in full, plus `product/session.md` if it exists: when its stage or task isn't finished, offer to continue that first, using the §1 brief. Never load the spec, diagrams, prototype or code here: that is the bloat this skill exists to avoid.

`B` = base branch: `dev` if it exists on origin, else the repo's default branch. For build state, `git fetch origin`, then list tasks from the base branch, since finished tasks land there by PR:
```bash
git show "origin/$B:build/tasks.json" | jq -r '(map({(.id): .passes}) | add) as $p | .[] | select(.passes | not) | select(all(.blockedBy[]?; $p[.])) | "\(.id)  \(.title)"'
gh pr list --state open --json number,title,headRefName
```
The first command prints the ready tasks: not passed, and every blocker passed. A ready task with an open PR, or with a session still running, is in flight, not ready.

No `handoff.md` but some of the files below exist → create it per [handoff.md](handoff.md), marking a stage `done` only if its files exist and the user confirms.

## 3. Pick the stage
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
- Before starting a build, check the base branch's last CI run: `gh run list --branch "$B" --limit 1 --json conclusion,url`. Failed → tell the user and offer to fix that first: a task built on a red base can't prove itself.
- Build one task at a time. Start two together only when the user asks for it, both are ready, and they touch different parts of the app. Never more than two.
- A loose research question at any stage → `/mattpocock-skills:research`, saved in `product/research/`. Relay its answer in a few lines.
- Nothing left → say it's shipped and list open PRs.

## 4. Confirm, then start
Tell the user in at most 4 lines: where the project is, the next stage, and anything under Open that blocks it. Ask for a go. Their yes covers that one stage (or the tasks you named), nothing after it.

**Discovery:** invoke `product-discovery` here. When it finishes, tell the user to `/clear` and run `/next`: the interview is on disk now and only costs tokens from here.

**First build only:** a worktree sees only what is committed and pushed. Check that `product/`, `CONTEXT.md`, `architecture/`, `prototype/` and `build/` are on `origin/$B` (`product/session.md` stays uncommitted). If not, or if there is no remote, say so and ask before committing or pushing.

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

## 5. When a stage reports back
- Check its files or PR exist; a report isn't proof. For a PR, run `~/.claude/skills/build-task/ci-gate <pr> --wait 0`: anything but `GREEN` isn't ready to merge, so say so. Then read `handoff.md` again.
- After a build, add whatever its report says belongs in `handoff.md`. You are its only writer during builds, so parallel tasks never conflict.
- Go to §3. Never mark a stage `done` that the user hasn't approved. Never merge a PR.
