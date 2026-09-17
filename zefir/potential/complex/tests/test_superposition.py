"""Tests for PotentialSuperposition implementation."""

import numpy as np
import pytest
from zefir.potential import (
    PotentialSuperposition,
    UniformFlow,
    SingularSourceFlow,
    DoubletFlow
)


class TestPotentialSuperposition:
    """Tests for PotentialSuperposition class."""
    
    def test_empty_superposition(self):
        """Test empty superposition."""
        flow = PotentialSuperposition()
        z = np.array([1+0j, 2+0j])
        
        potential = flow(z)
        expected = np.zeros_like(z)
        
        np.testing.assert_array_equal(potential, expected)
    
    def test_single_flow_superposition(self):
        """Test superposition with single flow."""
        uniform = UniformFlow(infinite_velocity=(1.0, 0.0))
        superposition = PotentialSuperposition([uniform])
        z = np.array([1+0j, 2+0j])
        
        potential = superposition(z)
        expected = uniform(z)
        
        np.testing.assert_array_almost_equal(potential, expected)
    
    def test_two_flow_superposition(self):
        """Test superposition of two flows."""
        uniform = UniformFlow(infinite_velocity=(1.0, 0.0))
        doublet = DoubletFlow(intensity=2*np.pi, center=(0.0, 0.0))
        
        superposition = PotentialSuperposition([uniform, doublet])
        z = np.array([2+0j, 3+0j])
        
        potential = superposition(z)
        expected = uniform(z) + doublet(z)
        
        np.testing.assert_array_almost_equal(potential, expected)
    
    def test_append_method(self):
        """Test append method adds flows."""
        superposition = PotentialSuperposition()
        superposition.append(UniformFlow(infinite_velocity=(1.0, 0.0)))
        
        assert len(superposition._flows) == 1
    
    def test_append_multiple_flows(self):
        """Test appending multiple flows."""
        superposition = PotentialSuperposition()
        superposition.append(UniformFlow(infinite_velocity=(1.0, 0.0)))
        superposition.append(SingularSourceFlow(flow_rate=1.0, center=(0.0, 0.0)))
        superposition.append(DoubletFlow(intensity=1.0, center=(0.0, 0.0)))
        
        assert len(superposition._flows) == 3
    
    def test_velocity_superposition(self):
        """Test velocity of superposition."""
        uniform = UniformFlow(infinite_velocity=(2.0, 0.0))
        superposition = PotentialSuperposition([uniform])
        z = np.array([1+0j, 2+0j])
        
        velocity = superposition.velocity(z)
        expected = uniform.velocity(z)
        
        np.testing.assert_array_almost_equal(velocity, expected)
    
    def test_complex_flow_pattern(self):
        """Test a more complex flow pattern (cylinder)."""
        U_inf = 1.0
        R = 1.0
        doublet_strength = U_inf * R**2
        
        uniform = UniformFlow(infinite_velocity=(U_inf, 0.0))
        doublet = DoubletFlow(intensity=doublet_strength, center=(0.0, 0.0))
        
        flow = PotentialSuperposition([uniform, doublet])
        
        # Test at a point away from cylinder
        z = np.array([2+0j])
        
        # Should not raise any errors
        potential = flow(z)
        velocity = flow.velocity(z)
        
        assert potential.shape == z.shape
        assert velocity.shape == z.shape
    
    def test_superposition_deriv_levels(self):
        """Test superposition with different derivative levels."""
        uniform = UniformFlow(infinite_velocity=(1.0, 0.0))
        superposition = PotentialSuperposition([uniform])
        z = np.array([1+0j, 2+0j])
        
        # Test deriv=0 (potential)
        potential = superposition(z, deriv=0)
        assert potential.shape == z.shape
        
        # Test deriv=1 (velocity potential)
        vel_pot = superposition(z, deriv=1)
        assert vel_pot.shape == z.shape
    
    def test_mixed_flow_types(self):
        """Test superposition of all flow types."""
        from zefir.potential import SingularVortexFlow, PowerFlow
        
        flow = PotentialSuperposition()
        flow.append(UniformFlow(infinite_velocity=(1.0, 0.0)))
        flow.append(SingularSourceFlow(flow_rate=1.0, center=(-0.5, 0.0)))
        flow.append(DoubletFlow(intensity=1.0, center=(0.5, 0.0)))
        flow.append(SingularVortexFlow(intensity=1.0, center=(0.0, 0.0)))
        flow.append(PowerFlow(alpha=0.5, beta=1.5))
        
        z = np.array([2+1j])
        
        # Should compute without errors
        potential = flow(z)
        velocity = flow.velocity(z)
        
        assert np.isfinite(potential[0])
        assert np.isfinite(velocity[0])