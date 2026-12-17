# PR format

## Title
`feat(<slug>): <what this PR does>` or `fix(<slug>): <what this PR does>` (Conventional Commits, imperative, ≤72 chars). Example: `feat(invite-replay): replay idempotent invite requests`. The repo's own convention wins.

## Body
Write it to the path the orchestrator gives (untracked). Keep it concise. Every section is required; write `- none` if a section is empty. If the repo has a PR template, fill it with the same content and keep User acceptance and Evidence even if the template lacks them. Why = the spec's Feature goal, Root cause (fix) and Decision, in 1–3 lines; link the spec for the rest.

**User acceptance and Evidence are generated, not typed.** Start both from `uac-check <plan> --skeleton`. It prints one checklist item and one Evidence row per criterion, each with its ID and the exact source text. Fill in only the steps, what to see, how it was checked and the result. Never edit the quoted criterion, and never add or drop an ID. `uac-check <plan> <body>` must print `OK` before review.

```markdown
Issue: #<N>   (omit if none)
Spec: <docs/features|fixes/<slug>/<slug>-spec.md>

<1–3 sentences: what a user can now do>

## Why
<the spec's goal / root cause and decision, 1–3 lines; the spec has the rest>

## User acceptance
- [ ] AC-1 "<criterion, exactly as uac-check printed it>" → <steps a human follows: URL, click path, command> → <what they should see>

## Evidence
| Criterion | How checked | Result |
|---|---|---|
| AC-1 "<criterion, exactly as uac-check printed it>" | <command / browser step> | <output excerpt or screenshot> |

Suite: <command> → <N passed>. Typecheck/lint: clean.

## Rollout
- <ordered steps: migrations, env vars, flags, config; or "Standard deploy, nothing extra">
- Confirm live: <URL / query / log line that proves it works in prod>

## Rollback
- <how to undo: revert this PR; down migration / flag off / data cleanup>
- <irreversible parts and what makes them safe (expand → contract), or "Revert only">

## Not verified
- <checks that couldn't run or ran only against stubs>

## Review
<rounds>, task-reviewer (sonnet). Follow-ups:
- <from the last review>
```

`Issue: #<N>` is the first line when the change has an issue (build-task §2.4).
