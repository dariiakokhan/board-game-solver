def board_twisting(board, angle):
    """
    Rotates the board clockwise by the given angle and returns
    the new board.
    """
    count_rows = len(board)
    count_columns = len(board[0])
    k = (angle // 90 ) % 4
    for _ in range(k):
        result = [[0] * count_rows for _ in range(count_columns)]
        for row,_ in enumerate(result):
            for column, _ in enumerate(result[row]):
                result[row][column] = board[count_rows-1-column][row]
        board = result
        count_rows,count_columns = count_columns,count_rows
    return board


def board_reflections(board, axis):
    """
    Reflects the board across the given axis and returns
    the new board.
    """
    count_rows = len(board)
    count_columns = len(board[0])
    if axis == 'horizontal' or axis == 'vertical':
        result = [[0] * count_columns for _ in range(count_rows)]
    else:
        result = [[0] * count_rows for _ in range(count_columns)]
    for row,_ in enumerate(board):
         for column, _ in enumerate(board[row]):
            if axis == 'horizontal':
                result[row][column] = board[count_rows - 1 - row][column]
            elif axis == 'vertical':
                result[row][column] = board[row][count_columns - 1 - column]
            elif axis == 'main diagonal':
                result[column][row] = board[row][column]
            elif axis == 'side diagonal':
                result[count_columns - 1 - column][count_rows - 1 - row] = board[row][column]
    return result


def get_full_symmetry_group(board):
    """
    Creates a list of all 8 possible symmetries of the board,
    including rotations and reflections.
    """
    result = []
    basic_angles = (0,90,180,270)
    basic_axises = ('horizontal','vertical','main diagonal','side diagonal')
    for angle in basic_angles:
        result.append(board_twisting(board,angle))
    for axis in basic_axises:
        result.append(board_reflections(board,axis))
    return result


def filter_unique_boards(boards):#boards = get_full_symmetry_group(board)
    """
    Filters the list of boards and returns only unique boards,
    removing all duplicates.
    """
    unique_boards = []
    for board in boards:
        if board not in unique_boards:
            unique_boards.append(board)
    return unique_boards

