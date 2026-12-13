""" Minimax algoritm """
from board import check_winner, find_free_spot, make_move
from Combinatorics import check_winner_lines, whose_turn, make_tuple_move
from group_actions import canonical, move_representatives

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


def alphabeta(board: tuple, lines: list, symbol: str, alpha: int, beta: int, cache: dict, group: set, trace=None, depth=None) -> int:
    """
    Optimised minimax algorithm, based on alpha-beta pruning
    Args:
        board - tuple representing the current board
        lines - list of winning lines
        symbol - 'X' or 'O', bot's symbol
        group - list of board symmetries
        alpha - lower bound of the search
        beta - upper bound of the search
        cache - dictionary of previously evaluated board positions
    Returns: the best possible outcome:
        -1 if bot loses
        1 if bot wins
        0 if draw
    """
    if trace is not None:
        trace['board'] = board
        trace['children'] = []
        trace['pruned'] = []

    canonical_board = (canonical(board, group), depth)

    alpha_started = alpha
    beta_started = beta
    if canonical_board in cache:
        cached_score, bound_type = cache[canonical_board]
        if bound_type == 'EXACT':
            return cached_score
        if bound_type == 'LOWERBOUND':
            alpha = max(alpha, cached_score)
        if bound_type == 'UPPERBOUND':
            beta = min(beta, cached_score)
        if alpha >= beta:
            return cached_score
    win = check_winner_lines(board, lines)
    if win is not None:
        if win == symbol:
            cache[canonical_board] = (1, 'EXACT')
            return 1
        if win == 'Draw':
            cache[canonical_board] = (0, 'EXACT')
            return 0
        cache[canonical_board] = (-1, 'EXACT')
        return -1
    if depth == 0:
        return 0
    current_player = whose_turn(board)
    available = move_representatives(board, group)
    if current_player == symbol:
        best_score = -2
    else:
        best_score = 2
    for idx, move in enumerate(available):
        new_board = make_tuple_move(board, move)

        if trace is not None:
            child_trace = {}
        else:
            child_trace = None

        score = alphabeta(new_board, lines, symbol, alpha, beta, cache, group,
                  child_trace, None if depth is None else depth - 1)
        if trace is not None:
            trace['children'].append(child_trace)

        if current_player == symbol:
            best_score = max(best_score, score)
            alpha = max(alpha, best_score)
        else:
            best_score = min(best_score, score)
            beta = min(beta, best_score)

        if alpha >= beta:
            if trace is not None:
                trace['pruned'] = available[idx+1:]
            break
    if best_score <= alpha_started:
        bound_type = 'UPPERBOUND'
    elif best_score >= beta_started:
        bound_type = 'LOWERBOUND'
    else:
        bound_type = 'EXACT'
    cache[canonical_board] = (best_score, bound_type)
    return best_score


def best_move(board: tuple, lines: list, symbol: str, group: set, depth=None, cache=None) -> int:
    """
    Finds the best move based on alphabeta function
    Args:
        board - tuple representing the current board
        lines - list of winning lines
        symbol - 'X' or 'O', bot's symbol
        group - list of board symmetries
    Returns:
        index of the best move
    """
    if cache is None:
        cache = {}
    available = move_representatives(board, group)
    best_score = -2
    best_position = None
    alpha = -2
    beta = 2
    for move in available:
        new_board = make_tuple_move(board, move)
        score = alphabeta(new_board, lines, symbol, alpha, beta, cache, group,
                  depth=None if depth is None else depth - 1)
        if best_score < score:
            best_score = score
            best_position = move
            alpha = max(alpha, score)
        if best_score == 1:
            break
    return best_position


def move_scores(board: tuple, lines: list, symbol: str, group: set, depth=None) -> dict:
    """
    Evaluates every free cell for the player `symbol`
    Args:
        board - tuple representing the current board
        lines - list of winning lines
        symbol - 'X' or 'O', the player whose moves are evaluated
        group - list of board symmetries
        depth - search depth limit (None = full search)
    Returns:
        dict {cell index: score}, score 1 - win, 0 - draw, -1 - loss
    """
    cache = {}
    scores = {}
    for move in range(len(board)):
        if board[move] == ' ':
            new_board = make_tuple_move(board, move)
            scores[move] = alphabeta(new_board, lines, symbol, -2, 2, cache, group,
                                     depth=None if depth is None else depth - 1)
    return scores
