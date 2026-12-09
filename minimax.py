""" Minimax algoritm """
from board import check_winner, find_free_spot, make_move

def get_score(board: list[list], available: list, symbol: str, k: int):
    """
    Checks current board status for minimax
    Args:
        board - matrix
        available - list of indexes of free spots
        k - number of elements that need to be in positions
        symbol - 'X' or 'O', bot's symbol
    Returns:
        -1 if bot loses
        1 if bot wins
        0 if draw
        None if there is no winner yet
    """
    current_board = check_winner(board, k, available)
    if current_board == symbol:
        return 1
    if current_board == 'Draw':
        return 0
    if current_board is None:
        return None
    return -1


def minimax(board: list[list], available: list, symbol: str, k: int, current_player: str):
    """
    Minimax algoritm. Recursive functions that predict the outcome of a game
    Args:
        board - matrix
        available - list of indexes of free spots
        k - number of elements that need to be in positions
        symbol - 'X' or 'O', bot's symbol
    Returns: the best possible outcome:
        -1 if bot loses
        1 if bot wins
        0 if draw
    """
    next_player = ''
    if get_score(board, available, symbol, k) is not None:
        return get_score(board, available, symbol, k)

    if current_player == 'X':
        next_player = 'O'
    elif current_player == 'O':
        next_player = 'X'
    hiden_moves_scores = []
    for move in available:
        new_board = make_move(board, available, current_player, move)
        new_available = find_free_spot(new_board)
        hiden_moves_scores.append(minimax(new_board, new_available, symbol, k, next_player))

    if current_player == symbol:
        return max(hiden_moves_scores)
    return min(hiden_moves_scores)


def minimax_coordinates(board: list[list], available: list, symbol: str, k: int, current_player: str) -> tuple:
    """
    Finds coordinates of the best move based on minimax function
    Args:
        board - matrix
        available - list of indexes of free spots
        k - number of elements that need to be in positions
        symbol - 'X' or 'O', bot's symbol
    Returns:
        coordinates of the best move - tuple
    """
    next_player = ''
    d = {coordinates: None for coordinates in available}
    for move in available:
        new_board = make_move(board, available, current_player, move)
        new_available = find_free_spot(new_board)
        if current_player == 'X':
            next_player = 'O'
        elif current_player == 'O':
            next_player = 'X'
        d[move] = minimax(new_board, new_available, symbol, k, next_player)

    win = []
    draw = []
    lose = []

    for coordinates, value in d.items():
        if value == 1:
            win.append(coordinates)
        elif value == 0:
            draw.append(coordinates)
        else:
            lose.append(coordinates)

    if win:
        return win[0]
    if draw:
        return draw[0]
    return lose[0]
