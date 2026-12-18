# Data Sources

All sources are public and were accessed without bypassing authentication, CAPTCHAs,
paywalls or robots policies. Every downloaded file keeps its URL, organization, checksum
and download date in `data/manifests/dataset-manifest.json`.

| Source | Organization | Provides | Reliability | Notes |
|---|---|---|---|---|
| https://ktu.edu.in/ | APJ Abdul Kalam Technological University | schemes, regulations, syllabi, calendars | official | Some documents are served through a JS app and were not scraped. |
| https://prepktu.in/papers/... | PrepKTU (community archive) | regular + supplementary question papers | community | Discovery index for the QPs; publicly downloadable PDFs. |
| https://www.riet.net.in/2024/S5S6%20KTU%202019%20SCHEME.pdf | RGIIT (KTU-affiliated college) | official KTU 2019 CSE S5/S6 curriculum | official mirror | Same content as KTU's curriculum document. |
| KTU CloudFront CDN + KTU-affiliated college mirrors (see `data/raw-stage/me/metadata.json`) | KTU / colleges | ME curricula and syllabi for 2016, 2019, 2024 | official + mirror | 12 PDFs, 56.2 MB, SHA-256 verified. Staged, subject registration pending. |

## Redistribution status

Question papers are KTU examination documents publicly redistributed by third-party
archives. Their redistribution status is recorded as `unknown` and no claim of ownership is
made. The platform displays them for study with source attribution. If a rights holder asks
for removal, the document should be removed from public serving and the coverage report
updated.

## Collection rules applied

- Supplementary papers are kept separate from regular papers (section label on the source
  page + filename month/type + recorded metadata).
- Combined regular/supplementary exams would be labelled `Combined`; none are in the
  current dataset.
- Duplicate files are detected via SHA-256.
- No document was invented to fill a gap; missing resources are listed in
  `MISSING_RESOURCES.md`.
- Downloads are rate-limited (1 request/second minimum) with an identifying User-Agent.
