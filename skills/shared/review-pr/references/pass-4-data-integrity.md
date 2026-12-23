# Pass 4: Data integrity

Can this change lose, corrupt, or contradict stored data, now or during the deploy?

### DATA-001: Migrations are safe on existing data
- **Trigger:** schema migrations, raw DDL, ORM model changes
- **Question:** Does the migration succeed and preserve data on a populated production table?
- **PASS requires:** new NOT NULL columns have a default or a backfill; renames and drops come after nothing reads the old column; there is a down migration or a stated rollback.
- **FAIL when:** it fails on existing rows, drops or truncates data that is still in use, or loses data on rollback.
- **Severity:** blocker

### DATA-002: Invariants are enforced by the database
- **Trigger:** new tables or columns that carry a rule (unique, required, references, allowed values)
- **Question:** If app code has a bug, does the DB still refuse bad data?
- **PASS requires:** UNIQUE, FOREIGN KEY, NOT NULL, and CHECK constraints where the invariant matters.
- **FAIL when:** an invariant the feature relies on exists only in app code (e.g. "one per user" checked with a SELECT before an INSERT).
- **Severity:** major

### DATA-003: Multi-step writes are atomic
- **Trigger:** handlers writing to more than one table or row, or a write plus an external side effect
- **Question:** If step 2 fails, is step 1 left half-done?
- **PASS requires:** a transaction around the related writes; external side effects run after commit, or are compensated.
- **FAIL when:** a failure midway leaves orphaned or inconsistent rows.
- **Severity:** major

### DATA-004: Retried writes are idempotent
- **Trigger:** webhooks, background jobs, client retries, "create" endpoints called by automation
- **Question:** If the same event arrives twice, do you get two records or two charges?
- **PASS requires:** a dedupe key, upsert, or unique constraint on the event or request id.
- **FAIL when:** a blind insert runs on a path that can be retried.
- **Severity:** major

### DATA-005: Every layer agrees on the shape
- **Trigger:** changes to a model, migration, API schema, or shared types
- **Question:** Do the DB column, backend model, API response, and frontend type match (name, type, nullability)?
- **PASS requires:** all layers changed together, or generated from one source.
- **FAIL when:** e.g. a column is nullable but the type says required, a field is renamed in the API but not in the client, or an enum value is added in one place only.
- **Severity:** major

### DATA-006: Precision and time are stored correctly
- **Trigger:** money, quantities, timestamps, dates
- **Question:** Is the stored type exact enough and timezone-correct?
- **PASS requires:** decimal or integer minor units for money; `timestamptz` / UTC for instants; `date` for calendar days.
- **FAIL when:** money stored as float, local time stored without a zone, or a date stored as a timestamp at midnight local time.
- **Severity:** major

### DATA-007: Deletes do what's intended
- **Trigger:** delete endpoints, `ON DELETE` rules, soft-delete flags
- **Question:** What happens to dependent rows, and do reads respect soft deletes?
- **PASS requires:** an explicit cascade, restrict, or set-null choice; soft-deleted rows filtered everywhere they're read.
- **FAIL when:** orphans are left behind, a cascade wipes data that should stay, or "deleted" rows still appear.
- **Severity:** major

## Repo-specific rules
Repo-specific rules live in the repo's `.claude/skills/review-pr/references/pass-4-data-integrity.md`. Add a card there whenever a bug slips past review.
