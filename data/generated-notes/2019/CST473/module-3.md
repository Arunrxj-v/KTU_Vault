# Natural Language Processing (CST473) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module is about representing word meaning as vectors and using those representations in neural classifiers. It covers lexical semantics, distributional similarity (TF-IDF, PMI), neural embeddings (word2vec, GloVe), contextual embeddings, their evaluation, and feedforward networks for text classification.

## Word representations and lexical semantics
Lexical semantics studies word meaning and the relations between words: synonymy, antonymy, hyponymy (is-a), meronymy (part-of), and polysemy (multiple senses). WordNet and similar resources encode these relations. Representing meaning as a vector lets algorithms compare words numerically.

## Vector semantics and TF-IDF
The distributional hypothesis says words occurring in similar contexts have similar meanings. A term–document matrix counts how often each word appears in each document; TF-IDF weights term frequency by inverse document frequency: tf-idf(t,d) = tf(t,d) × log(N/df(t)). Cosine similarity between rows compares words or documents. It is simple and interpretable but sparse and context-independent.

## Pointwise Mutual Information
PMI measures association: PMI(w, c) = log2 [P(w,c) / (P(w)P(c))]. Positive PMI (PPMI) replaces negative values with zero because negative association is unreliable with sparse counts. PMI rewards rare co-occurrences, so smoothing or adjusted variants are used. It produced the classic similarity matrices before neural embeddings.

## Neural word embeddings: Word2vec
Word2vec trains a tiny predictive model: skip-gram predicts context words from a centre word, while CBOW predicts a centre word from its context. Training with negative sampling or hierarchical softmax yields dense embeddings in which vector arithmetic captures analogies (king − man + woman ≈ queen). Embeddings are fast to train and capture similarity, but each word gets one vector regardless of sense.

## GloVe
GloVe factorises the global word–word co-occurrence matrix with a weighted least-squares objective over log co-occurrence counts. It combines the global statistics used by matrix methods with the predictive training style of word2vec. GloVe vectors are also fixed per word.

## Contextual word embeddings
Contextual models produce a different vector for each occurrence: ELMo uses a bidirectional LSTM, BERT a transformer trained with masked-language modelling, and GPT a left-to-right transformer. They resolve polysemy ("bank") far better than static embeddings and are usually fine-tuned for a downstream task.

## Evaluating vector models
Intrinsic evaluation tests the vectors themselves (word similarity correlations, analogy accuracy); extrinsic evaluation plugs them into a task (NER, sentiment) and measures task accuracy. Intrinsic is fast but may not correlate with usefulness; extrinsic is the real test.

## Feedforward neural networks for text classification
A simple classifier averages (or concatenates) token embeddings, passes them through one or more dense layers with ReLU, and ends with a softmax over classes, trained by cross-entropy and backpropagation with dropout for regularisation. It handles word order poorly (bag-of-embeddings), which motivates RNNs and transformers in Module 4.

## Quick self-check
1. What is the distributional hypothesis? Words that appear in similar contexts tend to have similar meaning.
2. Why use PPMI instead of raw PMI? Negative PMI values are unreliable with sparse counts, so they are clipped to zero.
3. What is the difference between intrinsic and extrinsic evaluation? Intrinsic measures quality on a proxy task; extrinsic measures performance in a real downstream task.
