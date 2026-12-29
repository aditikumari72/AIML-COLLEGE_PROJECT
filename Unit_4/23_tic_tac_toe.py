from functools import lru_cache

lines = [(0,1,2), (3,4,5), (6,7,8), (0,3,6),
         (1,4,7), (2,5,8), (0,4,8), (2,4,6)]


@lru_cache(None)
def minimax(board, turn):
    for a, b, c in lines:
        if board[a] == board[b] == board[c] != ".":
            return (1 if board[a] == "X" else -1), None
    if "." not in board:
        return 0, None

    other = "O" if turn == "X" else "X"
    choices = []
    for i, cell in enumerate(board):
        if cell == ".":
            child = board[:i] + turn + board[i+1:]
            value, reply = minimax(child, other)
            if reply is None and value != 0:
                return value, i  # Prefer an immediate win.
            choices.append((value, i))
    choose = max if turn == "X" else min
    return choose(choices, key=lambda pair: pair[0])


board = "XX." ".O." "..."  # O plays next.
turn = "O"
print("Start =", board, "(dots are empty)")
while True:
    score, move = minimax(board, turn)
    if move is None:
        print({1: "X wins", 0: "Draw", -1: "O wins"}[score])
        break
    board = board[:move] + turn + board[move+1:]
    print(turn, "plays", move+1, "->", board[:3], board[3:6], board[6:])
    turn = "O" if turn == "X" else "X"
