import numpy as np
import pytest

from zefir.numerics import (
    SCHEMES, euler_explicit, euler_implicit, residual, rk3, upwind_jacobian,
)


def grid(n):
    return (np.arange(n) + 0.5) / n, 1 / n


def one_turn(u, dx, scheme, cfl=0.4, step=rk3):
    for _ in range(round(1 / (cfl * dx))):
        u = step(u, cfl * dx, lambda v: residual(v, dx, scheme))
    return u


@pytest.mark.parametrize("scheme, order", [("upwind", 1), ("centred", 2)])
def test_order_of_accuracy(scheme, order):
    errors = []
    for n in (100, 200):
        x, dx = grid(n)
        u = np.sin(2 * np.pi * x)
        errors.append(np.abs(one_turn(u, dx, scheme) - u).mean())
    assert np.log2(errors[0] / errors[1]) == pytest.approx(order, abs=0.1)


@pytest.mark.parametrize("scheme", SCHEMES)
def test_total_is_conserved(scheme):
    x, dx = grid(80)
    u = np.where((x > 0.2) & (x < 0.5), 1.0, 0.0)
    assert one_turn(u, dx, scheme).sum() == pytest.approx(u.sum())


def test_only_the_centred_scheme_oscillates():
    x, dx = grid(100)
    u = np.where((x > 0.2) & (x < 0.5), 1.0, 0.0)
    assert one_turn(u, dx, "centred").max() > 1.1
    for scheme in ("upwind", "muscl"):
        assert one_turn(u, dx, scheme).max() <= 1 + 1e-9


def test_explicit_upwind_is_stable_up_to_cfl_1():
    x, dx = grid(100)
    u = np.where((x > 0.2) & (x < 0.5), 1.0, 0.0)
    assert np.abs(one_turn(u, dx, "upwind", 0.8, euler_explicit)).max() <= 1
    assert np.abs(one_turn(u, dx, "upwind", 1.1, euler_explicit)).max() > 10


def test_cfl_1_is_exact():
    x, dx = grid(50)
    u = np.where((x > 0.2) & (x < 0.5), 1.0, 0.0)
    np.testing.assert_allclose(one_turn(u, dx, "upwind", 1.0, euler_explicit), u, atol=1e-12)


def test_implicit_solves_the_backward_step():
    x, dx = grid(60)
    u = np.exp(-(((x - 0.5) / 0.1) ** 2))
    jacobian = upwind_jacobian(60, dx)
    np.testing.assert_allclose(jacobian @ u, residual(u, dx, "upwind"), atol=1e-9)
    new = euler_implicit(u, 5 * dx, jacobian)
    np.testing.assert_allclose(new - 5 * dx * residual(new, dx, "upwind"), u, atol=1e-12)


def test_negative_speed_is_refused():
    with pytest.raises(ValueError):
        residual(np.ones(4), 0.25, a=-1.0)
