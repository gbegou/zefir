import numpy as np
import pytest

from zefir.compressible import (
    FLUXES, SOD_LEFT, SOD_RIGHT, euler_flux, exact_riemann, minmod, shock_tube,
    to_conservative, to_primitive,
)

SOD = dict(left=(1.0, 0.0, 1.0), right=(0.125, 0.0, 0.1))


def density_error(n=100, **options):
    result = shock_tube(**SOD, t=0.2, n=n, **options)
    exact = exact_riemann(SOD["left"], SOD["right"], (result.x - 0.5) / 0.2)
    return np.mean(np.abs(result.w[:, 0] - exact[:, 0]))


def test_primitive_conservative_round_trip():
    w = np.array([SOD_LEFT, SOD_RIGHT, (0.4, -250.0, 3e4)])
    np.testing.assert_allclose(to_primitive(to_conservative(w)), w)


@pytest.mark.parametrize("name", FLUXES)
@pytest.mark.parametrize("state", [(1.0, 0.5, 1.0), (1.0, 3.0, 1.0), (1.0, -3.0, 1.0)])
def test_flux_is_consistent(name, state):
    """F*(W, W) is the physical flux."""
    w = np.array([state])
    np.testing.assert_allclose(FLUXES[name](w, w, 1.0), euler_flux(w), atol=1e-12)


@pytest.mark.parametrize("name", FLUXES)
@pytest.mark.parametrize("muscl", [False, True])
def test_scheme_is_conservative(name, muscl):
    """The waves have not reached the ends: mass and energy are kept."""
    result = shock_tube(**SOD, t=0.2, flux=name, muscl=muscl)
    initial = np.where((result.x < 0.5)[:, None], SOD["left"], SOD["right"])
    total = to_conservative(result.w).sum(axis=0) - to_conservative(initial).sum(axis=0)
    assert total[0] == pytest.approx(0, abs=1e-3)
    assert total[2] == pytest.approx(0, abs=5e-3)


def test_order_of_the_schemes_in_the_course():
    lax = density_error(flux="lax-friedrichs")
    godunov = density_error(flux="godunov")
    second_order = density_error(flux="godunov", muscl=True)
    assert second_order < godunov < lax


@pytest.mark.parametrize("name", FLUXES)
def test_refining_the_mesh_reduces_the_error(name):
    assert density_error(n=200, flux=name) < 0.8 * density_error(n=50, flux=name)


def test_muscl_does_not_oscillate():
    rho = shock_tube(**SOD, t=0.2, muscl=True).w[:, 0]
    assert rho.max() <= 1 + 1e-6 and rho.min() >= 0.125 - 1e-6


def test_minmod():
    np.testing.assert_allclose(minmod([1, -3, 2, 0], [2, -1, -2, 5]), [1, -1, 0, 0])


def test_bad_options():
    with pytest.raises(ValueError, match="unknown flux"):
        shock_tube(**SOD, t=0.1, flux="roe")
    with pytest.raises(ValueError, match="CFL"):
        shock_tube(**SOD, t=0.1, cfl=1.5)
