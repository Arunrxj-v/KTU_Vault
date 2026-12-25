# Bioinformatics (CS465) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module studies exact and approximate string matching structures that make biological search fast. Keyword trees and suffix trees index a text so that patterns can be found without rescanning it, and these indexes underlie repeat finding and heuristic similarity search.

## Combinatorial pattern matching
The problem: given a text $T$ of length $n$ and a pattern $P$ of length $m$, report all positions where $P$ occurs. Naive matching is $O(nm)$ in the worst case. Biology motivates better methods because genomes are huge and queries are frequent.
- Preprocess the text (index structures: suffix trees) or the pattern (automata, KMP) to trade memory for speed.
- Matching is exact only when sequences are identical; biology usually needs approximate matching.

## Repeat finding
Repeats are substrings occurring more than once in a genome (e.g. tandem repeats, transposons, duplicated genes).
- A repeat of length $k$ appears as two or more occurrences; the longest repeated substring is the deepest internal node of a suffix tree with at least two leaves below it.
- Repeat finding is used for genome assembly (repeats confuse overlaps), for detecting regulatory elements, and for masking repeats before database search.
- Algorithms: suffix-tree traversal, suffix arrays plus LCP arrays, and k-mer counting for short repeats.

## Keyword trees (tries)
A keyword tree stores a set of patterns:
- Each edge is labelled with one character; the path from the root spells a prefix.
- Each pattern ends at a terminal node.
- Insertion takes $O(m)$ per pattern; searching a text takes $O(n \cdot \text{matching path})$ with naive navigation, or linear time with failure links (Aho-Corasick automaton).
- Applications: multi-pattern matching, dictionary of motifs, and the first step of suffix tree construction.
- Memory is the drawback: a node per distinct prefix can be large.

**Exam tip:** Draw a keyword tree for {he, she, his, hers}; it is a standard small example.

## Suffix trees
A suffix tree of text $T$ (with a terminator `$`) is a compact trie of all suffixes:
- Every suffix corresponds to exactly one leaf; edges are labelled with substrings and no two edges from a node start with the same character.
- It has at most $n$ leaves and $O(n)$ nodes, so size is $O(n)$; naive construction is $O(n^2)$, Ukkonen's algorithm is $O(n)$.
- Searching $P$ takes $O(m)$ and reports all occurrences in $O(m + \text{occ})$ time.
- Applications: exact pattern matching, longest common substring between two texts, longest repeated substring, finding all maximal repeats, and matching statistics for alignment.

## Heuristic similarity search
Exact indexes do not handle mismatches well, so heuristic search (as in BLAST/FASTA) is used:
1. Index the database (or the query) into short words or k-mers.
2. Seed: find exact short matches (hits).
3. Extend: score diagonals or HSPs, allowing mismatches and gaps.
4. Evaluate: keep hits above a score or E-value threshold.
- The seed-and-extend strategy sacrifices guaranteed optimality for speed; it may miss weak similarities.
- Filtering by low-complexity masking reduces spurious hits.

## Approximate pattern matching
Find occurrences of $P$ in $T$ with at most $k$ errors (substitutions, insertions, deletions).
- Dynamic programming computes edit distance for every text position; $O(nm)$.
- The k-band around the main diagonal limits the DP to $O(kn)$ time when $k$ is small.
- Suffix trees support approximate matching by backtracking over the tree with an error budget, pruning when the budget is exceeded.
- The q-gram filter discards regions with too few matching q-grams before exact verification.
- Applications: read mapping against a reference genome, primer matching, and motif search.

## Quick self-check
1. **How many leaves does a suffix tree of a text of length n have?** Exactly $n$ (one per suffix), with $O(n)$ total nodes.
2. **What is a keyword tree?** A trie storing a set of patterns, with one character per edge and terminal nodes marking pattern ends.
3. **What is the seed-and-extend strategy?** Find exact short matches, extend them with mismatches and gaps, then evaluate their significance.
