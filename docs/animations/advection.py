"""Course videos: space scheme, time scheme, and convergence of the residual."""

import numpy as np

from zefir.numerics import (
    advection_diffusion, euler_explicit, euler_implicit, march_to_steady, residual, rk3,
    stretched_faces, upwind_jacobian,
)
from zefir.plotting import BLUE, GREEN, GREY, RED, Animation, figure_cm

COURSE = "cfd"

CELLS = 100
DX = 1 / CELLS
X = (np.arange(CELLS) + 0.5) * DX


def initial(x):
    """A square and a Gaussian."""
    square = np.where((x > 0.1) & (x < 0.35), 1.0, 0.0)
    return square + np.exp(-(((x - 0.65) / 0.06) ** 2))


def exact(t):
    return initial((X - t) % 1.0)


def comma(number, digits):
    return f"{number:.{digits}f}".replace(".", ",")


def space_schemes():
    """Three space schemes over one turn, same time scheme (RK3)."""
    dt, steps_per_frame, frames = 0.4 * DX, 2, 125
    schemes = {"upwind": "FOU (ordre 1)", "centred": "Centré (ordre 2)",
               "muscl": "MUSCL avec limiteur (ordre 2)"}
    states = {}
    for scheme in schemes:
        u, history = initial(X), []
        for _ in range(frames):
            for _ in range(steps_per_frame):
                u = rk3(u, dt, lambda v: residual(v, DX, scheme))
            history.append(u)
        states[scheme] = history

    fig = figure_cm(32, 11, dpi=150)
    axes = fig.subplots(1, 3, sharey=True)
    fig.subplots_adjust(left=0.04, right=0.99, bottom=0.14, top=0.78, wspace=0.08)
    lines = []
    for ax, (scheme, title) in zip(axes, schemes.items()):
        reference, = ax.plot(X, initial(X), "k--", lw=1.2, label="exact")
        computed, = ax.plot(X, initial(X), "o-", color=BLUE, ms=3.5, lw=1.4, label="calculé")
        lines.append((reference, computed, states[scheme]))
        ax.set(xlim=(0, 1), ylim=(-0.4, 1.4))
        ax.set_title(title, fontsize=16)
        ax.set_xlabel("$x$", fontsize=15)
        ax.tick_params(labelsize=13)
        ax.grid(alpha=0.3)
    fig.legend(handles=lines[0][:2], loc="center left", ncol=2, fontsize=14,
               bbox_to_anchor=(0.03, 0.94))
    clock = fig.text(0.99, 0.94, "", fontsize=16, ha="right", va="center", color=RED)

    def draw(k):
        t = (k + 1) * steps_per_frame * dt
        for reference, computed, history in lines:
            reference.set_ydata(exact(t))
            computed.set_ydata(history[k])
        clock.set_text(f"$t$ = {comma(t, 2)}")

    return Animation(fig, draw, frames)


def time_schemes():
    """Four pairs of space and time schemes over one turn."""
    frames = 120
    jacobian = upwind_jacobian(CELLS, DX)
    cases = (
        ("FOU, Euler explicite, CFL = 0,8", 0.8,
         lambda u, dt: euler_explicit(u, dt, lambda v: residual(v, DX, "upwind"))),
        ("FOU, Euler explicite, CFL = 1,1", 1.1,
         lambda u, dt: euler_explicit(u, dt, lambda v: residual(v, DX, "upwind"))),
        ("Centré, Euler explicite, CFL = 0,2", 0.2,
         lambda u, dt: euler_explicit(u, dt, lambda v: residual(v, DX, "centred"))),
        ("FOU, Euler implicite, CFL = 5", 5.0,
         lambda u, dt: euler_implicit(u, dt, jacobian)),
    )
    fig = figure_cm(30, 18, dpi=130)
    axes = fig.subplots(2, 2, sharex=True, sharey=True)
    fig.subplots_adjust(left=0.045, right=0.99, bottom=0.075, top=0.87, wspace=0.05, hspace=0.18)
    panels = []
    for ax, (title, cfl, step) in zip(axes.flat, cases):
        dt = cfl * DX
        states = [initial(X)]
        while (len(states) - 1) * dt + 1e-12 < 1:
            states.append(step(states[-1], dt))
        reference, = ax.plot(X, initial(X), "k--", lw=1.2, label="exact")
        computed, = ax.plot(X, initial(X), "o-", color=BLUE, ms=3.5, lw=1.4, label="calculé")
        note = ax.text(0.02, 0.92, "", transform=ax.transAxes, fontsize=13,
                       bbox=dict(facecolor="w", edgecolor="none", alpha=0.85, pad=2))
        panels.append((dt, states, reference, computed, note))
        ax.set(xlim=(0, 1), ylim=(-0.6, 1.6))
        ax.set_title(title, fontsize=15)
        ax.tick_params(labelsize=12)
        ax.grid(alpha=0.3)
    for ax in axes[1]:
        ax.set_xlabel("$x$", fontsize=14)
    fig.legend(handles=panels[0][2:4], loc="center left", ncol=2, fontsize=14,
               bbox_to_anchor=(0.035, 0.955))
    clock = fig.text(0.99, 0.955, "", fontsize=16, ha="right", va="center", color=RED)

    def draw(k):
        t = (k + 1) / frames
        for dt, states, reference, computed, note in panels:
            n = min(int(np.ceil(t / dt - 1e-9)), len(states) - 1)
            reference.set_ydata(exact(n * dt))
            # Clipped far outside the frame: a diverging computation overflows
            computed.set_ydata(np.clip(states[n], -10, 10))
            largest = np.abs(states[n]).max()
            size = comma(largest, 2) if largest < 100 else "> 100"
            note.set_text(f"{n} pas de temps, max $|u|$ : {size}")
        clock.set_text(f"$t$ = {comma(t, 2)}")

    # At the end the unstable cases fill their frame: the PDF shows t = 0.34
    return Animation(fig, draw, frames, still=40)


def convergence():
    """Solution and residual over the iterations of three steady computations."""
    faces = stretched_faces(60)
    problem = advection_diffusion(faces)
    runs = (
        ("Explicite, CFL 0,9 (pas local)", RED, march_to_steady(problem, 0.9)),
        ("Implicite, CFL 10", BLUE, march_to_steady(problem, 10, implicit=True)),
        ("Implicite, CFL 1000", GREEN, march_to_steady(problem, 1000, implicit=True)),
    )
    last = max(run.iterations for _, _, run in runs)
    iterations = np.unique(np.round(np.geomspace(1, last, 150)).astype(int))

    fig = figure_cm(32, 12, dpi=150)
    left, right = fig.subplots(1, 2)
    fig.subplots_adjust(left=0.045, right=0.99, bottom=0.13, top=0.82, wspace=0.14)
    left.plot(problem.x, problem.solution(), "k--", lw=1.6, label="solution de $R(u)=0$")
    for face in faces[-15:]:
        left.axvline(face, color="0.85", lw=0.5, zorder=0)
    curves = []
    for name, color, run in runs:
        solution, = left.plot(problem.x, run.states[0], color=color, lw=2)
        history, = right.semilogy([], [], color=color, lw=2.2,
                                  label=f"{name} : {run.iterations} itérations")
        curves.append((run, solution, history))
    left.set(xlim=(0, 1), ylim=(-0.1, 2.2))
    left.set_xlabel("$x$", fontsize=15)
    left.set_title("Solution", fontsize=16)
    left.legend(fontsize=13, loc="upper left")
    right.set(xlim=(0, last), ylim=(1e-11, 10))
    right.axhline(1e-3, color=GREY, ls=":", lw=1.2)
    right.text(0.985 * last, 6e-4, "critère par défaut de Fluent", fontsize=12, color=GREY,
               ha="right", va="top")
    right.set_xlabel("itération $n$", fontsize=15)
    right.set_title(r"Résidu $\|R(u^n)\| \, / \, \|R(u^0)\|$", fontsize=16)
    right.legend(fontsize=13, loc="upper right")
    for ax in (left, right):
        ax.tick_params(labelsize=13)
        ax.grid(alpha=0.3)
    counter = fig.text(0.99, 0.95, "", fontsize=16, ha="right", va="center", color=RED)

    def draw(k):
        n = iterations[k]
        for run, solution, history in curves:
            m = min(n, run.iterations)
            solution.set_ydata(run.states[m])
            history.set_data(np.arange(m + 1), run.residual[: m + 1])
        counter.set_text(f"itération {n}")

    return Animation(fig, draw, len(iterations))


ANIMATIONS = {"advection": space_schemes, "integration": time_schemes, "residu": convergence}
