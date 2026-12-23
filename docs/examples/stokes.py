# First Stokes problem: a plate suddenly moves at the speed U under a fluid at rest.
# The velocity follows the diffusion equation du/dt = nu d2u/dy2.

import math
import numpy as np
import matplotlib.pyplot as plt

# ---- Parameters to change ----
nu = 1e-6                     # viscosity in m2/s: water 1e-6, air 1.5e-5
U = 0.1                       # speed of the plate, m/s
times = [1, 5, 20, 60]        # s, in increasing order
height = 0.03                 # height of the fluid, m
n = 60                        # number of cells
diffusion_number = 0.4        # nu dt / dy^2: unstable above 0.5

# ---- Mesh and initial state ----
dy = height / n
y = np.linspace(0, height, n + 1)
u = np.zeros(n + 1)
u[0] = U                      # the fluid sticks to the plate
dt = diffusion_number * dy**2 / nu

# ---- Time steps ----
t = 0
for t_plot in times:
    while t < t_plot:
        new = u.copy()
        for i in range(1, n):
            new[i] = u[i] + nu * dt / dy**2 * (u[i + 1] - 2 * u[i] + u[i - 1])
        u = new
        t = t + dt
    exact = [U * math.erfc(yi / (2 * math.sqrt(nu * t))) for yi in y]
    plt.plot(u, y * 1000, "o", markersize=3, label=f"t = {t:.0f} s")
    plt.plot(exact, y * 1000, "k", linewidth=1)
    print(f"t = {t:.0f} s: thickness = {3.64 * math.sqrt(nu * t) * 1000:.1f} mm")

# ---- Figure ----
plt.xlabel("u (m/s)")
plt.ylabel("y (mm)")
plt.title("points: computed, lines: exact")
plt.legend()
plt.show()
