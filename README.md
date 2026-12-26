# Ced-up

Claude Code skills and agents for taking a product from idea to shipped code, and for shipping any fix or feature as a reviewed PR. Each skill reads the files the previous one wrote, so the chain runs without re-explaining context.

**[See how every skill flows →](https://claude.ai/artifact/Q45sskU3SLhQdtivH8fqCw)** (flowcharts for each skill, the review and the PR format)

```
product-discovery → architecture-design → prototyping → build-plan → build-task  →  review-pr
   spec + glossary     C4 diagram page      clickable app   task roadmap   prompt → PR     approve → senior
```

## Which skill to use

| You have | Run | You get |
|---|---|---|
| Any request, or a brainstorm that is ready | `/go <rough prompt>` or just `/go` | A brief, then the right skill below, or a tiny fix done on the spot |
| **Zero to one** | | |
| An idea, no code yet | `/next <your idea>` | Every stage in order, each in its own session |
| An idea, and you only want the spec | `/product-discovery` | `product/spec.md` |
| A spec, no design | `/prototyping` | A clickable prototype on a Claude Design canvas |
| A spec and an architecture | `/build-plan` | `build/tasks.json`, then `/build-task build T01` per task |
| **Maintain** | | |
| An existing repo and a change to make | `/quick-build add rate limiting to /login` | A plan to approve, then tests, code and a reviewed PR |
| **Any time** | | |
| An open PR | `/review-pr 42` | A graded review, posted once you OK it |
| A chat that got long | `/next` | A fresh session that continues from here |

## Layout

```
skills/
  zero-to-one/   product-discovery, architecture-design, prototyping, build-plan, build-task
  maintain/      quick-build
  shared/        go, next, review-pr
agents/          the helpers build-task and quick-build call
templates/       AGENTS.md, CLAUDE.md and coding rules for your projects
docs/            how it all works
ced-up           copies all of it into a project
```

[How it works](docs/how-it-works.md) covers each skill in detail, the review, commits and PRs, the rules, and credits.

## Requirements

- [Claude Code](https://claude.com/claude-code), with claude.ai Artifacts for the architecture and prototype pages.
- [mattpocock/skills](https://github.com/mattpocock/skills): `grilling`, `domain-modeling`, `research`, `tdd`, `code-review`.
- [unslop](https://github.com/heydamir/unslop) (`claude plugin install unslop --marketplace heydamir/unslop`): prototype direction and polish passes.
- [taste-skill](https://github.com/Leonxlnx/taste-skill) (`/plugin marketplace add Leonxlnx/taste-skill`, then `/plugin install taste-skill@taste-skill`): copy lint, and landing pages.
- Node.js, plus `gh` (logged in), `jq` and `python3` for the build.

## Install

```sh
git clone https://github.com/John-Cedrick-Guevara/Ced-up ~/Ced-up
mkdir -p ~/.claude/skills ~/.claude/agents ~/.local/bin
for s in ~/Ced-up/skills/*/*/; do ln -sfn "${s%/}" ~/.claude/skills/; done
for a in ~/Ced-up/agents/*.md; do ln -sf "$a" ~/.claude/agents/; done
ln -sf ~/Ced-up/ced-up ~/.local/bin/   # ~/.local/bin must be on your PATH
```

**Updating:** run `git -C ~/Ced-up pull`, then the last four lines again. Skills moved from `zero-to-one/` to `skills/`, so links made before that are broken until you do.

If `ced-up` is "command not found", add `export PATH="$HOME/.local/bin:$PATH"` to your `~/.zshrc` or `~/.bashrc` and open a new terminal.

## Set up a project

Run this in the project's root:

```sh
ced-up
```

`ced-up --rules` adds only `AGENTS.md`, `CLAUDE.md` and `.agents/rules/`; `/go` offers that for a repo without them and fills in the commands.

Without the flag it copies `AGENTS.md`, `CLAUDE.md` and `.agents/rules/`, plus the skills and agents into `.claude/`. Existing files are never overwritten, so to update one, delete it and run `ced-up` again. Commit what it adds: agents working in their own worktree only see committed files. Your own `~/.claude/skills` take precedence over a project's copy of the same skill.
