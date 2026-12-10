""" Basic game tic-tac-toe """
from copy import deepcopy

def generate_board(m: int, n: int) -> list[list]:
    """
    Creating a board m * n
    Args:
        n,m: int
    Returns: 
        matrix m * n
    """
    if m == 0 or n == 0:
        return None
    board = [[' ' for j in range(n)] for i in range(m)]
    return board


def print_board(board: list[list]) -> None:
    """
    Prints the board on terminal
    """
    m = len(board)
    n = len(board[0])

    for i in range(n):
        print(' ' * 3, i, end = '')
    print()

    for i in range(m):
        print(i, end = '')
        for j in range(n):
            print(' ' * 4 + board[i][j], end = '')
        print()


def find_free_spot(board: list[list]) -> list:
    """
    Finds free spots for move
    Args:
        board - matrix
    Returns:
        list of indexes of free spots
    """
    available = []
    m = len(board)
    n = len(board[0])
    for i in range(m):
        for j in range(n):
            if board[i][j] == ' ':
                available.append((i, j))
    return available


def make_move(board: list[list], available: list, player: str, move: tuple) -> list[list]:
    """
    Makes move based on available spots
    Args:
        board - matrix
        available - list of indexes of free spots
    Returns:
        board with current move
    """
    new_board = deepcopy(board)
    if move in available:
        new_board[move[0]][move[1]] = player
    return new_board


def check_horizontal(board: list[list], k: int, player_spots: list[tuple]) -> bool:
    """
    Checks whether there is horisontal k same elements
    Args:
        board - matrix
        k - number of elements that need to be
        player_spots - list of tuples (indexes) of player's taken spots
    Returns:
        True if there is k horizontal elements, False if there is not
    """
    m = len(board)
    n = len(board[0])

    for i in range(m):
        count = 0
        for j in range(n):
            if (i, j) in player_spots:
                count += 1
            else:
                count = 0
            if count == k:
                return True
    return False


def check_vertical(board: list[list], k: int, player_spots: list) -> bool:
    """
    Checks whether there is vertical k same elements
    Args:
        board - matrix
        k - number of elements that need to be
        player_spots - list of tuples (indexes) of player's taken spots
    Returns:
        True if there is k vertical elements, False if there is not
    """
    m = len(board)
    n = len(board[0])

    for j in range(n):
        count = 0
        for i in range(m):
            if (i, j) in player_spots:
                count += 1
            else:
                count = 0
            if count == k:
                return True
    return False


def check_diagonal(board: list[list], k: int, player_spots: list) -> bool:
    """
    Checks whether there is diagonal k same elements
    Args:
        board - matrix
        k - number of elements that need to be
        player_spots - list of tuples (indexes) of player's taken spots
    Returns:
        True if there is k diagonal elements, False if there is not
    """
    m = len(board)
    n = len(board[0])

    for j in range(n):
        count = 0
        i = 0
        while i < m and j < n:
            if (i, j) in player_spots:
                count += 1
            else:
                count = 0
            if count == k:
                return True
            i += 1
            j += 1

    for i in range(1, m):
        count = 0
        j = 0
        while i < m and j < n:
            if (i, j) in player_spots:
                count += 1
            else:
                count = 0
            if count == k:
                return True
            i += 1
            j += 1

    for j in range(n-1, -1, -1):
        count = 0
        i = 0
        while i < m and j >= 0:
            if (i, j) in player_spots:
                count += 1
            else:
                count = 0
            if count == k:
                return True
            i += 1
            j -= 1

    for i in range(1, m):
        count = 0
        j = n-1
        while i < m and j >= 0:
            if (i, j) in player_spots:
                count += 1
            else:
                count = 0
            if count == k:
                return True
            i += 1
            j -= 1

    return False


def check_winner(board: list[list], k: int, available: list):      # for basic board
    """
    Checks whether there is horisontal, vertical or diagonal k same elements
    Args:
        board - matrix
        k - number of elements that need to be
        available - list of indexes of free spots
    Returns:
        The winner ('O' or 'X'),
        None if there is still no winner,
        'Draw' if there is no more available spaces
    """
    m = len(board)
    n = len(board[0])
    player_o = []
    player_x = []

    for i in range(m):
        for j in range(n):
            if board[i][j] == 'O':
                player_o.append((i, j))
            elif board[i][j] == 'X':
                player_x.append((i, j))

    if (
        check_horizontal(board, k, player_o) is True
        or check_vertical(board, k, player_o) is True
        or check_diagonal(board, k, player_o) is True
    ):
        return 'O'

    if (
        check_horizontal(board, k, player_x) is True
        or check_vertical(board, k, player_x) is True
        or check_diagonal(board, k, player_x) is True
    ):
        return 'X'

    if len(available) == 0:
        return 'Draw'

    return None
