# KTU Mate publication implementation

## Current milestone

Controlled-launch verification on Phase-2. The active `KTU-SupplyPrep` checkout contains the code. The separately running public process and OpenClaw workers were left running. The application has not been deployed or switched over.

## Delivered

- Centralized brand defaults, homepage, search, sign-in and navigation updates, manifest, favicons, Open Graph image, and owner-review policy and contact pages.
- Server-rendered directories and academic pages. Canonical subjects are scheme-aware, use stable record IDs, and link to shared content across branches. Old descriptive slugs resolve by stable ID and redirect permanently.
- Anonymous publication projection and protected legacy application APIs in production. Sources need recorded rights approval. Papers need verified provenance, paper and question integrity, marks and unique numbering. Answers must be approved and human verified. Withdrawal and academic repair states are re-evaluated on the next request.
- Question papers, verified solutions, official modules, topics, approved notes, verified YouTube links, historical topic coverage, exact repeated-question grouping, and marks filters.
- Breadcrumbs, canonical metadata, structured data, search noindex, per-subject sitemap segments, conditional HTTP responses and environment-controlled indexing.
- Admin rights decisions with an audit trail, review reasons, scheme and branch coverage, and per-subject diagnostic API. Optional first-party usage events and a read-only Search Console script.
- Proxy examples, web-only backend dependencies, limited local load and mobile testing, and release and rollback documentation.

## Verification

- Live database inspection used a read-only transaction. It found zero explicitly approved sources and zero eligible subjects. Synthetic fixtures verify paths and page behavior without authorizing academic material on the live system.
- Production frontend build, type checking, frontend metrics assertions, Compose configuration validation, and dependency audits for the frontend and web backend passed. The separate offline dependency set resolves Pillow 13.0.0 and has an open advisory. The web image excludes offline PDF processing packages.
- Loopback checks confirmed initial HTML, sitemap XML and ETags, canonical redirects, indexation controls, private cache headers and a 404 for missing pages. In 20 local requests at concurrency two there were no errors, with 121 ms median and 146 ms p95. The fixture counted four database queries for homepage coverage and nine each for the subject and paper routes. Observed process RSS was about 144 MiB frontend and 461 MiB fixture backend.
- Chromium at 375 px had no horizontal overflow on the homepage, subject and search views. Lab LCP was 124–256 ms and observed CLS was 0 across these three local pages. INP and real-user Web Vitals were not established.
- The 48-test publication, API and answer-verification run passed. The full suite finished with 241 passing tests and one failing live-data assertion for CST402 that expects 42 concepts while the active dataset returns 41. The test, metric calculation and live academic records were left intact.

## Remaining

- Owner approval and rights evidence for public academic material, an approved contact address and policy drafts, domain and OAuth verification, and permission to deploy and enable indexing.
- Real dataset verification after rights approval, the outstanding CST402 live-data regression, and supervised production security and performance checks. Rich public figures are held back until asset-specific review and delivery exist.
- Per-subject diagnostics are implemented. A persistent publication job queue, global crawl-history monitoring, automatic verified semantic grouping and production conversion reporting remain open.

Recovery and controlled-release procedures are in [KTU_MATE_LAUNCH.md](documentation/KTU_MATE_LAUNCH.md). No schema migration is required. Rights records use existing source and audit-log fields.
