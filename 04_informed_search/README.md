# 04. Informed Search

**Informed search** (tìm kiếm có thông tin) uses a heuristic.

A **heuristic** (mẹo ước lượng) estimates the cost from a node to the goal.

```text
h(n) = estimated cost from node n to goal
```

## Greedy Best-First Search

Greedy chooses the node with the smallest `h(n)`.

```text
f(n) = h(n)
```

It can be fast, but it is not guaranteed to find the shortest path.

## A* Search

A* chooses the node with the smallest:

```text
f(n) = g(n) + h(n)
```

| Symbol | Meaning |
| --- | --- |
| `g(n)` | real cost from start to n |
| `h(n)` | estimated cost from n to goal |
| `f(n)` | total score |

## Good Heuristic

**Admissible** (không ước lượng quá cao): `h(n)` never overestimates the true cost.

**Consistent** (nhất quán): `h(n) <= cost(n, n') + h(n')`.

If A* uses a good heuristic, it can be optimal.
