---
name: go
description: Front door for any work. Turns a rough prompt, or the brainstorm already in this chat, into a short brief, then starts the right route: a tiny fix done here, quick-build for a normal feature or fix, build-task for big or risky changes, next for a new app idea. Sets up a repo that has no agent rules yet. Use only when the user invokes /go, with or without text after it.
---

# Go

You turn what the user said into a brief and start one route. You don't plan or design: the route does that.

## 1. Gather
- **Text after `/go`** is the request. **No text** → the request is what this chat settled on. Both → the text wins where they differ.
- Nothing to act on → ask what they want and stop.
- Ideas the chat rejected are limits, not options.
- Look at the repo just enough to route: `AGENTS.md` or `CLAUDE.md`, and one or two searches for the area named. No deep investigation.

## 2. Brief
```
Request (user's words): <verbatim. From a brainstorm: the user's own messages that state the request, quoted>
Goal: <one sentence: who can do what after this>
Done when: <checks a person can see>
Proof: <how it's shown working in the real app>
Limits: <what the user ruled out or said to keep; or none>
Known: <facts from this chat, each with its source: user, path, URL; or none>
```
- Write only what the user said or you checked. A guess goes in a question, never in the brief.
- Never put a technical solution in Goal or Done when. If the user proposed one, it stays in Request.
- Ask only when the answer changes what gets built: at most 3 questions, in one message, each with your recommended answer. Otherwise don't ask.

## 3. Route
First match wins.

| The request | Route |
|---|---|
| A question, or "look into this" | Answer it here. No build |
| A new app or product | `next <brief>` |
| A task id from `build/tasks.json` (`T03`) | `quick-build T03`, no brief: the task is the brief |
| Several unrelated changes | List them, ask which goes first, route that one |
| Obvious cause, 1–2 files, no design decision, and none of the risky areas below | Tiny fix (§5) |
| Risky area: the change itself adds or alters sign-in, roles, payments, a migration of existing data, permanent deletion, or an API outsiders depend on. Only sitting near one doesn't count | `build-task <brief>` |
| Anything else | `quick-build <brief>` |

A route the user names always wins. Unsure between two → the lighter one, except in a risky area.

## 4. Start
1. Existing repo without `AGENTS.md` or `.agents/rules/`, or with `<cmd>` still in `AGENTS.md`, and the route is `quick-build` or `build-task` → offer setup first, per [setup.md](setup.md). If the user says no, carry on.
2. Show the brief and one line: the route and why. Don't wait for approval: the plan is the approval step, and the user can correct you there.
3. Invoke the route's skill with the whole brief as its args. From there its rules apply, not this file's.

## 5. Tiny fix
1. On the base branch → create `fix/<slug>` first. Uncommitted changes that aren't yours stay untouched.
2. Make the smallest change that fixes the cause. Bug → add or adjust the one test that would have caught it, if the repo has tests there.
3. Run the narrowest test, typecheck and lint that cover it. Then look at the real result: the page, the command output, the response.
4. Report what changed, the proof, and anything not checked. Commit or open a PR only when the user asks.

It touches a third file, needs a decision, enters a risky area, or a fix fails twice → stop, say why, and move it to `quick-build` with what you found under Known.

## Never
Skip a route's plan approval. Reword the user's request. Run two routes at once.
