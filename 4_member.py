def make_symmetries(n):
    """
    Будує всі 8 симетрій квадратної дошки n x n.
    Клітинки нумеруємо рядок за рядком: клітинка (r, c) має номер r*n + c.
    Симетрія - це список perm, де perm[i] = куди переходить клітинка i.
    Є 4 повороти (на 0, 90, 180, 270 градусів), і кожен можна ще
    віддзеркалити, тому 4 * 2 = 8.

    Вхід:  n - розмір дошки.
    Вихід: список з 8 симетрій.

    """
    result = []
    for mirror in [False, True]:
        for turns in range(4):
            lst = []
            for r in range(n):
                for c in range(n):
                    a = r
                    b = c
                    if mirror:
                        b = n - 1 - b
                    for _ in range(turns):
                        a, b = b, n - 1 - a
                    lst.append(a * n + b)
            result.append(lst)
    return result


def all_boards(cells, symbols):
    """
    Створює всі можливі позиції: у кожній з cells клітинок стоїть
    один із символів symbols. Номер позиції записуємо як число
    в системі числення з основою len(symbols), а цифри - це символи.

    Вхід:  cells - кількість клітинок, symbols - рядок символів, наприклад ".XO".
    Вихід: список позицій (кортежів).

    """
    boards = []
    k = len(symbols)
    for number in range(k ** cells):
        board = []
        for _ in range(cells):
            board.append(symbols[number % k])
            number = number // k
        boards.append(tuple(board))
    return boards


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
