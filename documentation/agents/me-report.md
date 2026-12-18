# Mechanical Engineering (ME) Data-Collection Report

- **Agent:** ME data-collection subagent
- **Branch owned:** Mechanical Engineering (`me`) only
- **Date:** 2026-12-18
- **Output tree:** `data/raw-stage/me/`
- **Metadata:** `data/raw-stage/me/metadata.json` (one entry per PDF)

## Sources

| Source | Organization | What was used |
|---|---|---|
| https://ktu.edu.in/ | APJ Abdul Kalam Technological University | Attempted first. The portal is a JavaScript single-page app with no directly accessible document URLs; its CAPTCHA/API path was **not** used. |
| https://me.cet.ac.in/downloads.php | College of Engineering Trivandrum, Mechanical Engineering Dept. (KTU-affiliated) | 2019 ME curriculum, 2019 ME syllabus, 2019 B.Tech regulation, 2024 ME curriculum, 2024 ME S3-S8 syllabus, 2024 first-year Group C (ME & IE) syllabus, 2024 academic regulations |
| https://sjcetpalai.ac.in/ | St. Joseph's College of Engineering and Technology, Pala (KTU-affiliated) | 2016 ME S3-S8 curriculum (mirror of KTU document) |
| https://adishankara.ac.in/ | Adi Shankara Institute of Engineering & Technology, Kalady (KTU-affiliated) | 2016 ME S3-S8 detailed syllabus |
| https://carmelcet.in/ | Carmel College of Engineering & Technology, Pala (KTU-affiliated) | 2016 modified first-year curriculum, 2016 scheme syllabus book |
| https://dnbca6q7do6n.cloudfront.net/ | KTU content CDN | First-year S1-S2 curriculum file |

All downloads were plain `curl -L --fail` of publicly served PDFs. No authentication, CAPTCHA, paywall, Drive permission wall or robots restriction was bypassed.

## Downloads

**12 PDFs, 56,214,228 bytes (56.2 MB / 53.6 MiB).** Per scheme: 2016 = 5 PDFs (13.3 MB), 2019 = 3 PDFs (24.9 MB), 2024 = 4 PDFs (18.1 MB).

| Scheme | File | Type | Bytes | SHA-256 (first 12) |
|---|---|---|---|---|
| 2016 | `2016/ktu-2016-btech-curriculum.pdf` | syllabus | 731,487 | `4dab0663e139` |
| 2016 | `2016/ktu-2016-me-s3-s8-curriculum.pdf` | syllabus | 239,785 | `2005dd9e9c6f` |
| 2016 | `2016/ktu-2016-me-s3-s8-syllabus.pdf` | syllabus | 1,983,073 | `1ebf26be46a1` |
| 2016 | `2016/ktu-2016-modified-first-year-curriculum.pdf` | syllabus | 687,837 | `ab615ef68ab0` |
| 2016 | `2016/ktu-2016-scheme-syllabus-final.pdf` | syllabus | 9,630,130 | `49d2c744149c` |
| 2019 | `2019/ktu-2019-btech-regulation.pdf` | regulation | 445,582 | `5e746d98fc17` |
| 2019 | `2019/ktu-2019-me-curriculum.pdf` | syllabus | 996,600 | `7b8c41bfa393` |
| 2019 | `2019/ktu-2019-me-syllabus.pdf` | syllabus | 23,432,539 | `4c38aaf0c3aa` |
| 2024 | `2024/ktu-2024-btech-academic-regulations.pdf` | regulation | 534,236 | `d79a4c068692` |
| 2024 | `2024/ktu-2024-first-year-group-c-me-ie-syllabus.pdf` | syllabus | 9,772,174 | `4d0d866a99f9` |
| 2024 | `2024/ktu-2024-me-curriculum.pdf` | syllabus | 482,046 | `dd8e16c304af` |
| 2024 | `2024/ktu-2024-me-s3-s8-syllabus.pdf` | syllabus | 7,278,739 | `7198e3c41249` |

Each file was opened with PyMuPDF after download to confirm it is a readable PDF (page counts: 2016 curriculum 8, 2016 ME syllabus 191, 2016 scheme book 284, 2019 curriculum 20, 2019 syllabus 521, 2024 curriculum 13, 2024 ME S3-S8 syllabus 447, 2024 first year 207).

## Schemes

- **2016** - course-structure curriculum plus two detailed syllabus documents (ME-specific and full B.Tech).
- **2019** - ME curriculum (S1-S8), 521-page ME syllabus, B.Tech regulation.
- **2024** - ME curriculum (S1-S8), 447-page ME S3-S8 syllabus, first-year Group C (ME & IE) syllabus, academic regulations.

## Subjects discovered

No parser-based subject list could be extracted (see Verification notes). The following counts come from a direct text scan of the ME curriculum PDFs for KTU course-code patterns, so they are **code-like tokens, not a verified subject catalogue**:

| Scheme | Unique code-like tokens | ME-prefixed codes | Examples |
|---|---|---|---|
| 2016 | 115 | 61 (`ME201`-`ME492`) | ME201 Mechanics of Solids, ME203 Mechanics of Fluids, ME301, ME401, ME492 |
| 2019 | 93 | 83 (`MET`/`MEL`/`MED`/`MEQ`) | MET201, MEL201, MET401, MED415, MEQ413 |
| 2024 | 82 | 53 (`PCMET`/`PCMEL`/`PCMEP`/`PCMES`/`PBMET`/`PEMET`) | PCMET205, PCMEL307, PBMET304, PEMET411 |

The non-ME codes in those documents are shared first-year courses (e.g. MA/HS/EST/GYMAT), mathematics and humanities courses, and open electives from other branches; they were counted but not claimed as ME subjects.

## Shared subjects skipped

The central PostgreSQL registry was queried read-only (SELECT only, no writes) at the start and again after collection:

- **31 subjects** exist centrally, all **2019 CSE** (`CST`/`CSL`/`CSD`) with `cse` curriculum mappings.
- **No ME subjects and no shared first-year subjects were present, so nothing was skipped as a central duplicate.** If the ECE/CSE agents register shared first-year subjects later, those rows should be deduplicated at registry load.
- The first-year documents collected here (`ktu-2016-modified-first-year-curriculum.pdf`, `ktu-2024-first-year-group-c-me-ie-syllabus.pdf`, and the S1-S2 curriculum) are flagged `shared_first_year: true` in `metadata.json`; they are shared across branches and are not ME-exclusive.

## Missing / inaccessible resources

- **Official KTU portal documents:** `ktu.edu.in` is a JS SPA; no document links were directly fetchable. No attempt was made to defeat the CAPTCHA-protected API.
- **Rajagiri 2016 ME syllabus** (`rajagiritech.ac.in/home/Academics/Syllabus/KTU/ME_Syllabus.pdf`): robots.txt says `User-agent: * / Disallow: /`, so it was **not** downloaded.
- **jcmcsiit.ac.in 2016 curriculum PDF:** returned HTTP 404.
- **ktunotes.in `/dl/`:** disallowed by robots.txt; not used.
- **2016 B.Tech regulation PDF:** not found on the selected mirrors; only 2019 and 2024 regulations were obtained.
- **Question papers / answer keys:** not collected in this pass; the task scope was curriculum documents. No official KTU answer keys are known to be published.
- **2016 first-year file ambiguity:** the CloudFront file is named `Btech-curriculam2016.pdf` but its text states "Curriculum for Semesters I and II 2015". It is recorded under 2016 with that caveat in `metadata.json`, and the separately collected "Modified Curriculum ... 2016" file is the 2016 first-year revision.

## Verification notes

- SHA-256, byte size and download date are recorded per file in `metadata.json`; `verification_status` is `pending` for every entry, and redistribution status is unconfirmed (copyright remains with KTU; no explicit licence was found).
- `ingestion/syllabus_parser.py` was run on every ME curriculum/syllabus PDF. It completed successfully but extracted **0 subjects in every case** (all `syllabus-parsed*.txt` outputs are 0 bytes). The parser's index regex (`INDEX_ROW`) and footer handling are tuned to the CSE curriculum layout, which does not match the ME documents. No subject, module or syllabus coverage is claimed from those outputs.
- No application source, database, Docker configuration or other branch's files were modified.

## Next actions

1. Adapt `syllabus_parser.py` (or add an ME index pattern) so the ME curriculum documents can be parsed; validate against the 2016 ME syllabus (191 pages) and 2024 ME S3-S8 syllabus (447 pages).
2. Manually reconcile the ME course codes above against the official KTU scheme pages or the curriculum tables before registering them.
3. Register verified ME subjects and curriculum mappings in the central registry through the normal (non-agent) ingestion path - no DB writes were made here.
4. Re-run shared-subject deduplication once first-year rows from other branch agents exist.
5. Confirm redistribution terms with KTU and update `verification_status` from `pending`.
6. Optionally collect ME question papers from public archives in a separate pass.
