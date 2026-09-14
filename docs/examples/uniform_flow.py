"""
Example 1: Uniform Flow
=======================

This example demonstrates how to create and visualize a simple uniform flow.
"""

import numpy as np
import matplotlib.pyplot as plt
from zefir.potential import UniformFlow

# Create a uniform flow with velocity (1, 0)
flow = UniformFlow(infinite_velocity=(1.0, 0.0))

# Create a grid for evaluation
x = np.linspace(-2, 2, 100)
y = np.linspace(-2, 2, 100)
X, Y = np.meshgrid(x, y, indexing='ij')
Z = X + 1j * Y

# Evaluate the flow
potential = flow(Z)
velocity = flow.velocity(Z)

# Plot streamlines
plt.figure(figsize=(8, 6))
plt.streamplot(X, Y, velocity.real, velocity.imag, density=2, color='blue')
plt.xlabel('x')
plt.ylabel('y')
plt.title('Uniform Flow (V = 1, 0)')
plt.grid(True)
plt.axis('equal')
plt.show()

print("Uniform flow created successfully!")
print(f"Parameters: {flow.get_parameters()}")