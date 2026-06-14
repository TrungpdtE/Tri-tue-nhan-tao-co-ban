"""Map coloring CSP with backtracking."""

COLORS = ["red", "green", "blue"]
NEIGHBORS = {
    "WA": ["NT", "SA"],
    "NT": ["WA", "SA", "Q"],
    "SA": ["WA", "NT", "Q", "NSW", "V"],
    "Q": ["NT", "SA", "NSW"],
    "NSW": ["Q", "SA", "V"],
    "V": ["SA", "NSW"],
    "T": [],
}


def is_valid(region, color, assignment):
    return all(assignment.get(neighbor) != color for neighbor in NEIGHBORS[region])


def select_region(assignment):
    unassigned = [region for region in NEIGHBORS if region not in assignment]
    return max(unassigned, key=lambda region: len(NEIGHBORS[region]))


def solve(assignment=None):
    assignment = assignment or {}
    if len(assignment) == len(NEIGHBORS):
        return assignment

    region = select_region(assignment)
    for color in COLORS:
        if is_valid(region, color, assignment):
            assignment[region] = color
            result = solve(assignment)
            if result:
                return result
            del assignment[region]
    return None


if __name__ == "__main__":
    print(solve())
