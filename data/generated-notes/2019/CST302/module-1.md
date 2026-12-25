# Compiler Design (CST302) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces the structure of a compiler: how a source program is analysed and translated, the phases of the pipeline, and the tools used to build compilers. It also covers bootstrapping and lexical analysis in detail.

## Analysis and Synthesis Phases
A compiler has two broad parts. The **analysis phase** (front end) reads the source program, breaks it into pieces, builds an intermediate representation, and records identifiers in a symbol table while reporting errors. The **synthesis phase** (back end) takes that intermediate representation and constructs the target program.
- Analysis = understanding the source; synthesis = producing the target program.
**Exam tip:** A common question asks you to distinguish analysis (front end, machine-independent) from synthesis (back end, machine-dependent).

## Phases of a Compiler
Compilation is conventionally divided into six phases:
1. **Lexical analysis (scanner):** converts characters into tokens, stripping whitespace and comments.
2. **Syntax analysis (parser):** groups tokens into a parse tree according to the grammar.
3. **Semantic analysis:** checks meaning - type checking, scope resolution, undeclared identifiers.
4. **Intermediate code generation:** produces machine-independent IR such as three-address code.
5. **Code optimisation:** improves the IR for speed or size without changing behaviour.
6. **Code generation:** maps IR to target machine code, handling register allocation and instruction selection.

The first three phases plus part of the fourth form the *front end*; the rest form the *back end*, with the symbol table consulted throughout.

## Compiler Writing Tools
Hand-writing scanners and parsers is error-prone, so generators are widely used.
- **Lex/Flex** generate lexical analysers from regular-expression specifications.
- **Yacc/Bison** generate parsers from context-free grammars, typically producing LALR tables.
- **ANTLR** is an LL-based parser generator; other frameworks assist with code generation and data-flow analysis.

## Bootstrapping
**Bootstrapping** is building a compiler for a language using that language itself. Starting from a compiler for a subset, one compiles the full compiler source, then recompiles it to obtain a self-hosting compiler.
- Stage 1: build a minimal compiler for a subset.
- T-diagrams (tombstone diagrams) model these combinations.
**Exam tip:** Be able to draw a T-diagram showing compiler C1 producing C2, then C2 compiling itself.

## Role of the Lexical Analyser
The scanner is the interface between the raw character stream and the parser. It reads characters, groups them into lexemes, and returns tokens of the form (token-name, attribute-value).
- Recognises keywords, identifiers, literals, operators and punctuation.
- Reports lexical errors such as illegal characters.
- Enters identifiers in the symbol table and passes the entry index as the attribute.


## Input Buffering
Scanners buffer input to avoid re-reading for lookahead.
- **One-buffer scheme:** pointers `lexemeBegin` and `forward`, with a sentinel `eof` at the end to reduce bound checks.
- **Two-buffer scheme:** one half is refilled while the other is scanned, with `eof` sentinels at the boundary.
**Exam tip:** Explain why the sentinel reduces the number of comparisons per input character.

## Specification of Tokens
Tokens are specified with regular expressions over an alphabet, then turned into recognisers.
- **Regular expressions** denote sets of strings using union `r|s`, concatenation `rs`, closure `r*`, `r+` and optional `r?`.
- **Regular definitions** name expressions for reuse, e.g. `digit` then `num = digit+`.
- The scanner applies longest match (maximal munch); keywords are reserved and win over identifiers.

## Recognition of Tokens
Recognition decides which token pattern accepts each lexeme.
- Combine the regular expressions into an **NFA**, convert it to a **DFA** by subset construction, then simulate the DFA.
- A **transition diagram** shows states as nodes and character tests as edges; double circles are accepting states.
- Simulation tracks the current state, reads characters, and remembers the last accepting position for backtracking.
**Exam tip:** Given token regexes, construct the NFA, subset-construct a DFA, and simulate it on a sample lexeme.

## Quick self-check
1. *Which phases belong to the front end?* - Lexical analysis, syntax analysis and semantic analysis.
2. *What is bootstrapping?* - Building a compiler for a language using a compiler written in that language until it is self-hosting.
3. *How does the scanner decide between `if` as a keyword or an identifier?* - Longest match applies first, and keywords take priority over the identifier pattern.
