import numpy as np
import pytest

from zefir.numerics import advection_diffusion, march_to_steady, stretched_faces


@pytest.fixture(scope="module")
def problem():
    return advection_diffusion(stretched_faces(60))


@pytest.mark.parametrize("cfl, implicit, iterations", [
    (0.9, False, 2517), (10, True, 242), (1000, True, 11),
])
def test_iterations_given_in_the_course(problem, cfl, implicit, iterations):
    result = march_to_steady(problem, cfl, implicit)
    assert result.iterations == iterations
    np.testing.assert_allclose(result.states[-1], problem.solution(), atol=1e-6)


def test_solution_without_source():
    """Against the exact solution of a u' = nu u''."""
    faces = stretched_faces(400, 1.01)
    problem = advection_diffusion(faces, nu=0.1)
    no_source = np.zeros_like(problem.source)
    no_source[0] = problem.source[0] - 2 * np.exp(-(((problem.x[0] - 0.4) / 0.1) ** 2))
    u = np.linalg.solve(problem.matrix, -no_source)
    exact = 1 - np.expm1(problem.x / 0.1) / np.expm1(1 / 0.1)
    np.testing.assert_allclose(u, exact, atol=1e-2)


def test_faces():
    faces = stretched_faces(10, 1.2)
    assert faces[0] == 0 and faces[-1] == pytest.approx(1)
    np.testing.assert_allclose(np.diff(faces)[:-1] / np.diff(faces)[1:], 1.2)
