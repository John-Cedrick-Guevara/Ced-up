# product/session.md

A save of one chat, so a fresh session can continue it. Written only when `/next` runs mid-work. Never commit it.

```md
# Session: <what we were doing>
Stage: <discovery | architecture | prototype | plan | build T03 | research | other> · Saved: <YYYY-MM-DD HH:MM>
Skill: <the skill to continue with, or none>
Transcript: <absolute path>

## Goal
<What the user is trying to get to, in their words.>

## Where we are
<What's finished, what's half done, and the exact point we stopped at.>

## Decided
- <decision>: <why>

## Found
- <fact that matters>: <source URL or file:line>

## Tried and dropped
- <option>: <why it lost>

## User said
- "<preference, correction or constraint, verbatim>"

## Files and links
- <path or URL>: <what it is>, <finished | half done | uncommitted>

## Open
- <unanswered question, including any you asked that the user hasn't answered>

## Next step
<The one thing to do first.>
```

Rules:
- Go through the whole chat from the top, not just the recent part. Early decisions and corrections are the ones that get lost.
- Keep conclusions, reasons, numbers and sources. Drop the path to them: tool output, page text, dead ends with no lesson.
- Already in a file? Point to it, don't copy it. Research findings worth keeping go to `product/research/<topic>.md`, with a pointer here.
- Mark guesses as guesses. Never record something as decided if the user didn't agree to it.
- No secrets, passwords or keys.
- As long as it needs to be, usually 40–120 lines. If the file already exists, keep what still applies and replace the rest.
- `Transcript` is the fallback for a missing detail: search it, never read it whole. Find it with `ls ~/.claude/projects/*/"$CLAUDE_CODE_SESSION_ID".jsonl`; leave the line out if there's no match.
