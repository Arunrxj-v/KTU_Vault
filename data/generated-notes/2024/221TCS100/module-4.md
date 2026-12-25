# Advanced Machine Learning (221TCS100) - Module 4
*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*
## Module overview
Learning from interaction, generative modelling, and the practical and ethical concerns of deployed machine learning.
## Reinforcement learning foundations
The agent observes a state, takes an action, receives a reward and transitions in a Markov decision process (S, A, P, R, gamma). A policy maps states to actions; value functions satisfy the Bellman equations. Dynamic programming gives policy evaluation and iteration plus value iteration.
Model-free methods: Monte Carlo returns, temporal-difference learning, Q-learning (off-policy) and SARSA (on-policy) with epsilon-greedy exploration. Function approximation leads to DQN with a replay buffer and target network. Policy-gradient methods include REINFORCE and actor-critic with advantage estimation. Exploration versus exploitation is the central tension, also studied in multi-armed bandits.
**Exam tip:** Q-learning update: Q(s, a) <- Q(s, a) + alpha [ r + gamma max over a' of Q(s', a') - Q(s, a) ]; SARSA replaces the max with the Q-value of the action actually taken.
## Generative models
Autoencoders compress and reconstruct; variational autoencoders maximise the evidence lower bound (reconstruction term minus KL to the prior) using the reparameterization trick; GANs train a generator against a discriminator in a minimax game and can suffer mode collapse; autoregressive models factor the joint probability; diffusion models learn to reverse a noising process; normalizing flows use invertible transforms. Evaluation uses likelihood, FID and human assessment.
## Responsible ML and deployment
- **Fairness:** demographic parity, equal opportunity and disparate impact can conflict when base rates differ.
- **Interpretability:** feature importance, partial dependence, SHAP and LIME.
- **Privacy and robustness:** differential privacy, membership inference, adversarial examples.
- **Systems:** federated and distributed training, quantization and pruning, MLOps with versioning, monitoring, drift detection and A/B testing.
- **Sustainability:** compute and energy costs.
## Exploration in bandits
A multi-armed bandit captures exploration versus exploitation without the full dynamics of a state. Epsilon-greedy explores uniformly, upper-confidence-bound (UCB) explores optimistically by adding a confidence term proportional to sqrt(log t / n_a), and Thompson sampling samples from a posterior. Regret measures loss against the best arm and grows logarithmically for UCB and Thompson under standard assumptions, versus linearly for a purely greedy policy.

## Quick self-check
1. On-policy versus off-policy? - On-policy evaluates the policy being followed (SARSA); off-policy learns a target policy while behaving differently (Q-learning).
2. What does the ELBO do in a VAE? - It lower-bounds the log-likelihood, balancing reconstruction quality against KL divergence from the prior.
3. Name two fairness criteria that can conflict. - Demographic parity and equal opportunity, unless base rates are equal.
