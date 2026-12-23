"""Tests for JoukowskiTransform."""

import numpy as np
import pytest

from zefir.potential import (
    DoubletFlow,
    JoukowskiTransform,
    PotentialSuperposition,
    SingularVortexFlow,
    UniformFlow,
)

C, CENTER, U = 1.0, complex(-0.1, 0.1), 1.0


@pytest.fixture
def airfoil():
    """Lifting flow around a cambered airfoil, with the Kutta condition."""
    radius = abs(C - CENTER)
    flow = PotentialSuperposition([
        UniformFlow((U, 0.0)),
        DoubletFlow(2 * np.pi * U * radius**2, CENTER),
    ])
    # The circulation cancels the velocity at the trailing edge zeta = c
    velocity = flow(np.array([complex(C)]), deriv=1)[0]
    circulation = velocity * 2 * np.pi * (C - CENTER) / 1j
    assert abs(circulation.imag) < 1e-12
    flow.append(SingularVortexFlow(circulation.real, CENTER))
    return JoukowskiTransform(flow, c=C, center=CENTER)


class TestMapping:
    """Geometry of the transform z = zeta + c**2 / zeta."""

    def test_default_parameters(self):
        j = JoukowskiTransform(UniformFlow((1.0, 0.0)))
        assert j.c == 1.0
        assert j.center == 0
        assert j.radius == 1.0

    def test_radius_goes_through_trailing_edge(self):
        j = JoukowskiTransform(UniformFlow((1.0, 0.0)), c=C, center=(-0.1, 0.1))
        assert j.center == CENTER
        assert j.radius == pytest.approx(abs(C - CENTER))

    def test_explicit_radius(self):
        j = JoukowskiTransform(UniformFlow((1.0, 0.0)), radius=1.5)
        assert j.radius == 1.5
        j.radius = 2.0
        assert j.radius == 2.0

    def test_forward(self):
        j = JoukowskiTransform(UniformFlow((1.0, 0.0)), c=0.8)
        zeta = np.array([2 + 0j, 1 + 1j])
        np.testing.assert_allclose(j.forward(zeta), zeta + 0.64 / zeta)

    @pytest.mark.parametrize("center", [0j, CENTER])
    def test_inverse_of_forward(self, center):
        j = JoukowskiTransform(UniformFlow((1.0, 0.0)), center=center)
        theta = np.linspace(0, 2 * np.pi, 50)
        zeta = center + 1.3 * j.radius * np.exp(1j * theta)
        np.testing.assert_allclose(j.inverse(j.forward(zeta)), zeta)

    def test_inside_the_profile_is_nan(self, airfoil):
        assert np.isnan(airfoil.inverse(np.array([0.0 + 0.2j]))).all()

    def test_circle_becomes_flat_plate(self):
        contour = JoukowskiTransform(UniformFlow((1.0, 0.0))).contour()
        np.testing.assert_allclose(contour.imag, 0.0, atol=1e-14)
        assert contour.real.max() == pytest.approx(2.0)

    def test_metadata(self):
        assert JoukowskiTransform.metadata.name == "Joukowski Transform"
        assert "c" in JoukowskiTransform.metadata.parameters


class TestFlow:
    """Potential and velocity around the airfoil."""

    z = np.array([3 + 1j, -3 + 0.5j, 0.5 + 2j, -1 - 2j])

    def test_potential_is_carried_by_the_mapping(self, airfoil):
        zeta = airfoil.inverse(self.z)
        np.testing.assert_allclose(airfoil(self.z), airfoil.potential(zeta))

    def test_velocity_is_the_derivative_of_the_potential(self, airfoil):
        h = 1e-5
        numerical = (airfoil(self.z + h) - airfoil(self.z - h)) / (2 * h)
        np.testing.assert_allclose(airfoil(self.z, deriv=1), numerical, rtol=1e-8)

    def test_velocity_far_away(self, airfoil):
        np.testing.assert_allclose(airfoil.velocity(np.array([1e6 + 0j])), U, atol=1e-5)

    def test_profile_is_a_streamline(self, airfoil):
        """The stream function is constant along the profile."""
        theta = np.linspace(0, 2 * np.pi, 100)
        circle = CENTER + airfoil.radius * np.exp(1j * theta)
        psi = airfoil.potential(circle).imag
        np.testing.assert_allclose(psi, psi[0], atol=1e-12)

    def test_kutta_condition(self, airfoil):
        """The velocity stays finite at the trailing edge z = 2c."""
        distance = np.array([1e-2, 1e-4, 1e-6])
        speed = np.abs(airfoil.velocity(2 * C + distance))
        assert speed.max() < 2 * U
        assert speed[2] == pytest.approx(speed[1], rel=1e-2)

    def test_invalid_derivative(self, airfoil):
        with pytest.raises(ValueError):
            airfoil(self.z, deriv=3)
