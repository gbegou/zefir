"""Unstructured meshes: Delaunay triangles, Cartesian cells with refinement."""

from typing import List, Optional, Sequence, Tuple

import numpy as np
from matplotlib.path import Path
from matplotlib.tri import Triangulation
from numpy.typing import ArrayLike

from .outline import distance, resample


def triangle_mesh(
    body: ArrayLike,
    box: Tuple[float, float, float, float],
    wall_size: float,
    growth: float,
    largest: float,
    wall_nodes: Optional[ArrayLike] = None,
    seed: int = 1,
) -> Triangulation:
    """
    Triangles between a closed curve and a rectangle.

    Random points are kept if they are far enough from the others, from the
    wall outwards, then joined by the Delaunay triangulation.

    Parameters
    ----------
    body : array_like, shape (n, 2)
        Closed curve; the inside is not meshed.
    box : tuple of float
        ``(x0, x1, y0, y1)``.
    wall_size, growth, largest : float
        Size of the triangles: ``wall_size + growth * distance``, at most
        ``largest``.
    wall_nodes : array_like, optional
        Nodes on the body; evenly spaced by ``wall_size`` if omitted.
    """
    body = np.asarray(body, dtype=float)
    x0, x1, y0, y1 = box
    rng = np.random.default_rng(seed)
    if wall_nodes is None:
        perimeter = np.hypot(*np.diff(body, axis=0).T).sum()
        wall_nodes = resample(body, int(perimeter / wall_size))[:-1]
    nodes = list(np.asarray(wall_nodes))
    for x in np.linspace(x0, x1, int((x1 - x0) / largest) + 1):
        nodes += [[x, y0], [x, y1]]
    for y in np.linspace(y0, y1, int((y1 - y0) / largest) + 1)[1:-1]:
        nodes += [[x0, y], [x1, y]]
    nodes = np.array(nodes, dtype=float)

    inside = Path(body)
    candidates = rng.uniform([x0, y0], [x1, y1], (40000, 2))
    candidates = candidates[~inside.contains_points(candidates)]
    d = distance(candidates, resample(body, 500))
    size = np.minimum(wall_size + growth * d, largest)
    for k in np.argsort(d):
        if np.min(np.hypot(*(nodes - candidates[k]).T)) > 0.85 * size[k]:
            nodes = np.vstack([nodes, candidates[k]])
    mesh = Triangulation(nodes[:, 0], nodes[:, 1])
    mesh.set_mask(inside.contains_points(nodes[mesh.triangles].mean(1)))
    return mesh


def cartesian_mesh(
    bodies: Sequence[ArrayLike],
    origin: Tuple[float, float],
    size: float,
    shape: Tuple[int, int],
    levels: int,
    reach: float = 1.8,
    samples: int = 800,
) -> List[Tuple[float, float, float]]:
    """
    Square cells, cut in four near the bodies.

    Parameters
    ----------
    bodies : sequence of array_like
        Closed curves; the cells centred inside are removed.
    origin, size, shape
        Coarse mesh: first corner, cell size, number of cells in x and y.
    levels : int
        Number of times a cell can be cut.
    reach : float
        A cell is cut if a body is closer than ``reach`` times its size.

    Returns
    -------
    list of tuple
        ``(x, y, size)`` of each cell.
    """
    curve = np.concatenate([resample(body, samples) for body in bodies])
    paths = [Path(body) for body in bodies]
    cells = []

    def cut(x, y, s, level):
        centre = np.array([[x + s / 2, y + s / 2]])
        inside = any(path.contains_points(centre)[0] for path in paths)
        if level < levels and (inside or distance(centre, curve)[0] < reach * s):
            for dx in (0, s / 2):
                for dy in (0, s / 2):
                    cut(x + dx, y + dy, s / 2, level + 1)
        elif not inside:
            cells.append((x, y, s))

    for i in range(shape[0]):
        for j in range(shape[1]):
            cut(origin[0] + i * size, origin[1] + j * size, size, 0)
    return cells
