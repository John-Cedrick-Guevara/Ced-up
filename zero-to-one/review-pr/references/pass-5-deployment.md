# Pass 5: Deployment

Will it ship cleanly, run in production (not just locally), and roll back if it has to?

### DEPLOY-001: CI is green
- **Trigger:** always
- **Question:** Do `gh pr checks` pass on the PR head commit?
- **PASS requires:** all required checks pass on the current head SHA.
- **FAIL when:** a check fails, or checks ran on an older commit than the head. Mark UNVERIFIED if checks are still running or the repo has no CI.
- **Severity:** major

### DEPLOY-002: Config and env vars are wired
- **Trigger:** new or renamed env vars, config keys, feature flags
- **Question:** Will production have every value this code reads?
- **PASS requires:** the var is in `.env.example` or the deploy docs, has a safe default or fails fast at startup, and the PR body lists vars to set on the host (e.g. Vercel).
- **FAIL when:** the code reads a var that is documented nowhere, or a missing var fails silently at request time.
- **Severity:** major

### DEPLOY-003: Build and runtime config are valid
- **Trigger:** dependency files, lockfiles, build scripts, `vercel.json` / Dockerfile / platform config, runtime versions
- **Question:** Will a clean build on the deploy platform succeed and run?
- **PASS requires:** the lockfile matches the manifest; packages are compatible with the platform runtime; config paths and routes point to files that exist.
- **FAIL when:** a dependency is missing or conflicting, a native or driver package doesn't install on the platform, or a route or rewrite points at nothing.
- **Severity:** blocker

### DEPLOY-004: Old and new versions can overlap
- **Trigger:** migrations or API contract changes shipped together with code
- **Question:** During the rollout, does old code work with the new schema, and does a stale client work with the new API?
- **PASS requires:** additive changes first, removals in a later PR; the migration runs before the code that needs it.
- **FAIL when:** the deploy order creates a window where requests fail (code expects a column not yet migrated, or the migration removes something old code reads).
- **Severity:** major

### DEPLOY-005: There's a way back
- **Trigger:** risky behavior changes, migrations, changes to integrations or payments
- **Question:** If this misbehaves in prod, can it be reverted or switched off without data loss?
- **PASS requires:** a plain revert is safe, or there's a feature flag or kill switch, or a rollback step in the PR body.
- **FAIL when:** reverting the code would leave data or schema in a state the old code can't handle, and no plan is stated.
- **Severity:** major

### DEPLOY-006: New failures are visible
- **Trigger:** new failure modes: external calls, jobs, webhooks, payment or auth paths
- **Question:** If this fails in prod, will anyone see it without reproducing it locally?
- **PASS requires:** the error is logged with operation and context (no secrets or PII), or reported to the existing error tracker.
- **FAIL when:** failures are silent or logged without the cause.
- **Severity:** minor

### DEPLOY-007: No dev leftovers
- **Trigger:** URLs, debug flags, CORS origins, seed data, test credentials in changed files
- **Question:** Does anything only make sense on a dev machine?
- **PASS requires:** environment-driven values; debug off by default.
- **FAIL when:** hardcoded `localhost` URLs, `DEBUG=True`, test keys, or sample data are left on a production path.
- **Severity:** major

## Repo-specific rules
Repo-specific rules live in the repo's `.claude/skills/review-pr/references/pass-5-deployment.md`. Add a card there whenever a bug slips past review.
