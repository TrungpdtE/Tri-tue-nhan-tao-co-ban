"""Tiny forward STRIPS planner."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Action:
    name: str
    preconditions: frozenset
    add_effects: frozenset
    delete_effects: frozenset


def apply_action(state, action):
    return (state - action.delete_effects) | action.add_effects


def forward_plan(initial_state, goal, actions, path=None, visited=None):
    path = path or []
    visited = visited or set()

    if goal <= initial_state:
        return path

    state_key = frozenset(initial_state)
    if state_key in visited:
        return None
    visited.add(state_key)

    for action in actions:
        if action.preconditions <= initial_state:
            next_state = apply_action(initial_state, action)
            result = forward_plan(next_state, goal, actions, path + [action.name], visited)
            if result is not None:
                return result
    return None


if __name__ == "__main__":
    actions = [
        Action("move_A_to_B", frozenset({"robot_at_A"}), frozenset({"robot_at_B"}), frozenset({"robot_at_A"})),
        Action("move_B_to_C", frozenset({"robot_at_B"}), frozenset({"robot_at_C"}), frozenset({"robot_at_B"})),
        Action(
            "pick_box",
            frozenset({"robot_at_B", "box_at_B"}),
            frozenset({"holding_box"}),
            frozenset({"box_at_B"}),
        ),
        Action(
            "drop_box_C",
            frozenset({"robot_at_C", "holding_box"}),
            frozenset({"box_at_C"}),
            frozenset({"holding_box"}),
        ),
    ]
    start = frozenset({"robot_at_A", "box_at_B"})
    goal = frozenset({"box_at_C"})
    print(forward_plan(start, goal, actions))
