"""
Розв'язувач гри (m, n, k) з урахуванням симетрій.

Частина 1: функції, які вже написані.
Частина 2: функції, які залишилось дописати (TODO).

Формати:
    матриця (бот): список списків, порожня клітинка 'n';
    кортеж (симетрії та пошук): плоский, порожня клітинка ' ',
        клітинка (i, j) має індекс i * n + j;
    perm: кортеж, вміст клітинки i переходить у клітинку perm[i];
    lines: список виграшних ліній, кожна є кортежем індексів;
    group: колекція перестановок (perm).
"""
import os
import random
import time
from copy import deepcopy


# =====================================================================
# ЧАСТИНА 1. УЖЕ НАПИСАНО
# =====================================================================

# ---------- Повороти та відбиття матриці ----------

def square_board_twisting(n, angle):
    """Перестановка для повороту дошки n*n за годинниковою стрілкою."""
    k = (angle // 90) % 4
    result = [0] * (n * n)
    for row in range(n):
        for column in range(n):
            new_row, new_column = row, column
            for _ in range(k):
                new_row, new_column = new_column, n - 1 - new_row
            result[row * n + column] = new_row * n + new_column
    return tuple(result)

def rectangular_board__twisting(m, n, angle):
    """Перестановка для повороту дошки m*n на кут, кратний 180°."""
    k = (angle // 180) % 2
    result = [0] * (m * n)
    for row in range(m):
        for column in range(n):
            new_row, new_column = row, column
            if k == 1:
                new_row, new_column = m - 1 - row, n - 1 - column
            result[row * n + column] = new_row * n + new_column
    return tuple(result)

def square_board_reflections(n, axis):
    """Перестановка для відбиття дошки n*n."""
    result = [0] * (n * n)
    for row in range(n):
        for column in range(n):
            if axis == 'horizontal':
                new_row, new_column = n - 1 - row, column
            elif axis == 'vertical':
                new_row, new_column = row, n - 1 - column
            elif axis == 'main diagonal':
                new_row, new_column = column, row
            elif axis == 'side diagonal':
                new_row, new_column = n - 1 - column, n - 1 - row
            result[row * n + column] = new_row * n + new_column
    return tuple(result)


def rectangular_board_reflections(m, n, axis):
    """Перестановка для відбиття дошки m*n."""
    result = [0] * (m * n)
    for row in range(m):
        for column in range(n):
            if axis == 'horizontal':
                new_row, new_column = m - 1 - row, column
            elif axis == 'vertical':
                new_row, new_column = row, n - 1 - column
            result[row * n + column] = new_row * n + new_column
    return tuple(result)


def filter_unique_boards(boards):
    """Прибирає дублікати дощок."""
    unique_boards = []
    for board in boards:
        if board not in unique_boards:
            unique_boards.append(board)
    return unique_boards


def make_permutation(m, n, move):
    """
    Робить: будує перестановку клітинок за правилом move(i, j) -> (i2, j2).
    Виводить (return): perm, кортеж довжини m * n.
    """
    if isinstance(move, str):      # відбиття
        if m == n:
            return square_board_reflections(n, move)
        return rectangular_board_reflections(m, n, move)

    if m == n :                     # поворот
        return square_board_twisting(n, move)
    return rectangular_board__twisting(m, n, move)

def torus_permutation(m,n,direction):
    """
    Shifts cells in another cells in given direction.
    """
    result = [0] * (m * n)
    for row in range(m):
        for column in range(n):
            if direction == 'down':
                new_row, new_column = (row + 1) % m, column
            elif direction == 'right':
                new_row, new_column = row, (column + 1) % n
            result[row * n + column] = new_row * n + new_column
    return tuple(result)
def get_generators(m, n, torus):
    """
    Робить: створює твірні: два відбиття; транспонування, якщо m == n;
    для тора ще зсуви на 1 по рядках і стовпцях.
    Виводить: список perm.
    """
    result = [make_permutation(m, n, 'horizontal'),make_permutation(m, n, 'vertical')]
    if m == n:
        result.append(make_permutation(m, n, 'main diagonal'))
    if torus:
        result.append(torus_permutation(m, n, 'down'))
        result.append(torus_permutation(m, n, 'right'))
    return result

