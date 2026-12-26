"""Build a mixed template by pruning unchanged blocks from an 8 by 8 template."""

from model import changed, arrows
import json
from pathlib import Path


def example():
    small = [(0, 1), (1, 0), (0, 3), (3, 0), (1, 3), (3, 1)]
    extra = [(8, 8, 4, 4)]
    for i, j in small:
        a, b = (2, 2) if i + j == 1 else (2, 6) if j == 3 else (6, 2)
        extra.append((4 * i + 2 - a, 4 * j + 2 - b, a, b))
    out = []
    for e in changed():
        x, y, a, b = e
        u, v = min(x, a) // 2, min(y, b) // 2
        if (u, v) in small or min(u, v) >= 2:
            continue
        out.append(e)
    return out + extra


if __name__ == "__main__":
    obj = dict(diamond=8, arrows=example())
    Path("example.json").write_text(json.dumps(obj) + "\n")
    print("units", len(arrows(3)), "after compression", len(obj["arrows"]))
