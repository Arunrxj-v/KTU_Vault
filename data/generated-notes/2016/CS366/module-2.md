# NATURAL LANGUAGE PROCESSING (CS366) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the annotation and parsing layer of traditional NLP: how linguistic structure is annotated, how context-free grammars describe constituency, why ambiguity is pervasive, how CYK parsing works, how dependency parses are produced by transition-based and graph-based methods, and how parsers are evaluated.

## Annotating Linguistic Structures
Annotation attaches interpretable labels to text. Common layers are part-of-speech tags (e.g. Penn Treebank tags NN, VB, JJ), morphological features, named-entity tags in IOB format (B-PER, I-PER, O), constituency trees in treebanks, and dependency arcs labelled with grammatical relations (nsubj, dobj, amod). Clear guidelines and inter-annotator agreement matter because supervised parsers learn exactly these labels.

## Context-Free Grammars
A CFG is a four-tuple (N, Σ, R, S): non-terminals, terminals, productions and a start symbol. Example: S → NP VP; NP → Det N; VP → V NP; Det → "the"; N → "dog"; V → "chased". A derivation rewrites non-terminals starting from S until only terminals remain, yielding a parse tree. CFGs capture constituency and recursion but not agreement or long-distance dependencies.

## Constituency Parsing
Constituency parsing finds the phrase-structure tree of a sentence. Approaches include top-down and bottom-up search, chart parsing (CYK, Earley), and probabilistic CFGs that select the highest-probability tree. A PCFG attaches probabilities to productions and multiplies them along the tree, so the best parse maximises the product.

## Ambiguity
Ambiguity arises at several levels: lexical ("bank"), morphological, syntactic attachment ("I saw the man with the telescope"), coordination scope, and referential or semantic ambiguity. The number of parses grows rapidly with sentence length. Statistical scores, lexical features and context help disambiguate; failure to handle ambiguity leads to wrong analyses downstream.

## CYK Parsing
The CYK algorithm parses strings with a grammar in Chomsky Normal Form (A → BC or A → a). It fills a triangular table: cell [i, j] holds the non-terminals deriving words i..j; longer spans combine split points [i, k] and [k+1, j]. It is bottom-up dynamic programming with O(n³·|G|) time and O(n²·|G|) space. **Exam tip:** practise converting a small grammar to CNF and tracing the table by hand; that is a standard long-answer exercise.

## Transition-Based Dependency Parsing
A transition-based parser builds a dependency tree incrementally with a configuration (stack, buffer, set of arcs) and actions such as SHIFT, LEFT-ARC and RIGHT-ARC (arc-standard), or SHIFT, REDUCE, LEFT-ARC, RIGHT-ARC (arc-eager). A classifier (often a neural network over word embeddings and POS tags) greedily chooses each action. Parsing is linear-ish in sentence length but suffers from error propagation and greedy mistakes.

## Graph-Based Dependency Parsing
Graph-based parsers score every possible head-dependent arc and choose the tree maximising the total score. For projective trees, Eisner's dynamic-programming algorithm solves it in O(n³); for non-projective trees, the maximum spanning tree (Chu-Liu/Edmonds) algorithm is used. Scores come from features or neural representations. These parsers optimise a global objective and are often more accurate, at higher cost.

## Evaluation
Dependency parsers are scored with unlabeled attachment score (UAS: percentage of words with the correct head) and labeled attachment score (LAS: correct head and label); a related measure is labeled accuracy. Constituency parsers are evaluated with labelled bracketing precision, recall and F1 over spans against a gold treebank. Parsers are usually compared on a standard test split, with punctuation handling stated explicitly.

## Quick self-check
1. What restriction must a grammar satisfy for CYK? It must be in Chomsky Normal Form, with productions A → BC or A → a (plus optional start-symbol handling).
2. Give an example of attachment ambiguity. "I saw the man with the telescope" can mean I used the telescope, or that the man had one.
3. What is the difference between UAS and LAS? UAS checks only the head word; LAS also requires the dependency label to be correct.
