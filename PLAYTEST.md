# Playtest results

Measured locally with the kit's own env and scorer, 24 games a trial,
house key redrawn each trial like the real practice trials.

## Practice trials (Elo)

- trial-0: 7W 11D 6L, Elo 1088
- trial-1: 4W 11D 9L, Elo 1030
- trial-2: 8W 12D 4L, Elo 1213
- Mean ≈ 1100 Elo.

## Direct matches (24 games each, single-level gauntlets)

- vs real house depth-6 (1087): 6W 11D 7L
- vs real house depth-8 (1235): 2W 14D 8L
- vs a depth-1 clone of the house engine (10 games): 9W 0L 1D
- vs the kit's greedy starter (6 games): 6W 0L 0D

## Checks

- Move generator vs the env's legal-move lists, 62 positions: 0 mismatches.
- Search vs brute-force minimax at depths 1–4: identical scores.
- Clock: ~160–170 s of the 360 s trial clock; slowest move 0.36 s.
  Fixed 10,000-node budget a move, no clock, no randomness: deterministic,
  so a replay plays the same moves.

## Bugs found by playtesting and fixed

1. Captured kings left a king-bit on the empty square; a man moving onto
   it became a phantom king. Fixed by clearing captured squares' bits.
2. An aborted iterative-deepening depth overwrote the previous completed
   depth's best move. Fixed: promote a depth's move only when it completes.
3. The engine ignored the 40-ply no-capture draw and drew won endgames.
   Fixed by threading the no-capture count through the search. Vs the
   depth-1 clone: 5W 0L 5D → 9W 0L 1D.
