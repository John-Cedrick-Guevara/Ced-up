# Agent Guide

A library of Claude Code skills and agents. It is public: no private paths, client names or links to skills it doesn't ship.

## Where things go
- `skills/zero-to-one/`: stages from an idea to an app. `skills/maintain/`: changes to existing repos. `skills/shared/`: used by both.
- `agents/`: subagents that `build-task` and `quick-build` call.
- `templates/`: what `ced-up` copies into other projects. Its `AGENTS.md` is a template, not this file.
- `docs/how-it-works.md`: the detail. `README.md` stays short: what it is, which skill, install.

## Docs come first
- **Before planning or changing anything,** read the part of `docs/how-it-works.md` and the skill or agent it touches.
- **If a doc conflicts with the plan, the request or a skill, stop and raise it:** quote both sides, say which looks current and why, and ask which one wins. Never pick silently.
- **Update the docs in the same change.** A change that leaves the README, `docs/` or another skill wrong isn't done.

## Changing skills and agents
- `task-reviewer`, `verifier` and `build-task`'s `uac-check`, `ci-gate` and `references/` are shared with `quick-build`: check both skills.
- Agents pin `model` and use a `tools` allowlist where they can.
- Skill names are unique across groups, and skills refer to each other as `~/.claude/skills/<name>`, never by group folder.
- `~/.claude` may link to this checkout, so an edit here can be live at once. After moving a skill, relink it (README, Install).

## Checks
- `bash -n ced-up`, then run it in an empty temporary folder.
- `python3 -B skills/shared/review-pr/scripts/gate0.py --help` and `skills/zero-to-one/build-task/uac-check --help`, `skills/zero-to-one/build-task/ci-gate --help`
- Try a changed agent: copy it to a temporary project's `.claude/agents/` and run `claude -p --agent <name>`.
