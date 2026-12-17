# Engineering Principles

- **One source of truth.** Every fact (data, config, type, business rule) is defined once; everything else derives from it (types from schemas, UI labels from `CONTEXT.md`, totals computed, not stored twice). Before adding a value, search for where it already lives.
- **Simplest thing that works.** Build only what the current task needs. No generality, options, or layers for imagined futures. Prefer deleting code to adding it.
- **Reuse before writing.** Check the codebase, stdlib, platform, then installed dependencies before writing new code. A new dependency needs a reason.
- **Fix root causes.** Reproduce the symptom, find the mechanism, fix it where every caller routes through. No patches per call site.
- **Idempotent operations.** Retrying a write, job, or webhook must converge on the same result (idempotency keys, upserts, unique constraints).
- **Work where the data is.** Filtering, sorting, aggregation in the database; heavy computation on the server; the client renders and responds.
- **Config in the environment.** Anything that varies per deploy (URLs, credentials, feature flags) comes from env vars, set independently. Internal wiring stays in code.
- **Logs are events.** One structured event per line to stdout. No secrets or personal data.
- **Small, separate changes.** Don't mix refactors or reformatting with behaviour changes.
- **Measure, don't guess.** Performance or scale claims need a number from a profiler, query plan, or benchmark.

<!-- Sources: Google eng-practices "What to look for"; 12factor.net/config, /logs; Pocock codebase-design; pstack principles (laziness-protocol, fix-root-causes, make-operations-idempotent). -->
