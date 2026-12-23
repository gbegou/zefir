"""Course figures: kinematics (streamlines, elementary potential flows, cylinder)."""

import numpy as np
from matplotlib.patches import Circle, Ellipse
from scipy.integrate import solve_ivp

from zefir.plotting import BLUE, GREEN, GREY, RED, arrow, figure_cm, sketch, tr

COURSE = "cinematique"
STYLE = dict(font_size=12, axes_labelsize=13, legend_fontsize=11, savefig_dpi=200)

BODY = "#FFF3C4"  # inside of the cylinders and of the other bodies


def dot(ax, point, color=RED, size=6):
    ax.plot(*point, "o", color=color, ms=size, zorder=5)


# ---------------------------------------------------------------------------
# Streamlines, trajectories, streaklines
# ---------------------------------------------------------------------------
def curve(x):
    """Curve used by the sketches, and its slope."""
    return 1.5 + 1.3 * np.sin(0.42 * x - 0.3), 1.3 * 0.42 * np.cos(0.42 * x - 0.3)


def velocity(ax, x, length, color, text, dx=0.0, dy=0.35):
    """Point of the curve at x, with its tangent velocity vector."""
    y, slope = curve(x)
    tangent = np.array([1, slope]) / np.hypot(1, slope)
    end = np.array([x, y]) + length * tangent
    arrow(ax, (x, y), end, color, lw=2, ms=12)
    dot(ax, (x, y))
    ax.text(end[0] + dx, end[1] + dy, text, color=color, ha="center", fontsize=14)


def streamline():
    fig, ax = sketch(12, 4.6)
    x = np.linspace(0.6, 11.4, 200)
    ax.plot(x, curve(x)[0], color=BLUE, lw=2)
    velocity(ax, 2.0, 2.6, GREEN, r"$\vec{v}(M,t)$")
    velocity(ax, 6.6, 2.3, GREEN, r"$\vec{v}(N,t)$", dx=0.7, dy=0.1)
    ax.text(2.0, curve(2.0)[0] - 0.65, "$M$", ha="center", fontsize=14)
    ax.text(6.5, curve(6.6)[0] - 0.7, "$N$", ha="center", fontsize=14)
    # Small displacement along the line
    a, b = 3.6, 4.7
    arrow(ax, (a, curve(a)[0]), (b, curve(b)[0]), RED, lw=2.2, ms=11, z=4)
    ax.text(4.3, curve(4.2)[0] - 0.75, r"$\mathrm{d}\vec{l}$", color=RED, ha="center", fontsize=14)
    ax.text(4.0, 0.6, tr("ligne de courant à l'instant $t$", "streamline at time $t$"),
            color=BLUE, ha="center")
    return fig


def stream_tube():
    fig, ax = sketch(13, 5)
    x = np.linspace(2.2, 11, 100)
    s = (x - x[0]) / (x[-1] - x[0])
    middle = 2.4 + 0.5 * np.sin(2.2 * s)
    radius = 1.55 - 1.05 * s**2 * (3 - 2 * s)
    # Each line starts from one point of the contour, at the angle a
    for a in np.radians(np.arange(0, 360, 30)):
        front = np.cos(a) <= 0.01 or abs(np.sin(a)) > 0.99
        ax.plot(x + 0.32 * radius * np.cos(a), middle + radius * np.sin(a), color=BLUE,
                lw=1.5 if front else 0.8, ls="-" if front else "--", zorder=3)
    for i, color in ((0, GREEN), (-1, GREEN)):
        ax.add_patch(Ellipse((x[i], middle[i]), 0.64 * radius[i], 2 * radius[i],
                             fc="#DDF3E4" if i else "none", ec=color, lw=2, zorder=4))
    top = middle + radius
    i = 30
    slope = (top[i + 1] - top[i]) / (x[i + 1] - x[i])
    arrow(ax, (x[i], top[i]), (x[i] + 1.8, top[i] + 1.8 * slope), RED, lw=2, ms=12, z=5)
    ax.text(x[i] + 1.5, top[i] + 0.35, r"$\vec{v}$", color=RED, fontsize=15)
    ax.text(0.2, 4.3, tr("contour $\\mathcal{C}$", "contour $\\mathcal{C}$"), color=GREEN)
    arrow(ax, (1.0, 4.15), (1.75, 3.35), GREEN)
    ax.text(8.2, 0.55, tr("lignes de courant", "streamlines"), color=BLUE, ha="center")
    arrow(ax, (7.6, 0.95), (6.9, middle[53] - radius[53] - 0.05), BLUE)
    return fig


def trajectory():
    fig, ax = sketch(12, 4.6)
    x = np.linspace(0.6, 11.4, 200)
    ax.plot(x, curve(x)[0], color=RED, lw=2)
    velocity(ax, 2.0, 2.4, GREEN, r"$\vec{v}(M,t_1)$")
    velocity(ax, 7.6, 1.9, GREEN, r"$\vec{v}(M,t_2)$", dx=0.9, dy=0.1)
    ax.text(2.2, curve(2.0)[0] - 0.7, tr("$M$ à $t_1$", "$M$ at $t_1$"), ha="center")
    ax.text(7.2, curve(7.6)[0] - 0.75, tr("$M$ à $t_2$", "$M$ at $t_2$"), ha="center")
    ax.text(4.0, 0.6, tr("trajectoire de la particule $M$", "path of the particle $M$"),
            color=RED, ha="center")
    return fig


# Unsteady flow of the two next figures: uniform in space, its direction turns with time
def unsteady(t, position):
    return [1.0, 1.1 * np.cos(1.5 * t)]


def path(start, t0, t1):
    """Positions, between t0 and t1, of the particle that is at start at t0."""
    times = np.linspace(t0, t1, 80)
    return solve_ivp(unsteady, (t0, t1), start, t_eval=times, rtol=1e-8).y


def streak(t):
    """Positions at time t of the particles emitted from the origin since t = 0."""
    return np.array([path((0, 0), emitted, t)[:, -1] for emitted in np.linspace(0, t - 1e-6, 80)]).T


def streakline():
    t0 = 4.2
    fig = figure_cm(13, 6)
    ax = fig.add_axes([0.02, 0.02, 0.96, 0.96])
    ax.set(xlim=(-0.5, 6.9), ylim=(-1.45, 2.0), aspect="equal")
    ax.axis("off")
    for emitted in (0.8, 1.9, 2.9):
        ax.plot(*path((0, 0), emitted, emitted + 5), "--", color=BLUE, lw=1.3)
        dot(ax, path((0, 0), emitted, t0)[:, -1])
    ax.plot(*streak(t0), color=GREEN, lw=2.5)
    dot(ax, (0, 0), "k")
    ax.text(-0.15, -0.35, r"$\vec{r}_0$", ha="center", fontsize=14)
    ax.plot([], [], "--", color=BLUE, label=tr("trajectoires", "paths"))
    ax.plot([], [], color=GREEN, lw=2.5, label=tr("ligne d'émission à $t_0$", "streakline at $t_0$"))
    ax.plot([], [], "o", color=RED, label=tr("particules à $t_0$", "particles at $t_0$"))
    ax.legend(loc="upper center", ncol=3, fontsize=11)
    return fig


def unsteady_lines():
    """Streamlines, path and streakline of the same flow, at three times."""
    fig = figure_cm(18, 6.4)
    axes = fig.subplots(1, 3, sharey=True)
    fig.subplots_adjust(left=0.02, right=0.98, bottom=0.2, top=0.88, wspace=0.08)
    for ax, t in zip(axes, (1.2, 2.4, 3.4)):
        u, v = unsteady(t, None)
        x = np.array([-0.5, 5])
        for y0 in np.arange(-8, 9, 0.6):
            ax.plot(x, y0 + v / u * x, "--", color=GREY, lw=0.8)
        ax.plot(*path((0, 0), 0, t), color=RED, lw=2.4)
        ax.plot(*streak(t), color=BLUE, lw=2.4)
        dot(ax, (0, 0), "k", 5)
        ax.set(xlim=(-0.5, 5), ylim=(-2, 2), aspect="equal", xticks=[], yticks=[])
        ax.set_title(f"$t = {t:g}$".replace(".", "{,}"), fontsize=12)
    axes[1].plot([], [], "--", color=GREY, label=tr("lignes de courant", "streamlines"))
    axes[1].plot([], [], color=RED, lw=2.4, label=tr("trajectoire", "path"))
    axes[1].plot([], [], color=BLUE, lw=2.4, label=tr("ligne d'émission", "streakline"))
    axes[1].legend(loc="upper center", bbox_to_anchor=(0.5, -0.02), ncol=3)
    return fig


def vorticity():
    """Solid rotation and free vortex: does a small particle turn on itself?"""
    fig = figure_cm(17, 8.6)
    axes = fig.subplots(1, 2)
    fig.subplots_adjust(left=0.01, right=0.99, bottom=0.12, top=0.9, wspace=0.05)
    cases = (
        (tr("Rotation solide", "Solid rotation"), r"$v_\theta = \omega r$",
         r"$\overrightarrow{\mathrm{rot}}(\vec{v}) = 2\,\omega\,\vec{e}_z$", lambda r: r, 1),
        (tr("Tourbillon libre", "Free vortex"), r"$v_\theta = \Gamma / 2\pi r$",
         r"$\overrightarrow{\mathrm{rot}}(\vec{v}) = \vec{0}$ " + tr("pour $r > 0$", "for $r > 0$"),
         lambda r: 1 / r, 0),
    )
    for ax, (title, law, curl, speed, spin) in zip(axes, cases):
        for r in (0.6, 1.2, 1.8):
            ax.add_patch(Circle((0, 0), r, fc="none", ec=BLUE, lw=0.9))
        for r in (0.9, 1.2, 1.5, 1.8):
            arrow(ax, (r, 0), (r, 0.62 * speed(r)), GREEN, lw=1.5, ms=9)
        ax.plot([0, 1.95], [0, 0], color=GREEN, lw=0.8)
        # The cross painted on the particle turns by spin * theta
        for theta in np.radians((60, 120, 180, 240, 300)):
            centre = 1.2 * np.array([np.cos(theta), np.sin(theta)])
            ax.add_patch(Circle(centre, 0.24, fc=BODY, ec="k", lw=1, zorder=4))
            for angle, color in ((spin * theta, RED), (spin * theta + np.pi / 2, "k")):
                d = 0.24 * np.array([np.cos(angle), np.sin(angle)])
                ax.plot(*np.array([centre - d, centre + d]).T, color=color, lw=1.8, zorder=5)
        dot(ax, (0, 0), "k", 4)
        ax.set(xlim=(-2.15, 2.35), ylim=(-1.95, 1.95), aspect="equal")
        ax.axis("off")
        ax.set_title(f"{title} : {law}", fontsize=13)
        ax.text(0, -2.2, curl, ha="center", fontsize=13)
    return fig


def circulation():
    fig, ax = sketch(9, 6)
    t = np.linspace(0, 2 * np.pi, 400)
    radius = 1.9 + 0.3 * np.sin(2 * t) + 0.16 * np.cos(3 * t)
    x, y = 4.3 + 1.45 * radius * np.cos(t), 2.9 + radius * np.sin(t)
    ax.fill(x, y, color="#EAF1F8")
    ax.plot(x, y, color=BLUE, lw=2)
    ax.text(4.2, 2.8, "$S$", color=BLUE, fontsize=15, ha="center")
    ax.text(1.0, 4.4, r"$\mathcal{C}$", color=BLUE, fontsize=16)
    i, j = 25, 43
    arrow(ax, (x[i], y[i]), (x[j], y[j]), RED, lw=2.4, ms=12, z=5)
    ax.text(x[j] - 0.75, y[j] - 0.65, r"$\mathrm{d}\vec{l}$", color=RED, fontsize=15)
    arrow(ax, (x[i], y[i]), (x[i] + 0.75, y[i] + 1.5), GREEN, lw=2.2, ms=12, z=5)
    ax.text(x[i] + 0.9, y[i] + 1.1, r"$\vec{v}$", color=GREEN, fontsize=15)
    dot(ax, (x[i], y[i]), "k", 5)
    for k in (150, 260):  # direction of travel
        arrow(ax, (x[k], y[k]), (x[k + 6], y[k + 6]), BLUE, lw=2, ms=14)
    return fig


# ---------------------------------------------------------------------------
# Elementary potential flows. f(z) = phi + i psi
# ---------------------------------------------------------------------------
def plane(half_width, half_height, n=501):
    """Complex coordinates z = x + iy of a grid without the point z = 0."""
    x = np.linspace(-half_width, half_width, n + n % 2)
    y = np.linspace(-half_height, half_height, n + n % 2)
    return x[None, :] + 1j * y[:, None]


def lines(ax, z, values, levels, color, **kwargs):
    """Lines of constant value, solid even for the negative values."""
    kwargs = {"linewidths": 1.2, "linestyles": "solid", **kwargs}
    ax.contour(z.real, z.imag, values, levels=np.sort(levels), colors=[color], **kwargs)


def potential_axes(ax, z):
    """Equal scales, no frame, x and y axes through the origin."""
    ax.set(xlim=(z.real.min(), z.real.max()), ylim=(z.imag.min(), z.imag.max()), aspect="equal")
    ax.axhline(0, color="k", lw=0.6, zorder=0)
    ax.axvline(0, color="k", lw=0.6, zorder=0)
    ax.axis("off")


def line_legend(fig, **kwargs):
    ax = fig.axes[0]
    entries = [ax.plot([], [], color=RED, lw=1.8)[0], ax.plot([], [], "--", color=GREEN, lw=1.8)[0]]
    fig.legend(entries, [tr("lignes de courant $\\psi$ = cste", "streamlines $\\psi$ = const"),
                         tr("équipotentielles $\\varphi$ = cste", "equipotentials $\\varphi$ = const")],
               loc="lower center", ncol=2, **kwargs)


def uniform_flow():
    fig = figure_cm(11, 7.6)
    ax = fig.add_axes([0.02, 0.12, 0.96, 0.86])
    z = plane(2, 1.25)
    f = z  # v0 = 1
    lines(ax, z, f.imag, np.arange(-1, 1.1, 0.5), RED, linewidths=1.8)
    lines(ax, z, f.real, np.arange(-1.5, 1.6, 0.5), GREEN, linestyles="dashed")
    for y in np.arange(-1, 1.1, 0.5):
        arrow(ax, (-1.35, y), (-1.1, y), RED, ms=14)
    potential_axes(ax, z)
    line_legend(fig)
    return fig


def radial_flow(ax, sign, title):
    """Source (sign = 1) or sink (sign = -1)."""
    for angle in np.radians(np.arange(0, 360, 30)):
        d = np.array([np.cos(angle), np.sin(angle)])
        ax.plot(*np.outer(d, (0, 1.9)), color=RED, lw=1.4)
        a, b = (1.2, 1.4) if sign > 0 else (1.4, 1.2)
        arrow(ax, a * d, b * d, RED, ms=13)
    # Equipotentials: ln r in arithmetic progression
    for r in np.exp(np.arange(-1.4, 0.7, 0.4)):
        ax.add_patch(Circle((0, 0), r, fc="none", ec=GREEN, ls="--", lw=1.2))
    dot(ax, (0, 0), "k", 5)
    ax.set(xlim=(-2, 2), ylim=(-2, 2), aspect="equal")
    ax.axis("off")
    ax.set_title(title, fontsize=13)


def source_sink():
    fig = figure_cm(16, 9)
    left, right = fig.subplots(1, 2)
    fig.subplots_adjust(left=0.01, right=0.99, bottom=0.1, top=0.92, wspace=0.03)
    radial_flow(left, 1, tr("Source : $q_v > 0$", "Source: $q_v > 0$"))
    radial_flow(right, -1, tr("Puits : $q_v < 0$", "Sink: $q_v < 0$"))
    line_legend(fig)
    return fig


def doublet():
    """Source at -a and sink at +a, then the limit a -> 0 with 2 a q_v constant."""
    fig = figure_cm(16, 9)
    axes = fig.subplots(1, 2)
    fig.subplots_adjust(left=0.01, right=0.99, bottom=0.1, top=0.92, wspace=0.05)
    z = plane(2, 2)
    a = 0.8
    # Angle under which the segment [-a, a] is seen: no jump of 2 pi outside of it
    psi = np.angle((z + a) / (z - a))
    phi = np.log(np.abs((z + a) / (z - a)))
    lines(axes[0], z, np.where(np.abs(z.imag) < 0.01, np.nan, psi),
          np.radians(np.arange(-150, 151, 30)[np.arange(-150, 151, 30) != 0]), RED)
    axes[0].plot([-2, 2], [0, 0], color=RED, lw=1.2)
    lines(axes[0], z, phi, np.arange(-2.5, 2.6, 0.5), GREEN, linestyles="dashed", linewidths=1)
    dot(axes[0], (-a, 0), "k", 6)
    dot(axes[0], (a, 0), "k", 6)
    for x, text in ((-a, "$-a$"), (a, "$+a$")):
        axes[0].text(x, -0.32, text, ha="center", fontsize=13,
                     bbox=dict(fc="white", ec="none", pad=1, alpha=0.8), zorder=6)
    arrow(axes[0], (-0.1, 0), (0.12, 0), RED, ms=14)
    axes[0].set_title(tr("Source en $-a$, puits en $+a$", "Source at $-a$, sink at $+a$"), fontsize=13)

    f = 1 / z
    levels = np.array([0.35, 0.5, 0.75, 1.2, 2.4])
    levels = np.concatenate([-levels, levels])
    far = np.abs(z) > 0.12
    lines(axes[1], z, np.where(far, f.imag, np.nan), levels, RED)
    lines(axes[1], z, np.where(far, f.real, np.nan), levels, GREEN, linestyles="dashed", linewidths=1)
    axes[1].plot([-2, 2], [0, 0], color=RED, lw=1.2)
    for y in (1 / 0.5, 1 / 0.75, 1 / 1.2):  # top of the circles: the fluid goes back
        for side in (-1, 1):
            arrow(axes[1], (0.1, side * y), (-0.12, side * y), RED, ms=13)
    dot(axes[1], (0, 0), "k", 6)
    axes[1].set_title(tr("Doublet : $a \\to 0$, $K = 2 a q_v$ constant",
                         "Doublet: $a \\to 0$, $K = 2 a q_v$ constant"), fontsize=13)
    for ax in axes:
        ax.set(xlim=(-2, 2), ylim=(-2, 2), aspect="equal")
        ax.axis("off")
    line_legend(fig)
    return fig


def superposition():
    """Three bodies obtained by adding elementary flows to a uniform flow."""
    fig = figure_cm(18, 7.4)
    axes = fig.subplots(1, 3)
    fig.subplots_adjust(left=0.01, right=0.99, bottom=0.16, top=0.9, wspace=0.05)
    z = plane(3, 3, 601)
    y = z.imag

    # Rankine oval: source at -a, sink at +a. psi = 0 on the body
    a, q = 1.2, 4.0
    psi = y - q / (2 * np.pi) * np.angle((z - a) / (z + a))
    inside = y * psi < 0
    ax = axes[0]
    lines(ax, z, np.where(inside, np.nan, psi), np.arange(-3, 3.1, 0.3), BLUE, linewidths=0.9)
    ax.contourf(z.real, y, y * psi, levels=[-10, 0], colors=[BODY])
    lines(ax, z, np.where(np.abs(y) < 0.02, np.nan, psi), [0], RED, linewidths=2.4)
    for point in (-a, a):
        dot(ax, (point, 0), "k", 5)

    # Rankine half-body: source at -a
    ax = axes[1]
    a, q = 1.2, 3.4
    theta = np.angle(z + a)  # between -pi and pi
    psi = y + q / (2 * np.pi) * theta
    body = np.abs(y) < q / (2 * np.pi) * (np.pi - np.abs(theta))
    outside = np.where(body, np.nan, psi)
    levels = q / 2 + np.arange(0, 4, 0.3)
    lines(ax, z, outside, np.concatenate([-levels, levels]), BLUE, linewidths=0.9)
    # Body: r sin(theta) = q (pi - theta) / (2 pi v0)
    t = np.linspace(1e-3, np.pi - 1e-3, 400)
    r = q / (2 * np.pi) * (np.pi - t) / np.sin(t)
    ax.fill(np.r_[r * np.cos(t), (r * np.cos(t))[::-1]] - a, np.r_[r * np.sin(t), -(r * np.sin(t))[::-1]],
            fc=BODY, ec=RED, lw=2.4)
    dot(ax, (-a, 0), "k", 5)

    # Venturi: vortices +G at y = a and -G at y = -a
    ax = axes[2]
    a, g = 1.6, 5.0
    psi = y - g / (2 * np.pi) * np.log(np.abs(z - 1j * a) / np.abs(z + 1j * a))
    wall_level = 2.6
    fluid = (np.abs(psi) <= wall_level) & (np.abs(y) < 3)
    lines(ax, z, np.where(fluid, psi, np.nan), np.linspace(-2.2, 2.2, 9), BLUE, linewidths=0.9)
    lines(ax, z, psi, [-wall_level, wall_level], RED, linewidths=2.4)
    dot(ax, (0, a), "k", 5)
    dot(ax, (0, -a), "k", 5)

    texts = (
        (tr("Ovale de Rankine", "Rankine oval"),
         tr("uniforme + source en $-a$\n+ puits en $+a$", "uniform + source at $-a$\n+ sink at $+a$")),
        (tr("Demi-corps de Rankine", "Rankine half-body"),
         tr("uniforme + source en $-a$", "uniform + source at $-a$")),
        (tr("Venturi", "Venturi"),
         tr("uniforme + tourbillons $+\\Gamma$\nen $y=a$ et $-\\Gamma$ en $y=-a$",
            "uniform + vortices $+\\Gamma$\nat $y=a$ and $-\\Gamma$ at $y=-a$")),
    )
    for ax, (title, recipe) in zip(axes, texts):
        ax.set(xlim=(-3, 3), ylim=(-3, 3), aspect="equal", xticks=[], yticks=[])
        ax.set_title(title, fontsize=13)
        ax.set_xlabel(recipe, fontsize=11)
    return fig


# ---------------------------------------------------------------------------
# Cylinder: f(z) = v0 z + v0 R^2 / z - i Gamma / (2 pi) ln z, with v0 = R = 1
# ---------------------------------------------------------------------------
def cylinder_flow(ax, gamma, spacing=0.3):
    """Streamlines around the cylinder. gamma is Gamma / (4 pi v0 R)."""
    z = plane(3.4, 2.4, 601)
    r = np.maximum(np.abs(z), 1)
    psi = z.imag * (1 - 1 / r**2) - 2 * gamma * np.log(r)
    psi[np.abs(z) < 1] = np.nan
    lines(ax, z, psi, np.arange(-9.15, 9, spacing), BLUE, linewidths=1)
    ax.add_patch(Circle((0, 0), 1, fc=BODY, ec="k", lw=1.6, zorder=4))
    # Stagnation points: v_theta = -2 sin(theta) + 2 gamma = 0 on the wall
    if gamma <= 1:
        theta = np.arcsin(gamma)
        points = {(np.cos(theta), np.sin(theta)), (-np.cos(theta), np.sin(theta))}
        on_line = -2 * gamma * np.log(1)
    else:
        height = gamma + np.sqrt(gamma**2 - 1)
        points = {(0, height)}
        on_line = height - 1 / height - 2 * gamma * np.log(height)
    lines(ax, z, psi, [on_line], RED, linewidths=1.8)
    for point in points:
        dot(ax, point, RED, 7)
    if gamma:
        # Direction of rotation, for Gamma > 0
        t = np.radians(np.linspace(130, 230, 40))
        ax.plot(0.6 * np.cos(t), 0.6 * np.sin(t), color=RED, lw=1.6, zorder=5)
        arrow(ax, 0.6 * np.array([np.cos(t[-3]), np.sin(t[-3])]),
              0.6 * np.array([np.cos(t[-1] + 0.12), np.sin(t[-1] + 0.12)]), RED, ms=12, z=5)
        ax.text(0, -0.12, r"$\Gamma$", color=RED, fontsize=15, ha="center", zorder=5)
    ax.set(xlim=(-3.4, 3.4), ylim=(-2.4, 2.4), aspect="equal")
    ax.axis("off")


def cylinder():
    fig = figure_cm(14, 9.9)
    ax = fig.add_axes([0, 0, 1, 1])
    cylinder_flow(ax, 0)
    for y in (-1.6, 1.6):
        arrow(ax, (-3.3, y), (-2.5, y), GREEN, lw=2.4, ms=14, z=6)
    ax.text(-3.0, 1.75, r"$\vec{v}_0$", color=GREEN, fontsize=16)
    ax.plot([0, np.cos(0.8)], [0, np.sin(0.8)], "k", lw=1, zorder=5)
    ax.text(0.18, 0.42, "$R$", fontsize=14, zorder=5)
    ax.text(-1.15, 0.2, tr("point d'arrêt", "stagnation point"), color=RED, ha="right",
            bbox=dict(fc="white", ec="none", pad=1), zorder=6)
    ax.text(1.15, 0.2, tr("point d'arrêt", "stagnation point"), color=RED,
            bbox=dict(fc="white", ec="none", pad=1), zorder=6)
    return fig


def cylinder_circulation():
    fig = figure_cm(14, 9.9)
    ax = fig.add_axes([0, 0, 1, 1])
    cylinder_flow(ax, 0.5)
    for y in (-1.6, 1.6):
        arrow(ax, (-3.3, y), (-2.5, y), GREEN, lw=2.4, ms=14, z=6)
    ax.text(-3.0, 1.75, r"$\vec{v}_0$", color=GREEN, fontsize=16)
    arrow(ax, (0, -1), (0, -2.1), "k", lw=2.6, ms=18, z=6)
    ax.text(0.15, -1.95, r"$F_y = -\rho v_0 \Gamma$", fontsize=14, zorder=6,
            bbox=dict(fc="white", ec="none", pad=1))
    return fig


def stagnation_points():
    fig = figure_cm(18, 5.6)
    axes = fig.subplots(1, 3)
    fig.subplots_adjust(left=0.005, right=0.995, bottom=0.02, top=0.86, wspace=0.04)
    for ax, gamma, sign in zip(axes, (0.6, 1, 1.25), "<=>"):
        cylinder_flow(ax, gamma)
        ax.set_title(rf"$\Gamma {sign} 4\pi v_0 R$", fontsize=14)
    return fig


def cylinder_pressure():
    """Pressure coefficient on the wall without circulation: 1 - 4 sin^2(theta)."""
    fig = figure_cm(17, 7.4)
    ax = fig.add_axes([0.0, 0.02, 0.42, 0.96])
    ax.add_patch(Circle((0, 0), 1, fc=BODY, ec="k", lw=1.6))
    for theta in np.radians(np.arange(0, 360, 15)):
        cp = 1 - 4 * np.sin(theta) ** 2
        d = np.array([np.cos(theta), np.sin(theta)])
        outer = (1 + 0.42 * abs(cp)) * d
        if cp > 0.05:  # pushes on the wall
            arrow(ax, outer, d, RED, lw=1.6, ms=9)
        elif cp < -0.05:  # pulls
            arrow(ax, d, outer, BLUE, lw=1.6, ms=9)
    ax.set(xlim=(-2.4, 2.4), ylim=(-2.45, 2.45), aspect="equal")
    ax.axis("off")
    ax.text(0, 0, "$F_x = 0$\n$F_y = 0$", ha="center", va="center", fontsize=14)
    ax.text(-2.35, 0.42, "$P > P_0$", color=RED, fontsize=12)
    ax.text(1.0, 1.95, "$P < P_0$", color=BLUE, fontsize=12)

    ax = fig.add_axes([0.52, 0.18, 0.46, 0.76])
    theta = np.linspace(0, 180, 200)
    cp = 1 - 4 * np.sin(np.radians(theta)) ** 2
    ax.plot(theta, cp, color="k", lw=1.6)
    ax.fill_between(theta, cp, 0, where=cp > 0, color=RED, alpha=0.25)
    ax.fill_between(theta, cp, 0, where=cp < 0, color=BLUE, alpha=0.2)
    ax.axhline(0, color="k", lw=0.8)
    ax.axvline(90, color=GREY, ls="--", lw=1)
    ax.set(xlim=(0, 180), ylim=(-3.2, 1.3), xticks=range(0, 181, 45),
           xlabel=r"$\theta$ (°)", ylabel=r"$C_p = 1 - 4\,\sin^2\theta$")
    ax.text(45, 1.02, tr("aval", "downstream"), ha="center", color=GREY)
    ax.text(135, 1.02, tr("amont", "upstream"), ha="center", color=GREY)
    ax.spines[["top", "right"]].set_visible(False)
    return fig


FIGURES = {
    "ligne_courant": streamline,
    "tube_courant": stream_tube,
    "trajectoire": trajectory,
    "ligne_emission": streakline,
    "trajectoire_ligne_courant": unsteady_lines,
    "rotationnel": vorticity,
    "circulation": circulation,
    "ecoulement_uniforme": uniform_flow,
    "source_puits": source_sink,
    "doublet": doublet,
    "superposition": superposition,
    "cylindre": cylinder,
    "cylindre_circulation": cylinder_circulation,
    "cylindre_points_arret": stagnation_points,
    "cylindre_pression": cylinder_pressure,
}
