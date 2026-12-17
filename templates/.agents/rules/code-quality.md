# Code Quality

- **Deep modules.** Small interface, lots of behaviour behind it. If callers must know the internals to use it, deepen it. No pass-through layers or wrappers that only delegate.
- **One reason to change.** Each module owns one concern. UI, domain logic, data access, and external integrations live apart; domain logic never imports UI or transport code.
- **Validate at the boundary, trust inside.** Parse external data (requests, files, third-party responses, env) into domain types once, at the edge. Internal code doesn't re-check.
- **Make invalid states unrepresentable.** Model variants as tagged unions, not bags of optional fields. Derive types from schemas instead of redeclaring them.
- **Names tell the truth.** A name says exactly what the thing is or does, in the project's glossary terms. If no honest name fits, the design is wrong.
- **Errors are handled where they can be.** Never swallow errors. Catch-all only at an isolation boundary (request handler, job runner), where it logs and returns a safe failure.
- **No speculative abstraction.** No interface with one implementation, factory for one product, or config for a value that never changes. Abstract on the third real use.
- **Comments are rare.** Code explains *what*. A comment only explains *why* something non-obvious is the way it is (see documentation rule).
- **Locality.** Code that changes together lives together. One change shouldn't need edits scattered across many files.
- **Leave it healthier.** A change must not add complexity a reader can't grasp quickly. Delete dead code you touch.

## Safe writes, concurrency and external calls

Applies to anything that writes data, takes a payment or calls another service. A retry, double-click or two simultaneous requests must not corrupt data or charge twice.

- **Idempotency.** Payments, webhooks and any create/change endpoint take an idempotency key. Store key + result; a repeated key returns the stored result and never re-runs the side effect.
- **Transactions.** Changes that belong together succeed or fail together. Keep them short; lock rows in a consistent order (no deadlocks).
- **Locking.** Likely conflict (e.g. balance) → `SELECT ... FOR UPDATE`. Rare conflict → version column, update only if version unchanged, else retry or fail.
- **No check-then-act or read-modify-write in app memory.** Use an atomic DB update, a locked transaction, or a unique constraint. DB unique constraints are the source of truth (one email per user, one idempotency key per request); handle the unique-violation error, never rely on an app-level check alone.
- **Webhooks.** Verify the HMAC signature before trusting the payload; reject bad or missing. Return 2xx fast, process in the background. Handlers are idempotent (events arrive late, twice, out of order).
- **Retries and queues.** Exponential backoff with jitter; retry only idempotent operations. Jobs that keep failing go to a dead-letter queue for inspection and replay.
- **Queries and schema.** Index foreign keys and filtered/joined columns. No N+1 (load related data in one query or join). Paginate lists, never load an unbounded table.
- **Migrations are backward compatible** (zero downtime): add nullable, backfill, switch the app, then tighten.
- **Resilience.** Timeout on every external call (APIs, DB, model providers). Rate-limit incoming and outgoing requests; handle rate-limit errors by retrying later.
- **Server-side input validation** always (e.g. Zod), even if the client checked.
- **Least-privilege keys.** No secrets in code, git or AI chats.
- **Structured logs** with a request/correlation ID; never log secrets.

<!-- Sources: Ousterhout, A Philosophy of Software Design; Google eng-practices; Pocock codebase-design; pstack boundary-discipline, type-system-discipline, model-the-domain. -->
