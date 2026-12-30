"""Formula (6.3) at E=0 against the weak-disorder limit at the band centre (not part of any proof).

Two letters near E=0 act as a small random motion with the vector fields cos^2 y, sin^2 y; the stationary density of the
limit diffusion is proportional to 1/s(y), s^2 = cos^4 y + sin^4 y = 1 - sin^2(2y)/2, and first-order perturbation in
E/lambda^2 of the constant-current equation gives
      N'(0) -> (1/2) * int s^-2 / (int s^-1)^2        (integrals over [0,pi]),
which is 1.5 % larger than the free value 1/(2 pi)."""
import numpy as np
from scipy.special import ellipk
from t1_ids import Nu, deriv

PI = np.pi
limit = 0.5 * (PI * np.sqrt(2)) / (2 * ellipk(0.5)) ** 2
print(f"free value 1/(2 pi) = {1/(2*PI):.7f}, band-centre limit = {limit:.7f}, ratio {limit*2*PI:.6f}")
for lam in (0.2, 0.1, 0.05, 0.03):
    nu = Nu(0.0, lam, n=2**13, tol=1e-14, itmax=200000)
    f = nu.dens()
    s = np.sqrt(1 - 0.5 * np.sin(2 * nu.x) ** 2)
    f0 = 1 / s / (2 * ellipk(0.5))
    d = deriv(nu, 0.0, lam)
    print(f"lambda={lam}: (6.3) at E=0 gives {d:.7f}; deviation from the limit {d-limit:+.2e};"
          f"  sup|f_E - limit density| = {np.abs(f-f0).max():.4f}   (iterations {nu.it}, residual {nu.res:.1e})")
