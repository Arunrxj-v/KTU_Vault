# Bioinformatics (CST468) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module is devoted to combinatorial pattern matching in biological sequences: repeat finding, keyword (trie) trees, suffix trees, heuristic similarity search and approximate pattern matching.

## Combinatorial pattern matching and repeats
- **Combinatorial pattern matching** deals with exact and approximate occurrences of patterns in strings, using combinatorial structures rather than statistical models - the algorithmic core of sequence analysis.
- Applications: restriction sites, motifs, primer binding sites, and repeats.
- **Repeat finding:** identify repeated substrings in a genome - tandem repeats (microsatellites, minisatellites) and dispersed repeats (transposons, gene families). Repeats matter for genome assembly, disease (repeat expansion), and evolution.
- Naive repeat search is O(n²); efficient solutions use suffix trees or suffix arrays.

## Keyword trees (tries)
- A **keyword tree** (trie) stores a set of patterns: each edge is labelled with a character, the root is empty, and each pattern corresponds to a path ending in a marked node.
- Insertion of a pattern of length `m` takes O(m); search for a text of length `n` takes O(n) regardless of the number of patterns.
- Used as the first stage of the Aho-Corasick automaton for multi-pattern matching, and as the basis of suffix trees.

## Suffix trees
- A **suffix tree** is a compressed trie of all suffixes of a string; each leaf represents a suffix, edges carry substrings, and internal nodes represent repeats.
- Properties: `O(n)` leaves for a string of length `n`, and total size O(n) when built with `n` distinct suffixes (a terminal sentinel `$` avoids suffix-prefix confusion).
- A **suffix array** is the sorted list of suffix starting positions - more memory-efficient than a tree.
- Construction: Ukkonen's algorithm builds a suffix tree in O(n) time.
- Uses: exact pattern matching in O(m) (find the pattern path, then report all leaves), longest common substring, repeat discovery, and data compression.

**Exam tip:** Draw the suffix tree for a short string (e.g., "banana$") - exams love the small worked example.

## Heuristic similarity search
- Large databases make exact dynamic-programming search too slow, so heuristic algorithms filter and verify candidates.
- **Seeding:** find short exact matches (k-mers) between query and database.
- **Extension:** extend seeds into high-scoring segments (HSPs) with a scoring matrix and X-drop criterion.
- **Evaluation:** assess significance with E-values (as in BLAST/FASTA).
- Trade-off: heuristics are much faster but may miss true homologs (sensitivity) or report chance hits (specificity).
- Index structures (suffix arrays, FM-index/Burrows-Wheeler transform) accelerate seeds, as used by modern aligners.

## Approximate pattern matching
- Find a pattern in a text allowing up to `k` errors (mismatches/insertions/deletions).
- **Dynamic programming:** the edit-distance matrix between pattern `P` and text `T`; a match ending at position `j` if `D(m, j) ≤ k` - O(mn) time.
- **Filtering algorithms:** q-gram counting (a pattern with `k` errors shares at least `m - qk + 1` q-grams with the text), pigeonhole principle (split into `k+1` pieces, at least one must match exactly), suffix-tree-based backtracking (adaptive exact search).
- Applications: read mapping to a reference genome, primer design, sequencing-error correction.

**Exam tip:** State the pigeonhole principle version: with `k` errors, split the pattern into `k+1` parts; at least one part occurs exactly.

## Quick self-check
1. What is a trie? — A tree storing strings by character-labelled edges, one path per pattern.
2. Time to search a pattern of length m in a suffix tree? — O(m) plus the time to report occurrences.
3. Which principle underlies the split-based approximate matching? — Pigeonhole: k+1 pieces, at least one exact.

