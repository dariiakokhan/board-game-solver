""" Graphical interface of the game (Pygame), regular board only.
Mouse click - your move, R - new game.
All numbers (group order, Burnside, Polya, traversal) are printed in the terminal,
the window shows only the game. """
import pygame
from Combinatorics import check_winner_lines, make_tuple_move, whose_turn
from minimax import best_move, move_scores

HINT_COLORS = {1: (190, 235, 200), 0: (255, 240, 170), -1: (250, 200, 200)}


def gui_game(m, n, lines, group, bot_symbol=None, depth=None):
    """
    Робить: відкриває вікно з грою проти бота на звичайній дошці m x n.
    Бот шукає хід через best_move (alpha-beta з урахуванням симетрій group).
    Розмір вікна підлаштовується під m і n, а виграшна довжина k
    вже закладена в lines.
    Вхід: m, n - розміри дошки, lines - виграшні лінії, group - симетрії.
    Виводить: нічого (функція закінчується, коли закрити вікно).
    """
    pygame.init()

    cell = max(30, min(100, 700 // max(m, n)))
    top = 60
    board_width = n * cell
    width = max(board_width, 360)
    offset = (width - board_width) // 2
    height = top + m * cell

    screen = pygame.display.set_mode((width, height))
    pygame.display.set_caption("Tic-Tac-Toe")
    text_font = pygame.font.Font(None, 32)
    big_font = pygame.font.Font(None, cell)
    clock = pygame.time.Clock()

    show_hints = False
    hints = {}
    hints_board = None
    restart = True
    running = True
    bot = None
    while running:
        if restart:
            if bot_symbol is not None:
                bot = bot_symbol
                bot_symbol = None
            elif bot is None:
                bot = "O"
            else:
                bot = "O" if bot == "X" else "X"
            player = "O" if bot == "X" else "X"
            board = tuple(" " * (m * n))
            cache = {}
            result = None
            last_bot_move = None
            restart = False


        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                restart = True
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_h:
                show_hints = not show_hints
            elif event.type == pygame.MOUSEBUTTONDOWN:
                x, y = event.pos
                col = (x - offset) // cell
                row = (y - top) // cell
                if x >= offset and y >= top and row < m and col < n:
                    number = row * n + col
                    if result is None and whose_turn(board) == player and board[number] == " ":
                        board = make_tuple_move(board, number)
                        result = check_winner_lines(board, lines)


        if result == bot:
            text = "You lost! (R - new game)"
        elif result == player:
            text = "You won! (R - new game)"
        elif result == "Draw":
            text = "Draw! (R - new game)"
        elif whose_turn(board) == bot:
            text = "Bot is thinking..."
        else:
            text = "Your turn (" + player + "). H - hints"


        win_cells = []
        if result == "X" or result == "O":
            for line in lines:
                all_same = True
                for c in line:
                    if board[c] != result:
                        all_same = False
                if all_same:
                    win_cells = line


        if show_hints and result is None and whose_turn(board) == player:
            if hints_board != board:
                hints = move_scores(board, lines, player, group, depth)
                hints_board = board
        else:
            hints = {}
            hints_board = None

        screen.fill((245, 245, 240))
        screen.blit(text_font.render(text, True, (30, 30, 30)), (15, 18))
        for i in range(m * n):
            x = offset + (i % n) * cell
            y = top + (i // n) * cell
            rect = pygame.Rect(x, y, cell, cell)
            if i in hints:
                pygame.draw.rect(screen, HINT_COLORS[hints[i]], rect)
            if i == last_bot_move:
                pygame.draw.rect(screen, (200, 225, 255), rect)
            if i in win_cells:
                pygame.draw.rect(screen, (255, 230, 120), rect)
            pygame.draw.rect(screen, (60, 60, 60), rect, 2)
            if board[i] == "X":
                letter = big_font.render("X", True, (200, 60, 60))
                screen.blit(letter, letter.get_rect(center=rect.center))
            elif board[i] == "O":
                letter = big_font.render("O", True, (50, 100, 190))
                screen.blit(letter, letter.get_rect(center=rect.center))
        pygame.display.flip()


        if result is None and whose_turn(board) == bot:
            pygame.time.wait(300)
            move = best_move(board, lines, bot, group, depth, cache)
            board = make_tuple_move(board, move)
            last_bot_move = move
            result = check_winner_lines(board, lines)

        clock.tick(30)

    pygame.quit()
