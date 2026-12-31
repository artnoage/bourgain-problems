"""Exact enumeration for the second derivation (Walsh functions, r=2):
f = prod_x (1 + r_x psi_x/2), psi_x = e^{-1/2} Im prod_{v in P_x} (1 + i eps_xv r_v/sqrt d).
Largest non-trivial Walsh coefficient of f, and the ratio E[p f]/||p||_inf."""
import numpy as np, itertools
def hadamard(k):
    H = np.array([[1]])
    for _ in range(k): H = np.block([[H, H], [H, -H]])
    return H
def walsh_transform(a):
    a = a.astype(float).copy(); n = len(a); h = 1
    while h < n:
        a = a.reshape(-1, 2*h)
        a = np.concatenate([a[:, :h]+a[:, h:], a[:, :h]-a[:, h:]], axis=1).reshape(-1); h *= 2
    return a/n
def run(eps, name, maxI):
    m, d = eps.shape                       # rows x, columns v (0 = v not in P_x)
    dd = int((eps[0] != 0).sum())
    R = 1-2*((np.arange(2**d)[:, None] >> np.arange(d)) & 1)   # all sign vectors
    psi = []
    for x in range(m):
        idx = np.nonzero(eps[x])[0]
        Phi = np.prod(1+1j*eps[x, idx]*R[:, idx]/np.sqrt(dd), axis=1)
        psi.append(np.exp(-.5)*Phi.imag)
    psi = np.array(psi)
    assert np.abs(psi).max() <= 1+1e-12
    best = {}
    for q in range(1, maxI+1):
        mx0 = mxJ = 0
        for I in itertools.combinations(range(m), q):
            c = walsh_transform(np.prod(psi[list(I)], axis=0))
            mx0 = max(mx0, abs(c[0])); mxJ = max(mxJ, np.abs(c[1:]).max())
            assert np.abs(c[1:]).max() <= 2**q/np.sqrt(dd)+1e-12          # my bound for J != empty
        best[q] = (mx0/2**q, mxJ/2**q)
    # polynomial p = sum eps_xv r_x r_v : sup norm = max_{r_Y} sum_x |sum_v eps_xv r_v| ; E[p f] = e^{-1/2} sqrt(d) m /2
    sup = np.abs(R @ eps.T).sum(axis=1).max()
    Epf = sum(0.5*(psi[x]*(R @ eps[x])).mean() for x in range(m))
    assert abs(Epf-0.5*np.exp(-.5)*np.sqrt(dd)*m) < 1e-9
    print(name, "d=%d m=%d  ratio E[pf]/||p||=%.4f" % (dd, m, Epf/sup), " max coeff by |I|: ", {q: "J=0: %.4f, J!=0: %.4f" % v for q, v in best.items()})
run(hadamard(2), "Hadamard", 4)
run(hadamard(3), "Hadamard", 5)
run(hadamard(4), "Hadamard", 3)
rng = np.random.default_rng(3)
# partially overlapping neighbourhoods: circulant bipartite graph, random signs
for d, nY in ((8, 14), (12, 16)):
    m = nY; eps = np.zeros((m, nY), int)
    for x in range(m):
        for i in range(d): eps[x, (x+i*(1 if x % 2 else 3)) % nY] = rng.choice([-1, 1])
    if (np.abs(eps).sum(1) == d).all(): run(eps, "overlap", 3)
