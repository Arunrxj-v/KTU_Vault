# ECE Data-Collection Report

Branch: Electronics and Communication Engineering (ECE), KTU SupplyPrep
Date: 2026-12-18
Scope: ECE curriculum documents for the 2016, 2019 and 2024 schemes, plus a bounded
set of ECE S5 (2019 scheme) question papers.

## Sources found

| Scheme | Source | Organization | Access |
|---|---|---|---|
| 2016 | `bji.ac.in/documents/syllabus/ece/B.Tech-ECE-Curriculum-KTU-2015-Scheme.pdf` | Bishop Jerome Institute (KTU-affiliated) | public PDF |
| 2016 | same document mirrored at `web.sjcetpalai.ac.in`, `mesitam.ac.in`, `mbcet.ac.in` | KTU-affiliated colleges | public PDF (identical SHA-256) |
| 2019 | `202.88.225.92/xmlui/.../ECE Curriculum-B.Tech 2019 Scheme.pdf` | KTU digital library (DSpace) | public PDF |
| 2019 | `ece.cet.ac.in/.../2019_B.Techregulation-1_compressed.pdf` | College of Engineering Trivandrum | public PDF |
| 2019 | `prepktu.in/papers/ece/s5/...` | PrepKTU community archive | public PDF |
| 2024 | `ece.cet.ac.in/.../2024_Electronics-and-Communication-Engineering-2_compressed.pdf` | College of Engineering Trivandrum | public PDF |
| 2024 | `fisat.ac.in/.../B_Tech-KTU-2024-ECE-Syllabus.pdf` | FISAT (KTU-affiliated) | public PDF |
| 2024 | `gecbh.ac.in/uploads/Electronics and Communication Engineering scheme.pdf` | GEC Barton Hill (KTU-affiliated) | public PDF |
| 2024 | `ece.cet.ac.in/.../B.TechRegulations_2024-1_compressed.pdf` | College of Engineering Trivandrum | public PDF |

The official KTU syllabus page (`https://ktu.edu.in/academics/syllabus`) was fetched but is a
JavaScript app that serves no direct document links, so it could not be harvested. No login,
CAPTCHA, paywall or robots restriction was bypassed anywhere.

## Files downloaded

Total: **38 PDFs, ~61 MB**, all recorded in `data/raw-stage/ece/metadata.json`
(38 records, `verification_status: "pending"`).

| Scheme | PDFs | Size | Contents |
|---|---|---|---|
| 2016 | 1 | 244 KB | ECE curriculum S3–S8 (8-page structure only; no module-level syllabus) |
| 2019 | 33 | 46 MB | ECE curriculum S1–S8 (KTU DSpace), 2019 B.Tech regulations, 31 S5 question papers |
| 2024 | 4 | 15 MB | Full ECE syllabus (CET mirror, 363 pp; FISAT mirror, 555 pp), curriculum structure (GECBH), 2024 regulations |

Deduplication: the four 2016 mirrors were byte-identical (SHA-256
`c6ac2ef6…`); one copy is kept and the mirrors are noted in `metadata.json`.
No existing file was overwritten.

Question papers: 31 unique PDFs for ECT301, ECT303, ECT305 and ECT307
(22 labelled Regular, 9 Supplementary in the archive's rendered sections).
Exam type for a few files is ambiguous because the archive lists some papers in
both sections; labels follow the rendered section headings.

## Schemes covered

- **2016** – curriculum structure only.
- **2019** – curriculum, regulations and S5 question papers.
- **2024** – full syllabus (two mirrors), curriculum structure and regulations.

## Subjects discovered

- **2019 curriculum** (heuristic table extraction, 65 entries): ECE S3–S8 core sequence
  ECT201–ECT402/ECL201–ECL411 plus labs, minors (ECT251–ECT256, ECT351–ECT356),
  honours (ECT272–ECT479), MAT/HUT/MCN courses and project courses.
- **2016 curriculum** (42 entries): EC201–EC492 core/lab/elective sequence plus MA/HS courses
  (S3–S8; non-departmental electives from other branches are also listed in the document).
- **2024 curriculum** (91 entries): PCECT/PBECT/PEECT/OEECT core, PBL, elective and lab codes
  (e.g. PCECT205 Network Theory, PCECT402 Signals and Systems, PCECT403 LIC),
  GY/GB/GX/UC common courses and HMC courses.

Exact code/name lists are in `data/raw-stage/ece/<scheme>/syllabus-parsed-*.txt`.

## Shared subjects skipped

The central registry was checked read-only before processing. It currently contains only
CSE S3–S8 subjects (CST3xx/CST4xx/CSL3xx/CSD334). **No shared S1/S2 subjects are registered
yet, so none were skipped as "already owned".** Common branch-agnostic courses
(MAT201, HUT300, MCN301, EST200, etc.) were deliberately not downloaded as individual
documents, since they are likely to be owned centrally; they only appear inside the
curriculum PDFs.

## Inaccessible / missing resources

- KTU official syllabus portal: JS app, no direct PDF links (not bypassed).
- ktustudents.in / ktunotes.in / ktumagic.in individual subject PDFs: Google Drive links
  (`drive.google.com`), i.e. permission-walled for bulk access – **not downloaded**.
- 2016 scheme: only the 8-page curriculum structure could be found; no module-level 2016
  ECE syllabus PDF was verified.
- 2024 scheme question papers: none collected (no verified public archive page used).
- 2016-scheme ECE question papers: not collected (bounded scope).

## Verification notes

- Every PDF was checked for the `%PDF-` magic bytes after download; failed downloads were
  discarded.
- Rates were limited to ≥1 s between requests (2 s used), with a polite User-Agent.
- `ingestion/syllabus_parser.py` is CSE-specific: it parsed **0 subjects** from every ECE
  curriculum. The outputs are saved honestly as `syllabus-parsed-*.txt` with a fallback
  heuristic course-code inventory and a note; some inventory rows may be merged/imperfect.
- No metadata claims a document exists unless the file is present on disk.
- An earlier ECE staging run is already committed in git HEAD. The working tree did not
  contain it at the start of this run; after re-collection, all 38 PDFs and
  `metadata.json` are byte-identical to HEAD (git reports no diff), which independently
  confirms the same sources and checksums. The `syllabus-parsed-*.txt` files were
  regenerated with a cleaner fallback inventory (code/name pairs instead of a bare
  code list) and differ from the HEAD versions.
- Redistribution: KTU documents remain KTU copyright, publicly accessible; PrepKTU papers
  have unknown redistribution status pending confirmation (`metadata.json`).

## Next actions

1. Verify each PDF's SHA-256 against `metadata.json` and mark `verification_status`.
2. Load the ECE curriculum PDFs into the registry (branch ECE, S1/S2 common subjects
   centrally) once DB writes are permitted.
3. Adapt `syllabus_parser.py` to the ECE index/footer format so module-level syllabus
   parsing works.
4. Collect ECE question papers for other semesters/schemes from PrepKTU if desired.
5. Confirm PrepKTU redistribution terms before using its papers beyond internal research.

## Summary

ECE collection completed for all three schemes: 38 public PDFs (~61 MB) staged under
`data/raw-stage/ece/` with full provenance metadata. 2016 has curriculum structure only,
2019 has curriculum + regulations + 31 S5 papers, 2024 has full syllabus + structure +
regulations. No access controls were bypassed, no shared subjects were re-downloaded, and
the CSE-specific parser's zero-result output is recorded honestly.
