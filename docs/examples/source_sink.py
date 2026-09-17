"""
Example 2: Source and Sink Flow
===============================

This example demonstrates creating a source-sink pair.
"""

import numpy as np
import matplotlib.pyplot as plt
from zefir.potential import SingularSourceFlow, PotentialSuperposition

# Create a source and a sink
source = SingularSourceFlow(flow_rate=2.0, center=(-0.5, 0.0))
sink = SingularSourceFlow(flow_rate=-2.0, center=(0.5, 0.0))

# Superpose them
flow = PotentialSuperposition([source, sink])

# Create a grid
x = np.linspace(-2, 2, 150)
y = np.linspace(-2, 2, 150)
X, Y = np.meshgrid(x, y, indexing='ij')
Z = X + 1j * Y

# Evaluate
velocity = flow.velocity(Z)

# Plot
plt.figure(figsize=(8, 6))
plt.streamplot(X, Y, velocity.real, velocity.imag, density=2, color='green', linewidth=1)
plt.scatter([-0.5], [0], c='red', s=100, label='Source', zorder=5)
plt.scatter([0.5], [0], c='blue', s=100, label='Sink', zorder=5)
plt.xlabel('x')
plt.ylabel('y')
plt.title('Source-Sink Pair')
plt.legend()
plt.grid(True)
plt.axis('equal')
plt.show()

print("Source-sink flow created successfully!")