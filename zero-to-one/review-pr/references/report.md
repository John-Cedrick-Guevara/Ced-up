# Report template

Use this template. Keep it scannable: passing passes get one line, and each failure gets at most two lines. The full checklist goes in the collapsed block for anyone who wants to audit the review.

```markdown
<!-- review-pr -->
## PR review: <PR title>

**Status:** ❌ needs changes
**PR:** #<n> `<head>` → `<base>` @ `<short sha>`
**Spec:** `<spec path>` · Gate 0 PASS   (or: PR body UAC · Gate 0 PASS, or: none, Pass 0 N/A)
**Round:** <n> · <YYYY-MM-DD>
**Checks:** <x> pass · <y> fail · <z> unverified · <w> n/a

### Report
**Acceptance:** 4/5 AC met · 2/2 MNB held
- ❌ **AC-3** `blocker`: CSV export ignores the date filter; `api/export.py:42` builds the query without `start`/`end`. Fix: pass the filter into `build_query`.

**Logic:** ✅ passed
**Stress:** ❌ 1 failed
- ❌ **STRESS-002** `major`: `GET /vendors` returns every row; 10k vendors → multi-MB response. Fix: add `limit`/`offset` (default 50).

**Security:** ✅ passed
**Data integrity:** 🟡 1 unverified
- ⚠️ **DATA-001**: migration drops `vendors.legacy_id`; can't confirm nothing reads it in prod. Confirm before merge.

**Deployment:** ✅ passed

<details><summary>Full checklist</summary>

| Pass | Item | Result | Evidence |
|---|---|---|---|
| Acceptance | AC-1 | ✅ | `tests/test_export.py::test_csv_headers` |
| Logic | LOGIC-003 | ➖ n/a | no error paths changed |

</details>
```

On a re-review (a previous `<!-- review-pr -->` comment exists), read it first, bump the round, and add one line under the header: `**Since round <n-1>:** fixed AC-3, STRESS-002 · still failing DATA-001`.
