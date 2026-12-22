---
name: prototyping
description: Build a polished, clickable prototype on a Claude Design canvas that behaves like the real app, covering every feature, journey, business rule and state in product/spec.md, in slices the user approves one at a time. Copy first, direction picked from low-fi artboards, built per module, unslopped pass by pass, then verified. Use when the user has a PRD/spec and wants screens, flows, a clickable prototype, or design explorations (widgets, notch/Dynamic Island, states).
---

# Prototyping

The bar: the user plays it on the canvas and it feels like the app, not a mockup ("Goldilocks quality": real enough to get honest reactions, no polish past that). This skill owns coverage, behavior, order and verification. Craft comes from `/unslop` (direction + passes) and the Design canvas's own `craft.md`; copy from taste-skill's copy layer.

Design skills, each in one slot (see §4–§6):
| Step | Skill | Job |
|---|---|---|
| §4 Direction | `ui-ux-pro-max` | Search only: style, palette and font-pair candidates. Never its `--persist` MASTER.md. |
| §5 Build | House defaults ([craft lessons](reference/craft-lessons.md)) | Tables, side panels/modals, skeletons, smooth motion from the first artboard. |
| §6 details pass | `better-ui` | Radius, shadows, icon stroke, optical alignment. |
| §6 motion pass | `emil-design-eng` | Easing, durations, press states, panel/modal enter-exit. |
| §6 motion pass, gestures only | `apple-design` | Drag, swipe, sheets, springs. Skip if the screen has no gestures. |

**Precedence when they disagree:** PREFERENCES.md > house defaults > craft lessons > emil/apple (motion) > better-ui (surfaces) > unslop > ui-ux-pro-max.

The output is **one Design canvas** (Artifact type "Design"). Read its instructions (they arrive when you create it) and its `artifact-type/reference/format.md` before the first artboard. Then read [architecture](reference/architecture.md) and [craft lessons](reference/craft-lessons.md). Read [verification](reference/verification.md) before every publish.

Order matters: each step fixes what the next one depends on. Don't skip ahead.

## 1. Inputs
- Read `product/handoff.md` first if it exists: the user's taste, rejected ideas and open questions.
- Read `product/spec.md`, `CONTEXT.md`, `architecture/*.mmd` if present. Glossary terms are UI labels.
- **Read the user's related work**: earlier apps, artifacts they link (`Artifact` action `read`; for a Design canvas read `project/canvas.json`, then the newest boards, and pull out visible text and script data), old prototypes. Adopt their flows; list what you adopt.
- **Conflicts:** the spec wins over a reference. Say so in one line.
- Ask only about gaps that change screens or behavior (`AskUserQuestion`, one round). Never invent business rules.

## 2. Inventory (coverage contract)
Show the user before designing:

| Screen | Journeys (J-xx) | FRs | Business rules (BR-xx) shown as | States |

- Every J-xx step lands on a screen; every FR-xx on at least one.
- **Every BR-xx becomes visible behavior**: "AI only on click" → every AI button carries an `AI · n call` badge and bumps a counter; "AI proposes, user approves" → every AI change is a card with Approve/Reject.
- States per screen: default, loading, empty, error, success, disabled, plus each entity lifecycle state. Plan how the user **reaches** each state by using the app (a filter that empties a table, one sample record that fails on purpose). No state-switcher widgets.
- Group screens into modules (each module = one interactive artboard, see architecture).
- This table is the breadboard: the whole flow in text before any pixels.

## 3. Copy first
Write `prototype/copy.md` before any layout: per screen the title, sub, nav labels, buttons, table headers, empty/error/success messages, and the sample-data names and numbers. Headline length decides type size and layout, so copy comes before both.
- Follow `/unslop` pass 4 (Copy) rules: plain, specific, no greetings, no hype, no `!`, changes say what they compare to, plausible sample data.
- Lint it: `node <taste-skill folder>/scripts/copy-lint.mjs prototype/copy.md --kind software`. Fix every FAIL; keep a WARN only with a reason. (Only the copy layer of taste-skill applies to app screens; see §8.)

## 4. Direction
1. For each reference image or link write **take** vs **ignore** (theme, components, card style, texture). Confirm in one message.
2. Create `prototype/PREFERENCES.md`: the user's rules, verbatim where possible. Append every new rule they give; save lasting ones to memory. Check every screen against it before publishing.
3. Write `/unslop`'s five direction lines (Product, Character, World, Moments, Signature) from the spec, not trends. A real brand or design system the user names wins.
4. Pull candidates with `ui-ux-pro-max` (from its skill folder): `python3 scripts/search.py "<product type + mood>" --domain style`, then `--domain color` and `--domain typography`, `-n 3` each. Pick one candidate set per direction artboard; drop anything that breaks the house defaults or craft lessons (e.g. its 16px body rule loses to ours).
5. Create the canvas (title = product name). On a page "Direction", draw **2–3 low-fi direction artboards of the hero screen**, each a nameable axis ("Dense data-first" vs "Calm editorial"), same copy from §3. Tradeoffs go in the reply, not on the artboards. The user picks; a settled direction stays settled.
6. Record the pick as tokens (ramp, accent, type pairing, radius scale) in `prototype/PREFERENCES.md`. Every artboard uses exactly these.

## 5. Build in slices
- **Slice 1 = the hero module**: main dashboard + navigation, interactive. Get approval on it before anything else.
- Then the spec's build order, one module (or one user request) per slice: build → polish (§6) → verify → publish to the same canvas → report in a few lines → take feedback.
- Build with the **house defaults** in [craft lessons](reference/craft-lessons.md) from the start: lists are tables, detail opens in a side panel or modal, loading shows skeletons. Don't leave them for polish.
- Sample data: realistic, in the product's language. Never fabricate the user's real facts; where real content isn't available (a file preview) say so in the UI.

## 6. Polish each slice: `/unslop`
Run unslop on the slice you just built, in its order:
1. **Audit** against unslop's `references/signs.md`, one line per sign with where it lives.
2. **Passes in order**, each across the whole module: spacing → color → icons → copy → type → layout → details → visuals → motion. Values from its `references/tokens.md`. Copy was settled in §3, so its pass only fixes drift.
   - **details** pass: run `/better-ui` on the module (radius = inner + padding, layered shadows over depth borders, icon stroke tracks text weight).
   - **motion** pass: run `/emil-design-eng` for every transition (panels, modals, popovers, press, skeleton → content). If the module has drag, swipe or sheets, also `/apple-design` for those interactions only.
3. **Checklist** at the end of unslop's SKILL.md, including the template check (swap the product name: does it still fit? push the signature harder).
The direction from §4 replaces unslop's own direction step; don't re-ask the user. PREFERENCES.md overrides unslop.

## 7. Publish and take feedback
- Publish every slice to the **same canvas `url`**, only the files you changed.
- Link the user to the module: `<url>#play-<path>` to play, `#artboard-<path>` to view.
- After each round read comments (`ArtifactComments` action `read`). They are the next slice's requests. Threads not sent to Claude can't be resolved: tell the user which stay open.
- Report: link, what changed, what you verified and what you didn't, open spec conflicts.

- When the user approves the last slice: put the canvas URL at the top of `prototype/PREFERENCES.md`, and update `product/handoff.md`, if it exists, per `~/.claude/skills/next/handoff.md`.

## 8. Marketing / landing page (only if the spec has one)
taste-skill (`design-taste-frontend`) is built for company websites, not app UI. Use it only for a landing artboard: read its `references/copy.md`, `copy-voice.md`, `layout-v4.md`, `sections.md` and follow its house rules. Its kit, deal scripts and gate run on a local `index.html`, not on a canvas artboard: skip them, or, if the user wants the production landing page, build it outside the canvas with taste-skill's full run.

## 9. Side explorations
Widgets, notch / Dynamic Island, onboarding variants, alternate looks: a separate canvas page per family, one artboard per state, same tokens. Rationale in the reply. Note platform limits (Dynamic Island is iPhone-only; the Mac equivalent is a custom notch window).

## Scope
Prototype only. Not production code, real backends, or implementation planning.
