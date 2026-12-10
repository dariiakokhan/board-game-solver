import time
from Combinatorics import check_winner_lines, make_tuple_move
from group_actions import canonical, move_representatives


def common_traverse(board: tuple, lines: list, visited: set):
    """
    Traverses all reachable board positions without using symmetries.
    Args:
        board - current board position.
        lines - all possible winning lines.
        visited - already visited board positions.
    """
    if board in visited:
        return None
    visited.add(board)
    if check_winner_lines(board, lines) is not None:
        return None
    available = []
    for idx, spot in enumerate(board):
        if spot == ' ':
            available.append(idx)
    for move in available:
        new_board = make_tuple_move(board, move)
        common_traverse(new_board, lines, visited)


def symmetric_traverse(board: tuple, lines: list, visited: set, group: set):
    """
    Traverses all reachable board positions using symmetries.
    Args:
        board - current board position.
        lines - all possible winning lines.
        visited - already visited canonical board positions.
        group - group of board symmetries.
    """
    canonical_board = canonical(board, group)
    if canonical_board in visited:
        return None
    visited.add(canonical_board)
    if check_winner_lines(board, lines) is not None:
        return None
    available = move_representatives(board, group)
    for move in available:
        new_board = make_tuple_move(board, move)
        symmetric_traverse(new_board, lines, visited, group)


def comparing(board: tuple, lines: list, group: set):
    """
    Compares traversal with and without using symmetries.
    Args:
        board - initial board position.
        lines - all possible winning lines.
        group - group of board symmetries.
    Returns:
        tuple: execution times and numbers of visited positions
        for both traversal methods.
    """
    common = set()
    symmetric = set()

    start_common = time.perf_counter()
    common_traverse(board, lines, common)
    end_common = time.perf_counter()

    start_symmetric = time.perf_counter()
    symmetric_traverse(board, lines, symmetric, group)
    end_symmetric = time.perf_counter()

    time_common = end_common - start_common
    time_symmetric = end_symmetric - start_symmetric

    return ((time_common, time_symmetric), (len(common), len(symmetric)))
