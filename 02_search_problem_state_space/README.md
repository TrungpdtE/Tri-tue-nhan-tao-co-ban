# 02. Search Problem And State Space

A **search problem** (bài toán tìm kiếm) has:

| Part | Meaning |
| --- | --- |
| Initial state | start state (trạng thái ban đầu) |
| Actions | possible moves (hành động có thể làm) |
| Transition model | how actions change state (mô hình chuyển trạng thái) |
| Goal test | check if goal is reached (kiểm tra đã tới đích chưa) |
| Path cost | total cost of a path (chi phí đường đi) |

## State Space

The **state space** (không gian trạng thái) is all states and transitions.

For a maze:

| AI concept | Maze example |
| --- | --- |
| State | one cell |
| Action | up, down, left, right |
| Edge | move between cells |
| Start | first cell |
| Goal | target cell |

## Tree Search vs Graph Search

| Type | Uses visited set? | Risk |
| --- | --- | --- |
| Tree Search | no | can repeat states forever |
| Graph Search | yes | avoids most loops |

Most practical BFS and DFS code uses graph search.
