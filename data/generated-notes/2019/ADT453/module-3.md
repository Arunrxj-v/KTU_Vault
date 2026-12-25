# Information Extraction And Retrieval (ADT453) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers the indexing pipeline: document preprocessing, inverted index construction and lookup, and the standard test collections (TREC, CACM, ISI) used to evaluate IR systems.

## Document preprocessing
Typical pipeline: tokenisation → normalisation (case folding, accent removal) → stop-word removal → stemming/lemmatisation → duplicate detection. Applied to the sample text about an AI and Data Science student, tokenisation yields "I", "am", "studying", "in", ...; lower-casing gives "i", "am", "studying"; stop-word removal drops "i", "am", "in", "of", "the"; stemming reduces "studying" → "studi", "committed" → "commit", "solutions" → "solut". The result is a bag of index terms that feeds the inverted index.
**Past KTU question:** Explain the document preprocessing techniques with the help of the given document.

## Inverted index: structure and use
The index has a dictionary (term → pointer) and postings lists (doc id, frequency, positions). Indexing: parse each document, assign terms, append its id to each term's postings, optionally store positions for phrase queries. Searching: preprocess the query, look up each term, merge or score the postings (e.g. tf-idf cosine), return the top-k. Advantages: very fast term lookup and ranking; compression keeps it compact; supports Boolean and phrase queries. Disadvantages: expensive updates (postings must be rewritten), storage overhead, and the need for a vocabulary structure.
**Past KTU question:** Describe the inverted index structure in detail. Explain how indexing and searching are done using inverted index, and its advantages and disadvantages.

## Patterns in IE
Information extraction relies on patterns: token or word patterns, regular expressions over text, and structural patterns over markup (e.g. XML paths). Patterns can be handwritten, learned from examples, or statistical (sequences labeled by a model). Examples: the regex `[0-9]{2}-[0-9]{2}-[0-9]{4}` for dates, or "X was born in Y" for a birth relation.
**Past KTU question:** Explain different types of Patterns with examples.

## TREC collection
TREC (Text REtrieval Conference) provides standard test collections: documents, topics (queries), and relevance judgments (qrels) built by pooling systems' results and human assessors. It enables reproducible comparison of retrieval systems with metrics such as precision at k, MAP and nDCG, and established tracks for web, filtering, question answering and more.
**Past KTU question:** Explain TREC Collection in detail.

## CACM and ISI datasets
CACM is a small classic collection of computer science communications articles with queries and relevance judgments, widely used for teaching and algorithm comparison. ISI is a collection of information science abstracts used similarly. Both are small enough to experiment with full evaluation and are often used as benchmarks for vector and probabilistic models.
**Past KTU question:** What are CACM and ISI datasets, and how are they used in Information Retrieval?

## Quick self-check
1. Why is stop-word removal used? - Very frequent words carry little discriminative meaning and add index cost.
2. What does a postings list contain? - Document ids, optionally term frequency and positions.
3. What makes TREC evaluations reproducible? - Shared documents, topics and qrels with standard metrics.
