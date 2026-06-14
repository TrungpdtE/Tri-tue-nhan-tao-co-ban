"""IDA* and Beam Search demos."""

import math

GRID = [
    "S..#.",
    ".#...",
    ".#.#.",
    "...#G",
]


def find_cell(symbol):
    for r, row in enumerate(GRID):
        for c, value in enumerate(row):
            if value == symbol:
                return (r, c)
    raise ValueError(f"Missing {symbol}")


def manhattan(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def neighbors(cell):
    row, col = cell
    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        nr, nc = row + dr, col + dc
        if 0 <= nr < len(GRID) and 0 <= nc < len(GRID[0]) and GRID[nr][nc] != "#":
            yield (nr, nc)


def ida_star(start, goal):
    def search(path, g, bound):
        node = path[-1]
        f = g + manhattan(node, goal)
        if f > bound:
            return f, None
        if node == goal:
            return f, path[:]

        minimum = math.inf
        for neighbor in neighbors(node):
            if neighbor in path:
                continue
            path.append(neighbor)
            next_bound, result = search(path, g + 1, bound)
            if result:
                return next_bound, result
            minimum = min(minimum, next_bound)
            path.pop()
        return minimum, None

    bound = manhattan(start, goal)
    path = [start]
    while True:
        next_bound, result = search(path, 0, bound)
        if result:
            return result
        if next_bound == math.inf:
            return None
        bound = next_bound


def beam_search(start, goal, width=2, max_steps=20):
    beam = [[start]]
    for _ in range(max_steps):
        candidates = []
        for path in beam:
            if path[-1] == goal:
                return path
            for neighbor in neighbors(path[-1]):
                if neighbor not in path:
                    candidates.append(path + [neighbor])
        candidates.sort(key=lambda path: manhattan(path[-1], goal))
        beam = candidates[:width]
        if not beam:
            return None
    return None


if __name__ == "__main__":
    start = find_cell("S")
    goal = find_cell("G")
    print("IDA*:", ida_star(start, goal))
    print("Beam Search:", beam_search(start, goal, width=2))
