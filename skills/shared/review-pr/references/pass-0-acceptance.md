# Pass 0: Acceptance

Does the PR deliver what the spec promised, without breaking what it said must hold? Grade against the spec Gate 0 found. Report one result per `AC-n` and `MNB-n`, plus the cards below.

### ACC-001: Each acceptance criterion is implemented
- **Trigger:** every `AC-n` in the spec
- **Question:** Does the PR head make this exact behavior happen, under the conditions the criterion states?
- **PASS requires:** a traced code path from the user action to the stated result, covering the criterion's conditions and boundaries.
- **FAIL when:** the behavior is missing or partial (e.g. happy path only when the AC names an empty or error case), or it contradicts the AC's expected result.
- **Severity:** blocker

### ACC-002: Each criterion has its proof
- **Trigger:** every `AC-n`, and the Test plan line that names it
- **Question:** Does the verification the Test plan promises exist in this PR and actually assert the criterion?
- **PASS requires:** a test that fails if the behavior breaks, or a manual verification recorded in the PR body (steps + result).
- **FAIL when:** the test is missing, is skipped, or asserts something weaker than the AC (e.g. checks status 200 but not the body the AC describes).
- **Severity:** major

### ACC-003: Must-not-break items still hold
- **Trigger:** every `MNB-n`
- **Question:** Does the changed code leave this behavior or invariant intact?
- **PASS requires:** the MNB's code path is untouched, or it was changed and its Test plan verification still passes.
- **FAIL when:** a changed path alters the MNB behavior, or the guarding test was removed or weakened.
- **Severity:** blocker

### ACC-004: Scope matches the spec
- **Trigger:** any change not explained by an `AC-n`
- **Question:** Does the diff stay inside the spec?
- **PASS requires:** every change serves an AC, an MNB, or is plainly incidental (imports, types, a helper the AC needs).
- **FAIL when:** the PR implements something listed under *Out of scope*, or bundles unrelated behavior changes that need their own review.
- **Severity:** minor (major if the extra change alters user-visible behavior)

### ACC-005: Known risks are handled
- **Trigger:** each item under *Known risks*
- **Question:** Is the risk mitigated in code, or explicitly accepted in the PR body?
- **PASS requires:** a mitigation you can point to, or a line in the PR body accepting the risk.
- **FAIL when:** the risk is neither addressed nor acknowledged.
- **Severity:** minor
