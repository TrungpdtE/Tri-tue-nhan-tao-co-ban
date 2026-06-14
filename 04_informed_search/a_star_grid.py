"""Greedy Best-First Search and A* on a grid."""

import heapq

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


def reconstruct(parent, goal):
    path = []
    node = goal
    while node is not None:
        path.append(node)
        node = parent[node]
    return list(reversed(path))


def greedy_best_first(start, goal):
    pq = [(manhattan(start, goal), start)]
    parent = {start: None}

    while pq:
        _, node = heapq.heappop(pq)
        if node == goal:
            return reconstruct(parent, goal)
        for neighbor in neighbors(node):
            if neighbor not in parent:
                parent[neighbor] = node
                heapq.heappush(pq, (manhattan(neighbor, goal), neighbor))
    return None


def a_star(start, goal):
    pq = [(manhattan(start, goal), 0, start)]
    parent = {start: None}
    best_g = {start: 0}

    while pq:
        _, g, node = heapq.heappop(pq)
        if node == goal:
            return reconstruct(parent, goal)
        if g > best_g[node]:
            continue
        for neighbor in neighbors(node):
            new_g = g + 1
            if neighbor not in best_g or new_g < best_g[neighbor]:
                best_g[neighbor] = new_g
                parent[neighbor] = node
                f = new_g + manhattan(neighbor, goal)
                heapq.heappush(pq, (f, new_g, neighbor))
    return None


def draw_path(path):
    path_set = set(path)
    for r, row in enumerate(GRID):
        line = ""
        for c, value in enumerate(row):
            line += "*" if (r, c) in path_set and value == "." else value
        print(line)


if __name__ == "__main__":
    start = find_cell("S")
    goal = find_cell("G")
    print("Greedy:", greedy_best_first(start, goal))
    print("A*:", a_star(start, goal))
    draw_path(a_star(start, goal))
