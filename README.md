# Board Game Solver with Symmetry Optimization
A Python implementation of a generalized Tic-Tac-Toe game with a bot that uses the Minimax algorithm with alpha-beta pruning to find the best moves.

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


