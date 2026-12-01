# Tiny Checkers

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![Rank](https://make.fun/badge/tiny-checkers-01-run-20261201/L200150013/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![Reward](https://make.fun/badge/tiny-checkers-01-run-20261201/L200150013/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)

English draughts engine (OpenSpiel dialect) on an 8×8 board, in a single 4,082-byte `main.py`. Python 3.13, standard library only — no model calls, fully deterministic.

## Engine

- Bitboards: four masks, one per piece class.
- Negamax alpha-beta with iterative deepening (max depth 12).
- Fixed node budget: 8,000 nodes per move.
- Quiescence over every forced capture.
- Transposition table; move ordering: TT move, captures (MVV), crownings, killer moves, history heuristic.
- Evaluation: man 100, king 250, plus piece-square tables and a trade term.

## Results

Local practice trials on the house ladder: trial-0 Elo 1,096, trial-1 Elo 1,148 — average 1,122.

Against a reimplementation of the house baseline (checkers-lite, depth 7) over 24 games: **23 wins, 1 draw, 0 losses**.

## How it runs

The engine talks to the match environment at `MAKEFUN_ENV_URL` (`POST /game`, `/move`, `/resign`). One program, one file: `main.py`.

## Files

- `main.py` — the engine (4,082 bytes)
- `README.md` — this file
- `LICENSE` — MIT
