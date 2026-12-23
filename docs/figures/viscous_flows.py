"""Figures of the exact viscous solutions: annular Poiseuille flow and its limits."""

import numpy as np

from zefir.plotting import BLUE, GREEN, GREY, RED, figure_cm
from zefir.viscous import AnnularPoiseuille

COURSE = "applications"


def annular_limits():
    """Profile against plane Poiseuille (left) and against pipe Poiseuille (right)."""
    fig = figure_cm(24, 10, dpi=200)
    plane, pipe = fig.subplots(1, 2)
    fig.subplots_adjust(left=0.07, right=0.99, bottom=0.15, top=0.9, wspace=0.2)

    xi = np.linspace(0, 1, 300)
    for ratio, color in ((0.01, RED), (0.1, GREEN), (0.5, BLUE)):
        flow = AnnularPoiseuille(ratio, 1)
        gap = 1 - ratio
        plane.plot(xi, flow.velocity(ratio + xi * gap) * 8 / gap**2, color=color, lw=1.8,
                   label=f"$R_1/R_2$ = {ratio:g}".replace(".", ","))
    plane.plot(xi, 4 * xi * (1 - xi), "k--", lw=1.4, label="Poiseuille plan")
    plane.set(xlim=(0, 1), ylim=(0, 1.65))
    plane.set_xlabel(r"$\xi = (r - R_1)/(R_2 - R_1)$", fontsize=13)
    plane.set_ylabel(r"$8 \mu v_z / G h^2$", fontsize=13)
    plane.set_title("Comparaison au Poiseuille plan", fontsize=13)

    for ratio, color, name in ((0.1, GREEN, "0,1"), (1e-3, BLUE, "$10^{-3}$"),
                               (1e-6, GREY, "$10^{-6}$")):
        r = np.geomspace(ratio, 1, 500)
        pipe.plot(r, AnnularPoiseuille(ratio, 1).velocity(r) * 4, color=color, lw=1.8,
                  label=f"$R_1/R_2$ = {name}")
    r = np.linspace(0, 1, 200)
    pipe.plot(r, 1 - r**2, "k--", lw=1.4, label="conduite")
    pipe.set(xlim=(0, 1), ylim=(0, 1.1))
    pipe.set_xlabel("$r/R_2$", fontsize=13)
    pipe.set_ylabel(r"$4 \mu v_z / G R_2^2$", fontsize=13)
    pipe.set_title("Comparaison à la conduite", fontsize=13)
    for ax in (plane, pipe):
        ax.legend(fontsize=11, loc="upper right")
        ax.tick_params(labelsize=11)
        ax.spines[["top", "right"]].set_visible(False)
    return fig


FIGURES = {"poiseuille_annulaire": annular_limits}
