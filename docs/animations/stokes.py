"""
Course video: first Stokes problem, in physical and similarity variables.

The profiles already met stay on the figure, so that the final image is enough
for a PDF.
"""

import numpy as np

from zefir.plotting import BLUE, GREEN, GREY, RED, Animation, figure_cm
from zefir.viscous import stokes_thickness, stokes_velocity

COURSE = "applications"

NU = 1.0  # mm2/s, water
HEIGHT = 23.0  # mm
KEPT = ((2.0, GREEN), (10.0, RED), (30.0, BLUE))  # s
FRAMES = 200


def first_problem():
    """v_x(y, t) on the left, F(eta) on the right."""
    y, eta = np.linspace(0, HEIGHT, 400), np.linspace(0, 2.5, 200)
    fig = figure_cm(28, 13, dpi=150)
    physical, similar = fig.subplots(1, 2)
    fig.subplots_adjust(left=0.065, right=0.985, bottom=0.13, top=0.84, wspace=0.18)
    physical.set(xlim=(0, 1.05), ylim=(0, HEIGHT))
    similar.set(xlim=(0, 1.05), ylim=(0, 2.5))
    for ax, title, name in ((physical, "Plan physique", "$y$ (mm)"),
                            (similar, "Plan de similitude", r"$\eta = y / 2\sqrt{\nu t}$")):
        ax.set_title(title, fontsize=16)
        ax.set_xlabel("$v_x / U_p$", fontsize=15)
        ax.set_ylabel(name, fontsize=15)
        ax.tick_params(labelsize=13)
        ax.spines[["top", "right"]].set_visible(False)
    clock = fig.text(0.985, 0.94, "", fontsize=18, ha="right", va="center", color=RED)

    line, = physical.plot([], [], color="k", lw=2.5)
    edge = physical.axhline(0, color=GREY, lw=1.2, ls="--")
    edge_name = physical.text(1.04, 0, r"$\delta_{99} = 3{,}64\sqrt{\nu t}$", fontsize=14,
                              color=GREY, ha="right", va="bottom")
    similar.plot(stokes_velocity(eta, 1, 0.25), eta, color=GREY, lw=1.5, alpha=0.6)
    similar.text(0.40, 1.05, r"$F = \mathrm{erfc}\,\eta$", fontsize=16)
    heights = np.arange(2, HEIGHT, 2)
    dots, = physical.plot([], [], "o", color="k", ms=6)
    images, = similar.plot([], [], "o", color="k", ms=6)
    kept = []
    for (t, color), size in zip(KEPT, (11, 8, 5)):
        label = f"$t$ = {t:.0f} s"
        profile, = physical.plot(stokes_velocity(y, t, NU), y, color=color, lw=1.8, label=label)
        points = heights[heights < 5 * np.sqrt(NU * t)]
        marks, = similar.plot(stokes_velocity(points, t, NU), points / (2 * np.sqrt(NU * t)),
                              "o", color=color, ms=size, label=label)
        kept.append((t, (profile, marks)))
    legends = [ax.legend(fontsize=14, loc="upper right") for ax in (physical, similar)]

    def draw(frame):
        # Quadratic in time: the layer grows at constant speed on the screen
        t = KEPT[-1][0] * ((frame + 1) / FRAMES) ** 2
        length = 2 * np.sqrt(NU * t)
        final = frame == FRAMES - 1
        line.set_data(stokes_velocity(y, t, NU), y)
        u = stokes_velocity(heights, t, NU)
        dots.set_data(u, heights)
        images.set_data(u, heights / length)
        for artist in (line, dots, images):
            artist.set_visible(not final)
        thickness = float(stokes_thickness(t, NU))
        edge.set_ydata([thickness] * 2)
        edge_name.set_y(thickness)
        for i, (instant, artists) in enumerate(kept):
            shown = t >= instant * (1 - 1e-9)
            for artist in artists:
                artist.set_visible(shown)
            for legend in legends:
                legend.get_lines()[i].set_visible(shown)
                legend.get_texts()[i].set_visible(shown)
        clock.set_text(f"$t$ = {t:.1f} s".replace(".", ","))

    return Animation(fig, draw, FRAMES)


ANIMATIONS = {"probleme_stokes": first_problem}
