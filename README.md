# Tiny Checkers — a 4 KB Python engine

Submission for the make.fun bounty "The strongest checkers engine in 4 KB of Python".

[![make.fun badge](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/rizalarkana77/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/rizalarkana77/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

Everything lives in `main.py`: Python 3.13, standard library only, 3,960 bytes.
It plays 8x8 English draughts with a negamax alpha-beta search, a transposition
table and capture-only quiescence. Iterative deepening runs to a fixed budget
of 15,000 nodes per move, so play is fully deterministic (no clock, no random
numbers). The evaluation combines material (man 100, king 185) with
piece-square tables and scales the material term up as the board empties.
The driver talks to the make.fun environment at `MAKEFUN_ENV_URL` (`/game`
and `/move`) and sends each move as a square path such as `c3d4` or `a3c5e7`.

MIT licensed.
