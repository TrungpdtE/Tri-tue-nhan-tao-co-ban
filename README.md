# Introduction to Artificial Intelligence

This repository is a beginner-friendly public learning repo for an **Introduction to Artificial Intelligence** course.

It focuses on classic AI first, then connects it to basic modern machine learning.

Core idea:

```text
AGENT -> SEARCH -> GAME -> CSP -> LOGIC -> PLANNING -> PROBABILITY -> LEARNING
```

## How To Use This Repo

1. Read each folder README in order.
2. Run the Python demo in that folder.
3. Change the input graph, maze, board, or dataset.
4. Compare the result with the summary tables.

All explanations use basic English. Hard academic terms include a Vietnamese note, for example:

```text
heuristic (mẹo ước lượng để đoán đường tốt)
```

## Folder Map

| Folder | Topic |
| --- | --- |
| `00_course_map` | What Intro AI studies |
| `01_ai_agents` | Agent, environment, PEAS |
| `02_search_problem_state_space` | Search problem and state space |
| `03_uninformed_search` | BFS, DFS, UCS, DLS, IDS, Bidirectional Search |
| `04_informed_search` | Heuristic, Greedy Best-First Search, A* |
| `05_local_search` | Hill Climbing, Simulated Annealing, Genetic Algorithm |
| `06_csp` | Constraint Satisfaction Problem, Backtracking, MRV, LCV, AC-3 idea |
| `07_game_search` | Minimax, Alpha-Beta Pruning, Expectimax |
| `08_logic_reasoning` | Propositional Logic, First-Order Logic, inference |
| `09_planning` | STRIPS, forward planning, backward planning idea |
| `10_probability_uncertainty` | Probability, Bayes, Naive Bayes, Bayesian Network |
| `11_mdp_reinforcement_learning` | MDP, Value Iteration, Policy Iteration idea, Q-Learning |
| `12_machine_learning_basics` | Supervised, unsupervised, k-NN, Decision Tree, K-Means, regression |
| `13_neural_network_basics` | Tiny neural network, activation, loss, gradient descent |
| `14_classic_ai_problems` | Vacuum World, Maze, N-Queens, Sudoku, Tic-Tac-Toe, Grid World |

## Algorithm Checklist

### Search Algorithms

| Algorithm | Main idea | Best for |
| --- | --- | --- |
| BFS | Explore level by level | Shortest path in unweighted graph |
| DFS | Go deep first | Traversal, backtracking |
| UCS / Dijkstra | Expand lowest path cost | Weighted graph with non-negative cost |
| DLS | DFS with depth limit | Avoid infinite depth |
| IDS | Run DLS with increasing limit | BFS result with DFS memory style |
| Bidirectional BFS | Search from start and goal | Shortest path when reverse search is possible |
| Greedy Best-First | Choose smallest `h(n)` | Fast guided search |
| A* | Choose smallest `g(n) + h(n)` | Optimal search with good heuristic |
| IDA* | A* with iterative deepening idea | Memory-saving heuristic search |
| Beam Search | Keep only best `k` nodes | Large search spaces, approximate result |

### Local Search

| Algorithm | Main idea |
| --- | --- |
| Hill Climbing | Move to a better neighbor |
| Random Restart Hill Climbing | Try many starting states |
| Simulated Annealing | Sometimes accept worse moves to escape local maximum |
| Genetic Algorithm | Population, selection, crossover, mutation |

### Game Search

| Algorithm | Main idea |
| --- | --- |
| Minimax | MAX chooses best, MIN blocks MAX |
| Alpha-Beta Pruning | Same result as Minimax, fewer nodes |
| Expectimax | Use expected value for random events |
| Monte Carlo Tree Search | Use random simulations to guide game choices |

### CSP

| Technique | Main idea |
| --- | --- |
| Backtracking | Try a value, undo if it breaks a constraint |
| Forward Checking | Remove impossible values after assignment |
| Constraint Propagation | Spread constraints through the problem |
| AC-3 | Make arcs consistent |
| MRV | Choose variable with fewest remaining values |
| LCV | Choose value that blocks others the least |

### Logic

| Technique | Main idea |
| --- | --- |
| Truth Table | Check all true/false cases |
| Modus Ponens | From `P` and `P -> Q`, infer `Q` |
| Forward Chaining | Infer from known facts to new facts |
| Backward Chaining | Start from goal and prove needed facts |
| Resolution | Prove by contradiction |

### Probability / Decision / Learning

| Algorithm | Main idea |
| --- | --- |
| Bayes Rule | Update belief after evidence |
| Naive Bayes | Classification using Bayes with independent features |
| Bayesian Network | Graph of probabilistic relationships |
| Variable Elimination | Remove hidden variables during inference |
| MDP | Decision making with state, action, transition, reward |
| Value Iteration | Update state values until stable |
| Policy Iteration | Evaluate and improve a policy |
| Q-Learning | Learn action values from reward |

## Quick Start

Use Python 3.10 or newer.

```bash
python 03_uninformed_search/search_demo.py
python 04_informed_search/a_star_grid.py
python 06_csp/n_queens_csp.py
python 07_game_search/tic_tac_toe_minimax.py
python 11_mdp_reinforcement_learning/gridworld_rl.py
```

## Most Important Shortest Path Rule

```text
BFS = shortest path when every step has the same cost.
UCS / Dijkstra = shortest path when costs are different but non-negative.
A* = UCS + heuristic to search faster.
DFS = useful for traversal or one solution, but not guaranteed shortest.
```

## License

MIT License. See `LICENSE`.
