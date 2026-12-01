# Playtest results

Kit env + scorer, 24 games a trial.

## Practice trials (Elo)

- trial-0: 7W 11D 6L, Elo 1088
- trial-1: 4W 11D 9L, Elo 1030
- trial-2: 8W 12D 4L, Elo 1213
- Mean ≈ 1100 Elo.

## Baseline gate (checkers-lite, depth 7, per RULES)

Baseline as env entry (own code, depth 7, seeded tie-breaks), trials 0–2:
- trial-0: 2W 6D 16L, Elo 486 (11 losses on time)
- trial-1: 2W 9D 13L, Elo 657 (11 on time)
- trial-2: 2W 5D 13L, Elo 444 (9 on time; stopped early)
- Mean 529. Its search averages 0.63 s/move (max 8.77 s), so ~500 moves
  need ~315 s of its 360 s clock: it burns out.
Head-to-head, no clock, 12 games: ours 9W 3D 0L (~300 Elo ahead on the board). No engine change: above baseline on board and graded Elo (1100 vs 529).

## Direct matches (24 games each)

- vs house depth-6 (1087): 6W 11D 7L
- vs house depth-8 (1235): 2W 14D 8L
- vs depth-1 clone (10 games): 9W 0L 1D; vs greedy starter (6): 6W 0L 0D

## Checks

- Move generator vs env legal moves, 62 positions: 0 mismatches.
- Search vs brute-force minimax, depths 1–4: identical scores.
- Clock ~160–170 s of 360 s; slowest move 0.36 s. Fixed 10,000-node budget, no clock/randomness: deterministic.
- Replay: same trial x2, fixed house seed, PYTHONHASHSEED 1/2: state.json identical.

## Bugs found and fixed

1. Captured kings left a king-bit on the empty square (phantom king); fixed by clearing captured bits.
2. Aborted deepening overwrote the previous completed depth's best move; fixed: promote only completed depths.
3. Ignored the 40-ply no-capture draw, drawing won endgames; fixed by threading the count through search. Vs depth-1 clone: 5W 0L 5D → 9W 0L 1D.
