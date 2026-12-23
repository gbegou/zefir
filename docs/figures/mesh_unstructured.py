"""
Course figures: unstructured, hybrid and Cartesian meshes.

Lengths are in centimetres on the slide, y down.
"""

import numpy as np
from matplotlib.patches import Circle, Rectangle
from matplotlib.path import Path
from matplotlib.tri import Triangulation

from zefir.mesh import (
    cartesian_mesh, circumcircle, geometric, naca_symmetric, resample, triangle_mesh,
)
from zefir.plotting import BLUE, canvas_cm

COURSE = "cfd"
STYLE = dict(font_size=9)


def airfoil(leading_edge, chord, n=121):
    return naca_symmetric(n) * chord + np.array(leading_edge)


def draw_cells(ax, cells, lw):
    for x, y, s in cells:
        ax.add_patch(Rectangle((x, y), s, s, fill=False, ec="k", lw=lw))


# ---------------------------------------------------------------------------
# Triangles
# ---------------------------------------------------------------------------
def triangles():
    """Triangles around an airfoil."""
    width, height = 4.67, 4.42
    body = airfoil((0.2 * width, 0.5 * height), 0.6 * width)
    fig, ax = canvas_cm(width, height)
    ax.triplot(triangle_mesh(body, (0, width, 0, height), 0.05, 0.35, 0.6), c="k", lw=0.3)
    ax.fill(*body.T, fc="w", ec="k", lw=0.5)
    return fig


def delaunay(satisfied):
    """The two triangulations of four points, and one circumscribed circle."""
    width, height = (4.45, 4.52) if satisfied else (4.81, 4.49)
    centre = np.array([width, height]) / 2
    a, b, c, d = points = np.array([[-1.45, 0.55], [-0.75, -1.35], [0.7, -0.75], [1.2, 1.5]])
    if satisfied:
        o, radius = circumcircle(a, c, d)
        if np.linalg.norm(o - b) <= radius:
            o, radius = circumcircle(a, b, c)
        diagonal = [0, 2]
    else:
        o, radius = circumcircle(a, b, d)
        diagonal = [1, 3]
    scale = min(min(width, height) / 4.5, (min(width, height) / 2 - 0.15) / radius)
    points = (points - o) * scale + centre
    fig, ax = canvas_cm(width, height)
    ax.add_patch(Circle(centre, radius * scale, fill=False, ec="k", lw=0.9))
    ax.plot(*np.r_[points, points[:1]].T, c="k", lw=0.9)
    ax.plot(*points[diagonal].T, c="k", lw=0.9)
    ax.plot(*points.T, "o", c="k", ms=5)
    return fig


def polyhedra(step):
    """From triangles (0) to polygons (2), through the medians (1)."""
    size = [(6.03, 6.41), (5.95, 6.41), (5.52, 6.26)][step]
    m = 0.02
    # The arrow of the slide points at the centre of the last triangle but three
    tip = np.array([0.70869, 0.09541])
    low, corner = np.array([0.40, m]), np.array([1 - m, m])
    nodes = np.array([
        [m, m], corner, [1 - m, 1 - m], [m, 1 - m], low, [m, 0.38], [1 - m, 0.53],
        3 * tip - low - corner, [0.42, 0.36], [0.55, 0.70], [0.27, 0.62]])
    triangles = Triangulation(*nodes.T).triangles
    nodes = nodes * size
    fig, ax = canvas_cm(*size)
    ax.triplot(*nodes.T, triangles, c="k", lw=0.5 if step < 2 else 0.35)
    ax.plot(*nodes.T, "o", c="k", ms=2.5)
    if step == 0:
        return fig
    centres = nodes[triangles].mean(1)
    count = {}
    for triangle, centre in zip(triangles, centres):
        for i, j in ((0, 1), (1, 2), (2, 0)):
            edge = tuple(sorted((triangle[i], triangle[j])))
            count[edge] = count.get(edge, 0) + 1
            # Cells around nodes 8 and 9 are highlighted in the second image
            bold = step == 2 or 8 in edge or 9 in edge
            ax.plot(*np.array([centre, nodes[list(edge)].mean(0)]).T, c="r",
                    lw=1.4 if bold else 0.4)
    ax.plot(*centres.T, "o", c="r", ms=2.5)
    if step == 2:
        ax.plot(*np.r_[nodes[:4], nodes[:1]].T, c="r", lw=1.6)
        middles = np.array([nodes[list(edge)].mean(0) for edge, n in count.items() if n == 1])
        ax.plot(*middles.T, "o", c="r", ms=3)
    return fig


def tetrahedra_near_wall():
    """Flat triangles near a wall."""
    width, height = 5.59, 5.11
    fig, ax = canvas_cm(width, height)
    x0, x1, wall, n = 0.25, width - 0.25, height - 0.45, 7
    ax.add_patch(Rectangle((x0, wall), x1 - x0, 0.25, fc="0.75", ec="none"))
    x = np.linspace(x0, x1, n)
    levels = wall - np.r_[0, np.cumsum(0.07 * 1.45 ** np.arange(7))]
    for k, (low, high) in enumerate(zip(levels[:-1], levels[1:])):
        for y in (low, high):
            ax.plot([x0, x1], [y, y], c=BLUE, lw=0.5)
        for i in range(n):
            ax.plot([x[i], x[i]], [low, high], c=BLUE, lw=0.5)
        for i in range(n - 1):
            ends = [low, high] if (i + k) % 2 else [high, low]
            ax.plot([x[i], x[i + 1]], ends, c=BLUE, lw=0.5)
    top = levels[-1]
    nodes = [[a, top] for a in x] + [[a, 0.2] for a in x]
    for y in np.linspace(0.2, top, 5)[1:-1]:
        nodes += [[x0, y], [x1, y]]
    nodes = np.array(nodes)
    for candidate in np.random.default_rng(5).uniform([x0, 0.2], [x1, top], (3000, 2)):
        if np.min(np.hypot(*(nodes - candidate).T)) > 0.62:
            nodes = np.vstack([nodes, candidate])
    ax.triplot(*nodes.T, c=BLUE, lw=0.5)
    return fig


def hybrid():
    """Quadrilaterals near the airfoil, triangles elsewhere, and a close-up."""
    fig, ax = canvas_cm(17.2, 9.76)
    box = (5.98, 16.59, 1.63, 9.59)
    inset = (0.46, 5.81, 0.39, 5.28)
    edge, chord = np.array([9.34, 6.21]), 5.35
    body = airfoil(edge, chord, 161)
    normal = np.c_[-np.gradient(body[:, 1]), np.gradient(body[:, 0])]
    normal /= np.linalg.norm(normal, axis=1)[:, None]
    layers = body[None] + 0.055 * chord * geometric(7, 1.3)[:, None, None] * normal[None]
    outside = layers[-1]
    perimeter = np.hypot(*np.diff(outside, axis=0).T).sum()
    mesh = triangle_mesh(outside, box, perimeter / 70, 0.3, 0.22 * chord,
                         wall_nodes=resample(outside, 70)[:-1], seed=2)
    nodes = np.c_[mesh.x, mesh.y]

    def draw(place, frame, thin, z):
        """The whole mesh, through ``place``, cut at the frame."""
        x0, x1, y0, y1 = frame
        window = Rectangle((x0, y0), x1 - x0, y1 - y0, fc="cyan", ec="k", lw=0.6, zorder=z)
        ax.add_patch(window)
        drawn = ax.triplot(*place(nodes).T, mesh.get_masked_triangles(), c="k", lw=1.2 * thin,
                           zorder=z + 1)
        drawn += ax.fill(*place(outside).T, fc="magenta", ec="k", lw=1.3 * thin, zorder=z + 2)
        for layer in layers:
            drawn += ax.plot(*place(layer).T, c="k", lw=thin, zorder=z + 3)
        for i in range(0, len(body), 2):
            drawn += ax.plot(*place(layers[:, i]).T, c="k", lw=thin, zorder=z + 3)
        drawn += ax.fill(*place(body).T, fc="w", ec="k", lw=0.55, zorder=z + 4)
        for artist in drawn:
            artist.set_clip_path(window)

    draw(lambda p: p, box, 0.22, 0)

    # Close-up of the leading edge
    x0, x1, y0, y1 = inset
    size = 0.16 * chord * np.array([1, (y1 - y0) / (x1 - x0)])
    corner = edge - size * [0.25, 0.5]
    ax.add_patch(Rectangle(corner, *size, fill=False, ec="k", lw=0.5, zorder=5))
    ax.plot([x1, corner[0] + size[0]], [y0, corner[1]], c="k", lw=0.4, zorder=5)
    ax.plot([x0, corner[0]], [y1, corner[1] + size[1]], c="k", lw=0.4, zorder=5)
    draw(lambda p: (p - corner) * (x1 - x0) / size[0] + [x0, y0], inset, 0.3, 6)
    return fig


# ---------------------------------------------------------------------------
# Cartesian cells
# ---------------------------------------------------------------------------
def cartesian():
    """Cartesian mesh refined near an airfoil."""
    width, height = 7.44, 6.13
    body = airfoil((0.14 * width, 0.5 * height), 0.72 * width)
    size = width / 9
    rows = int(np.ceil(height / size))
    fig, ax = canvas_cm(width, height)
    draw_cells(ax, cartesian_mesh([body], (0, (height - rows * size) / 2), size, (9, rows), 4), 0.3)
    return fig


def refinement_levels():
    """One to four levels of refinement around an airfoil with a flap."""
    width, height = 8.8, 8.0
    fig, ax = canvas_cm(width, height)
    w, h = width / 2 - 0.25, height / 2 - 0.25
    a = np.radians(28)
    rotation = np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]])
    main = 0.62 * w * naca_symmetric(81)
    flap = 0.22 * w * naca_symmetric(61) @ rotation.T
    size, rows = w / 8, int(h / (w / 8))
    for k, name in enumerate(("a)", "b)", "c)", "d)")):
        origin = np.array([0.15 + (k % 2) * (w + 0.3), 0.15 + (k // 2) * (h + 0.3)])
        bodies = [main + origin + [0.1 * w, 0.47 * h], flap + origin + [0.735 * w, 0.50 * h]]
        draw_cells(ax, cartesian_mesh(bodies, origin, size, (8, rows), k + 1, 1.6, 300), 0.25)
        for body in bodies:
            ax.plot(*body.T, c="k", lw=0.5)
        ax.text(origin[0] - 0.02, origin[1] + rows * size + 0.18, name, fontsize=8, va="center")
    return fig


def immersed_boundary():
    """Solid replaced by whole cells: the wall becomes a staircase."""
    width, height = 7.3, 5.49
    fig, ax = canvas_cm(width, height)
    step = width / 16
    a = np.linspace(0, 2 * np.pi, 300)
    centre = np.array([0.52 * width, 0.55 * height])
    r = 1.55 * (1 + 0.22 * np.cos(2 * a + 0.6) + 0.12 * np.sin(3 * a))
    solid = centre + np.c_[1.35 * r * np.cos(a), 0.75 * r * np.sin(a)]
    nx, ny = int(np.ceil(width / step)), int(np.ceil(height / step))
    i, j = np.meshgrid(np.arange(nx), np.arange(ny), indexing="ij")
    centres = np.stack([(i + 0.5) * step, (j + 0.5) * step], -1)
    inside = Path(solid).contains_points(centres.reshape(-1, 2)).reshape(nx, ny)
    padded = np.pad(inside, 1)
    touching = ~inside & (padded[2:, 1:-1] | padded[:-2, 1:-1]
                          | padded[1:-1, 2:] | padded[1:-1, :-2])

    ax.add_patch(Rectangle((0, 0), width, height, fc="#A8F0A8", ec="none"))
    for k in range(nx + 1):
        ax.plot([k * step, k * step], [0, height], c="#207020", lw=0.4)
    for k in range(ny + 1):
        ax.plot([0, width], [k * step, k * step], c="#207020", lw=0.4)
    ax.fill(*solid.T, fc="#9FA8FF", ec="#5560C0", lw=0.6, alpha=0.95)
    for a, b in np.argwhere(touching):
        x, y = a * step, b * step
        ax.add_patch(Rectangle((x, y), step, step, fc="w", ec="none", zorder=3))
        ax.plot(x + step / 2, y + step / 2, "o", c="k", ms=2.6, zorder=5)
        for da, db, side in ((1, 0, ((1, 1), (0, 1))), (-1, 0, ((0, 0), (0, 1))),
                             (0, 1, ((0, 1), (1, 1))), (0, -1, ((0, 1), (0, 0)))):
            c, d = a + da, b + db
            if not (0 <= c < nx and 0 <= d < ny and touching[c, d]):
                ax.plot([x + s * step for s in side[0]], [y + s * step for s in side[1]],
                        c="r", lw=1.3, zorder=4)
    ax.text(0.9, 0.55, "Fluide", fontsize=13, va="center")
    ax.text(centre[0], centre[1] + 0.1, "Solide", fontsize=13, ha="center", va="center", zorder=6)
    return fig


def cut_cells():
    """Cells cut by the wall."""
    width, height = 8.0, 4.19
    fig, ax = canvas_cm(width, height)
    step, floor = height / 7.5, height - 0.1
    x = np.linspace(0.45 * width, width, 200)
    wall = floor - 0.72 * height * ((x - x[0]) / (width - x[0])) ** 0.42
    for i in range(int(width / step) + 2):
        ax.plot([i * step, i * step], [0.05, floor], c="0.25", lw=0.4)
    for j in range(int(height / step) + 1):
        ax.plot([0, width], [floor - j * step] * 2, c="0.25", lw=0.4)
    ax.fill(np.r_[x, width], np.r_[wall, floor], fc="0.8", ec="k", lw=1.0, zorder=3)
    ax.text(0.86 * width, 0.8 * height, "Solide", fontsize=9, ha="center", zorder=4)
    return fig


FIGURES = {
    "non_structure": triangles,
    "delaunay_non": lambda: delaunay(False),
    "delaunay_oui": lambda: delaunay(True),
    "poly_1": lambda: polyhedra(0),
    "poly_2": lambda: polyhedra(1),
    "poly_3": lambda: polyhedra(2),
    "tetra_paroi": tetrahedra_near_wall,
    "hybride": hybrid,
    "cartesien": cartesian,
    "cartesien_raffinements": refinement_levels,
    "frontiere_immergee": immersed_boundary,
    "cut_cell": cut_cells,
}
