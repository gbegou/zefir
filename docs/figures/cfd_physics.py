"""Course figures: steps of a computation, wall law, equilibrium air, normals."""

import numpy as np

from zefir.boundary_layer import KAPPA
from zefir.compressible import equilibrium_air
from zefir.mesh import geometric
from zefir.plotting import BLUE, GREEN, RED, canvas_cm, figure_cm

COURSE = "cfd"
STYLE = dict(font_size=9)


# ---------------------------------------------------------------------------
# Geometry, mesh and pressure field of a Joukowski airfoil
# ---------------------------------------------------------------------------
B = 1.0
CENTRE = complex(-0.09, 0.06)
RADIUS = abs(B - CENTRE)
INCIDENCE = np.radians(6)
TURN = np.linspace(0, 2 * np.pi, 400)


def joukowski(z):
    return z + B**2 / z


def blank(width, height, span):
    """Axes centred on the airfoil, y down, ``span`` = (left, right, bottom)."""
    fig, ax = canvas_cm(width, height)
    left, right, bottom = span
    ax.set(xlim=(left, right), ylim=(bottom * height / width, -bottom * height / width))
    ax.set_aspect("equal")
    return fig, ax


def draw_airfoil(ax, color, lw):
    body = joukowski(CENTRE + RADIUS * np.exp(1j * TURN))
    ax.fill(body.real, -body.imag, fc=color, ec="k", lw=lw)


def geometry():
    fig, ax = blank(3.6, 2.7, (-3.0, 3.0, 3.0))
    draw_airfoil(ax, "#9AA7B5", 0.8)
    return fig


def mesh():
    fig, ax = blank(4.1, 3.2, (-3.4, 3.8, 3.6))
    r = RADIUS * (1 + 3.2 * geometric(16, 1.22))
    lines = [CENTRE + radius * np.exp(1j * TURN) for radius in r]
    lines += [CENTRE + r * np.exp(1j * angle) for angle in np.linspace(0, 2 * np.pi, 73)]
    for line in lines:
        z = joukowski(line)
        ax.plot(z.real, -z.imag, c="k", lw=0.25)
    draw_airfoil(ax, "w", 0.5)
    return fig


def pressure_field():
    fig, ax = blank(4.1, 3.2, (-3.2, 3.6, 3.4))
    ratio = 3.2 / 4.1
    x, y = np.meshgrid(np.linspace(-3.2, 3.6, 500),
                       np.linspace(-3.4 * ratio, 3.4 * ratio, int(500 * ratio)))
    z = x + 1j * y
    root = np.sqrt(z * z - 4 * B**2 + 0j)
    first, second = (z + root) / 2, (z - root) / 2
    circle = np.where(abs(first - CENTRE) >= abs(second - CENTRE), first, second)
    zeta = circle - CENTRE
    # Kutta condition at the trailing edge
    circulation = 4 * np.pi * RADIUS * np.sin(INCIDENCE + np.arcsin(CENTRE.imag / RADIUS))
    with np.errstate(divide="ignore", invalid="ignore"):
        w = (np.exp(-1j * INCIDENCE) - RADIUS**2 * np.exp(1j * INCIDENCE) / zeta**2
             + 1j * circulation / (2 * np.pi * zeta))
        cp = 1 - abs(w / (1 - B**2 / circle**2)) ** 2
    cp[abs(zeta) < 0.999 * RADIUS] = np.nan
    ax.contourf(x, -y, np.clip(cp, -2.2, 1), levels=np.linspace(-2.2, 1, 25), cmap="turbo_r")
    draw_airfoil(ax, "0.85", 0.5)
    return fig


# ---------------------------------------------------------------------------
# Wall law
# ---------------------------------------------------------------------------
def wall_law():
    """u+(y+): Spalding's law, viscous sublayer and log law (C = 5)."""
    fig = figure_cm(10.49, 9.73)
    ax = fig.add_axes([0.105, 0.2, 0.86, 0.77])
    constant = 5.0
    u = np.linspace(0, 26, 2000)
    ku = KAPPA * u
    spalding = u + np.exp(-KAPPA * constant) * (np.exp(ku) - 1 - ku - ku**2 / 2 - ku**3 / 6)
    y = np.logspace(-1, 3, 400)
    ax.semilogx(y, y, c=BLUE, lw=1.0)
    ax.semilogx(y, np.log(y) / KAPPA + constant, c=BLUE, lw=1.0)
    ax.semilogx(spalding, u, c=RED, lw=2.2)
    ax.set(xlim=(0.1, 1000), ylim=(0, 25))
    ax.grid(True, which="both", c="0.6", lw=0.3)
    ax.set_xlabel("$y^+$", labelpad=0)
    ax.set_ylabel("$U^+$", rotation=0, labelpad=8)
    ax.tick_params(labelsize=8, length=2)
    for text, point, place in (
        ("$U^+=y^+$", (17, 17), (1.6, 21)),
        ("loi log", (60, np.log(60) / KAPPA + constant - 0.3), (90, 8.5)),
    ):
        ax.annotate(text, xy=point, xytext=place, fontsize=9, bbox=dict(fc="w", ec="k", lw=0.5),
                    arrowprops=dict(arrowstyle="-|>", lw=0.8, color="k"))
    below = ax.get_xaxis_transform()
    for start, end, name in ((0.1, 5, "sous-couche visqueuse"), (5, 30, "zone tampon"),
                             (30, 200, "zone log"), (200, 1000, "zone externe")):
        ax.annotate("", xy=(start, -0.13), xytext=(end, -0.13), xycoords=below, textcoords=below,
                    annotation_clip=False, arrowprops=dict(
                        arrowstyle="<|-|>", lw=0.6, color="k", shrinkA=0, shrinkB=0,
                        mutation_scale=6))
        ax.text(np.sqrt(start * end), -0.142, name, transform=below, ha="center", va="top",
                fontsize=8)
    for limit in (5, 30, 200):
        ax.axvline(limit, c=GREEN, lw=1.2)
        ax.plot([limit, limit], [-0.15, 0], transform=below, c=GREEN, lw=1.2, clip_on=False)
    return fig


# ---------------------------------------------------------------------------
# Air at equilibrium
# ---------------------------------------------------------------------------
def mollier_diagram():
    """h-s diagram of air at chemical equilibrium."""
    atm = 101325.0
    fig = figure_cm(7.8, 10.3)
    ax = fig.add_axes([0.17, 0.1, 0.8, 0.87])
    temperatures = np.linspace(200, 9000, 177)
    for p in (1e-4, 1e-3, 1e-2, 1e-1, 1, 10, 100):
        air = equilibrium_air(temperatures, p * atm)
        ax.plot(air.s / 1e3, air.h / 1e6, c=BLUE, lw=0.8)
        ax.text(air.s[-1] / 1e3, air.h[-1] / 1e6 + 0.6, f"{p:g}".replace(".", ","), color=BLUE,
                fontsize=6, ha="center")
    pressures = np.logspace(-4, 2, 37) * atm
    for t in range(1000, 9001, 1000):
        air = equilibrium_air(float(t), pressures)
        ax.plot(air.s / 1e3, air.h / 1e6, c=RED, lw=0.6)
        ax.text(air.s[-1] / 1e3 - 0.15, air.h[-1] / 1e6 + 0.2, f"{t} K", color=RED, fontsize=6,
                va="center", ha="right")
    for y, name, color in ((0.97, "Isobares (atm)", BLUE), (0.935, "Isothermes", RED)):
        ax.text(0.03, y, name, color=color, fontsize=7, transform=ax.transAxes, va="top")
    ax.set(xlim=(5, 22.5), ylim=(0, 48))
    ax.set_xlabel("$s$ (kJ/kg/K)", fontsize=8)
    ax.set_ylabel("$h$ (MJ/kg)", fontsize=8)
    ax.tick_params(labelsize=7, length=2)
    ax.grid(True, c="0.8", lw=0.3)
    return fig


# ---------------------------------------------------------------------------
# Surface and normals
# ---------------------------------------------------------------------------
def surface_normals():
    """Curved surface and its unit normals."""
    fig = figure_cm(11.8, 8.4)
    ax = fig.add_axes([-0.12, -0.14, 1.24, 1.3], projection="3d")

    def height(x, y):
        return 0.55 * np.sin(1.6 * x) * np.cos(1.3 * y) + 0.15 * x

    x, y = np.meshgrid(*[np.linspace(-1, 1, 60)] * 2)
    ax.plot_surface(x, y, height(x, y), cmap="summer", rstride=3, cstride=3, edgecolor="0.25",
                    linewidth=0.25, alpha=0.95, shade=True)
    x, y = np.meshgrid(*[np.linspace(-0.92, 0.92, 7)] * 2)
    normal = np.stack([-0.55 * 1.6 * np.cos(1.6 * x) * np.cos(1.3 * y) - 0.15,
                       0.55 * 1.3 * np.sin(1.6 * x) * np.sin(1.3 * y), np.ones_like(x)])
    normal /= np.linalg.norm(normal, axis=0)
    ax.quiver(x, y, height(x, y), *normal, length=0.24, color="k", linewidth=0.7,
              arrow_length_ratio=0.3)
    ax.set_box_aspect((1, 1, 0.75))
    ax.view_init(elev=48, azim=-52)
    ax.set_axis_off()
    ax.set_zlim(-0.8, 1.0)
    return fig


FIGURES = {
    "intro_geometrie": geometry,
    "intro_maillage": mesh,
    "intro_champ": pressure_field,
    "loi_paroi": wall_law,
    "mollier_air": mollier_diagram,
    "surface_normales": surface_normals,
}
