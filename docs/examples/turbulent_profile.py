# Velocity near the wall in a turbulent boundary layer: u+ as a function of y+.
# Mixing length l+ = kappa y+, damped near the wall (van Driest).

import numpy as np
import matplotlib.pyplot as plt

# ---- Parameters to change ----
kappa = 0.41        # von Karman constant
a_plus = 26         # damping: thickness of the layer without turbulence
y_max = 1000        # last point, in y+

# ---- Integration of du+/dy+ from the wall ----
y = np.logspace(-2, np.log10(y_max), 2000)
u = np.zeros(len(y))
u[0] = y[0]                                       # at the wall, u+ = y+
for i in range(1, len(y)):
    middle = (y[i] + y[i - 1]) / 2
    length = kappa * middle * (1 - np.exp(-middle / a_plus))
    slope = 2 / (1 + np.sqrt(1 + 4 * length**2))  # viscous stress + turbulent stress = 1
    u[i] = u[i - 1] + slope * (y[i] - y[i - 1])

constant = u[-1] - np.log(y[-1]) / kappa
print(f"Log law: u+ = ln(y+) / {kappa} + {constant:.2f}")

# ---- Figure ----
plt.semilogx(y, u, label="computed")
plt.semilogx(y[y < 15], y[y < 15], "--", label="u+ = y+")
plt.semilogx(y[y > 5], np.log(y[y > 5]) / kappa + constant, "--", label="log law")
plt.xlabel("y+")
plt.ylabel("u+")
plt.grid()
plt.legend()
plt.show()
