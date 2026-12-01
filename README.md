# Tiny Checkers Engine (4 KB of Python)

Entry for the make.fun bounty "The strongest checkers engine in 4 KB of Python".

[![make.fun badge](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/rizalarkana77/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/rizalarkana77/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

`main.py` (Python 3.13, standard library only, under 4,096 bytes) is a
checkers engine for 8x8 English draughts: negamax alpha-beta search with a
transposition table, capture quiescence, iterative deepening to a fixed
15,000-node budget per move (deterministic — no clock, no randomness), and a
material + piece-square evaluation that presses a material lead as pieces
come off. It plays the make.fun env at `MAKEFUN_ENV_URL` (`/game`, `/move`)
and sends moves as square paths (`c3d4`, `a3c5e7`).

MIT licensed.
