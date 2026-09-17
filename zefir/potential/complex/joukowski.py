"""
Joukowski transform.

Wraps a complex potential defined in the circle plane (zeta) and exposes it
in the physical plane (z) through the conformal map z = zeta + c**2 / zeta.
"""

import numpy as np

from zefir.typing import CplxNDArray, ParamType
from .base import ComplexPotential, FlowMetadata


class JoukowskiTransform(ComplexPotential):
    r"""Flow around a Joukowski profile, built from a flow around a circle.

    Given a complex potential :math:`F(\zeta)` in the circle plane, this class
    evaluates :math:`W(z) = F(\zeta(z))` in the physical plane, with

    .. math:: z = \zeta + \frac{c^2}{\zeta}

    Derivatives are obtained by the chain rule, with
    :math:`J(\zeta) = dz/d\zeta = 1 - c^2/\zeta^2`:

    .. math::
        \frac{dW}{dz} = \frac{F'}{J}, \qquad
        \frac{d^2W}{dz^2} = \frac{F'' J - F' J'}{J^3},
        \qquad J' = \frac{2c^2}{\zeta^3}

    The map is singular at :math:`\zeta = \pm c`. For a profile with a sharp
    trailing edge, the circle must pass through :math:`\zeta = +c` (trailing
    edge at :math:`z = 2c`) and enclose :math:`\zeta = -c`.

    Parameters
    ----------
    potential : ComplexPotential
        Potential defined in the zeta plane (typically uniform flow + doublet
        + vortex, all centred on ``center``).
    c : float, optional
        Joukowski parameter (default: 1.0). The chord is about 4c.
    center : tuple of float or complex, optional
        Centre of the circle in the zeta plane (default: origin). Its real
        part (negative) sets the thickness, its imaginary part the camber.
    radius : float, optional
        Radius of the circle. Defaults to ``|c - center|``, i.e. the circle
        passes through the trailing-edge critical point ``zeta = c``.

    Notes
    -----
    The inverse map has two roots, :math:`\zeta_1 \zeta_2 = c^2`. For a point
    in the fluid, exactly one of them lies outside the circle, and that is the
    one kept. Points inside the profile (both roots inside the circle) give
    NaN.

    Examples
    --------
    >>> import numpy as np
    >>> from zefir.potential import (
    ...     PotentialSuperposition, UniformFlow, DoubletFlow)
    >>> c, center = 1.0, (-0.1, 0.1)
    >>> jouk_circle = PotentialSuperposition()
    >>> # ... uniform + doublet (+ Kutta vortex) centred on `center` ...
    >>> flow = JoukowskiTransform(jouk_circle, c=c, center=center)
    >>> x, y = np.meshgrid(np.linspace(-4, 4, 200), np.linspace(-2, 2, 100))
    >>> W = flow(x + 1j * y)
    >>> u_minus_iv = flow(x + 1j * y, deriv=1)
    >>> profile = flow.contour()
    """

    metadata = FlowMetadata(
        "Joukowski Transform",
        {
            "c": {
                "type": ParamType.FLOAT,
                "default": 1.0,
                "min": 0.1,
                "max": 2.0,
                "label": "Joukowski parameter c",
            },
        },
    )

    def __init__(
        self,
        potential: ComplexPotential,
        c: float = 1.0,
        center: tuple[float, float] | complex = (0.0, 0.0),
        radius: float | None = None,
    ):
        super().__init__()
        self.potential = potential
        self.c = c
        self.center = center
        self._radius = radius

    # ------------------------------------------------------------------
    # Parameters
    # ------------------------------------------------------------------
    @property
    def center(self) -> complex:
        """Centre of the circle in the zeta plane."""
        return self._center

    @center.setter
    def center(self, value: tuple[float, float] | complex):
        if isinstance(value, tuple):
            value = complex(*value)
        self._center = complex(value)

    @property
    def radius(self) -> float:
        """Radius of the circle (through zeta = c unless set explicitly)."""
        if self._radius is None:
            return abs(self.c - self._center)
        return self._radius

    @radius.setter
    def radius(self, value: float | None):
        self._radius = value

    # ------------------------------------------------------------------
    # Mapping
    # ------------------------------------------------------------------
    def forward(self, zeta: CplxNDArray) -> CplxNDArray:
        """Map zeta-plane points to the physical plane."""
        return zeta + self.c**2 / zeta

    def inverse(self, z: CplxNDArray) -> CplxNDArray:
        """Map physical-plane points back to the zeta plane (fluid branch)."""
        z = np.asarray(z, dtype=complex)
        c = self.c
        # Product of principal roots: branch cut on [-2c, 2c], zeta ~ z at inf
        s = np.sqrt(z - 2 * c) * np.sqrt(z + 2 * c)
        zeta1 = 0.5 * (z + s)
        zeta2 = c**2 / zeta1  # other root, without cancellation
        d1 = np.abs(zeta1 - self._center)
        d2 = np.abs(zeta2 - self._center)
        zeta = np.where(d1 >= d2, zeta1, zeta2)
        inside = np.maximum(d1, d2) < self.radius * (1 - 1e-12)
        return np.where(inside, np.nan + 1j * np.nan, zeta)

    def contour(self, n: int = 200) -> CplxNDArray:
        """Points on the profile surface (image of the circle)."""
        theta = np.linspace(0.0, 2 * np.pi, n)
        return self.forward(self._center + self.radius * np.exp(1j * theta))

    # ------------------------------------------------------------------
    # Potential
    # ------------------------------------------------------------------
    def __call__(self, z: CplxNDArray, deriv: int = 0) -> CplxNDArray:
        """Complex potential (or its z-derivatives) in the physical plane.

        Parameters
        ----------
        z : CplxNDArray
            Points in the physical plane.
        deriv : int, optional
            0: W, 1: dW/dz = u - iv, 2: d2W/dz2 (default: 0).

        Returns
        -------
        CplxNDArray
            Values at z. Infinite or NaN at the critical points zeta = +-c
            (even where the limit is finite, e.g. a Kutta trailing edge).
        """
        zeta = self.inverse(z)
        if deriv == 0:
            return self.potential(zeta)

        c2 = self.c**2
        with np.errstate(divide="ignore", invalid="ignore"):
            J1 = 1.0 - c2 / zeta**2
            F1 = self.potential(zeta, deriv=1)
            if deriv == 1:
                return F1 / J1
            if deriv == 2:
                J2 = 2.0 * c2 / zeta**3
                F2 = self.potential(zeta, deriv=2)
                return (F2 * J1 - F1 * J2) / J1**3
        raise ValueError(f"deriv must be 0, 1 or 2, got {deriv}")