# Flow between two fixed coaxial tubes, driven by a pressure drop (Poiseuille).

import numpy as np
import matplotlib.pyplot as plt

# ---- Parameters to change ----
r1 = 0.005            # inner radius, m (positive, lower than r2)
r2 = 0.02             # outer radius, m
G = 10                # pressure drop per metre, Pa/m
mu = 1e-1             # viscosity, Pa s (light oil)

# ---- Velocity and shear stress ----
r = np.linspace(r1, r2, 200)
c = (r2**2 - r1**2) / np.log(r2 / r1)
v = G / (4 * mu) * (r2**2 - r**2 + c * np.log(r / r2))
tau = G / 4 * (c / r - 2 * r)

r_max = np.sqrt(c / 2)       # radius of the largest velocity: no stress there
flow_rate = np.pi * G / (8 * mu) * (r2**2 - r1**2) * (r2**2 + r1**2 - c)
print(f"Largest velocity: {v.max():.4f} m/s at r = {r_max * 1000:.2f} mm")
print(f"Flow rate: {flow_rate * 1000:.4f} L/s")

# ---- Figure ----
plt.figure(figsize=(10, 4))
plt.subplot(1, 2, 1)
plt.plot(v, r * 1000)
plt.axhline(r_max * 1000, color="grey", linestyle="--")
plt.xlabel("velocity (m/s)")
plt.ylabel("r (mm)")
plt.subplot(1, 2, 2)
plt.plot(tau, r * 1000)
plt.axhline(r_max * 1000, color="grey", linestyle="--")
plt.xlabel("shear stress (Pa)")
plt.ylabel("r (mm)")
plt.tight_layout()
plt.show()
