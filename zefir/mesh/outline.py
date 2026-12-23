"""Curves given as arrays of points, shape (n, 2)."""

import numpy as np
from numpy.typing import ArrayLike, NDArray


def naca_symmetric(n: int = 81, thickness: float = 0.12) -> NDArray:
    """
    Symmetric four-digit NACA airfoil of chord 1, with a closed trailing edge.

    Goes from the trailing edge to the leading edge (index ``n - 1``) along
    ``y < 0``, and back along ``y > 0``: ``2 n - 1`` points.
    """
    x = (1 - np.cos(np.linspace(0, np.pi, n))) / 2
    y = 5 * thickness * (0.2969 * np.sqrt(x) - 0.1260 * x - 0.3516 * x**2
                         + 0.2843 * x**3 - 0.1036 * x**4)
    return np.r_[np.c_[x[::-1], -y[::-1]], np.c_[x[1:], y[1:]]]


def arc_fraction(points: ArrayLike) -> NDArray:
    """Curvilinear abscissa of each point, from 0 to 1."""
    steps = np.hypot(*np.diff(np.asarray(points, dtype=float), axis=0).T)
    s = np.r_[0, np.cumsum(steps)]
    return s / s[-1]


def sample(points: ArrayLike, s: ArrayLike) -> NDArray:
    """Points of the curve at the fractions ``s`` of its length."""
    points = np.asarray(points, dtype=float)
    fraction = arc_fraction(points)
    return np.c_[np.interp(s, fraction, points[:, 0]), np.interp(s, fraction, points[:, 1])]


def resample(points: ArrayLike, n: int) -> NDArray:
    """``n`` points evenly spaced along the curve."""
    return sample(points, np.linspace(0, 1, n))


def crossing(points: ArrayLike, a: ArrayLike, b: ArrayLike) -> float:
    """Fraction of the length where the curve crosses the line through a and b."""
    points = np.asarray(points, dtype=float)
    a, b = np.asarray(a, dtype=float), np.asarray(b, dtype=float)
    normal = np.array([-(b - a)[1], (b - a)[0]])
    d, s = (points - a) @ normal, arc_fraction(points)
    k = np.flatnonzero(np.sign(d[:-1]) != np.sign(d[1:]))
    if not len(k):
        return float(s[np.argmin(np.abs(d))])
    # Several crossings: the one closest to the segment
    middle = (points[k] + points[k + 1]) / 2
    k = k[np.argmin(np.linalg.norm(middle - (a + b) / 2, axis=1))]
    return float(s[k] + d[k] / (d[k] - d[k + 1]) * (s[k + 1] - s[k]))


def distance(points: ArrayLike, curve: ArrayLike) -> NDArray:
    """Distance from each point to the nearest point of the curve."""
    points, curve = np.atleast_2d(points), np.asarray(curve)
    return np.sqrt(((points[:, None, :] - curve[None, :, :]) ** 2).sum(-1)).min(1)
