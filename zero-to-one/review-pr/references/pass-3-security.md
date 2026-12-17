# Pass 3: Security

Assume every request is hostile. Client-side checks are UX, not a security boundary.

### SEC-001: New surfaces require authentication
- **Trigger:** new or changed API routes, server actions, RPCs, webhooks, admin pages
- **Question:** Can an anonymous caller reach it?
- **PASS requires:** auth enforced server-side (middleware, dependency, decorator), or intentionally public and stated as such; webhooks verify a signature.
- **FAIL when:** the only protection is the UI hiding a link, or a webhook accepts unsigned payloads.
- **Severity:** blocker

### SEC-002: Users only touch their own data
- **Trigger:** endpoints taking an id, queries on user/tenant-owned rows, new tables (RLS)
- **Question:** Can user A read or change user B's records by changing an id?
- **PASS requires:** an ownership or role check on the server, or row-level security policies on new tables when the client talks to the DB directly.
- **FAIL when:** an id from the request is used without an ownership check (IDOR), or a new table has RLS disabled or a policy that allows everything.
- **Severity:** blocker

### SEC-003: Input is validated at the boundary
- **Trigger:** request bodies, query params, form data, file uploads, webhook payloads
- **Question:** Is the input's type, range and format checked on the server before use?
- **PASS requires:** schema validation (pydantic, zod, etc.) or explicit checks; uploads limited by type and size.
- **FAIL when:** raw input flows into logic, queries, file paths, or redirects unchecked.
- **Severity:** major

### SEC-004: No injection
- **Trigger:** SQL, shell commands, file paths, `eval`/`exec`, template rendering, redirects built from input
- **Question:** Can input change the structure of a query, command, or path?
- **PASS requires:** parameterized queries, argument arrays (no shell strings), normalized paths, allow-listed redirect targets.
- **FAIL when:** string-built SQL or commands, path traversal (`../`), or an open redirect.
- **Severity:** blocker

### SEC-005: Secrets stay secret
- **Trigger:** new keys, tokens or env vars; config files; frontend env (`NEXT_PUBLIC_`, `VITE_`, etc.); logs
- **Question:** Could a secret end up in git, the browser bundle, or logs?
- **PASS requires:** secrets come from server-only env or a secret manager; only publishable keys use public prefixes; nothing secret is logged.
- **FAIL when:** a key is committed, a service or admin key is exposed to the client, or tokens or passwords are logged.
- **Severity:** blocker

### SEC-006: User content can't run as code
- **Trigger:** rendering user-supplied text as HTML/markdown, `dangerouslySetInnerHTML`, `v-html`, `innerHTML`, `|safe`
- **Question:** Is user content escaped or sanitized before rendering?
- **PASS requires:** framework escaping, or a sanitizer on raw-HTML sinks.
- **FAIL when:** user input reaches a raw HTML sink unsanitized (XSS).
- **Severity:** blocker

### SEC-007: Responses don't overshare
- **Trigger:** new or changed response shapes, serializers, `SELECT *` returned to clients, error responses
- **Question:** Does the response include fields the caller shouldn't see?
- **PASS requires:** explicit response fields; errors without stack traces or internals in production.
- **FAIL when:** password hashes, tokens, other users' PII, or internal errors are returned.
- **Severity:** major

### SEC-008: New dependencies are trustworthy
- **Trigger:** added or upgraded packages in package.json, requirements, pyproject, lockfiles
- **Question:** Is the package the real, maintained one, pinned in the lockfile?
- **PASS requires:** a well-known package with the correct name (no typosquat), version pinned or locked, and a real need for it.
- **FAIL when:** an unknown or abandoned package, a lookalike name, or an unpinned install of a security-relevant package.
- **Severity:** major

### SEC-009: CORS, cookies and CSRF
- **Trigger:** CORS config, cookie options, session or auth config changes
- **Question:** Did the change loosen who can call the API or read cookies?
- **PASS requires:** explicit allowed origins; `HttpOnly` / `Secure` / `SameSite` on auth cookies; CSRF protection for cookie-auth mutations.
- **FAIL when:** `*` origins with credentials, auth cookies readable by JS, or cookie-authenticated POSTs without CSRF protection.
- **Severity:** major

## Repo-specific rules
Repo-specific rules live in the repo's `.claude/skills/review-pr/references/pass-3-security.md`. Add a card there whenever a bug slips past review.
