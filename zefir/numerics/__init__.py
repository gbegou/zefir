"""Numerical methods on 1D model equations: space, time, steady residual."""

from .advection import (
    SCHEMES,
    euler_explicit,
    euler_implicit,
    residual,
    rk3,
    upwind_jacobian,
)
from .pseudo_time import (
    Convergence,
    SteadyProblem,
    advection_diffusion,
    march_to_steady,
    stretched_faces,
)

__all__ = [
    "SCHEMES",
    "Convergence",
    "SteadyProblem",
    "advection_diffusion",
    "euler_explicit",
    "euler_implicit",
    "march_to_steady",
    "residual",
    "rk3",
    "stretched_faces",
    "upwind_jacobian",
]
