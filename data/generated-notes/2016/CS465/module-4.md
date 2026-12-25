# Bioinformatics (CS465) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module introduces R as the working language for bioinformatics: the language basics, string and file handling, and the packages used for sequence alignment and database search. The emphasis is on writing small scripts that read biological data and interpret program output.

## R basics
- **Variables and assignment:** `x <- 5`, `name <- "gene1"`; R is dynamically typed and vectorised.
- **Data types:** numeric, integer, character, logical, and the compound types vector, factor, matrix, data frame, list.
- **Control flow:**
```r
if (nchar(seq) > 100) { print("long") } else { print("short") }
for (i in seq_along(reads)) { process(reads[i]) }
while (score > threshold) { score <- score - step }
```
- **Functions** are first-class: `gc_content <- function(s) (nchar(gsub("[AT]", "", s)) ... )`; vectorised operations avoid explicit loops.

## String manipulation and pattern matching
- `nchar`, `substr`, `paste`, `strsplit`, `toupper`, `gsub`/`sub`, `grepl`, `grep`, `regexpr`, `regmatches`.
- Regular expressions match biological motifs, e.g. start codons `"ATG"`, restriction sites `"GAATTC"`, or protein patterns.
```r
seq <- "ATGGCCATTGTAATGGGCCGCTGAAAGGGTGCCCGATAG"
codons <- substring(seq, seq(1, nchar(seq)-2, by = 3), seq(3, nchar(seq), by = 3))
table(codons)
```
- Pattern matching is the basis of motif search, restriction mapping and parsing headers.

## Arrays, lists and hashes
- `matrix()` and `array()` hold numeric data with dimensions; `apply()` family functions operate over margins.
- `list()` is a heterogeneous container, ideal for a record per sequence.
- Hashes are emulated by named vectors or `list`/environment with names: `counts[["ATG"]] <- 1`; packages such as `hash` provide true hash tables.
- A common pattern is a named list mapping gene IDs to sequences or scores.

## File handling and parsing output
- `readLines`, `read.table`, `writeLines`, `file()` connections, and `scan()`.
- Reading a FASTA file and building a named list:
```r
read_fasta <- function(path) {
  lines <- readLines(path)
  headers <- grep("^>", lines)
  seqs <- split(lines[-headers], cumsum(grepl("^>", lines))[-headers])
  setNames(lapply(seqs, function(s) paste(s, collapse = "")),
           sub("^>", "", lines[headers]))
}
```
- Parsing BLAST output: tabular output (`outfmt 6`) is easiest to read with `read.delim`; columns include query, subject, identity, alignment length, E-value and bit score. Filter by E-value and identity to interpret results.
- Interpreting output means ranking hits, checking coverage of the query, and distinguishing true homology from low-complexity matches.

## Packages for sequence alignment and search
- **Bioconductor** is a repository of bioinformatics packages for R, with `Biostrings` as a core package.
- **Biostrings** provides `DNAString`, `AAString`, reverse complements, pattern matching (`matchPattern`, `vmatchPattern`), pairwise alignment (`pairwiseAlignment`) and translation.
- **msa** performs multiple sequence alignment with ClustalW, Clustal Omega and Muscle backends.
- **FASTA/BLAST access:** `Biostrings` can read FASTA; `rentrez`/`RNCBI` query NCBI; `rBLAST` wraps BLAST searches locally.
- Always write scripts that are reproducible: fixed input paths, recorded package versions, and saved intermediate output.

**Exam tip:** A short FASTA parser plus a BLAST-table filter is the most typical R question; practise both.

## Quick self-check
1. **How do you store sequences of different lengths?** In a list, typically a named list mapping IDs to character strings.
2. **Which R function finds all occurrences of a DNA motif?** `matchPattern` in Biostrings (or `gregexpr` with a regular expression).
3. **Which BLAST output columns are used for filtering?** Identity, alignment length/coverage, E-value and bit score.
