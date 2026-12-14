""" Console tic-tac-toe game between a player and a bot
using the minimax algorithm """
import argparse
import board
import minimax
from group_actions import to_tuple
from Combinatorics import check_winner_lines


def arguments():
    """
    Gets and validates game parameters from command-line arguments.
    Returns:
        tuple - number of rows, columns, length of a winning line,
        board type, number of X and O for Polya's theorem.
    """
    parser = argparse.ArgumentParser()
    parser.add_argument('--m', type=int, required=True, help='Number of rows')
    parser.add_argument('--n', type=int, required=True, help='Number of columns')
    parser.add_argument('--k', type=int, required=True, help='Length of a winning line')
    parser.add_argument('--game_2D', action='store_true', help='Visualisated 2D game')
    parser.add_argument('--torus', action='store_true', help='Use a toroidal board')
    parser.add_argument('--graph', action='store_true', help='Build a game tree')
    parser.add_argument('--game_3D', action='store_true', help='Visualisated 3D game')
    parser.add_argument('--status', action='store_true', help="Show game statistics and optimal game outcome")
    parser.add_argument('--depth', type=int, default=None, help='Maximum search depth')
    parser.add_argument('--a', type=int, default=0)
    parser.add_argument('--b', type=int, default=0)

    args = parser.parse_args()
    m = args.m
    n = args.n
    k = args.k
    torus = args.torus
    game_2d = args.game_2D
    graph = args.graph
    game_3d = args.game_3D
    status = args.status
    depth = args.depth
    a = args.a
    b = args.b
    if m <= 0 or n <= 0 or m > 10 or n > 10:
        parser.error("Розміри дошки мають бути додатними")
    if k <= 0 or k > max(m, n):
        parser.error("Недопустиме значення k")
    if torus:
        if m < 3 or n < 3:
            parser.error("Розміри тора мають бути не меншими за 3")
        if k > min(m, n):
            parser.error("Завелике значення k для тора")
    if a < 0 or b < 0 or a + b > m * n:
        parser.error("Недопустима кількість X та O")
    if depth is not None and depth <= 0:
        parser.error("Глибина пошуку має бути додатною")
    if game_3d and not torus:
        parser.error("3D-режим доступний лише для тороїдальної дошки (--torus)")
    if game_3d and game_2d:
        parser.error("Виберіть лише один із доступних режимів")
    if game_2d and torus:
        parser.error("2D-режим доступний лише для звичайної дошки")

    return m, n, k, torus, game_2d, graph, game_3d, status, depth, a, b


def game(m, n, lines, group, bot, depth=None):
    """
    Runs a tic-tac-toe game between a player and a bot.
    The bot chooses the best move using the minimax algorithm.
    Returns:
        None
    """
    player = 'O' if bot == 'X' else 'X'
    print(f"Ваш знак - {player}")

    game_board = board.generate_board(m, n)
    board.print_board(game_board)

    current_player = 'X'   # we start the game with X based on standart tic-tac-toe rules
    available = board.find_free_spot(game_board)
    cache = {}

    while check_winner_lines(to_tuple(game_board), lines) is None:
        if current_player == player:
            while True:
                move_input = input("Зробіть хід: (напишіть координати через пробіл)  ->  ")
                move_input = move_input.split()
                if len(move_input) != 2:
                    print("Будь ласка, зробіть правильний хід")
                    continue
                try:
                    move = (int(move_input[0]), int(move_input[1]))
                    if move not in available:
                        print("Будь ласка, зробіть правильний хід")
                        continue
                except ValueError:
                    print("Будь ласка, зробіть правильний хід")
                    continue
                break

        else:
            position = minimax.best_move(to_tuple(game_board), lines, bot, group, depth, cache)
            move = (position//n, position%n)

        game_board = board.make_move(game_board, available, current_player, move)

        available = board.find_free_spot(game_board)
        current_player = 'X' if current_player == 'O' else 'O'
        board.print_board(game_board)

    result = check_winner_lines(to_tuple(game_board), lines)
    if result == bot:
        print("Ви програли! Переміг бот")
    elif result == player:
        print("Вітаємо! Ви перемогли!")
    else:
        print("Нічия! Більше немає доступних ходів")
