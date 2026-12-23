# Shock tube: two gases at rest, the membrane at x = 0 is removed at t = 0.
# Finite volumes for the 1D Euler equations, compared with the exact solution.

import numpy as np
import matplotlib.pyplot as plt

# ---- Parameters to change ----
rho_left = 1.0                         # kg/m3
p_left = 1e5                           # Pa
rho_right = 0.125                      # kg/m3
p_right = 1e4                          # Pa, lower than p_left
scheme = "van-leer"                    # "van-leer" or "lax-friedrichs"
cfl = 0.8                              # below 1
n = 100                                # number of cells
t_end = 0.01                           # s
gamma = 1.4

# ---- Mesh and initial state ----
x_min, x_max = -8.0, 10.0              # m
dx = (x_max - x_min) / n
x = x_min + (np.arange(n) + 0.5) * dx
rho = np.where(x < 0, rho_left, rho_right)
p = np.where(x < 0, p_left, p_right)
u = np.zeros(n)


# ---- Fluxes ----
def conservative(rho, u, p):
    """Mass, momentum and total energy per unit volume."""
    return np.array([rho, rho * u, p / (gamma - 1) + rho * u**2 / 2])


def euler_flux(rho, u, p):
    """Mass, momentum and energy carried through a face."""
    energy = p / (gamma - 1) + rho * u**2 / 2
    return np.array([rho * u, rho * u**2 + p, (energy + p) * u])


def van_leer_part(rho, u, p, sign):
    """Waves going to the right (sign = 1) or to the left (sign = -1)."""
    a = np.sqrt(gamma * p / rho)
    if sign * u >= a:                  # supersonic: all the waves
        return euler_flux(rho, u, p)
    if sign * u <= -a:                 # supersonic, the other way: none
        return np.zeros(3)
    mass = sign * rho * a * (u / a + sign)**2 / 4
    c = (gamma - 1) * u + sign * 2 * a
    return mass * np.array([1, c / gamma, c**2 / (2 * (gamma**2 - 1))])


def face_flux(left, right, dt):
    """Numerical flux between two cells; left and right are (rho, u, p)."""
    if scheme == "van-leer":
        return van_leer_part(*left, 1) + van_leer_part(*right, -1)
    mean = (euler_flux(*left) + euler_flux(*right)) / 2
    return mean - dx / dt * (conservative(*right) - conservative(*left)) / 2


# ---- Time steps ----
t = 0
while t < t_end:
    a = np.sqrt(gamma * p / rho)
    dt = cfl * dx / np.max(np.abs(u) + a)
    dt = min(dt, t_end - t)            # the last step ends at t_end

    # flux[i] is the left face of the cell i, flux[i + 1] its right face
    flux = np.zeros((n + 1, 3))
    for i in range(1, n):
        flux[i] = face_flux((rho[i-1], u[i-1], p[i-1]), (rho[i], u[i], p[i]), dt)
    flux[0] = euler_flux(rho[0], u[0], p[0])
    flux[n] = euler_flux(rho[-1], u[-1], p[-1])

    for i in range(n):
        w = conservative(rho[i], u[i], p[i]) - dt / dx * (flux[i + 1] - flux[i])
        rho[i] = w[0]
        u[i] = w[1] / w[0]
        p[i] = (gamma - 1) * (w[2] - rho[i] * u[i]**2 / 2)
    t = t + dt

# ---- Exact solution ----
a_left = np.sqrt(gamma * p_left / rho_left)
low, high = p_right, p_left            # the pressure p2 between the waves is in between
for k in range(60):
    p2 = (low + high) / 2
    u_expansion = 2 * a_left / (gamma - 1) * (1 - (p2 / p_left)**((gamma - 1) / (2 * gamma)))
    u_shock = (p2 - p_right) * np.sqrt(2 / rho_right / ((gamma + 1) * p2 + (gamma - 1) * p_right))
    if u_expansion > u_shock:          # the two velocities must be equal
        low = p2
    else:
        high = p2
u2 = u_shock
ratio = p2 / p_right
rho_shock = rho_right * ((gamma + 1) * ratio + gamma - 1) / ((gamma - 1) * ratio + gamma + 1)
rho_expansion = rho_left * (p2 / p_left)**(1 / gamma)
shock_speed = u2 * rho_shock / (rho_shock - rho_right)
a2 = np.sqrt(gamma * p2 / rho_expansion)

x_exact = np.linspace(x_min, x_max, 2000)
exact = []
for speed in x_exact / t_end:
    if speed < -a_left:                # left gas at rest
        exact.append([rho_left, 0, p_left])
    elif speed < u2 - a2:              # inside the expansion fan
        a = 2 / (gamma + 1) * (a_left - (gamma - 1) / 2 * speed)
        exact.append([rho_left * (a / a_left)**(2 / (gamma - 1)), speed + a,
                      p_left * (a / a_left)**(2 * gamma / (gamma - 1))])
    elif speed < u2:                   # behind the expansion
        exact.append([rho_expansion, u2, p2])
    elif speed < shock_speed:          # behind the shock
        exact.append([rho_shock, u2, p2])
    else:                              # right gas at rest
        exact.append([rho_right, 0, p_right])
exact = np.array(exact)

# ---- Figure ----
print(f"Between the waves: p = {p2:.0f} Pa, u = {u2:.1f} m/s. Shock: {shock_speed:.1f} m/s")
plt.figure(figsize=(12, 4))
names = ["density (kg/m3)", "velocity (m/s)", "pressure (Pa)"]
for k, computed in enumerate([rho, u, p]):
    plt.subplot(1, 3, k + 1)
    plt.plot(x_exact, exact[:, k], "k", label="exact")
    plt.plot(x, computed, "o", markersize=3, label=scheme)
    plt.xlabel("x (m)")
    plt.title(names[k])
plt.legend()
plt.tight_layout()
plt.show()
