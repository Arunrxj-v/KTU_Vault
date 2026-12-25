# Natural Language Processing (CST473) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module shifts from words to structure: how linguistic annotations are represented and how sentences are parsed. It covers context-free grammars, ambiguity, the CYK algorithm, and both transition-based and graph-based dependency parsing, ending with evaluation metrics for parsers.

## Annotating linguistic structures
Annotations add linguistic labels to text: part-of-speech tags, lemmas, chunks, named entities, syntactic trees, and dependency relations. Treebanks provide consistent annotated corpora for supervised learning. Annotation quality is measured by inter-annotator agreement (e.g., Cohen's kappa); ambiguous guidelines reduce agreement and hurt parsers trained on the data.

## Context-free grammars and constituency parsing
A CFG is G = (N, Σ, R, S): nonterminals N, terminals Σ, production rules R, and a start symbol S. Rules such as S → NP VP generate strings by derivation, and a derivation is displayed as a parse tree whose leaves are words and whose internal nodes are phrases (NP, VP). Constituency parsing recovers this phrase structure. Every CFG can be converted to Chomsky Normal Form (A → B C or A → a), which CYK requires.

## Ambiguity
Ambiguity arises when a sentence has more than one valid analysis: lexical ("book" as noun or verb), syntactic attachment ("I saw the man with the telescope"), coordination, and semantic or pragmatic ambiguity. The number of parses grows exponentially with sentence length, so parsers must rank analyses rather than enumerate all of them. Probabilistic CFGs attach probabilities to rules and choose the most likely tree.

## CYK parsing
The Cocke-Younger-Kasami algorithm parses strings with a CNF grammar by dynamic programming. A table π[i, j, A] stores the best score for nonterminal A spanning words i..j; the base case fills lexical rules, and longer spans combine two sub-spans for every rule A → B C. It runs in O(n³·|G|) time, is exact for CNF grammars, and is bottom-up.

## Dependency parsing
Dependency analysis links words by head → dependent relations with labels (subject, object, modifier), usually requiring each word to have one head, acyclicity, and connectivity; arc-crossing trees are called non-projective. It is well suited to free word order languages.

## Transition-based dependency parsing
A configuration has a stack, a buffer, and a set of arcs; actions are Shift, Left-Arc and Right-Arc (arc-standard), or Shift, Reduce, Left-Arc and Right-Arc (arc-eager). A classifier (e.g., a neural network or SVM) greedily predicts the next action, giving linear-time parsing. Errors can propagate because decisions are never revised.

## Graph-based dependency parsing
All possible trees are scored as the sum of arc scores, and the highest-scoring projective tree is found by the Eisner algorithm; for non-projective trees, Chu-Liu/Edmonds maximum spanning tree is used. It optimises globally and is slower but often more accurate than greedy transition-based parsing.

## Evaluation
Dependency parsers are scored with unlabelled attachment score (UAS) and labelled attachment score (LAS), the percentage of tokens with the correct head (or head and label). Constituency parsers use PARSEVAL precision, recall, and F1 over labelled brackets, plus exact-match accuracy. **Exam tip:** know which metric belongs to which parsing style.

## Quick self-check
1. Why is Chomsky Normal Form needed for CYK? CYK's recurrence combines exactly two child nonterminals (or one terminal), which CNF guarantees.
2. What is the difference between projective and non-projective dependency trees? Projective trees have no crossing arcs; non-projective trees do.
3. What does LAS measure? The percentage of tokens whose predicted head and dependency label both match the gold standard.
