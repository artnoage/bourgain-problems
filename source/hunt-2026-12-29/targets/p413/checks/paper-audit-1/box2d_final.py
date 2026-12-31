"""Second series of finite boxes (illustration only, not a proof): the role of (0.2), of the crossing phases and of phi near 1/2."""
import numpy as np
from box2d import run, OMEGA


def cond02(phi, K=3):
    k = np.arange(-K, K + 1)
    d = np.abs((phi - 0.5 - k * OMEGA + 0.5) % 1.0 - 0.5)
    i = np.argmin(d * (1 + k ** 2))
    return k[i], d[i]


if __name__ == "__main__":
    rng = np.random.default_rng(5)
    L = 24
    phi = 0.25
    print("phi=0.25: smallest (1+k^2)||phi-1/2-k w||, |k|<=3:", cond02(phi))
    for lam in [6.0, 12.0]:
        for u in [0.0, lam / 2, lam, 2 * lam]:
            for _ in range(2):
                run(L, lam, u, rng.uniform(), phi, "typical phases")
    print("\nCrossing phases of type I (2 th1 + phi = 1/2 + shift):")
    for u in [0.0, 6.0, 12.0]:
        for sh in [0.0, 1e-4, 1e-2]:
            run(L, 6.0, u, (0.5 - phi + sh) / 2, phi, f"crossing, shift {sh}")
    phi = 0.1234
    print("\nphi=0.1234: smallest (1+k^2)||phi-1/2-k w||, |k|<=3:", cond02(phi), " (the line n1-n2=k next to the interaction is nearly resonant)")
    for lam in [6.0, 12.0, 24.0, 48.0]:
        for _ in range(2):
            run(L, lam, 2 * lam, rng.uniform(), phi, "nearly violated (0.2)")
