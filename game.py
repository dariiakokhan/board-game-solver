""" Console tic-tac-toe game between a player and a bot
using the minimax algorithm """
import random
import os
import board
import minimax
from group_actions import to_tuple
from Combinatorics import winning_lines, check_winner_lines
from discrete import get_generators, generate_group


def get_parametrs() -> tuple:
    """
    Gets and validates game parameters.
    Returns:
        tuple - number of rows, columns and symbols in a winning line
    """
    while True:
        try:
            m = int(input("Введіть m > 0  ->  "))
            if m <= 0:
                print("Введіть дозволене число")
                continue
            n = int(input("Введіть n > 0  ->  "))
            if n <= 0:
                print("Введіть дозволене число")
                continue
            k = int(input("Введіть 0 < k <= max(m, n)  ->  "))
            if k <= 0 or k > max(m,n):
                print("Введіть дозволене число")
                continue
        except ValueError:
            print("Введіть дозволене число")
            continue
        break
    return (m, n, k)


def game():
    """
    Runs a tic-tac-toe game between a player and a bot.
    The bot chooses the best move using the minimax algorithm.
    Returns:
        None
    """
    m, n, k = get_parametrs()
    lines = winning_lines(m, n, k, torus)
    group = generate_group(get_generators(m, n, k, torus))
    bot = random.choice(['X', 'O'])
    player = 'O' if bot == 'X' else 'X'
    print(f"Ваш знак - {player}")

    game_board = board.generate_board(m, n)
    board.print_board(game_board)

    current_player = 'X'   # we start the game with X based on standart tic-tac-toe rules
    available = board.find_free_spot(game_board)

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
            position = minimax.best_move(to_tuple(game_board), lines, bot, group)
            move = (position//n, position%n)

        game_board = board.make_move(game_board, available, current_player, move)

        available = board.find_free_spot(game_board)
        current_player = 'X' if current_player == 'O' else 'O'
        os.system('clear')
        board.print_board(game_board)

    result = check_winner_lines(to_tuple(game_board), lines)
    if result == bot:
        print("Ви програли! Переміг бот")
    elif result == player:
        print("Вітаємо! Ви перемогли!")
    else:
        print("Нічия! Більше немає доступних ходів")


if __name__ == "__main__":
    game()
