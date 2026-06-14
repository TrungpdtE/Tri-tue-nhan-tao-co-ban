"""Grid World with value iteration and Q-learning."""

import random
from collections import defaultdict

WIDTH = 4
HEIGHT = 3
WALL = (1, 1)
TERMINALS = {(3, 2): 1.0, (3, 1): -1.0}
ACTIONS = ["up", "down", "left", "right"]


def states():
    return [(x, y) for y in range(HEIGHT) for x in range(WIDTH) if (x, y) != WALL]


def move(state, action):
    if state in TERMINALS:
        return state
    x, y = state
    if action == "up":
        y += 1
    elif action == "down":
        y -= 1
    elif action == "left":
        x -= 1
    elif action == "right":
        x += 1
    next_state = (x, y)
    if x < 0 or x >= WIDTH or y < 0 or y >= HEIGHT or next_state == WALL:
        return state
    return next_state


def reward(state):
    return TERMINALS.get(state, -0.04)


def value_iteration(discount=0.9, iterations=50):
    values = {state: 0.0 for state in states()}
    for _ in range(iterations):
        new_values = values.copy()
        for state in states():
            if state in TERMINALS:
                new_values[state] = TERMINALS[state]
            else:
                new_values[state] = max(reward(move(state, action)) + discount * values[move(state, action)] for action in ACTIONS)
        values = new_values
    return values


def q_learning(episodes=500, alpha=0.2, discount=0.9, epsilon=0.2):
    q = defaultdict(float)
    all_states = [state for state in states() if state not in TERMINALS]

    for _ in range(episodes):
        state = random.choice(all_states)
        while state not in TERMINALS:
            if random.random() < epsilon:
                action = random.choice(ACTIONS)
            else:
                action = max(ACTIONS, key=lambda a: q[(state, a)])
            next_state = move(state, action)
            best_next = max(q[(next_state, a)] for a in ACTIONS)
            target = reward(next_state) + discount * best_next
            q[(state, action)] += alpha * (target - q[(state, action)])
            state = next_state
    return q


if __name__ == "__main__":
    random.seed(3)
    values = value_iteration()
    print("Value iteration:")
    for state in sorted(values):
        print(state, round(values[state], 3))

    q = q_learning()
    print("Best Q actions:")
    for state in sorted(s for s in states() if s not in TERMINALS):
        best_action = max(ACTIONS, key=lambda a: q[(state, a)])
        print(state, best_action, round(q[(state, best_action)], 3))
