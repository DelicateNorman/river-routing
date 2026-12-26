"""Source-by-source replay, independent probability bounds and finite expansion."""

import json
from pathlib import Path
from collections import Counter
from math import isqrt
from fractions import Fraction as Q


def replay(edges):
    n = max(map(max, edges))
    loads = [0] * len(edges)
    tiles = set()
    for a, b, x, y in edges:
        d = abs(a - x)
        assert d == abs(b - y)
        for u in range(min(a, x), max(a, x)):
            for v in range(min(b, y), max(b, y)):
                assert (u, v) not in tiles
                tiles.add((u, v))
                node = (x, y)
                visited = set()
                while node != (0, 0):
                    assert node not in visited
                    visited.add(node)
                    j = next(j for j, e in enumerate(edges) if tuple(e[:2]) == node)
                    node = tuple(edges[j][2:])
                    loads[j] += 1
    assert tiles == {(u, v) for u in range(n) for v in range(n)}
    return Counter((abs(e[0] - e[2]), f) for e, f in zip(edges, loads))


def abounds(weights):
    # Generate the Cantor endpoints by directly interleaving bits.
    # Use concavity: chord and conditional Jensen at mean 1/2.
    h = 12
    n = 2**h
    codes = [3 * sum(4**i * ((k >> i) & 1) for i in range(h)) for k in range(n)]

    def pair(q):
        def ir(z):
            return isqrt(z * 10**48)

        v = [2 * (q * n * n + c) for c in codes]
        a = Q(sum(ir(2 * z) + ir(2 * z + 4) for z in v), 4 * n * n * 10**24)
        b = Q(sum(ir(2 * z + 2) + 1 for z in v), 2 * n * n * 10**24)
        return a, b

    low, high = pair(0)
    # L and U bracket log(2)=sum 1/(j 2^j), j>=1
    L = sum(Q(1, j * (1 << j)) for j in range(1, 81))
    U = L + Q(1, 81 * (1 << 80))
    s = Q(isqrt(2 * 10**48), 10**24)
    print(
        "baseline interval",
        float(low * s / (2 * U)),
        float(high * (s + Q(1, 10**24)) / (2 * L)),
    )
    assert low * s / (2 * U) > Q(63519, 100000)
    assert high * (s + Q(1, 10**24)) / (2 * L) < Q(63520, 100000)
    drop = (
        2 * (pair(15)[0] - pair(9)[1])
        + pair(48)[0]
        - pair(42)[1]
        - 2 * (pair(2)[1] - pair(0)[0])
    )
    assert drop > Q(2478, 10000)
    loss = 2 * (pair(2)[0] - pair(0)[1]) - 2 * (pair(15)[1] - pair(9)[0])
    assert loss > Q(197, 1000)
    print("empty-cell gain above", float(drop), "side cost alone above", float(loss))
    # Average over the 64 offsets. Empty tiles take K levels,
    # positive tiles always take one level.
    A = B = K = 0
    for (d, f), count in weights.items():
        w = Q(d * d * count, 64)
        a, b = pair(f // (d * d))
        assert f % (d * d) == 0
        A += w * a
        B += w * b
        K += w * (3 - (d.bit_length() - 1))
    assert K == Q(17, 8)
    p = Q(3, 16)
    lo = (A - high + 2 * p * low / 2) / (K + 2 * p)
    hi = (B - low + 2 * p * high / 2) / (K + 2 * p)
    lo *= s / U
    hi *= (s + Q(1, 10**24)) / L
    print("new charge interval", float(lo), float(hi))
    assert Q(6320296, 10**7) < lo < hi < Q(632030, 10**6)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    w = replay(json.loads(Path("example.json").read_text())["arrows"])
    print("loads", sorted(w.items()))
    assert w == Counter(
        {
            (1, 0): 12,
            (2, 0): 6,
            (4, 0): 1,
            (1, 2): 2,
            (1, 3): 2,
            (1, 9): 2,
            (1, 12): 2,
            (1, 42): 1,
            (1, 51): 1,
            (1, 60): 1,
            (1, 63): 1,
        }
    )
    abounds(w)
