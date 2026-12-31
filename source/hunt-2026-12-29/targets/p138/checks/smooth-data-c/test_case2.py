#!/usr/bin/env python3
"""Tests for Section S.5 of [S] / Section 3 of [P].

Exact integers for D(lambda), mpmath for the weights W(w)=exp(L(log w)).
Checks, for random and for exhaustive reduced monomials with sum s_i = 0, sum s_i n_i = 0:
  (T1) Case 2: |D|>=|sigma_3| w1 (opposite signs) resp. |D|>=w1^2 (equal signs), r W(w3)<=W(w1)/w1,
       | |n1|-|n2| | <= |sigma_3|, bound (S.16) with the explicit constant 2C(1+log w1)^a+1 (resp. 3)
  (T2) my second derivation (no cases):  A|Psi|/|D| <= K r^2 (1+log w1)^a o^2 W(w1)/w1^2 + r W(o), o=w3
Several L, with small M0 (the inequalities used need only M0>=2) and with M0=10^15.
"""
import random, itertools, sys
from mpmath import mp, mpf, log, exp, sqrt
mp.dps = 60

def make_L(kind, M0, alpha):
    M0 = mpf(M0)
    if kind == 'linear':
        return (lambda t: M0*t), M0, mpf(0)
    if kind == 'power':      # L'(t)=M0(1+t)^alpha
        a = mpf(alpha)
        return (lambda t: M0*((1+t)**(1+a)-1)/(1+a)), M0, a
    if kind == 'step':       # convex, piecewise linear with jumps of the slope at t=j: slope M0+j^alpha
        a = mpf(alpha)
        def L(t):
            j = int(mp.floor(t)); s = mpf(0)
            for i in range(j):
                s += M0 + mpf(i)**a if i > 0 else M0
            s += (t-j)*((M0+mpf(j)**a) if j > 0 else M0)
            return s
        return L, M0+1, a    # M0+j^a <= (M0+1)(1+t)^a
    raise ValueError

def br(n): return max(1, abs(n))

class W:
    def __init__(self, L): self.L = L; self.c = {}
    def logW(self, w):
        if w not in self.c: self.c[w] = self.L(log(mpf(w)))
        return self.c[w]

def check(sig, ns, r, Wf, C, a, st):
    """sig, ns: reduced letters sorted by decreasing |n|; r = degree of the full monomial (>= len)"""
    D = sum(s*n*n for s, n in zip(sig, ns))
    if D == 0: return
    w = [br(n) for n in ns]
    w1, w2, w3 = w[0], w[1], w[2]
    lw1 = Wf.logW(w1)
    # A*Psi / W(w1)
    psi = sum(s*exp(Wf.logW(x)-lw1) for s, x in zip(sig, w))
    q = abs(psi)/abs(D)
    o = w3
    # (T2)
    K = max(C, 4)
    rhs = K*r*r*(1+log(mpf(w1)))**a*mpf(o)**2/mpf(w1)**2 + r*exp(Wf.logW(o)-lw1)
    st['T2'] = max(st['T2'], q/rhs)
    st['nT2'] += 1
    # Case distinction
    if 64*r*r*w3*w3 <= w1:       # w3<=w1^{1/2}/(8r)
        st['case2'] += 1
        s3 = sum(s*n for s, n in zip(sig[2:], ns[2:]))
        assert abs(abs(ns[0])-abs(ns[1])) <= abs(s3), (sig, ns)
        assert r*exp(Wf.logW(w3)-lw1) <= mpf(1)/w1, ('rW(w3)', sig, ns, r)
        if sig[1] == -sig[0]:
            assert s3 != 0 and ns[0] != -ns[1]
            assert abs(D) >= abs(s3)*w1, ('D', sig, ns)
            bound = (2*C*(1+log(mpf(w1)))**a+1)/mpf(w1)**2
        else:
            assert abs(D) >= w1*w1
            bound = mpf(3)/mpf(w1)**2
            if ns[0] == -ns[1]: st['n1=-n2'] += 1
        st['S16'] = max(st['S16'], q/bound)
        ratio = exp(lw1-Wf.logW(w2))
        rb = exp(mpf(1)/4*C*(1+log(mpf(w1)))**a/sqrt(mpf(w1)))
        assert ratio <= rb, ('ratio', sig, ns)

def reduced_random(p, big, small):
    """random reduced monomial with p letters, two of size ~big, p-2 of size <= small"""
    while True:
        sig = [1]*(p//2)+[-1]*(p//2); random.shuffle(sig)
        ns = [random.randint(-small, small) for _ in range(p)]
        ns[0] = random.randint(max(1, big//2), big)*random.choice([1, -1])
        ns[1] = 0
        tot = sum(s*n for s, n in zip(sig, ns))
        ns[1] = -sig[1]*tot
        ok = True
        for i in range(p):
            for j in range(i):
                if ns[i] == ns[j] and sig[i] == -sig[j]: ok = False
        if not ok: continue
        z = sorted(zip(ns, sig), key=lambda x: -abs(x[0]))
        return [s for n, s in z], [n for n, s in z]

random.seed(12345)
configs = [('linear', 2, 0), ('linear', 7, 0), ('power', 2, 0.5), ('power', 3, 0.9), ('step', 2, 0.5), ('step', 5, 0.9),
           ('linear', 10**15, 0), ('power', 10**15, 0.5), ('power', 10**15, 0.95), ('step', 10**15, 0.5)]
for kind, M0, al in configs:
    L, C, a = make_L(kind, M0, al)
    Wf = W(L)
    st = dict(T2=mpf(0), S16=mpf(0), case2=0, nT2=0); st['n1=-n2'] = 0
    for _ in range(6000):
        p = random.choice([4, 4, 6, 8])
        r = p + 2*random.choice([0, 0, 1, 2])
        big = random.choice([1100, 5000, 10**5, 10**7])
        small = random.choice([1, 2, 5, 40, 1000])
        sig, ns = reduced_random(p, big, small)
        check(sig, ns, r, Wf, C, a, st)
    # exhaustive r=4 near the diagonal with small modes
    for n1 in [1024, 1025, 2000, 65536]:
        for d in range(-3, 4):
            for n3 in range(-3, 4):
                for sg in itertools.product([1, -1], repeat=3):
                    s1, s2, s3 = sg
                    for n2 in (n1+d, -n1+d):
                        s4 = -(s1+s2+s3)
                        if abs(s4) != 1: continue
                        n4 = -s4*(s1*n1+s2*n2+s3*n3)
                        ns = [n1, n2, n3, n4]; sig = [s1, s2, s3, s4]
                        if any(ns[i] == ns[j] and sig[i] == -sig[j] for i in range(4) for j in range(i)): continue
                        z = sorted(zip(ns, sig), key=lambda x: -abs(x[0]))
                        check([s for n, s in z], [n for n, s in z], 4, Wf, C, a, st)
    print(kind, 'M0=%g' % M0, 'alpha=%s' % al, 'tested', st['nT2'], 'case2', st['case2'], 'with n1=-n2:', st['n1=-n2'],
          'max(lhs/rhs) of (S.16): %s' % mp.nstr(st['S16'], 5), ' of (T2): %s' % mp.nstr(st['T2'], 5))
    sys.stdout.flush()
print('all assertions passed')
