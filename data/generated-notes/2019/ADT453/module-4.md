# Information Extraction And Retrieval (ADT453) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers web search: crawling and crawler capabilities, web architectures, link analysis with PageRank, web directories, browsing models and the types of web queries.

## Crawling and crawler types
A crawler (spider) starts from seed URLs, fetches pages, extracts links and adds them to a frontier, repeating under politeness rules. Types include general/broad crawlers (whole web), focused or topical crawlers (a subject), incremental crawlers (refresh changed pages), distributed crawlers (many machines), and deep-web crawlers (forms behind search interfaces).
**Past KTU question:** What is crawling? Explain different types of crawling techniques.

## Features a crawler provides
Robots.txt compliance and politeness delays, URL frontier management, deduplication and canonicalisation, link extraction, page storage, freshness scheduling, scalability across machines, and configurability (depth, domain limits, content types).
**Past KTU question:** What are the features that crawler provides?

## Centralized vs distributed web architecture
Centralized: one server holds the index and serves all requests - simple, consistent and easy to maintain, but a bottleneck with a single point of failure and poor latency for distant users. Distributed: indexes and content are spread over many nodes or regions - scalable, fault tolerant and closer to users, at the cost of complexity, replication and consistency management.
**Past KTU question:** Differentiate between Centralized and Distributed web architecture.

## PageRank
PageRank treats a hyperlink as a vote and computes a page's importance from the importance of pages linking to it:
PR(A) = (1-d)/N + d · Σ PR(Ti)/C(Ti), where Ti links to A, C(Ti) is Ti's out-degree, N the number of pages and d ≈ 0.85 the damping factor.

Example with A→B, A→C, B→C, C→A: starting from PR = 1/3 each, the first iteration gives PR(A) = 0.05 + 0.85(1/3) ≈ 0.333, PR(B) = 0.05 + 0.85(1/3)/2 ≈ 0.192, PR(C) = 0.05 + 0.85(1/3/2 + 1/3) ≈ 0.475. Repeating until values stop changing yields the final ranks; C receives the most votes here.
**Past KTU question:** Explain Page Rank with example.

## Web directories and combining search with browsing
Directories are human-curated topic hierarchies (old Yahoo!, DMOZ) that let users browse categories. Modern systems combine both: a search box plus faceted/topic navigation, so a query can be refined by browsing categories, and a category page offers search within it.
**Past KTU question:** Write a note on web directories. How to combine searching with browsing?

## Informational queries
Web queries are often classified as navigational (go to a known site), informational (learn about a topic) and transactional (perform an action). An informational query, e.g. "what is page rank", seeks content on a subject; the engine should return diverse, authoritative explanatory pages rather than a single home page.
**Past KTU question:** What is informational query in web search?

## Models of browsing
Browsing models include hierarchical browsing through a directory tree, hypertext browsing by following links, and query-based browsing using facets or filters. Each suits different user goals: hierarchy for exploration, hypertext for serendipity, facets for narrowing large result sets.
**Past KTU question:** Explain different models of browsing in detail.

## Quick self-check
1. What does robots.txt control? - Which paths a crawler may fetch and how politely.
2. In PageRank, what does a link from a high-rank page do? - It transfers more importance to the target, diluted by the source's out-degree.
3. Classify "buy a laptop" as a query type. - Transactional.
