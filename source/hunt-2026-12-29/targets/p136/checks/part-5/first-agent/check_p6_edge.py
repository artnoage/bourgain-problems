#!/usr/bin/env python3
"""First agent, Section 30.7, Step 3, items 3 to 8: numerical test (80-bit floating point, NOT a part of any proof) with the harmonics of Part 3,
15.2-15.4, m = 2, and toy parameters g = 0.3, rho = 1/4 which do not depend on eps_1. The Hamiltonian is h*(p) + sum w_k(p) cos(k.x) with
h* = |p|^2/2 + eh^2 (k(J0+p)-k(J0)), eh^2 = mu0^(-1/2) eps_1. For eps_1 -> 0 the following must be bounded (g, rho, beta fixed):
  |p_i - mu_i v_i|/eps_1                                       (30.15)
  |p_i - P(n_i)|/eps_1^2                                       item 4 (beta)
  |R|/eps_1^4,  R = G_i - sum_{k not in O} w_k(p_i)(1-cos k.x)   (15.30)
  |d_p H(phat_i,x) - mu_i v_i|/eps_1^2                         Lemma 15.2(b)
  max |w_k(p_i)/w_k(0) - 1|/eps_1 for the slow levels           item 7
For comparison: the same numbers if p_i is computed from |p|^2/2 instead of h* (the choice which would be wrong)."""
import numpy as np
from itertools import combinations_with_replacement as cwr
from collections import defaultdict
LD = np.longdouble; m = 2; lam = LD(1)
weak = {9, 11, 19, 21, 23}; sw = {33, 39}
vec = lambda s: {int(a): c for a, c in s}
pats = {'al': vec([(24, -1), (25, 2), (27, -2), (28, 1)]), 'be': vec([(4, -1), (5, 2), (7, -2), (8, 1)]),
        'ga': vec([(37, -1), (38, 2), (40, -2), (41, 1)]), 'ze': vec([(14, 1), (15, -2), (17, 2), (18, -1)])}
sh = lambda v, j: {n+44*j: c for n, c in v.items()}
def sext(pos, neg):
    d = defaultdict(int)
    for n in pos: d[n] += 1
    for n in neg: d[n] -= 1
    return {n: c for n, c in d.items() if c}
L1 = sext((8, 14, 42), (2, 24, 38)); L2 = sext((35, 76, 81), (37, 68, 87)); L3 = sext((0, 36, 59), (14, 15, 66))
S0 = sext((0, 29, 33), (3, 20, 39)); S1 = sext((24, 33, 37), (27, 28, 39))
kA = sext((20, 23, 23), (21, 21, 24)); kB = sext((8, 11, 11), (9, 9, 12)); kP = sext((9, 11, 28), (4, 21, 23)); kM = sext((4, 19, 19), (9, 9, 24))
dot = lambda u, v: sum(c*v.get(n, 0) for n, c in u.items())
# K_0: neutral sextics in C_0 u C_1 without switch modes, weak part <= 2, orthogonal to the 8 patterns
cls = lambda n: (n//44, 'w' if n % 44 in weak else 's' if n % 44 in sw else 'r')
act = [n for n in range(88) if n % 44 not in sw]
groups = defaultdict(list)
for t in cwr(act, 3): groups[(sum(t), sum(x*x for x in t))].append(t)
P8 = [sh(v, j) for v in pats.values() for j in (0, 1)]; K0 = []
for lst in groups.values():
    for i in range(len(lst)):
        for l in range(i):
            if set(lst[i]) & set(lst[l]): continue
            k = sext(lst[i], lst[l]); s = defaultdict(int)
            for n, c in k.items(): s[cls(n)] += c
            if any(s.values()) or sum(abs(c) for n, c in k.items() if n % 44 in weak) > 2 or any(dot(k, v) for v in P8): continue
            K0.append(k)
print("|K_0| up to sign:", len(K0), "(Part 3: 353)")
E = [n for n in range(44*(m+1)) if n % 44 not in sw]+[44*m+33, 44*m+39]; E.sort(); ix = {n: i for i, n in enumerate(E)}; NE = len(E)
def arr(k):
    a = np.zeros(NE, LD)
    for n, c in k.items(): a[ix[n]] = c
    return a
inE = lambda k: all(n in ix for n in k)
per = {}
for j in range(m+1):
    for k in K0+[L1, L2, L3, S0, S1]:
        kk = sh(k, j)
        if inE(kk): per[tuple(sorted(kk.items()))] = kk
per = [arr(k) for k in per.values()]
tent = {(X, j): arr(sh(k, j)) for j in range(m+1) for X, k in (('A', kA), ('B', kB), ('P', kP), ('M', kM))}
gg, rho = LD(3)/10, LD(1)/4
rj = lambda j: max(LD(2)**-j, rho)
J0 = np.array([rj(n//44)*(gg if n % 44 in weak else 1) for n in E], LD)
n_ = np.array(E, LD); basis = [np.array([1 if cls(n) == (j, t) else 0 for n in E], LD) for j in range(m+1) for t in 'rw']+[np.array([1 if n % 44 in sw else 0 for n in E], LD), n_ % 2, n_-60, (n_-60)**2/1000]
Q = []
for b in basis:                         # Gram-Schmidt twice, in long double
    for _ in range(2):
        for q in Q: b = b-(q@b)*q
    Q.append(b/np.sqrt(b@b))
Q = np.array(Q); PH = lambda v: v-Q.T@(Q@v)
assert max(abs(k-PH(k)).max() for k in per+list(tent.values())) < 1e-15 and abs(J0-(J0-PH(J0))).max() < 1e-15
K = np.array(per+[tent[(X, j)] for j in range(m+1) for X in 'ABPM']); nper = len(per)
gk = np.array([LD(-1)]*nper+[LD(-1), LD(-1), LD(1)/2, LD(1)/2]*(m+1)); tid = {(X, j): nper+4*j+'ABPM'.index(X) for j in range(m+1) for X in 'ABPM'}
absK = abs(K)/2
D2 = np.array([[0 if a == b else LD(1)/(a-b)**2 for b in E] for a in E], LD)
mu0 = J0.sum()
def W(p, e1):                          # values and gradients of w_k (no truncation needed: p is small on the modes of small J0)
    J = J0+p; v = -gk*e1**2*np.exp(absK@np.log(J)); return v, v[:, None]*absK/J
kf = lambda J: lam/2*((J**2)@(D2@J)); dk = lambda J: lam/2*(2*J*(D2@J)+D2@(J**2))
def model(e1, new=True):
    eh2 = e1/np.sqrt(mu0) if new else LD(0)
    h = lambda p: p@p/2+eh2*(kf(J0+p)-kf(J0)); dh = lambda p: PH(p+eh2*dk(J0+p))
    return h, dh
def maxpoint(h, dh, v, sel, e1):       # the point of {h + sum_{sel} w_k <= 1/8} where p.v is maximal
    vn = v/np.sqrt(v@v); M = LD(1)/2
    p = M*vn
    for it in range(200):
        if len(sel): w, dw = W(p, e1); H = h(p)+w[sel].sum()-LD(1)/8; gr = dh(p)+PH(dw[sel].sum(0))
        else: H = h(p)-LD(1)/8; gr = dh(p)
        r = gr-M*vn; dM = -(H-p@r)/(p@vn)      # Newton-like step: Hessian ~ Id
        step = -r+dM*vn; p = p+step; M = M+dM
        if abs(step).max() < 1e-18: break
    return p, M/np.sqrt(v@v)
def vvec(z, y):
    r = np.zeros(NE, LD); y = list(y)+[LD(0)]
    for j in range(m+1):
        a = y[j+1]-y[j]; b = y[j+1]+y[j]-LD(2)**-j*z
        r += a*arr(sh(pats['al'], j))+b*arr(sh(pats['be'], j))+y[j+1]*arr(sh(pats['ga'], j))+LD(2)**-j*z*arr(sh(pats['ze'], j))
    return r
def theta(x):
    t = [LD(x)]
    for j in range(m): t.append(min(t[j], LD(2)**-j-t[j]))
    return t
rng = np.random.default_rng(3); X = [PH(rng.normal(size=NE).astype(LD)*3) for _ in range(6)]
def analyse(i, e1, wrong=False):
    th = theta(LD(i)/2**m); v = vvec(LD(1), th); beta = [abs(LD(2)**-j-2*th[j]) for j in range(m+1)]
    vs = ['A' if th[j] <= LD(2)**(-j-1) else 'B' for j in range(m+1)]
    osc = [tid[(Y, j)] for j in range(m+1) if beta[j] > .05 for Y in 'ABPM' if Y != vs[j]]
    sel = np.array([q for q in range(len(K)) if q not in osc]); slow = [tid[(Y, j)] for j in range(m+1) if beta[j] <= .05 for Y in 'ABPM']
    h, dh = model(e1); hd = model(e1, new=not wrong)
    p, mu = maxpoint(*hd, v, sel, e1); Pn, _ = maxpoint(h, dh, v, np.array([], int), e1)
    w, dw = W(p, e1); R = r = 0
    for x in X:
        ph = p-PH(sum(w[k]/(mu*(K[k]@v))*np.cos(K[k]@x)*K[k] for k in osc)) if osc else p
        wh, dwh = W(ph, e1); c = np.cos(K@x)
        G = LD(1)/8-h(ph)-wh@c; main = (w[sel]*(1-c[sel])).sum(); R = max(R, abs(G-main))
        r = max(r, np.sqrt(((dh(ph)+PH(dwh.T@c)-mu*v)**2).sum()))
    w0, _ = W(0*p, e1); rel = max([abs(w[k]/w0[k]-1) for k in slow] or [LD(0)])
    pb = np.sqrt(((p-Pn)**2).sum()); return [np.sqrt(((p-mu*v)**2).sum())/e1, pb/e1**2, R/e1**4, r/e1**2, rel/e1, main/e1**2], p, v
if __name__ == "__main__":
    print("modes:", NE, " harmonics:", len(K), " mu0 = %.3f" % mu0)
    for wrong in (False, True):
        print("p_i from h* (the definition of the text):" if not wrong else "for comparison, p_i from |p|^2/2:")
        print("  i  eps_1    |p_i-mu_i v_i|/e  |p_i-P(n_i)|/e^2   R/e^4      |r|/e^2    slow coeff/e   (main term/e^2)")
        for i in range(2**(m-1)+1):
            for e1 in (LD('1e-2'), LD('3e-3'), LD('1e-3'), LD('3e-4')):
                a, p, v = analyse(i, e1, wrong); print("  %d  %.0e   " % (i, e1)+"  ".join("%12.4g" % float(x) for x in a))
    # (alpha): Lipschitz constant of n -> P(n)
    h, dh = model(LD('1e-2')); worst = 0
    for _ in range(40):
        a = PH(rng.normal(size=NE).astype(LD)); a /= np.sqrt(a@a); b = a+PH(rng.normal(size=NE).astype(LD))*LD(rng.choice([.001, .01, .1])); b /= np.sqrt(b@b)
        a1, _ = maxpoint(h, dh, a, np.array([], int), LD('1e-2')); b1, _ = maxpoint(h, dh, b, np.array([], int), LD('1e-2'))
        worst = max(worst, np.sqrt(((a1-b1)**2).sum())/np.sqrt(((a-b)**2).sum()))
    print("(alpha): max |P(n)-P(n')|/|n-n'| over 40 pairs, eps_1 = 1e-2: %.4f (<= 1; it is 1/2 for |p|^2/2)" % worst)
