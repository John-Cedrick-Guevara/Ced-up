---
name: product-discovery
description: Act as a professional product manager to turn raw ideas, problems, or feature requests into a validated product spec that architecture-design and prototyping consume directly. Grills the user exhaustively until no decision is left open. Use when the user has a new idea, app, or feature and needs to decide whether and what to build.
---

# Product Discovery

Turn a raw idea into `product/spec.md` (clear vision, measurable success, buildable detail) plus a root `CONTEXT.md` glossary. Downstream skills read these instead of guessing. Product only: no architecture, stack, or code.

## Principles
- **Outcome before solution.** Decide what success looks like before deciding what to build (Torres: outcome at the root; Amazon: work backwards from the customer).
- The problem comes before the solution. The user's solution is a hypothesis.
- Facts are your job (files, web research, cited); decisions are the user's.
- Never fabricate demand or validation. Do not force a positive conclusion: reshape, postpone, or kill when justified.
- **Exhaustive:** nothing gets built on an open question.

## Workflow
Each phase is a `/grilling` round on its checklist below, with the product rules. Close a phase before the next; later phases may reopen earlier ones. Keep `CONTEXT.md` current with `/domain-modeling` as terms settle.

1. **Intake.** Read the idea and any existing `product/handoff.md`, `product/spec.md` or `CONTEXT.md`. Restate it in one line. Create `product/handoff.md` if it's missing (format: `~/.claude/skills/next/handoff.md`) and keep it current: taste, rejected ideas and reasons get lost first.
2. **Problem.** Grill problem and users. No solutions yet.
3. **Research.** Run it through `/mattpocock-skills:research` so the pages stay out of this chat: findings go to `product/research/<topic>.md`, and only a summary of 10 lines or fewer with the file path comes back. Now that the problem is known: competitors, substitutes, current workarounds, why they fall short. Cite sources; mark gaps. Feed findings back into the problem.
4. **Vision and outcomes.** Write the press-release headline and vision. Set the north-star metric, input metrics, guardrails and kill criteria, each with baseline, target and date.
5. **No-gos.** 3–5 things we will not build.
6. **Solution.** At least two options, chosen one, rejected ones with why. Each must move the north star.
7. **Detail.** Roles, domain, journeys, requirements, quality targets, constraints.
8. **Pre-mortem and risks.** "It's 6 months after launch and it failed. Why?" Check value, viability, usability, feasibility. Each answer becomes a risk, an assumption with a test, or a new question.
9. **Write and read back.** Fill [spec-template.md](spec-template.md). Show the one-page summary; the user confirms it states their vision before finishing.

## Grill checklist
Every branch must be answered or explicitly ruled out:
- **Problem:** who, when, how often, severity, current workaround, cost of doing nothing. Job to be done: "When <situation>, I want <motivation>, so I can <outcome>."
- **Users:** primary segment (one), buyer vs user, what triggers switching.
- **Vision:** headline a customer would share; what's true for them in 1–2 years.
- **Bet:** why now, why us, differentiation, business model.
- **Success:** one north-star metric (customer value, not vanity), 2–4 input metrics the team moves directly, guardrails that must not regress, kill criteria (the result that means stop or pivot). Each: baseline, target, date, how measured.
- **No-gos:** what we will not build, and why.
- **Roles & permissions:** who sees and does what.
- **Domain:** entities, lifecycle states, business rules.
- **Journeys:** step by step, with the edge and failure path at each step.
- **Quality targets:** measurable, in product terms. Example: "500 concurrent editors; a save is visible to others in under 2s."
- **Constraints:** team, budget, deadline, platforms, compliance, required integrations.

## Product grilling rules (on top of `/grilling`)
- Ask about past behavior, not hypotheticals: "When did this last happen? What did you do?"
- Grade evidence: opinion < intent < past behavior < commitment. Opinion never counts as validation.
- A metric without baseline, target and date is a wish; ask until it has all three or is marked assumed.
- Before a decision locks, name its weakest assumption and argue the opposite once.
- Probe with concrete edge-case scenarios.

## Done when
- The one-page summary fits on a screen and the user confirmed it.
- Every metric has baseline, target, date and measurement; kill criteria exist.
- Every requirement has an ID (`FR-xx`, `QA-xx`, `BR-xx`, `J-xx`) traced to a journey, and its status is validated or assumed. **Open Questions** is empty.
- Every domain term in the spec is defined in `CONTEXT.md`.

- `product/handoff.md` marks discovery `done` and holds what the spec doesn't.

Stop there. Do not proceed into architecture, planning, or code. Tell the user to `/clear`, then `/next`.
