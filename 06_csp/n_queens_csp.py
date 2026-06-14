"""N-Queens solved with backtracking and MRV."""


def is_safe(assignment, col, row):
    for other_col, other_row in assignment.items():
        if other_row == row:
            return False
        if abs(other_row - row) == abs(other_col - col):
            return False
    return True


def legal_values(n, assignment, col):
    return [row for row in range(n) if is_safe(assignment, col, row)]


def select_unassigned_variable(n, assignment):
    unassigned = [col for col in range(n) if col not in assignment]
    return min(unassigned, key=lambda col: len(legal_values(n, assignment, col)))


def solve_n_queens(n, assignment=None):
    assignment = assignment or {}
    if len(assignment) == n:
        return assignment

    col = select_unassigned_variable(n, assignment)
    for row in legal_values(n, assignment, col):
        assignment[col] = row
        result = solve_n_queens(n, assignment)
        if result:
            return result
        del assignment[col]
    return None


def draw_solution(solution):
    n = len(solution)
    for row in range(n):
        print(" ".join("Q" if solution[col] == row else "." for col in range(n)))


if __name__ == "__main__":
    answer = solve_n_queens(8)
    print(answer)
    draw_solution(answer)
