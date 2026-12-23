"""Course figures: dynamics (forces on a volume of fluid, propeller)."""

import numpy as np
from matplotlib.patches import Ellipse

from zefir.plotting import BLUE, GREEN, GREY, RED, arrow, sketch, tr

COURSE = "dynamique"
STYLE = dict(font_size=12, savefig_dpi=200)


def forces():
    """Weight, pressure and viscous stress on a volume of fluid."""
    fig, ax = sketch(12, 7)
    t = np.linspace(0, 2 * np.pi, 400, endpoint=False)
    radius = 1.75 + 0.18 * np.cos(2 * t) + 0.12 * np.sin(3 * t)
    x, y = 5.2 + 1.3 * radius * np.cos(t), 3.6 + radius * np.sin(t)
    ax.fill(x, y, fc="#EAF1F8", ec=BLUE, lw=2)
    ax.text(4.5, 4.2, "$V$", color=BLUE, fontsize=16)
    ax.text(2.0, 1.7, r"$\partial V$", color=BLUE, fontsize=15)
    arrow(ax, (5.2, 3.6), (5.2, 2.4), "k", lw=2.4, ms=14)
    ax.plot(5.2, 3.6, "ko", ms=4)
    ax.text(5.4, 2.8, r"$\rho\,\vec{g}\,\mathrm{d}V$", fontsize=14)

    dx, dy = np.gradient(x), np.gradient(y)
    normal = np.array([dy, -dx]) / np.hypot(dx, dy)
    for i in range(75, 400, 36):  # pressure: always along the normal
        start = np.array([x[i], y[i]])
        arrow(ax, start + 0.75 * normal[:, i], start, RED, lw=1.5, ms=10)
    ax.text(1.0, 5.9, r"$-P\,\vec{n}\,\mathrm{d}S$", color=RED, fontsize=14)

    i = 35  # one surface element, with its normal and the viscous stress
    point = np.array([x[i], y[i]])
    ax.plot(x[i - 9:i + 10], y[i - 9:i + 10], color="k", lw=4, solid_capstyle="butt")
    ax.text(point[0] - 0.85, point[1] - 0.45, r"$\mathrm{d}S$", fontsize=13)
    arrow(ax, point, point + 1.5 * normal[:, i], "k", lw=1.8, ms=12)
    ax.text(*(point + 1.5 * normal[:, i] + [0.1, 0.05]), r"$\vec{n}$", fontsize=15)
    stress = np.array([1.9, -0.35])
    arrow(ax, point, point + stress, GREEN, lw=2, ms=12)
    ax.text(*(point + stress + [0.1, -0.12]),
            r"$\overline{\overline{\sigma_v}}\cdot\vec{n}\,\mathrm{d}S$", color=GREEN, fontsize=14)
    return fig


def propeller():
    """Stream tube through the disk, velocity and pressure along the axis."""
    fig, ax = sketch(16, 12)
    disk, axis = 7.0, 9.0
    x = np.linspace(2, 12, 400)
    # Velocity along the axis: v1, then (v1 + v2) / 2 on the disk, then v2
    v1, v2 = 1.0, 2.2
    v = (v1 + v2) / 2 + (v2 - v1) / 2 * np.tanh((x - disk) / 1.1)

    # Stream tube: v * section = constant
    radius = 1.75 * np.sqrt(v1 / v)
    ax.plot(x, axis + radius, color=BLUE, lw=2)
    ax.plot(x, axis - radius, color=BLUE, lw=2)
    ax.plot([1.4, 14], [axis, axis], "-.", color=GREY, lw=0.8)
    r = 1.75 * np.sqrt(2 * v1 / (v1 + v2))
    ax.add_patch(Ellipse((disk, axis + r / 2), 0.24, r, fc=GREY, ec="k", zorder=4))
    ax.add_patch(Ellipse((disk, axis - r / 2), 0.24, r, fc=GREY, ec="k", zorder=4))
    for y in np.linspace(-2.2, 2.2, 11):
        arrow(ax, (2, axis + y), (3, axis + y), GREEN, lw=1.3)
        if abs(y) > radius[-1]:
            arrow(ax, (12, axis + y), (13, axis + y), GREEN, lw=1.3)
        else:
            arrow(ax, (12, axis + y), (12 + v2, axis + y), RED, lw=1.3)
    arrow(ax, (disk, axis), (disk + 1.6, axis), "k", lw=1.8, ms=12)
    for px, py, text, color in (
            (2.5, axis + 2.45, r"$\vec{v}_1$", GREEN), (12.5, axis + 2.45, r"$\vec{v}_1$", GREEN),
            (14.6, axis - 0.1, r"$\vec{v}_2$", RED), (disk + 1.3, axis + 0.25, r"$\vec{v}$", "k"),
            (disk - 0.55, axis + 0.25, "$p_1$", "k"), (disk + 0.5, axis + 0.25, "$p_2$", "k"),
            (1.0, axis + 0.7, "$p_a$", "k"), (14.6, axis + 1.7, "$p_a$", "k"),
            (4.2, axis + 0.7, "$S_1$", BLUE), (11.2, axis + 0.35, "$S_2$", BLUE),
            (disk - 0.5, axis - 0.75, "$S$", "k")):
        ax.text(px, py, text, color=color, ha="center", fontsize=15)
    ax.plot([disk, disk], [0.6, axis - r], "--", color=GREY, lw=1)

    # Velocity
    base = 3.9
    ax.plot([2, 12], [base, base], "k", lw=0.8)
    ax.plot(x, base + 0.75 * v, color=BLUE, lw=2)
    for px, value, color, text in ((3, v1, GREEN, r"$\vec{v}_1$"), (11.3, v2, RED, r"$\vec{v}_2$"),
                                   (disk, (v1 + v2) / 2, "k", "")):
        arrow(ax, (px, base), (px, base + 0.75 * value), color, lw=1.6, ms=10)
        ax.text(px + 0.2, base + 0.3, text, color=color, fontsize=14)
    ax.text(disk + 0.25, base + 0.35, r"$\vec{v} = (\vec{v}_1 + \vec{v}_2)/2$", fontsize=14)
    ax.text(1.7, base + 0.6, tr("vitesse", "velocity"), ha="right", color=BLUE)

    # Pressure: Bernoulli on each side of the disk, p + v^2 / 2 constant
    base = 1.75
    far = np.where(x < disk, v1, v2)
    p = (far**2 - v**2) / 2
    ax.plot([2, 12], [base, base], "--", color=GREY, lw=0.8)
    for side in (x < disk, x > disk):
        ax.plot(x[side], base + 0.8 * p[side], color=RED, lw=2)
    middle = (v1 + v2) / 2
    low, high = (v1**2 - middle**2) / 2, (v2**2 - middle**2) / 2
    arrow(ax, (disk, base + 0.8 * low), (disk, base + 0.8 * high), "k", lw=1.6, style="<|-|>")
    ax.text(disk + 0.2, base - 0.55, r"$\Delta p = p_2 - p_1$", fontsize=14)
    ax.text(1.7, base - 0.1, tr("pression", "pressure"), ha="right", color=RED)
    ax.text(12.2, base - 0.1, "$p_a$", fontsize=15)
    return fig


FIGURES = {"efforts_volume_fluide": forces, "helice_rankine_froude": propeller}
