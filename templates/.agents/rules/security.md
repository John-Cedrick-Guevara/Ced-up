# Security

**Access control** (OWASP A01, API1, API3, API5)
- Deny by default. Every route needs an explicit allow; anonymous access is an explicit allowlist.
- Authorize on the server, every request, through one central policy layer. UI hiding is never the check.
- Any endpoint taking an object ID loads it scoped to the caller and verifies ownership/relationship before read or write. Unauthorized IDs return not-found.
- Check role/permission per operation, especially admin and write methods.
- Allowlist writable and returned fields per role. Never bind a request body straight onto a model.

**Input and data** (A05, API10)
- Validate every input (path, query, header, body, file) against a schema at the boundary; reject unknown fields.
- Parameterized queries / safe ORM APIs only. Never build SQL, shell, or template strings from input.
- Treat third-party API responses as untrusted input.
- Server-side fetches of user-supplied URLs: allowlist scheme and host, block private and metadata IP ranges, re-check after redirects (SSRF).

**Auth and secrets** (A04, A07, API2)
- Verify tokens every request (signature, algorithm, expiry, audience). Invalidate sessions server-side on logout.
- Secrets only from env or a secret store. Never in code, client bundles, or logs.

**Abuse limits** (API4, API6)
- Rate-limit every endpoint; stricter on auth, signup, password reset, checkout, and expensive operations.
- Cap page size, request and upload size, and execution time.

**Config and supply chain** (A02, A03, A08)
- Explicit config: debug off, no stack traces to clients, CORS restricted to an origin allowlist, no default credentials.
- Commit a lockfile. Check advisories before adding or upgrading a dependency. Remove unused ones.

**Failure and logging** (A09, A10)
- Fail closed: if an auth check or policy lookup errors, deny. Roll back partial multi-step writes.
- Clients get generic errors; details go to server logs.
- Log auth events, access denials, and validation failures with user and request context, never secrets or personal data.

<!-- Sources: OWASP Top 10:2025, OWASP API Security Top 10:2023, OWASP Authorization Cheat Sheet. -->
