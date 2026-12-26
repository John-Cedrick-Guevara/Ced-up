# CI gate

A PR is ready only when its checks ran and passed. GitHub doesn't block merges on every plan, so this step does the checking and says it plainly.

Run in the background, since it can wait 20 minutes: `~/.claude/skills/build-task/ci-gate <pr> --head "$(git rev-parse HEAD)"`. Act on its last line:

| Result | Do |
|---|---|
| `GREEN` | The PR is ready. |
| `FAILED` | Read the log (`gh run view --job <id> --log-failed`; the id ends the check's link). Fix the cause, commit, push, run the gate again. At most 2 fixes. Never skip, delete or loosen a check or a test to get green. A fix that changes app code gets one more review round. |
| `BLOCKED` | CI never ran, so nothing is proven and code can't fix it. Give the user the reason it printed (for billing: the account's Billing & plans page). |
| `NO CHECKS` | With a merge conflict: merge the base branch in, resolve, push, run the gate again. Otherwise the repo has no CI for PRs: say so. |
| `PENDING`, `ERROR` | Say which, and give the command to run again. |

Anything but `GREEN` at the end:
- Start the report with `NOT READY TO MERGE: <result and reason>`.
- Post that line as a PR comment, so whoever merges sees it. When a later run is `GREEN`, comment `CI is green, ready to merge.`
- Local test results don't replace CI. Name them as what they are.
