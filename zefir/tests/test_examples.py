"""The student scripts run, and agree with zefir."""

import runpy
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pytest

from zefir.boundary_layer import falkner_skan
from zefir.compressible import exact_riemann, shock_tube

EXAMPLES = Path(__file__).parents[2] / "docs" / "examples"


@pytest.fixture
def run(monkeypatch):
    monkeypatch.setattr(plt, "show", lambda: None)
    yield lambda name: runpy.run_path(str(EXAMPLES / name))
    plt.close("all")


@pytest.mark.parametrize("path", sorted(EXAMPLES.glob("*.py")), ids=lambda path: path.stem)
def test_example_runs(run, path):
    run(path.name)
    assert plt.get_fignums()


def test_shock_tube(run):
    s = run("shock_tube.py")
    left, right = (s["rho_left"], 0, s["p_left"]), (s["rho_right"], 0, s["p_right"])
    reference = shock_tube(left, right, s["t_end"], n=s["n"], domain=(-8, 10), x0=0,
                           flux=s["scheme"], cfl=s["cfl"])
    np.testing.assert_allclose(np.c_[s["rho"], s["u"], s["p"]], reference.w, atol=1e-8)
    exact = exact_riemann(left, right, s["x_exact"] / s["t_end"])
    np.testing.assert_allclose(s["exact"], exact, atol=1e-8)


def test_falkner_skan(run):
    s = run("falkner_skan.py")
    beta = s["betas"][-1]
    reference = falkner_skan(attached=[beta])["attached", beta].wall_shear
    assert s["wall_shear"] == pytest.approx(reference, abs=1e-4)


def test_steady_residual_and_stokes(run):
    s = run("steady_residual.py")
    assert s["history"][-1] < s["tolerance"] * s["history"][0]
    s = run("stokes.py")
    np.testing.assert_allclose(s["u"], s["exact"], atol=0.01 * s["U"])
