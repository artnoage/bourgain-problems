"""The maximiser nu^M in P_delta(G), G a small product of cyclic groups.
V(M) = max over nu in P_delta of int f dnu - D(nu||dx), f = H_M, is computed from the dual problem
    min over real mean-zero k of  log int e^{f-k} dx + delta * sum_{chi != 0} |k^(chi)|
(accelerated proximal gradient with restarts; the duality gap is returned)."""
import numpy as np

def ft(g):
    return np.fft.fftn(g) / g.size

def ift(c):
    return np.fft.ifftn(c) * c.size

def function_of(M, shape):
    """H_M = Re sum_a M_a a ; M is a dict {index of the character: complex coefficient}"""
    c = np.zeros(shape, dtype=complex)
    for a, m in M.items():
        c[a] += m
    return ift(c).real

def logmean(h):
    top = h.max()
    return top + np.log(np.mean(np.exp(h - top)))

def solve(f, delta, tol=1e-12, itmax=200000, k0=None):
    f = f - f.mean()
    kh = np.zeros(f.shape, dtype=complex) if k0 is None else k0.copy()
    zero = (0,) * f.ndim
    def dens(kh):
        h = f - ift(kh).real
        L = logmean(h)
        return np.exp(h - L), L
    def pen(kh):
        return delta * np.abs(kh).sum()
    s = 1.0
    y, tk = kh.copy(), 1.0
    g, L = dens(y)
    val = dens(kh)[1] + pen(kh)
    for it in range(itmax):
        g, L = dens(y)
        gh = ft(g)
        while True:
            z = y + s * gh
            z[zero] = 0
            az = np.abs(z)
            new = np.where(az > s * delta, z * (1 - s * delta / np.maximum(az, 1e-300)), 0)
            diff = new - y
            _, Lnew = dens(new)
            # upper quadratic model for the smooth part
            model = L - np.vdot(gh, diff).real + 0.5 / s * np.vdot(diff, diff).real
            if Lnew <= model + 1e-15 * (1 + abs(L)):
                break
            s *= 0.6
        newval = Lnew + pen(new)
        if newval > val + 1e-16:
            y, tk = kh.copy(), 1.0          # restart
            if np.abs(new - kh).max() < 1e-16:
                break
            if it % 7 == 0:
                s *= 1.0
            # plain step from kh
            val_old = val
            g, L = dens(kh)
            gh = ft(g)
            z = kh + s * gh
            z[zero] = 0
            az = np.abs(z)
            new = np.where(az > s * delta, z * (1 - s * delta / np.maximum(az, 1e-300)), 0)
            _, Lnew = dens(new)
            newval = Lnew + pen(new)
        tn = (1 + np.sqrt(1 + 4 * tk * tk)) / 2
        y = new + (tk - 1) / tn * (new - kh)
        step = np.abs(new - kh).max()
        kh, tk, val = new, tn, newval
        if it % 20 == 0:
            g, L = dens(kh)
            gh = ft(g)
            gh0 = gh.copy()
            gh0[zero] = 0
            viol = max(0.0, np.abs(gh0).max() - delta)
            primal = np.mean(f * g) - np.mean(g * np.log(np.maximum(g, 1e-300)))
            gap = abs(val - primal)
            if viol < tol and gap < 10 * tol:
                break
            s *= 1.05
    g, L = dens(kh)
    return g, kh, val, viol, gap, it

def info(g, delta, tol=1e-7):
    gh = ft(g)
    zero = (0,) * g.ndim
    act = [idx for idx in np.ndindex(*g.shape) if idx != zero and abs(abs(gh[idx]) - delta) < tol]
    D = np.mean(g * np.log(np.maximum(g, 1e-300)))
    return act, D

def characters(shape):
    grids = np.meshgrid(*[np.arange(m) for m in shape], indexing="ij")
    def chi(k):
        ph = sum(kk * x / m for kk, x, m in zip(k, grids, shape))
        return np.exp(2j * np.pi * ph)
    return chi

def projection(h, act, g, chi, rcond=1e-10):
    """projection of the real function h in L^2(g dx) onto the real span of 1, Re chi, Im chi, chi active.
    returns the projected function and the coefficients c_chi (complex, minimal l2 norm), c_0"""
    cols = [np.ones(g.size, dtype=complex)] + [chi(a).ravel() for a in act]
    B = np.array(cols).T * np.sqrt(g.ravel() / g.size)[:, None]
    rhs = h.ravel() * np.sqrt(g.ravel() / g.size)
    c, *_ = np.linalg.lstsq(B, rhs.astype(complex), rcond=rcond)
    p = (np.array(cols).T @ c).real.reshape(g.shape)
    return p, c
