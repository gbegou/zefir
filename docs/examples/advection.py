# Advection of a signal at the speed a: du/dt + a du/dx = 0
# Finite volumes, periodic domain: what leaves on the right enters on the left.

import numpy as np
import matplotlib.pyplot as plt

# ---- Parameters to change ----
scheme = "upwind"   # "upwind" or "centred"
cfl = 0.8           # a dt / dx
n = 100             # number of cells
t_end = 1.0         # 1.0 = one turn of the domain
a = 1.0             # speed (positive)

# ---- Mesh and initial state ----
dx = 1 / n
x = (np.arange(n) + 0.5) * dx          # centres of the cells
u = np.where((x > 0.1) & (x < 0.35), 1.0, 0.0) + np.exp(-((x - 0.65) / 0.06)**2)
u_start = u.copy()

# ---- Time steps ----
dt = cfl * dx / a
steps = round(t_end / dt)
flux = np.zeros(n)                     # flux[i]: right face of the cell i

for step in range(steps):
    for i in range(n):
        right = (i + 1) % n            # right neighbour (the cell 0 for the last one)
        if scheme == "upwind":
            flux[i] = a * u[i]
        else:
            flux[i] = a * (u[i] + u[right]) / 2
    for i in range(n):
        u[i] = u[i] - dt / dx * (flux[i] - flux[i - 1])

# ---- Figure ----
x_exact = (x + a * steps * dt) % 1     # the exact solution only moves
order = np.argsort(x_exact)
plt.plot(x_exact[order], u_start[order], "k--", label="exact")
plt.plot(x, u, "o-", label=f"{scheme}, CFL = {cfl}")
plt.xlabel("x")
plt.ylabel("u")
plt.legend()
plt.show()
