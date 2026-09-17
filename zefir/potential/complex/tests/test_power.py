"""Tests for PowerFlow implementation."""

import numpy as np
import pytest
from zefir.potential import PowerFlow


class TestPowerFlow:
    """Tests for PowerFlow class."""
    
    def test_default_creation(self):
        """Test default PowerFlow creation."""
        flow = PowerFlow()
        
        assert flow._alpha == 1.0
        assert flow._beta == 1.0
    
    def test_custom_creation(self):
        """Test PowerFlow with custom parameters."""
        flow = PowerFlow(alpha=2.0, beta=3.0)
        
        assert flow._alpha == 2.0
        assert flow._beta == 3.0
    
    def test_uniform_flow_case(self):
        """Test that beta=1 gives uniform flow."""
        flow = PowerFlow(alpha=2.0, beta=1.0)
        z = np.array([1+0j, 2+0j, 0+1j])
        
        potential = flow(z, deriv=0)
        expected = 2.0 * z
        
        np.testing.assert_array_almost_equal(potential, expected)
    
    def test_corner_flow_beta_2(self):
        """Test 90-degree corner flow (beta=2)."""
        flow = PowerFlow(alpha=1.0, beta=2.0)
        z = np.array([1+0j, 1+1j])
        
        potential = flow(z, deriv=0)
        expected = z ** 2
        
        np.testing.assert_array_almost_equal(potential, expected)
    
    def test_call_velocity(self):
        """Test velocity evaluation."""
        flow = PowerFlow(alpha=1.0, beta=2.0)
        z = np.array([1+0j, 2+0j])
        
        velocity = flow(z, deriv=1)
        # f'(z) = 2*z
        expected = 2.0 * z
        
        np.testing.assert_array_almost_equal(velocity, expected)
    
    def test_get_parameters(self):
        """Test get_parameters returns correct values."""
        flow = PowerFlow(alpha=2.5, beta=1.5)
        params = flow.get_parameters()
        
        assert "alpha" in params
        assert "beta" in params
        assert params["alpha"] == 2.5
        assert params["beta"] == 1.5
    
    def test_update_alpha(self):
        """Test updating alpha."""
        flow = PowerFlow(alpha=1.0, beta=1.0)
        flow.update_parameters({"alpha": 3.0})
        
        assert flow._alpha == 3.0
    
    def test_update_beta(self):
        """Test updating beta."""
        flow = PowerFlow(alpha=1.0, beta=1.0)
        flow.update_parameters({"beta": 2.5})
        
        assert flow._beta == 2.5
    
    def test_invalid_deriv_level(self):
        """Test that invalid deriv level raises error."""
        flow = PowerFlow(alpha=1.0, beta=1.0)
        z = np.array([1+0j])
        
        with pytest.raises(ValueError):
            flow(z, deriv=2)
    
    def test_fractional_beta(self):
        """Test fractional beta value."""
        flow = PowerFlow(alpha=1.0, beta=0.5)
        z = np.array([4+0j])
        
        potential = flow(z, deriv=0)
        expected = np.sqrt(z)
        
        np.testing.assert_array_almost_equal(potential, expected)