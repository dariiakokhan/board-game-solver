from game import game, arguments
from board import generate_board
from group_actions import to_tuple
from Combinatorics import winning_lines, burnside_count, poiia
from symmetry import get_generators
from symmetry_group import generate_group
from minimax import alphabeta
from positions import comparing


def main():
    m, n, k, torus, a, b = arguments()
    game_board = to_tuple(generate_board(m, n))
    lines = winning_lines(m, n, k, torus)
    group = generate_group(get_generators(m, n, torus))

    print(f"Порядок групи симетрій: {len(group)}")
    print(f"Кількість позицій за Бернсайдом: {burnside_count(group)}")
    print(f"Кількість позицій за Пойя: {poiia(group, a, b)}")

    result = alphabeta(game_board, lines, 'X', -2, 2, {}, group)
    if result == 1:
        print("Результат ідеальної гри: перемога X")
    elif result == -1:
        print("Результат ідеальної гри: перемога O")
    else:
        print("Результат ідеальної гри: нічия")

    time, count = comparing(game_board, lines, group)
    print(f"Кількість позицій без симетрій: {count[0]}")
    print(f"Кількість позицій із симетріями: {count[1]}")
    print(f"Час обходу без симетрій: {time[0]:.6f} с")
    print(f"Час обходу із симетріями: {time[1]:.6f} с")

    game(m, n, lines, group)


if __name__ == "__main__":
    main()
