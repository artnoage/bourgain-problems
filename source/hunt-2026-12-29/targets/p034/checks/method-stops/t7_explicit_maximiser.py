"""The explicit measure used in finding F6, on G = (Z/m)^n, m >= 3.

nu = (1-delta) dx + delta nu_1 + sum_{k in T} eps_k chi_k dx,   T = {-1,0,1}^n minus 0,
nu_1 = uniform distribution on the grid cube |theta_j| <= r_0,  r_0^2 = (1-delta)/(delta n 3^n),
eps_k = delta (1 - nu_1^(chi_k)).
Tests: density > 0; coefficients = delta on T; |coefficients| <= delta elsewhere;
D(nu||dx) <= log 2 + delta n log+(2 pi/r_0), a bound that does not depend on m.
With A = Gamma minus 0 this nu is nu^M for M = Fourier coefficients of log(density).
"""
import itertools
import numpy as np


def run(m, n, delta):
    grid = np.arange(m)
    th = 2 * np.pi * np.where(grid <= m // 2, grid, grid - m) / m
    r0 = np.sqrt((1 - delta) / (delta * n * 3 ** n))
    one = (np.abs(th) <= r0 + 1e-15).astype(float)
    nu1 = one
    for _ in range(n - 1):
        nu1 = np.multiply.outer(nu1, one)
    nu1 = nu1 / nu1.mean()                       # density with respect to dx
    hat1 = np.fft.fftn(nu1) / m ** n             # Fourier coefficients
    hat = delta * hat1
    hat[(0,) * n] += 1 - delta
    T = [k for k in itertools.product((-1, 0, 1), repeat=n) if any(k)]
    for k in T:
        hat[k] += delta * (1 - hat1[k].real)
    dens = np.fft.ifftn(hat * m ** n)
    assert np.abs(dens.imag).max() < 1e-9
    dens = dens.real
    mask = np.ones((m,) * n, bool)
    mask[(0,) * n] = False
    for k in T:
        mask[k] = False
    on = np.array([hat[k] for k in T])
    off = np.abs(hat[mask]).max() if mask.any() else 0.0
    ent = float((dens * np.log(dens)).mean())
    bound = np.log(2) + delta * n * max(0.0, np.log(2 * np.pi / r0))
    ok = dens.min() > 0 and np.abs(on - delta).max() < 1e-12 and off <= delta + 1e-12 and ent <= bound
    return dens.min(), off, len(T), ent, bound, n * np.log(m), ok


print("  m  n  delta  min density  max |coef| off T  |T|   D      bound   log|<T>|  ok")
for n, ms in ((1, (3, 5, 101, 10007)), (2, (3, 5, 25, 101, 1001)), (3, (3, 5, 25, 101))):
    for m in ms:
        for delta in (0.1, 0.3, 0.6):
            mi, off, T, ent, bound, lg, ok = run(m, n, delta)
            print(f"{m:5d} {n:2d}  {delta:.1f}   {mi:9.4f}   {off:12.6f}   {T:4d}  {ent:6.3f}  {bound:6.3f}  {lg:7.3f}   {ok}")
