"""
Example 3: Flow Around a Cylinder
=================================

This classic example combines uniform flow and a doublet to model
potential flow around a circular cylinder.
"""

import numpy as np
import matplotlib.pyplot as plt
from zefir.potential import UniformFlow, DoubletFlow, PotentialSuperposition

# Parameters
U_inf = 1.0  # Free stream velocity
R = 1.0      # Cylinder radius

# For flow around cylinder: K = U_inf * R^2
doublet_strength = U_inf * R**2

# Create flows
uniform = UniformFlow(infinite_velocity=(U_inf, 0.0))
doublet = DoubletFlow(intensity=doublet_strength, center=(0.0, 0.0))

# Superpose
flow = PotentialSuperposition([uniform, doublet])

# Create grid (avoid the cylinder interior)
x = np.linspace(-2.5, 2.5, 200)
y = np.linspace(-2.5, 2.5, 200)
X, Y = np.meshgrid(x, y, indexing='ij')
Z = X + 1j * Y

# Mask interior of cylinder
mask = np.abs(Z) > R * 1.05

# Evaluate
velocity = flow.velocity(Z)
velocity_mag = np.abs(velocity)

# Apply mask
velocity_mag_masked = np.where(mask, velocity_mag, np.nan)

# Plot
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

# Streamlines
ax1.streamplot(X, Y, velocity.real, velocity.imag, density=2, color='blue', linewidth=1)
circle = plt.Circle((0, 0), R, color='black', fill=False, linewidth=2)
ax1.add_artist(circle)
ax1.set_xlabel('x')
ax1.set_ylabel('y')
ax1.set_title('Streamlines')
ax1.axis('equal')
ax1.grid(True)

# Velocity magnitude
im = ax2.contourf(X, Y, velocity_mag_masked, levels=50, cmap='viridis')
circle = plt.Circle((0, 0), R, color='black', fill=False, linewidth=2)
ax2.add_artist(circle)
ax2.set_xlabel('x')
ax2.set_ylabel('y')
ax2.set_title('Velocity Magnitude')
ax2.axis('equal')
ax2.grid(True)
plt.colorbar(im, ax=ax2, label='|V|')

plt.tight_layout()
plt.show()

print("Flow around cylinder created successfully!")
print(f"Stagnation points at: x = ±R = ±{R}")