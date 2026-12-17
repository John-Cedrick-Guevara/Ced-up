# product/spec.md Template

Two parts: a one-page summary a human reads in two minutes, then the detail agents build from. Adapt to the product. Drop detail sections that don't apply; never leave them empty. Use terms exactly as defined in `CONTEXT.md`.

```md
# <Product / Feature Name>

> Status: draft | confirmed · Updated: <date>

## Summary (one page)

**Headline.** <One sentence a customer would share: who gets what benefit.>

**Vision.** <What is true for the user in 1–2 years if this works.>

**Problem.** <Who, when, how often, what it costs them today.>
Job: When <situation>, I want <motivation>, so I can <outcome>.

**For.** <Primary segment.> **Not for.** <Who we ignore on purpose.>

**Why now / why us.** <One line each.>

**Success.**
| Type | Metric | Baseline | Target | By | Measured by |
| North star | | | | | |
| Input | | | | | |
| Guardrail | must not regress | | | | |

**Kill criteria.** <If X by <date>, stop or pivot.>

**No-gos.** <3–5 things we will not build.>

**Biggest risk.** <The assumption that kills this if wrong, and how we test it.>

---

## Problem and Evidence
Workarounds and their cost. Evidence graded (opinion / intent / behavior / commitment), with sources.

## Market
| Alternative | What users do with it | Why it falls short | Source |

## Users and Roles
| Role | Goal | Can | Cannot |

## Solution
Chosen solution and how it moves the north star. Rejected alternatives and why. Differentiation.

## Domain
Entities with lifecycle states, e.g. `Order: draft → placed → fulfilled | cancelled`.
Business rules: BR-01 …

## Core Journeys
### J-01 <name>
| Step | Actor | Action | Outcome | Edge / failure |

## Functional Requirements
| ID | Requirement | Journey | Metric it serves | Status (validated / assumed) |

## Quality Targets
| ID | Scenario (stimulus → measurable response) | Why |
| QA-01 | 500 concurrent editors; a save is visible to others in under 2s | Live collaboration is the core value |

## Constraints
Team, budget, deadline, platforms, compliance, required integrations.

## Decisions
- **D-01** <decision>. Why: <one line>. Rejected: <option, why not>.

## Assumptions and Risks
| ID | Assumption / risk | Type (value / viability / usability / feasibility) | Evidence | Test or mitigation |

## Open Questions
Must be empty to finish discovery.
```
