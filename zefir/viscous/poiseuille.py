"""Poiseuille flow between two coaxial cylinders, with its plane and pipe limits."""

from dataclasses import dataclass

import numpy as np
from numpy.typing import ArrayLike, NDArray


@dataclass(frozen=True)
class AnnularPoiseuille:
    """
    Steady laminar flow between two fixed coaxial cylinders.

    Parameters
    ----------
    r1, r2 : float
        Radii of the inner and outer cylinders, ``0 < r1 < r2``.
    gradient : float
        Pressure drop per unit length ``G = (P_0 - P_L) / L``.
    mu : float
        Dynamic viscosity.
    """

    r1: float
    r2: float
    gradient: float = 1.0
    mu: float = 1.0

    def __post_init__(self):
        if not 0 < self.r1 < self.r2:
            raise ValueError("the radii must satisfy 0 < r1 < r2")

    @property
    def _log_factor(self) -> float:
        """``(r2^2 - r1^2) / ln(r2 / r1)``."""
        return (self.r2**2 - self.r1**2) / np.log(self.r2 / self.r1)

    def velocity(self, r: ArrayLike) -> NDArray:
        """Axial velocity."""
        r = np.asarray(r, dtype=float)
        return self.gradient / (4 * self.mu) * (
            self.r2**2 - r**2 + self._log_factor * np.log(r / self.r2))

    def shear_stress(self, r: ArrayLike) -> NDArray:
        """``mu dv/dr``. It does not depend on the viscosity."""
        r = np.asarray(r, dtype=float)
        return self.gradient / 4 * (self._log_factor / r - 2 * r)

    @property
    def r_max(self) -> float:
        """Radius of the maximum velocity, where the shear stress is zero."""
        return float(np.sqrt(self._log_factor / 2))

    @property
    def flow_rate(self) -> float:
        """Volume flow rate."""
        a2, b2 = self.r1**2, self.r2**2
        return float(np.pi * self.gradient / (8 * self.mu)
                     * (b2 - a2) * (b2 + a2 - self._log_factor))


def plane_flow_rate(height: float, width: float, gradient: float = 1.0, mu: float = 1.0) -> float:
    """Flow rate of the plane Poiseuille flow, ``G h^3 / (12 mu)`` per unit width."""
    return width * gradient * height**3 / (12 * mu)


def pipe_flow_rate(radius: float, gradient: float = 1.0, mu: float = 1.0) -> float:
    """Flow rate in a circular pipe, ``pi G R^4 / (8 mu)``."""
    return np.pi * gradient * radius**4 / (8 * mu)
