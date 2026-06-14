# 09. Planning

Planning finds a sequence of actions to reach a goal.

Example:

```text
Start: robot is in room A, box is in room B
Goal: box is in room C
Actions: move, pick, drop
```

## Planning Components

| Part | Meaning |
| --- | --- |
| Initial state | start facts |
| Goal state | target facts |
| Actions | possible operations |
| Preconditions | facts needed before action |
| Effects | facts changed after action |

## STRIPS

**STRIPS** is a classic planning model.

Each action has:

```text
name
preconditions
add effects
delete effects
```

## Main Planning Styles

| Style | Meaning |
| --- | --- |
| Forward Planning | search from start to goal |
| Backward Planning | search from goal back to start |
| Partial-Order Planning | some action order can remain flexible |
