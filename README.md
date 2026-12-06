# tiny-checkers-engine

An 8x8 English draughts engine for the make.fun tiny-checkers bounty: a
full move generator (compulsory captures, multi-jumps, crowning ends the
move), negamax alpha-beta with a transposition table, killer/history move
ordering, capture extensions and iterative deepening under a fixed node
budget, in one main.py of under 4 KB, Python 3.13 standard library only.
Deterministic: no clock and no randomness in the search.

Licensed MIT, see LICENSE.
