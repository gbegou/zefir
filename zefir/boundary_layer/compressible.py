"""Compressible flat plate: temperature profiles, reference temperature."""

from typing import Tuple

import numpy as np
from numpy.typing import ArrayLike, NDArray
from scipy.integrate import cumulative_trapezoid

from .similarity import flat_plate


def sutherland(temperature: ArrayLike) -> NDArray:
    """Dynamic viscosity of air (Pa s), temperature in kelvins."""
    t = np.asarray(temperature, dtype=float)
    return 1.716e-5 * (t / 273.15) ** 1.5 * (273.15 + 110.4) / (110.4 + t)


def temperature_profile(mach: float, wall_ratio: float = 1.0,
                        gamma: float = 1.4) -> Tuple[NDArray, NDArray]:
    """
    Temperature across a laminar layer, for ``Pr = 1`` and ``rho mu`` constant.

    Parameters
    ----------
    mach : float
        External Mach number.
    wall_ratio : float
        Wall temperature over adiabatic wall temperature, ``T_p/T_f``.

    Returns
    -------
    y, temperature : ndarray
        ``y/delta`` (``delta`` at ``u = 0.994 u_e``) and ``T/T_e``.
    """
    plate = flat_plate(eta_max=10.0)
    eta = np.linspace(0, 10, 2001)
    u = plate.velocity(eta)
    recovery = 1 + (gamma - 1) / 2 * mach**2
    wall = wall_ratio * recovery
    # Crocco: the temperature is a function of the velocity only
    temperature = wall + (recovery - wall) * u - (recovery - 1) * u**2
    y = cumulative_trapezoid(temperature, eta, initial=0)
    return y / np.interp(plate.thickness(0.994), eta, y), temperature


def friction_ratio(mach: float, external_temperature: float, wall_ratio: float = 1.0,
                   recovery_factor: float = 0.85, turbulent: bool = False,
                   gamma: float = 1.4) -> float:
    """
    Function ``f_c``: friction coefficient over its incompressible value.

    Reference temperature of the course,
    ``T* = T_e + 0.54 (T_p - T_e) + 0.16 (T_f - T_e)``, viscosity of Sutherland.

    Parameters
    ----------
    mach : float
        External Mach number.
    external_temperature : float
        ``T_e``, in kelvins.
    wall_ratio : float
        ``T_p/T_f``, 1 for an adiabatic wall.
    recovery_factor : float
        About 0.85 in laminar flow, 0.9 in turbulent flow.
    turbulent : bool
        Law in ``Re^(-1/5)`` instead of ``Re^(-1/2)``.
    """
    te = external_temperature
    adiabatic = te * (1 + recovery_factor * (gamma - 1) / 2 * mach**2)
    reference = te + 0.54 * (wall_ratio * adiabatic - te) + 0.16 * (adiabatic - te)
    t = reference / te
    mu = float(sutherland(reference) / sutherland(te))
    return t**-0.8 * mu**0.2 if turbulent else float(np.sqrt(mu / t))
