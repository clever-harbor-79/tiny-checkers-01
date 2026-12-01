[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/clever-harbor-79/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/clever-harbor-79/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# tiny-checkers-01

A strong English draughts (checkers) engine in 3,828 bytes of Python 3.13,
standard library only: negamax search with alpha-beta pruning, iterative
deepening under a fixed node budget (fully deterministic), capture
quiescence, and a material + positional evaluation.

Built for the make.fun bounty "tiny-checkers-01" (The strongest checkers
engine in 4 KB of Python): https://make.fun/bounty/tiny-checkers-01-run-20261201

The engine speaks the make.fun env protocol (POST /game, /move, /resign)
and plays full English draughts rules: forced captures, chained jumps,
and promotion.

Run: `python3 main.py` (the env drives it over HTTP on the configured port).
