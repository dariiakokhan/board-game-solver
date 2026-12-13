"""torus_view.py: клітинки тора та позначки X/O (PyVista).

Нумерація: cell = row * n + col (з нуля).
Стовпці (n) ідуть по великому колу тора, рядки (m) по малому
(навколо «труби»).
"""
import numpy as np
import pyvista as pv

BIG_R = 3.0       # радіус великого кола (стовпці)
TUBE_R = 1.0      # радіус труби (рядки)
RES = 12          # розбиття однієї клітинки по кожній осі
LIFT = 0.02       # підйом позначок над поверхнею
MARK_SIZE = 0.3   # півсторона позначки як частка меншого розміру клітинки


def torus_xyz(u, v, tube=TUBE_R):
    """Точка тора за кутами u (велике коло) і v (мале коло)."""
    x = (BIG_R + tube * np.cos(v)) * np.cos(u)
    y = (BIG_R + tube * np.cos(v)) * np.sin(u)
    z = tube * np.sin(v)
    return x, y, z


def curve(u, v):
    """Ламана на поверхні тора, трохи піднята над нею."""
    points = np.column_stack(torus_xyz(u, v, TUBE_R + LIFT))
    return pv.lines_from_points(points)


def local_to_uv(u_center, v_center, a, b):
    """
    Зсув (a, b) від центра клітинки в реальних одиницях довжини
    перетворює на кути (u, v). Тому позначки мають однаковий розмір
    і форму в будь-якому місці тора.
    """
    v = v_center + b / TUBE_R
    u = u_center + a / (BIG_R + TUBE_R * np.cos(v))
    return u, v


def create_cell_meshes(m, n):
    """
    Повертає словник {cell: mesh}, де cell = row * n + col.
    Кожна клітинка тора m x n це окремий pv.PolyData.
    """
    meshes = {}
    for row in range(m):
        for col in range(n):
            u = np.linspace(2 * np.pi * col / n, 2 * np.pi * (col + 1) / n, RES + 1)
            v = np.linspace(2 * np.pi * row / m, 2 * np.pi * (row + 1) / m, RES + 1)
            big_u, big_v = np.meshgrid(u, v)
            patch = pv.StructuredGrid(*torus_xyz(big_u, big_v)).extract_surface()
            meshes[row * n + col] = patch
    return meshes


def draw_mark(plotter, cell, m, n, symbol):
    """
    Малює 'X' (червоний) або 'O' (синій) всередині клітинки cell.
    Повертає список actor (усі pickable=False), щоб їх можна було
    прибрати через plotter.remove_actor.
    """
    if symbol not in ("X", "O"):
        raise ValueError("symbol має бути 'X' або 'O'")

    row, col = divmod(cell, n)
    u_center = 2 * np.pi * (col + 0.5) / n
    v_center = 2 * np.pi * (row + 0.5) / m

    # розміри клітинки в реальних одиницях довжини
    cell_u = (BIG_R + TUBE_R * np.cos(v_center)) * 2 * np.pi / n
    cell_v = TUBE_R * 2 * np.pi / m
    h = MARK_SIZE * min(cell_u, cell_v)

    if symbol == "X":
        t = np.linspace(-h, h, 20)
        curves = [curve(*local_to_uv(u_center, v_center, t, t)),
                  curve(*local_to_uv(u_center, v_center, t, -t))]
        color = "red"
    else:
        a = np.linspace(0, 2 * np.pi, 48)
        curves = [curve(*local_to_uv(u_center, v_center,
                                       h * np.cos(a), h * np.sin(a)))]
        color = "blue"

    return [plotter.add_mesh(c, color=color, line_width=5, pickable=False)
            for c in curves]
