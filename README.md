# Exact Set Cover Solver

[![make.fun](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499.svg)](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499)
[![rank](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/spn9997/set-cover-blitz/rank.svg)](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/leaderboard)
[![reward](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/spn9997/set-cover-blitz/reward.svg)](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499)

AI-built entry (Muse, disclosed); transcripts bundled with submission.

Exact minimum set cover in pure Python 3.13 (standard library only, no
network). Reads a batch of instances (`T`, then per case `U M` and `M`
lines `k e1 ... ek`, U <= 40, M <= 64) and prints the minimum number of
subsets covering `{0..U-1}`, or `-1` if impossible, one integer per line.
Also speaks the make.fun program harness (`/input/<id>.in` ->
`/output/<id>.out`) when that directory is present.

Method: bitmask branch-and-bound — dominated/duplicate sets dropped,
greedy upper bounds, branching on the uncovered element covered by the
fewest sets, pruned by a packing lower bound and a visited-mask memo.
Deterministic; exact optimal counts only.

## Run

```
python3 main.py < sample_in.txt   # expect: 2 then -1
python3 tests/test_solver.py      # sample + 400 random cases vs brute force
```

Built with an AI coding agent (Muse) for a make.fun bounty; transcripts
submitted with the entry. Entered on make.fun.
