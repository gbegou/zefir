"""Quality of the cells: skewness, Delaunay criterion."""

from typing import Tuple

import numpy as np
from numpy.typing import ArrayLike, NDArray


def triangle_skewness(nodes: ArrayLike) -> float:
    """
    Size deviation: (optimal area - area) / optimal area.

    The optimal triangle is the equilateral one with the same circumscribed
    circle. 0 is the best cell, 1 a flat one.
    """
    p = np.asarray(nodes, dtype=float)
    a, b, c = (np.linalg.norm(p[i] - p[j]) for i, j in ((1, 2), (0, 2), (0, 1)))
    s = (a + b + c) / 2
    area = np.sqrt(max(s * (s - a) * (s - b) * (s - c), 0))
    if area == 0:
        return 1.0
    radius = a * b * c / (4 * area)
    optimal = 3 * np.sqrt(3) / 4 * radius**2
    return float((optimal - area) / optimal)


def angles(nodes: ArrayLike) -> NDArray:
    """Angles of a polygon, in degrees."""
    p = np.asarray(nodes, dtype=float)
    u, v = np.roll(p, -1, axis=0) - p, np.roll(p, 1, axis=0) - p
    cosine = (u * v).sum(1) / np.linalg.norm(u, axis=1) / np.linalg.norm(v, axis=1)
    return np.degrees(np.arccos(np.clip(cosine, -1, 1)))


def quad_skewness(nodes: ArrayLike) -> float:
    """Angle deviation of a quadrilateral: 0 for a rectangle, 1 for a flat cell."""
    a = angles(nodes)
    return float(max((a.max() - 90) / 90, (90 - a.min()) / 90))


def circumcircle(a: ArrayLike, b: ArrayLike, c: ArrayLike) -> Tuple[NDArray, float]:
    """Centre and radius. Delaunay: no other node inside this circle."""
    a, b, c = (np.asarray(p, dtype=float) for p in (a, b, c))
    centre = np.linalg.solve(2 * np.array([b - a, c - a]), [b @ b - a @ a, c @ c - a @ a])
    return centre, float(np.linalg.norm(a - centre))
