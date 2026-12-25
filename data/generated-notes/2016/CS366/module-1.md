# NATURAL LANGUAGE PROCESSING (CS366) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces natural language processing as the study of methods that let computers analyse and generate human language. It walks through the traditional NLP pipeline, the practical difficulties of language data, and the core statistical tools: n-gram language models, Naive Bayes classification for sentiment, and evaluation with precision, recall, F-measure, test sets and cross-validation.

## Introduction to NLP and the Stages of Traditional NLP
Natural language processing (NLP) combines computational linguistics and machine learning to process text and speech. A traditional pipeline starts with text acquisition, then preprocessing (sentence splitting, tokenisation, normalisation, stop-word removal, stemming or lemmatisation), morphological and syntactic analysis (part-of-speech tagging, chunking, parsing), semantic analysis (named-entity recognition, word sense disambiguation, coreference), and finally an application layer such as translation, search or summarisation. Each stage turns raw characters into progressively richer linguistic annotations.

## Challenges in NLP
Language is ambiguous and context-dependent. Lexical ambiguity ("bank"), syntactic attachment ambiguity, idioms, sarcasm, ellipsis, and coreference all complicate automatic analysis. Data sparsity, noisy text, domain shift, multilingual coverage, and the difficulty of defining a single correct output make evaluation hard as well. Robust systems therefore combine linguistic knowledge, statistics, and large amounts of annotated or unlabelled data.

## Basic Text Processing
Preprocessing normalises raw text before analysis. Typical steps are sentence segmentation, tokenisation (separating "won't" into "wo" + "n't"), case folding, handling numbers and URLs, stop-word removal, stemming (Porter stemmer: "studies" → "studi"), and lemmatisation ("studies" → "study"). Regular expressions are widely used for these patterns. Choices matter: aggressive normalisation can destroy sentiment cues such as capitalisation or punctuation.

## Common NLP Tasks
Frequent tasks include text classification (spam, topic, sentiment), part-of-speech tagging, named-entity recognition, chunking, constituency and dependency parsing, machine translation, question answering, information retrieval, summarisation, coreference resolution, and text generation. Many can be framed as sequence labelling, classification, or structured prediction problems.

## N-gram Language Models
A language model assigns a probability to a word sequence using the chain rule and a Markov assumption that only the previous n−1 words matter. For a bigram model, P(w1..wm) = Π P(wi | w(i−1)), estimated by maximum likelihood as P(wi | w(i−1)) = C(w(i−1), wi) / C(w(i−1)). Unseen n-grams get zero probability, so smoothing (Laplace/Add-1, back-off, interpolation) is essential. Perplexity, the inverse geometric mean probability per word, measures model quality.

## Naive Bayes for Text Classification and Sentiment Analysis
Naive Bayes applies Bayes' rule with a conditional-independence assumption over features (words): P(c | d) ∝ P(c) · Π P(w | c). Multinomial Naive Bayes counts word occurrences per class and adds Laplace smoothing; computation is done in log space to avoid underflow. For sentiment analysis, documents are labelled positive or negative and the classifier scores a new review by the log-likelihood ratio of its words. It is fast and a strong baseline, though independence is clearly violated.

## Evaluation: Precision, Recall and F-measure
From the confusion matrix (TP, FP, FN, TN): accuracy = (TP+TN)/N, precision = TP/(TP+FP), recall = TP/(TP+FN), and F-measure = 2·P·R/(P+R) (F1 weights precision and recall equally). Precision asks how many predicted positives are correct; recall asks how many true positives were found. F1 is preferred on imbalanced data, where accuracy can be misleading.

## Test Sets and Cross-Validation
Data are split into training, development and test sets; the test set is used once, never for tuning. In k-fold cross-validation, data are divided into k folds, the model is trained on k−1 and tested on the held-out fold, repeated k times (commonly k=5 or 10), and results are averaged. Stratified folds preserve class proportions. This gives a more reliable estimate when data are limited.

## Quick self-check
1. What is the difference between stemming and lemmatisation? Stemming crudely chops affixes, while lemmatisation returns a valid dictionary form using morphological analysis.
2. Why is smoothing needed in n-gram models? Unseen n-grams would otherwise receive zero probability, making the whole sequence probability zero.
3. A classifier has precision 0.8 and recall 0.6. What is its F1? 2·0.8·0.6/(0.8+0.6) = 0.96/1.4 ≈ 0.686.
