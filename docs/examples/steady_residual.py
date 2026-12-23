# Convergence of the residual towards a steady solution.
# Equation: a du/dx = nu d2u/dx2, with u = 0 on the left and u = 1 on the right.
# A boundary layer of thickness nu / a forms on the right.

import numpy as np
import matplotlib.pyplot as plt

# ---- Parameters to change ----
cfl = 0.9            # diverges above 1
n = 50               # number of cells
nu = 0.05            # diffusion
a = 1.0              # speed (positive)
tolerance = 1e-8     # stop when the residual is divided by 1 / tolerance

# ---- Mesh and initial state ----
dx = 1 / n
x = (np.arange(n) + 0.5) * dx
u = np.zeros(n)
dt = cfl / (a / dx + 2 * nu / dx**2)

# ---- Iterations ----
history = []
while len(history) < 20000:
    # Neighbours of each cell; outside, a value that gives u = 0 or 1 at the wall
    left = np.append(-u[0], u[:-1])
    right = np.append(u[1:], 2 - u[-1])
    residual = -a * (u - left) / dx + nu * (left - 2 * u + right) / dx**2
    u = u + dt * residual

    history.append(np.sqrt(np.mean(residual**2)))
    if history[-1] < tolerance * history[0]:
        break
    if history[-1] > 1e6 * history[0]:
        print("The computation diverges: reduce the CFL number")
        break
print(len(history), "iterations")

# ---- Figure ----
exact = (np.exp(a * (x - 1) / nu) - np.exp(-a / nu)) / (1 - np.exp(-a / nu))
plt.figure(figsize=(11, 4))
plt.subplot(1, 2, 1)
plt.semilogy(np.array(history) / history[0])
plt.xlabel("iterations")
plt.ylabel("residual / first residual")
plt.subplot(1, 2, 2)
plt.plot(x, exact, "k", label="exact")
plt.plot(x, u, "o", markersize=4, label="computed")
plt.xlabel("x")
plt.ylabel("u")
plt.legend()
plt.tight_layout()
plt.show()
