# Prototype architecture (Design canvas)

## Canvas layout
Local working copy: `prototype/canvas/project/` (this is the canvas `root`'s `project/`). Publish with `root: prototype/canvas`.

| Page | Artboards | Entry |
|---|---|---|
| Direction | 2–3 low-fi hero options | static |
| App | one artboard per **module** (`Main.dc.html` = hero module, `Billing.dc.html`, …) | `expand: "fill"`, `is_interactive: true`, `w` 1440, `h` = its height at 1440 |
| States | static boards for states that are slow to reach by playing (optional) | static |
| Explorations | widgets, notch, variants | fixed size (phone 390×844) |

`launch`: `{"view":"focused","file":"Main.dc.html"}` once slice 1 is approved.

## One module = one interactive artboard
- Each artboard keeps its own `state`, so a flow that shares state (list → detail → approve → list updates) lives in **one** artboard: `state.view` picks the screen, `renderVals()` returns one flag per screen, each screen sits in `<sc-if>`.
- Moving **between modules** uses the side rail: `<a href="Billing.dc.html">` styled as the nav item (never a `<button>` inside it). State resets on that hop; say so in the report if a rule spans modules.
- **One seed dataset**: all sample entities live in `project/data.json` (keys like `DL-14`, `PR-07`). Each module fetches it in `componentDidMount` and keeps its own mutable copy in `state`. Never retype the same record in two artboards.
- **Derive, don't type numbers**: counts, totals, nav badges come from `renderVals()` over state. Hard-coded numbers drift.
- Every action is a handler from `renderVals()` that calls `setState`; the screen re-renders from state, so every list, badge and card agrees.
- Each entity has one detail renderer reused by every list that shows it.

## Format rules that bite (from the canvas `format.md`)
- `{{hole}}` is a lookup, never an expression. Compute in `renderVals()`.
- All UI is `<x-dc>` markup: `<sc-for>`, `<sc-if>`, `onClick="{{ fn }}"`. Never `innerHTML` or script-built DOM.
- Per-item handlers: attach in `renderVals()` (`items.map(x => ({...x, open: () => this.setState({sel: x.id})}))`).
- Shared chrome (side rail, top bar) as a `<dc-import name="Rail">` child, passed `active="billing"`, so one edit updates every module.
- Layout with flex/grid + `gap`. Page grids: `repeat(auto-fit, minmax(min(<min>px, 100%), 1fr))`. Side rail + content: `flex-wrap: wrap` row, content `flex: 999 1 560px; min-width: 0`.
- Tokens: inline styles use the PREFERENCES.md values; one accent or density lever may be a `data-props` tweak. Copy is literal markup, never a prop.
- Icons: inline stroke SVG, one set, one weight. Never emoji.

## Navigation
- Side rail: modules, counts that need attention (accent only for missed/overdue), a status block, theme toggle at the foot.
- A module with more than 3 screens gets a sub-nav under its rail item (in-artboard `state.view` switches).
- Top bar: global search, primary "New" as a small dropdown, the AI entry point.
- Page header = banner: title, one-line sub, live status pills derived from state, actions on the right.

## Choosing the surface for an interaction
| Content | Surface |
|---|---|
| Edit one field of a row | inline in the table |
| 2–6 quick choices (New…) | dropdown anchored to the button |
| Rich detail: sections, history, preview, a 5+ field form | right side panel |
| A task with its own workflow (log a trade, read a draft and decide, chat) | its own screen or split pane |
| Destructive or irreversible | in-page confirm step |

A side panel with two lines in it is wrong: put it on the screen. Lists are tables (filters as a segmented control, row click opens detail, actions in the last column).

## States you reach by using it
- Loading: AI and sync buttons swap to an inline spinner + "Reading…" for ~1–1.5 s (`setTimeout` → `setState`), then the result lands.
- Empty: filters that can match nothing show a designed empty row with the next action.
- Error: one sample record fails on purpose.
- Lifecycle: every entity state appears in `data.json` at least once.

## Business rules as behavior
- AI on click only → `AI · n call` badge, counter in state bumps after the result.
- Human approval → Proposal cards with Approve/Reject wherever AI suggests a change, all calling one `decide(key, ok)`.
- Data kept on failure → the failure state says what was kept.
- Every BR-xx from the inventory gets at least one place the user sees it work.

## AI chat
Its own screen in the module: greeting, large composer, skill chips, recent-chats table; sending switches to a thread on the same artboard; replies are built from the module's state and can contain Proposal cards.
