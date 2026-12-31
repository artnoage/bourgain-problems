#!/usr/bin/env python3
"""t3: Lemma 7 (a) and the second line of (b) with genuine letter sets S_r and partitions of unity (SSA (1.6),(1.7)),
for a Schottky group in PSL_2(C); the scale tau DEPENDS on the first two letters (u,a_0).

For random g with eta_g ~ s the program sums over all words (u,a0,b1,a1,...,bk,ak):
  A = sum prod psi_{e_i}(Z(P_i))                 (has to be 1: this is (a) for F = delta at P_1)
and compares prod psi with W~ w_{a_k}(Z_g) for every word for which one of the two is not 0.
Group elements and points in 60-digit arithmetic, partition functions in double precision. Not a proof.
"""
import numpy as np, random, sys
import mpmath as mpm
mpm.mp.dps = 60
rng = random.Random(7)

def mat(p, q, lam, th):
    l = lam*np.exp(1j*th); M = np.array([[p, l-p*q], [1, -q]], dtype=complex); return M/np.sqrt(-l+0j)
GENS = [mat(-1.0+0.1j, 1.05+0.0j, 0.30, 0.7), mat(0.05+1.0j, -0.1-1.1j, 0.28, 2.1), mat(0.1+0.05j, 1.3+1.2j, 0.21, -1.3)]
m = len(GENS); L = GENS+[np.linalg.inv(g) for g in GENS]
def mmul(A, B): return (A[0]*B[0]+A[1]*B[2], A[0]*B[1]+A[1]*B[3], A[2]*B[0]+A[3]*B[2], A[2]*B[1]+A[3]*B[3])
def minv(A): return (A[3], -A[1], -A[2], A[0])
def mact(M, P):
    z, t = P; a, b, c, e = M; w = c*z+e; D = abs(w)**2+abs(c)**2*t*t
    return ((a*z+b)*mpm.conj(w)+a*mpm.conj(c)*t*t)/D, t/D
MG = []
for g in GENS:
    a, b, c, e = [mpm.mpc(complex(x)) for x in (g[0, 0], g[0, 1], g[1, 0], g[1, 1])]
    r = mpm.sqrt(a*e-b*c); MG.append((a/r, b/r, c/r, e/r))
ML = MG+[minv(g) for g in MG]
MO = (mpm.mpc(0.13, -0.07), mpm.mpf('0.6'))
def mword(w):
    M = ML[w[0]]
    for j in w[1:]: M = mmul(M, ML[j])
    return M
O = (0.13-0.07j, 0.6)

def act(M, P):
    z, t = P; a, b, c, e = M[0, 0], M[0, 1], M[1, 0], M[1, 1]
    w = c*z+e; D = abs(w)**2+abs(c)**2*t*t
    return ((a*z+b)*np.conj(w)+a*np.conj(c)*t*t)/D, t/D
def pqlam(M): return M[0, 0]/M[1, 0], -M[1, 1]/M[1, 0], abs(M[1, 0])**-2.0
def inv(M): return np.array([[M[1, 1], -M[0, 1]], [-M[1, 0], M[0, 0]]])
def fixpt(j):
    ev, V = np.linalg.eig(L[j]); k = int(np.argmax(abs(ev))); return V[0, k]/V[1, k]
FIX = [fixpt(j) for j in range(2*m)]

def bump01(x):   # 1 on [0,2], 0 for x>=4, smooth in between
    if x <= 2: return 1.0
    if x >= 4: return 0.0
    u = (x-2)/2; f = np.exp(-1/(1-u)); g = np.exp(-1/u); return f/(f+g)

class Letters:
    """maximal r-separated set {x_i} in (a fine sample of) Lambda, v_i, psi_i"""
    def __init__(s, r, fine=30.0):
        s.r = r; pts = []; els = []
        st = [(L[i], i, None, (i,)) for i in range(2*m)]
        while st:
            M, last, pre, wd = st.pop(); lam = pqlam(M)[2]
            if pre is None and lam <= r: pre = wd
            if lam < r/fine:
                j = next(j for j in range(2*m) if (j-last) % (2*m) != m)
                z = FIX[j]; pts.append((M[0, 0]*z+M[0, 1])/(M[1, 0]*z+M[1, 1])); els.append(pre); continue
            for j in range(2*m):
                if (j-last) % (2*m) != m: st.append((M@L[j], j, pre, wd+(j,) if pre is None else wd))
        pts = np.array(pts); order = list(range(len(pts))); rng.shuffle(order)
        X = []; V = []; free = np.ones(len(pts), bool)
        for i in order:
            if free[i]:
                X.append(pts[i]); V.append(els[i]); free &= abs(pts-pts[i]) >= r
        s.x = np.array(X); s.mv = [mword(w) for w in V]
        s.v = [np.array([[complex(M[0]), complex(M[1])], [complex(M[2]), complex(M[3])]]) for M in s.mv]
        s.mpq = [(M[0]/M[2], -M[3]/M[2]) for M in s.mv]
        s.pql = [(complex(p), complex(q), float(1/abs(M[2])**2)) for (p, q), M in zip(s.mpq, s.mv)]
        lams = [t[2]/r for t in s.pql]; s.lamrange = (min(lams), max(lams)); s.n = len(X)
    def psi_all(s, z, wide=4.0):
        """{i: psi_i(z)} for all i with |z-x_i| < wide*r"""
        d = abs(s.x-z)/s.r; idx = np.nonzero(d < max(wide, 4.0))[0]
        out = {}; prod = 1.0
        for i in idx:
            th = bump01(d[i]); out[int(i)] = th*prod; prod *= 1-th
        return out
    def psi(s, i, z):
        d = abs(s.x[:i+1]-z)/s.r; v = bump01(d[i])
        if v == 0: return 0.0
        for j in np.nonzero(d[:i] < 4)[0]: v *= 1-bump01(d[j])
        return v
    def w(s, i, x):   # w_a(x)=psi_a(ax)
        M = s.v[i]; D = M[1, 0]*x+M[1, 1]
        if D == 0: return 0.0
        return s.psi(i, (M[0, 0]*x+M[0, 1])/D)

def random_g(s):
    M = None; last = None
    while True:
        j = rng.randrange(2*m)
        if last is not None and (j-last) % (2*m) == m: continue
        M = ML[j] if M is None else mmul(M, ML[j]); last = j
        if mact(M, MO)[1] <= s: return M

def run(h, rp, taus, k, s1rel, samples):
    S = {}
    def get(r):
        if r not in S: S[r] = Letters(r)
        return S[r]
    st = dict(A=0.0, diff=0.0, hts=[9e9, 0.0], c2=9e9, words=0, onlyW=0, onlyP=0, reuse=[0, 0])
    U, A0 = get(h), get(rp)
    for _ in range(samples):
        tau_min = min(taus); s = h*rp*tau_min**(2*k)*s1rel*tau_min
        g = random_g(s); P1 = mact(g, MO); tot = 0.0
        # recursion over the words: state = (level, point, product psi, product w so far, previous letter)
        stack = [(0, P1, 1.0, 1.0, None, None, None)]
        while stack:
            lev, P, pr, wr, prevS, previ, tau = stack.pop()
            if lev == 2*k+2:
                wlast = prevS.w(previ, complex(P[0])); W = wr*wlast
                if pr > 0 or W > 0:
                    st['words'] += 1; tot += pr; st['diff'] = max(st['diff'], abs(pr-W)/tau)
                    if pr == 0: st['onlyW'] += 1
                    if W == 0: st['onlyP'] += 1
                    s1 = float(P1[1])/(h*rp*tau**(2*k)); q = float(P[1])/s1
                    st['hts'] = [min(st['hts'][0], q), max(st['hts'][1], q)]
                continue
            LS = U if lev == 0 else A0 if lev == 1 else get(tau)
            for i, ps in LS.psi_all(complex(P[0]), 5.0).items():
                p, q, lam = LS.pql[i]
                wn = wr if prevS is None else wr*prevS.w(previ, p)
                if pr*ps == 0 and wn == 0: continue
                Q = mact(minv(LS.mv[i]), P)
                if pr*ps > 0: st['c2'] = min(st['c2'], float(mpm.sqrt(abs(Q[0]-LS.mpq[i][1])**2+Q[1]**2)))
                t2 = tau
                if lev == 1:      # tau depends on (u,a_0)
                    t2 = taus[(previ+i) % len(taus)]; st['reuse'][(previ+i) % len(taus)] += 1
                stack.append((lev+1, Q, pr*ps, wn, LS, i, t2))
        st['A'] = max(st['A'], abs(tot-1))
    sizes = {f"{r:g}": (S[r].n, float(round(S[r].lamrange[0], 3)), float(round(S[r].lamrange[1], 3))) for r in S}
    return st, sizes

if __name__ == "__main__":
    for k, h, rp, taus, s1rel, samples in [(1, 0.1, 0.01, (0.06, 0.03), 0.02, 200), (1, 0.1, 0.003, (0.02, 0.01), 0.02, 200),
                                           (1, 0.1, 0.001, (0.006, 0.003), 0.02, 200), (1, 0.1, 0.0003, (0.002, 0.001), 0.02, 200),
                                           (1, 0.1, 0.0001, (0.0004, 0.0002), 0.02, 200), (1, 0.1, 0.00005, (0.0001, 0.00005), 0.02, 200), (1, 0.1, 0.00002, (0.00004, 0.00002), 0.02, 200), (2, 0.1, 0.0001, (0.0004, 0.0002), 0.02, 100), (2, 0.1, 0.00005, (0.0001, 0.00005), 0.02, 100)]:
        st, sizes = run(h, rp, taus, k, s1rel, samples)
        print(f"k={k} h={h} r'={rp} tau in {taus} (depends on u,a0; choices {st['reuse']}), {samples} random g: max |sum of prod psi - 1| = {st['A']:.1e};"
              f" words with prod psi or W~w != 0: {st['words']} (only W~w: {st['onlyW']}, only psi: {st['onlyP']});"
              f" max |prod psi - W~w|/tau = {st['diff']:.2f}; eta_g/s_1 in [{st['hts'][0]:.1e},{st['hts'][1]:.1e}]; min |P_(i+1)-q| = {st['c2']:.3f};"
              f" letters (number, lam/r) {sizes}", flush=True)
