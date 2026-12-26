# Set up a repo

Gives an existing repo its agent rules, with the blanks filled in. New apps don't need this: `build-plan` task 01 does it.

**Ask first**, in one question: "This repo has no agent rules. Set it up first? I'll add AGENTS.md, CLAUDE.md, coding rules and a lint hook as a small PR." In a client's or employer's repo, say that these files will be visible to their team.

On a yes:
1. Work on a new branch `chore/agent-setup` from the base branch, in its own worktree.
2. Run `"$(dirname "$(readlink -f ~/.claude/skills/go/SKILL.md)")/../../../ced-up" --rules`. It never overwrites a file.
3. An `AGENTS.md` or `CLAUDE.md` that was already there → keep everything in it, add only the missing sections, and show the user anything that conflicts.
4. Fill in every `<cmd>` in `AGENTS.md` from what the repo really uses (`package.json` scripts, `Makefile`, `pyproject.toml`, CI files). Run each test, typecheck and lint command once. One that doesn't exist → write `none`; one that fails → keep it and tell the user.
5. Under Project docs, delete lines for files this repo doesn't have.
6. Add a `PostToolUse` hook (matcher `Edit|Write`) to `.claude/settings.json`, merged into what's there, that runs lint and typecheck on the edited file and exits 2 with the errors. No linter or typechecker → skip it and say so; don't install one.
7. Test the hook: a deliberate error in a scratch file must be reported. Delete the scratch file.
8. Commit as `chore: add agent rules`. Has a remote → push and open a PR. Give the user the link: builds start from the pushed base branch, so the rules apply once it's merged. No remote → tell the user which branch to merge.
9. Ask whether to wait for the merge or start the request now without the rules.
