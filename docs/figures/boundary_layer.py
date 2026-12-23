"""Course figures: boundary layer. Sizes are those of the slides."""

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import ConnectionPatch
from scipy.ndimage import gaussian_filter1d

from zefir.boundary_layer import (
    BETA_SEPARATION, KAPPA, falkner_skan, flat_plate, friction_ratio, levy_lees,
    temperature_profile, turbulent_profile,
)
from zefir.plotting import BLUE, CM, GREY, RED, decimal, tr

COURSE = "couche-limite"
LANGUAGES = ("fr", "en")
STYLE = dict(
    font_size=12,
    axes_labelsize=13,
    legend_fontsize=11,
    xtick_labelsize=11,
    ytick_labelsize=11,
    axes_spines_top=False,
    axes_spines_right=False,
    savefig_dpi=300,
)


# ---------------------------------------------------------------------------
# Drawing tools
# ---------------------------------------------------------------------------
def sketch(width, height):
    """Figure with axes in centimetres, hidden, origin at the bottom left."""
    fig = plt.figure(figsize=(width * CM, height * CM))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set(xlim=(0, width), ylim=(0, height))
    ax.axis("off")
    return fig, ax


def arrow(ax, a, b, c="k", lw=1.0, style="-|>", ms=8, z=3):
    """Arrow from a to b."""
    ax.annotate("", b, a, zorder=z, arrowprops=dict(
        arrowstyle=style, color=c, lw=lw, shrinkA=0, shrinkB=0, mutation_scale=ms))


def beta_labels(ax, profiles, top, gap, x=1.04):
    """Values of beta_H on the right, where u/u_e = 0.97, kept apart."""
    place = [s.thickness(0.97) for _, s, _ in profiles]
    y = -np.inf
    for i in np.argsort(place):
        y = max(place[i], y + gap)
        b, _, c = profiles[i]
        ax.text(x, y, decimal(f"{b:.3g}").replace("-", "\u2212"), color=c,
                va="center", fontsize=11)


def wall(ax, x0, x1, y, side=-1, spacing=0.35, h=0.28):
    """Hatched wall, solid below the line (side = -1) or above."""
    ax.plot([x0, x1], [y, y], "k", lw=1.5, zorder=4)
    for x in np.arange(x0, x1 - 0.9 * h, spacing):
        ax.plot([x, x + h], [y + side * h, y] if side < 0 else [y, y + h],
                color="k", lw=0.8)


# ---------------------------------------------------------------------------
# Figures
# ---------------------------------------------------------------------------
def channel():
    """Instantaneous (sketched) and mean velocity profiles in a channel."""
    fig, ax = sketch(8.2, 4.01)
    bottom, top = 0.55, 3.45
    wall(ax, 0.3, 7.9, bottom)
    wall(ax, 0.3, 7.9, top, side=1)
    arrow(ax, (0.75, bottom), (0.75, top), style="<|-|>")
    ax.text(0.9, 2.0, "$h$", va="center", fontsize=13)

    y = np.linspace(0, 1, 700)
    mean = (1 - (2 * y - 1) ** 2) ** (1 / 7)
    rng = np.random.default_rng(4)
    noise = sum(a * (lambda g: g / g.std())(
        gaussian_filter1d(rng.standard_normal(y.size), s, mode="reflect"))
        for a, s in ((0.055, 32), (0.04, 10), (0.022, 4)))
    instant = mean + noise * np.minimum(1, 14 * np.minimum(y, 1 - y))
    yy = bottom + y * (top - bottom)
    for x0, u, c in ((1.75, instant, GREY), (5.0, mean, BLUE)):
        ax.plot([x0, x0], [bottom, top], "k", lw=1)
        ax.plot(x0 + 1.45 * u, yy, color=c, lw=1.6)
    for v in np.linspace(0.12, 0.88, 6):
        arrow(ax, (5.0, bottom + v * (top - bottom)),
               (5.0 + 1.45 * np.interp(v, y, mean), bottom + v * (top - bottom)), BLUE, ms=7)
    ax.text(3.6, 2.0, "$u(y,t)$", va="center", color=GREY, fontsize=13)
    ax.text(6.65, 2.0, r"$\overline{u}(y)$", va="center", color=BLUE, fontsize=13)
    return fig


def mean_profile():
    """Mean profile, background of the figure on the sign of u'v'."""
    L, H = 7.04, 6.43
    fig, ax = sketch(L, H)
    x0, x1 = 0.035 * L, 0.78 * L
    bottom, top, middle = (1 - 0.877) * H, (1 - 0.041) * H, (1 - 0.412) * H
    yp, up, _, dp = turbulent_profile(wake=0)
    m = yp <= dp
    ax.plot(x0 + up[m] / up[-1] * (x1 - x0), bottom + yp[m] / dp * (top - bottom), "k", lw=1.5)
    ax.plot([x0, x0], [bottom, top], "k", lw=1)
    arrow(ax, (x0, top), (x1, top))
    ax.plot([0, 0.84 * L], [middle, middle], "--", color=GREY, lw=1.5)
    wall(ax, x0, 0.80 * L, bottom, spacing=0.5, h=0.33)
    arrow(ax, (0.80 * L, bottom), (0.93 * L, bottom))
    ax.text(0.95 * L, bottom, "$x$", va="center", fontsize=14)
    return fig


def wall_units():
    """u+(y+) at Re_theta = 10^4."""
    yp, up, c, dp = turbulent_profile()
    fig = plt.figure(figsize=(8.81 * CM, 10.11 * CM))
    ax = fig.add_axes([0.0627, 1 - 348 / 421, 0.8856, 319 / 421])
    m = (yp >= 1) & (yp <= 2 * dp)
    x = np.array([1, 2 * dp])
    ax.semilogx(x, np.log(x) / KAPPA + c, "--", color=RED, lw=1.5,
                label=tr("loi log", "log law") + r": $\frac{1}{\kappa}\,\ln y^{+}+C$")
    ax.semilogx(yp[m], up[m], color=BLUE, lw=2, label=tr("profil complet", "complete profile"))
    ax.set(xlim=(1, 1e4), ylim=(0, 30))
    ax.set_xticks([1, 10, 100, 1000, 10000], ["1", "10", "100", "1000", r"$10^4$"])
    ax.grid(True, which="major", color="0.75", lw=0.6)
    ax.grid(True, which="minor", axis="x", color="0.9", lw=0.4)
    ax.set_axisbelow(True)
    ax.tick_params(axis="y", pad=1, length=2)
    ax.text(0.0, 1.015, "$u^{+}$", transform=ax.transAxes, ha="right", va="bottom",
            fontsize=13)
    ax.text(0.86, -0.045, "$y^{+}$", transform=ax.transAxes, ha="center", va="center",
            fontsize=13)
    h, l = ax.get_legend_handles_labels()
    fig.legend(h[::-1], l[::-1], loc="lower center", ncol=2, handlelength=1.4,
               columnspacing=1.0, handletextpad=0.5, bbox_to_anchor=(0.5, 0.02))
    return fig


def separation():
    """Falkner-Skan profiles before and after separation."""
    L, H = 17.19, 6.13
    fig, ax = sketch(L, H)
    bottom, top = (1 - 0.755) * H, 0.985 * H
    xs = np.array([21.6, 93.6, 164.4, 238, 310]) / 400 * L
    delta = np.array([0.50, 0.57, 0.66, 0.77, 0.86]) * (top - bottom)
    cases = [("attached", 0.0), ("attached", -0.16), ("attached", BETA_SEPARATION),
           ("reversed", -0.16), ("reversed", -0.08)]
    sol = falkner_skan([c[1] for c in cases[:3]], [c[1] for c in cases[3:]])
    scale, zero_height = 1.9, [0.0]
    for x, d, k in zip(xs, delta, cases):
        s, e99 = sol[k], sol[k].thickness()
        y = np.linspace(0, top - bottom, 400)
        u = s.velocity(y / d * e99)
        ax.plot([x, x], [bottom, top], "k", lw=0.9)
        ax.plot(x + scale * u, bottom + y, color=BLUE, lw=1.7)
        if k[0] == "reversed":
            i = np.flatnonzero(u > 0)[0]
            zero_height.append(y[i])
            ax.fill_betweenx(bottom + y[:i], x, x + scale * u[:i], color=RED, alpha=0.25, lw=0)
            ax.plot(x + scale * u[:i], bottom + y[:i], color=RED, lw=1.7)
        for yy in np.linspace(0.12, top - bottom - 0.05, 15):
            v = np.interp(yy, y, u)
            if abs(v) > 0.06:
                arrow(ax, (x, bottom + yy), (x + scale * v, bottom + yy),
                       RED if v < 0 else BLUE, lw=0.8, ms=5)
    p = np.polyfit(xs, delta, 2)
    xx = np.linspace(0, 0.9 * L, 200)
    ax.plot(xx, bottom + np.polyval(p, xx), "--", color="k", lw=1.2)
    ax.text(0.2 * L, bottom + np.polyval(p, 0.2 * L) + 0.15, r"$\delta(x)$", ha="center",
            va="bottom", fontsize=13)
    # Line u = 0, from the separation point
    q = np.linalg.solve([[(xs[j] - xs[2]) ** 0.5, xs[j] - xs[2]] for j in (3, 4)],
                        zero_height[1:])
    xx = np.linspace(xs[2], 0.9 * L, 200)
    ax.plot(xx, bottom + q[0] * (xx - xs[2]) ** 0.5 + q[1] * (xx - xs[2]), "--",
            color=RED, lw=1.2)
    ax.text(0.7 * L, bottom + 0.62, "$u=0$", ha="center", va="center", color=RED,
            fontsize=13)
    wall(ax, 0.1, 0.95 * L, bottom)
    arrow(ax, (0.95 * L, bottom), (0.985 * L, bottom))
    ax.text(0.985 * L, bottom - 0.35, "$x$", ha="center", va="center", fontsize=13)
    ax.plot(xs[2], bottom, "o", color=RED, ms=6, zorder=6)
    ax.annotate(tr("Point de décollement", "Separation point"), (xs[2], bottom - 0.08), (xs[2] + 0.7, 0.45),
                va="center", fontsize=13, arrowprops=dict(
                    arrowstyle="-", color="k", lw=1, shrinkB=2, relpos=(0, 0.5)))
    return fig


def bubble():
    """Laminar separation bubble (sketch)."""
    L, H = 18.0, 4.9
    fig, ax = sketch(L, H)
    x = np.linspace(0.2, 17.8, 600)

    def surface(x):
        return 2.45 - 0.0095 * (x - 5.0) ** 2

    def slope(x):
        return -0.019 * (x - 5.0)

    xd, xt, xr = 5.0, 10.4, 12.6
    s = np.clip((x - xd) / (xr - xd), 0, 1)
    recirculation = 0.62 * (s ** 1.3) * (1 - s ** 5) / 0.62
    thick = np.interp(x, [0.2, xd, 8, xt, xr, 14.5, 17.8],
                      [0.38, 0.55, 0.95, 1.15, 0.95, 0.92, 1.2])
    thick = gaussian_filter1d(thick, 25, mode="nearest")
    recirculation = np.minimum(recirculation, 0.72 * thick)
    recirculation = gaussian_filter1d(recirculation, 6) * ((x > xd) & (x < xr))
    ax.fill_between(x, surface(x) - 0.22, surface(x), color="0.75", lw=0)
    ax.plot(x, surface(x), "k", lw=2)
    ax.fill_between(x, surface(x), surface(x) + recirculation, color=RED, alpha=0.13, lw=0)
    m = (x > xd) & (x < xr)
    ax.plot(x[m], (surface(x) + recirculation)[m], color=RED, lw=1.6)
    ax.plot(x, surface(x) + thick, "--", color=BLUE, lw=1.4)

    # Recirculation vortex at the back of the bubble
    xc = 11.0
    yc = surface(xc) + 0.45 * np.interp(xc, x, recirculation)
    t = np.linspace(0, 2 * np.pi, 100)
    ang = np.arctan(slope(xc))
    for r in (1.0, 0.55):
        a, b = 0.85 * r * np.cos(t), 0.24 * r * np.sin(t)
        ax.plot(xc + a * np.cos(ang) - b * np.sin(ang),
                yc + a * np.sin(ang) + b * np.cos(ang), color=RED, lw=0.9)

    # Velocity profiles
    for xp, ty in ((2.2, "lam"), (xd, "dec"), (8.0, "ret"), (13.9, "turb"), (16.3, "turb")):
        d = np.interp(xp, x, thick)
        n = np.linspace(0, 1, 60)
        u = {"lam": 2 * n - 2 * n**3 + n**4, "dec": 3 * n**2 - 2 * n**3,
             "ret": None, "turb": n ** (1 / 7)}[ty]
        if ty == "ret":
            h = np.interp(xp, x, recirculation) / d * 0.62
            u = np.where(n < h, -0.12 * np.sin(np.pi * n / h),
                         np.sin(np.pi / 2 * np.clip((n - h) / (1 - h), 0, 1)) ** 1.6)
        y0 = surface(xp)
        ax.plot([xp, xp], [y0, y0 + d], "k", lw=0.8)
        ax.plot(xp + 0.85 * u, y0 + n * d, "k", lw=1.1)
        for v in (0.3, 0.55, 0.8, 1.0):
            w = 0.85 * np.interp(v, n, u)
            if w > 0.08:
                arrow(ax, (xp, y0 + v * d), (xp + w, y0 + v * d), lw=0.6, ms=4)

    ax.plot([xt, xt], [surface(xt), surface(xt) + np.interp(xt, x, thick)], ":", color="k", lw=1.4)
    arrow(ax, (0.3, 3.55), (1.7, 3.68), BLUE, lw=1.6, ms=10)
    ax.text(0.95, 3.95, "$U_e$", color=BLUE, ha="center", fontsize=13)

    def label(txt, pt, place, va, c="k"):
        ax.annotate(txt, pt, place, ha="center", va=va, fontsize=11, color=c,
                    linespacing=0.95, zorder=6, arrowprops=dict(
                        arrowstyle="-", color=GREY, lw=0.7, shrinkA=1, shrinkB=0))
    e = lambda v: np.interp(v, x, thick)
    b = lambda v: np.interp(v, x, recirculation)
    label(tr("Décollement", "Separation"), (xd, surface(xd)), (4.3, 4.45), "bottom")
    label(tr("Frontière de\ncouche limite", "Boundary layer\nedge"), (7.2, surface(7.2) + e(7.2)), (7.5, 4.05), "bottom", BLUE)
    label("Transition", (xt, surface(xt) + e(xt)), (10.9, 4.45), "bottom")
    label(tr("Recollement", "Reattachment"), (xr, surface(xr)), (13.6, 4.05), "bottom")
    label(tr("Couche limite\nlaminaire", "Laminar\nboundary layer"), (2.0, surface(2.0) + 0.1), (1.9, 0.95), "top")
    label(tr("Ligne de courant\nséparatrice", "Dividing\nstreamline"), (6.6, surface(6.6) + b(6.6)), (5.3, 0.95), "top", RED)
    label(tr("Zone d'eau\nmorte", "Dead-water\nregion"), (9.2, surface(9.2) + 0.2), (8.4, 0.95), "top")
    label(tr("Tourbillon de\nrecirculation", "Recirculation\nvortex"), (xc, yc), (11.2, 0.95), "top")
    label(tr("Couche limite\nturbulente", "Turbulent\nboundary layer"), (14.3, surface(14.3) + 0.1), (14.6, 0.95), "top")
    return fig


def falkner_skan_profiles():
    """Falkner-Skan profiles, attached and reversed branches."""
    b_sep = BETA_SEPARATION
    att = [10, 2, 1, 0.5, 0, -0.16, b_sep]
    dec = [-0.16, -0.12, -0.04]
    sol = falkner_skan(att, dec)
    fig = plt.figure(figsize=(8.15 * CM, 11.12 * CM))
    ax = fig.add_axes([0.10, 0.115, 0.70, 0.855])
    top = 11.0
    e = np.linspace(0, top, 800)
    profiles = []
    for branch, betas, c, ls in (("attached", att, BLUE, "-"), ("reversed", dec, RED, "--")):
        for b in betas:
            s = sol[(branch, b)]
            ax.plot(s.velocity(e), e, ls, color=c, lw=1.6,
                    label={"attached": tr("attachée", "attached"), "reversed": tr("décollée\n(Stewartson)", "separated\n(Stewartson)")}[branch]
                    if b == betas[0] else None)
            profiles.append((b, s, c))
    beta_labels(ax, profiles, top, 0.46)
    ax.text(1.04, top - 0.25, r"$\beta_H=$", va="center", fontsize=12)
    ax.axvline(0, color="k", ls=":", lw=1)
    ax.axvline(1, color="k", ls=":", lw=1)
    ax.set(xlim=(-0.2, 1.01), ylim=(0, top), xticks=[0, 0.5, 1], yticks=range(0, 11, 2))
    ax.set_xticklabels(["0", decimal("0.5"), "1"])
    ax.set_xlabel("$u/u_e=f'(\\eta)$", labelpad=1)
    ax.text(-0.18, top - 0.1, r"$\eta$", va="top", fontsize=14)
    ax.legend(loc="upper left", bbox_to_anchor=(0.16, 1.0), handlelength=1.6,
              borderaxespad=0.1)
    return fig


def levy_lees_profiles():
    """Levy-Lees profiles at M_e = 2, adiabatic wall."""
    beta = [2, 0.5, 0, -0.15]
    sol = levy_lees(beta, mach=2.0)
    fig = plt.figure(figsize=(6.4 * CM, 5.7 * CM))
    ax = fig.add_axes([0.11, 0.225, 0.67, 0.735])
    top = 6.0
    e = np.linspace(0, top, 500)
    profiles = []
    for b, c in zip(beta, ("#003366", BLUE, "#3B82C4", RED)):
        s = sol[b]
        ax.plot(s.velocity(e), e, color=c, lw=1.7)
        profiles.append((b, s, c))
    beta_labels(ax, profiles, top, 0.58)
    ax.text(1.04, 5.2, r"$\beta_H=$", va="center", fontsize=12)
    ax.axvline(1, color="k", ls=":", lw=1)
    ax.set(xlim=(0, 1.01), ylim=(0, top), xticks=[0, 0.5, 1], yticks=(2, 4, 6))
    ax.set_xticklabels(["0", decimal("0.5"), "1"])
    ax.set_xlabel("$u/u_e=f'(\\eta)$", labelpad=1)
    ax.text(0.03, top, r"$\eta$", va="top", fontsize=14)
    ax.text(0.16, top - 0.1, tr("$M_e=2$\nparoi adiabatique", "$M_e=2$\nadiabatic wall"), va="top", fontsize=11)
    return fig


def wedges():
    """Falkner-Skan wedge and special cases, drawn in the same way."""
    fig = plt.figure(figsize=(9.2 * CM, 11 * CM))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set(xlim=(0, 9.2), ylim=(0, 11))
    ax.axis("off")
    wall = dict(color="k", lw=1.6, solid_capstyle="round")

    def body(points):
        ax.fill(*zip(*points), color="#D0D0D0", lw=0)

    def arrow(start, end, color="k"):
        ax.annotate("", end, start, arrowprops=dict(
            arrowstyle="-|>", color=color, lw=1.1, shrinkA=0, shrinkB=0, mutation_scale=9))

    def arc(x, y, r, a0, a1):
        a = np.radians(np.linspace(a0, a1, 60))
        ax.plot(x + r * np.cos(a), y + r * np.sin(a), color=BLUE, lw=1.2)

    # Whole wedge, of angle pi beta_H
    x0, y0, half, length = 3.0, 8.45, 32, 4.4
    c, s = np.cos(np.radians(half)), np.sin(np.radians(half))
    body([(x0, y0), (x0 + length * c, y0 + length * s), (x0 + length * c, y0 - length * s)])
    for e in (1, -1):
        ax.plot([x0, x0 + length * c], [y0, y0 + e * length * s], **wall)
    for y in np.linspace(-1.5, 1.5, 7):
        arrow((0.5, y0 + y), (1.8, y0 + y))
    arc(x0, y0, 1.7, -half, half)
    ax.text(x0 + 1.95, y0, r"$\pi\beta_H$", color=BLUE, fontsize=17, va="center")
    arrow(*[(x0 + r * c - 0.3 * s, y0 + r * s + 0.3 * c) for r in (0.6, 3.0)], RED)
    ax.text(x0 + 1.8 * c - 0.45 * s, y0 + 1.8 * s + 0.45 * c, r"$u_e(x)=k\,x^m$",
            color=RED, fontsize=14, rotation=half, rotation_mode="anchor",
            ha="center", va="bottom")

    # Special cases: upper half of the wedge, of angle pi beta_H / 2
    def cases(x, y, angle, name, values, wall_height):
        """(x, y): bottom left corner of a 4.4 x 2.9 cm cell."""
        ax.text(x + 2.2, y + 2.65, name, color=BLUE, fontsize=12, weight="bold",
                ha="center", va="center")
        ax.text(x + 2.2, y + 0.2, values, fontsize=12, ha="center", va="center")
        xc, yc, l = x + 1.7, y + wall_height, 1.6
        a = np.radians(angle)
        xf, yf = xc + l * np.cos(a), yc + l * np.sin(a)
        if angle < 0:
            body([(x + 0.1, yc), (xc, yc), (xf, yf), (xf, yf - 0.1), (x + 0.1, yf - 0.1)])
            ax.plot([x + 0.1, xc], [yc, yc], **wall)
        elif angle == 0:
            body([(xc, yc), (xf, yc), (xf, yc - 0.3), (xc, yc - 0.3)])
        elif angle == 90:
            body([(xc, yc), (xc, yf), (xc + 0.3, yf), (xc + 0.3, yc)])
        else:
            body([(xc, yc), (xf, yf), (xf, yc)])
        ax.plot([xc, xf], [yc, yf], **wall)
        ax.plot([xc if angle < 0 else x + 0.1, xc + 1.9], [yc, yc], "k--", lw=0.8, zorder=0)
        for h in (0.3, 0.65, 1.0) if angle >= 0 else (0.3, 0.65):
            arrow((x + 0.2, yc + h), (x + 1.1, yc + h))
        if angle:
            arc(xc, yc, 0.9, min(angle, 0), max(angle, 0))
        return xc, yc

    ang = dict(color=BLUE, fontsize=12, va="center")
    xc, yc = cases(0.1, 3.1, 32, tr("Écoulement accéléré", "Accelerated flow"), r"$0<m<1$,  $0<\beta_H<1$", 0.85)
    ax.text(xc + 1.5, yc + 0.38, r"$\frac{\pi\beta_H}{2}$", **{**ang, "fontsize": 15})
    xc, yc = cases(4.7, 3.1, -32, tr("Écoulement décéléré", "Decelerated flow"), r"$m<0$,  $\beta_H<0$", 1.55)
    ax.text(xc + 1.5, yc - 0.42, r"$\frac{\pi|\beta_H|}{2}$", **{**ang, "fontsize": 15})
    cases(0.1, 0.05, 0, tr("Plaque plane", "Flat plate"), r"$m=0$,  $\beta_H=0$", 0.95)
    xc, yc = cases(4.7, 0.05, 90, tr("Point d’arrêt", "Stagnation point"), r"$m=1$,  $\beta_H=1$", 0.7)
    ax.text(xc + 1.0, yc + 0.65, r"$\frac{\pi}{2}$", **{**ang, "fontsize": 15})
    return fig


def suction_blowing():
    """Laminar flat plate with suction and blowing."""
    eta = np.linspace(0, 10, 500)
    fig, ax = plt.subplots(figsize=(9.2 * CM, 7.6 * CM))
    fig.subplots_adjust(left=0.13, right=0.97, bottom=0.17, top=0.96)
    for f_wall, color, style, name in ((0.6, BLUE, "-", tr("aspiration", "suction")),
                                       (0.0, "k", "--", tr("paroi étanche", "solid wall")),
                                       (-0.6, RED, "-", tr("soufflage", "blowing"))):
        ax.plot(flat_plate(f_wall).velocity(eta), eta, color=color, ls=style, lw=2, label=name)
    ax.set(xlim=(0, 1.02), ylim=(0, 6), xlabel=r"$u/u_e$")
    ax.set_ylabel(r"$\eta$", rotation=0, labelpad=8)
    ax.legend(loc="upper left", handlelength=1.6)
    return fig


def transition_heat_flux():
    """Sketch: thickness of the layer and wall heat flux through transition."""
    fig = plt.figure(figsize=(10.07 * CM, 10.15 * CM))
    x1, x2 = 7.5, 14.0  # start and end of transition

    top = fig.add_axes([0.13, 0.63, 0.86, 0.36])
    top.set(xlim=(0, 25), ylim=(0, 10))
    top.axis("off")
    x = np.linspace(0, 25, 400)
    body = 1.0 + 0.19 * x + 1.0 * (1 - np.exp(-x / 0.8))
    s = 1 / (1 + np.exp(-(x - 0.5 * (x1 + x2)) / 1.1))
    delta = 0.17 * np.sqrt(x) * (1 - s) + s * (0.55 + 0.07 * x)
    top.fill_between(x, 0, body, color="#D0D0D0", lw=0)
    top.plot(x, body + delta, color=BLUE, lw=1.6)
    shock = 1.2 + 0.285 * x + 2.1 * (1 - np.exp(-(x + 0.6) / 0.9))
    top.plot(x, shock, color="k", lw=1.6)
    top.text(15.5, 8.2, tr("Choc", "Shock"), ha="right", fontsize=11)
    top.text(24.8, 3.6, tr("Couche limite", "Boundary layer"), color=BLUE, ha="right", fontsize=11)
    top.annotate("", (19.5, 5.9), (20.6, 4.5), arrowprops=dict(
        arrowstyle="-|>", color=BLUE, lw=1, shrinkA=0, shrinkB=0, mutation_scale=9))
    top.text(0.2, 8.4, tr("Perturbations\nextérieures", "External\nperturbations"), color=RED, fontsize=11, va="center")
    for r in (0.8, 1.4, 2.0):
        a = np.radians(np.linspace(-80, -10, 30))
        top.plot(0.2 + 1.3 * r * np.cos(a), 6.8 + r * np.sin(a), color=RED, lw=1.3)

    bottom = fig.add_axes([0.13, 0.09, 0.86, 0.50])
    xb = np.linspace(0.15, 25, 800)
    laminar, turbulent = 0.045 / np.sqrt(xb), 0.0705 / xb ** 0.2
    s = 1 / (1 + np.exp(-(xb - 0.5 * (x1 + x2) - 0.3) / 0.85))
    bottom.plot(xb, turbulent, color="k", lw=1.2, ls="--")
    bottom.plot(xb, laminar, color="k", lw=1.2, ls="--")
    heat_flux = laminar * (1 - s) + s * turbulent * (1 + 0.14 * np.exp(-((xb - x2) / 2.2) ** 2))
    bottom.plot(xb, heat_flux, color=RED, lw=2.2)
    bottom.set(xlim=(0, 25), ylim=(0, 0.1), xticks=[], yticks=[])
    bottom.set_xlabel(r"$x$", labelpad=3)
    bottom.set_ylabel(tr(r"$|\Phi_p|$", r"$|\Phi_w|$"), labelpad=4)
    bottom.text(24.8, 0.042, tr("loi turbulente", "turbulent law"), fontsize=11, color=GREY, ha="right")
    bottom.text(24.8, 0.0125, tr("loi laminaire", "laminar law"), fontsize=11, color=GREY, ha="right")
    bottom.text(x1 - 0.3, 0.031, tr("début", "start"), ha="right", fontsize=11)
    bottom.text(x2 + 0.4, 0.054, tr("fin de transition", "end of transition"), fontsize=11)
    bottom.annotate("", (x2, 0.075), (x1, 0.075), arrowprops=dict(
        arrowstyle="<|-|>", color="k", lw=1, shrinkA=0, shrinkB=0, mutation_scale=9))
    bottom.text(0.5 * (x1 + x2), 0.078, "transition", ha="center", fontsize=11)
    for xi, y in ((x1, 0.0445), (x2, 0.05)):
        i = np.argmin(abs(x - xi))
        fig.add_artist(ConnectionPatch(
            (xi, body[i]), (xi, 0), "data", "data", axesA=top, axesB=bottom,
            color=BLUE, lw=1.1, ls=(0, (6, 4))))
    return fig


def missile():
    """Missile of the exercise."""
    fig = plt.figure(figsize=(8.4 * CM, 4.3 * CM))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set(xlim=(0, 8.4), ylim=(0, 4.3))
    ax.axis("off")
    x0, x1, y, r = 2.1, 7.9, 2.45, 0.32
    t = np.linspace(0, 1, 40)
    nose = r * np.sqrt(1 - (1 - t) ** 2) * 0.35 + r * 0.65 * t
    xs = np.r_[x0 + 1.5 * t, x1, x1, (x0 + 1.5 * t)[::-1]]
    ys = np.r_[y + nose, y + r, y - r, (y - nose)[::-1]]
    ax.fill(xs, ys, facecolor="#D0D0D0", edgecolor="k", lw=1.4)
    for e in (1, -1):
        ax.fill([6.7, 7.4, 7.9, 7.9], [y + e * r, y + e * 1.05, y + e * 1.05, y + e * r],
                facecolor="#EFEFEF", edgecolor="k", lw=1.2)
    for dy in (-0.9, -0.3, 0.3, 0.9):
        ax.annotate("", (1.6, y + dy), (0.35, y + dy), arrowprops=dict(
            arrowstyle="-|>", color=BLUE, lw=1.2, shrinkA=0, shrinkB=0, mutation_scale=9))
    ax.text(0.95, y + 1.3, r"$M=4$", color=BLUE, fontsize=13, ha="center")
    ax.annotate("", (x1, 0.75), (x0, 0.75), arrowprops=dict(
        arrowstyle="<|-|>", color="k", lw=1, shrinkA=0, shrinkB=0, mutation_scale=9))
    for x in (x0, x1):
        ax.plot([x, x], [0.55, y - (0 if x == x0 else 1.05)], color="k", lw=0.7, ls="--")
    ax.text(0.5 * (x0 + x1), 0.35, r"$L=4\,m$", fontsize=13, ha="center", va="center")
    return fig


def sector():
    """Potential flow in the sector above a wedge: psi = r^n sin(n theta)."""
    fig = plt.figure(figsize=(9.6 * CM, 7.2 * CM))
    ax = fig.add_axes([0, 0, 1, 1])
    xm, xp, h = 4.6, 5.0, 5.4  # left, right and top edges
    ax.set(xlim=(-xm, xp), ylim=(-1.8, h))
    ax.axis("off")
    half = np.radians(32)
    alpha = np.pi - half
    n = np.pi / alpha
    X, Y = np.meshgrid(np.linspace(-xm, xp, 700), np.linspace(0, h, 500))
    theta = np.arctan2(Y, X) - half
    psi = np.where(theta >= 0, np.hypot(X, Y) ** n * np.sin(n * np.clip(theta, 0, None)), np.nan)
    ax.contour(X, Y, psi, levels=np.array([0.35, 1.1, 2.1, 3.3, 4.7]), colors="#8FB4D9",
               linewidths=1.2)
    c, s = np.cos(half), np.sin(half)
    l = xp / c
    ax.fill([0, xp, xp, 1.8 * c / s], [0, xp * s / c, -1.8, -1.8], color="#D0D0D0", lw=0)
    ax.plot([0, l * c], [0, l * s], color="k", lw=1.8)
    ax.plot([0, 1.8 * c / s], [0, -1.8], color="k", lw=1.8)
    ax.plot([-xm, xp], [0, 0], "k--", lw=0.9)

    def arrow(a, b, color="k", lw=1.2):
        ax.annotate("", b, a, arrowprops=dict(arrowstyle="-|>", color=color, lw=lw,
                                              shrinkA=0, shrinkB=0, mutation_scale=10))

    def arc(r, a0, a1, color):
        a = np.linspace(a0, a1, 80)
        ax.plot(r * np.cos(a), r * np.sin(a), color=color, lw=1.3)

    arc(1.0, half, np.pi, RED)
    ax.text(-0.42, 1.25, r"$\alpha$", color=RED, fontsize=16, ha="center", va="center")
    arc(1.5, 0, half, BLUE)
    ax.text(1.68, 0.42, r"$\frac{\pi\beta_H}{2}$", color=BLUE, fontsize=16, va="center")
    # point (r, theta)
    r, a = 3.3, half + np.radians(42)
    arrow((0, 0), (r * np.cos(a), r * np.sin(a)))
    ax.text(0.52 * r * np.cos(a) - 0.25, 0.62 * r * np.sin(a) + 0.1, r"$r$", fontsize=15,
            ha="right")
    arc(2.2, half, a, "k")
    am = half + np.radians(21)
    ax.text(2.5 * np.cos(am), 2.5 * np.sin(am), r"$\theta$", fontsize=15, ha="center", va="center")
    # velocity and abscissa along the wall
    p = lambda d, e: (d * c - e * s, d * s + e * c)
    arrow(p(3.0, 0.28), p(4.9, 0.28), RED, 1.6)
    ax.text(*p(3.95, 0.42), r"$u_e(x)$", color=RED, fontsize=14, rotation=32,
            rotation_mode="anchor", ha="center", va="bottom",
            bbox=dict(facecolor="w", edgecolor="none", pad=0.5))
    arrow(p(0.0, -0.3), p(4.9, -0.3))
    ax.text(*p(4.0, -0.42), r"$x$", fontsize=15, rotation=32, rotation_mode="anchor",
            ha="center", va="top")
    ax.text(-xm + 0.1, -0.15, r"$\psi=0$", fontsize=14, va="top")
    return fig


def temperature_profiles():
    """Laminar temperature profiles, Mach number and wall temperature."""
    wall = tr("T_p", "T_w")
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.4), sharey=True)
    shades = plt.cm.Blues(np.linspace(0.35, 1, 6))
    for mach, color in zip((0, 2, 4, 6, 8, 10), shades):
        y, t = temperature_profile(mach)
        axes[0].plot(t, y, color=color, label=f"$M_e = {mach}$")
    for ratio in (0.5, 0.75, 1, 1.25, 1.5):
        y, t = temperature_profile(10, ratio)
        axes[1].plot(t, y, color=BLUE if ratio < 1 else "k" if ratio == 1 else RED,
                     ls="-" if ratio in (0.5, 1, 1.5) else "--",
                     label=f"${wall}/T_f = {ratio}$".replace(".", tr("{,}", ".")))
    axes[0].set(ylim=(0, 1.1), ylabel=r"$y/\delta$")
    for ax, title in zip(axes, (tr("Paroi athermane", "Adiabatic wall"), "$M_e = 10$")):
        ax.set(xlabel="$T/T_e$", title=title)
        ax.legend()
    fig.tight_layout()
    return fig


def compressibility_function():
    """Friction ratio f_c against the Mach number."""
    wall = tr("T_p", "T_w")
    fig, ax = plt.subplots(figsize=(7, 4.4))
    machs = np.linspace(0, 10, 101)
    for ratio, color in ((0.1, BLUE), (1, "k"), (2, RED)):
        for te, style in ((300, "-"), (2000, "--")):
            label = f"${wall}/T_f = {ratio}$, $T_e = {te}$ K".replace("0.1", tr("0{,}1", "0.1"))
            ax.plot(machs, [friction_ratio(m, te, ratio) for m in machs], color=color,
                    ls=style, label=label)
    ax.set(xlabel="$M_e$", ylabel="$f_c$", ylim=(0.35, 1.2))
    ax.grid(alpha=0.3)
    ax.legend(fontsize=10, ncol=2, loc="lower left")
    fig.tight_layout()
    return fig


FIGURES = {
    "canal_turbulent": channel,
    "profil_moyen": mean_profile,
    "profil_uplus": wall_units,
    "decollement": separation,
    "bulbe": bubble,
    "falkner_skan": falkner_skan_profiles,
    "levy_lees": levy_lees_profiles,
    "diedres": wedges,
    "secteur_diedre": sector,
    "aspiration_soufflage": suction_blowing,
    "flux_transition": transition_heat_flux,
    "missile": missile,
    "profils_temperature": temperature_profiles,
    "fonction_compressibilite": compressibility_function,
}
