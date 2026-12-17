# Documentation

Code is the context the next agent reads. Record intent where it can't be read from the code.

**Decisions (ADRs)**
- Write an ADR in `docs/adr/NNNN-<slug>.md` when a decision is hard to reverse, surprising without context, and a real trade-off between alternatives. Otherwise skip it.
- Sections: Title, Status, Context, Decision ("We will..."), Consequences (good, bad, and neutral).
- Never delete or rewrite an accepted ADR. Supersede it with a new one and link both ways.
- Numbers are sequential and never reused.

**Intent in code**
- A comment explains *why*, never *what*. If code needs a *what* comment, simplify the code.
- Code that is non-obvious on purpose (a workaround, an ordering constraint, a deliberate limit) gets a one-line `why:` comment, linking the ADR or issue when one exists.
- Prefer enforcing a constraint in a type, test, or lint rule over a comment. Pin intentional behaviour with a test.
- **Never remove or "clean up" code marked `why:` or covered by an ADR without asking the user.**
- Lint suppressions carry a reason.
- TODOs are `TODO(<issue link>): <what>`. No names, no TODOs without a link.

**Project docs**
- Domain terms live in `CONTEXT.md`. Use them exactly in code and docs.
- README covers what it is, how to run, test, and deploy. Update it in the same change that makes it wrong.
- Don't document what the code already says (file lists, function signatures).

<!-- Sources: Nygard, "Documenting Architecture Decisions"; adr.github.io; Google Python style guide (comments, TODOs, suppressions); Google eng-practices; Pocock domain-modeling (ADR criteria, CONTEXT.md); pstack no-comments. -->
