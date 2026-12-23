"""
Course video: the three waves of the shock tube, exact solution and one scheme.

The final image keeps the three instants of the slides (0, 6 and 10 ms), so
that a PDF loses nothing.
"""

import numpy as np

from zefir.compressible import SOD_LEFT, SOD_RIGHT, exact_riemann, shock_tube
from zefir.plotting import BLUE, GREY, RED, Animation, figure_cm

COURSE = "cfd"

TUBE = (-5.0, 10.0)  # m
KEPT = (0.0, 0.006, 0.010)  # s, instants that stay on the figure
FRAMES = 200


def waves(flux="godunov", muscl=False, label="Godunov (ordre 1), 100 mailles"):
    """u, p and rho from 0 to 10 ms."""
    x = np.linspace(*TUBE, 1501)
    result = shock_tube(SOD_LEFT, SOD_RIGHT, KEPT[-1], domain=TUBE, x0=0, flux=flux, muscl=muscl)

    def exact(t):
        if t == 0:
            return np.where((x < 0)[:, None], SOD_LEFT, SOD_RIGHT)
        return exact_riemann(SOD_LEFT, SOD_RIGHT, x / t)

    def scheme(t):
        """Linear interpolation between two time steps, for a smooth video."""
        i = int(np.clip(np.searchsorted(result.times, t), 1, len(result.times) - 1))
        a, b = result.times[i - 1], result.times[i]
        s = (t - a) / (b - a)
        return (1 - s) * result.history[i - 1] + s * result.history[i]

    fig = figure_cm(32, 13, dpi=150)
    panels = (
        (1, 1, "$u$ (m/s)", (-15, 340)),
        (2, 1e-5, "$p$ (bar)", (0, 1.12)),
        (0, 1, r"$\rho$ (kg/m$^3$)", (0, 1.12)),
    )
    axes = fig.subplots(1, 3)
    fig.subplots_adjust(left=0.055, right=0.985, bottom=0.13, top=0.78, wspace=0.22)
    moving, traces = [], {t: [] for t in KEPT[:-1]}
    for ax, (k, unit, name, limits) in zip(axes, panels):
        for t, style in zip(KEPT[:-1], (":", "--")):
            traces[t] += ax.plot(x, exact(t)[:, k] * unit, style, color=GREY, lw=1.4,
                                 visible=False, label=f"exacte, {1e3 * t:.0f} ms")
        line, = ax.plot(x, exact(0)[:, k] * unit, color="k", lw=1.8, label="exacte")
        dots, = ax.plot(result.x, result.w[:, k] * unit, "o", color=BLUE, ms=3.5, label=label)
        moving.append((line, dots, k, unit))
        ax.set(xlim=TUBE, ylim=limits)
        ax.set_xlabel("$x$ (m)", fontsize=15)
        ax.set_title(name, fontsize=16)
        ax.tick_params(labelsize=13)
        ax.spines[["top", "right"]].set_visible(False)
    clock = fig.text(0.985, 0.93, "", fontsize=18, ha="right", va="center", color=RED)
    fig.legend(handles=[moving[0][0], moving[0][1]], loc="center left", ncol=2, fontsize=14,
               bbox_to_anchor=(0.045, 0.93))
    past = fig.legend(handles=[traces[t][0] for t in KEPT[:-1]], loc="center", ncol=2,
                      fontsize=14, bbox_to_anchor=(0.62, 0.93))
    past.get_lines()[0].set_visible(True)
    names = [axes[2].text(position, 0.03, wave, fontsize=13, ha="center", color=RED,
                          visible=False)
             for position, wave in ((-1.8, "détente"), (3.0, "contact"), (6.7, "choc"))]

    def draw(frame):
        t = KEPT[-1] * frame / (FRAMES - 1)
        final = frame == FRAMES - 1
        w_exact, w_scheme = exact(t), scheme(t)
        for line, dots, k, unit in moving:
            line.set_ydata(w_exact[:, k] * unit)
            dots.set_ydata(w_scheme[:, k] * unit)
        for kept, lines in traces.items():
            for line in lines:
                line.set_visible(t >= kept)
        past.get_lines()[1].set_visible(t >= KEPT[1])
        past.get_texts()[1].set_visible(t >= KEPT[1])
        for name in names:
            name.set_visible(final)
        clock.set_text(f"$t$ = {1e3 * t:.1f} ms".replace(".", ","))

    return Animation(fig, draw, FRAMES)


ANIMATIONS = {"tube_a_choc": waves}
