""" Basic game tic-tac-toe """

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
    board = [['n' for i in range(m)] for j in range(n)]
    return board


def print_board(board: list[list]) -> None:
    """
    Prints the board on terminal
    """
    m = len(board)
    n = len(board[0])
    for i in range(m):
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
            if board[i][j] != 'n':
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
    #   запитати за deepcopy !!!!!!!!! (чи треба, чи можна так, бо так змінює початкову)
    if move in available:
        idx = available.index(move)
        board[available[idx]] = player
    return board

def check_winner(board: list[list], k: int, available: list):
    """
    Checks wether there is horisontal or diagonal k same elements
    Args:
        board - matrix
        k - number of elements that need to be
        available - list of indexes of free spots
    Returns:
        The winner ('O' or 'X'),
        None if there is still no winner,
        'Draw' if there is no more available spaces
    """
    