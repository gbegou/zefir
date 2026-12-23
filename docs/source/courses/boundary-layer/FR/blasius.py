import numpy as np

def derivative(F):
    f, fp, fpp = F
    return np.array([fp, fpp, -f * fpp])

def integrate(fpp0, eta_max=10.0, n=2000):
    """Fourth-order Runge-Kutta from the wall (eta = 0) to eta_max."""
    h = eta_max / n
    F = np.zeros((n + 1, 3))
    F[0] = [0.0, 0.0, fpp0]
    for i in range(n):
        k1 = h * derivative(F[i])
        k2 = h * derivative(F[i] + k1 / 2)
        k3 = h * derivative(F[i] + k2 / 2)
        k4 = h * derivative(F[i] + k3)
        F[i + 1] = F[i] + (k1 + 2 * k2 + 2 * k3 + k4) / 6
    return np.linspace(0.0, eta_max, n + 1), F

def mismatch(fpp0):
    return integrate(fpp0)[1][-1, 1] - 1.0

def integral(g, eta):
    """Trapezoidal rule."""
    return np.sum((g[1:] + g[:-1]) / 2 * np.diff(eta))

# Secant method on f''(0)
a, b = 0.3, 0.6
ga, gb = mismatch(a), mismatch(b)
while abs(gb) > 1e-10:
    a, b, ga = b, b - gb * (b - a) / (gb - ga), gb
    gb = mismatch(b)

eta, F = integrate(b)
fp = F[:, 1]
eta_delta = np.interp(0.994, fp, eta)
I1 = integral(1 - fp, eta)
I_theta = integral(fp * (1 - fp), eta)
print(f"f''(0) = {b:.4f}  eta_delta = {eta_delta:.2f}")
print(f"I1 = {I1:.3f}  I_theta = {I_theta:.4f}")
