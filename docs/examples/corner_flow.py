"""
Example 4: Corner Flow (Power Law)
==================================

This example demonstrates power law flows which model flow around corners
of various angles.
"""

import numpy as np
import matplotlib.pyplot as plt
from zefir.potential import PowerFlow

# Corner flows for different angles
# β = n where angle = π/n
corner_cases = [
    (1.0, "Uniform Flow (β=1)"),
    (2.0, "90° Corner (β=2)"),
    (1.5, "120° Corner (β=1.5)"),
    (0.5, "Flow off a Plate (β=0.5)"),
]

fig, axes = plt.subplots(2, 2, figsize=(12, 10))
axes = axes.flatten()

for idx, (beta, title) in enumerate(corner_cases):
    flow = PowerFlow(alpha=1.0, beta=beta)
    
    # Create grid (only first quadrant for corner flows)
    x = np.linspace(0, 2, 100)
    y = np.linspace(0, 2, 100)
    X, Y = np.meshgrid(x, y, indexing='ij')
    Z = X + 1j * Y
    
    velocity = flow.velocity(Z)
    
    ax = axes[idx]
    ax.streamplot(X, Y, velocity.real, velocity.imag, density=2, color='purple')
    ax.set_xlabel('x')
    ax.set_ylabel('y')
    ax.set_title(title)
    ax.set_xlim(0, 2)
    ax.set_ylim(0, 2)
    ax.grid(True)

plt.tight_layout()
plt.show()

print("Corner flows demonstrated successfully!")
print("Note: β determines the corner angle: angle = π/β")