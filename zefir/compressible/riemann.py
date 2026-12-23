"""
Exact solution of the Riemann problem for the 1D Euler equations.

A primitive state is an array ``(rho, u, p)`` stored along the last axis, so
the functions below solve one problem or many at once (one per mesh face).

Reference: E. F. Toro, *Riemann Solvers and Numerical Methods for Fluid
Dynamics*, Springer, 2009, chapter 4.
"""

from typing import Tuple

import numpy as np
from numpy.typing import ArrayLike, NDArray

GAMMA = 1.4
"""Default ratio of specific heats (air)."""

SOD_LEFT = (1.0, 0.0, 1.0e5)
"""Left state of the shock tube used in the course, in SI units."""

SOD_RIGHT = (0.125, 0.0, 1.0e4)
"""Right state of the shock tube used in the course, in SI units."""


def _split(w: ArrayLike) -> Tuple[NDArray, NDArray, NDArray]:
    w = np.asarray(w, dtype=float)
    if w.shape[-1] != 3:
        raise ValueError("a state is (rho, u, p) along the last axis")
    return w[..., 0], w[..., 1], w[..., 2]


def _wave(p, rho_k, p_k, a_k, g):
    """Velocity change across the wave on side k, and its derivative in p."""
    # Shock (Rankine-Hugoniot)
    A, B = 2 / ((g + 1) * rho_k), (g - 1) / (g + 1) * p_k
    root = np.sqrt(A / (p + B))
    shock = (p - p_k) * root
    d_shock = root * (1 - (p - p_k) / (2 * (B + p)))
    # Rarefaction (isentropic)
    fan = 2 * a_k / (g - 1) * ((p / p_k) ** ((g - 1) / (2 * g)) - 1)
    d_fan = (p / p_k) ** (-(g + 1) / (2 * g)) / (rho_k * a_k)
    is_shock = p > p_k
    return np.where(is_shock, shock, fan), np.where(is_shock, d_shock, d_fan)


def star_state(
    left: ArrayLike, right: ArrayLike, gamma: float = GAMMA
) -> Tuple[NDArray, NDArray]:
    """
    Pressure and velocity between the two nonlinear waves.

    Parameters
    ----------
    left, right : array_like, shape (..., 3)
        Primitive states ``(rho, u, p)``.
    gamma : float
        Ratio of specific heats.

    Returns
    -------
    p_star, u_star : ndarray
        Pressure and velocity on both sides of the contact discontinuity.

    Raises
    ------
    ValueError
        If the two states move apart fast enough to create a vacuum.
    """
    rl, ul, pl = _split(left)
    rr, ur, pr = _split(right)
    al, ar = np.sqrt(gamma * pl / rl), np.sqrt(gamma * pr / rr)
    if np.any(2 * (al + ar) / (gamma - 1) <= ur - ul):
        raise ValueError("these states create a vacuum: no star state")

    p = 0.5 * (pl + pr)
    floor = 1e-12 * np.minimum(pl, pr)
    for _ in range(100):  # Newton iterations on the pressure
        fl, dl = _wave(p, rl, pl, al, gamma)
        fr, dr = _wave(p, rr, pr, ar, gamma)
        p_new = np.maximum(floor, p - (fl + fr + ur - ul) / (dl + dr))
        converged = np.all(np.abs(p_new - p) <= 1e-10 * p)
        p = p_new
        if converged:
            break
    fl, _ = _wave(p, rl, pl, al, gamma)
    fr, _ = _wave(p, rr, pr, ar, gamma)
    return p, 0.5 * (ul + ur) + 0.5 * (fr - fl)


def _left_side(rho, u, p, a, p_star, u_star, xi, g):
    """State between the left state and the contact discontinuity."""
    ratio, mu = p_star / p, (g - 1) / (g + 1)
    # Shock
    speed = u - a * np.sqrt((g + 1) / (2 * g) * ratio + (g - 1) / (2 * g))
    rho_shock = rho * (ratio + mu) / (mu * ratio + 1)
    # Rarefaction fan, from xi = u - a to xi = u_star - a_star
    a_star = a * ratio ** ((g - 1) / (2 * g))
    a_fan = np.maximum(2 / (g + 1) * (a + (g - 1) / 2 * (u - xi)), 0)
    in_fan = [
        rho * (a_fan / a) ** (2 / (g - 1)),
        2 / (g + 1) * (a + (g - 1) / 2 * u + xi),
        p * (a_fan / a) ** (2 * g / (g - 1)),
    ]
    behind_fan = [rho * ratio ** (1 / g), u_star, p_star]

    shock = p_star > p
    cases = [
        np.where(shock, xi < speed, xi < u - a),
        shock,
        xi > u_star - a_star,
    ]
    return [
        np.select(cases, [undisturbed, shocked, tail], fan)
        for undisturbed, shocked, tail, fan in zip(
            [rho, u, p], [rho_shock, u_star, p_star], behind_fan, in_fan
        )
    ]


def exact_riemann(
    left: ArrayLike, right: ArrayLike, xi: ArrayLike, gamma: float = GAMMA
) -> NDArray:
    """
    Exact solution of the Riemann problem at ``xi = x / t``.

    Parameters
    ----------
    left, right : array_like, shape (..., 3)
        Primitive states ``(rho, u, p)`` on each side of ``x = 0`` at ``t = 0``.
    xi : array_like
        Values of ``x / t``. Broadcast against the leading axes of the states.
    gamma : float
        Ratio of specific heats.

    Returns
    -------
    ndarray, shape (..., 3)
        Primitive state at each value of ``xi``.

    Examples
    --------
    Star region of Sod's problem:

    >>> import numpy as np
    >>> w = exact_riemann((1, 0, 1), (0.125, 0, 0.1), 0.0)
    >>> np.round(w, 5).tolist()
    [0.42632, 0.92745, 0.30313]
    """
    p_star, u_star = star_state(left, right, gamma)
    states = _split(left), _split(right)
    arrays = np.broadcast_arrays(np.asarray(xi, dtype=float), p_star, u_star,
                                 *states[0], *states[1])
    xi, p_star, u_star, rl, ul, pl, rr, ur, pr = arrays
    al, ar = np.sqrt(gamma * pl / rl), np.sqrt(gamma * pr / rr)

    on_left = _left_side(rl, ul, pl, al, p_star, u_star, xi, gamma)
    # The right side is the left side seen in a mirror: x -> -x, u -> -u
    rho, u, p = _left_side(rr, -ur, pr, ar, p_star, -u_star, -xi, gamma)
    left_of_contact = (xi <= u_star)[..., None]
    return np.where(left_of_contact, np.stack(on_left, axis=-1),
                    np.stack([rho, -u, p], axis=-1))
