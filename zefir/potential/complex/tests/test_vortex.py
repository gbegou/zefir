"""Tests for SingularVortexFlow implementation."""

import numpy as np
import pytest
from zefir.potential import SingularVortexFlow


class TestSingularVortexFlow:
    """Tests for SingularVortexFlow class."""
    
    def test_vortex_creation(self):
        """Test vortex creation."""
        flow = SingularVortexFlow(intensity=2.0, center=(0.5, 0.0))
        
        assert flow._original_intensity == 2.0
        assert flow._center == complex(0.5, 0.0)
    
    def test_creation_with_complex_center(self):
        """Test creation with complex center."""
        flow = SingularVortexFlow(intensity=1.0, center=complex(1.0, 2.0))
        
        assert flow._center == complex(1.0, 2.0)
    
    def test_call_potential(self):
        """Test potential evaluation."""
        flow = SingularVortexFlow(intensity=2*np.pi, center=(0.0, 0.0))  # intensity = 1
        z = np.array([1+0j])
        
        potential = flow(z, deriv=0)
        # f(z) = -i*log(z)
        expected = -1j * np.log(z)
        
        np.testing.assert_array_almost_equal(potential, expected)
    
    def test_call_velocity(self):
        """Test velocity evaluation."""
        flow = SingularVortexFlow(intensity=2*np.pi, center=(0.0, 0.0))  # intensity = 1
        z = np.array([1+0j, 2+0j])
        
        velocity = flow(z, deriv=1)
        # f'(z) = -i/z
        expected = -1j / z
        
        np.testing.assert_array_almost_equal(velocity, expected)
    
    def test_velocity_circulation(self):
        """Test that velocity has correct circulation pattern."""
        flow = SingularVortexFlow(intensity=2*np.pi, center=(0.0, 0.0))
        
        # Points around the vortex
        z = np.array([1+0j, 0+1j, -1+0j, 0-1j])
        velocity = flow.velocity(z)
        
        # Velocity should be tangential (perpendicular to radius)
        # At (1,0): v should be (0,1) - upward
        # At (0,1): v should be (-1,0) - leftward
        assert np.isclose(velocity[0].real, 0.0)
        assert np.isclose(velocity[0].imag, 1.0)
    
    def test_get_parameters(self):
        """Test get_parameters returns correct values."""
        flow = SingularVortexFlow(intensity=4.0, center=(1.5, -2.5))
        params = flow.get_parameters()
        
        assert "intensity" in params
        assert "center" in params
        assert params["intensity"] == 4.0
        np.testing.assert_array_almost_equal(params["center"], [1.5, -2.5])
    
    def test_update_intensity(self):
        """Test updating intensity."""
        flow = SingularVortexFlow(intensity=1.0, center=(0.0, 0.0))
        flow.update_parameters({"intensity": 3.0})
        
        assert flow._original_intensity == 3.0
    
    def test_update_center(self):
        """Test updating center position."""
        flow = SingularVortexFlow(intensity=1.0, center=(0.0, 0.0))
        flow.update_parameters({"center": [2.0, 3.0]})
        
        assert flow._center == complex(2.0, 3.0)
    
    def test_singular_at_center(self):
        """Test that velocity is singular at center."""
        flow = SingularVortexFlow(intensity=1.0, center=(0.5, 0.0))
        z = np.array([0.5+0j])
        
        velocity = flow.velocity(z)
        assert not np.isfinite(velocity[0])
    
    def test_invalid_deriv_level(self):
        """Test that invalid deriv level raises error."""
        flow = SingularVortexFlow(intensity=1.0, center=(0.0, 0.0))
        z = np.array([1+0j])
        
        with pytest.raises(ValueError):
            flow(z, deriv=2)