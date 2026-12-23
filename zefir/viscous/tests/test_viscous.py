import numpy as np
import pytest
from scipy.integrate import quad

from zefir.viscous import (
    AnnularPoiseuille, pipe_flow_rate, plane_flow_rate, stokes_thickness, stokes_velocity,
    stokes_wall_stress,
)


def test_stokes_solves_the_diffusion_equation():
    y, t, nu, dy, dt = 1.3, 0.8, 0.7, 1e-3, 1e-4
    du_dt = (stokes_velocity(y, t + dt, nu) - stokes_velocity(y, t - dt, nu)) / (2 * dt)
    u = stokes_velocity([y - dy, y, y + dy], t, nu)
    assert du_dt == pytest.approx(nu * (u[0] - 2 * u[1] + u[2]) / dy**2, rel=1e-5)


def test_stokes_conditions_and_thickness():
    np.testing.assert_allclose(stokes_velocity([0, 1], 0, 1, 2), [2, 0])
    assert stokes_velocity(0, 1, 1, 2) == 2
    assert stokes_thickness(1, 1) == pytest.approx(3.64, abs=5e-3)
    assert stokes_velocity(stokes_thickness(3, 0.2), 3, 0.2) == pytest.approx(0.01)


def test_stokes_wall_stress_is_the_slope():
    t, nu, rho, speed, dy = 2.0, 1e-2, 998.0, 0.1, 1e-6
    slope = (stokes_velocity(dy, t, nu, speed) - speed) / dy
    assert stokes_wall_stress(t, nu, rho, speed) == pytest.approx(rho * nu * slope, rel=1e-4)


@pytest.fixture
def flow():
    return AnnularPoiseuille(5e-3, 10e-3, gradient=2.0, mu=1e-3)


def test_annulus_walls_maximum_and_flow_rate(flow):
    np.testing.assert_allclose(flow.velocity([flow.r1, flow.r2]), 0, atol=1e-15)
    assert flow.shear_stress(flow.r_max) == pytest.approx(0, abs=1e-12)
    assert flow.r1 < flow.r_max < (flow.r1 + flow.r2) / 2
    integral, _ = quad(lambda r: 2 * np.pi * r * flow.velocity(r), flow.r1, flow.r2)
    assert flow.flow_rate == pytest.approx(integral)


def test_annulus_force_balance(flow):
    friction = 2 * np.pi * (flow.r1 * flow.shear_stress(flow.r1)
                            - flow.r2 * flow.shear_stress(flow.r2))
    assert friction == pytest.approx(flow.gradient * np.pi * (flow.r2**2 - flow.r1**2))


def test_annulus_limits():
    narrow = AnnularPoiseuille(1.0, 1.001)
    assert narrow.flow_rate == pytest.approx(plane_flow_rate(1e-3, 2 * np.pi * 1.0005), rel=1e-3)
    # The pipe is reached very slowly, like 1 / ln(r2 / r1)
    errors = [1 - AnnularPoiseuille(k, 1).flow_rate / pipe_flow_rate(1) for k in (1e-3, 1e-6)]
    np.testing.assert_allclose(errors, [1 / np.log(1e3), 1 / np.log(1e6)], rtol=1e-4)


def test_radii_are_checked():
    with pytest.raises(ValueError):
        AnnularPoiseuille(2, 1)
