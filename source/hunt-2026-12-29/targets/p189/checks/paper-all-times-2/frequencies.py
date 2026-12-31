#!/usr/bin/env python3
"""True frequencies of 2 and 3 coupled (resonant) sites; matrix d omega / d v at fixed (g, theta^0), compared with B."""
import ctypes, numpy as np, sys
lib = ctypes.CDLL("./libsplit.so")
dp = ctypes.POINTER(ctypes.c_double)

def eig(V):
    n = len(V)
    H = np.diag(V) + np.diag(np.ones(n-1), 1) + np.diag(np.ones(n-1), -1)
    lam, Q = np.linalg.eigh(H)
    return lam, Q.T.copy()            # phi[j, x]

def simulate(V, b, q0, dt=0.05, sub=8, nsamp=2**15, lam0phi0=None):
    n = len(V)
    lam, phi = eig(V)
    out = np.empty(nsamp*n*2)
    a = [np.ascontiguousarray(z, dtype=float) for z in (lam, phi, b, q0.real, q0.imag)]
    lib.run(n, *[z.ctypes.data_as(dp) for z in a], ctypes.c_double(dt), sub, nsamp, out.ctypes.data_as(dp))
    z = out.reshape(nsamp, n, 2)
    u = z[..., 0] + 1j*z[..., 1]      # w.r.t. eigenfunctions of V
    return u @ phi, dt*sub            # q(t)

def line(z, step, guess):
    """frequency of the strongest line  c e^{-i om t} near guess, Hann^4 window, Newton/golden refinement"""
    N = len(z)
    t = (np.arange(N) - (N-1)/2)*step
    w = np.cos(np.pi*(np.arange(N) - (N-1)/2)/N)**10
    f = lambda om: np.abs(np.sum(w*z*np.exp(1j*om*t)))
    # coarse
    T = N*step
    F = np.abs(np.fft.fft(w*z))
    fr = -2*np.pi*np.fft.fftfreq(N, step)
    k = np.argmax(F)
    om = fr[k]
    # refine: zero of the derivative of |F|^2 by Newton
    for _ in range(12):
        e = w*z*np.exp(1j*om*t)
        A = np.sum(e); A1 = np.sum(1j*t*e); A2 = np.sum(-t*t*e)
        g = 2*np.real(np.conj(A)*A1)
        gg = 2*(np.abs(A1)**2 + np.real(np.conj(A)*A2))
        d = g/gg
        om -= d
        if abs(d) < 1e-15: break
    return om

def experiment(name, V0, b, amp, seed=1, rel=0.05, verbose=True):
    rng = np.random.default_rng(seed)
    n = len(V0)
    lam, phi = eig(V0)
    b = np.asarray(b, float)
    S = phi**2
    G = np.array([np.sum(b*phi[j]**4) for j in range(n)])
    B = 2*(S*b) @ S.T - np.diag(G)
    xi0 = amp*rng.uniform(0.5, 1, n)
    th0 = rng.uniform(-np.pi, np.pi, n)
    h0 = amp*rng.uniform(-1, 1, n)
    g0 = h0 + 2*b*(S.T @ xi0)
    v0 = -G*xi0
    def omega(g, v):
        xi = -v/G
        h = g - 2*b*(S.T @ xi)
        u = np.sqrt(xi)*np.exp(1j*th0)
        q, step = simulate(V0 + h, b, u @ phi)
        U = q @ phi.T
        return np.array([line(U[:, j], step, lam[j]) for j in range(n)])
    om0 = omega(g0, v0)
    D = np.empty((n, n)); Dh = np.empty((n, n))
    for j in range(n):
        e = np.zeros(n); e[j] = rel*amp
        D[:, j] = (omega(g0, v0 + e) - omega(g0, v0 - e))/(2*rel*amp)
        # at fixed h: derivative with respect to xi_j
        de = rel*amp
        def om_h(x):
            xi = xi0.copy(); xi[j] += x
            return omega(h0 + 2*b*(S.T @ xi), -G*xi)
        Dh[:, j] = (om_h(de) - om_h(-de))/(2*de)
    pred = lam + S @ g0 + v0
    r = om0 - pred
    if verbose:
        print(f"{name}, a = {amp:g}: max|omega - (lambda+Sg+v)| = {np.max(np.abs(r)):.3e} ( /a^2 = {np.max(np.abs(r))/amp**2:.3f} ),"
              f"  max|d omega/d v - 1| = {np.max(np.abs(D-np.eye(n))):.3e} ( /a = {np.max(np.abs(D-np.eye(n)))/amp:.3f} )")
    return D, Dh, B, r, lam, phi

if __name__ == "__main__":
    np.set_printoptions(precision=5, suppress=True, linewidth=150)
    al = 0.5*np.arcsin(np.sqrt(4/6))   # sin^2 cos^2 = 1/6 : B singular for b = 1
    # potential (d,-d) with hopping 1: tan(2 alpha) = 1/d
    dcrit = 1/np.tan(2*al)
    cases = [("2 sites, V1=V2+0.05 (resonant)", [0.3, 0.35], [1, 1]),
             ("2 sites, B singular", [dcrit, -dcrit], [1, 1]),
             ("2 sites, different b of one sign", [0.3, 0.35], [1, 3]),
             ("2 sites, b<0", [0.3, 0.35], [-1, -2]),
             ("2 sites, far from resonance", [0.0, 3.0], [1, 1]),
             ("3 sites, 1 and 3 resonant through 2", [0.70, 2.9, 0.71], [1, 1.7, 1.2]),
             ("3 sites, all spread", [0.7, 1.3, 0.4], [1, 1.5, 1.2])]
    for name, V0, b in cases:
        for amp in (1e-2, 1e-3):
            D, Dh, B, r, lam, phi = experiment(name, V0, b, amp)
        print("   eigenvalues", lam, " eigenfunctions (rows):", str(phi).replace("\n", ""))
        print("   d omega/d v at fixed g:", str(D).replace("\n", ""), " det =", round(np.linalg.det(D), 5))
        print("   d omega/d xi at fixed V:", str(Dh).replace("\n", ""), "; B =", str(B).replace("\n", ""), " det B =", round(np.linalg.det(B), 5))
