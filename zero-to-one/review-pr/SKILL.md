---
name: review-pr
description: Review a pull request in six passes (Pass 0 spec acceptance, then logic, stress, security, data integrity, deployment), grading each rule card as pass/fail with evidence, then draft one concise PR comment with a status (approved / approved with notes / needs changes) and what failed per pass, and post it with gh once the user OKs it. Use whenever the user asks to review a PR or branch, check a PR against its spec, re-review after fixes, asks "is this ready to merge", or invokes /review-pr, even if they don't mention passes or specs.
---

# review-pr

Grade a PR against its spec and six passes of rule cards. The output is one PR comment: a status, a one-line verdict per pass, and only what failed. You are the reviewer, not the author, so don't fix code here. Findings go in the report.

## 1. Load the PR

Target: the PR number or URL the user gave, else the PR for the current branch.

```bash
gh pr view <n> --json number,title,body,url,headRefName,baseRefName,headRefOid,files
gh pr diff <n>
gh pr checks <n>
git fetch origin pull/<n>/head   # PR head is now FETCH_HEAD
```

No PR yet (reviewing a local branch before opening one): use `git diff <base>...HEAD`, run Gate 0 without `--ref`/`--pr-body-file`, skip `gh pr checks` (DEPLOY-001 is UNVERIFIED), and print the report in chat (nothing to post to).

Read changed files at the PR head (`git show FETCH_HEAD:<path>`), not the working tree, unless the current branch *is* the head with no local changes. Read past the hunks too: the surrounding function, its callers, the schema it writes to. Most logic, security and data bugs are invisible in a diff alone.

## 2. Gate 0: the spec

```bash
gh pr view <n> --json body --jq .body \
  | python3 ~/.claude/skills/review-pr/scripts/gate0.py --branch <headRefName> --pr-body-file - --ref FETCH_HEAD
```

The spec is the first of: a `Spec: <path>` line in the body, the branch's spec file (`feat/`/`fix/` convention, if it exists), or the body's `## User acceptance` checklist (build-task PRs, `SPEC: PR body: ## User acceptance`). The UAC items (`AC-n`, `MNB-n`, `Pn-k`) and their Evidence rows are the spec; each item's quoted criterion is what to grade, its steps and Evidence row are the claimed proof.

- **PASS**: read the spec it printed. Pass 0 grades against it.
- **FAIL**: stop here. The status is *needs changes*, and the report contains only the Gate 0 reasons. A spec that can't be graded makes the rest of the review guesswork, so fix the spec first.
- **SKIP**: no `Spec:` line, no `feat/`/`fix/` spec file, and no `## User acceptance` section in the body (`chore/`, `docs/`, deps bumps). Mark Pass 0 N/A and run passes 1–5.

## 3. Run the passes

For each pass 0–5, read `references/pass-<n>-*.md` from this skill. Also read the repo's `.claude/skills/review-pr/references/pass-<n>-*.md` if it exists. Those are rules the repo added from its own past bugs, and they carry the same weight as the built-in rules.

For every rule card, first ask whether the diff touches its **Trigger**. If not, the result is **N/A**. If it does, answer the card's **Question** with evidence:

- **PASS**: *PASS requires* is met. Cite `file:line` or the test that proves it.
- **FAIL**: *FAIL when* matches. Cite `file:line`, give a concrete scenario (this input or state → this wrong result), and the smallest fix.
- **UNVERIFIED**: code and CI can't settle it (manual QA, prod config, an external dashboard). Say what would settle it.

Pass 0 is graded per spec item: one result for each `AC-n`, `MNB-n` and `Pn-k`. For a PR-body UAC spec, ACC-002 checks that the Evidence row's check exists in the PR and really proves the criterion; ACC-003/ACC-005 are N/A unless the body has MNB items or names risks.

Only FAIL a rule when you can name the failure scenario. A style preference or a "could in theory" without a path to it is not a failure. A false FAIL costs the author a round trip; a false PASS ships the bug. When the evidence is genuinely mixed, mark UNVERIFIED and state the open question.

Tests: if the Test plan names tests that run in about two minutes or less, run them and report the result. Otherwise rely on `gh pr checks`.

## 4. Status

| Status | When |
|---|---|
| ❌ **needs changes** | any FAIL with severity `blocker` or `major` (including a Gate 0 FAIL) |
| 🟡 **approved with notes** | only `minor` FAILs and/or UNVERIFIED items |
| ✅ **approved** | nothing failed or unverified |

## 5. Write the report

Fill in [references/report.md](references/report.md): status, one line per passing pass, at most two lines per failure, the full checklist collapsed. Print it in chat as the result; never write it to an .md file. On a re-review, follow its round rules.

## 6. Post

The report you printed in §5 is the draft. Post only after the user OKs it, since the comment is public on the PR. Pipe the body via a heredoc (no file), editing the previous review comment if there is one so the PR keeps a single review comment:

```bash
id=$(gh api "repos/{owner}/{repo}/issues/<n>/comments" --paginate \
  --jq '.[] | select(.body | contains("<!-- review-pr -->")) | .id' | tail -1)
body=$(cat <<'REVIEW'
<the report exactly as shown>
REVIEW
)
if [ -n "$id" ]; then
  gh api -X PATCH "repos/{owner}/{repo}/issues/comments/$id" -f body="$body"
else
  gh pr comment <n> --body "$body"
fi
```

Report the comment URL when done.
