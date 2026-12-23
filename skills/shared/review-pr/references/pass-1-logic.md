# Pass 1: Logic

Does the code do what it means to, on every path, not just the happy one?

### LOGIC-001: Conditions and boundaries are right
- **Trigger:** changed conditionals, comparisons, loop bounds, slicing, ranges
- **Question:** Does each changed condition select exactly the cases it should?
- **PASS requires:** boundaries checked (first/last item, `<` vs `<=`, inclusive date ranges) and the polarity matches intent.
- **FAIL when:** an inverted check, off-by-one, wrong operator, or a missing case drops or includes inputs it shouldn't.
- **Severity:** major

### LOGIC-002: Empty, null and missing input
- **Trigger:** new or changed inputs: params, request fields, DB rows, API responses, props
- **Question:** What happens when the value is null/None/undefined, empty, or absent?
- **PASS requires:** the case is handled deliberately (default, validation error, empty state), or is impossible by type or constraint.
- **FAIL when:** it crashes, renders `undefined`/`None`, or silently does the wrong thing.
- **Severity:** major

### LOGIC-003: Errors are handled, not hidden
- **Trigger:** changed I/O, network, parsing, or external calls; any try/except or try/catch
- **Question:** When this fails, does the caller or user learn about it?
- **PASS requires:** the error is caught where it can be recovered, or propagated with context; the user sees a clear message; the dev log has the cause.
- **FAIL when:** an empty or overly broad catch swallows the error, it returns a success-looking value on failure, or the original cause is lost.
- **Severity:** major

### LOGIC-004: Async and ordering
- **Trigger:** async/await, promises, background tasks, effects, event handlers
- **Question:** Do things happen in the order the logic assumes?
- **PASS requires:** every promise or coroutine is awaited or intentionally detached; state reads happen after the writes they depend on.
- **FAIL when:** a missing `await`, a stale closure or state, or a race between two requests changes the result.
- **Severity:** major

### LOGIC-005: Every caller still fits
- **Trigger:** a changed function signature, return shape, API contract, or shared component props
- **Question:** Were all callers and consumers updated? Search the repo; don't trust the diff.
- **PASS requires:** a search for usages shows every one matches the new contract.
- **FAIL when:** any caller still uses the old shape (frontend reading a renamed field, a positional argument shifted).
- **Severity:** blocker

### LOGIC-006: Units, time and conversions
- **Trigger:** dates/times, timezones, currency, units, number parsing and formatting
- **Question:** Are values compared and converted in the same unit, zone and precision?
- **PASS requires:** an explicit timezone or UTC, consistent units, and parsing that handles the real input format.
- **FAIL when:** naive and aware datetimes are mixed, local time is used for a server-side "today", or string/number coercion goes wrong.
- **Severity:** major

### LOGIC-007: No half-finished code
- **Trigger:** TODO/FIXME, commented-out code, debug prints, unreachable branches added in this diff
- **Question:** Is anything left that makes the behavior incomplete or noisy?
- **PASS requires:** none, or a TODO linked to a tracked follow-up that the spec puts out of scope.
- **FAIL when:** a TODO marks behavior an AC needs, or debug output or dead branches were left in.
- **Severity:** minor

## Repo-specific rules
Repo-specific rules live in the repo's `.claude/skills/review-pr/references/pass-1-logic.md`. Add a card there whenever a bug slips past review.
