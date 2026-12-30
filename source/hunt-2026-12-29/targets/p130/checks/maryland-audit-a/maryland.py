"""Common routines: N_eps, Lambda_eps, derivatives, eigenfunctions of the Maryland operator."""
import numpy as np

def tgrid(d, K):
    k = np.arange(K) / K
    c = 2 * np.cos(2 * np.pi * k)
    if d == 1:
        return c.copy()
    if d == 2:
        return (c[:, None] + c[None, :]).ravel()
    if d == 3:
        return (c[:, None, None] + c[None, :, None] + c[None, None, :]).ravel()
    raise ValueError

def arccot(h):
    return np.angle(h + 1j)          # in (0, pi)

class Lam:
    """Lambda_eps for given d, eps. Quadrature by the trapezoidal rule (exponentially accurate)."""
    def __init__(self, d, eps, K=None):
        self.d, self.eps = d, eps
        if K is None:
            K = 64 if d == 1 else 40
        self.t = tgrid(d, K)

    def N(self, E):
        E = np.asarray(E, float)
        return np.mean(arccot(self.eps * self.t - E[..., None]), axis=-1) / np.pi

    def N1(self, E):
        E = np.asarray(E, float)
        return np.mean(1 / (1 + (self.eps * self.t - E[..., None]) ** 2), axis=-1) / np.pi

    def N2(self, E):
        E = np.asarray(E, float)
        h = self.eps * self.t - E[..., None]
        return np.mean(2 * h / (1 + h ** 2) ** 2, axis=-1) / np.pi

    def __call__(self, phi, it=60):
        """Lambda_eps(phi): N(E) = frac(1/2+phi). Newton in the variable phi' with E = tan(pi phi')."""
        phi = np.asarray(phi, float)
        ph = phi - np.floor(phi + 0.5)       # in [-1/2,1/2)
        x = ph.copy()                        # E = tan(pi x)
        for _ in range(it):
            E = np.tan(np.pi * x)
            # d/dx N(tan pi x) = N1 * pi*(1+E^2)
            g = self.N(E) - 0.5 - ph
            dg = self.N1(E) * np.pi * (1 + E ** 2)
            step = g / dg
            x = x - step
            if np.max(np.abs(step)) < 1e-16:
                break
        return np.tan(np.pi * x)

    def d1(self, E):
        return 1 / self.N1(E)

    def d2(self, E):
        return -self.N2(E) / self.N1(E) ** 3

def dist(x):
    return np.abs(x - np.round(x))
