# Craft lessons (from user feedback on real builds)

These are the user's own lessons on top of `/unslop`. PREFERENCES.md overrides both.

## House defaults (the user's taste; apply from the first artboard)
- **Lists → tables.** Any list of 3+ records is a table: sticky header, sortable columns, row hover, its own scroll box. Cards only for ≤3 summary items.
- **Detail → side panel or modal, never inline.** A row click opens a right side panel (list stays visible, ~400–480px, full-height sheet on mobile). Confirms and short forms use a centered modal. Don't stack detail, sub-tables or long forms inside the main card.
- **Loading → skeletons.** Every async view shows a skeleton shaped like the final layout (tables: 5 skeleton rows at real column widths), then content fades in once. No spinners for content, no layout shift.
- **Smooth motion.** Ease-out `cubic-bezier(0.23, 1, 0.32, 1)`, never ease-in. Side panel 250–300ms in / ~200ms out (translateX + fade); modal 200–250ms from `scale(0.95)` + opacity, never `scale(0)`; press `scale(0.97)` 100–160ms; skeleton → content 150–200ms fade. Animate only transform/opacity. Everything respects `prefers-reduced-motion`.

## Type
- A decorative display face (dot-matrix, pixel, condensed) is for page titles only. Numbers, stats and scores use a readable face (light grotesk, tabular numerals). Users said dot-matrix numbers were "hard to read".
- Functional text never below 11px; body 13.5–15px; mono for times, counts, keys and readouts, not as costume.

## Color and theme
- Every color is a token on `:root`, redefined for dark under `prefers-color-scheme` and `[data-theme]`. Design both themes.
- Mostly monochrome; one signal color only for "needs attention" (missed, failed, flagged). Status by fill vs outline vs dashed before color.
- Muted text at an alpha that still passes 4.5:1 on the surface.

## Layout
- Not crowded: one hero, two or three summary cards, one table per view. Move detail to sub-pages or panels instead of stacking more cards.
- Fill dead space with real, derived information (e.g. "most missed checks"), never filler or invented numbers.
- Tables: no fixed width on first/last columns unless the column is a checkbox (`table.sel td:first-child`); give name columns a min width; keys `nowrap`; wide tables scroll in their own container.
- Remove visualisations the user doesn't need (a tile per pipeline stage became a 4-way filter).
- Banner headers: title, sub, live pills, actions; texture kept away from the text.

## Motion
- Only motion that explains something: a panel sliding in, a result arriving (rows fade in once), one signature moment on the dashboard. No looping blinks, no grow-on-load bars, no hover jumps. Respect `prefers-reduced-motion`.

## Components
- Date filtering: a range picker (presets + month calendar, dots on days with data, Clear/Apply), not a text search.
- Lists of things with images (trades, projects) show a thumbnail; when sample data has no image, draw a neutral placeholder and use the real image once the user adds one.
- Copy buttons use `navigator.clipboard` in the click handler with a fallback message.
- Icons: one inline SVG set, one stroke weight; no emoji or unicode glyphs as icons.

## Canvas contract
- Each module artboard: `expand: "fill"`, fluid root, works at 390 with no horizontal page scroll; wide tables scroll in their own box.
- Every color comes from the PREFERENCES.md tokens; design light and dark (a `data-props` boolean tweak).
- No `alert/confirm/prompt`, no iframes, no fake iOS status bar or keyboard; real `<button>`, `<a href>`, `<input>` + `<label>`; touch targets ≥44px.
