# 11. MDP And Reinforcement Learning

An **MDP** (Markov Decision Process - quá trình quyết định Markov) models decision making over time.

## MDP Parts

| Part | Meaning |
| --- | --- |
| States | possible situations |
| Actions | possible choices |
| Transition probabilities | probability of next state |
| Rewards | score after action |
| Policy | strategy for choosing actions |

## Value Iteration

Value Iteration updates the value of each state:

```text
state value = best expected future reward
```

## Policy Iteration

Policy Iteration repeats:

```text
Policy Evaluation -> Policy Improvement
```

## Reinforcement Learning

**Reinforcement Learning** (học tăng cường) means an agent learns by trying actions and receiving rewards.

## Q-Learning

Q-Learning learns:

```text
Q(state, action)
```

Meaning:

```text
How good is this action in this state?
```
