# 10. Probability And Uncertainty

Real AI often cannot know the truth with 100% certainty.

Example:

```text
Patient has fever.
Maybe flu, Covid, sore throat, or another illness.
```

Probability helps AI update belief.

## Basic Terms

| Term | Meaning |
| --- | --- |
| Prior probability | belief before evidence |
| Conditional probability | probability when another event is known |
| Joint probability | probability of events together |
| Marginal probability | probability after summing other variables |
| Independence | events do not affect each other |

## Bayes Rule

```text
P(A | B) = P(B | A) * P(A) / P(B)
```

Meaning:

```text
Probability that hypothesis A is true after evidence B.
```

## Naive Bayes

Naive Bayes is a classifier based on Bayes Rule.

**Naive** (ngây thơ / giả định đơn giản): it assumes features are independent.

Good for:

| Task | Example |
| --- | --- |
| Text classification | spam or not spam |
| Sentiment analysis | positive or negative |
| Document classification | topic label |

## Bayesian Network

A Bayesian Network is a graph of probabilistic variables.

Example:

```text
Rain -> WetGrass
Sprinkler -> WetGrass
```
