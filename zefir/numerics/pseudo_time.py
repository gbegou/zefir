"""
Steady computation by pseudo-time marching, and convergence of the residual.

Model problem: ``a du/dx = nu d2u/dx2 + s(x)`` on [0, 1], with ``u(0) = 1`` and
a wall ``u(1) = 0`` where a boundary layer forms. The mesh is refined there.
"""

from typing import NamedTuple

import numpy as np
from numpy.typing import NDArray


def stretched_faces(n: int, ratio: float = 1.08) -> NDArray:
    """Faces of ``n`` cells on [0, 1], each one ``ratio`` smaller than the last."""
    widths = ratio ** np.arange(n)[::-1]
    return np.concatenate([[0.0], np.cumsum(widths)]) / widths.sum()


class SteadyProblem(NamedTuple):
    """Discrete problem ``R(u) = M u + b = 0``."""

    x: NDArray
    """Cell centres."""
    dx: NDArray
    """Cell sizes."""
    matrix: NDArray
    source: NDArray
    local_dt: NDArray
    """Time step of each cell for a CFL number of 1."""

    def residual(self, u: NDArray) -> NDArray:
        """Flux balance of each cell."""
        return self.matrix @ u + self.source

    def solution(self) -> NDArray:
        """Solution of ``R(u) = 0``, without iterating."""
        return np.linalg.solve(self.matrix, -self.source)


def advection_diffusion(faces: NDArray, a: float = 1.0, nu: float = 0.01) -> SteadyProblem:
    """Finite volumes: upwind convection, centred diffusion, a Gaussian source."""
    x, dx = 0.5 * (faces[1:] + faces[:-1]), np.diff(faces)
    n = len(x)
    # Diffusion coefficient of each face; half a cell at the two ends
    d = nu / np.concatenate([[dx[0] / 2], np.diff(x), [dx[-1] / 2]])
    matrix = np.diag(-a - d[:-1] - d[1:]) + np.diag(a + d[1:-1], -1) + np.diag(d[1:-1], 1)
    # The upstream face of the first cell carries u(0) = 1
    source = 2.0 * np.exp(-(((x - 0.4) / 0.1) ** 2)) * dx
    source[0] += a + d[0]
    return SteadyProblem(x, dx, matrix / dx[:, None], source / dx, dx / (a + 2 * nu / dx))


class Convergence(NamedTuple):
    """History of a pseudo-time computation."""

    residual: NDArray
    """Norm of the residual over its initial value, starting at 1."""
    states: NDArray
    """Solution at each iteration."""

    @property
    def iterations(self) -> int:
        return len(self.residual) - 1


def march_to_steady(
    problem: SteadyProblem,
    cfl: float,
    implicit: bool = False,
    tolerance: float = 1e-10,
    max_iterations: int = 20000,
) -> Convergence:
    """
    Iterate from ``u = 0`` until the residual is divided by ``1/tolerance``.

    Each cell advances with its own time step, ``cfl`` times the local one.
    """
    u = np.zeros_like(problem.x)
    dt = cfl * problem.local_dt
    r = problem.residual(u)
    r0 = np.linalg.norm(r)
    if implicit:
        inverse = np.linalg.inv(np.diag(1 / dt) - problem.matrix)
    history, states = [1.0], [u]
    while history[-1] >= tolerance and len(history) <= max_iterations:
        u = u + (inverse @ r if implicit else dt * r)
        r = problem.residual(u)
        history.append(np.linalg.norm(r) / r0)
        states.append(u)
    return Convergence(np.array(history), np.array(states))
