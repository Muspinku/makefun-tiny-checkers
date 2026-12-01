# Tiny Checkers — a 4 KB checkers engine

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Muspinku/makefun-tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Muspinku/makefun-tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers engine in under 4 KB of Python 3.13 (stdlib only) for
[make.fun's "The strongest checkers engine in 4 KB of Python" bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201)
($250, 10 places). It plays the house ladder — random mover up to 125k-node
alpha-beta engines giving one- and two-man odds — through the trial env.

## The engine (`main.py`, 3,974 bytes)

- Bitboard move generator: compulsory captures, multi-jumps, crowning ends
  the move; verified move-for-move against the env's referee.
- Negamax alpha-beta, iterative deepening on a **fixed node budget**
  (10,000 nodes a move, never a clock — every trial replays identically),
  transposition table, capture/history move ordering.
- Quiescence through every forced capture; 40-ply no-capture draws are
  scored as draws in the search.
- Evaluation: material (man 100, king 175) + piece-square terms
  (advancement, centre, back-rank guard, king centrality) + a trade bonus
  that grows as pieces come off.

## Playtesting

See [PLAYTEST.md](PLAYTEST.md): mean ≈ 1100 Elo over three practice trials
with the kit's own env and scorer. MIT — see [LICENSE](LICENSE).
