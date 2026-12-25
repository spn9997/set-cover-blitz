#!/usr/bin/env python3
"""Exact minimum set cover solver.

Input (stdin, or /input/<id>.in in the make.fun program harness):
  T, then per case: U M, then M lines "k e1 ... ek".
Output: minimum number of subsets covering {0..U-1}, or -1, one per line.

Method: bitmask branch-and-bound. Dominated/duplicate sets are dropped,
essential sets are forced, a greedy cover gives the upper bound, and the
search branches on the uncovered element covered by the fewest sets (MRV),
pruned by a packing lower bound and a visited-mask memo. Exact, stdlib only,
deterministic. AI-built entry; see README.
"""
import os
import sys
sys.setrecursionlimit(10000)


def solve_case(u, masks):
    full = (1 << u) - 1
    # Dedupe, drop empties, drop dominated sets (subset of another set).
    uniq = sorted({m for m in masks if m}, key=lambda m: -m.bit_count())
    kept = []
    for m in uniq:
        if not any(m | k == k for k in kept):
            kept.append(m)
    masks = kept
    union = 0
    for m in masks:
        union |= m
    if union != full:
        return -1
    if full == 0:
        return 0

    # Greedy upper bounds: plain max-gain plus deterministic tie variants.
    sizes = [m.bit_count() for m in masks]  # cached: greedy rescans masks

    def greedy(score):
        uncovered, chosen = full, 0
        while uncovered:
            best, best_key = 0, None
            for i, m in enumerate(masks):
                gain = (m & uncovered).bit_count()
                if gain:
                    key = score(gain, sizes[i], i)
                    if best_key is None or key > best_key:
                        best, best_key = m, key
            uncovered &= ~best
            chosen += 1
        return chosen

    upper = min(
        greedy(lambda g, s, i: (g, s, -i)),
        greedy(lambda g, s, i: (g, -s, -i)),
        greedy(lambda g, s, i: (g * g / s, g, -i)),
    )

    # conflict[e]: elements that can share a set with e (packing bound).
    conflict = [0] * u
    by_elem = [[] for _ in range(u)]
    for m in masks:
        mm = m
        while mm:
            low = mm & -mm
            e = low.bit_length() - 1
            conflict[e] |= m
            by_elem[e].append(m)
            mm ^= low
    for lst in by_elem:
        lst.sort(key=lambda m: -m.bit_count())

    best = [upper]
    seen = {}

    def packing_bound(uncovered):
        # Maximal set of elements no two of which fit in one subset:
        # each needs its own subset in any cover.
        pool, count = uncovered, 0
        while pool:
            low = pool & -pool
            e = low.bit_length() - 1
            count += 1
            pool &= ~conflict[e]
        return count

    def dfs(uncovered, depth):
        if not uncovered:
            if depth < best[0]:
                best[0] = depth
            return
        if depth + 1 >= best[0]:
            return
        prev = seen.get(uncovered)
        if prev is not None and prev <= depth:
            return
        seen[uncovered] = depth
        # Lower bounds: packing, and ceil by largest possible gain.
        max_gain = 0
        for m in masks:
            g = (m & uncovered).bit_count()
            if g > max_gain:
                max_gain = g
        need = -(-uncovered.bit_count() // max_gain)
        pb = packing_bound(uncovered)
        if pb > need:
            need = pb
        if depth + need >= best[0]:
            return
        # Branch on the uncovered element with fewest covering sets.
        branch, branch_sets = None, None
        mm = uncovered
        while mm:
            low = mm & -mm
            e = low.bit_length() - 1
            cands = by_elem[e]
            if branch_sets is None or len(cands) < len(branch_sets):
                branch, branch_sets = e, cands
                if len(cands) <= 2:
                    break
            mm ^= low
        ordered = sorted(branch_sets,
                           key=lambda m: -(m & uncovered).bit_count())
        for m in ordered:
            dfs(uncovered & ~m, depth + 1)
            if depth + need >= best[0]:
                return

    dfs(full, 0)
    return best[0]


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return b""
    it = iter(nums)
    t = next(it)
    out = []
    for _ in range(t):
        try:
            u = next(it); m = next(it)
        except StopIteration:
            break
        masks = []
        for _ in range(m):
            try:
                k = next(it)
            except StopIteration:
                k = 0
            mask = 0
            for _ in range(k):
                try:
                    e = next(it)
                except StopIteration:
                    break
                if 0 <= e < u:
                    mask |= 1 << e
            masks.append(mask)
        out.append(str(solve_case(u, masks)))
    return ("\n".join(out) + ("\n" if out else "")).encode()


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        names = [n for n in os.listdir(in_dir) if n.endswith(".in")]
    except OSError:
        names = []
    if names:
        os.makedirs(out_dir, exist_ok=True)
        for name in sorted(names):
            with open(os.path.join(in_dir, name), "rb") as f:
                result = solve(f.read())
            with open(os.path.join(out_dir, name[:-3] + ".out"), "wb") as f:
                f.write(result)
    else:
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
