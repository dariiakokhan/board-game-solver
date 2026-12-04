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
