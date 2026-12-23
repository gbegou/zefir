import numpy as np
import pytest

from zefir.compressible import equilibrium_air

ATM = 101325.0


def test_ambient_air():
    air = equilibrium_air(300.0, ATM)
    # Tables of air: h = 300.2 kJ/kg, s = 6.87 kJ/kg/K
    assert air.h == pytest.approx(302e3, rel=0.01)
    assert air.s == pytest.approx(6870, rel=0.01)
    assert air.mole_fractions["O2"] == pytest.approx(0.21, abs=1e-3)
    assert air.mole_fractions["NO"] < 1e-10


def test_heat_capacity_when_cold():
    h = equilibrium_air([290.0, 310.0], ATM).h
    assert (h[1] - h[0]) / 20 == pytest.approx(1010, rel=0.02)


def test_dissociation():
    """Oxygen goes first, and a low pressure favours dissociation."""
    x = equilibrium_air(4000.0, ATM).mole_fractions
    assert x["O"] > x["O2"] and x["N2"] > 100 * x["N"]
    assert sum(x.values()) == pytest.approx(1)
    low = equilibrium_air(3000.0, 0.01 * ATM).mole_fractions["O"]
    assert low > equilibrium_air(3000.0, ATM).mole_fractions["O"]


def test_gibbs_relation():
    """At constant pressure dh = T ds, even with chemical reactions."""
    t = np.array([3499.0, 3501.0])
    air = equilibrium_air(t, ATM)
    assert np.diff(air.h)[0] == pytest.approx(3500 * np.diff(air.s)[0], rel=1e-4)
