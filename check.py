"""Certify an upper bound on drainage energy from a finite tree or a template."""

from collections import Counter, defaultdict, deque
from fractions import Fraction as Q
from pathlib import Path
from math import isqrt
from functools import lru_cache
import json
import sys
from model import G, need, sqrt_interval, log_interval


@lru_cache(None)
def cell(weight, d, depth):
    # External input in units of a d x d cell is weight/d^2.
    if weight % (d * d) == 0:
        return G(weight // (d * d), depth)[1]
    codes = [0]
    for _ in range(depth):
        codes = [4 * i + h for i in codes for h in (0, 3)]
    hi = sum(
        isqrt(((weight << (2 * depth)) + d * d * (i + 1)) << 136) + 1 for i in codes
    )
    return Q(hi, d << (68 + 2 * depth))


def template(n, rows):
    need(type(n) is int and n >= 2 and n & (n - 1) == 0, "dyadic side")
    need(type(rows) is list and len(rows) > 0, "need arrows")
    dirs = defaultdict(list)
    inc = Counter()
    blocks = set()
    nodes = set()
    total = 0
    for e in rows:
        need(type(e) is list and len(e) == 4, "arrow format")
        need(all(type(v) is int and 0 <= v <= n for v in e), "coordinate")
        x, y, a, b = e
        d = abs(x - a)
        need(0 < d < n and d == abs(y - b) and d & (d - 1) == 0, "proper dyadic cell")
        need(x % d == y % d == 0, "alignment")
        key = (d, min(x, a), min(y, b))
        need(key not in blocks, "duplicate block")
        blocks.add(key)
        total += d * d
        dirs[x, y].append((a, b, d))
        nodes.update([(x, y), (a, b)])
        inc[a, b] += 1
    need(total == n * n, "area")
    for d, x, y in blocks:
        h = 2 * d
        while h < n:
            need((h, x - x % h, y - y % h) not in blocks, "overlap")
            h *= 2
    need((0, 0) in nodes and not dirs[0, 0], "outlet")
    todo = deque(v for v in nodes if not inc[v])
    masses = Counter()
    hist = Counter()
    while todo:
        p = todo.popleft()
        need(p == (0, 0) or dirs[p], "extra sink")
        for j, (a, b, d) in enumerate(dirs[p]):
            w = 0 if j else masses[p]
            hist[d, w] += 1
            masses[a, b] += w + d * d
            inc[a, b] -= 1
            if inc[a, b] == 0:
                todo.append((a, b))
    need(sum(hist.values()) == len(rows) and masses[0, 0] == n * n, "cyclic graph")
    return hist


def bound(n, rows, depth=14):
    hist = template(n, rows)
    p = K = A = 0
    for (d, w), count in hist.items():
        z = Q(count * d * d, n * n)
        p += z * (w > 0)
        K += z * ((n // d).bit_length() - 1)
        A += z * cell(w, d, depth)
    low, high = G(0, depth)
    b = high / 2
    gain = max(0, (K * b - (A - low)) / (K + 2 * p))
    return (b - gain) * sqrt_interval(2)[1] / log_interval(2)[0]


def plain(rows):
    n = len(rows)
    need(type(rows) is list and n >= 2, "square size")
    D = {"E": (1, 0), "W": (-1, 0), "N": (0, 1), "S": (0, -1)}
    edges = {}
    incoming = Counter()
    for j, row in enumerate(rows):
        need(type(row) is str and len(row) == n, "row length")
        for i, c in enumerate(row):
            if (i, j) == (0, 0):
                need(c == ".", "outlet marker")
                continue
            need(c in D, "invalid direction")
            x, y = D[c]
            p = i + x, j + y
            need(0 <= p[0] < n and 0 <= p[1] < n, "leaving grid")
            edges[i, j] = p
            incoming[p] += 1
    todo = deque(v for v in edges if incoming[v] == 0)
    f = Counter()
    cost = 0
    while todo:
        v = todo.popleft()
        u = edges[v]
        flow = 1 + f[v]
        cost += sqrt_interval(flow)[1]
        f[u] += flow
        incoming[u] -= 1
        if incoming[u] == 0 and u != (0, 0):
            todo.append(u)
    need(f[0, 0] == n * n - 1, "cycle")
    return cost / (n * n * log_interval(n)[0])


def unique(items):
    need(len(dict(items)) == len(items), "duplicate key")
    return dict(items)


def test(d):
    need(type(d) is dict, "object")
    if set(d) == {"grid"}:
        return plain(d["grid"])
    need(set(d) == {"diamond", "arrows"}, "fields")
    return bound(d["diamond"], d["arrows"])


def main():
    if len(sys.argv) != 2:
        raise SystemExit("usage: python check.py design.json")
    try:
        b = test(json.loads(Path(sys.argv[1]).read_text(), object_pairs_hook=unique))
    except (ValueError, TypeError, OSError) as exc:
        print("INVALID", exc)
        return 2
    print(
        "upper bound rounded up",
        (10**12 * b.numerator + b.denominator - 1) // b.denominator,
        "/ 10^12",
    )
    if b < Q(63, 100):
        print("STRICT DESIGN")
        return 0
    print("TARGET NOT CERTIFIED")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
