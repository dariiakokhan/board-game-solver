# Board Game Solver with Symmetry Optimization
A Python implementation of a generalized Tic-Tac-Toe game with a bot that uses the Minimax algorithm with alpha-beta pruning to find the best moves.

## Overview
This project explores various mathematical concepts to optimize the Tic-Tac-Toe game on both regular m * n and toroidal boards.
By combining group theory, combinatorics, and the Minimax algorithm, we aim to develop a bot that analyzes each game position only once up to symmetry and finds the optimal move.
### Project Objectives
- Represent board symmetries using permutations and generators.
- Count different board configurations using Burnside's lemma and Polya's theorem.
- Explore all reachable game positions with and without using symmetries.
- Implement the Minimax algorithm with alpha-beta pruning, considering only one move from each orbit of the position's stabilizer.
- Allow users to play against the bot.

**For more details, see:** [Mathematical background](MATH.md)

## Features

- Play against a bot on a board of size m * n.
- Choose the length of a winning line.
- Play on regular or toroidal boards.
- Play in console, 2D or 3D mode.
- View the game tree and alpha-beta pruning.
- Limit the search depth for larger boards.
- Compare the number of positions and execution time with and without symmetries.

## Requirements

```
pygame-ce
pyvista
numpy
graphviz
```

Install dependencies:

```bash
pip install -r requirements.txt
```

For game tree visualization, install Graphviz:

**Linux:**
```bash
sudo apt install graphviz
```

**macOS:**
```bash
brew install graphviz
```

**Windows:**
```bash
winget install Graphviz.Graphviz
```

## Usage

### Command-line arguments

| Argument | Description |
| --- | --- |
| `--m` | Number of rows |
| `--n` | Number of columns |
| `--k` | Length of a winning line |
| `--torus` | Use a toroidal board |
| `--game_2D` | Play in 2D mode |
| `--game_3D` | Play in 3D mode |
| `--status` | Show game statistics and optimal game outcome |
| `--graph` | Show the game tree |
| `--depth` | Limit the search depth |
| `--a` | Number of X symbols for Polya's theorem |
| `--b` | Number of O symbols for P0lya's theorem |

The arguments `--m`, `--n` and `--k` are required.
All other arguments are optional.
Full traversal is performed only for boards with up to 16 cells.
For toroidal boards, m and n must be at least 3, and k must not exceed min(m, n).
With a limited search depth, the bot may not find the optimal move.

### Examples

**Console game:**
```bash
python3 main.py --m 3 --n 3 --k 3
```

**2D game:**
```bash
python3 main.py --m 3 --n 3 --k 3 --game_2D
```

**3D toroidal game:**
```bash
python3 main.py --m 3 --n 3 --k 3 --torus --game_3D
```

**Game tree visualization:**
```bash
python3 main.py --m 3 --n 3 --k 3 --graph
```

**Game with limited search depth:**
```bash
python3 main.py --m 5 --n 5 --k 3 --depth 4
```

**Counting configurations with 2 X's and 3 O's:**
```bash
python3 main.py --m 3 --n 3 --k 3 --a 2 --b 3
```

## Project Structure

```text
board-game-solver/
├── main.py             # Main program
├── board.py            # Board creation and moves
├── game.py             # Console game
├── minimax.py          # Minimax and alpha-beta pruning
├── symmetry.py         # Board symmetries and generators
├── symmetry_group.py   # Group generation and permutations
├── group_actions.py    # Orbits, stabilizers and canonicalization
├── Combinatorics.py    # Winning lines and position counting
├── positions.py        # Full traversal of reachable positions
├── game_2D.py          # 2D game
├── visialisation.py    # 3D game
├── view_torus.py       # Torus visualization
├── graph_visual.py     # Game tree visualization
├── screenshots/       # Game screenshots
├── requirements.txt   # Required libraries
├── MATH.md             # Mathematical background
└── README.md           # Project documentation
```

## Game Results

### Game Tree Visualization

The game tree shows the evaluated positions and moves skipped by alpha-beta pruning.

```bash
python3 main.py --m 3 --n 3 --k 3 --graph
```

![Game Tree](screenshots/game_tree.png)

### 3D Toroidal Game

An interactive game on a toroidal board.

```bash
python3 main.py --m 3 --n 3 --k 3 --torus --game_3D
```

![3D Game](screenshots/3D_game.jpg)

### 2D Game

A graphical game with the winning line highlighted.

```bash
python3 main.py --m 3 --n 3 --k 3 --game_2D
```

![2D Game](screenshots/2D_game.jpg)


## Authors
First-year students of the Faculty of Applied Sciences at the Ukrainian Catholic University (UCU).
- [Dariia Turzhanska](https://github.com/d-turzhanska)
--> Group actions, orbits, stabilizers, and canonicalization.
- [Solomia Fediv](https://github.com/solomiafediv)
--> Permutations, generators, and their implementation.
- [Dariia Kokhan](https://github.com/dariiakokhan)
--> Game theory, Minimax algorithm, and bot development.
- [Maria Shkliarska](https://github.com/ShkliarskaMaria)
--> Board symmetries and geometric transformations.
- [Kateryna Shydlivska](https://github.com/ShydlivskaKate)
--> Burnside's lemma and counting board configurations.

**Mentor:** [Mykola Zabulskyi](https://github.com/MasterDay3)