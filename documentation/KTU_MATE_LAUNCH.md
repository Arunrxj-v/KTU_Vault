# KTU Mate controlled launch

## Publication and operations

The public routes share the existing academic database. All public pages are server-rendered by Next.js. The backend builds a read-only projection per subject from current academic verification and approval fields. Source approval is required for extracted text. Original source links and notes also require explicit redistribution approval. Public figures are held back, including papers whose verified text depends on an embedded figure. Staff can review distribution decisions in the existing administration audit log. Withdrawn rights take effect on the next page request. Sitemap clients can hold a prior document for up to 60 seconds.

Only staff may approve source rights. The authenticated `PUT /api/admin/seo/documents/{id}/rights` endpoint accepts `publish`, `redistribution` and a written `evidence` field. Enter the actual permission or applicable licence. The same endpoint can withdraw permission using `publish: false`. Academic status fields continue to be maintained by the existing verification workflow. An approved source alone does not approve its papers or solutions.

Prepare an explicit rights inventory before launch, including original PDFs, notes and diagrams. Complete an independent review of the privacy and terms drafts, confirm the operator and contact address, and verify any applicable requirements for analytics. Use a real address for corrections, contact and takedown. The owner is responsible for authorising both the public deployment and indexation.

## Host configuration

Keep PostgreSQL, Redis, workers and OpenClaw private. Frontend requests to the public projection use `INTERNAL_API_URL` on the private service network. The example Caddy routing in `infrastructure/public` keeps this API internal and forwards application and OAuth routes on the same origin. Configure a public proxy rate limit for authenticated writes, analytics and resource/search requests and authenticate staging at the proxy. Staging uses `PUBLIC_INDEXING=false`. CDN caching may be applied to hashed static assets and the explicitly cacheable sitemap responses. Bypass the cache for HTML, cookies, API responses and authenticated routes.

Set `APP_ENV=production` for the public backend, keep development login disabled, and set a strong session secret. Set `FRONTEND_URL`, `BACKEND_URL` and the frontend build argument `NEXT_PUBLIC_API_URL` to the allowlisted HTTPS origin. Configure the Google callback to that origin’s `/api/auth/google/callback` and test the existing sign-in and return URL flow with an owner-approved Google account. Set `PUBLIC_BASE_URL` to the verified HTTPS origin. Enable `PUBLIC_INDEXING` only after production review.

Set `GOOGLE_SITE_VERIFICATION` to the Search Console HTML verification token if using URL-prefix verification. Confirm any DNS-based verification separately with the domain owner. Submit `/sitemap.xml` in Search Console and inspect one representative URL per template. Organic impressions, queries, clicks and index coverage are Search Console measurements. The optional `scripts/search_console_report.py` tool retrieves Search Analytics and URL Inspection results using an authorised property and a short-lived token with the `webmasters.readonly` scope. It has no credential dependency in the application. Keep report output outside the repository.

Usage analytics default to off. If the owner enables `PUBLIC_ANALYTICS`, visitors can opt in or withdraw on the privacy page. The first-party route accepts a fixed event vocabulary and a coarse arrival channel. Configure operational log retention and analytics aggregation before using this feature. Proxy access-log handling is separate from these event records.

## Verification and rollback

Use a loopback staging instance and a dedicated fixture database for rendered-page tests. Run the Python suite, TypeScript checks, dependency audit and frontend build. Start synthetic data with `.venv/bin/python scripts/serve_publication_fixture.py`. Start the production frontend build on loopback with the fixture port in `INTERNAL_API_URL`, `PUBLIC_BASE_URL=https://preview.example.org` and `PUBLIC_INDEXING=true`. Run `node frontend/scripts/check-public-http.mjs`. The check uses two concurrent requests against seeded content and reports local HTTP timings. `node frontend/scripts/check-public-mobile.mjs` measures lab LCP and layout shift with Playwright at a mobile viewport. These measurements cannot establish real-user Web Vitals or server capacity.

Record a database backup and the currently deployed frontend and backend image identifiers before any approved release. These changes add no database schema migration. Roll back container images and environment settings as a pair. Source-rights decisions are persistent in the shared database; use the rights endpoint and retain the decision history if a source must be withdrawn. Keep the prior image, database backup and audit artifacts available until the controlled-release checks pass.

Official references

- [Google Search Central sitemap requirements](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap)
- [Google Search Central robots directives](https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag)
- [Google Search Central breadcrumb structured data](https://developers.google.com/search/docs/appearance/structured-data/breadcrumb)
- [Google Search Central structured-data policies](https://developers.google.com/search/docs/appearance/structured-data/sd-policies)

- [Search Console Search Analytics API](https://developers.google.com/webmaster-tools/v1/searchanalytics/query)
- [Search Console URL Inspection API](https://developers.google.com/webmaster-tools/v1/urlInspection.index/inspect)
