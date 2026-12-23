"""
Air at chemical equilibrium: N2, O2, NO, N, O, without ionisation.

Partition functions: rigid rotor, harmonic oscillator, first electronic levels.
Valid up to about 9000 K, where ionisation is no longer negligible.
"""

from typing import Dict, NamedTuple, Tuple

import numpy as np
from numpy.typing import ArrayLike, NDArray

BOLTZMANN = 1.380649e-23
PLANCK = 6.62607015e-34
AVOGADRO = 6.02214076e23
ELECTRON_VOLT = 1.602176634e-19
R = BOLTZMANN * AVOGADRO

D_N2, D_O2, D_NO = 9.759, 5.115, 6.496
"""Dissociation energies (eV)."""


class _Species(NamedTuple):
    mass: float  # kg/mol
    levels: Tuple[Tuple[int, float], ...]  # degeneracy, temperature (K)
    formation: float  # eV, zero for N2 and O2 at 0 K
    rotation: float = 0.0  # K
    vibration: float = 0.0  # K
    symmetry: int = 1


SPECIES: Dict[str, _Species] = {
    "N2": _Species(28.0134e-3, ((1, 0.0),), 0.0, 2.88, 3393.0, 2),
    "O2": _Species(31.9988e-3, ((3, 0.0), (2, 11392.0), (1, 18985.0)), 0.0, 2.08, 2273.0, 2),
    "NO": _Species(30.0061e-3, ((2, 0.0), (2, 174.0)), (D_N2 + D_O2) / 2 - D_NO, 2.45, 2739.0),
    "N": _Species(14.0067e-3, ((4, 0.0), (10, 27658.0), (6, 41495.0)), D_N2 / 2),
    "O": _Species(15.9994e-3, ((5, 0.0), (3, 228.0), (1, 326.0), (5, 22830.0), (1, 48620.0)),
                  D_O2 / 2),
}


def _partition(species: _Species, t: NDArray) -> Tuple[NDArray, NDArray]:
    """ln(q/V), and molar enthalpy without the formation energy."""
    m = species.mass / AVOGADRO
    log_q = 1.5 * np.log(2 * np.pi * m * BOLTZMANN * t / PLANCK**2)
    h = 2.5 * R * t
    q = sum(g * np.exp(-level / t) for g, level in species.levels)
    log_q = log_q + np.log(q)
    h = h + R * sum(g * level * np.exp(-level / t) for g, level in species.levels) / q
    if species.rotation:
        log_q = (log_q + np.log(t / (species.symmetry * species.rotation))
                 - np.log(1 - np.exp(-species.vibration / t)))
        h = h + R * t + R * species.vibration / np.expm1(species.vibration / t)
    return log_q, h


class AirState(NamedTuple):
    """State of the mixture."""

    h: NDArray
    """Enthalpy (J/kg), zero for N2 and O2 at 0 K."""
    s: NDArray
    """Entropy (J/kg/K)."""
    mole_fractions: Dict[str, NDArray]


def equilibrium_air(temperature: ArrayLike, pressure: ArrayLike) -> AirState:
    """
    Enthalpy, entropy and composition of air.

    Parameters
    ----------
    temperature : array_like
        In kelvins, from 200 to 9000 K.
    pressure : array_like
        In pascals. Broadcast against the temperature.
    """
    t, p = np.broadcast_arrays(np.asarray(temperature, float), np.asarray(pressure, float))
    parts = {name: _partition(species, t) for name, species in SPECIES.items()}

    def dissociation(molecule, a, b, energy):
        """K = p_a p_b / p_molecule."""
        return BOLTZMANN * t * np.exp(parts[a][0] + parts[b][0] - parts[molecule][0]
                                      - energy * ELECTRON_VOLT / (BOLTZMANN * t))

    k_n2 = dissociation("N2", "N", "N", D_N2)
    k_o2 = dissociation("O2", "O", "O", D_O2)
    k_no = dissociation("NO", "N", "O", D_NO)

    def nitrogen(p_o):
        """p_N such that the partial pressures add up to p."""
        b = 1 + p_o / k_no
        c = np.maximum(p - p_o - p_o**2 / k_o2, 0)
        return 2 * c / (b + np.sqrt(b**2 + 4 * c / k_n2))

    # Bisection on ln(p_O) for 21 atoms of oxygen to 79 of nitrogen
    low, high = np.full(t.shape, -200.0), np.log(p)
    for _ in range(100):
        middle = (low + high) / 2
        p_o = np.exp(middle)
        p_n = nitrogen(p_o)
        oxygen = p_o + 2 * p_o**2 / k_o2 + p_n * p_o / k_no
        atoms = p_n + 2 * p_n**2 / k_n2 + p_n * p_o / k_no
        too_much = 79 * oxygen > 21 * atoms
        low, high = np.where(too_much, low, middle), np.where(too_much, middle, high)
    p_o = np.exp((low + high) / 2)
    p_n = nitrogen(p_o)
    partial = {"N2": p_n**2 / k_n2, "O2": p_o**2 / k_o2, "NO": p_n * p_o / k_no,
               "N": p_n, "O": p_o}

    mass = sum(partial[name] * SPECIES[name].mass for name in SPECIES)
    h = s = 0.0
    for name, species in SPECIES.items():
        log_q, h_molar = parts[name]
        pressure_k = np.maximum(partial[name], 1e-300)
        s = s + partial[name] * (R * (log_q + np.log(BOLTZMANN * t / pressure_k) + 1)
                                 + (h_molar - R * t) / t)
        h = h + partial[name] * (h_molar + species.formation * ELECTRON_VOLT * AVOGADRO)
    total = sum(partial.values())
    return AirState(h / mass, s / mass, {name: x / total for name, x in partial.items()})
