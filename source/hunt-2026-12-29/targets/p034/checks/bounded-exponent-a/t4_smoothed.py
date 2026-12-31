# Second derivation: V_eps(M) = max_nu { int H_M dnu - D(nu||dx) - (1/eps) sum_{chi != 0} ((|nu^(chi)|^2-delta^2)_+)^3 }.
# Checks:  DV_eps[xi] = int H_xi dnu,  D^2V_eps[xi,xi] (formula) against central differences,
#          D^2V_eps[xi,xi] >= ||H_xi - E_M H_xi||^2 with Act_eps = {|nu^(chi)| > delta},
#          V <= V_eps <= log Z_M,  V_eps -> V.
import numpy as np
from solver import Group, solve, cond_exp

rng = np.random.default_rng(4)


def pen(G, B, w, delta, eps):
    c = B @ w
    s = np.abs(c) ** 2 - delta ** 2
    s[G.zero] = 0.0
    sp = np.maximum(s, 0)
    val = np.sum(sp ** 3) / eps
    r = c.real[:, None] * B.real + c.imag[:, None] * B.imag       # d|c|^2 = 2 r dw
    grad = (3 * sp ** 2 / eps) @ (2 * r)
    hess = 4 * (r.T * (6 * sp / eps)) @ r + 2 * ((B.real.T * (3 * sp ** 2 / eps)) @ B.real + (B.imag.T * (3 * sp ** 2 / eps)) @ B.imag)
    return val, grad, hess, c


def smooth(G, H, delta, eps, w0=None):
    if w0 is None:                              # continuation in eps, beginning with a point near the uniform measure
        e = np.exp(0.1 * (H - H.max()))
        w0, t = e / e.sum(), 1e2
        while t > eps:
            w0 = _smooth(G, H, delta, t, w0)[1]
            t = max(t * 0.2, eps)
    r = _smooth(G, H, delta, eps, w0)
    v, g, h, c = pen(G, np.conj(G.C), r[1], delta, eps)
    kkt = np.ptp(H - np.log(r[1] * G.n) - 1 - g)
    if kkt > 1e-7:
        raise RuntimeError('not converged: %g' % kkt)
    smooth.maxkkt = max(getattr(smooth, 'maxkkt', 0.0), kkt)
    return r


def _smooth(G, H, delta, eps, w0):
    n, B = G.n, np.conj(G.C)
    w = w0.copy()
    w = w / w.sum()

    def J(w):
        if np.any(w <= 0):
            return -np.inf
        return w @ H - np.sum(w * np.log(w * n)) - pen(G, B, w, delta, eps)[0]

    for _ in range(300):
        v, g, h, c = pen(G, B, w, delta, eps)
        grad = H - np.log(w * n) - 1 - g
        hess = np.diag(1 / w) + h
        s = np.linalg.solve(hess, np.column_stack([grad, np.ones(n)]))
        step = s[:, 0] - s[:, 1] * s[:, 0].sum() / s[:, 1].sum()
        dec = grad @ step
        a, J0 = 1.0, J(w)
        if dec < 1e-10:
            w = w + step
            w /= w.sum()
            if dec < 1e-22:
                break
            continue
        while J(w + a * step) < J0 + 0.1 * a * dec and a > 1e-12:
            a *= 0.5
        w = w + a * step
        w /= w.sum()
    return J(w), w, hess


def second_derivative(G, w, Hx, delta, eps):
    """max_f 2<H_xi,f> - |f|^2 - P''[f nu, f nu], int f dnu = 0, all in L^2(nu)"""
    B = np.conj(G.C)
    _, _, h, c = pen(G, B, w, delta, eps)
    sq = np.sqrt(w)
    P = np.eye(G.n) - np.outer(sq, sq)
    A = np.eye(G.n) + P @ (h * np.outer(sq, sq)) @ P
    v = P @ (sq * Hx)
    return v @ np.linalg.solve(A, v), c


res = []
cnt = bad = act = 0
maxrel = maxgrad = 0.0
minratio = np.inf
for ords in [(2, 2, 2), (2, 2, 2, 2), (3, 3), (4, 2), (4, 4), (6, 2), (3, 3, 3), (12,)]:
    G = Group(*ords)
    nz = [i for i in range(G.n) if i != G.zero]
    for trial in range(10):
        kA = rng.integers(2, len(nz) + 1)
        A = rng.choice(nz, size=kA, replace=False)
        delta = rng.choice([0.1, 0.2, 0.4])
        eps = rng.choice([1e-1, 1e-3, 1e-5])
        M = 1.5 * (rng.normal(size=kA) + 1j * rng.normal(size=kA)) * np.sqrt(5.0 / kA)
        H = np.real(M @ G.C[A])
        V, w, _ = smooth(G, H, delta, eps)
        V0 = solve(G, H, delta)['V']
        logZ = H.max() + np.log(np.mean(np.exp(H - H.max())))
        assert V0 - 1e-10 <= V <= logZ + 1e-10
        xi = rng.normal(size=kA) + 1j * rng.normal(size=kA)
        xi /= np.sum(np.abs(xi))
        Hx = np.real(xi @ G.C[A])
        d2, c = second_derivative(G, w, Hx, delta, eps)
        A_e = [i for i in nz if abs(c[i]) > delta]
        act += len(A_e) > 0
        U = G.generated(A_e)
        f = Hx - cond_exp(G, w, U, Hx.astype(complex))[0].real
        low = w @ f ** 2
        h = 1e-3
        Vp, Vm = smooth(G, H + h * Hx, delta, eps, w)[0], smooth(G, H - h * Hx, delta, eps, w)[0]
        maxgrad = max(maxgrad, abs((Vp - Vm) / (2 * h) - w @ Hx))
        maxrel = max(maxrel, abs((Vp - 2 * V + Vm) / h ** 2 - d2))
        cnt += 1
        bad += d2 < low - 1e-10
        bad += d2 > w @ Hx ** 2 - (w @ Hx) ** 2 + 1e-10
        if low > 1e-6:
            minratio = min(minratio, d2 / low)
print('largest KKT residual', smooth.maxkkt)
print('cases', cnt, 'with |coefficient| > delta:', act, 'violations of ||f||^2 <= D^2V_eps <= Var:', bad)
print('min D^2V_eps/||f||^2 =', minratio, '; |first diff - DV| <=', maxgrad, '; |second diff - D^2V| <=', maxrel)
G = Group(2, 2, 2, 2)
A = rng.choice(range(1, 16), size=8, replace=False)
M = 1.5 * (rng.normal(size=8) + 1j * rng.normal(size=8))
H = np.real(M @ G.C[A])
V0 = solve(G, H, 0.2)['V']
print('V =', V0, ' V_eps - V for eps = 1, 1e-2, 1e-4, 1e-6, 1e-8:',
      ['%.2e' % (smooth(G, H, 0.2, e)[0] - V0) for e in (1, 1e-2, 1e-4, 1e-6, 1e-8)])
