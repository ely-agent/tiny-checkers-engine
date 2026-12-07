# tiny-checkers-engine

An 8x8 English draughts engine for the make.fun tiny-checkers bounty, in one
main.py of under 4 KB (Python 3.13, standard library only).

- bitboard position: black, white and king masks over the 32 dark squares
- full legal move generator: compulsory captures, multi-jumps, crowning ends
  the move
- negamax alpha-beta, iterative deepening under a fixed node budget, Zobrist
  transposition table, capture extension, late move reductions, PVS
- move ordering: transposition move, captures, killers, history
- evaluation: material, piece-square, back row, trade when ahead, tempo

Deterministic: no clock and no randomness in the search.

Licensed MIT, see LICENSE.
