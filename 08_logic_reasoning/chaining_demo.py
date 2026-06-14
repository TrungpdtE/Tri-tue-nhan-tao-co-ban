"""Forward chaining and backward chaining for simple rules."""

RULES = [
    ({"rain"}, "wet_road"),
    ({"wet_road"}, "traffic_slow"),
    ({"traffic_slow", "workday"}, "late"),
]


def forward_chaining(facts, rules):
    facts = set(facts)
    changed = True
    while changed:
        changed = False
        for conditions, conclusion in rules:
            if conditions <= facts and conclusion not in facts:
                facts.add(conclusion)
                changed = True
    return facts


def backward_chaining(goal, facts, rules, seen=None):
    seen = seen or set()
    if goal in facts:
        return True
    if goal in seen:
        return False
    seen.add(goal)
    for conditions, conclusion in rules:
        if conclusion == goal:
            if all(backward_chaining(condition, facts, rules, seen) for condition in conditions):
                return True
    return False


if __name__ == "__main__":
    known_facts = {"rain", "workday"}
    print("Forward chaining:", forward_chaining(known_facts, RULES))
    print("Can prove late?", backward_chaining("late", known_facts, RULES))
