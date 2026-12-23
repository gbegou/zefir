"""Tests for base flow classes."""

import numpy as np
import pytest
from zefir.potential.complex.base import FlowMetadata, ComplexPotential
from zefir.potential import SingularSourceFlow, SingularVortexFlow
from zefir.typing import FrameType, ParamType


class TestFlowMetadata:
    """Tests for FlowMetadata class."""
    
    def test_metadata_creation(self):
        """Test basic metadata creation."""
        metadata = FlowMetadata(
            "Test Flow",
            {
                "param1": {"type": ParamType.FLOAT, "default": 1.0, "min": 0, "max": 10},
                "param2": {"type": ParamType.VECTOR2, "default": [0.0, 0.0]}
            },
            has_position=True
        )
        
        assert metadata.name == "Test Flow"
        assert "param1" in metadata.parameters
        assert "param2" in metadata.parameters
        assert metadata.has_position is True
    
    def test_metadata_without_position(self):
        """Test metadata without position parameter."""
        metadata = FlowMetadata("Simple Flow", {})
        
        assert metadata.name == "Simple Flow"
        assert metadata.parameters == {}
        assert metadata.has_position is False


class TestComplexPotential:
    """Tests for ComplexPotential base class."""
    
    def test_default_call(self):
        """Test default __call__ returns zeros."""
        flow = ComplexPotential()
        z = np.array([1+0j, 2+0j, 0+1j])
        
        result = flow(z)
        expected = np.zeros_like(z)
        
        np.testing.assert_array_equal(result, expected)
    
    def test_velocity_cartesian(self):
        """Test velocity in Cartesian frame."""
        flow = ComplexPotential()
        z = np.array([1+0j, 2+0j])
        
        # Default velocity should be zero
        velocity = flow.velocity(z, frame=FrameType.CARTESIAN)
        expected = np.zeros_like(z)
        
        np.testing.assert_array_equal(velocity, expected)
    
    def test_velocity_cylindrical(self):
        """Test velocity in Cylindrical frame."""
        flow = ComplexPotential()
        z = np.array([1+0j, 2+0j])
        
        velocity = flow.velocity(z, frame=FrameType.CYLINDRICAL)
        expected = np.zeros_like(z)
        
        np.testing.assert_array_equal(velocity, expected)
    
    def test_get_parameters_empty(self):
        """Test get_parameters with no parameters."""
        flow = ComplexPotential()
        params = flow.get_parameters()
        
        assert params == {}
    
    def test_update_parameters_noop(self):
        """Test update_parameters with no matching attributes."""
        flow = ComplexPotential()
        flow.update_parameters({"nonexistent": 1.0})
        # Should not raise an error

class TestCylindricalFrame:
    """Velocity components (vr, vtheta) in the cylindrical frame."""

    z = 2.0 * np.exp(1j * np.array([0.0, 0.7, np.pi / 2, 2.5, -1.2]))

    def test_source_is_radial(self):
        """A source has vr = q/(2 pi r) and vtheta = 0."""
        v = SingularSourceFlow(3.0, (0.0, 0.0)).velocity(self.z, FrameType.CYLINDRICAL)
        np.testing.assert_allclose(v.real, 3.0 / (4 * np.pi))
        np.testing.assert_allclose(v.imag, 0.0, atol=1e-14)

    def test_vortex_is_azimuthal(self):
        """A vortex has vr = 0 and vtheta = Gamma/(2 pi r)."""
        v = SingularVortexFlow(3.0, (0.0, 0.0)).velocity(self.z, FrameType.CYLINDRICAL)
        np.testing.assert_allclose(v.real, 0.0, atol=1e-14)
        np.testing.assert_allclose(v.imag, 3.0 / (4 * np.pi))
