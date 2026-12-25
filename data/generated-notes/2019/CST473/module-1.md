# Natural Language Processing (CST473) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module introduces NLP as a pipeline from raw text to linguistic meaning and covers the classic statistical tools that still underlie modern systems. It reviews text preprocessing, n-gram language models, Naive Bayes classification with sentiment analysis, and the evaluation measures used to compare systems.

## Introduction to NLP and stages of traditional NLP
Natural Language Processing is the study of computational methods for understanding and producing human language. Traditional NLP pipelines process text in stages: (1) text acquisition and segmentation, (2) tokenisation and normalisation, (3) morphological and lexical analysis (POS tagging, stemming), (4) syntactic analysis (parsing), (5) semantic interpretation, (6) discourse and pragmatic analysis, and (7) the application layer (translation, summarisation, dialogue).
Key points: each stage resolves a different kind of structure; later stages depend on earlier ones; errors propagate through the pipeline.

## Challenges in NLP
Language is ambiguous at many levels: lexical ("bank" = river or money), syntactic ("I saw the man with the telescope"), semantic, and pragmatic (sarcasm, irony). Other challenges are informal spelling and slang, code-switching, domain variation, data sparsity, long-distance dependencies, and the cost of labelled data. Evaluation is also hard because many outputs are valid but different.

## Basic text processing
Common steps are sentence splitting, tokenisation, case folding, stop-word removal, stemming (Porter: "studies" → "studi") and lemmatisation (dictionary form: "studies" → "study"). Regular expressions, edit distance, and character normalisation handle noisy text. **Exam tip:** be ready to distinguish stemming (crude suffix stripping) from lemmatisation (dictionary form using morphology).

## Common NLP tasks
Text classification, sentiment analysis, named entity recognition, part-of-speech tagging, parsing, machine translation, question answering, information retrieval, summarisation, and dialogue. Many tasks reduce to sequence labelling (per-token labels) or sequence-to-sequence mapping.

## N-gram language models
A language model assigns a probability to a word sequence: P(w1,…,wn) = Π P(wi | w1…wi-1). The Markov assumption limits the context to the previous k−1 words. For a bigram model, P(wi | wi-1) = count(wi-1, wi) / count(wi-1); a trigram model uses two words of context. Special tokens <s> and </s> mark boundaries. Unseen n-grams get zero probability, so smoothing (add-one/Laplace, backoff, interpolation) is essential. Models are evaluated by perplexity on held-out text.

## Naive Bayes for text classification and sentiment analysis
Naive Bayes applies Bayes' rule: P(c | d) ∝ P(c) Π P(token | c), assuming tokens are conditionally independent given the class. Training estimates class priors and token likelihoods (with smoothing) from labelled documents; prediction picks the class with the highest score, usually computed in log space. For sentiment analysis, documents are labelled positive or negative and the model classifies reviews. It is fast and robust but ignores word order and context.

## Evaluation: precision, recall, F-measure, test sets and cross-validation
For a class with TP, FP, FN: precision = TP/(TP+FP), recall = TP/(TP+FN), F-measure = 2PR/(P+R), accuracy = (TP+TN)/all. F1 weights precision and recall equally. A test set is held-out data never used for training; k-fold cross-validation rotates the held-out fold k times and averages the scores, which matters when data are scarce. **Exam tip:** know when recall is more important than precision (e.g., medical screening vs. spam blocking).

## Quick self-check
1. Why do n-gram models need smoothing? Unseen n-grams would otherwise receive zero probability and zero the whole sequence probability.
2. Define precision and recall. Precision is the fraction of predicted positives that are correct; recall is the fraction of true positives that were found.
3. What is the purpose of cross-validation? To estimate generalisation performance using all data by rotating which fold is held out.
