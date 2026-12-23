import numpy as np
import pytest

from zefir.boundary_layer import (
    BETA_SEPARATION, KAPPA, falkner_skan, flat_plate, friction_ratio, levy_lees, sutherland,
    temperature_profile, turbulent_profile,
)


@pytest.fixture(scope="module")
def profiles():
    return falkner_skan(attached=[1, 0.5, 0, -0.16, BETA_SEPARATION],
                        reversed_flow=[-0.16, -0.04])


def test_blasius():
    plate = flat_plate()
    assert plate.wall_shear == pytest.approx(0.4696, abs=1e-4)
    assert plate.displacement == pytest.approx(1.2168, abs=1e-3)
    # Von Karman balance on a flat plate
    assert plate.momentum == pytest.approx(plate.wall_shear, abs=1e-4)
    assert np.sqrt(2) * plate.thickness(0.99) == pytest.approx(4.91, abs=0.01)


@pytest.mark.parametrize("beta, shear", [(1, 1.2326), (0.5, 0.9277), (0, 0.4696),
                                         (BETA_SEPARATION, 0.0)])
def test_falkner_skan_wall_shear(profiles, beta, shear):
    """Classical values (Hartree, Smith)."""
    assert profiles["attached", beta].wall_shear == pytest.approx(shear, abs=2e-4)


def test_two_profiles_for_the_same_beta(profiles):
    attached, reverse = profiles["attached", -0.16], profiles["reversed", -0.16]
    assert attached.wall_shear > 0 > reverse.wall_shear
    assert reverse.velocity(np.linspace(0, 3, 100)).min() < 0
    assert reverse.displacement > attached.displacement


def test_beta_out_of_range():
    with pytest.raises(ValueError):
        falkner_skan(attached=[-0.3])
    with pytest.raises(ValueError):
        falkner_skan(reversed_flow=[0.1])


def test_suction_and_blowing():
    assert flat_plate(-0.6).wall_shear < flat_plate().wall_shear < flat_plate(0.6).wall_shear


def test_levy_lees_reduces_to_falkner_skan():
    """Without dissipation the enthalpy is uniform: incompressible profiles."""
    profile = levy_lees([0.5], mach=0.0)[0.5]
    assert profile.wall_shear == pytest.approx(0.9277, abs=1e-3)
    np.testing.assert_allclose(profile.enthalpy(np.linspace(0, 8, 20)), 1, atol=1e-6)


def test_levy_lees_recovery_factor():
    """Adiabatic flat plate: recovery factor close to sqrt(Pr)."""
    mach = 2.0
    wall = levy_lees([0], mach)[0].enthalpy(0.0)
    recovery = (wall * (1 + 0.2 * mach**2) - 1) / (0.2 * mach**2)
    assert recovery == pytest.approx(np.sqrt(0.72), abs=5e-3)


def test_turbulent_profile():
    p = turbulent_profile(1e4)
    assert p.log_constant == pytest.approx(5.25, abs=0.1)
    assert p.friction_coefficient == pytest.approx(2.65e-3, rel=0.05)
    np.testing.assert_allclose(np.interp([1, 2, 3], p.y, p.u), [1, 2, 3], rtol=0.02)
    log_law = np.log(200) / KAPPA + p.log_constant
    assert np.interp(200, p.y, p.u) == pytest.approx(log_law, rel=0.02)


def test_temperature_profile():
    y, t = temperature_profile(4.0)
    assert t[0] == pytest.approx(1 + 0.2 * 16)
    assert t[-1] == pytest.approx(1, abs=1e-6)
    assert t[1] - t[0] == pytest.approx(0, abs=1e-4)  # adiabatic wall
    assert temperature_profile(4.0, 0.5)[1][0] == pytest.approx(0.5 * 4.2)


def test_friction_ratio():
    assert friction_ratio(0, 300) == pytest.approx(1)
    assert friction_ratio(4, 300) < 1
    # Missile exercise of the course
    adiabatic = 200 * (1 + 0.9 * 0.2 * 16)
    assert friction_ratio(4, 200, 400 / adiabatic, 0.9, turbulent=True) \
        == pytest.approx(0.64, abs=0.005)


def test_sutherland():
    assert sutherland(288.15) == pytest.approx(1.789e-5, rel=2e-3)
