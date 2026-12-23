"""Course figures: shock tube, exact solution and comparison of the schemes."""

import numpy as np

from zefir.compressible import SOD_LEFT, SOD_RIGHT, exact_riemann, shock_tube
from zefir.plotting import BLUE, GREEN, RED, figure_cm

COURSE = "cfd"

# Shock tube of the slides
TUBE = (-5.0, 10.0)  # m
TIMES = (0.0, 0.006, 0.010)  # s


def exact_profile(t, x):
    """Primitive states at time t, diaphragm at x = 0."""
    if t == 0:
        return np.where((x < 0)[:, None], SOD_LEFT, SOD_RIGHT)
    return exact_riemann(SOD_LEFT, SOD_RIGHT, x / t)


def exact_solution(t, width, height):
    """u, p and rho along the tube at time t."""
    x = np.linspace(*TUBE, 3001)
    w = exact_profile(t, x)
    bottom, tall = (0.228, 0.677) if height < 4.3 else (0.254, 0.654)
    fig = figure_cm(width, height)
    panels = (
        (0.083, "b", 1, "u (m/s)", (0, 310), range(0, 301, 50)),
        (0.3997, "g", 2, "p (Pa)", (0, 105000), range(20000, 100001, 20000)),
        (0.7165, "r", 0, r"$\rho$ (kg/m$^3$)", (0.05, 1.05), (0.2, 0.4, 0.6, 0.8, 1.0)),
    )
    for left, color, k, label, limits, ticks in panels:
        ax = fig.add_axes([left, bottom, 0.264, tall])
        ax.plot(x, w[:, k], color=color, lw=0.9)
        ax.set(xlim=(-5.5, 10.5), ylim=limits, xticks=(-5, 0, 5, 10), yticks=list(ticks))
        ax.tick_params(labelsize=6, length=2, pad=1.5)
        ax.set_xlabel("x (m)", fontsize=6.5, labelpad=1)
        ax.set_ylabel(label, fontsize=6.5, labelpad=1.5)
    return fig


def comparison():
    """Density at 10 ms with three schemes, 100 cells."""
    t = TIMES[-1]
    x = np.linspace(*TUBE, 3001)
    fig = figure_cm(15, 8.6)
    ax = fig.add_axes([0.1, 0.14, 0.87, 0.82])
    ax.plot(x, exact_profile(t, x)[:, 0], c="k", lw=1.0, label="Solution exacte")
    for options, color, label in (
        (dict(flux="lax-friedrichs"), RED, "Lax-Friedrichs (ordre 1)"),
        (dict(flux="godunov"), BLUE, "Godunov (ordre 1)"),
        (dict(flux="godunov", muscl=True), GREEN, "Godunov + MUSCL limité (ordre 2)"),
    ):
        result = shock_tube(SOD_LEFT, SOD_RIGHT, t, domain=TUBE, x0=0, **options)
        ax.plot(result.x, result.w[:, 0], "-o", c=color, lw=0.9, ms=2.2, label=label)
    ax.set(xlim=TUBE, ylim=(0, 1.1))
    ax.set_xlabel("x (m)", fontsize=10)
    ax.set_ylabel(r"$\rho$ (kg/m$^3$)", fontsize=10)
    ax.tick_params(labelsize=9)
    ax.legend(fontsize=9, loc="upper right")
    for position, wave in ((-2.6, "détente"), (2.2, "discontinuité\nde contact"), (6.3, "choc")):
        ax.text(position, 0.07, wave, fontsize=8.5, ha="center", color="0.35")
    return fig


# Third test of Toro (2009): a much stronger shock
TORO_LEFT, TORO_RIGHT = (1.0, 0.0, 1000.0), (1.0, 0.0, 0.01)
TORO_TIME = 0.012
TORO_PANELS = {
    0: ("Masse volumique", (0, 7), (0, 3, 6)),
    1: ("Vitesse", (-1, 25), (0, 12.5, 25)),
    2: ("Pression", (-50, 1050), (0, 500, 1000)),
}


def toro(flux, size, variables):
    """Exact solution and 100 cells, for the given variables."""
    x = np.linspace(0, 1, 2001)
    exact = exact_riemann(TORO_LEFT, TORO_RIGHT, (x - 0.5) / TORO_TIME)
    result = shock_tube(TORO_LEFT, TORO_RIGHT, TORO_TIME, flux=flux, cfl=0.9, startup_steps=5)
    if len(variables) == 2:
        boxes = [[0.09, 0.2, 0.37, 0.72], [0.6, 0.2, 0.37, 0.72]]
    else:
        boxes = [[0.24, 0.2, 0.7, 0.72]]
    fig = figure_cm(*size)
    for box, k in zip(boxes, variables):
        label, limits, ticks = TORO_PANELS[k]
        ax = fig.add_axes(box)
        ax.plot(x, exact[:, k], c="k", lw=0.6)
        ax.plot(result.x, result.w[:, k], "o", c="k", ms=1.6)
        ax.set(xlim=(0, 1), ylim=limits, xticks=[0, 0.5, 1], yticks=ticks)
        ax.tick_params(labelsize=7, length=2, pad=2)
        ax.set_xlabel("Position", fontsize=8, labelpad=1)
        ax.set_ylabel(label, fontsize=8, labelpad=2)
    return fig


FIGURES = {
    "tube_choc_0": lambda: exact_solution(TIMES[0], 13.1, 4.2),
    "tube_choc_1": lambda: exact_solution(TIMES[1], 13.1, 4.4),
    "tube_choc_2": lambda: exact_solution(TIMES[2], 13.2, 4.4),
    "comparaison_schemas": comparison,
    "toro_godunov_ru": lambda: toro("godunov", (12.3, 4.13), (0, 1)),
    "toro_godunov_p": lambda: toro("godunov", (5.85, 4.01), (2,)),
    "toro_vanleer_ru": lambda: toro("van-leer", (13.72, 4.1), (0, 1)),
    "toro_vanleer_p": lambda: toro("van-leer", (6.09, 3.84), (2,)),
    "toro_laxfriedrichs_ru": lambda: toro("lax-friedrichs", (11.99, 4.05), (0, 1)),
    "toro_laxfriedrichs_p": lambda: toro("lax-friedrichs", (6.24, 4.54), (2,)),
}
