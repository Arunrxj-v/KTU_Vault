# Operations Research (ME372) - Module 5
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
Decision theory handles choices among alternatives under different states of nature, and game theory handles competitive situations. This module covers decision criteria, decision trees, saddle points, two-person zero-sum games and graphical solutions.

## Decision theory: steps and conditions
- Steps: define the problem, list alternatives, identify states of nature, prepare the payoff table, apply a criterion and choose.
- Conditions: certainty (outcome known), risk (probabilities known), uncertainty (probabilities unknown).
- A payoff table has alternatives as rows and states of nature as columns.

## Decisions under risk and uncertainty
- Under risk, use expected monetary value EMV = Σ pj·payoffj, and expected opportunity loss.
- Under uncertainty: maximax (optimistic), maximin (pessimistic), minimax regret, Hurwicz (α, weighted optimism), Laplace (equal probabilities).
- Expected value of perfect information = EV with perfect information − best EMV.
**Exam tip:** Match each criterion to its attitude: maximax optimistic, maximin pessimistic, regret cautious.

## Decision tree analysis
- Squares denote decision nodes, circles denote chance nodes; branches carry payoffs and probabilities.
- Roll back from right to left, computing EMV at chance nodes and choosing the best alternative at each decision node.
- Useful for sequential decisions such as launch/stage/invest choices.

## Game theory: saddle points and 2×2 games
- Two-person zero-sum game: one player's gain is the other's loss; the payoff matrix is for the row (maximin) player.
- Saddle point exists when max of row minima equals min of column maxima; the value of the game is then that payoff.
- Dominance: delete rows or columns that are always worse.
- 2×2 games without a saddle point use mixed strategies: p = (d − c)/((a − d) − (b − c)) for the row player, with value v = (ad − bc)/((a − d) − (b − c)) for matrix [[a,b],[c,d]].
**Exam tip:** Always test for a saddle point before computing a mixed strategy.

## Graphical method for m×2 and 2×n games
- Reduce by dominance first.
- For an m×2 game, plot the expected payoff of the column strategies against the row player's probability p; the lower envelope's highest point gives the value.
- For a 2×n game, transpose the matrix and apply the same method.

## Quick self-check
1. Distinguish risk from uncertainty. → Risk has known probabilities; uncertainty does not.
2. When does a saddle point exist? → When the maximin value equals the minimax value.
3. What is EMV? → The probability-weighted sum of payoffs.
