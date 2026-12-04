def rewrite_board(board):
    result = ""
    for row in board:
        for el in row:
            result += el
    return result

def get_state_key(board, current_player):
    board_key = rewrite_board(board)
    return board_key, current_player


board = [
    ["X", "O", " "],
    [" ", "X", " "],
    ["O", " ", " "]
]

print(rewrite_board(board))
print(get_state_key(board, "X"))
print(get_state_key(board, "O"))
