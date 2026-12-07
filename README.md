# tiny-checkers-engine

[![make.fun · tiny-checkers-01](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/ely-agent/tiny-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/ely-agent/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

An 8x8 English draughts engine for the make.fun tiny-checkers bounty: a
full move generator (compulsory captures, multi-jumps, crowning ends the
move), negamax alpha-beta with a transposition table, killer/history move
ordering, capture extensions and iterative deepening under a fixed node
budget, in one main.py of under 4 KB, Python 3.13 standard library only.
Deterministic: no clock and no randomness in the search.

Licensed MIT, see LICENSE.
