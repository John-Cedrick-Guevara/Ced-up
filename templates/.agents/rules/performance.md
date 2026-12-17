# Performance

**Client** (targets at the 75th percentile)
- LCP ≤ 2.5s, INP ≤ 200ms, CLS ≤ 0.1.
- No long synchronous work in event handlers. Heavy computation belongs on the server or in a worker.
- Every async action shows feedback in the next frame: pending state, spinner under 1s, skeleton beyond. Skeletons reserve the final size so layout doesn't shift.
- Lazy-load what isn't needed for the first view. Keep the bundle within its budget.

**Server**
- Keep request latency low (p95 under ~500ms). Slow or external work (emails, reports, media, third-party calls) goes to a background job; return a pending status the client can poll.
- Set a timeout on every outbound call and a deadline on every request. Pass the remaining deadline downstream.
- Retry only retriable errors, with exponential backoff plus jitter and a capped attempt count. Retry at one layer only.
- Bound work per request: maximum items, batch size, payload size.

**Database**
- No N+1 queries: load related data in one query or a batched one.
- Every list is paginated with a server-enforced max page size. Use keyset (cursor) pagination with a unique tie-breaker in `ORDER BY`, not `OFFSET`.
- Index columns used in filters, joins, and sort order. Don't wrap indexed columns in functions in `WHERE`.
- Select only the columns you need; filter and aggregate in the database.

**Caching**
- Every cacheable response sets `Cache-Control` explicitly.
- Fingerprinted static assets: `public, max-age=31536000, immutable`. HTML and API responses: `no-cache` plus `ETag`. Personalized: `private`. Sensitive: `no-store`.
- Every app-level cache names its invalidation trigger. No trigger, no cache.

**Measure.** Profile or read the query plan before and after an optimization; keep it only if the number improved.

<!-- Sources: web.dev Web Vitals and INP; MDN HTTP caching; web.dev HTTP cache; use-the-index-luke.com; Google SRE book, Addressing Cascading Failures; Heroku background jobs; Django DB optimization. -->
