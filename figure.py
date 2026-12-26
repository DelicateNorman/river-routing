"""Templates drawn in the physical horizontal / vertical frame."""

import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Circle
from model import arrows, changed, loads
from design import example
from check import template


def xy(a, b):
    return ((a + b) / 2, (a - b) / 2)


navy = "#142f50"
blue = "#275979"
rust = "#c45323"
teal = "#007462"
fig, axes = plt.subplots(1, 3, figsize=(13.5, 5.15))
paths = [arrows(3), changed(), example()]
labels = [
    "A    Standard refinement",
    "B    Redirect two tributaries",
    "C    Restart larger cells",
]
legends = ["64 unit diamonds", "64 unit diamonds", "24 small, 6 medium, 1 large"]
for j, (ax, es) in enumerate(zip(axes, paths)):
    ax.set_aspect("equal")
    ax.set(xlim=(-0.45, 8.3), ylim=(-4.3, 4.3))
    ax.axis("off")
    ax.set_title(labels[j], color=navy, weight="bold", fontsize=13, pad=10)
    ax.text(4, -4.5, legends[j], ha="center", va="top", color=blue, fontsize=11)
    if j == 2:
        template(8, [list(e) for e in es])
    for a, b, c, d in es:
        side = abs(a - c)
        shape = Polygon(
            [xy(a, b), xy(c, b), xy(c, d), xy(a, d)],
            facecolor={1: "#f7fafa", 2: "#d2efe8", 4: "#ade0d3"}[side],
            lw=0.8,
            edgecolor="#b7cad1",
            zorder=0,
        )
        ax.add_patch(shape)
    w = loads(paths[min(j, 1)])
    for a, b, c, d in es:
        p = xy(a, b)
        q = xy(c, d)
        f = w.get((a, b, c, d), 0)
        highlight = j > 0 and (a, b, c, d) in [
            (1, 5, 2, 4),
            (5, 1, 4, 2),
            (2, 4, 3, 3),
            (4, 2, 3, 3),
        ]
        color = rust if highlight else (teal if f > 0 else blue)
        width = 2.6 if highlight else (1.1 + 0.45 * f**0.5)
        ax.plot(
            *zip(p, q),
            color=color,
            lw=width,
            solid_capstyle="round",
            zorder=2 + highlight * 2,
        )
        ax.annotate(
            "",
            xy=tuple(0.32 * t + 0.68 * u for t, u in zip(p, q)),
            xytext=p,
            arrowprops=dict(
                arrowstyle="-|>",
                mutation_scale=10 if highlight else 8,
                lw=1,
                color=color,
                shrinkA=0,
                shrinkB=0,
            ),
            zorder=3 + highlight * 2,
        )
    ax.add_patch(Circle((0, 0), 0.14, color=navy, zorder=7))
    ax.text(-0.28, -1.26, "Outlet", ha="left", fontsize=9, color=navy)
fig.subplots_adjust(left=0.008, right=0.996, top=0.9, bottom=0.1, wspace=0.04)
fig.savefig("routing.png", dpi=175)
