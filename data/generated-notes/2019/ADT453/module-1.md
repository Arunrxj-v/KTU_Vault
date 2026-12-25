# Information Extraction And Retrieval (ADT453) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module introduces information retrieval (IR): the retrieval problem, ad-hoc retrieval versus filtering, user interaction with retrieval models, evaluation metrics, query protocols, inverted files and the logical view of documents.

## What information retrieval is
IR is the task of finding material (usually documents) of an unstructured nature that satisfies an information need from within large collections. It differs from database search because the query is vague and the match is ranked rather than exact.

## Ad-hoc retrieval vs filtering
Ad-hoc retrieval answers one-off queries against a static collection, with the query changing each time. Filtering watches a stream of incoming documents for a stable information profile (e.g. "notify me of new papers on IR"), so the profile is fixed while documents arrive. Ad-hoc retrieval is query-driven; filtering is document-driven. The user interacts with the retrieval model by posing a query, inspecting ranked results, and reformulating, clicking or giving relevance feedback, which may update the query or profile.
**Past KTU question:** What is ad-hoc retrieval, and how does it differ from filtering in Information Retrieval? Briefly explain how the user is interacted with the retrieval model.

## Recall and precision
With TP relevant retrieved, FP non-relevant retrieved, FN relevant not retrieved: precision = TP/(TP+FP) - the fraction of retrieved documents that are relevant; recall = TP/(TP+FN) - the fraction of relevant documents that were retrieved. They trade off: returning more documents raises recall but usually lowers precision. F1 = 2PR/(P+R) combines them, and average precision summarises a ranked list.
**Past KTU question:** What is recall and precision in evaluation metrics of IR?

## Query protocols
Common query protocols include the Boolean protocol (terms combined with AND, OR, NOT), the ranked/free-text protocol (natural-language bag of words, results ordered by score), proximity or phrase queries, field-restricted queries (title:, author:), and structured query languages such as SQL-like IR query languages. Each defines what the system accepts and how results are presented.
**Past KTU question:** Briefly explain any three Query protocols.

## Inverted files
An inverted file (inverted index) maps each term to a posting list of document ids (and optionally term frequencies and positions) where it occurs. A vocabulary or dictionary holds terms and pointers to postings. It supports fast term lookup and ranked scoring, but costs storage and update effort.
**Past KTU question:** What do you mean by an Inverted File?

## Logical view of documents
IR systems treat a document as a logical unit - often a set or bag of terms after preprocessing - rather than as raw bytes. This logical view lets the system match queries against documents independent of file format, and supports fields (title, abstract, body) as sub-documents.
**Past KTU question:** Discuss the importance of a logical view of documents in the context of IR.

## Properties of multimedia data formats
Multimedia IR deals with images, audio and video: high volume, continuous or multi-dimensional features, the semantic gap between low-level features and user concepts, the need for feature extraction and special similarity measures, compression and format heterogeneity (JPEG, MP3, MP4).
**Past KTU question:** What are the properties of multimedia data formats?

## Evolution of IR systems in libraries
Library IR evolved from printed catalogues and card indexes, through online bibliographic databases (boolean search, controlled vocabulary), to CD-ROM and OPAC systems, and then to web-scale search with natural language, ranking and recommendation. Each generation added richer querying, larger collections and better user interfaces.
**Past KTU question:** Explain the evolution of information retrieval systems in libraries, highlighting the key features of each generation.

## Quick self-check
1. Give one difference between ad-hoc retrieval and filtering. - In ad-hoc retrieval the query changes while the collection is fixed; in filtering the profile is fixed while documents arrive.
2. If 8 of 10 retrieved documents are relevant and 12 relevant documents exist, what are precision and recall? - Precision 0.8, recall 8/20 = 0.4.
3. What does a posting list store? - The document ids (and positions/frequencies) where a term occurs.
