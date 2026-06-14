"""N-Queens with hill climbing and simulated annealing."""

import math
import random


def conflicts(state):
    total = 0
    for col1, row1 in enumerate(state):
        for col2 in range(col1 + 1, len(state)):
            row2 = state[col2]
            same_row = row1 == row2
            same_diagonal = abs(row1 - row2) == abs(col1 - col2)
            if same_row or same_diagonal:
                total += 1
    return total


def random_state(n):
    return [random.randrange(n) for _ in range(n)]


def best_neighbor(state):
    n = len(state)
    best = state[:]
    best_score = conflicts(state)
    for col in range(n):
        original = state[col]
        for row in range(n):
            if row == original:
                continue
            candidate = state[:]
            candidate[col] = row
            score = conflicts(candidate)
            if score < best_score:
                best, best_score = candidate, score
    return best, best_score


def hill_climbing(n, restarts=100):
    for _ in range(restarts):
        state = random_state(n)
        while True:
            next_state, next_score = best_neighbor(state)
            if next_score >= conflicts(state):
                break
            state = next_state
            if next_score == 0:
                return state
    return None


def simulated_annealing(n, steps=5000, temperature=10.0, cooling=0.995):
    state = random_state(n)
    score = conflicts(state)
    for _ in range(steps):
        if score == 0:
            return state
        col = random.randrange(n)
        candidate = state[:]
        candidate[col] = random.randrange(n)
        new_score = conflicts(candidate)
        delta = score - new_score
        if delta > 0 or random.random() < math.exp(delta / temperature):
            state, score = candidate, new_score
        temperature *= cooling
        if temperature < 0.001:
            temperature = 0.001
    return state if conflicts(state) == 0 else None


if __name__ == "__main__":
    random.seed(7)
    print("Hill climbing:", hill_climbing(8))
    print("Simulated annealing:", simulated_annealing(8))
