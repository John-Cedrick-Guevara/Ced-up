# Commits

Commit like a professional history, so `git bisect` can find any step and any step can be reverted on its own.
- Make one commit per green TDD slice or logical step. Never one commit for the whole change, and never a broken commit.
- Refactors, renames and moves get their own commit before the behaviour change. So do dependency and schema changes.
- Use [Conventional Commits](https://www.conventionalcommits.org): `type(<slug>): imperative summary` (≤50 chars). Types: `feat`, `fix`, `refactor`, `test`, `chore`, `docs`, `perf`. Add a body saying *why* when it isn't obvious.
- Stage only what the commit is about (`git add <paths>`, not `-A`).
- The spec doc first (`docs(<slug>): spec`, by the orchestrator), then the acceptance tests alone: `test(<slug>): acceptance tests`. Review fixes are `fix(<slug>): <what>`.
- `git log --oneline <base>..` should read as the story of the PR.
