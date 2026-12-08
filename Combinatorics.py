def fixed_points(perm, boards):
    """
    Рахує нерухомі точки симетрії perm: позиції, які після симетрії
    не змінились. Вміст клітинки i переходить у клітинку perm[i].

    Вхід:  perm - симетрія, boards - список позицій.
    Вихід: кількість нерухомих позицій.

    """
    count = 0
    for board in boards:
        new = [None] * len(board)
        for i, _ in enumerate(board):
            new[perm[i]] = board[i]
        if tuple(new) == board:
            count = count + 1
    return count


def count_unique(symmetries, boards):
    """
    Лема Бернсайда: кількість унікальних позицій дорівнює сумі нерухомих
    точок усіх симетрій, поділеній на кількість симетрій.

    Вхід:  symmetries - список симетрій, boards - список позицій.
    Вихід: кількість різних позицій з точністю до симетрії.

    """
    total = 0
    for perm in symmetries:
        total = total + fixed_points(perm, boards)
    return total // len(symmetries)


def cycle_lengths(perm):
    """
    Розбиває симетрію на цикли ("кружечки") і повертає їхні довжини.
    Беремо клітинку і йдемо за perm, поки не повернемось у початок.
    Клітинки, де вже були, позначаємо в списку visited.

    Вхід:  perm - симетрія.
    Вихід: список довжин циклів. Для повороту 2x2 [1, 3, 0, 2] це [4].

    """
    visited = [False] * len(perm)
    lengths = []
    for start in range(len(perm)):
        if visited[start] is False:
            length = 0
            cell = start
            while visited[cell] is False:
                visited[cell] = True
                cell = perm[cell]
                length = length + 1
            lengths.append(length)
    return lengths


def poiia(symmetries, a, b):
    """
    Теорема Пойя: кількість унікальних позицій з рівно a хрестиками
    і b нуликами (решта клітинок порожні).
    Кожен цикл довжини l симетрії має бути одного кольору: порожній,
    весь з X (додає l хрестиків) або весь з O (додає l нуликів).
    table[i][j] - скількома способами набрати i хрестиків і j нуликів.
    Для кожного циклу таблицю оновлюємо. Сума table[a][b] по всіх
    симетріях, поділена на їх кількість, і є відповідь.

    Вхід:  symmetries - список симетрій, a - кількість X, b - кількість O.
    Вихід: кількість різних позицій з a хрестиками і b нуликами.

    """
    total = 0
    for perm in symmetries:
        table = []
        for i in range(a + 1):
            table.append([0] * (b + 1))
        table[0][0] = 1
        for length in cycle_lengths(perm):
            new_table = []
            for i in range(a + 1):
                new_table.append([0] * (b + 1))
            for i in range(a + 1):
                for j in range(b + 1):
                    new_table[i][j] = new_table[i][j] + table[i][j]
                    if i >= length:
                        new_table[i][j] = new_table[i][j] + table[i - length][j]
                    if j >= length:
                        new_table[i][j] = new_table[i][j] + table[i][j - length]
            table = new_table
        total = total + table[a][b]
    return total // len(symmetries)
    
# ===================== Частина 3: правила гри, тор, введення (+ лема) ==================
#лема ( needed for count_unique(...) ):
def burnside_count(group):
    """
    Робить: лема Бернсайда без переліку дощок: у кожної симетрії
    3 ** (кількість циклів) нерухомих точок; усереднює по групі.
    Виводить: int, кількість нееквівалентних заповнень.
    """
    total = 0
    for perm in group:
        cycles = len(cycle_lengths(perm))
        total = total + 3 ** cycles
    return total // len(group)
    
# частина 3:
def winning_lines(m, n, k, torus):
    """
    Робить: будує всі лінії з k клітинок (горизонталі, вертикалі,
    діагоналі); на торі переходить через краї; прибирає дублікати.
    Виводить: список кортежів індексів.
    """
    directions = [(0, 1), (1, 0), (1, 1), (1, -1)]
    lines = []

    for i in range(m):
        for j in range(n):
            for dir_i, dir_j in directions:
                line = []
                inside = True  # чи лінія повністю на дошці

                for t in range(k):
                    row = i + t * dir_i
                    col = j + t * dir_j
                    if torus:
                        row = row % m
                        col = col % n
                    if row < 0 or row >= m or col < 0 or col >= n:
                        inside = False
                    line.append(row * n + col)

                if inside:
                    line.sort()
                    line = tuple(line)
                    if line not in lines:
                        lines.append(line)
    return lines


def check_winner_lines(board, lines):
    """
    Робить: перевіряє кортеж board на звичайній дошці або торі.
    Виводить: 'X', 'O', 'Draw' (немає вільних клітинок) або None.
    """
    for line in lines:
        first = board[line[0]]
        if first == ' ':
            continue
        all_same = True
        for cell in line:
            if board[cell] != first:
                all_same = False
                break
        if all_same:
            return first

    if ' ' not in board:
        return 'Draw'
    return None


def whose_turn(board):
    """
    Робить: за кількістю 'X' та 'O' визначає, чий хід (X перший).
    Виводить: 'X' або 'O'.
    """
    x_count = 0
    o_count = 0
    for cell in board:
        if cell == 'X':
            x_count += 1
        elif cell == 'O':
            o_count += 1
    if x_count == o_count:
        return 'X'
    return 'O'


def make_tuple_move(board, cell):
    """
    Робить: ставить позначку гравця, чий хід, у вільну клітинку cell.
    Виводить: новий кортеж (старий не змінюється).
    """
    if board[cell] != ' ':
        print("Клітинка зайнята")
        return board
    player = whose_turn(board)
    new_board = list(board)
    new_board[cell] = player
    return tuple(new_board)


def get_board_type(m, n, k):
    """
    Робить: питає тип дошки; тор дозволяє лише якщо m, n >= 3
    і k <= min(m, n), інакше просить вибрати знову.
    Виводить: True для тора, False для звичайної дошки.
    """
    while True:
        answer = input("Тип дошки (1 - звичайна, 2 - тор)  ->  ").strip()
        if answer == '1':
            return False
        if answer == '2':
            if m >= 3 and n >= 3 and k <= min(m, n):
                return True
            print("Тор можливий лише якщо m, n >= 3 і k <= min(m, n). "
                  "Виберіть знову.")
        else:
            print("Введіть 1 або 2")
