# 07. Game Search

Game search is used when an AI plays against another player.

The AI must think:

```text
If this move is made, how can the opponent answer?
```

## Minimax

Minimax works for two-player zero-sum games.

**Zero-sum** (tổng bằng 0): one player gains what the other player loses.

| Player | Goal |
| --- | --- |
| MAX | maximize score |
| MIN | minimize MAX score |

## Alpha-Beta Pruning

Alpha-Beta gives the same final move as Minimax, but skips useless branches.

| Value | Meaning |
| --- | --- |
| alpha | best score MAX can already guarantee |
| beta | best score MIN can already guarantee |

## Expectimax

Expectimax is used when random chance exists.

Example: dice, cards, random enemy move.

It uses expected value:

```text
expected value = sum(probability * value)
```
