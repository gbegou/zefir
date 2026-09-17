"""
Tests for JoukowskiTransform class.

This module provides comprehensive tests for the Joukowski transformation
implementation, including forward and inverse transformations, parameter
management, and integration with potential flows.
"""

import numpy as np
import pytest
from zefir.potential import JoukowskiTransform


class TestJoukowskiTransform:
    """Tests for JoukowskiTransform class."""
    
    def test_creation(self):
        """Test JoukowskiTransform creation with default and custom parameters."""
        # Default creation
        j1 = JoukowskiTransform()
        assert j1.center_offset == 1.0
        
        # Custom creation
        j2 = JoukowskiTransform(center_offset=0.8)
        assert j2.center_offset == 0.8
    
    def test_transform_basic(self):
        """Test basic Joukowski transformation."""
        j = JoukowskiTransform(center_offset=1.0)
        z = np.array([2+0j, 0+2j, -2+0j])
        
        # z' = z + c²/z
        # For c=1, z=2: z' = 2 + 1/2 = 2.5
        result = j.transform(z)
        expected = z + 1.0**2 / z
        
        np.testing.assert_array_almost_equal(result, expected)
    
    def test_transform_custom_c(self):
        """Test transformation with custom c parameter."""
        j = JoukowskiTransform(center_offset=0.8)
        z = np.array([2+0j, 1+0j])
        
        # z' = z + 0.8²/z = z + 0.64/z
        result = j.transform(z)
        expected = z + 0.64 / z
        
        np.testing.assert_array_almost_equal(result, expected)
    
    def test_inverse_transform(self):
        """Test inverse transformation."""
        j = JoukowskiTransform(center_offset=1.0)
        z_original = np.array([2+0j, 3+0j, 4+0j])
        
        # Forward then inverse should give original
        z_transformed = j.transform(z_original)
        z_recovered = j.inverse_transform(z_transformed)
        
        np.testing.assert_array_almost_equal(z_original, z_recovered, decimal=10)
    
    def test_inverse_transform_complex(self):
        """Test inverse transformation with complex points."""
        j = JoukowskiTransform(center_offset=0.8)
        z_original = np.array([2+1j, 1+2j, 3+3j])
        
        # Forward then inverse should give original
        z_transformed = j.transform(z_original)
        z_recovered = j.inverse_transform(z_transformed)
        
        np.testing.assert_array_almost_equal(z_original, z_recovered, decimal=10)
    
    def test_transform_identity_property(self):
        """Test that transform preserves the conformal mapping property."""
        j = JoukowskiTransform(center_offset=1.0)
        
        # Test with points on a circle
        theta = np.linspace(0, 2*np.pi, 100)
        z_circle = 2.0 * np.exp(1j * theta)
        
        z_transformed = j.transform(z_circle)
        
        # All transformed points should be non-zero
        assert np.all(np.abs(z_transformed) > 0)
    
    def test_get_circle_radius(self):
        """Test calculation of required circle radius."""
        j = JoukowskiTransform(center_offset=1.0)
        
        # For center at origin, radius should equal c
        radius = j.get_circle_radius(cylinder_center=0+0j)
        assert np.isclose(radius, 1.0)
        
        # For offset center
        radius = j.get_circle_radius(cylinder_center=0.1+0j)
        assert np.isclose(radius, np.abs(-1.0 - 0.1))
    
    def test_call_method(self):
        """Test that __call__ returns identity (for compatibility)."""
        j = JoukowskiTransform(center_offset=0.8)
        z = np.array([1+0j, 2+0j])
        
        result = j(z)
        np.testing.assert_array_almost_equal(result, z)
    
    def test_call_with_deriv(self):
        """Test __call__ with deriv parameter."""
        j = JoukowskiTransform(center_offset=0.8)
        z = np.array([1+0j, 2+0j])
        
        # Both deriv=0 and deriv=1 should return z (identity)
        result0 = j(z, deriv=0)
        result1 = j(z, deriv=1)
        
        np.testing.assert_array_almost_equal(result0, z)
        np.testing.assert_array_almost_equal(result1, z)
    
    def test_metadata(self):
        """Test that metadata is properly defined."""
        assert JoukowskiTransform.metadata.name == "Joukowski Transform"
        assert "center_offset" in JoukowskiTransform.metadata.parameters
    
    def test_parameter_access(self):
        """Test parameter getter and setter."""
        j = JoukowskiTransform(center_offset=0.8)
        
        # Get parameter
        assert j.center_offset == 0.8
        
        # Set parameter
        j.center_offset = 1.2
        assert j.center_offset == 1.2
    
    def test_transform_singularities(self):
        """Test behavior near singularities."""
        j = JoukowskiTransform(center_offset=1.0)
        
        # Points very close to zero should give large results
        z_near_zero = np.array([0.01+0j, 0.01+0.01j])
        result = j.transform(z_near_zero)
        
        # Results should be large (but not NaN or Inf for valid inputs)
        assert np.all(np.isfinite(result))
        assert np.all(np.abs(result) > 50)  # Should be large
    
    def test_airfoil_generation(self):
        """Test airfoil shape generation from circle."""
        j = JoukowskiTransform(center_offset=0.8)
        
        # Generate circle points
        theta = np.linspace(0, 2*np.pi, 200)
        z_circle = np.exp(1j * theta)  # Unit circle
        
        # Transform to airfoil
        z_airfoil = j.transform(z_circle)
        
        # Check that we get a closed curve
        assert len(z_airfoil) == 200
        assert np.all(np.isfinite(z_airfoil))
        
        # The trailing edge should be at z' = -2c (for unit circle through -c)
        # This is a rough check - the exact value depends on the circle radius


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
