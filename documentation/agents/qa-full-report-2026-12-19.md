# Full QA report — 2026-12-19

Hosted target: https://arunhplap.tail9a7e23.ts.net:10000
Frontend build: `13Is_u7qVmqVM7_V4SFyw`
Method: automated backend tests, TypeScript check, HTTP route/API smoke,
throwaway-user end-to-end flow, database integrity queries, snippet asset fetch.
The throwaway user and its data were deleted afterwards.

## Passed

| Area | Result |
|---|---|
| Backend test suite | **24 passed** (`pytest tests/ -q`) |
| Frontend TypeScript | **passed** (`tsc --noEmit`) |
| Public routes | `/`, `/login`, `/dashboard`, `/onboarding`, `/subjects`, `/profile`, `/papers`, `/saved`, `/admin`, `/privacy`, `/terms` all **200** |
| Public API smoke | health, schemes, branches, subjects, recent papers, auth providers all **200** |
| Hosted snippet asset | PNG served through Funnel: **200**, `image/png` |
| Throwaway-user E2E | **19/19 passed** |
| Admin authorization | student received **403** on `/api/admin/stats` |
| Account cleanup | account delete **200**, session afterwards **401**, 0 QA users left |

The E2E flow covered: dev login, catalog load, onboarding save, backlog subjects
save/read, dashboard, question list, answer read, progress write, bookmark
add/read/remove, revision add/review, admin denial, session read and account delete.

## Database snapshot

| Item | Count |
|---|---:|
| Branches | 12 |
| Subjects | 721 |
| Examination papers | 1,671 |
| Questions | 27,217 |
| Stored answers | 26,813 |
| Questions without an answer row | 404 |
| Question snippets | 26,088 |
| Page fallbacks (not shown as snippets) | 1,129 |

The answer-generation run finished with an independent verifier **PASS**:
25,163 / 25,163 eligible questions answered, 912 / 921 predicted questions linked.
The 404 rows without answers are part of the 2,054 short/unusable OCR questions
documented by the run (1,650 answered, the remainder covered by ContentReviewJobs).

## Issues found

### 1. HIGH — public deployment uses development sign-in

`APP_ENV=development` and `DEV_AUTH_ENABLED=true` on the public Funnel URL.
`/api/auth/dev-login` accepts any email without verification. Anyone with the link
can create an account, and can sign in as an existing user if they know the email.

Recommendation: set `APP_ENV=production`, `DEV_AUTH_ENABLED=false`, and use the now
configured Google OAuth client. Keep dev sign-in for localhost only.

### 2. MEDIUM — marks exceed paper maximum on 210 papers

For 210 examination papers, the sum of extracted question marks is more than
120% of the paper's maximum marks. This points to duplicate/overlapping question
extraction or incorrect marks, and it affects progress and answer-depth quality.

### 3. MEDIUM — snippet quality is still mixed

1,129 questions have only a full-page fallback (hidden from the snippet UI).
The latest independent 50-sample review was 24 MATCH / 22 PARTIAL / 4 MISMATCH.
Most partials are upstream merged `question_text` rows, not crop failures.

### 4. LOW — answer coverage report can exceed 100%

Some subjects report more stored answers than "eligible" questions
(e.g. CE206 139/134). This is a denominator/reporting inconsistency; it should be
reconciled so coverage is trustworthy.

### 5. LOW — QA automation timeout

The first run of the recurring QA sweep hit its 900 s timeout. The job now uses
`subq-savant-1.4-free` with `ultra` reasoning and a 1,500 s timeout; the next run
still needs to prove it completes.

## Blocked

Full browser-driven UI testing could not run: the managed Chromium fails to launch
because `libatk-1.0.so.0` is missing on the host. Installing system libraries needs
operator approval. HTTP/API and data-layer testing above were used instead.
