# 06. Constraint Satisfaction Problem

A **CSP** (bài toán thỏa mãn ràng buộc) has:

| Part | Meaning |
| --- | --- |
| Variables | things to assign |
| Domains | possible values |
| Constraints | rules that must be true |

## Examples

| Problem | Variables | Domains | Constraints |
| --- | --- | --- | --- |
| Sudoku | cells | numbers 1-9 | no repeat in row, column, box |
| N-Queens | queen columns | row numbers | no queens attack |
| Map coloring | regions | colors | neighbor regions have different colors |

## Techniques

| Technique | Meaning |
| --- | --- |
| Backtracking | try value, undo if wrong |
| Forward Checking | remove impossible values after assignment |
| Constraint Propagation | spread constraints (lan truyền ràng buộc) |
| MRV | choose variable with minimum remaining values |
| LCV | choose least constraining value |
| AC-3 | enforce arc consistency (tính nhất quán cung) |
