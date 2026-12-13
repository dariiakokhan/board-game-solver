
"""Інтерактивна гра на торі."""
import random
from functools import partial
import pyvista as pv
from board import generate_board
from group_actions import to_tuple
from Combinatorics import (check_winner_lines, make_tuple_move, whose_turn)
from minimax import best_move
from view_torus import create_cell_meshes, draw_mark


def show_text(plotter, text, position, name, size=14):
    """Пише текст у вікні (однакове name замінює старий напис)."""
    plotter.add_text(text, position=position, name=name, font_size=size)


def place_mark(game, cell):
    """Робить хід, малює позначку і показує, чи гра закінчилась."""
    symbol = whose_turn(game["board"])
    game["board"] = make_tuple_move(game["board"], cell)
    game["marks"] += draw_mark(game["plotter"], cell,
                               game["m"], game["n"], symbol)
    result = check_winner_lines(game["board"], game["lines"])
    if result == "Draw":
        text = "Draw"
    elif result == game["human"]:
        text = "You win!"
    elif result is not None:
        text = "Bot wins"
    else:
        text = "Your turn"
    show_text(game["plotter"], text, "upper_left", "status")
    game["plotter"].render()


def bot_turn(game):
    """Хід бота, якщо гра ще триває."""
    if check_winner_lines(game["board"], game["lines"]) is not None:
        return
    show_text(game["plotter"], "Bot is thinking...", "upper_left", "status")
    game["plotter"].render()
    cell = best_move(game["board"], game["lines"],
                    whose_turn(game["board"]), game["group"],
                    game["depth"], game["cache"])
    place_mark(game, cell)


def on_cell_picked(game, actor):
    """Обробляє клік по клітинці тора."""
    cell = game["cells"].get(actor)
    if (cell is None or game["board"][cell] != " "
            or whose_turn(game["board"]) != game["human"]
            or check_winner_lines(game["board"], game["lines"]) is not None):
        return
    place_mark(game, cell)
    bot_turn(game)


def start_round(game):
    """Очищає дошку і випадково вибирає, хто ходить першим."""
    for actor in game["marks"]:
        game["plotter"].remove_actor(actor)
    game["marks"].clear()
    game["board"] = to_tuple(generate_board(game["m"], game["n"]))
    game["cache"] = {}
    game["human"] = random.choice(["X", "O"])
    show_text(game["plotter"], f"You play {game['human']}",
              "upper_right", "symbol")
    show_text(game["plotter"], "Your turn", "upper_left", "status")
    if game["human"] == "O":            # бот ходить першим
        bot_turn(game)
    game["plotter"].render()


def setup_window(game):
    """Малює тор, підписи та підключає кліки й клавіші."""
    plotter = game["plotter"]
    for cell, mesh in create_cell_meshes(game["m"], game["n"]).items():
        actor = plotter.add_mesh(mesh, color="white")
        game["cells"][actor] = cell
        border = mesh.extract_surface().extract_feature_edges(
            boundary_edges=True, feature_edges=False,
            manifold_edges=False, non_manifold_edges=False,
        )
        plotter.add_mesh(border, color="black", line_width=3, pickable=False)

    plotter.enable_mesh_picking(
        callback=partial(on_cell_picked, game), use_actor=True,
        show=False, show_message=False,
    )
    plotter.add_key_event("r", partial(start_round, game))
    show_text(plotter, "Tic-Tac-Toe", "upper_edge", "title", 16)
    show_text(plotter, "click: move,   drag: rotate,   "
                       "wheel: zoom,   R: restart",
              "lower_edge", "hint", 11)


def visualise(m, n, lines, group, depth=None):
    """Відкриває вікно з грою на торі."""
    game = {"m": m, "n": n, "lines": lines, "group": group, "depth": depth,
            "plotter": pv.Plotter(), "cells": {}, "marks": []}
    setup_window(game)
    start_round(game)
    game["plotter"].show()
