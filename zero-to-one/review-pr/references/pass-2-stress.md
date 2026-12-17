# Pass 2: Stress

Does it still work with real volume, slow dependencies, and users clicking twice? Judge against plausible load for this app, not web-scale hypotheticals.

### STRESS-001: No queries or calls in loops
- **Trigger:** DB queries, ORM lazy loads, or HTTP calls inside a loop, map, or per-row render
- **Question:** Does the work grow by one round trip per item?
- **PASS requires:** batching (a join, `IN (...)`, eager load, bulk insert) or a loop that is bounded and small by construction.
- **FAIL when:** N items cause N queries or calls on a request path.
- **Severity:** major

### STRESS-002: Results are bounded
- **Trigger:** list endpoints, `SELECT` without `LIMIT`, full-table loads, exports, client-side fetch-all
- **Question:** What happens when this table has 10× or 100× today's rows?
- **PASS requires:** pagination or a limit with a sane default, or a table that is small and bounded by design (enums, settings).
- **FAIL when:** the response or memory grows without bound with user data.
- **Severity:** major

### STRESS-003: New query patterns have indexes
- **Trigger:** new `WHERE`, `ORDER BY`, or `JOIN` columns on tables that grow
- **Question:** Will this query scan the table?
- **PASS requires:** an existing or newly migrated index covering the filter or sort, or a table that stays small.
- **FAIL when:** a hot or user-facing query filters or sorts a growing table on an unindexed column.
- **Severity:** minor (major on a request hot path)

### STRESS-004: External calls have timeouts
- **Trigger:** new HTTP, SDK, or DB calls to services outside the process
- **Question:** If the dependency hangs or fails, what does the request do?
- **PASS requires:** an explicit timeout; retries only where safe (idempotent) and with backoff; a failure path the user sees.
- **FAIL when:** there's no timeout (requests hang until the platform kills them), or there are unbounded or tight retry loops.
- **Severity:** major

### STRESS-005: Double submits and concurrent writes
- **Trigger:** create/update/payment/submit actions, counters, "check then write" logic
- **Question:** What happens if this runs twice at once, from a double click, a retry, or two users?
- **PASS requires:** a disabled button while pending plus a server-side guard (unique constraint, upsert, atomic update, lock).
- **FAIL when:** two concurrent runs create duplicates, lose an update, or overdraw a count.
- **Severity:** major

### STRESS-006: Input size is capped
- **Trigger:** uploads, free-text fields, arrays in request bodies, bulk endpoints
- **Question:** Is there a maximum size or count?
- **PASS requires:** limits enforced server-side (body size, file size, array length).
- **FAIL when:** a single request can make the server load or process an arbitrarily large input.
- **Severity:** minor (major for uploads or bulk endpoints)

### STRESS-007: Frontend doesn't spin
- **Trigger:** new effects, subscriptions, polling, long lists, heavy imports
- **Question:** Can this re-render or re-fetch in a loop, or bloat the bundle?
- **PASS requires:** correct effect dependencies with cleanup; long lists paginated or virtualized; heavy modules lazy-loaded.
- **FAIL when:** an effect re-triggers itself, polling never stops, or a whole library is imported for one function on a main route.
- **Severity:** minor

## Repo-specific rules
Repo-specific rules live in the repo's `.claude/skills/review-pr/references/pass-2-stress.md`. Add a card there whenever a bug slips past review.
