"""Expectimax demo with a simple dice-like chance node."""


def expectimax(node):
    kind = node["type"]
    if kind == "terminal":
        return node["value"]
    if kind == "max":
        return max(expectimax(child) for child in node["children"])
    if kind == "chance":
        return sum(probability * expectimax(child) for probability, child in node["children"])
    raise ValueError(f"Unknown node type: {kind}")


if __name__ == "__main__":
    game_tree = {
        "type": "max",
        "children": [
            {
                "type": "chance",
                "children": [
                    (0.5, {"type": "terminal", "value": 3}),
                    (0.5, {"type": "terminal", "value": 7}),
                ],
            },
            {
                "type": "chance",
                "children": [
                    (0.8, {"type": "terminal", "value": 4}),
                    (0.2, {"type": "terminal", "value": 20}),
                ],
            },
        ],
    }
    print("Expectimax value:", expectimax(game_tree))
