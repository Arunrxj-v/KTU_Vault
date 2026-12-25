# Information Extraction And Retrieval (ADT453) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers classic retrieval models - Boolean, vector and structured text retrieval - plus the query forms users can write and the notion of cluster similarity used in IR.

## Boolean model
Documents and queries are sets of terms; a query is a Boolean expression built with AND, OR and NOT. A document is retrieved if it satisfies the expression, giving exact matching with no ranking. Advantages: simple, predictable, supports structured queries. Disadvantages: no relevance ranking, hard for users to formulate, and all retrieved documents are treated equally.
**Past KTU question:** Explain boolean model in detail.

A Boolean query is often represented as a parse tree. For "translation AND (syntax OR syntactic)": the root is AND, the left child is the term `translation`, and the right child is OR with children `syntax` and `syntactic`. Evaluating it retrieves documents containing "translation" plus either of the other two words.
**Past KTU question:** Construct a Boolean query and tree that retrieves all documents which contain the word 'translation' as well as either the word 'syntax' or the word 'syntactic'.

## Vector space model
Documents and queries become vectors of term weights (often tf-idf), and relevance is the cosine similarity between them. Advantages over the Boolean model: partial matching, ranked output, natural weighting of important terms, and an algebraic basis for feedback and clustering. Its weaknesses are the assumption of term independence and less transparent query semantics.
**Past KTU question:** What are the advantages of vector model over boolean model?

## Structured text retrieval and proximal nodes
Structured text retrieval matches queries against the structure of documents (chapters, sections, paragraphs, fields) rather than a flat bag of terms. Proximal nodes model the document as a tree of nested regions; a query specifies content conditions plus containment or proximity constraints between nodes, and the answer is the set of nodes satisfying them. This supports queries such as "a section about indexing that contains the phrase 'inverted file'".
**Past KTU question:** Explain Structured Text Retrieval model based on Proximal node.

## Query types in IR
Keyword queries are bags of terms scored by a model. Boolean queries use AND/OR/NOT with exact semantics. Context queries use phrase/proximity/field constraints to narrow meaning. Natural language queries are full sentences processed by stop-word removal, stemming and term weighting. Each type trades expressiveness against ease of use and ranking quality.
**Past KTU question:** Explain in detail the structure and functioning of keyword-based queries, Boolean queries, context queries and natural language queries in Information Retrieval.

## Clustering and similarity
Document clustering groups similar documents. Intra-cluster similarity measures how alike members of the same cluster are (ideally high); inter-cluster dissimilarity measures how different separate clusters are (ideally high). A good clustering maximises the first and the second simultaneously; the ratio of the two is a common quality criterion.
**Past KTU question:** Differentiate between Intra-cluster Similarity and Inter-cluster Dissimilarity.

## Quick self-check
1. Why does the Boolean model not rank results? - Every document satisfying the expression is retrieved without a relevance score.
2. What similarity measure is standard in the vector model? - Cosine similarity between weighted term vectors.
3. What do proximal nodes add to retrieval? - Structure-aware matching with containment and proximity constraints.
