"""Sanity check (not part of the audit of the proof): R(C) = sum_n a_n^* a_n, a_n = first return amplitudes from the renewal equation,
mu_n = int (D(k)C)^n dk on a grid with G > n_max points per direction (exact for n < G).  Eight coins of 8.5 and three random coins."""
import numpy as np, sys
def coin(K):   # C = (K-i)(K+i)^{-1} on u_1^perp, C u_1 = u_1, a=b=1
    f = np.array([[1, -1, 0, 0], [0, 0, 1, -1], [1/np.sqrt(2), 1/np.sqrt(2), -1/np.sqrt(2), -1/np.sqrt(2)]]).T/np.sqrt(2)
    u = np.ones(4)/2
    return np.outer(u, u) + f @ (K - 1j*np.eye(3)) @ np.linalg.inv(K + 1j*np.eye(3)) @ f.T
def Kmat(p, q, K12, k, K33):
    return np.array([[p, K12, k[0]], [np.conj(K12), q, k[1]], [np.conj(k[0]), np.conj(k[1]), K33]], complex)
def A(p, q, x, y):
    eta = np.sqrt(2)*np.array([.5, -1/3]); Kp = np.array([[p, x+1j*y], [x-1j*y, q]]); r0 = np.array([.5, -1/3])/np.sqrt(2)
    return Kmat(p, q, x+1j*y, r0 + 1j*Kp@eta, eta@Kp@eta)
def B(z, m, K33):
    z = np.array(z); Kp = np.outer(z, z.conj()); r0 = np.array([1/3, -.5])/np.sqrt(2); mu = np.sqrt(2)*m
    return Kmat(Kp[0, 0], Kp[1, 1], Kp[0, 1], r0 + mu*z, K33)
def C0(c):
    k = np.array([3/20+.7j, -1/6+1j])/(2*np.sqrt(2)); return Kmat(1, 0, 1+.5j, k, (1-16*c)/20)
coins = {"SS+": A(1, 1, 1.25, .5), "SS-": A(1, -1, .75, .5), "EE+": A(1, 1, .6, .4), "EE-": A(1, 1, .6, 1.2),
         "B>": B([1, .5+1j], .2+1j/7, 1), "B<": B([1, .5+1j], .2+.5j, -.5), "C+": C0(5/8), "C-": C0(-5/8)}
def R(C, nmax):
    G = nmax + 1 + (nmax+1) % 2; k = 2*np.pi*np.arange(G)/G
    # parity: only even n contribute; (k1,k2)->(k1+pi,k2+pi) flips the sign, no reduction used
    e1, e2 = np.exp(1j*k)[:, None], np.exp(1j*k)[None, :]
    D = np.stack(np.broadcast_arrays(e1, e1.conj(), e2, e2.conj()), -1).reshape(-1, 4)   # E,W,N,S
    U = D[:, :, None]*C[None]
    U2 = U@U; P = U2.copy(); mu = [np.eye(4, dtype=complex)]
    for n in range(2, nmax+1, 2):
        mu.append(P.mean(0)); P = P@U2
    a = [None]; S = np.zeros((4, 4), complex); hist = []
    for n in range(1, len(mu)):
        x = mu[n] - sum((a[j]@mu[n-j] for j in range(1, n)), np.zeros((4, 4), complex)); a.append(x); S = S + x.conj().T@x
        if 2*n in (nmax//4*2//2*2, nmax//2//2*2, nmax//2*2): hist.append(np.linalg.eigvalsh(S))
    return S, hist
if __name__ == "__main__":
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 240
    rng = np.random.default_rng(5)
    for j in range(3):
        Q, r = np.linalg.qr(rng.normal(size=(4, 4)) + 1j*rng.normal(size=(4, 4))); coins["random%d" % j] = Q*(np.diag(r)/abs(np.diag(r)))
    for name, K in coins.items():
        C = coin(K) if K.shape == (3, 3) else K
        assert np.linalg.norm(C@C.conj().T - np.eye(4)) < 1e-12
        S, hist = R(C, nmax)
        print("%-8s" % name, " | ".join(" ".join("%.6f" % x for x in h) for h in hist), " min gap %.2e" % np.diff(np.linalg.eigvalsh(S)).min(), flush=True)
