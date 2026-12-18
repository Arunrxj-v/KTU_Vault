# Security

## Implemented

| Control | Implementation |
|---|---|
| Authentication | Google OAuth (Authlib/OpenID Connect) + signed HTTP-only session cookie (itsdangerous, 30-day max age) |
| Session integrity | Signed tokens, `HttpOnly`, `SameSite=Lax`, `Secure` when `APP_ENV=production` |
| Authorization | Server-side `require_admin` dependency; every admin route re-checks the role |
| SQL injection | SQLAlchemy Core/ORM with bound parameters; no string-built SQL from user input |
| XSS | React auto-escaping; Markdown rendered without raw-HTML passthrough; no `dangerouslySetInnerHTML` |
| CSRF | `SameSite=Lax` cookie + JSON-only state-changing API; no cross-site form posts accepted |
| Input validation | Pydantic request models; enums for progress statuses; bounded pagination |
| Secrets | `.env` only, git-ignored; `.env.example` holds no secrets; OAuth secrets never sent to the browser |
| Data isolation | Every user-scoped query filters by the session user id |
| Prompt injection | Academic documents are treated as untrusted text; the answer engine only writes answers, never executes document content; no tool execution from model output |
| Audit logging | `admin_audit_logs` for admin mutations |
| Account deletion | `DELETE /api/auth/account` removes personal rows and soft-deletes the identity |
| Backups | See `BACKUP_RECOVERY.md` |
| Dependency checks | Dependencies pinned via requirements/lockfile; run `pip-audit`/`npm audit` before releases |

## Deployment posture

- All services bind to `127.0.0.1` by default. Nothing is exposed publicly without approval.
- PostgreSQL and Redis are not reachable from the network outside localhost.
- Development sign-in is disabled whenever `APP_ENV=production`.

## Known gaps (do not treat as done)

- API rate limiting middleware is not yet implemented (planned; behind a reverse proxy now).
- Admin document **upload** endpoint is not yet implemented; documents are ingested by pipeline.
- No CSRF token is used because all mutating endpoints are JSON with a SameSite cookie; add
  double-submit tokens if browser form posts are introduced.
- Automated dependency scanning is a documented step, not a scheduled job.
- HTTPS depends on the reverse proxy (documented, not yet deployed).

## Reporting

This is a private deployment. Contact the deployment owner for security issues.
