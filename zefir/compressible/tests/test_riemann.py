import numpy as np
import pytest

from zefir.compressible import exact_riemann, star_state

# Toro (2009), table 4.1 to 4.3: left state, right state, p*, u*
TORO = [
    ((1.0, 0.0, 1.0), (0.125, 0.0, 0.1), 0.30313, 0.92745),
    ((1.0, -2.0, 0.4), (1.0, 2.0, 0.4), 0.0018939, 0.0),
    ((1.0, 0.0, 1000.0), (1.0, 0.0, 0.01), 460.894, 19.5975),
    ((1.0, 0.0, 0.01), (1.0, 0.0, 100.0), 46.0950, -6.19633),
    ((5.99924, 19.5975, 460.894), (5.99242, -6.19633, 46.0950), 1691.64, 8.68975),
]


@pytest.mark.parametrize("left, right, p_star, u_star", TORO)
def test_star_state_matches_toro(left, right, p_star, u_star):
    p, u = star_state(left, right)
    assert p == pytest.approx(p_star, rel=2e-3)
    assert u == pytest.approx(u_star, rel=1e-4, abs=1e-6)


def test_many_problems_at_once():
    left = np.array([case[0] for case in TORO])
    right = np.array([case[1] for case in TORO])
    together = exact_riemann(left, right, 0.0)
    for row, case in zip(together, TORO):
        np.testing.assert_allclose(row, exact_riemann(case[0], case[1], 0.0))


def test_far_field_is_undisturbed():
    left, right = TORO[0][:2]
    w = exact_riemann(left, right, [-10.0, 10.0])
    np.testing.assert_allclose(w, [left, right])


def test_equal_states_stay_uniform():
    state = (1.2, 30.0, 1e5)
    w = exact_riemann(state, state, np.linspace(-500, 500, 11))
    np.testing.assert_allclose(w, np.tile(state, (11, 1)), rtol=1e-9)


def test_shock_satisfies_rankine_hugoniot():
    from zefir.compressible import euler_flux, to_conservative

    left, right = TORO[0][:2]
    xi = np.linspace(1.0, 2.5, 200001)
    rho = exact_riemann(left, right, xi)[:, 0]
    i = np.argmax(np.abs(np.diff(rho)))
    before, after = exact_riemann(left, right, xi[[i + 1, i]])
    speed = 0.5 * (xi[i] + xi[i + 1])
    jump = to_conservative(after) - to_conservative(before)
    np.testing.assert_allclose(euler_flux(after) - euler_flux(before), speed * jump,
                               rtol=1e-4)


def test_mirror_symmetry():
    left, right = TORO[0][:2]
    xi = np.linspace(-2, 2, 81) + 1e-3
    w = exact_riemann(left, right, xi)
    m = exact_riemann(right, left, -xi)
    np.testing.assert_allclose(w, m * [1, -1, 1], atol=1e-12)


def test_vacuum_is_refused():
    with pytest.raises(ValueError, match="vacuum"):
        star_state((1.0, -10.0, 0.4), (1.0, 10.0, 0.4))
