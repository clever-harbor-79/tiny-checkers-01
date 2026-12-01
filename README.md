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
