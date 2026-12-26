# How it works

The detail behind the [README](../README.md): what each skill reads and writes, how a change is built and reviewed, and where the ideas come from.

## Skills

### Zero to one: idea → app

| Skill | Does | Reads | Writes |
|---|---|---|---|
| `product-discovery` | Grills you like a product manager until every decision is made | your idea | `product/spec.md`, `CONTEXT.md`, `product/handoff.md`, `product/research/` |
| `architecture-design` | Designs the system as container-box diagrams, a flowchart per core feature and decisions, with every requirement mapped to an owner | spec, glossary | `architecture/*.mmd` + `decisions.md` (agent context), architecture page (Claude Artifact) |
| `prototyping` | Builds a clickable prototype on one Claude Design canvas that feels like the app: a coverage table first (every journey, FR and business rule on a screen, every state reachable by using the app), copy before layout, direction picked from 2–3 low-fi options, then one module per approved slice (hero first), each unslopped pass by pass and verified. Optional landing page (taste-skill) and side explorations (widgets, notch / Dynamic Island) | spec, glossary, architecture, your earlier work | Design canvas (Artifact), `prototype/copy.md`, `prototype/PREFERENCES.md` |
| `build-plan` | Splits the build into a few milestones (about 8 acceptance criteria each, one PR each), with the small slices as `steps` inside. You approve the list once; a task then builds without asking again unless something is unclear. Each has acceptance criteria, pass/fail checks and pointers to its architecture item and design screen | spec, architecture, prototype | `build/tasks.json`, `build/progress.md` |
| `build-task` | Multi-agent build of one change from a plain prompt: planner → you approve → builder → reviewer (up to 3 rounds) → PR. One prompt = one PR. `/build-task <what you want>` (name a task, e.g. "build T03", to build from `build/tasks.json`) | your prompt, the repo | plan, commits, PR |

### Maintain: changes to an existing repo

| Skill | Does | Reads | Writes |
|---|---|---|---|
| `quick-build` | Single-agent `build-task`: one session plans (you approve), then a fresh one commits the spec, writes acceptance tests then TDD, and gathers evidence and the PR body. At 150K tokens it saves progress and continues in a new session. `verifier` runs the suites and `task-reviewer` reviews (up to 3 rounds). Same gates, fewer tokens as long as sessions stay short. `/quick-build <what you want>` | your prompt, the repo | plan, commits, PR |

### Shared

| Skill | Does | Reads | Writes |
|---|---|---|---|
| `go` | Front door: turns a rough prompt or a finished brainstorm into a brief (your words kept verbatim, goal, done when, proof, limits, known facts), then starts one route: tiny fix, `quick-build`, `build-task` or `next`. Offers to set up a repo with no agent rules | your prompt or this chat | a brief, the setup PR, tiny fixes |
| `next` | Moves work to a fresh session: saves a long chat and continues it, or finds and starts the next stage | this chat, `product/handoff.md`, `build/tasks.json` | `product/session.md`, `product/handoff.md` |
| `review-pr` | Reviews a PR or local branch: Gate 0 checks the spec is gradable, then six passes of rule cards (acceptance, logic, stress, security, data integrity, deployment), each PASS/FAIL with `file:line` evidence. Drafts one PR comment with a status and posts it once you OK it. Add a repo's own rule cards under `.claude/skills/review-pr/references/` | the PR, its spec or User acceptance checklist | PR comment |

## Fresh session, same context: `/next`

**Chat getting long?** Run `/next` in it. It saves what the chat knows to `product/session.md` (goal, decisions, findings with sources, what you said, what's half done, the next step) and opens a new session that continues from there. It passes conclusions, not the whole conversation, so the new chat starts small; the old transcript is linked for looking up a missing detail. `/next now prototype it` also tells the new session what to do.

**Between stages?** Run `/next` with an idea, and again whenever you want to move on. It reads the project's files, says what stage is next and, on your go, starts that stage in its own fresh session with a brief. Discovery is the exception: it interviews you in the same chat.

- **Files are the memory.** `product/handoff.md` carries what the spec misses: your taste, rejected ideas, reasons, open questions and stage status. `/clear` whenever you like; `/next` picks up from the files.
- **Why not a subagent per stage?** Subagents can't ask you questions, and discovery, design and planning are mostly questions. Subagents are used where they fit: research and review.

## How a change is built

`/build-task` is the switch, typed by you or picked by `/go` for risky changes: plain prompts stay single-agent. The main session only orchestrates; each agent starts with a fresh context and gets paths, never the orchestrator's opinion.

```
/build-task <what you want>
  → task-planner  (Opus, read-only)   prompt → plan: approach, touchpoints file:line, AC/MNB criteria, tests, verify  ✋ you approve (already done for an approved roadmap task)
  → own worktree / Paseo workspace, plan committed as docs/{features,fixes}/<slug>/<slug>-spec.md
  → task-builder  (Opus)              acceptance tests first (one per criterion, committed alone) → TDD at the plan's seams
                                      → lint hook → evidence → PR body (uac-check OK)
  → task-reviewer (Sonnet, read-only) uac-check, acceptance tests untouched, runs verify + e2e + every UAC step itself,
                                      /review-pr (6 passes + rules) → APPROVED | CHANGES → builder (max 3 rounds)
  → orchestrator opens the PR, posts the review-pr report, waits for CI (ci-gate: only GREEN is ready)                                                      ✋ senior merges
```

- Agents live in [`agents/`](../agents/): [`task-planner`](../agents/task-planner.md), [`task-builder`](../agents/task-builder.md), [`task-reviewer`](../agents/task-reviewer.md) (shared with `quick-build`), and [`verifier`](../agents/verifier.md) (Haiku), which runs test and lint commands for `quick-build` and returns only failures. The approved plan is committed as `docs/features/<slug>/<slug>-spec.md` or `docs/fixes/<slug>/<slug>-spec.md`: about a page of context (goal, root cause, decision and rejected options, touchpoints, AC/MNB, risks, test plan, verify, rollout, rollback, out of scope) for whoever edits that code next. It's the spec `review-pr`'s Gate 0 finds from the `feat/`/`fix/` branch. The builder keeps it true to the code but can't change its criteria. Working files (PR body, reviews) live in `<git-common-dir>/build-task/<slug>/`, shared across worktrees and never committed.
- The planner treats your prompt's assumptions as hypotheses to check against the code: root cause with `file:line` for a fix, the existing pattern to copy for a feature, non-goals, rabbit holes, rollout and rollback.
- [`ci-gate`](../skills/zero-to-one/build-task/ci-gate) waits for the PR's checks and tells a failed test from CI that never ran (billing, no runner, merge conflict). Anything but `GREEN` is reported and commented on the PR as not ready to merge. It can't stop someone from pressing merge: for that, make the checks required in GitHub where the plan allows it.
- After two failed fixes, or three review rounds with blockers left, it stops and asks instead of looping.

## The review

The agent that wrote the code never reviews it or rules on the verdict. `task-reviewer` runs on a different model than the builder, with Edit and Write switched off, and the orchestrator checks the tree afterwards: if the reviewer changed anything, it is reset and the run stops.

Its spec is the PR body's User acceptance checklist. The builder generates it with [`uac-check`](../skills/zero-to-one/build-task/uac-check) `<plan> --skeleton`: one item and one Evidence row per criterion, with a fixed ID (`AC-i` = the spec doc's Acceptance criteria, `MNB-i` = its Must not break) and the exact source text. The builder only fills in steps and results. The reviewer runs `uac-check` on the body, and any missing, reworded or unevidenced criterion blocks. The reviewer checks the spec's criteria and the acceptance tests weren't changed and the doc still matches the code, runs the verify commands and every User acceptance step itself rather than trusting the Evidence table, then runs `/review-pr` on the local branch (Gate 0 on the PR body, the six passes, plus the `.agents/rules/` that apply). It returns CHANGES on a uac-check FAIL, a touched acceptance test, a failing verify or acceptance step, or review-pr's ❌ needs changes. 🟡 notes become follow-ups, and the final report is posted on the PR.

## Commits and PRs

- **Commits:** one per green TDD step or logical change, never one per task. Refactors, renames, dependency and schema changes get their own commit first. [Conventional Commits](https://www.conventionalcommits.org) (`feat(<slug>): …`, `fix(<slug>): …`); PR titles use the same form; the first commits are `docs(<slug>): spec`, then `test(<slug>): acceptance tests`.
- **PR body:** What · Why (the plan's goal and decision) · User acceptance (checklist a human follows) · Evidence (criterion → how checked → result, one row per checklist item) · Rollout (ordered steps, how to confirm it's live) · Rollback (how to undo, what can't be undone and why it's safe) · Not verified · Review (rounds, reviewer model, follow-ups).

## Project templates (`templates/`)

`ced-up` copies these into a project (`build-plan` also does it in task 01):

```
AGENTS.md          index of commands, rules and docs, plus the docs-first rule
CLAUDE.md          @AGENTS.md
rules/             coding standards, installed as .agents/rules/
```

Rules are not auto-loaded, so planning sessions stay lean. `task-builder` and `task-reviewer` read them.

| Rule | Covers | Read |
|---|---|---|
| `engineering-principles.md` | single source of truth, simplest solution, root-cause fixes, idempotency, config in env | every build |
| `code-quality.md` | deep modules, separation of concerns, boundary validation, naming, error handling | every build |
| `documentation.md` | ADRs, why-comments, protecting intentional code, `CONTEXT.md` | every build |
| `security.md` | OWASP Top 10:2025 and API Top 10: access control, input, secrets, rate limits, fail closed | server, auth, data tasks |
| `performance.md` | Core Web Vitals, loading states, background jobs, timeouts, N+1, pagination, caching | UI, query, endpoint tasks |

Four layers keep code standards (rules nobody checks aren't rules):
- **Rules:** read before Claude writes.
- **Lint and typecheck hook:** runs after every edit and sends errors back to Claude.
- **CI:** tests, secret scan and dependency advisories as required checks. `build-task` asks before going on if the hook or CI is missing.
- **Review:** the separate reviewer checks the diff against the rules that apply. Security violations block; the rest become follow-ups.

## Credits

Discovery order: problem → research → outcome → no-gos → solution → detail → pre-mortem. Draws on Amazon's [Working Backwards](https://coda.io/@colin-bryar/working-backwards-how-write-an-amazon-pr-faq) (headline first, input vs output metrics), Teresa Torres' [opportunity solution trees](https://www.producttalk.org/opportunity-solution-trees/) (outcome before solutions), Shape Up (no-gos), Cagan's four risks, and Christensen's jobs to be done.

The build skills follow published practice:
- Anthropic, [Effective harnesses for long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents): JSON feature list, progress log, one feature per session.
- [Claude Code best practices](https://code.claude.com/docs/en/best-practices): pass/fail verification, evidence over claims, separate writer and reviewer.
- Matt Pocock: tracer-bullet slices, TDD at agreed seams, two-axis code review.
- Orchestrator–worker subagents with fixed briefs and clear boundaries: Anthropic, [How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system). Tests and code stay in one agent because tightly coupled work suffers when split ([Cognition, Don't build multi-agents](https://cognition.ai/blog/dont-build-multi-agents)); acceptance tests first is double-loop TDD (Freeman & Pryce, *Growing Object-Oriented Software*).
- Author never reviews own work: Google [eng-practices](https://google.github.io/eng-practices/review/); models favour their own output ([Panickssery et al., 2024](https://arxiv.org/abs/2404.13076)) and can't reliably self-correct without outside feedback ([Huang et al., 2023](https://arxiv.org/abs/2310.01798)).
- Small, focused commits and [Conventional Commits](https://www.conventionalcommits.org); PRs that state rollout and rollback; expand → contract for irreversible changes.
- Prototyping order: Basecamp [Shape Up](https://basecamp.com/shapeup/1.3-chapter-04) (breadboard before pixels), Knapp's *Sprint* ("Goldilocks quality"), unslop's pass order (spacing → … → motion), copy before layout (unslop, taste-skill).
- Lauren Tan ([pstack](https://www.theneuron.ai/explainer-articles/pstack-explained-lauren-tans-system-for-trustworthy-ai-agents/)): verification as infrastructure, built first; a good codebase is good context.

The rules draw on [OWASP Top 10:2025](https://top10.owasp.org/2025), [OWASP API Security Top 10](https://api-security.owasp.org/editions/2023/en/0x11-t10), [web.dev Web Vitals](https://web.dev/articles/vitals), [Use The Index, Luke](https://use-the-index-luke.com/no-offset), the [Google SRE book](https://sre.google/sre-book/addressing-cascading-failures/), [Google eng-practices](https://google.github.io/eng-practices/review/reviewer/looking-for.html), [12factor](https://12factor.net/config), [Nygard's ADRs](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions), and Ousterhout's *A Philosophy of Software Design*.
