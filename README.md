# Tiny Checkers — a 4 KB checkers engine

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Muspinku/makefun-tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Muspinku/makefun-tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers engine in under 4 KB of Python 3.13 (stdlib only) for
[make.fun's "The strongest checkers engine in 4 KB of Python" bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201)
($250, 10 places), playing the house ladder through the trial env.

## The engine (`main.py`, 3,974 bytes)

- Bitboard move generator: compulsory captures, multi-jumps, crowning ends the move; verified vs the env's referee.
- Negamax alpha-beta, iterative deepening on a **fixed node budget**
  (10,000 nodes a move, never a clock — replays identically),
  transposition table, capture/history ordering.
- Quiescence through every forced capture; 40-ply no-capture draws
  scored as draws in the search.
- Evaluation: material (man 100, king 175) + piece-square terms + a trade bonus that grows as pieces come off.

## Playtesting

See [PLAYTEST.md](PLAYTEST.md): mean ≈ 1100 Elo, 9W 3D 0L vs baseline. MIT — [LICENSE](LICENSE).
