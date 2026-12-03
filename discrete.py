def compose(a, b):
    """
    Композиція двох перестановок a ∘ b: спочатку виконується b, потім a.
    Для кожної клітинки i дивимось, куди її веде b (це b[i]),
    а потім куди цей індекс веде a (це a[b[i]]).

    """
    return tuple(a[b[i]] for i in range(len(b)))

def apply_permutation(board, p):
    """
    Застосовує симетрію p до дошки: вміст клітинки i переходить
    у клітинку p[i].

    """
    new = [None] * len(board)
    for i, cell in enumerate(board):
        new[p[i]] = cell
    return tuple(new)

def make_rotation(n):
    """
    Твірна r: поворот дошки n x n на 90° за годинниковою стрілкою.
    Клітинка (рядок i, стовпець j) з індексом i*n + j переходить
    у клітинку (j, n-1-i).

    """
    return tuple(j * n + (n - 1 - i) for i in range(n) for j in range(n))

def make_reflection(n):
    """
    Твірна s: відбиття дошки n x n відносно вертикальної осі.
    Клітинка (i, j) переходить у клітинку (i, n-1-j).

    """
    return tuple(i * n + (n - 1 - j) for i in range(n) for j in range(n))

def generate_group(gens):
    """
    Породжує всю групу зі списку твірних. Починає з тотожної перестановки e,
    множить знайдені елементи на кожну твірну і додає нові, поки вони
    з'являються. Кількість елементів результату - порядок групи.

    Вхід:  gens - список твірних (перестановок однакової довжини).
    Вихід: множина перестановок. Для [r, s] на квадратній дошці - 8 елементів.

    """
    group = {tuple(range(len(gens[0])))}
    frontier = list(group)
    while frontier:
        g = frontier.pop()
        for gen in gens:
            h = compose(gen, g)
            if h not in group:
                group.add(h)
                frontier.append(h)
    return group

def check(n=3):
    """
    Перевіряє правильність симетрій дошки n x n:
      1) група, породжена r та s, має рівно 8 елементів;
      2) замкненість: композиція будь-яких двох симетрій теж є в групі;
      3) дія узгоджена з композицією: застосувати q, потім p дає ту саму
         дошку, що й застосувати compose(p, q) одразу.
    Якщо щось не виконується, AssertionError показує, яке саме твердження.

    """
    r, s = make_rotation(n), make_reflection(n)
    group = generate_group([r, s])
    assert len(group) == 8
    board = tuple(range(n * n))
    for p in group:
        for q in group:
            assert compose(p, q) in group
            left = apply_permutation(apply_permutation(board, q), p)
            assert left == apply_permutation(board, compose(p, q))
    print("Усе гаразд, порядок групи:", len(group))
