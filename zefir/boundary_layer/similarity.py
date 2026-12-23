"""
Self-similar laminar boundary layers: Blasius, Falkner-Skan, Levy-Lees.

Convention of the course: ``f''' + f f'' + beta (1 - f'^2) = 0``, where
``f'(eta) = u/u_e`` and ``beta`` is the Hartree parameter. The Blasius profile
is ``beta = 0``, with ``f''(0) = 0.4696``.
"""

from typing import Dict, Iterable, NamedTuple, Tuple

import numpy as np
from numpy.typing import ArrayLike, NDArray
from scipy.integrate import solve_bvp, trapezoid
from scipy.optimize import brentq

BETA_SEPARATION = -0.19884
"""Hartree parameter of the profile with zero wall shear."""


class Profile(NamedTuple):
    """A self-similar profile. ``solution(eta)`` returns f, f', f''... at eta."""

    beta: float
    solution: object
    eta_max: float

    def velocity(self, eta: ArrayLike) -> NDArray:
        """``u/u_e``, constant beyond the end of the computation."""
        return self.solution(np.minimum(eta, self.eta_max))[1]

    def enthalpy(self, eta: ArrayLike) -> NDArray:
        """``h_i/h_ie`` (Levy-Lees profiles only)."""
        return self.solution(np.minimum(eta, self.eta_max))[3]

    @property
    def wall_shear(self) -> float:
        """``f''(0)``, negative in a reversed flow."""
        return float(self.solution(0.0)[2])

    def thickness(self, ratio: float = 0.99) -> float:
        """``eta`` where ``u/u_e`` reaches ``ratio``."""
        return brentq(lambda eta: self.solution(eta)[1] - ratio, 0.2, self.eta_max)

    @property
    def displacement(self) -> float:
        """Integral of ``1 - f'``."""
        eta = np.linspace(0, self.eta_max, 4001)
        return float(trapezoid(1 - self.velocity(eta), eta))

    @property
    def momentum(self) -> float:
        """Integral of ``f' (1 - f')``."""
        eta = np.linspace(0, self.eta_max, 4001)
        u = self.velocity(eta)
        return float(trapezoid(u * (1 - u), eta))


def _solve(equations, conditions, x, y, tol, name, p=None):
    s = solve_bvp(equations, conditions, x, y, p=p, tol=tol, max_nodes=100000)
    if not s.success:
        raise RuntimeError(f"{name}: {s.message}")
    return s


def _falkner_skan(beta, x, y, f_wall=0.0):
    return _solve(
        lambda eta, f: np.vstack((f[1], f[2], -f[0] * f[2] - beta * (1 - f[1] ** 2))),
        lambda wall, far: np.array([wall[0] - f_wall, wall[1], far[1] - 1]),
        x, y, 1e-7, f"Falkner-Skan, beta = {beta:.4g}")


def _follow(targets, beta, s, step):
    """Continuation in beta: each profile starts from its neighbour."""
    found = {}
    for target in targets:
        for b in np.linspace(beta, target, max(2, int(abs(target - beta) / step) + 2))[1:]:
            s = _falkner_skan(b, s.x, s.y)
        beta, found[target] = target, s
    return found


def _blasius(eta_max):
    x = np.linspace(0, eta_max, 400)
    y = np.vstack((x - np.tanh(x), np.tanh(x), 1 / np.cosh(x) ** 2))
    return _falkner_skan(0.0, x, y)


def falkner_skan(attached: Iterable[float] = (), reversed_flow: Iterable[float] = (),
                 eta_max: float = 18.0) -> Dict[Tuple[str, float], Profile]:
    """
    Falkner-Skan profiles of the attached and of the reversed-flow branches.

    Two profiles exist for ``BETA_SEPARATION < beta < 0``: the attached one, and
    the one found by Stewartson, with a reversed flow at the wall.

    Parameters
    ----------
    attached : iterable of float
        ``beta >= -0.19``, or :data:`BETA_SEPARATION` for the zero shear profile.
    reversed_flow : iterable of float
        ``-0.19 <= beta < 0`` on the second branch.
    eta_max : float
        End of the computation, where ``f' = 1``.

    Returns
    -------
    dict
        Profiles, with keys ``("attached", beta)`` and ``("reversed", beta)``.
    """
    attached, reversed_flow = list(attached), list(reversed_flow)
    for b in attached:
        if b < -0.19 and b != BETA_SEPARATION:
            raise ValueError("attached profiles: beta >= -0.19 or BETA_SEPARATION")
    if any(not -0.19 <= b < 0 for b in reversed_flow):
        raise ValueError("reversed profiles: -0.19 <= beta < 0")

    blasius = _blasius(eta_max)
    found = {}
    accelerated = sorted(b for b in attached if b >= 0)
    decelerated = sorted((b for b in attached if -0.19 <= b < 0), reverse=True)
    for targets, step in ((accelerated, 0.2), (decelerated, 0.01)):
        for b, s in _follow(targets, 0.0, blasius, step).items():
            found["attached", b] = s

    if reversed_flow or BETA_SEPARATION in attached:
        # Around separation beta(f''(0)) has a minimum: impose f''(0), beta is
        # then the unknown, and the computation goes round to the other branch.
        s = _follow([-0.19], 0.0, blasius, 0.01)[-0.19]
        x, y, beta = s.x, s.y, -0.19
        shears = np.concatenate((np.linspace(s.y[2, 0], 0, 8), np.linspace(0, -0.06, 8)[1:]))
        for shear in shears:
            s = _solve(
                lambda eta, f, p: np.vstack(
                    (f[1], f[2], -f[0] * f[2] - p[0] * (1 - f[1] ** 2))),
                lambda wall, far, p: np.array(
                    [wall[0], wall[1], wall[2] - shear, far[1] - 1]),
                x, y, 1e-7, f"reversed branch, f''(0) = {shear:.3g}", p=[beta])
            x, y, beta = s.x, s.y, s.p[0]
            if shear == 0 and BETA_SEPARATION in attached:
                found["attached", BETA_SEPARATION] = s
        for b, s in _follow(sorted(reversed_flow), beta, s, 0.005).items():
            found["reversed", b] = s
    return {key: Profile(key[1], s.sol, s.x[-1]) for key, s in found.items()}


def flat_plate(f_wall: float = 0.0, eta_max: float = 18.0) -> Profile:
    """Blasius profile, with suction (``f_wall > 0``) or blowing (``f_wall < 0``)."""
    s = _blasius(eta_max)
    if f_wall:
        for f in np.linspace(0, f_wall, max(2, int(abs(f_wall) / 0.1) + 2))[1:]:
            s = _falkner_skan(0.0, s.x, s.y, f)
    return Profile(0.0, s.sol, s.x[-1])


def levy_lees(betas: Iterable[float], mach: float, prandtl: float = 0.72,
              gamma: float = 1.4, eta_max: float = 10.0) -> Dict[float, Profile]:
    """
    Compressible self-similar profiles on an adiabatic wall.

    ``rho mu`` is constant across the layer. The unknowns are ``f`` and the
    stagnation enthalpy ratio ``g = h_i/h_ie``.

    Returns
    -------
    dict
        Profiles by value of ``beta``.
    """
    k = (gamma - 1) * mach**2 / (1 + (gamma - 1) / 2 * mach**2)

    def equations(b):
        def right_hand_side(eta, y):
            f, fp, fpp, g, gp = y
            fppp = -f * fpp - b * (g - fp**2)
            gpp = -prandtl * f * gp + (1 - prandtl) * k * (fp * fppp + fpp**2)
            return np.vstack((fp, fpp, fppp, gp, gpp))
        return right_hand_side

    def conditions(wall, far):
        return np.array([wall[0], wall[1], far[1] - 1, wall[4], far[3] - 1])

    x0 = np.linspace(0, eta_max, 300)
    y0 = np.vstack((x0 - np.tanh(x0), np.tanh(x0), 1 / np.cosh(x0) ** 2,
                    np.ones_like(x0), np.zeros_like(x0)))
    betas, found = list(betas), {}
    for branch in (sorted(b for b in betas if b >= 0),
                   sorted((b for b in betas if b < 0), reverse=True)):
        x, y, start = x0, y0, 0.0
        for target in branch:
            for b in np.linspace(start, target, max(2, int(abs(target - start) / 0.05) + 2)):
                s = _solve(equations(b), conditions, x, y, 1e-6, f"Levy-Lees, beta = {b:.4g}")
                x, y = s.x, s.y
            start, found[target] = target, Profile(target, s.sol, s.x[-1])
    return found
