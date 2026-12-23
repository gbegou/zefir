"""Course figures: MUSCL reconstruction, mesh convergence."""

import numpy as np

from zefir.compressible import minmod
from zefir.plotting import BLUE, GREY, RED, figure_cm

COURSE = "cfd"


def muscl():
    """States on both sides of a face, from limited slopes."""
    means = np.array([0.10, 0.27, 0.84, 1.27, 1.34])  # cells i-2 to i+2
    slopes = minmod(means[1:-1] - means[:-2], means[2:] - means[1:-1])
    fig = figure_cm(17.8, 8.9)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set(xlim=(-0.25, 5.25), ylim=(-0.2, 1.85))
    ax.axis("off")
    for x in range(6):
        ax.plot([x, x], [-0.12, 1.74], color="0.85", lw=1)
    for i, mean in enumerate(means):
        ax.plot([i, i + 1], [mean, mean], color="#9AA5B1", lw=2.6,
                label=r"moyennes $\overline{u}_i$ (ordre 1)" if i == 0 else None)
        name = "$i$" if i == 2 else f"$i{i - 2:+d}$".replace("-", "\u2212")
        ax.text(i + 0.5, 0.0, name, fontsize=15, ha="center", va="center", color="0.3")
    for i, slope in enumerate(slopes, start=1):
        ax.plot([i, i + 1], means[i] + slope * np.array([-0.5, 0.5]), color=BLUE, lw=3.2,
                label="pentes limitées (MUSCL)" if i == 1 else None)
    left, right = means[2] + slopes[1] / 2, means[3] - slopes[2] / 2
    ax.plot([3, 3], [-0.12, 1.74], "--", color=RED, lw=2.2)
    ax.text(3.08, 1.66, "face $i+1/2$", color=RED, fontsize=14, va="center")
    arrow = dict(arrowstyle="-", color=RED, lw=1.1)
    ax.plot(3, left, "o", color=RED, ms=10, zorder=4)
    ax.annotate("$u^{L}_{i+1/2}$", (3, left), (2.3, 1.16), color=RED, fontsize=17,
                ha="center", va="center", arrowprops=arrow)
    ax.plot(3, right, "s", color=RED, ms=9, zorder=4)
    ax.annotate("$u^{R}_{i+1/2}$", (3, right), (3.6, 0.83), color=RED, fontsize=17,
                ha="center", va="center", arrowprops=arrow)
    ax.legend(loc="upper left", fontsize=13, bbox_to_anchor=(0.03, 0.97))
    return fig


def mesh_convergence():
    """Sketch: a quantity of interest against the mesh size."""
    fig = figure_cm(12.7, 8.6)
    ax = fig.add_axes([0.08, 0.2, 0.89, 0.76])

    def value(x):
        return 1 + 1.6 * np.exp(-1.45 * x)

    x = np.linspace(-0.2, 2.6, 200)
    ax.plot(x, value(x), color=BLUE, lw=1.8)
    ax.plot([0, 1, 2], value(np.array([0, 1, 2])), "o", color=RED, ms=9)
    ax.axhline(1, color=GREY, ls="--", lw=1.4)
    ax.text(-0.25, 0.92, "valeur convergée", color=GREY, fontsize=13, va="top")
    ax.set(xlim=(-0.3, 2.65), ylim=(0.5, 2.8), yticks=[])
    ax.set_xticks([0, 1, 2], ["grossier", "moyen", "fin"], fontsize=13)
    ax.set_xlabel("maillage", fontsize=13)
    ax.set_ylabel("grandeur d’intérêt ($C_d$, débit...)", fontsize=13)
    ax.spines[["top", "right"]].set_visible(False)
    return fig


FIGURES = {"muscl": muscl, "convergence_maillage": mesh_convergence}
