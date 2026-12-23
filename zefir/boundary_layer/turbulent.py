"""Mean velocity profile of a turbulent boundary layer, in wall units."""

from typing import NamedTuple

import numpy as np
from numpy.typing import NDArray
from scipy.integrate import cumulative_trapezoid, trapezoid
from scipy.optimize import brentq

KAPPA = 0.41
"""Von Karman constant used in the course."""


class TurbulentProfile(NamedTuple):
    """Profile ``u+(y+)`` and the constants that go with it."""

    y: NDArray
    """Wall distance ``y+``."""
    u: NDArray
    """Velocity ``u+``."""
    log_constant: float
    """Constant ``C`` of the log law ``u+ = ln(y+)/kappa + C``."""
    delta: float
    """Thickness ``delta+``."""

    @property
    def friction_coefficient(self) -> float:
        """``C_f = 2 / u_e+^2``."""
        return 2 / self.u[-1] ** 2


def turbulent_profile(re_theta: float = 1e4, a_plus: float = 26.0,
                      wake: float = 0.55) -> TurbulentProfile:
    """
    Flat plate profile at a given Reynolds number.

    Inner layer: mixing length with the damping of van Driest. Outer layer: law
    of the wake of Coles. The thickness is adjusted to obtain ``re_theta``.

    Parameters
    ----------
    re_theta : float
        Reynolds number based on the momentum thickness.
    a_plus : float
        Damping constant of van Driest. It sets the constant of the log law.
    wake : float
        Strength of the wake of Coles; 0 for a channel.
    """
    y = np.concatenate(([0.0], np.geomspace(1e-2, 2e4, 6000)))
    length = KAPPA * y * (1 - np.exp(-y / a_plus))
    inner = cumulative_trapezoid(2 / (1 + np.sqrt(1 + 4 * length**2)), y, initial=0)
    log_constant = float(np.interp(1000, y, inner) - np.log(1000) / KAPPA)

    def velocity(delta):
        eta = np.minimum(y / delta, 1)
        return (np.interp(np.minimum(y, delta), y, inner)
                + 2 * wake / KAPPA * np.sin(np.pi / 2 * eta) ** 2)

    def excess(delta):
        u = velocity(delta)
        return trapezoid(u * (1 - u / u[-1]), y) - re_theta

    delta = brentq(excess, 200, 15000)
    return TurbulentProfile(y, velocity(delta), log_constant, delta)
