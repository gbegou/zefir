"""
Shock tube with sliders, in the browser.

Edit:     marimo edit docs/notebooks/shock_tube.py
Web page: python docs/build_notebooks.py  (run by the documentation)
"""

import marimo

app = marimo.App(width="medium", app_title="Tube à choc")


@app.cell
async def _():
    import sys

    import marimo as mo

    if sys.platform == "emscripten":
        # In the browser: zefir comes from the wheel placed next to the page.
        # Without its dependencies: numpy and matplotlib are already there.
        import micropip

        await micropip.install("matplotlib")
        await micropip.install(str(mo.notebook_location() / "public" / "@WHEEL@"), deps=False)

    import matplotlib.pyplot as plt
    import numpy as np

    from zefir.compressible import exact_riemann, shock_tube, star_state
    from zefir.plotting import BLUE

    return BLUE, exact_riemann, mo, np, plt, shock_tube, star_state


@app.cell
def _(mo):
    mo.md(r"""
    # Tube à choc

    Deux gaz au repos sont séparés par une membrane en $x = 0$, retirée à $t = 0$.
    Trait noir : solution exacte. Points bleus : volumes finis.
    """)
    return


@app.cell
def _(mo):
    time = mo.ui.slider(0, 10, step=0.5, value=10, label="$t$ (ms)", show_value=True)
    pressure = mo.ui.slider(steps=[1.5, 2, 5, 10, 20, 50, 100], value=10, label="$p_L/p_R$",
                            show_value=True)
    density = mo.ui.slider(steps=[1, 2, 4, 8, 16], value=8, label=r"$\rho_L/\rho_R$",
                           show_value=True)
    flux = mo.ui.dropdown({"Lax-Friedrichs": "lax-friedrichs", "Van Leer": "van-leer",
                           "Godunov": "godunov"}, value="Godunov", label="Flux")
    muscl = mo.ui.checkbox(label="Reconstruction MUSCL limitée (ordre 2)")
    cells = mo.ui.slider(steps=[25, 50, 100, 200, 400], value=100, label="Mailles",
                         show_value=True)
    cfl = mo.ui.slider(0.1, 1.0, step=0.1, value=0.8, label="CFL", show_value=True)
    mo.hstack([mo.vstack([time, pressure, density]), mo.vstack([flux, muscl, cells, cfl])],
              justify="start", gap=3, wrap=True)
    return cells, cfl, density, flux, muscl, pressure, time


@app.cell
def _(
    BLUE, cells, cfl, density, exact_riemann, flux, mo, muscl, np, plt, pressure, shock_tube,
    star_state, time,
):
    left, right = (1.0, 0.0, 1e5), (1 / density.value, 0.0, 1e5 / pressure.value)
    t, tube = 1e-3 * time.value, (-8.0, 10.0)
    x = np.linspace(*tube, 1500)
    exact = (exact_riemann(left, right, x / t) if t > 0
             else np.where((x < 0)[:, None], left, right))
    result = shock_tube(left, right, t, n=cells.value, domain=tube, x0=0, flux=flux.value,
                        muscl=muscl.value, cfl=cfl.value)
    p_star, u_star = star_state(left, right)

    fig, axes = plt.subplots(1, 3, figsize=(11, 3.4), layout="constrained")
    for ax, (k, unit, name, top) in zip(axes, (
        (1, 1, "$u$ (m/s)", max(1.15 * u_star, 10)),
        (2, 1e-5, "$p$ (bar)", 1.1),
        (0, 1, r"$\rho$ (kg/m$^3$)", 1.1),
    )):
        ax.plot(x, exact[:, k] * unit, "k", lw=1.5)
        ax.plot(result.x, result.w[:, k] * unit, "o", color=BLUE, ms=3)
        ax.set(xlim=tube, ylim=(-0.03 * top, top), xlabel="$x$ (m)", title=name)
        ax.spines[["top", "right"]].set_visible(False)
    plt.close(fig)
    mo.vstack([
        fig,
        mo.md(
            f"Entre la détente et le choc : $p^* = {p_star / 1e5:.3f}$ bar et "
            f"$u^* = {u_star:.0f}$ m/s. Calcul en {len(result.times) - 1} pas de temps."
        ),
    ])
    return


if __name__ == "__main__":
    app.run()
