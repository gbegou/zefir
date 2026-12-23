# Laminar boundary layer with a pressure gradient (Falkner-Skan):
#     f''' + f f'' + beta (1 - f'^2) = 0,   f(0) = f'(0) = 0,   f'(infinity) = 1
# beta > 0: accelerated flow, beta = 0: flat plate (Blasius), beta < 0: decelerated flow.

import numpy as np
import matplotlib.pyplot as plt

# ---- Parameters to change ----
betas = [-0.19, 0, 0.5, 1]    # between -0.198 (separation) and 2
eta_max = 10                  # end of the computation
n = 500                       # number of steps


def solve(beta, wall_shear):
    """Velocity profile f' obtained from the wall with f''(0) = wall_shear."""
    def derivative(state):
        f, velocity, shear = state                # f, f', f''
        return np.array([velocity, shear, -f * shear - beta * (1 - velocity**2)])

    h = eta_max / n
    state = np.array([0, 0, wall_shear])
    profile = [0]
    for i in range(n):                            # Runge-Kutta, order 4
        k1 = derivative(state)
        k2 = derivative(state + h / 2 * k1)
        k3 = derivative(state + h / 2 * k2)
        k4 = derivative(state + h * k3)
        state = state + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        profile.append(state[1])
        if state[1] > 1 or state[1] < 0:          # no need to go further
            break
    return profile


# ---- Shooting method: f''(0) is adjusted until f' reaches 1 without exceeding it ----
for beta in betas:
    low, high = 0, 3
    for k in range(40):
        wall_shear = (low + high) / 2
        profile = solve(beta, wall_shear)
        if profile[-1] > 1:
            high = wall_shear
        else:
            low = wall_shear
    print(f"beta = {beta}: f''(0) = {wall_shear:.4f}")
    eta = np.arange(len(profile)) * eta_max / n
    plt.plot(profile, eta, label=f"beta = {beta}")

# ---- Figure ----
plt.xlabel("u / u_e")
plt.ylabel("eta")
plt.ylim(0, 6)
plt.legend()
plt.show()
