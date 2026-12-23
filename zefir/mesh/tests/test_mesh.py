import numpy as np
import pytest
from matplotlib.path import Path

from zefir.mesh import (
    arc_fraction, between, cartesian_mesh, circumcircle, crossing, geometric, naca_symmetric,
    quad_skewness, resample, smooth, transfinite, triangle_mesh, triangle_skewness, two_sided,
)


def circle(radius, n=200):
    a = np.linspace(0, 2 * np.pi, n)
    return radius * np.c_[np.cos(a), np.sin(a)]


def cell_areas(nodes):
    d1, d2 = nodes[1:, 1:] - nodes[:-1, :-1], nodes[1:, :-1] - nodes[:-1, 1:]
    return 0.5 * (d1[..., 0] * d2[..., 1] - d1[..., 1] * d2[..., 0])


def test_naca_0012():
    profile = naca_symmetric(201)
    assert np.ptp(profile[:, 1]) == pytest.approx(0.12, abs=1e-3)
    assert profile[200].tolist() == [0, 0]
    np.testing.assert_allclose(profile[[0, -1]], [[1, 0], [1, 0]], atol=1e-4)


def test_resample_and_crossing():
    line = np.array([[0, 0], [1, 0], [4, 0]])
    np.testing.assert_allclose(resample(line, 5)[:, 0], [0, 1, 2, 3, 4])
    assert crossing(line, (1, -1), (1, 1)) == pytest.approx(0.25)


def test_distributions():
    d = np.diff(geometric(6, 1.3))
    np.testing.assert_allclose(d[1:] / d[:-1], 1.3)
    np.testing.assert_allclose(geometric(5, 1.0), np.linspace(0, 1, 5))
    d = np.diff(two_sided(11))
    np.testing.assert_allclose(d, d[::-1])
    assert d[0] < d[5]


def test_transfinite_keeps_the_sides():
    s = np.linspace(0, 1, 9)
    bottom = np.c_[s, 0.1 * np.sin(np.pi * s)]
    top = np.c_[s, np.ones(9)]
    left, right = np.c_[np.zeros(5), np.linspace(0, 1, 5)], np.c_[np.ones(5), np.linspace(0, 1, 5)]
    nodes = transfinite(bottom, top, left, right)
    assert nodes.shape == (5, 9, 2)
    for side, expected in ((nodes[0], bottom), (nodes[-1], top),
                           (nodes[:, 0], left), (nodes[:, -1], right)):
        np.testing.assert_allclose(side, expected, atol=1e-12)
    assert (cell_areas(smooth(nodes, 50)) > 0).all()


def test_o_mesh():
    """Between two circles, closed, without folded cells."""
    nodes = between(circle(1), circle(3), [0, 0.5, 1], [0, 0.5, 1], [16, 16], nj=8, periodic=True)
    assert nodes.shape == (8, 31, 2)
    np.testing.assert_allclose(nodes[:, 0], nodes[:, -1])
    areas = cell_areas(nodes)
    assert (np.sign(areas) == np.sign(areas[0, 0])).all()


def test_triangle_mesh_covers_the_domain():
    body = circle(1, 60)
    mesh = triangle_mesh(body, (-3, 3, -3, 3), 0.2, 0.3, 1.0)
    p = np.c_[mesh.x, mesh.y][mesh.get_masked_triangles()]
    u, v = p[:, 1] - p[:, 0], p[:, 2] - p[:, 0]
    area = np.abs(u[:, 0] * v[:, 1] - u[:, 1] * v[:, 0]).sum() / 2
    assert area == pytest.approx(36 - np.pi, rel=0.02)


def test_cartesian_mesh():
    body = circle(1)
    cells = np.array(cartesian_mesh([body], (-4, -4), 1.0, (8, 8), 3))
    assert set(cells[:, 2]) == {1.0, 0.5, 0.25, 0.125}
    assert not Path(body).contains_points(cells[:, :2] + cells[:, 2:] / 2).any()
    assert (cells[:, 2] ** 2).sum() == pytest.approx(64 - np.pi, rel=0.02)


def test_skewness():
    a = np.radians([90, 210, 330])
    assert triangle_skewness(np.c_[np.cos(a), np.sin(a)]) == pytest.approx(0)
    assert triangle_skewness([[0, 0], [1, 0], [2, 0]]) == 1
    assert quad_skewness([[0, 0], [3, 0], [3, 1], [0, 1]]) == pytest.approx(0)
    assert quad_skewness([[0, 0], [2, 0], [3, 1], [1, 1]]) == pytest.approx(0.5)


def test_circumcircle():
    centre, radius = circumcircle([1, 2], [3, 0], [1, -2])
    np.testing.assert_allclose(centre, [1, 0], atol=1e-12)
    assert radius == pytest.approx(2)


def test_arc_fraction():
    np.testing.assert_allclose(arc_fraction([[0, 0], [3, 4], [6, 8]]), [0, 0.5, 1])
