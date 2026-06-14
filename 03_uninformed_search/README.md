# 03. Uninformed Search

**Uninformed search** (tìm kiếm mù) does not know which node is closer to the goal.

It only uses the problem structure.

## Algorithms

| Algorithm | Data structure | Complete? | Optimal? |
| --- | --- | --- | --- |
| BFS | queue | yes, finite branching | yes, if all step costs are equal |
| DFS | stack / recursion | not always | no |
| UCS | priority queue | yes, positive costs | yes |
| DLS | stack with depth limit | not always | no |
| IDS | repeated DLS | yes | yes, if all step costs are equal |
| Bidirectional BFS | two queues | yes, if both sides work | yes, unweighted graph |

## Key Notes

**Complete** (đầy đủ): guaranteed to find a solution if one exists.

**Optimal** (tối ưu): guaranteed to find the best solution.

Shortest path rule:

```text
BFS: unweighted graph
UCS / Dijkstra: weighted graph with non-negative costs
DFS: traversal or one possible solution
```
