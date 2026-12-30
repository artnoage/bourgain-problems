"""One step of Prop. 6.1 on one orbit H=F_2^q (all formulas of 1.2(d), 1.3, 1.4, Lemma 1.1, 1.5, 6.6-6.8).
Items: (sites tuple, type 'P','C','T', amplitude^2 weight).  Waves j have formal frequencies k_j=5^j: random theta are given by
their base-5 digits, so e(k_j theta) is computed exactly up to rounding, for any number of waves."""
import numpy as np
from math import pi

def cluster_vectors(Psi, sites, typ):
    """returns (A, SA) on the sites (S_alpha A computed with the pattern of 1.5, exact group structure)"""
    psi = Psi[list(sites)]
    if typ == 'P':
        a, b = psi; A = np.array([np.exp(1j * a), np.exp(-1j * a)]); return A, -A[::-1]
    a1 = sites[0]; gam = [a1 ^ s for s in sites]          # gamma_i = a_1+a_i, gamma_1=0
    if typ == 'C':
        chi = np.array([1, 1, -1, -1.])                    # nontrivial character of Gamma={0,g2,g3,g2+g3}: chi(g2)=1, chi(g3)=chi(g4)=-1
        A = 1j * chi * (1 / np.tan(psi) + 1j)
        SA = -A + .5 * chi * (chi * A).sum()
    else:
        A = 1 + 1j * np.tan(psi); SA = A - .5 * A.sum()
    assert gam[1] ^ gam[2] == gam[3]
    return A, SA

def best_partner(Psi, sites, rng=None, cmin=None):
    N = len(Psi); s = np.arange(N); m = np.full(N, 9.)
    for a in sites: m = np.minimum(m, np.abs(np.sin(Psi[a] + Psi[a ^ s])))
    m[0] = 0
    if cmin is not None:
        ok = np.nonzero(m >= cmin)[0]
        k = rng.choice(ok) if len(ok) else m.argmax()
    else: k = m.argmax()
    return int(k), m[k]

class Step:
    def __init__(self, Psi, f3, items, C1delta, partners):
        """items: list of (sites, type, weight w): A_j = (C1delta*w)^(1/2) * cluster vector"""
        self.Psi, self.f3, self.N = Psi, f3, len(Psi); N = self.N
        self.u = np.exp(1j * Psi); self.J = len(items); self.s = partners
        self.act = [[] for _ in range(N)]                  # act[a] = list of (j, A_j(a), A_j^#(a))
        self.sites = []
        for j, (S, typ, w) in enumerate(items):
            A, SA = cluster_vectors(Psi, S, typ); c = np.sqrt(C1delta * w)
            self.sites.append(S)
            for a, x, y in zip(S, A, SA): self.act[a].append((j, c * x, np.conj(c * y)))
        self.shadow = [[] for _ in range(N)]               # waves j with a+s_j in S_j
        for j, S in enumerate(self.sites):
            for a in S: self.shadow[a ^ self.s[j]].append(j)
        for a in range(N): self.act[a].sort(key=lambda t: t[0])
        self.build()
    def R(self, a, j):
        """R_r(a) for all r whose larger index is j: dict (j,j',sigma)->value ; (j,j,0) stands for 2k_j"""
        L = self.act[a]; me = [t for t in L if t[0] == j]
        if not me: return {}
        _, Aj, Bj = me[0]; out = {(j, j, 1): Aj * np.conj(Bj)}
        for jp, Ap, Bp in L:
            if jp >= j: break
            out[(j, jp, -1)] = Aj * np.conj(Ap) + np.conj(Bj) * Bp
            out[(j, jp, 1)] = Aj * np.conj(Bp) + np.conj(Bj) * Ap
        return out
    def build(self):
        """for every site a: list of (j,j',sigma,D(a),D^#(a))"""
        N, u, Psi = self.N, self.u, self.Psi; self.corr = []
        self.minsin = 9.
        for a in range(N):
            lst = []
            for j in set([t[0] for t in self.act[a]] + self.shadow[a]):
                b = a ^ self.s[j]; Ra, Rb = self.R(a, j), self.R(b, j); sg = 2j * np.sin(Psi[a] + Psi[b])
                self.minsin = min(self.minsin, abs(sg) / 2)
                for key in set(Ra) | set(Rb):
                    ra, rb = Ra.get(key, 0), Rb.get(key, 0)
                    Da = (ra * np.conj(u[b]) + u[a] * rb) / sg; Db = (rb * np.conj(u[a]) + u[b] * ra) / sg
                    lst.append(key + (Da, -np.conj(Db)))   # S_beta D(a) = -D(b)
            self.corr.append(lst)
    def eval(self, ph, parts=False):
        """ph: array (ntheta,J) of e(k_j theta).  returns f^+ (ntheta,N), optionally B, E"""
        T = ph.shape[0]; B = np.zeros((T, self.N), complex); E = np.zeros_like(B)
        for a in range(self.N):
            for j, x, y in self.act[a]: B[:, a] += x * ph[:, j] + y * np.conj(ph[:, j])
            for j, jp, sg, D, Ds in self.corr[a]:
                z = ph[:, j] * (ph[:, jp] if sg > 0 else np.conj(ph[:, jp]))
                E[:, a] += D * z + Ds * np.conj(z)
        return (self.f3 + B + E, B, E) if parts else self.f3 + B + E
    def summary(self):
        res = np.zeros(self.N); en = np.zeros(self.N); Q = np.zeros(self.N); n = np.zeros(self.N, int)
        for a in range(self.N):
            for j, x, y in self.act[a]:
                res[a] += abs(np.conj(self.u[a]) * x + self.u[a] * np.conj(y)); en[a] += abs(x) ** 2 + abs(y) ** 2
                Q[a] += abs(x) + abs(y); n[a] += 1
        return res, en, Q, n

def random_theta(T, J, rng):
    d = rng.integers(0, 5, size=(T, J + 24)).astype(float); w = 5. ** -np.arange(1, 24)
    ph = np.empty((T, J), complex)
    for j in range(J): ph[:, j] = np.exp(2j * pi * (d[:, j:j + 23] @ w))
    return ph

def walsh(v):
    v = np.array(v, complex); h = 1
    while h < len(v):
        w = v.reshape(-1, 2, h); v = np.stack([w[:, 0] + w[:, 1], w[:, 0] - w[:, 1]], 1).reshape(-1); h *= 2
    return v
