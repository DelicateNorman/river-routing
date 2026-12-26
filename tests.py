"""Exhaust small basins. Check finite trees, tube counts and the adaptive rule."""

from itertools import product
from collections import Counter
import json
from pathlib import Path
import math
from model import Q
from check import test, template, cell


def exercise(n):
    v = [(i, j) for j in range(n) for i in range(n) if i or j]
    choices = [
        [
            (a, b, k)
            for a, b, k in [
                (i - 1, j, "W"),
                (i, j - 1, "S"),
                (i + 1, j, "E"),
                (i, j + 1, "N"),
            ]
            if 0 <= a < n and 0 <= b < n
        ]
        for i, j in v
    ]
    valid = monotone = cycles = 0
    best = [math.inf] * 2
    for seq in product(*choices):
        f = dict(zip(v, seq))
        t = "." + "".join(s[2] for s in seq)
        rows = [t[i : i + n] for i in range(0, n * n, n)]
        m = Counter()
        wrong = 0
        for site in v:
            seen = set()
            while site != (0, 0) and site not in seen:
                seen.add(site)
                m[site] += 1
                a, b, h = f[site]
                wrong += int(h in "NE")
                site = (a, b)
            if site != (0, 0):
                break
        else:
            valid += 1
            monotone += int(not wrong)
            assert sum(m.values()) == n * n * (n - 1) + 2 * wrong
            cost = sum(map(math.sqrt, m.values()))
            rate = float(test({"grid": rows}))
            assert abs(rate - cost / (n * n * math.log(n))) < 1e-12
            best[0] = min(best[0], cost)
            if not wrong:
                best[1] = min(best[1], cost)
            for cut in range(1, n * n + 1):
                H = [p for p in v if m[p] >= cut]
                for s in range(2 * n + 1):
                    pts = set()
                    for i, j in H + [(0, 0)]:
                        for x in range(-s if wrong else 0, s + 1):
                            for y in range(-s if wrong else 0, s + 1):
                                if abs(x) + abs(y) <= s:
                                    pts.add((i + x, j + y))
                    cap = (
                        (1 + 2 * s * (s + 1) + (2 * s + 1) * len(H))
                        if wrong
                        else ((s + 1) * (s + 2) // 2 + (s + 1) * len(H))
                    )
                    assert len(pts) <= cap
            continue
        try:
            test({"grid": rows})
        except ValueError:
            cycles += 1
            continue
        raise ArithmeticError("cycle accepted")
    print(
        "side, trees, monotone, rejected cycles, raw cost minima",
        n,
        valid,
        monotone,
        cycles,
        best,
    )
    assert valid == {2: 4, 3: 192}[n] and monotone == 2 ** ((n - 1) ** 2)


def finite():
    obj = json.loads(Path("example.json").read_text())
    hist = template(8, obj["arrows"])
    reported = {}
    for h in range(1, 15):

        def cost(k, q):
            if not k:
                return math.sqrt(q)
            if not q and k >= 3:
                return sum(
                    float(Q(n * d * d, 64)) * cost(k - 4 + d.bit_length(), w // (d * d))
                    for (d, w), n in hist.items()
                )
            return (
                cost(k - 1, 4 * q) + cost(k - 1, 4 * q + 3) + 2 * cost(k - 1, 0)
            ) / 4

        from functools import lru_cache

        cost = lru_cache(None)(cost)
        if h in [3, 6, 10, 14]:
            reported[h] = cost(h, 0)
    print("finite depths and normalized terminal charges", reported)
    assert test(obj) < Q(63203, 100000)
    bad = [
        {"grid": [".S", "WW"]},
        {"grid": [".W", "EE"]},
        {"grid": [".W", "EW"]},
        {"grid": [".W", "S."]},
        {"grid": [".W", "SS"], "diamond": 2},
        {"diamond": 4, "arrows": obj["arrows"]},
    ]
    for i, z in [
        (0, [4, 4, 4, 3]),
        (0, [True, 4, 3, 3]),
        (0, [3, 3, 4, 4]),
        (2, obj["arrows"][1]),
        (-1, [1, 5, 3, 7]),
        (-1, [0, 6, 2, 8]),
    ]:
        a = obj["arrows"].copy()
        a[i] = z
        bad.append(dict(diamond=8, arrows=a))
    for d in bad:
        try:
            test(d)
        except ValueError:
            continue
        raise ArithmeticError(d)
    print("malformed, overlapping, cyclic or invalid controls rejected", len(bad))
    # A fractional incoming load, independent rigorous lower test on the checker enclosure.
    from math import isqrt

    for w, d in [(1, 2), (3, 8), (19, 4)]:
        h = 10
        s = d * 2**h
        upper = cell(w, d, h)
        # Upper computed from the digit endpoints must be above each cylinder midpoint average.
        xs = [sum(3 * 4**j for j in range(h) if i >> j & 1) for i in range(2**h)]
        lo = sum(isqrt((w * 4**h * 2 + d * d * (2 * x + 1)) * 2 * 10**32) for x in xs)
        assert upper > Q(lo, 2 * 10**16 * s * 2**h)
    return hist


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    exercise(2)
    exercise(3)
    finite()
