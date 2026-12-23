"""
Course figures: structured meshes (H, C and O grids, blocks, interfaces).

Lengths are in centimetres on the slide, y down. The outlines drawn by hand on
the slides are in data/mesh_outlines.json.
"""

import json
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.path import Path as Polygon

from zefir.mesh import (
    arc_fraction, between, crossing, geometric, naca_symmetric, resample, sample, transfinite,
    two_sided,
)
from zefir.plotting import BLUE, GREEN, canvas_cm, draw_mesh

COURSE = "cfd"
STYLE = dict(font_size=9)
TEAL, DARK = "#2E9E8F", "0.35"


def outlines(name):
    data = json.loads((Path(__file__).parent / "data" / "mesh_outlines.json").read_text())
    return {key: np.array(points) for key, points in data[name].items()}


def airfoil(leading_edge, chord, n):
    return naca_symmetric(n) * chord + np.array(leading_edge)


def solid(ax, curve, color="w", lw=0.6, **kwargs):
    ax.fill(curve[:, 0], curve[:, 1], fc=color, ec="k", lw=lw, zorder=3, **kwargs)


def segment(a, b, distribution):
    a, b = np.asarray(a, float), np.asarray(b, float)
    return a + (b - a) * np.asarray(distribution)[:, None]


def ground(ax, x0, x1, y, n):
    """Hatched wall under the line."""
    ax.plot([x0, x1], [y, y], c="k", lw=1.0)
    for x in np.linspace(x0, x1, n):
        ax.plot([x, x - 0.12], [y, y + 0.14], c="k", lw=0.4)


# ---------------------------------------------------------------------------
# One block
# ---------------------------------------------------------------------------
def h_grid():
    """H grid, indices i and j."""
    size = np.array([7.8, 3.95])
    scale = size / [7.52, 4.25]
    curves = {k: v * scale for k, v in outlines("grid_H").items()}
    # Lines that cut the curves at the inlet, in the middle and at the outlet
    cuts = [np.array(c) * scale for c in (
        ((0.089, 1.598), (0.089, 3.274)),
        ((3.143, 0.874), (2.726, 3.6)),
        ((7.413, 0.297), (6.508, 1.947)))]

    def nodes(curve):
        a, b, c = (crossing(curve, *cut) for cut in cuts)
        return np.r_[sample(curve, np.linspace(a, b, 9)), sample(curve, np.linspace(b, c, 17))[1:]]

    bottom, middle, top = (nodes(curves[k]) for k in ("bottom", "camber", "top"))
    t = np.linspace(0, 1, 5)[:, None, None]
    mesh = np.concatenate([bottom + (middle - bottom) * t, (middle + (top - middle) * t)[1:]])

    fig, ax = canvas_cm(*size)
    draw_mesh(ax, mesh, lw=0.5)

    def axis(start, direction, name, offset):
        end = start + direction
        ax.annotate("", xy=end, xytext=start, arrowprops=dict(
            arrowstyle="->", lw=1.0, color="k", shrinkA=0, shrinkB=0, mutation_scale=9))
        ax.text(*(end + offset), name, fontsize=10, fontweight="bold", ha="center", va="center")

    corner = mesh[0, -1]
    along_i, along_j = corner - mesh[0, -2], mesh[1, -1] - corner
    start = corner + [0.25, 0.35]
    axis(start, 0.75 * along_j / np.linalg.norm(along_j), "i", [0.22, 0.0])
    axis(start, -0.95 * along_i / np.linalg.norm(along_i), "j", [-0.1, 0.28])
    origin = size * [0.56, 0.93]
    axis(origin, np.array([0.8, 0]), "x", [0.2, 0])
    axis(origin, np.array([0, -0.8]), "y", [0.2, 0.05])
    return fig


def c_mesh():
    """C grid and the airfoil it surrounds."""
    curves = outlines("grid_C")
    inner, outer = curves["inner"], curves["outer"]
    # Trailing edge at x = 9.2 cm, then a straight wake down to the outlet
    wake_end = (np.array([9.933, 3.829]) + [9.969, 3.791]) / 2
    front = inner[inner[:, 0] < 9.0]
    edge = np.array([9.2, (front[0, 1] + front[-1, 1]) / 2])
    profile = resample(np.r_[[edge], front, [edge]], 300)
    wake = segment(wake_end, edge, np.linspace(0, 1, 30))
    inner = np.r_[wake[:-1], profile, wake[::-1][1:]]
    if (outer[0, 1] < outer[-1, 1]) != (front[len(front) // 4, 1] < front[-len(front) // 4, 1]):
        outer = outer[::-1]
    outer = resample(outer, 600)
    s_in, s_out, half = arc_fraction(inner), arc_fraction(outer), len(outer) // 2
    above = np.argmin(np.abs(outer[:half, 0] - edge[0]))
    below = half + np.argmin(np.abs(outer[half:, 0] - edge[0]))
    mesh = between(
        inner, outer,
        [0, s_in[29], s_in[np.argmin(inner[:, 0])], s_in[29 + len(profile) - 1], 1],
        [0, s_out[above], s_out[np.argmin(outer[:, 0])], s_out[below], 1],
        [6, 31, 31, 6], [None, two_sided(31, 1.4), two_sided(31, 1.4), None], nj=16)
    return mesh, profile, edge


def c_grid():
    mesh, profile, _ = c_mesh()
    fig, ax = canvas_cm(10.8, 7.28)
    draw_mesh(ax, mesh, lw=0.4)
    solid(ax, profile)
    return fig


def c_grid_red():
    """Part of the C grid, in red."""
    mesh, profile, edge = c_mesh()
    width, height = 6.72, 1.6
    scale = width / 8.6
    corner = np.array([2.2, edge[1] - height / scale / 2])
    fig, ax = canvas_cm(width, height)
    draw_mesh(ax, (mesh - corner) * scale, color="r", lw=0.3)
    profile = (profile - corner) * scale
    ax.fill(profile[:, 0], profile[:, 1], fc="w", ec="r", lw=0.5, zorder=3)
    return fig


def o_mesh():
    curves = {k: resample(v, 400) for k, v in outlines("grid_O").items()}
    inner, outer = curves["inner"], curves["outer"]

    def start_at(curve, point):
        curve = curve[:-1]
        k = np.argmin(np.hypot(*(curve - point).T))
        curve = np.roll(curve, -k, axis=0)
        return np.r_[curve, curve[:1]]

    def turns(curve):
        return np.sign(np.sum(curve[:-1, 0] * curve[1:, 1] - curve[1:, 0] * curve[:-1, 1]))

    inner = start_at(inner, inner[np.argmax(inner[:, 0])])
    outer = start_at(outer, [8.784, 3.15])
    if turns(inner) != turns(outer):
        outer = outer[::-1]
    front = [arc_fraction(c)[np.argmin(c[:, 0])] for c in (inner, outer)]
    mesh = between(inner, outer, [0, front[0], 1], [0, front[1], 1], [41, 41],
                   [two_sided(41, 1.6)] * 2, nj=22, periodic=True)
    return mesh, inner


def o_grid():
    mesh, inner = o_mesh()
    fig, ax = canvas_cm(9.32, 6.03)
    draw_mesh(ax, mesh, lw=0.4)
    solid(ax, inner)
    return fig


def o_grid_zoom():
    """Leading edge of the O grid."""
    mesh, inner = o_mesh()
    width, height = 3.65, 2.62
    corner, scale = np.array([2.05, 2.37]), np.array([width / 1.44, height / 1.30])
    fig, ax = canvas_cm(width, height)
    draw_mesh(ax, (mesh - corner) * scale, lw=0.5)
    solid(ax, (inner - corner) * scale, lw=1.2)
    return fig


# ---------------------------------------------------------------------------
# Several blocks
# ---------------------------------------------------------------------------
def multiblock_h():
    """Six H blocks around an airfoil."""
    curves = outlines("multiblock_H")
    top, bottom, upper, lower = (curves[k] for k in ("top", "bottom", "upper", "lower"))
    front, back = (upper[0] + lower[0]) / 2, (upper[-1] + lower[-1]) / 2
    upper[0] = lower[0] = front
    upper[-1] = lower[-1] = back
    rows = [
        ((0.248, 0.416), top, (13.973, 0.341)),
        ((0.248, 2.782), upper, (13.973, 2.724)),
        ((0.248, 2.782), lower, (13.973, 2.724)),
        ((0.248, 5.653), bottom, (13.973, 5.598)),
    ]
    lines = [(segment(left, curve[0], geometric(14, 1 / 1.12)),
              sample(curve, two_sided(34, 1.5)),
              segment(curve[-1], right, geometric(14, 1.12))) for left, curve, right in rows]
    fig, ax = canvas_cm(14.23, 5.94)
    for block in range(3):
        for a, b, ratio in ((0, 1, 1 / 1.15), (2, 3, 1.15)):  # refined near the airfoil
            first, last = lines[a][block], lines[b][block]
            d = geometric(13, ratio)
            draw_mesh(ax, transfinite(first, last, segment(first[0], last[0], d),
                                      segment(first[-1], last[-1], d)), lw=0.3)
    solid(ax, np.r_[upper, lower[::-1]])
    return fig


def ch_topology():
    """C-H grid: vertical lines in the wake."""
    width, height = 12.49, 9.86
    chord, edge = 2.7, np.array([8.24, 4.65])
    profile = airfoil(edge - [chord, 0], chord, 151)
    wake = segment([width, edge[1]], edge, np.linspace(0, 1, 40))
    inner = np.r_[wake[:-1], profile[::-1], wake[::-1][1:]]
    outer = resample([[width, height], [0, height], [0, 0], [width, 0]], 800)
    s_in, s_out = arc_fraction(inner), arc_fraction(outer)

    def nearest(point):
        return s_out[np.argmin(np.hypot(*(outer - point).T))]

    mesh = between(
        inner, outer,
        [0, s_in[39], s_in[np.argmin(inner[:, 0])], s_in[39 + len(profile) - 1], 1],
        [0, nearest([edge[0], height]), nearest([0, edge[1]]), nearest([edge[0], 0]), 1],
        [26, 36, 36, 26],
        [geometric(26, 1 / 1.1), two_sided(36, 1.5), two_sided(36, 1.5), geometric(26, 1.1)],
        nj=34, wall_ratio=1.13, iterations=250, straight_ends=True)
    fig, ax = canvas_cm(width, height)
    draw_mesh(ax, mesh, lw=0.3)
    solid(ax, profile)
    return fig


def disc(width, height):
    fig, ax = canvas_cm(width, height)
    radius, centre = min(width, height) / 2 - 0.3, np.array([width / 2, height / 2])
    a = np.linspace(0, 2 * np.pi, 200)
    ax.plot(centre[0] + radius * np.cos(a), centre[1] + radius * np.sin(a), c=TEAL, lw=0.9)
    return fig, ax, radius, centre


def pipe_one_block():
    """Section of a pipe, one block: flat cells at four points of the wall."""
    fig, ax, radius, centre = disc(6.84, 6.74)
    u, v = np.meshgrid(*[np.linspace(-1, 1, 17)] * 2)
    nodes = np.stack([u * np.sqrt(1 - v**2 / 2), v * np.sqrt(1 - u**2 / 2)], -1)
    draw_mesh(ax, nodes * radius + centre, color=DARK, lw=0.4)
    return fig


def pipe_butterfly():
    """Section of a pipe, O-H ("butterfly") topology."""
    fig, ax, radius, centre = disc(7.22, 6.95)
    n = 9
    u, v = np.meshgrid(*[np.linspace(-1, 1, n)] * 2)
    core = 0.42 * np.stack([u * (1 + 0.12 * (1 - v**2)), v * (1 + 0.12 * (1 - u**2))], -1)
    draw_mesh(ax, core * radius + centre, color=DARK, lw=0.4)
    sides = [core[0, :], core[:, -1], core[-1, ::-1], core[::-1, 0]]
    for k, side in enumerate(sides):
        a = -3 * np.pi / 4 + k * np.pi / 2 + np.linspace(0, np.pi / 2, n)
        arc = np.c_[np.cos(a), np.sin(a)]
        t = np.linspace(0, 1, 7)[:, None, None]
        draw_mesh(ax, (side[None] * (1 - t) + arc[None] * t) * radius + centre, color=DARK, lw=0.4)
        for line in (np.array([side[0], arc[0]]), side):
            ax.plot(*(line * radius + centre).T, c=TEAL, lw=0.9)
    return fig


def interface(right_cells):
    """Two blocks side by side; the interface matches if both have 9 nodes."""
    width, height = 7.46, 5.37
    middle, half = width / 2, (height - 2.2) / 2

    def block(x0, x1, nj):
        s, t = np.meshgrid(np.linspace(0, 1, 10), two_sided(nj, 1.1))
        x = x0 + (x1 - x0) * s
        opening = 1 + 0.35 * ((x - middle) / middle) ** 2
        return np.stack([x, height / 2 + (t - 0.5) * 2 * half * opening], -1)

    fig, ax = canvas_cm(width, height)
    draw_mesh(ax, block(0.3, middle, 9), lw=0.4)
    draw_mesh(ax, block(middle, width - 0.3, right_cells), lw=0.4)
    ax.plot([middle, middle], [height / 2 - half, height / 2 + half], c=BLUE, lw=1.6)
    return fig


def overset():
    """Overset (chimera) grids: a body grid over a Cartesian background."""
    width, height = 8.36, 6.43
    fig, ax = canvas_cm(width, height)
    a = np.linspace(0, 2 * np.pi, 161)
    centre = np.array([0.5 * width, 0.52 * height])
    body = centre + np.c_[2.3 * np.cos(a) * (1 - 0.12 * np.cos(a)),
                          0.55 * np.sin(a) * (1 + 0.25 * np.cos(a))]
    normal = np.c_[np.gradient(body[:, 1]), -np.gradient(body[:, 0])]
    normal /= np.linalg.norm(normal, axis=1)[:, None]
    layers = body[None] + 1.05 * geometric(9, 1.25)[:, None, None] * normal[None]
    hole, step = Polygon(layers[5]), 0.42
    for x in np.arange(0, width, step) - 0.1:
        for y in np.arange(0, height, step) - 0.1:
            if not hole.contains_point((x + step / 2, y + step / 2)):
                ax.add_patch(plt.Rectangle((x, y), step, step, fill=False, ec=BLUE, lw=0.35))
    ax.fill(*layers[-1].T, fc=GREEN, alpha=0.12, ec="none")
    for layer in layers:
        ax.plot(*layer.T, c=GREEN, lw=0.5)
    for i in range(0, 160, 4):
        ax.plot(*layers[:, i].T, c=GREEN, lw=0.5)
    solid(ax, body, color="0.85", lw=0.8)
    ax.annotate("Interpolation dans la zone de recouvrement", xy=layers[7][44],
                xytext=(width / 2, height - 0.45), ha="center", va="center", fontsize=8.5,
                bbox=dict(fc="w", ec="k", lw=0.5), zorder=5,
                arrowprops=dict(arrowstyle="-|>", lw=0.8, color="k"))
    return fig


# ---------------------------------------------------------------------------
# Near the wall
# ---------------------------------------------------------------------------
def boundary_layer_refinement():
    """Refinement in a boundary layer, with the velocity profile."""
    fig, ax = canvas_cm(13.4, 5.35)
    x0, x1, wall = 1.5, 11.3, 4.35
    y = wall - np.cumsum(0.13 * 1.32 ** np.arange(12))
    y = np.r_[wall, y[y > 0.35]]
    ax.add_patch(plt.Rectangle((x0, wall), x1 - x0, 0.22, fc="0.75", ec="none"))
    for level in y:
        ax.plot([x0, x1], [level, level], c="k", lw=0.6)
    x = np.linspace(x0, x1, 8)[1:-1]
    for station in x:
        ax.plot([station, station], [0.25, wall], c="k", lw=0.6)
    ax.plot([x[3], x[3]], [0.05, wall], c="k", lw=1.4)
    delta = wall - 0.45

    def velocity(d):
        return (x1 - 0.15 - x[3]) * (1 - (1 - d / delta) ** 4.5)

    d = np.linspace(0, delta, 200)
    ax.plot(x[3] + velocity(d), wall - d, c="k", lw=1.6)
    for centre in ((y[:-1] + y[1:]) / 2)[4:9]:
        ax.annotate("", xy=(x[3] + velocity(wall - centre), centre), xytext=(x[3], centre),
                    arrowprops=dict(arrowstyle="-|>", lw=1.0, color="k", shrinkA=0, shrinkB=0,
                                    mutation_scale=8))
    for k, name in ((7, "$j-1$"), (8, "$j$"), (9, "$j+1$")):
        if k < len(y):
            ax.text(x0 - 0.15, y[k], name, ha="right", va="center", fontsize=10)
    for station, name in ((x[3], "$x_i$"), (x[4], "$x_{i+1}$")):
        ax.text(station, wall + 0.55, name, ha="center", va="center", fontsize=10)
    for position, a, b, name in ((x1 + 0.25, y[7], y[8], r"$\Delta y_j$"),
                                 (x1 + 1.55, wall - delta, wall, r"$\delta$")):
        ax.annotate("", xy=(position, a), xytext=(position, b), arrowprops=dict(
            arrowstyle="<|-|>", lw=0.8, color="k", shrinkA=0, shrinkB=0, mutation_scale=7))
        ax.text(position + 0.15, (a + b) / 2, name, va="center", fontsize=10)
    for level in (y[1], wall):
        ax.plot([x1 + 0.05, 11.94], [level, level], c="k", lw=0.4)
    return fig


def low_reynolds_wall():
    """Mesh down to the wall, first cell at y+ = 1."""
    fig, ax = canvas_cm(5.4, 4.8)
    x0, x1, wall = 0.95, 5.15, 4.36
    for y in wall - (wall - 0.25) * geometric(22, 1.17):
        ax.plot([x0, x1], [y, y], c="k", lw=0.45)
    for x in np.linspace(x0, x1, 6):
        ax.plot([x, x], [0.1, wall], c="k", lw=0.45)
    ground(ax, x0 - 0.1, x1 + 0.1, wall, 34)
    return fig


def wall_functions():
    """First cell in the log layer, with a wall function."""
    fig, ax = canvas_cm(3.33, 3.31)
    x0, x1, wall, first = 0.08, 3.21, 2.78, 1.96
    for y in (1.96, 1.14, 0.32):
        ax.plot([x0, x1], [y, y], c="k", lw=0.5)
    for x in np.linspace(x0, x1, 5):
        ax.plot([x, x], [0.05, first], c="k", lw=0.5)
    ax.add_patch(plt.Rectangle((x0, first), x1 - x0, wall - first, fc="w", ec="k", lw=0.9))
    ax.add_patch(plt.Rectangle((x0 + 0.07, first + 0.07), x1 - x0 - 0.14, wall - first - 0.14,
                               fc="w", ec="k", lw=0.5))
    ax.text(x1 - 0.12, (first + wall) / 2, "Lois de paroi", ha="right", va="center", fontsize=7.5)
    ground(ax, x0 - 0.05, x1 + 0.05, wall, 24)
    return fig


FIGURES = {
    "grille_H": h_grid,
    "grille_C": c_grid,
    "maillage_rouge": c_grid_red,
    "grille_O": o_grid,
    "grille_O_zoom": o_grid_zoom,
    "multibloc_H": multiblock_h,
    "topologie_CH": ch_topology,
    "conduite_H": pipe_one_block,
    "conduite_OH": pipe_butterfly,
    "raccord_coincident": lambda: interface(9),
    "raccord_non_coincident": lambda: interface(14),
    "chimere": overset,
    "raffinement_cl": boundary_layer_refinement,
    "paroi_bas_re": low_reynolds_wall,
    "paroi_lois": wall_functions,
}
