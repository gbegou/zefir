"""Course figures: head losses in pipes."""

import numpy as np
from matplotlib.patches import Arc, Circle, Polygon, Rectangle
from matplotlib.ticker import FuncFormatter, NullFormatter
from matplotlib.transforms import Affine2D
from scipy.optimize import brentq

from zefir.plotting import BLUE, GREEN, GREY, RED, arrow, decimal, figure_cm, sketch, tr, wall

COURSE = "pertes-de-charge"
STYLE = dict(font_size=12, axes_labelsize=14, savefig_dpi=200)

WATER = "#DCEBF7"


# ---------------------------------------------------------------------------
# Definitions
# ---------------------------------------------------------------------------
def transition():
    """Boundary layer that becomes turbulent."""
    fig, ax = sketch(16, 6)
    x0, x1, x2, x3, y0 = 2.2, 7.0, 9.4, 14.6, 1.6
    x = np.linspace(x0, x3, 400)
    laminar = 1.05 * np.sqrt((x - x0) / (x1 - x0))
    turbulent = 1.05 + 1.75 * np.clip((x - x1) / (x3 - x1), 0, 1) ** 0.9
    waves = 0.16 * np.sin(5.2 * (x - x1)) * np.clip((x - x1) / (x2 - x1), 0, 1)
    delta = np.where(x < x1, laminar, turbulent + waves)
    ax.fill_between(x, y0, y0 + delta, color=WATER)
    ax.plot(x, y0 + delta, color=BLUE, lw=1.6)
    wall(ax, x0, x3 + 0.4, y0)

    # Velocity profiles: uniform, laminar, turbulent
    def profile(px, height, shape, color):
        eta = np.linspace(0, 1, 60)
        ax.plot(px + 1.0 * shape(eta), y0 + height * eta, color=color, lw=1.8)
        ax.plot([px, px], [y0, y0 + height], color="k", lw=0.8)
        for e in np.linspace(0.12, 1, 6):
            arrow(ax, (px, y0 + height * e), (px + shape(e), y0 + height * e), color, ms=8)

    profile(0.7, 2.6, lambda eta: np.ones_like(eta) * 1.0, "k")
    ax.text(1.2, y0 + 2.8, r"$u_\infty$", ha="center", fontsize=14)
    i = np.searchsorted(x, 5.2)
    profile(5.2, delta[i], lambda eta: 1.5 * eta - 0.5 * eta**3, GREEN)
    i = np.searchsorted(x, 12.9)
    profile(12.9, delta[i], lambda eta: eta ** (1 / 7), RED)

    # Eddies of the turbulent part
    rng = np.random.default_rng(3)
    for px in np.arange(8.0, 12.6, 0.62):
        top = np.interp(px, x, delta)
        for py in np.arange(0.35, top - 0.25, 0.55):
            start = rng.uniform(0, 360)
            ax.add_patch(Arc((px + rng.uniform(-0.1, 0.1), y0 + py), 0.42, 0.42, theta1=start,
                             theta2=start + 260, color=BLUE, lw=1))
    for a, b, text, color in ((x0, x1, tr("laminaire", "laminar"), GREEN),
                              (x1, x2, tr("transition", "transition"), GREY),
                              (x2, x3, tr("turbulent", "turbulent"), RED)):
        arrow(ax, (a + 0.05, 1.05), (b - 0.05, 1.05), color, style="<|-|>")
        ax.text((a + b) / 2, 0.4, text, color=color, ha="center", fontsize=13)
    return fig


def hydraulic_diameter():
    """Sections of the table: wetted perimeter in red."""
    fig, ax = sketch(16, 4.6)
    base, line = 1.5, dict(ec=RED, lw=2.6)
    ax.add_patch(Circle((1.9, base + 1.2), 1.2, fc=WATER, **line))
    arrow(ax, (0.75, base + 1.2), (3.05, base + 1.2), style="<|-|>")
    ax.text(1.9, base + 1.35, "$D$", ha="center", fontsize=14)
    ax.add_patch(Rectangle((4.5, base), 2.1, 2.1, fc=WATER, **line))
    ax.text(5.55, base + 2.25, "$a$", ha="center", fontsize=14)
    ax.text(4.1, base + 0.95, "$a$", ha="center", fontsize=14)
    ax.add_patch(Rectangle((8.2, base), 3.1, 1.6, fc=WATER, **line))
    ax.text(9.75, base + 1.75, "$b$", ha="center", fontsize=14)
    ax.text(7.8, base + 0.7, "$a$", ha="center", fontsize=14)
    # Channel: the free surface does not count
    ax.add_patch(Rectangle((12.8, base), 2.7, 1.3, fc=WATER, ec="none"))
    ax.plot([12.8, 12.8, 15.5, 15.5], [base + 2.1, base, base, base + 2.1], "k", lw=1)
    ax.plot([12.8, 12.8, 15.5, 15.5], [base + 1.3, base, base, base + 1.3], color=RED, lw=2.6)
    ax.plot([12.8, 15.5], [base + 1.3] * 2, color=BLUE, lw=1.2)
    ax.text(14.15, base + 1.45, "$b$", ha="center", fontsize=14)
    ax.text(12.4, base + 0.5, "$a$", ha="center", fontsize=14)
    for x, text in ((1.9, "$D_h = D$"), (5.55, "$D_h = a$"), (9.75, r"$D_h = 2ab/(a+b)$"),
                    (14.1, r"$D_h = 4ab/(2a+b)$")):
        ax.text(x, 0.55, text, ha="center", fontsize=13)
    return fig


def loss_types():
    """Pipe with straight lengths (blue) and fittings (red)."""
    fig, ax = sketch(16, 6.4)
    pipe = dict(solid_capstyle="butt", zorder=2)

    def tube(points, color, width=13):
        ax.plot(*np.transpose(points), color="k", lw=width + 2.5, solid_joinstyle="round", **pipe)
        ax.plot(*np.transpose(points), color=color, lw=width, solid_joinstyle="round", **pipe)

    red, blue = "#F0B8B8", "#BFD7EE"
    tube([(0.6, 4.6), (4.9, 4.6)], blue)
    tube([(5.7, 3.8), (5.7, 2.2)], blue)
    tube([(6.5, 1.4), (10.8, 1.4)], blue)
    tube([(11.7, 1.4), (15.4, 1.4)], blue, 24)
    t = np.linspace(0, np.pi / 2, 30)
    tube(np.c_[4.9 + 0.8 * np.sin(t), 3.8 + 0.8 * np.cos(t)], red)
    tube(np.c_[6.5 - 0.8 * np.cos(t), 2.2 - 0.8 * np.sin(t)], red)
    # Widening: half widths of the two pipes, in cm (28.35 points)
    a, b = 13 / 2 / 28.35, 24 / 2 / 28.35
    ax.add_patch(Polygon([(10.8, 1.4 - a), (11.7, 1.4 - b), (11.7, 1.4 + b), (10.8, 1.4 + a)],
                         fc=red, ec="k", lw=1.2, zorder=3))
    # Valve
    x, h = 8.6, 0.42
    ax.add_patch(Polygon([(x - 0.55, 1.4 - h), (x - 0.55, 1.4 + h), (x + 0.55, 1.4 - h),
                          (x + 0.55, 1.4 + h)], fc=red, ec="k", lw=1.2, zorder=4))
    ax.plot([x, x], [1.4, 2.15], "k", lw=1.5, zorder=3)
    ax.plot([x - 0.35, x + 0.35], [2.15, 2.15], "k", lw=3)

    arrow(ax, (1.0, 4.6), (2.2, 4.6), "k", lw=1.8, ms=12)
    ax.text(6.3, 4.6, tr("coude", "bend"), color=RED, va="center")
    ax.text(x, 2.35, tr("vanne", "valve"), color=RED, ha="center")
    ax.text(11.25, 2.35, tr("élargissement", "widening"), color=RED, ha="center")
    ax.text(2.7, 5.3, tr("longueur de tuyau", "length of pipe"), color=BLUE, ha="center")
    ax.text(11.0, 5.3, r"$\Delta H = $", fontsize=17, ha="right")
    ax.text(11.1, 5.3, r"$\Delta H_r$", fontsize=17, color=BLUE)
    ax.text(12.3, 5.3, "$+$", fontsize=17)
    ax.text(12.8, 5.3, r"$\Delta H_s$", fontsize=17, color=RED)
    ax.text(11.4, 4.6, tr("régulières", "major"), color=BLUE, ha="center")
    ax.text(13.3, 4.6, tr("singulières", "minor"), color=RED, ha="center")
    return fig


def roughness():
    fig, ax = sketch(13, 4)
    rng = np.random.default_rng(8)
    spacing, height, base = 1.15, 1.2, 0.9
    x, y = [0.6], [base]
    peaks = []
    for i in range(9):  # irregular teeth
        peak = (0.6 + (i + 0.5 + rng.uniform(-0.12, 0.12)) * spacing,
                base + height * rng.uniform(0.75, 1.25))
        peaks.append(peak)
        x += [peak[0], 0.6 + (i + 1) * spacing]
        y += [peak[1], base + rng.uniform(0, 0.2)]
    ax.fill_between(x, 0.35, y, color="#E3E3E3")
    ax.plot(x, y, "k", lw=1.6)
    mean = np.mean([p[1] for p in peaks])
    right = 0.6 + 9 * spacing
    for level in (base, mean):
        ax.plot([0.6, right + 0.9], [level, level], "--", color=GREY, lw=1)
    arrow(ax, (right + 0.6, base), (right + 0.6, mean), RED, lw=1.6, style="<|-|>")
    ax.text(right + 0.75, (base + mean) / 2, r"$\varepsilon$", color=RED, fontsize=18, va="center")
    a, b = peaks[3], peaks[4]
    for p in (a, b):
        ax.plot([p[0]] * 2, [p[1] + 0.05, 3.1], color=BLUE, lw=0.8)
    arrow(ax, (a[0], 2.95), (b[0], 2.95), BLUE, lw=1.6, style="<|-|>")
    ax.text((a[0] + b[0]) / 2, 3.15, "$e$", color=BLUE, fontsize=17, ha="center")
    arrow(ax, (0.8, 3.1), (2.6, 3.1), GREEN, lw=1.8, ms=12)
    ax.text(1.6, 3.3, r"$\langle v \rangle$", color=GREEN, fontsize=14, ha="center")
    return fig


# ---------------------------------------------------------------------------
# Friction coefficient
# ---------------------------------------------------------------------------
def nikuradse():
    """Laws fitted by Nikuradse on his measurements. X = log10(v* k / nu)."""
    fig = figure_cm(15, 10)
    ax = fig.add_axes([0.11, 0.14, 0.76, 0.83])
    X = np.linspace(-1.5, 3.8, 1000)
    # 1 / sqrt(Lambda) - 2 log10(r / k)
    B = np.select([X < 0.437, X < 0.85, X < 1.15, X < 1.83],
                  [0.8 + 2 * X, 1.18 + 1.13 * X, 2.14, 2.81 - 0.588 * X], 1.74)
    for ratio, name in ((15, "15"), (30.6, "30.6"), (60, "60"), (126, "126"), (252, "252"),
                        (507, "507")):
        friction = (2 * np.log10(ratio) + B) ** -2.0
        reynolds = 2 * ratio * 10**X * np.sqrt(8 / friction)
        # The laws hold for a developed turbulent flow only
        keep = (reynolds > 5000) & (reynolds < 1e6)
        line = np.log10(100 * friction[keep])
        ax.plot(np.log10(reynolds[keep]), line, color=BLUE, lw=1.8)
        ax.text(6.03, line[-1], decimal(name), color=BLUE, va="center")
    ax.text(6.03, 0.92, "$r/k$", color=BLUE, fontsize=14, va="center")
    re = np.array([500, 2300])
    ax.plot(np.log10(re), np.log10(6400 / re), color=GREEN, lw=1.8)
    ax.text(2.98, 0.86, r"$\Lambda = 64/Re$", color=GREEN, fontsize=13)
    re = np.array([3000, 2e5])
    ax.plot(np.log10(re), np.log10(31.64 / re**0.25), "--", color=RED, lw=1.5)
    ax.text(4.3, 0.24, tr("$\\Lambda = 0{,}316\\,Re^{-1/4}$", "$\\Lambda = 0.316\\,Re^{-1/4}$"), color=RED, fontsize=13, ha="center")
    ax.set(xlim=(2.6, 6), ylim=(0.2, 1.1), xlabel=r"$\log Re$", ylabel=r"$\log(100\,\Lambda)$")
    ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: decimal(f"{v:.1f}")))
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: decimal(f"{v:.1f}")))
    ax.grid(alpha=0.35)
    return fig


def regimes():
    """The three regimes, in logarithmic scales (sketch)."""
    fig, ax = sketch(16, 8.6)
    x0, y0, top = 1.0, 1.8, 8.0
    zones = ((x0, 5.0, GREEN, tr("Régime laminaire", "Laminar regime")),
             (5.8, 10.6, RED, tr("Régime turbulent\nlisse", "Smooth turbulent\nregime")),
             (11.8, 15.4, BLUE, tr("Régime turbulent\nrugueux", "Rough turbulent\nregime")))
    for a, b, color, name in zones:
        ax.fill_between([a, b], y0, top - 0.3, color=color, alpha=0.1, lw=0)
        ax.text((a + b) / 2, y0 + 0.75, name, color=color, ha="center", va="center", fontsize=13)
        for x in (a, b):
            if x0 < x < 15:
                ax.plot([x, x], [y0, top - 0.3], "--", color=GREY, lw=0.9)
    arrow(ax, (x0, y0), (15.8, y0), "k", lw=1.3, ms=12)
    arrow(ax, (x0, y0), (x0, top + 0.3), "k", lw=1.3, ms=12)
    ax.text(15.9, y0 - 0.55, r"$\log Re$", fontsize=14, ha="right")
    ax.text(x0 - 0.1, top + 0.1, r"$\log\Lambda$", fontsize=14, ha="right", va="center", rotation=90)

    def step(a, ya, b, yb):  # smooth passage from one line to the next
        s = np.linspace(0, 1, 40)
        return a + (b - a) * s, ya + (yb - ya) * s**2 * (3 - 2 * s)

    # Slopes -1, -1/4 and 0 in the axes of the sketch
    ya, yb = 7.5, 7.5 - 0.85 * (5.0 - x0)
    yc = 5.7
    yd = yc - 0.85 / 4 * (10.6 - 5.8)
    ye = 5.25
    for xs, ys in (([x0, 5.0], [ya, yb]), step(5.0, yb, 5.8, yc), ([5.8, 10.6], [yc, yd]),
                   step(10.6, yd, 11.8, ye), ([11.8, 15.4], [ye, ye])):
        ax.plot(xs, ys, "k", lw=2)
    ax.text(2.5, 3.85, tr("Hagen-Poiseuille\npente $-1$", "Hagen-Poiseuille\nslope $-1$"), ha="center")
    ax.text(8.2, 5.75, tr("Blasius\npente $-1/4$", "Blasius\nslope $-1/4$"), ha="center")
    ax.text(13.6, 5.6, tr("pente $0$", "slope $0$"), ha="center")
    ax.text(5.4, 7.75, tr("transition\nlaminaire/turbulent", "laminar/turbulent\ntransition"),
            ha="center", va="bottom", fontsize=10, color=GREY)
    ax.text(11.2, 7.75, tr("transition\nlisse/rugueux", "smooth/rough\ntransition"),
            ha="center", va="bottom", fontsize=10, color=GREY)
    for a, b, text in ((x0, 10.6, tr("hydrauliquement lisse", "hydraulically smooth")),
                       (11.8, 15.4, tr("hydrauliquement rugueux", "hydraulically rough"))):
        arrow(ax, (a, 0.95), (b, 0.95), GREY, style="<|-|>")
        ax.text((a + b) / 2, 0.35, text, ha="center", color=GREY)
    return fig


def colebrook(reynolds, roughness):
    """Friction coefficient of Colebrook-White, for a relative roughness."""
    def equation(s):  # s = 1 / sqrt(Lambda)
        return s + 2 * np.log10(roughness / 3.71 + 2.51 * s / reynolds)
    return brentq(equation, 1, 20) ** -2


def moody():
    fig = figure_cm(19, 13)
    ax = fig.add_axes([0.1, 0.12, 0.78, 0.85])
    re = np.logspace(np.log10(4000), 8, 200)
    names = {0.05: "0.05", 0.04: "0.04", 0.03: "0.03", 0.02: "0.02", 0.015: "0.015", 0.01: "0.01",
             5e-3: "0.005", 2e-3: "0.002", 1e-3: "0.001", 5e-4: r"$5\times10^{-4}$",
             2e-4: r"$2\times10^{-4}$", 1e-4: "$10^{-4}$", 5e-5: r"$5\times10^{-5}$",
             1e-5: "$10^{-5}$", 5e-6: r"$5\times10^{-6}$", 1e-6: "$10^{-6}$"}
    for rough, name in names.items():
        friction = [colebrook(r, rough) for r in re]
        ax.plot(re, friction, color=BLUE, lw=1.3)
        ax.text(1.12e8, friction[-1], decimal(name), va="center", fontsize=10)
    ax.text(1.3e8, 0.086, r"$\varepsilon/D$", fontsize=15, ha="left")
    ax.plot(re, [colebrook(r, 0) for r in re], color=RED, lw=1.6)
    ax.annotate(tr("tuyau lisse", "smooth pipe"), (6e6, colebrook(6e6, 0)), (9e5, 0.0082), color=RED,
                arrowprops=dict(arrowstyle="-|>", color=RED), fontsize=12, va="center")
    laminar = np.array([500, 2300])
    ax.plot(laminar, 64 / laminar, color=GREEN, lw=1.8)
    ax.text(560, 0.021, tr("laminaire\n$\\Lambda = 64/Re$", "laminar\n$\\Lambda = 64/Re$"), color=GREEN,
            fontsize=12, va="center")
    ax.axvspan(2300, 4000, color=GREY, alpha=0.25, lw=0)
    ax.text(3030, 0.0105, tr("zone transitoire", "transition zone"), rotation=90, ha="center",
            va="center", color=GREY)

    # Fully rough: Lambda no longer depends on Re, from Re sqrt(Lambda) eps/D = 200
    rough = np.logspace(-6, np.log10(0.05), 200)
    limit = (2 * np.log10(3.71 / rough)) ** -2
    ax.plot(200 / (rough * np.sqrt(limit)), limit, "--", color="k", lw=1.3)
    ax.text(1.5e6, 0.052, tr("turbulence complète\n($\\Lambda$ indépendant de $Re$)",
                             "complete turbulence\n($\\Lambda$ independent of $Re$)"),
            ha="center", va="center", fontsize=12, bbox=dict(fc="white", ec="none", pad=2))
    ax.set(xscale="log", yscale="log", xlim=(500, 1e8), ylim=(0.0055, 0.1), xlabel="$Re$",
           ylabel=r"$\Lambda$", yticks=[0.006, 0.008, 0.01, 0.015, 0.02, 0.03, 0.04, 0.05, 0.06, 0.08, 0.1])
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: decimal(f"{v:g}")))
    ax.yaxis.set_minor_formatter(NullFormatter())
    ax.grid(which="both", alpha=0.3, lw=0.6)
    return fig


# ---------------------------------------------------------------------------
# Numerical solution of f(x) = 0
# ---------------------------------------------------------------------------
def function(x):
    return 0.32 * (x**2 + 0.5 * x - 3)


def slope(x):
    return 0.32 * (2 * x + 0.5)


def root_axes():
    fig, ax = sketch(13, 7.6)
    ax.set(xlim=(0.6, 5.2), ylim=(-0.95, 8.6))
    x = np.linspace(0.8, 4.75, 200)
    ax.plot(x, function(x), color=RED, lw=2.2)
    arrow(ax, (0.6, 0), (5.15, 0), "k", lw=1.2, ms=12)
    arrow(ax, (0.7, -0.6), (0.7, 8.4), "k", lw=1.2, ms=12)
    ax.text(4.55, 8.0, "$f(x)$", color=RED, fontsize=15, ha="right")
    ax.text(5.1, 0.25, "$x$", fontsize=14)
    return fig, ax


def iterate(ax, x, name, shift=0.0):
    """Point of the curve above x, with the name of x under the axis."""
    ax.plot([x, x], [0, function(x)], ":", color="k", lw=1.2)
    ax.plot(x, function(x), "ko", ms=5, zorder=5)
    ax.plot(x, 0, "k|", ms=8)
    ax.text(x + shift, -0.65, name, ha="center", fontsize=14)


def newton():
    fig, ax = root_axes()
    x = 4.5
    for i in range(3):
        iterate(ax, x, f"$x_{i}$")
        following = x - function(x) / slope(x)
        ax.plot([following, x], [0, function(x)], color=BLUE, lw=1.5)
        x = following
    iterate(ax, x, "$x_3$", -0.06)
    ax.text(2.0, 5.6, "$y_0(x) = f(x_0) + f'(x_0)(x - x_0)$", color=BLUE, fontsize=13, ha="center")
    arrow(ax, (2.75, 5.35), (3.5, 4.35), BLUE)
    return fig


def secant():
    fig, ax = root_axes()
    old, x = 4.5, 3.75
    iterate(ax, old, "$x_0$")
    for i in range(1, 4):
        iterate(ax, x, f"$x_{i}$")
        ratio = (function(old) - function(x)) / (old - x)
        following = x - function(x) / ratio
        ax.plot([following, old], [0, function(old)], color=BLUE, lw=1.5)
        old, x = x, following
    ax.text(2.0, 5.6, tr("sécante entre $x_0$ et $x_1$", "secant between $x_0$ and $x_1$"), color=BLUE,
            fontsize=13, ha="center")
    arrow(ax, (2.75, 5.35), (3.45, 4.2), BLUE)
    return fig


# ---------------------------------------------------------------------------
# Local losses
# ---------------------------------------------------------------------------
def sudden_expansion():
    """Tilted pipe: everything is drawn horizontal, then turned."""
    fig, ax = sketch(14, 8)
    angle = -12
    turn = Affine2D().rotate_deg_around(6, 4, angle)

    def p(x, y):
        return turn.transform((x, y))

    def line(points, **kwargs):
        ax.plot(*np.transpose([p(*q) for q in points]), **kwargs)

    for side in (-1, 1):
        line([(1, 4 + side * 0.8), (4.3, 4 + side * 0.8), (4.3, 4 + side * 2.3), (11, 4 + side * 2.3)],
             color="k", lw=2)
        # Dead fluid: corner behind the step
        x = np.linspace(4.3, 8.2, 60)
        edge = 0.8 + 1.5 * ((x - 4.3) / 3.9) ** 2
        corner = [(4.3, 4 + side * 2.3)] + [(a, 4 + side * b) for a, b in zip(x, edge)]
        ax.add_patch(Polygon([p(*q) for q in corner], fc="#E3E3E3", ec=GREY, ls="--"))
        ax.text(*p(5.35, 4 + side * 1.8), tr("fluide mort", "dead fluid"), rotation=angle, ha="center",
                va="center", fontsize=10.5)
        # Streamlines
        x = np.linspace(2.9, 9.4, 80)
        s = np.clip((x - 4.3) / 4.2, 0, 1)
        for r in (0.25, 0.6):
            y = 4 + side * r * (1 + 1.75 * s**2 * (3 - 2 * s))
            line(list(zip(x, y)), color=BLUE, lw=1.3)
            arrow(ax, p(x[-2], y[-2]), p(x[-1] + 0.1, y[-1]), BLUE, ms=11)
    line([(1.4, 3.2), (1.4, 4.8)], color=RED, ls="--", lw=1.8)
    line([(10.4, 1.7), (10.4, 6.3)], color=RED, ls="--", lw=1.8)
    arrow(ax, p(1.4, 4), p(2.7, 4), GREEN, lw=2.2, ms=12)
    arrow(ax, p(10.4, 4), p(11.4, 4), GREEN, lw=2.2, ms=12)
    for q, text, color in (((0.9, 3.9), "$S_1$", RED), ((2.2, 4.25), r"$\vec{v}_1$", GREEN),
                           ((10.0, 5.1), "$S_2$", RED), ((11.3, 4.4), r"$\vec{v}_2$", GREEN)):
        ax.text(*p(*q), text, color=color, fontsize=14, ha="center")
    # Slope and gravity
    ax.plot([1.0, 3.4], [1.0, 1.0], color=GREY, lw=1)
    end = 2.4 * np.array([np.cos(np.radians(angle)), np.sin(np.radians(angle))])
    ax.plot([1.0, 1.0 + end[0]], [1.0, 1.0 + end[1]], color="k", lw=1)
    ax.add_patch(Arc((1, 1), 3, 3, theta1=angle, theta2=0, color="k"))
    ax.text(2.65, 0.76, r"$\alpha$", fontsize=13, va="center")
    arrow(ax, (12.9, 7.4), (12.9, 6.2), "k", lw=1.8, ms=12)
    ax.text(13.1, 6.7, r"$\vec{g}$", fontsize=15)
    return fig


def sudden_contraction():
    fig, ax = sketch(14, 5.4)
    axis = 2.7
    for side in (-1, 1):
        ax.plot([0.8, 6, 6, 13], axis + side * np.array([2.1, 2.1, 1.0, 1.0]), "k", lw=2)
        # Edge of the jet: narrowest at x = 7.3, back to the wall at x = 10
        x = np.linspace(6, 10, 100)
        edge = np.where(x < 7.3, 0.62 + 0.38 * ((7.3 - x) / 1.3) ** 2,
                        0.62 + 0.38 * (1 - np.cos(np.pi * (x - 7.3) / 2.7)) / 2)
        ax.fill_between(x, axis + side * edge, axis + side, color="#E3E3E3")
        ax.plot(x, axis + side * edge, "--", color=GREY, lw=1.2)
        # Streamlines, at constant fractions of the section
        for part in (0.35, 0.75):
            xs = np.linspace(1.9, 11, 200)
            s = np.clip((xs - 3.2) / 2.8, 0, 1)
            half = np.where(xs < 6, 2.1 - 1.1 * s**3, np.interp(xs, x, edge, right=1.0))
            ax.plot(xs, axis + side * part * half, color=BLUE, lw=1.2)
            arrow(ax, (10.9, axis + side * part), (11.1, axis + side * part), BLUE, ms=11)
    for x, half, name, color in ((1.4, 2.1, "$S_1$", RED), (7.3, 0.62, r"$\sigma$", RED),
                                 (12.2, 1.0, "$S_2$", RED)):
        ax.plot([x, x], [axis - half, axis + half], "--", color=color, lw=1.8)
        ax.text(x, axis + max(half, 1.0) + 0.2, name, color=color, ha="center", fontsize=15)
    for x, length, name in ((1.4, 0.9, r"$\vec{v}_1$"), (7.3, 1.9, r"$\vec{v}$"),
                            (12.2, 1.3, r"$\vec{v}_2$")):
        arrow(ax, (x, axis), (x + length, axis), GREEN, lw=2.2, ms=12, z=5)
        ax.text(x + length + 0.1, axis + 0.08, name, color=GREEN, fontsize=14, zorder=5,
                bbox=dict(fc="white", ec="none", pad=0.5, alpha=0.8))
    ax.set_xlim(0.4, 14.2)
    return fig


def diffuser():
    fig, ax = sketch(13, 5.4)
    axis, a, b = 2.7, 0.8, 2.1
    for side in (-1, 1):
        ax.plot([0.8, 4, 8, 12], axis + side * np.array([a, a, b, b]), "k", lw=2)
        ax.plot([4, 6.4], [axis + side * a, axis + side * a], ":", color=GREY, lw=1)
        for part in (0.4, 0.75):
            ax.plot([2.8, 4, 8, 9.6], axis + side * part * np.array([a, a, b, b]), color=BLUE, lw=1.1)
            arrow(ax, (9.5, axis + side * part * b), (9.8, axis + side * part * b), BLUE, ms=11)
    # The walls meet at the apex: 2 theta is the angle between them
    apex = 4 - a * 4 / (b - a)
    half = np.degrees(np.arctan((b - a) / 4))
    for side in (-1, 1):
        ax.plot([apex, 4], [axis, axis + side * a], ":", color=GREY, lw=1)
    ax.add_patch(Arc((apex, axis), 9, 9, theta1=-half, theta2=half, color=RED, lw=1.6))
    ax.text(apex + 4.65, axis - 0.12, r"$2\theta$", color=RED, fontsize=15)
    for x, height, name, vector in ((1.3, a, "$S_1$", r"$\vec{v}_1$"), (11.2, b, "$S_2$", r"$\vec{v}_2$")):
        ax.plot([x, x], [axis - height, axis + height], "--", color=RED, lw=1.8)
        ax.text(x, axis + height + 0.18, name, color=RED, ha="center", fontsize=15)
        arrow(ax, (x, axis), (x + (1.1 if x < 5 else 0.6), axis), GREEN, lw=2.2, ms=12)
        ax.text(x + 0.25, axis + 0.15, vector, color=GREEN, fontsize=14)
    ax.set_ylim(0.2, 5.6)
    return fig


def orifice():
    fig, ax = sketch(15, 5.2)
    axis, height = 2.5, 1.9
    for side in (-1, 1):
        ax.plot([0.8, 14.2], [axis + side * height] * 2, "k", lw=2)
        # Plate, bevelled on the downstream side
        ax.add_patch(Polygon([(5.6, axis + side * height), (5.6, axis + side * 0.8),
                              (5.95, axis + side * 1.05), (5.95, axis + side * height)],
                             fc="#C8C8C8", ec="k", lw=1.2, zorder=4))
        x = np.linspace(2.9, 11.6, 300)
        before = 0.8 + 0.95 * np.clip((5.6 - x) / 2.7, 0, 1) ** 1.6
        after = np.where(x < 6.9, 0.52 + 0.28 * ((6.9 - x) / 1.3) ** 2,
                         0.52 + 1.23 * (1 - np.cos(np.pi * np.clip((x - 6.9) / 4.2, 0, 1))) / 2)
        half = np.where(x < 5.6, before, after)
        for part in (0.7, 1.0):
            ax.plot(x, axis + side * part * half, color=BLUE, lw=1.3)
            end = axis + side * part * half[-1]
            arrow(ax, (x[-1] - 0.1, end), (x[-1] + 0.15, end), BLUE, ms=11)
    for x, half, name in ((5.6, 0.8, "$s$"), (6.9, 0.52, r"$\sigma$")):
        arrow(ax, (x, axis - half), (x, axis + half), RED, lw=1.5, style="<|-|>", z=5)
        ax.text(x - 0.15, axis, name, color=RED, ha="right", va="center", fontsize=15, zorder=5,
                bbox=dict(fc="white", ec="none", pad=1))
    for x, length, name in ((1.5, 0.9, r"$\vec{v}_1$"), (6.9, 1.9, r"$\vec{v}$"),
                            (12.3, 0.9, r"$\vec{v}_2 = \vec{v}_1$")):
        arrow(ax, (x, axis), (x + length, axis), GREEN, lw=2.2, ms=12, z=5)
        ax.text(x + length / 2, axis + (0.2 if x != 6.9 else 0.12), name, color=GREEN, fontsize=14,
                ha="center" if x < 10 else "left", zorder=5)
        if x != 6.9:
            ax.plot([x, x], [axis - height, axis + height], "--", color=RED, lw=1.5)
    return fig


def bends():
    fig, ax = sketch(17, 6.4)

    def turned(points, angle, centre):
        c, s = np.cos(np.radians(angle)), np.sin(np.radians(angle))
        return np.asarray(points) @ [[c, s], [-s, c]] + centre

    # 1. Progressive curvature: circle arcs of centre (3, 4.7)
    centre, R, half, angle = np.array([2.6, 4.9]), 2.0, 0.55, 60
    t = np.radians(np.linspace(-90, angle - 90, 50))
    for r, style in ((R - half, "k-"), (R, "k-."), (R + half, "k-")):
        arc = centre + r * np.c_[np.cos(t), np.sin(t)]
        direction = np.array([np.cos(np.radians(angle)), np.sin(np.radians(angle))])
        points = np.vstack([[0.5, arc[0, 1]], arc, arc[-1] + 1.3 * direction])
        ax.plot(*points.T, style, lw=0.9 if r == R else 2)
    for a in (t[0], t[-1]):
        ax.plot(*np.transpose([centre, centre + (R + half) * np.array([np.cos(a), np.sin(a)])]),
                ":", color=RED, lw=1.2)
    ax.add_patch(Arc(centre, 1.4, 1.4, theta1=-90, theta2=angle - 90, color=RED, lw=1.4))
    ax.text(centre[0] + 0.3, centre[1] - 1.15, r"$\theta$", color=RED, fontsize=14)
    ax.text(centre[0] - 0.15, centre[1] - 0.95, "$R_0$", color=RED, fontsize=14, ha="right")
    arrow(ax, (0.55, centre[1] - R), (1.5, centre[1] - R), GREEN, lw=2, ms=12)
    ax.text(0.6, centre[1] - R + 0.13, r"$\vec{v}_1$", color=GREEN, fontsize=13)
    ax.annotate("", (1.9, centre[1] - R + half), (1.9, centre[1] - R - half),
                arrowprops=dict(arrowstyle="<|-|>", shrinkA=0, shrinkB=0, mutation_scale=8))
    ax.text(2.0, centre[1] - R - 0.42, "$D$", fontsize=12)

    # 2. Sharp angle
    angle, corner = 35, np.array([8.6, 2.9])
    shift = 0.55 * np.tan(np.radians(angle / 2))
    direction = np.array([np.cos(np.radians(angle)), np.sin(np.radians(angle))])
    normal = np.array([-direction[1], direction[0]])
    for side, style in ((-0.55, "k-"), (0, "k-."), (0.55, "k-")):
        knee = corner + [-side / 0.55 * shift, side]
        points = [[6.4, corner[1] + side], knee, corner + 2.6 * direction + side * normal]
        ax.plot(*np.transpose(points), style, lw=2 if side else 0.9)
    ax.plot([corner[0], corner[0] + 1.9], [corner[1]] * 2, ":", color=RED, lw=1.2)
    ax.add_patch(Arc(corner, 2.6, 2.6, theta1=0, theta2=angle, color=RED, lw=1.4))
    ax.text(corner[0] + 1.42, corner[1] + 0.27, r"$\theta$", color=RED, fontsize=14)
    arrow(ax, (6.5, corner[1]), (7.6, corner[1]), GREEN, lw=2, ms=12)

    # 3. Right angle with guide vanes
    x, y, w = 14.6, 2.35, 1.3
    ax.plot([12.2, x + w, x + w], [y, y, 5.6], "k", lw=2)
    ax.plot([12.2, x, x], [y + w, y + w, 5.6], "k", lw=2)
    for k in (0.2, 0.4, 0.6, 0.8):
        corner = np.array([x + w * k, y + w * (1 - k)])
        t = np.radians(np.linspace(-90, 0, 30))
        vane = corner + 0.42 * (np.c_[np.cos(t), np.sin(t)] + [-0.75, 0.75])
        ax.plot(*vane.T, color=BLUE, lw=2.4)
    arrow(ax, (12.3, y + w / 2), (13.4, y + w / 2), GREEN, lw=2, ms=12)
    arrow(ax, (x + w / 2, 4.4), (x + w / 2, 5.5), GREEN, lw=2, ms=12)

    for px, text in ((2.9, tr("Courbure progressive", "Progressive curvature")),
                     (8.6, tr("Angle vif", "Sharp angle")),
                     (14.3, tr("Angle droit avec directrices", "Right angle with guide vanes"))):
        ax.text(px, 0.8, text, ha="center", fontsize=13)
    return fig


FIGURES = {
    "transition_turbulence": transition,
    "diametre_hydraulique": hydraulic_diameter,
    "pertes_types": loss_types,
    "rugosite": roughness,
    "nikuradse": nikuradse,
    "regimes_frottement": regimes,
    "moody": moody,
    "newton_raphson": newton,
    "secante": secant,
    "elargissement_brusque": sudden_expansion,
    "retrecissement_brusque": sudden_contraction,
    "diffuseur": diffuser,
    "diaphragme": orifice,
    "coudes": bends,
}
