#!/usr/bin/env python3
"""Gate 0: find a PR's spec and check it can be graded by Pass 0.

Spec lookup (first match wins):
  1. a `Spec: <path>` line in the PR body
  2. branch feat/<name> or feature/<name> -> docs/features/<name>/<name>-spec.md
  3. branch fix/<name>                    -> docs/fixes/<name>/<name>-spec.md
     (2 and 3 only when that file exists, else fall through to 4)
  4. the PR body's `## User acceptance` checklist (build-task PRs)

Spec file checks: all six spec sections exist, there is at least one AC-n, and
every AC-n is named on a Test plan line. MNB-n without a Test plan line is a warning.
PR body UAC checks: at least one AC/MNB/Pn-k item, each with an Evidence row.

Usage (run from the repo root):
  gate0.py --branch feat/x [--pr-body-file body.txt|-] [--ref FETCH_HEAD]
  gate0.py --spec docs/features/x/x-spec.md
  gate0.py --selftest
Exit: 0 PASS, 1 FAIL, 2 SKIP (no spec expected for this branch).
"""
import argparse
import re
import subprocess
import sys
from pathlib import Path

ID_RE = r"\**((?:AC|MNB|P\d+)-\d+)\**"
SECTIONS = ["Feature goal", "Acceptance criteria", "Must not break",
            "Known risks", "Test plan", "Out of scope"]


def find_spec(branch, body, exists=lambda p: True):
    """Return the spec path, BODY_SPEC for the PR body's UAC, or None when no spec is expected."""
    m = re.search(r"^\s*Spec:\s*`?([^\s`]+)`?\s*$", body or "", re.M)
    if m:
        return m.group(1)
    m = re.match(r"(feat|feature|fix)/(.+)$", branch or "")
    path = None
    if m:
        kind = "fixes" if m.group(1) == "fix" else "features"
        path = f"docs/{kind}/{m.group(2)}/{m.group(2)}-spec.md"
        if exists(path):
            return path
    if body_section(body, "User acceptance") is not None:
        return BODY_SPEC
    return path  # convention path that doesn't exist -> FAIL, or None -> SKIP


BODY_SPEC = "PR body: ## User acceptance"


def body_section(body, heading):
    m = re.search(rf"^##\s+{re.escape(heading)}\s*$(.*?)(?=^## |\Z)", body or "", re.M | re.S)
    return m.group(1) if m else None


def check_body(body):
    """Return (errors, warnings, spec text) for a PR body's User acceptance + Evidence."""
    uac = body_section(body, "User acceptance") or ""
    ev = body_section(body, "Evidence")
    ids = re.findall(rf"^\s*-\s*(?:\[.\]\s*)?{ID_RE}", uac, re.M)
    errors = []
    if not ids:
        errors.append("no AC-n / MNB-n / Pn-k items under ## User acceptance")
    if ev is None:
        errors.append("PR body has no ## Evidence section")
    else:
        rows = set(re.findall(rf"^\|\s*{ID_RE}", ev, re.M))
        errors += [f"{i} has no Evidence row" for i in ids if i not in rows]
    spec = "## User acceptance" + uac + ("## Evidence" + ev if ev is not None else "")
    return errors, [], spec.strip()


def read_spec(path, ref):
    """Read the spec from the working tree, or from a git ref (the PR head)."""
    if ref:
        r = subprocess.run(["git", "show", f"{ref}:{path}"], capture_output=True, text=True)
        return r.stdout if r.returncode == 0 else None
    p = Path(path)
    return p.read_text() if p.is_file() else None


def split_sections(text):
    """Map each `## Heading` to the text under it."""
    out, cur = {}, None
    for line in text.splitlines():
        h = re.match(r"^##\s+(.+?)\s*$", line)
        if h:
            cur = h.group(1)
            out[cur] = []
        elif cur:
            out[cur].append(line)
    return {k: "\n".join(v) for k, v in out.items()}


def labels(section, prefix):
    """Labels defined as list items, e.g. `- [ ] AC-1: ...` -> {'1'}."""
    return set(re.findall(rf"^\s*-\s*(?:\[.\]\s*)?{prefix}-(\d+)\b", section, re.M))


def check(text):
    """Return (errors, warnings) for a spec's text."""
    errors, warnings = [], []
    sec = split_sections(text)
    errors += [f"missing section: ## {s}" for s in SECTIONS if s not in sec]
    acs = labels(sec.get("Acceptance criteria", ""), "AC")
    mnbs = labels(sec.get("Must not break", ""), "MNB")
    if not acs:
        errors.append("no AC-n items under ## Acceptance criteria")
    covered = set()
    for line in sec.get("Test plan", "").splitlines():
        m = re.match(r"^\s*-\s*((?:(?:AC|MNB)-\d+[\s,]*)+):", line)
        if m:
            covered |= set(re.findall(r"(?:AC|MNB)-\d+", m.group(1)))
    errors += [f"AC-{n} has no Test plan line" for n in sorted(acs, key=int) if f"AC-{n}" not in covered]
    warnings += [f"MNB-{n} has no Test plan line" for n in sorted(mnbs, key=int) if f"MNB-{n}" not in covered]
    return errors, warnings


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--branch")
    ap.add_argument("--pr-body-file")
    ap.add_argument("--spec")
    ap.add_argument("--ref", help="git ref to read the spec from, e.g. FETCH_HEAD")
    a = ap.parse_args()

    body = (sys.stdin.read() if a.pr_body_file == "-" else Path(a.pr_body_file).read_text()) if a.pr_body_file else ""
    path = a.spec or find_spec(a.branch, body, lambda p: read_spec(p, a.ref) is not None)
    if not path:
        print(f"GATE 0: SKIP (branch {a.branch!r} has no spec convention and the PR body has no Spec: line)")
        return 2
    print(f"SPEC: {path}")
    if path == BODY_SPEC:
        errors, warnings, text = check_body(body)
        print(text)
        print("GATE 0: " + ("FAIL" if errors else "PASS"))
        for e in errors:
            print(f"- {e}")
        return 1 if errors else 0
    text = read_spec(path, a.ref)
    if text is None:
        print(f"GATE 0: FAIL\n- spec not found at {path}" + (f" in {a.ref}" if a.ref else ""))
        return 1
    errors, warnings = check(text)
    for w in warnings:
        print(f"WARN: {w}")
    print("GATE 0: " + ("FAIL" if errors else "PASS"))
    for e in errors:
        print(f"- {e}")
    return 1 if errors else 0


def selftest():
    good = "\n".join([
        "## Feature goal", "x", "## Acceptance criteria",
        "- [ ] AC-1: a", "- [ ] AC-2: b, unlike AC-9", "## Must not break", "- MNB-1: c",
        "## Known risks", "- None", "## Test plan", "- AC-1, AC-2: test", "## Out of scope", "- y",
    ])
    assert check(good) == ([], ["MNB-1 has no Test plan line"]), check(good)
    bad = good.replace("- AC-1, AC-2: test", "- AC-1: test").replace("## Known risks\n- None\n", "")
    assert check(bad)[0] == ["missing section: ## Known risks", "AC-2 has no Test plan line"], check(bad)
    assert find_spec("feat/export-csv", "") == "docs/features/export-csv/export-csv-spec.md"
    assert find_spec("fix/null-date", "") == "docs/fixes/null-date/null-date-spec.md"
    assert find_spec("chore/deps", "") is None
    assert find_spec("chore/deps", "intro\nSpec: `docs/x.md`\n") == "docs/x.md"
    uac = "intro\n## User acceptance\n- [ ] AC-1 \"a\" → s → r\n- [ ] **P1-2** \"b\" → s → r\n## Evidence\n| Criterion | How | Result |\n|---|---|---|\n| AC-1 \"a\" | t | ok |\n"
    assert find_spec("task/T07", uac) == BODY_SPEC
    assert find_spec("feat/x", uac, lambda p: False) == BODY_SPEC
    assert find_spec("feat/x", uac) == "docs/features/x/x-spec.md"
    assert find_spec("feat/x", "", lambda p: False) == "docs/features/x/x-spec.md"
    assert check_body(uac)[0] == ["P1-2 has no Evidence row"], check_body(uac)
    assert check_body(uac + "| P1-2 \"b\" | t | ok |\n")[0] == []
    assert check_body("## User acceptance\n- none\n")[0] == ["no AC-n / MNB-n / Pn-k items under ## User acceptance", "PR body has no ## Evidence section"]
    print("selftest ok")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
    else:
        sys.exit(main())
