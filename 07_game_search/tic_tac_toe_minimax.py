"""Tic-Tac-Toe with Minimax and Alpha-Beta pruning."""

WIN_LINES = [
    (0, 1, 2),
    (3, 4, 5),
    (6, 7, 8),
    (0, 3, 6),
    (1, 4, 7),
    (2, 5, 8),
    (0, 4, 8),
    (2, 4, 6),
]


def winner(board):
    for a, b, c in WIN_LINES:
        if board[a] != " " and board[a] == board[b] == board[c]:
            return board[a]
    if " " not in board:
        return "draw"
    return None


def score(board):
    result = winner(board)
    if result == "X":
        return 1
    if result == "O":
        return -1
    return 0


def alpha_beta(board, player, alpha=-2, beta=2):
    result = winner(board)
    if result:
        return score(board), None

    if player == "X":
        best_score = -2
        best_move = None
        for i, cell in enumerate(board):
            if cell == " ":
                board[i] = "X"
                value, _ = alpha_beta(board, "O", alpha, beta)
                board[i] = " "
                if value > best_score:
                    best_score, best_move = value, i
                alpha = max(alpha, best_score)
                if beta <= alpha:
                    break
        return best_score, best_move

    best_score = 2
    best_move = None
    for i, cell in enumerate(board):
        if cell == " ":
            board[i] = "O"
            value, _ = alpha_beta(board, "X", alpha, beta)
            board[i] = " "
            if value < best_score:
                best_score, best_move = value, i
            beta = min(beta, best_score)
            if beta <= alpha:
                break
    return best_score, best_move


def print_board(board):
    for row in range(0, 9, 3):
        print("|".join(board[row : row + 3]))


if __name__ == "__main__":
    board = ["X", "O", "X", " ", "O", " ", " ", " ", " "]
    value, move = alpha_beta(board, "X")
    print_board(board)
    print(f"Best score for X: {value}")
    print(f"Best move index: {move}")
