"""First Stokes problem: a plate suddenly set in motion under a fluid at rest."""

import numpy as np
from numpy.typing import ArrayLike, NDArray
from scipy.special import erfc, erfcinv


def stokes_velocity(y: ArrayLike, t: float, nu: float, plate_speed: float = 1.0) -> NDArray:
    """
    Velocity ``U erfc(eta)``, with ``eta = y / (2 sqrt(nu t))``.

    Parameters
    ----------
    y : array_like
        Distance to the plate.
    t : float
        Time since the plate started. At 0, only the plate moves.
    nu : float
        Kinematic viscosity.
    plate_speed : float
        Velocity of the plate; 1 gives the dimensionless profile.
    """
    y = np.asarray(y, dtype=float)
    if t <= 0:
        return np.where(y <= 0, plate_speed, 0.0)
    return plate_speed * erfc(y / (2 * np.sqrt(nu * t)))


def stokes_thickness(t: ArrayLike, nu: float, fraction: float = 0.01) -> NDArray:
    """Distance where the velocity is ``fraction`` of the plate speed: ``3.64 sqrt(nu t)``."""
    return 2 * erfcinv(fraction) * np.sqrt(nu * np.asarray(t, dtype=float))


def stokes_wall_stress(t: ArrayLike, nu: float, rho: float, plate_speed: float) -> NDArray:
    """Shear stress ``mu du/dy`` at the plate, equal to ``-mu U / sqrt(pi nu t)``."""
    return -rho * plate_speed * np.sqrt(nu / (np.pi * np.asarray(t, dtype=float)))
