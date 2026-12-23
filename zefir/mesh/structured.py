"""
Structured meshes: arrays of nodes, shape (nj, ni, 2).

Point distributions go from 0 to 1 and refine the mesh near walls. A block is
filled by transfinite interpolation, then smoothed by elliptic equations.
"""


import numpy as np

from .outline import arc_fraction, sample


def geometric(n, ratio):
    """``n`` points whose spacing is multiplied by ``ratio`` at each cell."""
    if abs(ratio - 1) < 1e-9:
        return np.linspace(0, 1, n)
    return (ratio ** np.arange(n) - 1) / (ratio ** (n - 1) - 1)


def two_sided(n, strength=2.0):
    """``n`` points refined at both ends (hyperbolic tangent)."""
    return (np.tanh(strength * np.linspace(-1, 1, n)) / np.tanh(strength) + 1) / 2


def transfinite(bottom, top, left, right):
    """
    Fill a block from its four sides.

    ``bottom`` and ``top`` have ``ni`` points, ``left`` and ``right`` ``nj``;
    the corners are shared.
    """
    bottom, top, left, right = (np.asarray(c, dtype=float) for c in (bottom, top, left, right))
    s_bottom, s_top = arc_fraction(bottom)[None, :, None], arc_fraction(top)[None, :, None]
    t_left, t_right = arc_fraction(left)[:, None, None], arc_fraction(right)[:, None, None]
    t = t_left * (1 - s_bottom) + t_right * s_bottom
    s = s_bottom * (1 - t) + s_top * t
    corners = ((1 - s) * (1 - t) * bottom[0] + s * (1 - t) * bottom[-1]
               + (1 - s) * t * top[0] + s * t * top[-1])
    return ((1 - t) * bottom[None] + t * top[None]
            + (1 - s) * left[:, None] + s * right[:, None] - corners)


def smooth(nodes, iterations=200, periodic=False):
    """Elliptic smoothing (Winslow) of the inner nodes, periodic in i or not."""
    x = nodes.copy()
    for _ in range(iterations):
        e = np.concatenate([x[:, -2:-1], x, x[:, 1:2]], axis=1) if periodic else x
        d_i = (e[1:-1, 2:] - e[1:-1, :-2]) / 2
        d_j = (e[2:, 1:-1] - e[:-2, 1:-1]) / 2
        a = (d_j**2).sum(-1)[..., None]
        g = (d_i**2).sum(-1)[..., None]
        b = (d_i * d_j).sum(-1)[..., None]
        cross = (e[2:, 2:] - e[2:, :-2] - e[:-2, 2:] + e[:-2, :-2]) / 4
        new = (a * (e[1:-1, 2:] + e[1:-1, :-2]) + g * (e[2:, 1:-1] + e[:-2, 1:-1])
               - 2 * b * cross) / (2 * (a + g) + 1e-30)
        if periodic:
            x[1:-1, :] = new
            x[:, -1] = x[:, 0]
        else:
            x[1:-1, 1:-1] = new
    return x


def redistribute(nodes, s):
    """Move the nodes along each j line to the fractions ``s`` of its length."""
    return np.stack([sample(nodes[:, i], s) for i in range(nodes.shape[1])], axis=1)


def between(inner, outer, inner_anchors, outer_anchors, counts, distributions=None, nj=20,
            wall_ratio=1.2, iterations=300, periodic=False, straight_ends=False):
    """
    C or O mesh between two curves.

    The curves are cut at matching anchors (fractions of their length); the
    segment ``k`` gets ``counts[k]`` nodes.

    Parameters
    ----------
    distributions : sequence of ndarray or None
        Point distribution of each segment of the inner curve, even if None.
    wall_ratio : float
        Growth ratio of the cells from the inner curve.
    straight_ends : bool
        The first and last segments (wake) are joined by vertical lines.
    """
    distributions = distributions or [None] * len(counts)
    sides = []
    for curve, anchors, use in ((inner, inner_anchors, True),
                                (outer, outer_anchors, straight_ends)):
        parts = []
        for k, n in enumerate(counts):
            d = distributions[k] if use and distributions[k] is not None else np.linspace(0, 1, n)
            part = sample(curve, anchors[k] + (anchors[k + 1] - anchors[k]) * d)
            parts.append(part if k == 0 else part[1:])
        sides.append(np.concatenate(parts))
    a, b = sides
    if straight_ends:
        first, last = counts[0], counts[-1]
        b[:first, 0], b[-last:, 0] = a[:first, 0], a[-last:, 0]
    t = np.linspace(0, 1, nj)[:, None, None]
    nodes = smooth(a[None] * (1 - t) + b[None] * t, iterations, periodic)
    return redistribute(nodes, geometric(nj, wall_ratio))
