"""
Linear advection ``du/dt + a du/dx = 0`` on a periodic domain, with ``a > 0``.

The space scheme builds the residual ``R(u)`` from the fluxes at the faces, the
time scheme marches ``du/dt = R(u)``. The two are chosen separately.
"""

from typing import Callable, Dict

import numpy as np
from numpy.typing import NDArray

from ..compressible.euler1d import minmod


# ---------------------------------------------------------------------------
# Space: value at the right face of each cell
# ---------------------------------------------------------------------------
def upwind(u: NDArray) -> NDArray:
    """First order upwind (FOU): value of the upstream cell."""
    return u


def centred(u: NDArray) -> NDArray:
    """Second order centred: mean of the two cells."""
    return 0.5 * (u + np.roll(u, -1))


def muscl(u: NDArray) -> NDArray:
    """Second order upwind with the minmod limiter."""
    return u + 0.5 * minmod(u - np.roll(u, 1), np.roll(u, -1) - u)


SCHEMES: Dict[str, Callable[[NDArray], NDArray]] = {
    "upwind": upwind,
    "centred": centred,
    "muscl": muscl,
}
"""Space schemes by name. Add an entry here to make a new one available."""


def residual(u: NDArray, dx: float, scheme: str = "upwind", a: float = 1.0) -> NDArray:
    """Flux balance ``R_i = -(F_{i+1/2} - F_{i-1/2}) / dx`` of each cell."""
    if a <= 0:
        raise ValueError("the advection speed must be positive")
    flux = a * SCHEMES[scheme](u)
    return -(flux - np.roll(flux, 1)) / dx


# ---------------------------------------------------------------------------
# Time: one step of du/dt = R(u)
# ---------------------------------------------------------------------------
def euler_explicit(u: NDArray, dt: float, rhs: Callable[[NDArray], NDArray]) -> NDArray:
    """Forward Euler, order 1."""
    return u + dt * rhs(u)


def rk3(u: NDArray, dt: float, rhs: Callable[[NDArray], NDArray]) -> NDArray:
    """Three-stage Runge-Kutta of order 3 (SSP): leaves the space error alone."""
    u1 = u + dt * rhs(u)
    u2 = 0.75 * u + 0.25 * (u1 + dt * rhs(u1))
    return u / 3 + 2 / 3 * (u2 + dt * rhs(u2))


def upwind_jacobian(n: int, dx: float, a: float = 1.0) -> NDArray:
    """Matrix ``dR/du`` of the upwind scheme: ``R(u) = J u``."""
    return a / dx * (np.roll(np.eye(n), -1, axis=1) - np.eye(n))


def euler_implicit(u: NDArray, dt: float, jacobian: NDArray) -> NDArray:
    """Backward Euler for ``R(u) = J u``: solves ``(I/dt - J) du = R(u)``."""
    return u + np.linalg.solve(np.eye(len(u)) / dt - jacobian, jacobian @ u)
