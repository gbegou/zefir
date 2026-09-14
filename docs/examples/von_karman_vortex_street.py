"""
Example 5: Vortex Pair (Von Kármán Vortex Street Element)
=========================================================

This example demonstrates a simple vortex pair configuration.
"""

import numpy as np
import matplotlib.pyplot as plt
from zefir.potential import SingularVortexFlow, PotentialSuperposition

# Create two counter-rotating vortices
vortex1 = SingularVortexFlow(intensity=1.0, center=(-0.5, 0.0))
vortex2 = SingularVortexFlow(intensity=-1.0, center=(0.5, 0.0))

# Superpose
flow = PotentialSuperposition([vortex1, vortex2])

# Create grid
x = np.linspace(-2, 2, 150)
y = np.linspace(-2, 2, 150)
X, Y = np.meshgrid(x, y, indexing='ij')
Z = X + 1j * Y

# Evaluate
velocity = flow.velocity(Z)

# Plot
plt.figure(figsize=(8, 6))
plt.streamplot(X, Y, velocity.real, velocity.imag, density=2, color='orange', linewidth=1)
plt.scatter([-0.5], [0], c='red', s=100, label='Vortex (+)', zorder=5)
plt.scatter([0.5], [0], c='blue', s=100, label='Vortex (-)', zorder=5)
plt.xlabel('x')
plt.ylabel('y')
plt.title('Counter-Rotating Vortex Pair')
plt.legend()
plt.grid(True)
plt.axis('equal')
plt.show()

print("Vortex pair created successfully!")