"""Limited neighborhood search; only fixed three-layer templates, not a lower bound."""

from itertools import product
from model import arrows, changed
from check import bound


def neighbors(edges):
    yield edges
    for i, (a, b, c, d) in enumerate(edges):
        for flip in (0, 1):
            e = edges[:]
            if flip:
                e[i] = (c, d, a, b)
            S = [j for j, v in enumerate(e) if v[:2] == (a, b)] or [None]
            T = [j for j, v in enumerate(e) if v[:2] == (c, d)] or [None]
            for x, y in product(S, T):
                yield [e[j] for j in (x, y) if j is not None] + [
                    v for j, v in enumerate(e) if j not in (x, y)
                ]


for edges in [arrows(3), changed()]:
    best = 1
    n = 0
    for e in neighbors(edges):
        try:
            r = bound(8, [list(z) for z in e], 10)
        except ValueError:
            continue
        n += 1
        best = min(best, r)
    print(
        "trials passing topology",
        n,
        "best certified upper (rounded display)",
        float(best),
    )
