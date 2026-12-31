#!/usr/bin/env python3
"""Test of my second derivation of Lemma 4.5 (floating point, random; NOT proof).  For a series G, a system, e, iota=(i,j) and an index kappa put
     N^e_iota(kappa) = sum_{kappa(m)=kappa} (||G^iota_{m,e}|| / omega_iota(supp m, e))^s e^{s sigma |m|}.
Step B (only the letters of the old modes, their units and centres change):  N^0 -> <= L^s N^0,  N^e -> <= N^e (e nonempty).
Step A (one mode i becomes dynamic; beta_i = 2 (e^2 (J_i+u_i)/p_i)^s <= 1/4):
     N^0_new <= (1-beta_i)^{-1} N^0 + e^{2s} (1-beta_i)^{-1} N^{1}_{(i,i)},      N^e_new <= (1-beta_i)^{-1} N^e   (e nonempty).
Together:  [[G]]~ <= ((4/3) L^s + (4/3) e^{2s} #N) [[G]].
The largest quotients LHS/RHS over all kappa, iota, e are printed for each step."""
import random, math
import series_test as st
from series_test import S, Sys, br, dij, qn, convert, rnd_series, kappa, supp, deg, parts, pnorm, rnd_mono, padd
from collections import defaultdict

def rnd_poly(rng, sp, size, scale):
    P = {}
    for _ in range(size):
        k = tuple(sorted((i, rng.randint(1, 3)) for i in rng.sample(sp, rng.randint(0, min(3, len(sp))))))
        P[k] = P.get(k, 0)+scale*10**rng.uniform(-3, 0)
    return P
st.rnd_poly = rnd_poly

def Nq(G, sy, sig, spect=None):
    """kappa -> (N^0, {iota: (N^1, N^2, N^12)})"""
    sp = spect if spect is not None else sy.sp
    R = {}
    for m, P in G.items():
        k = kappa(m, sy.typ); a0, d = R.setdefault(k, [0.0, defaultdict(lambda: [0.0, 0.0, 0.0])])
        w0 = min([sy.u[j] for j in supp(m)]) if m else sy.up; f = math.exp(S*sig*deg(m, sy.typ))
        R[k][0] += (pnorm(P, sy.p)/w0)**S*f
        for i in sp:
            for j in sp:
                _, b, c, x = parts(P, i, j, sy.p); t = d[(i, j)]
                t[0] += (b*br(i))**S*f; t[1] += (c*br(j))**S*f; t[2] += (x*sy.um*dij(i, j))**S*f
    return R

def main(trials=300, seed=5):
    rng = random.Random(seed); wB0 = wBe = wA0 = wAe = wT = 0.0
    for _ in range(trials):
        nd = rng.randint(1, 4); ns = rng.randint(2, 5); modes = rng.sample(range(-12, 13), nd+ns); um = 1e-28; up = 1e-22
        typ = {j: rng.choice('cf') for j in modes[:nd]}; u = {j: um*(up/um)**rng.random() for j in typ}
        J = {j: 8*u[j]*(1+3*rng.random()) for j in typ if typ[j] == 'c'}; p = {i: 10**rng.uniform(-12, 0) for i in modes[nd:]}
        old = Sys(typ, u, um, up, p, J); G = rnd_series(rng, old, rng.randint(2, 8), 3); sig = rng.choice([0.0, .5, 1.0])
        if rng.random() < .5:                                            # monomials linear in one new action, the critical case
            m = rnd_mono(rng, typ, 3); G[m] = padd(G.get(m, {}), {((i, 1),): rng.uniform(.5, 1)/br(i) for i in p})
        fac = 10**(-rng.uniform(0, 1)*rng.choice([1, 15])-12*(rng.random() < .5))
        # (i): new units; close modes stay close (with a small shift), far modes stay far or become close
        ntyp, nu, nJ = {}, {}, {}
        for j in typ:
            if typ[j] == 'c':
                ntyp[j] = 'c'; nu[j] = u[j]*min(fac, 1e-4*rng.random()+1e-9); nJ[j] = J[j]*(1+rng.uniform(-1, 1)*1e-6)
            elif rng.random() < .5: ntyp[j] = 'f'; nu[j] = u[j]*min(1, fac*10**rng.uniform(0, 1))
            else: nJ[j] = u[j]*(1/(2*math.exp(S)))**(2/S)*rng.uniform(.3, 1); ntyp[j] = 'c'; nu[j] = nJ[j]*(.5)**(1/S)/math.e*rng.uniform(.3, 1)
        nup = max(list(nu.values())+[up*rng.choice([1, 1e-2, 1e-6])]); num = min(list(nu.values())+[um*1e-3]); L = max([1.0, up/nup]+[u[j]/nu[j] for j in typ])
        base = Nq(G, old, sig)
        cur = Sys(ntyp, dict(nu), num, nup, dict(p), dict(nJ)); H = convert(G, old, cur, nJ, 6); n0 = Nq(H, cur, sig)
        for k in n0:
            a, d = n0[k]; b, e = base[k]; wB0 = max(wB0, a/(L**S*b))
            for io in d:
                for x, y in zip(d[io], e[io]):
                    if x: wBe = max(wBe, x/y)
        N = rng.sample(sorted(p), rng.randint(1, len(p))); betas = []
        for i in N:                                                      # Step A, one mode after the other
            beta = .25/len(N)*rng.uniform(.5, 1); b = (beta/2)**(1/S)*p[i]/math.e**2
            t2, u2, J2 = dict(cur.typ), dict(cur.u), dict(cur.J)
            if rng.random() < .5: t2[i] = 'f'; u2[i] = b
            else: t2[i] = 'c'; J2[i] = b*rng.uniform(.9, .999); u2[i] = min(b-J2[i], J2[i]/8)
            new = Sys(t2, u2, min(cur.um, u2[i]), max(cur.up, u2[i]), {l: x for l, x in cur.p.items() if l != i}, J2)
            K = convert(H, cur, new, J2, 6); beta = 2*(math.e**2*(J2.get(i, 0)+u2[i])/p[i])**S; P = 1/(1-beta); betas.append(beta)
            o, n = Nq(H, cur, sig), Nq(K, new, sig)
            for k in n:
                a, d = n[k]; b_, e = o[k]; wA0 = max(wA0, a/(P*b_+math.exp(2*S)*P*e[(i, i)][0]))
                for io in d:
                    for x, y in zip(d[io], e[io]):
                        if x: wAe = max(wAe, x/(P*y))
            H, cur = K, new
        wT = max(wT, qn(H, cur, sig)/((4/3*L**S+4/3*math.exp(2*S)*len(N))*qn(G, old, sig)))
    print("Step B: max quotient, e empty %.4f, e nonempty %.4f" % (wB0, wBe))
    print("Step A: max quotient, e empty %.4f, e nonempty %.4f" % (wA0, wAe))
    print("[[G]]~ / (((4/3) L^s + (4/3) e^{2s} #N) [[G]]): max %.4f" % wT)
if __name__ == "__main__": main(600)
