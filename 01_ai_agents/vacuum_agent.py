"""Simple reflex vacuum cleaner agent."""

ROOMS = {
    "A": "dirty",
    "B": "clean",
}


def reflex_vacuum_agent(location, status):
    if status == "dirty":
        return "clean"
    if location == "A":
        return "move_right"
    return "move_left"


def run_demo(steps=4):
    location = "A"
    for step in range(steps):
        status = ROOMS[location]
        action = reflex_vacuum_agent(location, status)
        print(f"step={step} location={location} status={status} action={action}")

        if action == "clean":
            ROOMS[location] = "clean"
        elif action == "move_right":
            location = "B"
        elif action == "move_left":
            location = "A"


if __name__ == "__main__":
    run_demo()
