import itertools
import random
import subprocess
import sys
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from main import solve, solve_case  # noqa: E402


def brute(u, masks):
    full = (1 << u) - 1
    for r in range(len(masks) + 1):
        for combo in itertools.combinations(masks, r):
            union = 0
            for m in combo:
                union |= m
            if union == full:
                return r
    return -1


def test_sample():
    data = b"2\n5 4\n3 0 1 2\n2 2 3\n2 3 4\n3 0 2 4\n4 3\n2 0 1\n2 1 2\n1 0\n"
    assert solve(data) == b"2\n-1\n", solve(data)


def test_random_vs_brute():
    rng = random.Random(20261225)
    for trial in range(400):
        u = rng.randint(1, 14)
        m = rng.randint(1, 18)
        masks = []
        for _ in range(m):
            mask = 0
            for e in range(u):
                if rng.random() < 0.35:
                    mask |= 1 << e
            masks.append(mask)
        got, want = solve_case(u, masks), brute(u, masks)
        assert got == want, (trial, u, masks, got, want)


def test_large_planted():
    # U=40, M=64: 8 planted disjoint groups of 5 plus random decoys.
    rng = random.Random(7)
    masks = []
    for g in range(8):
        mask = 0
        for e in range(g * 5, g * 5 + 5):
            mask |= 1 << e
        masks.append(mask)
    for _ in range(56):
        mask = 0
        for e in rng.sample(range(40), rng.randint(2, 6)):
            mask |= 1 << e
        masks.append(mask)
    rng.shuffle(masks)
    assert solve_case(40, masks) <= 8


def test_cli_stdin():
    p = subprocess.run([sys.executable, os.path.join(ROOT, "main.py")],
                       input=b"1\n3 2\n2 0 1\n1 2\n", capture_output=True)
    assert p.stdout == b"2\n", p.stdout


if __name__ == "__main__":
    test_sample(); test_random_vs_brute(); test_large_planted(); test_cli_stdin()
    print("set-cover tests OK")
