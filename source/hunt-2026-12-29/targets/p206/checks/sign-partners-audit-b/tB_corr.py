"""Black-box test of 5.6(6), independent of the table S_new.

(Q^{B*}-Q^A) and (H^{B*}-H^A) have disjoint spectra  <=>  for every shift h the mean over the torus of
      theta1(z) (Q^{B*}-Q^A)(z) * theta2(z+h) (H^{B*}-H^A)(z+h)
vanishes (theta1, theta2: K-invariant functions of (t,a); this stability is what 5.6(7) needs).  By the argument of my second derivation this mean
already vanishes when z runs only through a coset of the finite group  K^ x (Z/q)_w x (Z/q1)_u^n1 x prod_nu {0,1/2}^2_b.  We evaluate that mean
for random z and random h (z and z+h lie in different cells, h moves ALL variables, also t, w, u, b)."""
import numpy as np, math
from model import *
from tB_identities import random_point
from tB_signs import fibre_functions
rng = np.random.default_rng(17)

def label_fibre(L, u, t):
    """c_S, c'_S on u + (Z/q1)^n1 as list of 1-d fibres"""
    out = []
    for nu in range(1, L.n1 + 1):
        z = u[nu - 1] - L.M1 ** nu * t + np.arange(L.q1) / L.q1
        a, b, _ = L.c1(z); out.append((a, b))
    return out

for m2 in (1, 2):
    S = StepB(m2=m2, sigma=2); q = S.W.q; N = 2 ** S.n_hat; Lb = S.Lab
    nb = 2 + S.nK - 1
    for trial in range(3 if m2 == 1 else 1):
        t, A, w = random_point(S, 1)
        while True:
            # half of the trials: shift close to an element of K^ (so that the same gadget-pairs of sheets are compared), else arbitrary
            if trial % 2 == 0:
                ht = rng.uniform(-.004, .004); hA = (0.5 * rng.integers(0, 2, S.n_hat) + rng.uniform(-.004, .004, S.n_hat)); hw = rng.uniform(-.004, .004)
            else:
                ht = rng.choice([.3, 0.]) + rng.uniform(-.05, .05); hA = rng.random(S.n_hat); hw = rng.random()
            t2 = (t + ht) % 1; A2 = (A + hA) % 1; w2 = (w + hw) % 1
            if S.omega(w2, S.p_of(t2, A2)) > S.eps / 2 and (.29 < t2 < .41 or .59 < t2 < .71): break
        F1, c1W, _, _, n1 = fibre_functions(S, t, A, w, .05)
        F2, _, c2Wp, _, n2 = fibre_functions(S, t2, A2, w2, .05)
        # note: point (A+s, w+j/q) of the first orbit is matched with (A2+s, w2+j/q) = first + h
        u = rng.random(Lb.n1); hu = rng.random(Lb.n1)
        lab1 = label_fibre(Lb, u, t); lab2 = label_fibre(Lb, (u + hu) % 1, t2)
        mS = np.prod([a[0].mean() for a in lab1]); mSp = np.prod([a[1].mean() for a in lab2]); mSS = np.prod([(a[0] * b[1]).mean() for a, b in zip(lab1, lab2)])
        rr = []
        for nu in range(nb):
            b = rng.random(2); hb = rng.random(2); E4 = 0.5 * np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
            rr.append((rho((b + E4) % 1) * rho((b + hb + E4) % 1)).mean())
        # K-invariant multipliers
        AA1 = (A + S.shifts)[:, :m2]; AA2 = (A2 + S.shifts)[:, :m2]
        th1 = 1 + .7 * np.cos(4 * np.pi * AA1[:, 0] + 2 * np.pi * t); th2 = 1 - .6 * np.sin(4 * np.pi * AA2[:, 0] - 6 * np.pi * t2)
        X = F1['x'][:, None]; Y = F2['y'][:, None]
        U1 = X + F1['qs']; U2 = Y + F2['hs']                       # parts of x^, y^ without rho
        tot = 0.0; gross = 0.0
        # mean over K^ x Z/q x u-fibre x b-translations of (cS cW x^ - x)(c'S c'W y^ - y)
        T = th1[:, None] * th2[:, None]
        a = c1W[None] * U1; b_ = c2Wp[None] * U2
        val = mSS * a * b_ - mS * a * Y - mSp * X * b_ + X * Y
        tot += (T * val).mean(); gross += abs(T * a * b_).mean()
        for nu in range(nb):
            v = mSS * rr[nu] * (c1W * F1['A'][nu]) * (c2Wp * F2['B'][nu])
            tot += (T * v).mean(); gross += abs(T * v).mean()
        # for comparison: the same with the WRONG pairing of walls (c instead of c' in H): should not vanish in general
        F2c = S.W.c_fibre(w2, S.p_of(t2, A2))[0]
        print("m''=%d trial %d: %d and %d cells on the two fibres; correlation = %.2e (size of the summands %.2e)" % (m2, trial, n1, n2, tot, gross))
        assert abs(tot) < 1e-11 * max(1, gross)
