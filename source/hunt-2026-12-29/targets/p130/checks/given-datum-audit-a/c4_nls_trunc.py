r"""Section 5 of NOTE-GIVEN-DATUM.md for a truncated Schroedinger equation with N=4 modes (N < N_0, so the normal form map Xi^(N) is the identity
and q = q').  V = V_1 - 2 sum v_i cos 2ix, Dirichlet conditions, cubic nonlinearity mu |u|^2 u.
The torus through a given q'^0 is computed with the iteration of Section 2.4 in the coordinates (5.2) of [B],
q_j = I_j^{1/2}(1+s y_j)^{1/2} e^{-i theta_j}, (theta*,0) = coordinates of q'^0, and compared with a direct integration of
i q_j' = lambda_j q_j + dP/d\bar q_j.  The action integrals are compared with \hat I_j = I_j (1+s z_j) of (D.1)."""
import sys, time, itertools
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import binom
from c3_kam_point import KAM, run, Kmap

def eig(vpar, V1, N, nb=80, nq=4000):
    x = (np.arange(nq)+0.5)*np.pi/nq
    V = V1(x)-2*sum(vpar[i]*np.cos(2*(i+1)*x) for i in range(len(vpar)))
    S = np.sqrt(2/np.pi)*np.sin(np.outer(np.arange(1, nb+1), x))
    A = np.diag(np.arange(1, nb+1)**2.0)+(S*V)@S.T*np.pi/nq
    w, U = np.linalg.eigh(A)
    psi = U.T@S
    for j in range(N):
        if U[j, j] < 0: psi[j] *= -1
    return w[:N], psi[:N], x, np.pi/nq

def main(seed, mu, sg, G=16, dy=2, T=600.):
    rng = np.random.default_rng(seed); N = 4
    M = 3.0
    I = np.arange(1, N+1)**(-M)*rng.uniform(0.5, 1, N)
    th0 = rng.uniform(0, 2*np.pi, N)
    kappa = 0.02*np.arange(1, 9)**(-1.5)
    v = kappa*rng.uniform(-1, 1, 8)
    lam, psi, x, h = eig(v, lambda x: 0.05*np.cos(x)+0.03*np.sign(x-1.0), N)
    T4 = np.einsum('ax,bx,cx,dx->abcd', psi, psi, psi, psi, optimize=True)*h
    kam = KAM(N, G, dy, I)
    th = np.meshgrid(*([2*np.pi*np.arange(G)/G]*N), indexing='ij')
    H = np.zeros((len(kam.M),)+kam.grid)
    byexp = {}
    for a, b, c, d in itertools.product(range(N), repeat=4):
        l = [0]*N; e = [0]*N
        l[a] -= 1; l[b] -= 1; l[c] += 1; l[d] += 1
        for q in (a, b, c, d): e[q] += 1
        key = (tuple(l), tuple(e))
        byexp[key] = byexp.get(key, 0)+mu/2*T4[a, b, c, d]
    for (l, e), co in byexp.items():
        base = co/sg*np.prod([I[j]**(e[j]/2) for j in range(N)])
        ph = np.cos(sum(l[j]*th[j] for j in range(N)))         # sum over l and -l is real; T4 symmetric
        for m in kam.M:
            f = np.prod([binom(e[j]/2, m[j])*sg**m[j] for j in range(N)])
            if f: H[kam.ix[m]] += base*f*ph
    print("N=4, mu=%.0e, varsigma=%.3g, lambda=%s" % (mu, sg, np.array2string(lam, precision=5)))
    t0 = time.time()
    res = run(kam, lam, H, th0, chi0=0.02, chifac=0.3, nmax=8)
    zz = res['z']; Ihat = I*(1+sg*zz)
    def q_of(t, y): return np.sqrt(I*(1+sg*y))*np.exp(-1j*t)
    q0 = np.sqrt(I)*np.exp(-1j*th0)
    a, b = Kmap(kam, res, res['x'][None, :])
    e0 = np.abs(q_of(a, b)[0]-q0).max()
    # direct integration in q
    def rhs(t, u):
        q = u[:N]+1j*u[N:]
        F = np.einsum('jbcd,b,c,d->j', T4, q, q, q.conj(), optimize=True)
        dq = -1j*(lam*q+mu*F)
        return np.concatenate([dq.real, dq.imag])
    ts = np.linspace(0, T, 121)
    sol = solve_ivp(rhs, (0, T), np.concatenate([q0.real, q0.imag]), method='DOP853', rtol=1e-13, atol=1e-17, t_eval=ts)
    Q = (sol.y[:N]+1j*sol.y[N:]).T
    a, b = Kmap(kam, res, res['x'][None, :]+ts[:, None]*res['omega'][None, :])
    err = (np.abs(q_of(a, b)-Q)/np.sqrt(I)).max()
    # action integrals -1/(2 pi) int Im sum bar q_k d_{theta_j} q_k
    Np = 64; base = rng.uniform(0, 2*np.pi, N); out = []
    for j in range(N):
        s = 2*np.pi*np.arange(Np)/Np
        pts = np.repeat(base[None, :], Np, axis=0); pts[:, j] += s
        A, Bb = Kmap(kam, res, pts); q = q_of(A, Bb)
        k = np.fft.fftfreq(Np, 1.0/Np)
        dq = np.fft.ifft(1j*k[:, None]*np.fft.fft(q, axis=0), axis=0)
        out.append(-(q.conj()*dq).sum(axis=1).imag.mean())
    out = np.array(out)
    print("  => |q(x*)-q'^0| = %.1e; sup_{t<=%g} |q(x*+t om)-solution|/I^{1/2} = %.1e; |omega-lambda| <= %.1e" % (e0, T, err, np.abs(res['omega']-lam).max()))
    print("     action integrals / hat I_j - 1 = %s ;  hat I_j/I_j - 1 = %s ; sup_t ||q_j|^2/I_j-1| = %s  (%.0fs)"
          % (np.array2string(out/Ihat-1, precision=1), np.array2string(Ihat/I-1, precision=2), np.array2string(np.abs(np.abs(Q)**2/I-1).max(axis=0), precision=2), time.time()-t0), flush=True)

if __name__ == "__main__":
    for seed in (1, 2):
        main(seed, 1e-3, 0.25)
