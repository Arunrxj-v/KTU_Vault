# NATURAL LANGUAGE PROCESSING (CS366) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module moves from counting words to representing their meaning. It covers lexical and vector semantics, weighting schemes (TF-IDF, PMI), neural embeddings (word2vec, GloVe, contextual models), how to evaluate vector representations, and how a feedforward neural network performs text classification.

## Word Representations and Lexical Semantics
Lexical semantics studies word meaning: synonymy, antonymy, hyponymy, meronymy and polysemy. A word representation maps each word to a feature vector so that similarity can be computed numerically. Representations may be symbolic (WordNet synsets) or distributed (dense vectors). Good representations place related words close together and support downstream tasks such as tagging, parsing and classification.

## Vector Semantics
Vector semantics follows the distributional hypothesis: words that occur in similar contexts have similar meanings. A term–document or word–context co-occurrence matrix is built from a corpus; each row is a word vector. Raw counts are dominated by frequent words, so weighting and dimensionality reduction (e.g. SVD) are applied. Cosine similarity measures the angle between vectors and ignores magnitude.

## TF-IDF
Term frequency–inverse document frequency weights a term by how often it occurs in a document and how rare it is across the collection: tf-idf(t, d) = tf(t, d) · log(N / df(t)). Frequent-but-everywhere words such as "the" get low weight; distinctive words get high weight. It is a standard representation for retrieval and text classification baselines.

## Pointwise Mutual Information
PMI measures association between a word and a context: PMI(w, c) = log2[ P(w, c) / (P(w)·P(c)) ]. Positive values mean co-occurrence is more likely than chance. Because PMI is unstable for rare events, positive PMI (PPMI, max(PMI, 0)) is commonly used, optionally with context-distribution smoothing. PMI is the basis of many count-based embedding methods.

## Neural Word Embeddings: Word2vec
Word2vec learns dense vectors by predicting context. In skip-gram, a central word predicts surrounding words; in CBOW, surrounding words predict the centre. Training maximises these predictions, in practice with negative sampling or hierarchical softmax. The result captures semantic and syntactic regularities, e.g. king − man + woman ≈ queen. Window size trades topical similarity against syntactic similarity.

## GloVe
GloVe (Global Vectors) factorises a global word–word co-occurrence matrix. Its weighted least-squares objective fits dot products of vectors plus biases to log co-occurrence counts: J = Σ f(Xij)(wi·wj + bi + bj − log Xij)². The weighting function f down-weights very frequent pairs. GloVe combines global statistics with local context like word2vec, and the vectors are often reused as initialisations.

## Contextual Word Embeddings
Static embeddings give one vector per word type, so they cannot distinguish "bank" in different senses. Contextual embeddings produce a vector per word token conditioned on the sentence: ELMo uses bidirectional LSTMs, while BERT uses transformer encoders with masked-language-model pretraining. A fine-tuned contextual representation improves polysemy handling and transfers well to downstream tasks.

## Evaluating Vector Models
Intrinsic evaluation tests the representation itself: word similarity correlations (WordSim-353, SimLex-999) and analogy tasks (man : woman :: king : ?). Extrinsic evaluation plugs vectors into a real task (NER, sentiment, parsing) and measures task accuracy. Intrinsic tests are fast but may not reflect usefulness; extrinsic tests are slow but decisive. Hyperparameters such as dimension, window and corpus strongly affect results.

## Feedforward Neural Networks for Text Classification
A feedforward network for text classification embeds tokens, pools them (average, max or concatenation) into a fixed document vector, passes it through one or more hidden layers with a non-linearity such as ReLU, and outputs class scores via softmax. Training minimises cross-entropy loss with gradient descent and backpropagation. Compared with Naive Bayes it learns feature interactions, at the cost of more data and computation.

## Quick self-check
1. State the distributional hypothesis. Words occurring in similar contexts tend to have similar meanings.
2. Why use PPMI instead of raw PMI? PMI is unreliable for rare pairs; clamping negatives to zero stabilises the matrix.
3. What is the difference between intrinsic and extrinsic evaluation? Intrinsic judges the vectors directly (similarity, analogy); extrinsic judges their value in a downstream task.
