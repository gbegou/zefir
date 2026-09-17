"""Tests for SingularSourceFlow implementation."""

import numpy as np
import pytest
from zefir.potential import SingularSourceFlow


class TestSingularSourceFlow:
    """Tests for SingularSourceFlow class."""
    
    def test_source_creation(self):
        """Test source creation with positive flow rate."""
        flow = SingularSourceFlow(flow_rate=2.0, center=(0.5, 0.0))
        
        assert flow._original_flow_rate == 2.0
        assert flow._center == complex(0.5, 0.0)
        np.testing.assert_almost_equal(flow._intensity, 2.0 / (2 * np.pi))
    
    def test_sink_creation(self):
        """Test sink creation with negative flow rate."""
        flow = SingularSourceFlow(flow_rate=-1.5, center=(0.0, 0.0))
        
        assert flow._original_flow_rate == -1.5
        assert flow._intensity < 0
    
    def test_creation_with_complex_center(self):
        """Test creation with complex center."""
        flow = SingularSourceFlow(flow_rate=1.0, center=complex(1.0, 2.0))
        
        assert flow._center == complex(1.0, 2.0)
    
    def test_call_potential(self):
        """Test potential evaluation."""
        flow = SingularSourceFlow(flow_rate=2*np.pi, center=(0.0, 0.0))  # intensity = 1
        z = np.array([1+0j, np.e**1+0j])  # e^1 for easy log calculation
        
        potential = flow(z, deriv=0)
        # f(z) = log(z), so at z=1: 0, at z=e: 1
        expected = np.log(z)
        
        np.testing.assert_array_almost_equal(potential, expected)
    
    def test_call_velocity(self):
        """Test velocity evaluation."""
        flow = SingularSourceFlow(flow_rate=2*np.pi, center=(0.0, 0.0))  # intensity = 1
        z = np.array([1+0j, 2+0j])
        
        velocity = flow(z, deriv=1)
        # f'(z) = 1/z
        expected = 1.0 / z
        
        np.testing.assert_array_almost_equal(velocity, expected)
    
    def test_velocity_method(self):
        """Test velocity() method."""
        flow = SingularSourceFlow(flow_rate=2*np.pi, center=(0.0, 0.0))
        z = np.array([1+0j])
        
        velocity = flow.velocity(z)
        # v = conjugate(1/z) = 1 for z=1
        assert np.isclose(velocity[0], 1.0)
    
    def test_get_parameters(self):
        """Test get_parameters returns correct values."""
        flow = SingularSourceFlow(flow_rate=4.0, center=(1.5, -2.5))
        params = flow.get_parameters()
        
        assert "flow_rate" in params
        assert "center" in params
        assert params["flow_rate"] == 4.0
        np.testing.assert_array_almost_equal(params["center"], [1.5, -2.5])
    
    def test_update_flow_rate(self):
        """Test updating flow rate."""
        flow = SingularSourceFlow(flow_rate=1.0, center=(0.0, 0.0))
        flow.update_parameters({"flow_rate": 3.0})
        
        assert flow._original_flow_rate == 3.0
        np.testing.assert_almost_equal(flow._intensity, 3.0 / (2 * np.pi))
    
    def test_update_center(self):
        """Test updating center position."""
        flow = SingularSourceFlow(flow_rate=1.0, center=(0.0, 0.0))
        flow.update_parameters({"center": [2.0, 3.0]})
        
        assert flow._center == complex(2.0, 3.0)
    
    def test_singular_at_center(self):
        """Test that velocity is singular at center (should be inf or nan)."""
        flow = SingularSourceFlow(flow_rate=1.0, center=(0.5, 0.0))
        z = np.array([0.5+0j])  # Exactly at center
        
        velocity = flow.velocity(z)
        # Should be infinite or NaN
        assert not np.isfinite(velocity[0])
    
    def test_invalid_deriv_level(self):
        """Test that invalid deriv level raises error."""
        flow = SingularSourceFlow(flow_rate=1.0, center=(0.0, 0.0))
        z = np.array([1+0j])
        
        with pytest.raises(ValueError):
            flow(z, deriv=2)