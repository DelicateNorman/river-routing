"""Dyadic templates in diagonal (u,v) coordinates. Each arrow crosses one cell."""

from collections import Counter, defaultdict, deque
from fractions import Fraction as Q
from math import isqrt
from functools import lru_cache


def need(p, msg):
    if not p:
        raise ValueError(msg)


def arrows(k):
    # Ordinary Peano subdivision of a diagonal, entering at the NE corner.
    def fill(x, y, a, b, h):
        if h == 0:
            yield (x, y, a, b)
            return
        i = (x + a) // 2
        j = (y + b) // 2
        for u, v in [(x, y), (x, b), (a, y)]:
            yield from fill(u, v, i, j, h - 1)
        yield from fill(i, j, a, b, h - 1)

    return list(fill(2**k, 2**k, 0, 0, k))


def changed():
    moves = [(2, 4, 1, 5), (4, 2, 5, 1)]
    edges = [
        (a, b, x, y) if (x, y, a, b) in moves else (x, y, a, b)
        for x, y, a, b in arrows(3)
    ]
    return sorted(edges, key=lambda e: e[2:] != (3, 3))


def loads(edges, external=0):
    """Total extra mass admitted at each tail. Unit stream from each cell at its head."""
    n = isqrt(len(edges))
    need(n >= 2 and n * n == len(edges) and n & (n - 1) == 0, "need a dyadic square")
    seen = set()
    outgoing = defaultdict(list)
    incoming = Counter()
    coords = set()
    for x, y, a, b in edges:
        need(all(type(v) is int and 0 <= v <= n for v in (x, y, a, b)), "coordinates")
        need(abs(x - a) == abs(y - b) == 1, "diagonal")
        tile = min(x, a), min(y, b)
        need(tile not in seen, "repeated tile")
        seen.add(tile)
        outgoing[x, y].append((a, b))
        incoming[a, b] += 1
        coords.update([(x, y), (a, b)])
    q = Counter({(n, n): external})
    todo = deque(p for p in coords if incoming[p] == 0)
    values = {}
    while todo:
        p = todo.popleft()
        heads = outgoing[p]
        need(bool(heads), "unexpected sink")
        for j, v in enumerate(heads):
            # First listed outgoing cell carries arriving water; others start empty.
            load = q[p] if j == 0 else 0
            values[p + v] = load
            q[v] += load + 1
            incoming[v] -= 1
            if incoming[v] == 0 and v != (0, 0):
                todo.append(v)
    need(
        len(values) == n * n and q[0, 0] == n * n + external and not outgoing[0, 0],
        "cycle or outlet",
    )
    return values


def sqrt_interval(x, bits=76):
    x = Q(x)
    d = 1 << bits
    n = isqrt(x.numerator * d * d // x.denominator)
    lo = Q(n, d)
    return lo, lo if lo * lo == x else Q(n + 1, d)


def log_interval(n):
    # n=2^h * b, 1<=b<2. 2 atanh((b-1)/(b+1)).
    def base(x):
        r = (x - 1) / (x + 1)
        s = 2 * sum(r ** (2 * j + 1) / (2 * j + 1) for j in range(32))
        return s, s + 2 * r**65 / (65 * (1 - r * r))

    h = n.bit_length() - 1
    return tuple(h * x + y for x, y in zip(base(Q(2)), base(Q(n, 1 << h))))


@lru_cache(None)
def G(q, depth=14):
    # Integrate sqrt(q+X), X with independent equiprobable base-four digits 0,3.
    # Each length-4^-depth cylinder has mass 2^-depth.
    a = [q]
    for _ in range(depth):
        a = [4 * j + d for j in a for d in (0, 3)]
    lo = hi = 0
    bits = 68
    for j in a:
        lo += isqrt(j << (2 * bits))
        hi += isqrt((j + 1) << (2 * bits)) + 1
    scale = 1 << (bits + 2 * depth)
    return Q(lo, scale), Q(hi, scale)
