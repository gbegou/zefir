"""
Course figures: quality of the cells.

Lengths are in centimetres on the slide, y down.
"""

import numpy as np
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import Arc, Circle, Polygon
from matplotlib.path import Path
from matplotlib.tri import Triangulation

from zefir.mesh import quad_skewness, triangle_skewness
from zefir.plotting import BLUE, canvas_cm

COURSE = "cfd"
STYLE = dict(font_size=9)
SKEWNESS_COLORS = LinearSegmentedColormap.from_list("skewness", ["#1010D0", "#7020D0", "#F020C0"])


def cell(ax, nodes, **kwargs):
    ax.add_patch(Polygon(nodes, closed=True, **{**dict(fc="none", ec="k", lw=0.9), **kwargs}))


def mark_angle(ax, nodes, i, radius, text, offset, fontsize=7):
    """Arc and label of the angle at node i."""
    corner = nodes[i]
    u, v = nodes[(i + 1) % len(nodes)] - corner, nodes[i - 1] - corner
    u, v = u / np.linalg.norm(u), v / np.linalg.norm(v)
    low, high = sorted(np.degrees(np.arctan2(d[1], d[0])) % 360 for d in (u, v))
    if high - low > 180:
        low, high = high, low + 360
    ax.add_patch(Arc(corner, 2 * radius, 2 * radius, theta1=low, theta2=high, lw=0.6))
    place = corner + (u + v) / np.linalg.norm(u + v) * offset * radius
    ax.text(*place, text, ha="center", va="center", fontsize=fontsize)


def rectangle():
    width, height = 2.6, 2.1
    fig, ax = canvas_cm(width, height)
    nodes = np.array([[0.3, height - 0.25], [width - 0.3, height - 0.25],
                      [width - 0.3, 0.25], [0.3, 0.25]])
    cell(ax, nodes)
    for i in (0, 2):
        mark_angle(ax, nodes, i, 0.3, "90°", 1.8)
    return fig


def parallelogram():
    width, height = 3.3, 1.9
    fig, ax = canvas_cm(width, height)
    nodes = np.array([[0.15, height - 0.2], [2.1, height - 0.2], [width - 0.15, 0.2], [1.2, 0.2]])
    cell(ax, nodes)
    mark_angle(ax, nodes, 0, 0.35, r"$\alpha_{min}$", 1.9)
    mark_angle(ax, nodes, 1, 0.3, r"$\alpha_{max}$", 2.0)
    return fig


def quadrilateral():
    """Quadrilateral with angles of 65, 100, 45 and 150 degrees."""
    width, height = 4.3, 2.3

    def direction(degrees):
        return np.array([np.cos(np.radians(degrees)), np.sin(np.radians(degrees))])

    a, b, d = np.zeros(2), np.array([3.6, 0.0]), 2.3 * direction(65)
    length = np.linalg.solve(np.c_[direction(80), -direction(35)], d - b)[0]
    nodes = np.array([a, b, b + length * direction(80), d]) * [1, -1]
    nodes -= nodes.min(0)
    scale = min((width - 0.5) / nodes[:, 0].max(), (height - 0.3) / nodes[:, 1].max())
    nodes = nodes * scale + [0.3, 0.15]
    fig, ax = canvas_cm(width, height)
    cell(ax, nodes)
    for i, (text, radius, offset) in enumerate((("65°", 0.3, 2.0), ("100°", 0.25, 2.0),
                                                ("45°", 0.5, 1.6), ("150°", 0.2, 2.2))):
        mark_angle(ax, nodes, i, radius, text, offset, 6.5)
    return fig


def triangle():
    """A cell and the optimal cell in the same circumscribed circle."""
    fig, ax = canvas_cm(5.6, 4.4)
    centre, radius = np.array([2.9, 2.35]), 1.85

    def on_circle(*degrees):
        a = np.radians(degrees)
        return centre + radius * np.c_[np.cos(a), -np.sin(a)]

    ax.add_patch(Circle(centre, radius, fill=False, ec="k", lw=0.6, ls=(0, (3, 2))))
    cell(ax, on_circle(90, 210, 330), fc="#5BA3E0", lw=0.7)
    cell(ax, on_circle(215, 325, 280), fc="#F5B06A", lw=0.7)
    ax.text(centre[0], centre[1] - 0.1, "maille\noptimale", ha="center", va="center", fontsize=7)
    ax.text(centre[0], centre[1] + 1.42, "maille réelle", ha="center", va="center", fontsize=6.5)
    ax.annotate("cercle circonscrit", xy=on_circle(140)[0], xytext=(0.05, 0.3), fontsize=7,
                va="center", arrowprops=dict(arrowstyle="-", lw=0.5))
    return fig


# Right-angled domain meshed with triangles, then with quadrilaterals
DOMAIN = np.array([[0.15, 0.15], [0.15, 5.35], [5.35, 5.35]])


def triangle_quality():
    """Skewness of a triangle mesh."""
    n, sides = 9, []
    for k in range(3):
        a, b = DOMAIN[k], DOMAIN[(k + 1) % 3]
        sides.append(a + (b - a) * np.arange(n + 1)[:, None] / n)
    nodes = np.unique(np.round(np.concatenate(sides), 6), axis=0)
    inside = Path(np.r_[DOMAIN, DOMAIN[:1]])
    candidates = np.random.default_rng(4).uniform(DOMAIN.min(0), DOMAIN.max(0), (4000, 2))
    for candidate in candidates[inside.contains_points(candidates, radius=-0.25)]:
        if np.min(np.hypot(*(nodes - candidate).T)) > 0.5:
            nodes = np.vstack([nodes, candidate])
    triangles = Triangulation(*nodes.T).triangles
    triangles = triangles[inside.contains_points(nodes[triangles].mean(1))]
    skewness = np.array([triangle_skewness(nodes[t]) for t in triangles])
    real = skewness < 0.98  # flat triangles on the sides of the domain
    fig, ax = canvas_cm(5.7, 5.6)
    ax.tripcolor(*nodes.T, triangles[real], facecolors=skewness[real], cmap=SKEWNESS_COLORS,
                 vmin=0, vmax=0.6, edgecolors="k", linewidth=0.3)
    return fig


def quad_quality():
    """Skewness of a mesh of three blocks of quadrilaterals."""
    centre = DOMAIN.mean(0)
    middles = (DOMAIN + np.roll(DOMAIN, -1, axis=0)) / 2
    s, t = np.meshgrid(*[np.linspace(0, 1, 7)] * 2)
    s, t = s[..., None], t[..., None]
    fig, ax = canvas_cm(5.5, 5.5)
    for i in range(3):
        block = ((1 - s) * (1 - t) * DOMAIN[i] + s * (1 - t) * middles[i]
                 + s * t * centre + (1 - s) * t * middles[i - 1])
        for a in range(6):
            for b in range(6):
                nodes = block[[a, a, a + 1, a + 1], [b, b + 1, b + 1, b]]
                color = SKEWNESS_COLORS(min(quad_skewness(nodes) / 0.6, 1))
                cell(ax, nodes, fc=color, lw=0.3)
    return fig


def bad_cells():
    """Concave cell, and sudden change of size."""
    fig, ax = canvas_cm(11.8, 2.4)
    nodes = np.array([[0.6, 0.5], [4.0, 0.2], [2.6, 2.05], [1.45, 2.05], [1.85, 1.75]])
    for edge in ((0, 1), (1, 2), (2, 3), (3, 0), (0, 4), (4, 1), (4, 2), (4, 3)):
        ax.plot(*nodes[list(edge)].T, c=BLUE, lw=0.9)
    for x in (5.75, 6.1, 8.3, 10.0):
        ax.plot([x, x], [0.2, 1.75], c="k", lw=0.9)
    for y in (0.55, 1.0, 1.4):
        ax.plot([5.2, 10.2], [y, y], c="k", lw=0.9)
    return fig


FIGURES = {
    "skew_rectangle": rectangle,
    "skew_parallelogramme": parallelogram,
    "skew_quadrilatere": quadrilateral,
    "skew_triangle": triangle,
    "skew_maillage_tri": triangle_quality,
    "skew_maillage_quad": quad_quality,
    "recommandations": bad_cells,
}
