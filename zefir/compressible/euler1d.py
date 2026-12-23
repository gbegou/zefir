"""
Finite volume schemes for the 1D Euler equations.

The update of a cell is written as in the course,

    W_i^{n+1} = W_i^n - dt/dx (F*_{i+1/2} - F*_{i-1/2}),

and a scheme is the choice of the numerical flux ``F*`` (:data:`FLUXES`), with
or without a limited linear reconstruction of the states (MUSCL).
"""

from typing import Callable, Dict, Iterator, NamedTuple, Tuple

import numpy as np
from numpy.typing import ArrayLike, NDArray

from .riemann import GAMMA, exact_riemann


# ---------------------------------------------------------------------------
# States and physical flux
# ---------------------------------------------------------------------------
def to_conservative(w: NDArray, gamma: float = GAMMA) -> NDArray:
    """``(rho, u, p)`` to ``(rho, rho u, rho E)``."""
    rho, u, p = w[..., 0], w[..., 1], w[..., 2]
    return np.stack([rho, rho * u, p / (gamma - 1) + 0.5 * rho * u**2], axis=-1)


def to_primitive(q: NDArray, gamma: float = GAMMA) -> NDArray:
    """``(rho, rho u, rho E)`` to ``(rho, u, p)``."""
    rho, momentum, energy = q[..., 0], q[..., 1], q[..., 2]
    u = momentum / rho
    return np.stack([rho, u, (gamma - 1) * (energy - 0.5 * rho * u**2)], axis=-1)


def euler_flux(w: NDArray, gamma: float = GAMMA) -> NDArray:
    """Physical flux ``(rho u, rho u^2 + p, rho u h_i)`` of a primitive state."""
    rho, u, p = w[..., 0], w[..., 1], w[..., 2]
    energy = p / (gamma - 1) + 0.5 * rho * u**2
    return np.stack([rho * u, rho * u**2 + p, u * (energy + p)], axis=-1)


def sound_speed(w: NDArray, gamma: float = GAMMA) -> NDArray:
    """Speed of sound of a primitive state."""
    return np.sqrt(gamma * w[..., 2] / w[..., 0])


# ---------------------------------------------------------------------------
# Numerical fluxes: F*(W_L, W_R)
# ---------------------------------------------------------------------------
def lax_friedrichs_flux(wl, wr, dx_dt, gamma=GAMMA):
    """Centred flux with the largest stable artificial viscosity (Lax, 1954)."""
    jump = to_conservative(wr, gamma) - to_conservative(wl, gamma)
    return 0.5 * (euler_flux(wl, gamma) + euler_flux(wr, gamma)) - 0.5 * dx_dt * jump


def godunov_flux(wl, wr, dx_dt=None, gamma=GAMMA):
    """Flux of the exact Riemann solution at the face (Godunov, 1959)."""
    return euler_flux(exact_riemann(wl, wr, 0.0, gamma), gamma)


def van_leer_flux(wl, wr, dx_dt=None, gamma=GAMMA):
    """Flux vector splitting: right-going waves of L, left-going waves of R (1982)."""

    def split(w, sign):
        rho, u, _ = w[..., 0], w[..., 1], w[..., 2]
        a = sound_speed(w, gamma)
        mach = u / a
        mass = sign * rho * a * (mach + sign) ** 2 / 4
        c = (gamma - 1) * u + sign * 2 * a
        subsonic = np.stack(
            [mass, mass * c / gamma, mass * c**2 / (2 * (gamma**2 - 1))], axis=-1)
        full = (sign * mach >= 1)[..., None]
        none = (sign * mach <= -1)[..., None]
        return np.where(full, euler_flux(w, gamma), np.where(none, 0.0, subsonic))

    return split(wl, +1) + split(wr, -1)


FLUXES: Dict[str, Callable] = {
    "lax-friedrichs": lax_friedrichs_flux,
    "van-leer": van_leer_flux,
    "godunov": godunov_flux,
}
"""Numerical fluxes by name. Add an entry here to make a new scheme available."""


# ---------------------------------------------------------------------------
# Reconstruction and time marching
# ---------------------------------------------------------------------------
def minmod(a: ArrayLike, b: ArrayLike) -> NDArray:
    """Smallest slope of the two, or zero if their signs differ."""
    a, b = np.asarray(a, dtype=float), np.asarray(b, dtype=float)
    return np.where(a * b <= 0, 0.0, np.where(np.abs(a) < np.abs(b), a, b))


def _face_states(w, dt_dx, muscl, gamma):
    """States on the left and on the right of every face, ends included."""
    # Two ghost cells on each side: the waves leave the tube freely
    padded = np.concatenate([w[:1], w[:1], w, w[-1:], w[-1:]])
    if not muscl:
        return padded[1:-2], padded[2:-1]
    cells = padded[1:-1]
    slope = minmod(cells - padded[:-2], padded[2:] - cells)
    rho, u, p = cells.T
    s_rho, s_u, s_p = slope.T
    # Half a time step in each cell (MUSCL-Hancock): order 2 in time
    half = -0.5 * dt_dx * np.stack(
        [u * s_rho + rho * s_u, u * s_u + s_p / rho, gamma * p * s_u + u * s_p], axis=-1)
    return (cells + 0.5 * slope + half)[:-1], (cells - 0.5 * slope + half)[1:]


def march(
    w: NDArray,
    dx: float,
    t_end: float,
    flux: str = "godunov",
    muscl: bool = False,
    cfl: float = 0.8,
    gamma: float = GAMMA,
    startup_steps: int = 0,
) -> Iterator[Tuple[float, NDArray]]:
    """
    March a 1D flow in time, one step at a time.

    Parameters
    ----------
    w : ndarray, shape (n, 3)
        Primitive state of each cell.
    dx : float
        Cell size.
    t_end : float
        Duration to march. The last step is shortened to end there exactly.
    flux : str
        Name of a numerical flux in :data:`FLUXES`.
    muscl : bool
        Limited linear reconstruction (order 2) instead of constant cells.
    cfl : float
        CFL number, at most 1.
    gamma : float
        Ratio of specific heats.
    startup_steps : int
        Number of initial steps taken with a CFL number five times smaller,
        useful when the initial jump is very strong.

    Yields
    ------
    t : float
        Time.
    w : ndarray, shape (n, 3)
        Primitive state at this time, starting with the initial one.
    """
    if flux not in FLUXES:
        raise ValueError(f"unknown flux {flux!r}, choose among {sorted(FLUXES)}")
    if not 0 < cfl <= 1:
        raise ValueError("the CFL number must be between 0 and 1")
    numerical_flux = FLUXES[flux]
    w = np.array(w, dtype=float)
    q = to_conservative(w, gamma)
    t, steps = 0.0, 0
    yield t, w
    while t < t_end * (1 - 1e-12):
        speed = np.max(np.abs(w[:, 1]) + sound_speed(w, gamma))
        dt = (0.2 if steps < startup_steps else 1.0) * cfl * dx / speed
        dt = min(dt, t_end - t)
        wl, wr = _face_states(w, dt / dx, muscl, gamma)
        f = numerical_flux(wl, wr, dx / dt, gamma)
        q = q - dt / dx * (f[1:] - f[:-1])
        w = to_primitive(q, gamma)
        t += dt
        steps += 1
        yield t, w


class ShockTube(NamedTuple):
    """Every time step of a shock tube computation."""

    x: NDArray
    """Cell centres, shape (n,)."""
    times: NDArray
    """Time of each step, shape (steps + 1,)."""
    history: NDArray
    """Primitive states ``(rho, u, p)``, shape (steps + 1, n, 3)."""

    @property
    def w(self) -> NDArray:
        """Primitive states at the final time, shape (n, 3)."""
        return self.history[-1]


def shock_tube(
    left: ArrayLike,
    right: ArrayLike,
    t: float,
    n: int = 100,
    domain: Tuple[float, float] = (0.0, 1.0),
    x0: float = 0.5,
    **options,
) -> ShockTube:
    """
    Compute a shock tube.

    Parameters
    ----------
    left, right : array_like, shape (3,)
        Primitive states ``(rho, u, p)`` on each side of the diaphragm.
    t : float
        Final time.
    n : int
        Number of cells.
    domain : tuple of float
        Ends of the tube.
    x0 : float
        Position of the diaphragm.
    **options
        Passed to :func:`march` (``flux``, ``muscl``, ``cfl``, ``gamma``...).
    """
    dx = (domain[1] - domain[0]) / n
    x = domain[0] + (np.arange(n) + 0.5) * dx
    w = np.where((x < x0)[:, None], left, right).astype(float)
    times, history = zip(*march(w, dx, t, **options))
    return ShockTube(x, np.array(times), np.array(history))
