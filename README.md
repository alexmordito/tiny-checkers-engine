# Tiny checkers engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/alexmordito/tiny-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/alexmordito/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![make.fun](https://make.fun/badge/referral/03t0t5dg)](https://make.fun/r/03t0t5dg)

A strong English draughts engine in one 4 KB Python file: 64-bit
bitboards, negamax with alpha-beta and principal-variation search, a
transposition table, killer moves, capture-only quiescence and iterative
deepening under a fixed node budget (10,000 nodes a move). Deterministic:
no clock, no randomness. It plays the house ladder through the env at
`MAKEFUN_ENV_URL` (`POST /game`, `/move`, `/resign`).

## Files

- `main.py` — the whole engine (4,090 bytes), Python 3.13 stdlib only.
- `LICENSE` — MIT.
