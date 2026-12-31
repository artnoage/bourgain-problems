"""Numerical test (floating point) of the reduction in Section 30.7, Step 2 (perturbation with F_6 = 0):
the system with the Hamiltonian  Lambda + Z_4 + Z_6 + M*P  (Z_6 = -(lam^2/2) sum_{a!=b} I_a^2 I_b/(a-b)^2, M = mass,
P = lam*sum_k g_k Re z_k) on finitely many modes, compared with the projected slow system on  H = N^perp,
   H_slow(p,x) = |p|^2/2 + e^2 k(J0+p) - e1^2 sum_k g_k prod (J0+p)^{|k|/2} cos(k.x),  k(J) = (lam/2) sum J_a^2 J_b/(a-b)^2,
   e1^2 = mu0*e^4,  mu0 = sum J0,  sigma = -lam e^2 t."""
import numpy as np
modes = np.array([0, 1, 2, 4, 5, 6, 3]); D = len(modes)
kap = [np.array([1, -1, -1, 1, 1, -1, 0]), np.array([1, -2, 0, -1, 0, 0, 2])]      # (0,4,5|1,2,6), (0,3,3|1,1,4)
for k in kap: assert k.sum() == 0 and k @ modes == 0 and k @ modes**2 == 0 and abs(k).sum() == 6
gk = [-1.0, 0.5]
diff = modes[:, None] - modes[None, :]
Ainv = np.where(diff == 0, 0.0, 1.0 / np.where(diff == 0, 1, diff) ** 2)

def rk4(f, y, h, n):
    for _ in range(n):
        k1 = f(y); k2 = f(y + h / 2 * k1); k3 = f(y + h / 2 * k2); k4 = f(y + h * k3)
        y = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    return y

def full(lam):
    def zk(w, k): return np.prod(np.where(k > 0, np.conj(w), 1.0) ** np.maximum(k, 0) * w ** np.maximum(-k, 0))
    def rhs(y):
        w = y[:D] + 1j * y[D:]; I = abs(w) ** 2; M = I.sum()
        d = modes**2 * w + (2 * lam * M - lam * I) * w                                       # Lambda + Z_4
        d = d - lam**2 / 2 * (2 * I * (Ainv @ I) + Ainv @ I**2) * w                          # Z_6
        P = lam * sum(g * zk(w, k).real for g, k in zip(gk, kap))
        dP = np.zeros(D, complex)
        for g, k in zip(gk, kap):                                                            # d/d wbar of Re z_k
            z = zk(w, k)
            for a in range(D):
                if k[a] > 0: dP[a] += lam * g * 0.5 * k[a] * z / np.conj(w[a])
                if k[a] < 0: dP[a] += lam * g * 0.5 * (-k[a]) * np.conj(z) / np.conj(w[a])
        d = d + P * w + M * dP
        dw = -1j * d
        return np.concatenate([dw.real, dw.imag])
    return rhs

def slow_noZ6(lam, J0, e, Pi): return slow(lam, J0, e, Pi, 0.0)

def slow(lam, J0, e, Pi, fac=1.0):
    mu0 = J0.sum(); e12 = mu0 * e**4
    def rhs(y):
        p, x = y[:D], y[D:]; J = J0 + p
        gradk = lam / 2 * (2 * J * (Ainv @ J) + Ainv @ J**2)
        dHp = p + fac * e**2 * gradk; dHx = np.zeros(D)
        for g, k in zip(gk, kap):
            m = np.prod(J ** (abs(k) / 2)); c, s = np.cos(k @ x), np.sin(k @ x)
            dHp = dHp - e12 * g * m * c * (abs(k) / 2) / J
            dHx = dHx + e12 * g * m * s * k
        return np.concatenate([-Pi @ dHx, Pi @ dHp])
    return rhs

rng = np.random.default_rng(1)
N = np.array([np.ones(D), modes, modes**2], float).T
Q, _ = np.linalg.qr(N); Pi = np.eye(D) - Q @ Q.T
for lam in (1.0, -0.7):
    for e in (0.35, 0.2):
        J = rng.uniform(0.5, 1.5, D); J0 = Q @ Q.T @ J; p0 = J - J0; th = rng.uniform(0, 2 * np.pi, D)   # J0 in N
        w = e * np.sqrt(J) * np.exp(-1j * th)
        t = 40.0; n = 40000
        yf = rk4(full(lam), np.concatenate([w.real, w.imag]), t / n, n)
        Jf = (yf[:D] ** 2 + yf[D:] ** 2) / e**2
        sig = -lam * e**2 * t; n2 = 4000
        ys = rk4(slow(lam, J0, e, Pi), np.concatenate([p0, Pi @ th]), sig / n2, n2)
        noz = rk4(slow_noZ6(lam, J0, e, Pi), np.concatenate([p0, Pi @ th]), sig / n2, n2)
        print(f"lam={lam}, e={e}: change of J over the time {t}: {np.max(abs(Jf - J)):.4e};  max |J_full - J_slow| = {np.max(abs(Jf - J0 - ys[:D])):.2e};  the same without the term e^2 k(J): {np.max(abs(Jf - J0 - noz[:D])):.2e}")
