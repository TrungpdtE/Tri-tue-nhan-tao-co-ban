# 05. Local Search

**Local search** (tìm kiếm cục bộ) does not care about the full path.

It improves the current state step by step.

Good for optimization (tối ưu hóa), such as N-Queens, scheduling, and routing.

## Hill Climbing

Move to a better neighbor.

Problems:

| Problem | Meaning |
| --- | --- |
| Local maximum | a small peak, not the best global answer |
| Plateau | flat area with no clear better move |
| Ridge | good path exists but is hard to follow directly |

## Simulated Annealing

Sometimes accepts a worse move to escape local maximum.

Temperature (nhiệt độ mô phỏng) starts high, then slowly cools down.

## Genetic Algorithm

Uses ideas from evolution (tiến hóa):

| Term | Meaning |
| --- | --- |
| Population | many candidate solutions |
| Chromosome | one candidate solution |
| Fitness | quality score |
| Selection | choose better candidates |
| Crossover | combine two candidates |
| Mutation | random small change |
