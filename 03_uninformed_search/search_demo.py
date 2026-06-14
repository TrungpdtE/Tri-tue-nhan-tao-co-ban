"""Uninformed search demos: BFS, DFS, UCS, DLS, IDS, bidirectional BFS."""

from collections import deque
import heapq


GRAPH = {
    "A": ["B", "C"],
    "B": ["D", "E"],
    "C": ["F"],
    "D": [],
    "E": ["G"],
    "F": ["G"],
    "G": [],
}

WEIGHTED_GRAPH = {
    "A": [("B", 1), ("C", 5)],
    "B": [("G", 10)],
    "C": [("G", 1)],
    "G": [],
}


def reconstruct_path(parent, goal):
    path = []
    node = goal
    while node is not None:
        path.append(node)
        node = parent[node]
    return list(reversed(path))


def bfs(graph, start, goal):
    queue = deque([start])
    parent = {start: None}

    while queue:
        node = queue.popleft()
        if node == goal:
            return reconstruct_path(parent, goal)
        for neighbor in graph[node]:
            if neighbor not in parent:
                parent[neighbor] = node
                queue.append(neighbor)
    return None


def dfs(graph, start, goal):
    stack = [start]
    parent = {start: None}

    while stack:
        node = stack.pop()
        if node == goal:
            return reconstruct_path(parent, goal)
        for neighbor in reversed(graph[node]):
            if neighbor not in parent:
                parent[neighbor] = node
                stack.append(neighbor)
    return None


def uniform_cost_search(graph, start, goal):
    pq = [(0, start)]
    parent = {start: None}
    best_cost = {start: 0}

    while pq:
        cost, node = heapq.heappop(pq)
        if node == goal:
            return cost, reconstruct_path(parent, goal)
        if cost > best_cost[node]:
            continue
        for neighbor, edge_cost in graph[node]:
            new_cost = cost + edge_cost
            if neighbor not in best_cost or new_cost < best_cost[neighbor]:
                best_cost[neighbor] = new_cost
                parent[neighbor] = node
                heapq.heappush(pq, (new_cost, neighbor))
    return None


def depth_limited_search(graph, start, goal, limit):
    def visit(node, depth, path):
        if node == goal:
            return path
        if depth == limit:
            return None
        for neighbor in graph[node]:
            if neighbor not in path:
                result = visit(neighbor, depth + 1, path + [neighbor])
                if result:
                    return result
        return None

    return visit(start, 0, [start])


def iterative_deepening_search(graph, start, goal, max_depth):
    for limit in range(max_depth + 1):
        result = depth_limited_search(graph, start, goal, limit)
        if result:
            return limit, result
    return None


def bidirectional_bfs(graph, start, goal):
    reverse_graph = {node: [] for node in graph}
    for node, neighbors in graph.items():
        for neighbor in neighbors:
            reverse_graph[neighbor].append(node)

    front_start = {start}
    front_goal = {goal}
    parent_start = {start: None}
    parent_goal = {goal: None}

    while front_start and front_goal:
        next_front = set()
        for node in front_start:
            for neighbor in graph[node]:
                if neighbor not in parent_start:
                    parent_start[neighbor] = node
                    next_front.add(neighbor)
                if neighbor in parent_goal:
                    left = reconstruct_path(parent_start, neighbor)
                    right = []
                    current = parent_goal[neighbor]
                    while current is not None:
                        right.append(current)
                        current = parent_goal[current]
                    return left + right
        front_start = next_front

        next_front = set()
        for node in front_goal:
            for neighbor in reverse_graph[node]:
                if neighbor not in parent_goal:
                    parent_goal[neighbor] = node
                    next_front.add(neighbor)
                if neighbor in parent_start:
                    left = reconstruct_path(parent_start, neighbor)
                    right = []
                    current = parent_goal[neighbor]
                    while current is not None:
                        right.append(current)
                        current = parent_goal[current]
                    return left + right
        front_goal = next_front
    return None


if __name__ == "__main__":
    print("BFS:", bfs(GRAPH, "A", "G"))
    print("DFS:", dfs(GRAPH, "A", "G"))
    print("UCS:", uniform_cost_search(WEIGHTED_GRAPH, "A", "G"))
    print("DLS limit=2:", depth_limited_search(GRAPH, "A", "G", 2))
    print("IDS:", iterative_deepening_search(GRAPH, "A", "G", 5))
    print("Bidirectional BFS:", bidirectional_bfs(GRAPH, "A", "G"))
