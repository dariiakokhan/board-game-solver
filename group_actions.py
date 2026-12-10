""" Group actions, orbits, stabilizers and canonicalization of board positions """
from symmetry_group import apply_permutation

def rewrite_board(board):
    """Rewriting list as string."""
    result = ""
    for row in board:
        for el in row:
            result += el
    return result

def to_tuple(board):
    """Converts a board into a tuple."""
    board_to_string = rewrite_board(board)
    board_to_string = board_to_string.replace('n', ' ')
    return tuple(board_to_string)

def canonical(board, group):
    """Finds the lexicographically smallest symmetric version."""
    board_tuple = to_tuple(board)
    variants = []
    for perm in group:
        board_new = apply_permutation(board_tuple, perm)
        variants.append(board_new)
    return min(variants)

def stabilizer(board, group):
    """Finds permutations that do not change the board."""
    board_tuple = to_tuple(board)
    result = []
    for perm in group:
        board_new = apply_permutation(board_tuple, perm)
        if board_new == board_tuple:
            result.append(perm)
    return result

def move_representatives(board, group):
    """Finds one representative from each orbit of free cells."""
    board_tuple = to_tuple(board)
    stab = stabilizer(board, group)
    free_position = set()
    for i, position in enumerate(board_tuple):
        if position == ' ':
            free_position.add(i)
    present = []
    while free_position:
        position = min(free_position)
        present.append(position)
        orbit = set()
        for perm in stab:
            orbit.add(perm[position])
        free_position -= orbit
    return present

def get_state_key(board, current_player, group):
    """Returns the canonical board and the current player."""
    board_key = canonical(board, group)
    return board_key, current_player
