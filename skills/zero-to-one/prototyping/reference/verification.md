# Verification (run before every publish)

This skill is the user's standing request to verify each slice, so the canvas's "never verify unless asked" default does not apply here. Keep it cheap: one look per slice, fix everything it shows, look again only at what changed.

## Edit safely
- Copy the module's `.dc.html` to the scratchpad before a large edit.
- Scripted edits replace exact strings and **assert each target occurs exactly once**. Use a marker with its next line so it can't match elsewhere.
- Never name handlers `close`, `open`, `print`, `name` (a prop named `name` selects a `<dc-import>` component). Prefix: `closePanel`, `openItem`.

## Mechanical checks (local, before publish)
1. **Logic**: extract the `data-dc-script` body and run `node --check` on it.
2. **Markup**: every non-void element closed, every attribute quoted, `<script src="./support.js"></script>` present exactly once (a small `html.parser` stack check).
3. **data-props**: decode `&amp;` `&#39;` and `JSON.parse` it; `$preview` matches the `boards` entry `w`×`h`.
4. **No holes with expressions**: grep `{{[^}]*[+!(?]` returns nothing.
5. **No forbidden APIs**: grep `innerHTML|appendChild|alert(|confirm(|prompt(` returns nothing.
6. `project/data.json` parses; every key a module reads exists in it.

## Look (after publish)
- Open `<url>#play-<module path>` in the built-in browser, at desktop and `resize_window` preset `mobile`. Screenshot each touched screen, reaching it by clicking as the user would.
- Look for: blank or half-rendered screen, rail not stacking at phone width, clipped first columns, a table forcing page scroll, hidden things showing, a dead button, numbers that disagree between rail, header and table.
- Run `/unslop`'s checklist against the screenshots.
- Reset the viewport (`preset: "desktop"`) when done.

## Report honestly
State which screens and widths you looked at and which you didn't. Never say "done" for a screen you didn't see.
