#!/usr/bin/env python3
"""More adversarial tests (floating point, NOT proof):
 (1) Lemma 4.5 with many new modes (#N up to 25) and with the sharper constant of my second derivation, (4/3) L^s + 2.2 #N;
 (2) an example which shows that the factor #N in Lemma 4.5 cannot be dropped;
 (3) Lemma 4.6 with up to 30 dynamic modes;
 (4) the inequalities for the exponents in Lemma 5.5 (a), (b), (c) for random INTEGER modes with (2.2), for smaller values of q, with explicit
     powers of r (the statement has q = 10^8; the structure of the proof is the same for all q)."""
import random, math
from series_test import S, Sys, br, dij, qn, qn_h_flat, convert, rnd_series, rnd_poly, rnd_mono, kappa, padd
L2 = math.log2
import series_test
def rnd_poly(rng, sp, size, scale):                                     # at most 4 different spectators in one monomial (cost)
    P = {}
    for _ in range(size):
        k = tuple(sorted((i, rng.randint(1, 3)) for i in rng.sample(sp, rng.randint(0, min(4, len(sp))))))
        P[k] = P.get(k, 0)+scale*10**rng.uniform(-3, 0)
    return P
series_test.rnd_poly = rnd_poly

def t45(trials, seed=21):
    rng = random.Random(seed); w1 = w2 = 0; done = 0
    while done < trials:
        nd = rng.randint(1, 5); ns = rng.randint(5, 25); modes = rng.sample(range(-200, 201), nd+ns)
        um = 1e-28; up = 1e-22
        typ = {j: rng.choice('cf') for j in modes[:nd]}
        u = {j: um*(up/um)**rng.random() for j in typ}; J = {j: 8*u[j]*(1+3*rng.random()) for j in typ if typ[j] == 'c'}
        p = {i: 10**rng.uniform(-12, 0) for i in modes[nd:]}
        old = Sys(typ, u, um, up, p, J)
        N = rng.sample(modes[nd:], rng.randint(1, ns)); ntyp = dict(typ); nJ = dict(J)
        fac = 10**(-rng.uniform(12, 20)); nu = {j: (u[j]*fac if typ[j] == 'c' else u[j]*10**(-rng.uniform(0, 10))) for j in typ}
        for i in N:
            b = (0.25/len(N)/2)**(1/S)*p[i]/math.e**2
            if rng.random() < .5: ntyp[i] = 'f'; nu[i] = b*rng.uniform(.5, 1)
            else: ntyp[i] = 'c'; nJ[i] = b*.9; nu[i] = b*.1*(.5)**(1/S)
        numin = min(list(nu.values())+[um]); nup = max(list(nu.values())+[up*1e-3])
        new = Sys(ntyp, nu, numin, nup, {i: p[i] for i in p if i not in N}, nJ)
        G = rnd_series(rng, old, rng.randint(1, 3), 2)
        # add monomials which are linear in many s_i with coefficients ~ 1/<i>
        m = rnd_mono(rng, typ, 2); G[m] = padd(G.get(m, {}), {((i, 1),): rng.uniform(.5, 1)/br(i) for i in rng.sample(list(p), rng.randint(1, ns))})
        H = convert(G, old, new, nJ, 2); L = max([1.0, up/nup]+[u[j]/nu[j] for j in typ]); sg = rng.choice([0, .5, 1.0])
        a, b = qn(H, new, sg), qn(G, old, sg)
        w1 = max(w1, a/((1+len(N))*L**S*b)); w2 = max(w2, a/((4/3*L**S+2.2*len(N))*b)); done += 1
    print("Lemma 4.5, #N <= 25: max LHS/((1+#N) L^s RHS) = %.3f; max LHS/(((4/3)L^s + 2.2 #N) RHS) = %.3f" % (w1, w2))

def needN():
    for n in (1, 5, 25, 60):
        spec = list(range(1, n+1)); p = {i: 1e-14 for i in spec}; um = 1e-28
        old = Sys({0: 'f'}, {0: 1e-20}, um, 1e-10, p, {}); G = {(): {((i, 1),): 1/br(i) for i in spec}}
        b = (0.25/n/2)**(1/S)*1e-14/math.e**2; b = max(b, um)
        new = Sys({**{0: 'f'}, **{i: 'f' for i in spec}}, {**{0: 1e-20}, **{i: b for i in spec}}, um, 1e-10, {}, {})
        print("   #N = %2d: [[G]]~/[[G]] = %.2f  (L = 1)" % (n, qn(convert(G, old, new, {}, 2), new, 0.0)/qn(G, old, 0.0)))

def t46(trials, seed=23):
    rng = random.Random(seed); wa = wb = 0; n = 0
    while n < trials:
        modes = list(range(-25, 26)); rng.shuffle(modes); nd = rng.randint(8, 30); ns = rng.randint(0, 6); dyn, spec = modes[:nd], modes[nd:nd+ns]
        a = rng.choice([1, 3, 8]); de = rng.choice([1.0, .5]); part = 'ab'[n % 2]
        typ = {j: ('c' if rng.random() < .2 else 'f') for j in dyn}; c3 = 1e-26 if part == 'b' else 1.0
        Rj = {j: (1.0 if typ[j] == 'c' else c3*br(j)**(-a)) for j in dyn}
        CL = max([1.0]+[Rj[jp]/(r**a*Rj[j]) for j in dyn for jp in dyn for r in range(2, 9) if br(jp) >= br(j)/r])
        up, um = 1e-3, 1e-6; u = {j: um*(up/um)**rng.random() for j in dyn}; J = {j: 8*u[j]*(1+3*rng.random()) for j in dyn if typ[j] == 'c'}
        p = {i: 10**rng.uniform(-3, 0) for i in spec}; old = Sys(typ, u, um, up, p, J); Fs = {}
        for _ in range(rng.randint(2, 8)):
            # random word with charge 0 and momentum 0: choose letters, close the momentum with the last one
            for _t in range(200):
                r = rng.choice([2, 4, 6]); w = [(rng.choice(dyn), 1 if t % 2 else -1) for t in range(r-1)]
                P = sum(j*e for j, e in w); last = -P*1
                e = -sum(e for _, e in w)
                if abs(e) == 1 and (last*e) in typ: w.append((last*e, e)); break
            else: continue
            d = {}
            for j, e in w:
                x, y = d.get(j, (0, 0))
                if typ[j] == 'c': d[j] = (x+(-1 if e == 1 else 1), y)      # u_j = .. e^{-i theta}
                else: d[j] = (x+1, y) if e == 1 else (x, y+1)
            if rng.random() < .3:
                j = rng.choice(dyn)
                if typ[j] == 'c': x, y = d.get(j, (0, 0)); d[j] = (x, y+1)
            m = tuple(sorted((j, v) for j, v in d.items() if v != (0, 0)))
            k = dict(kappa(m, typ)); assert sum(k.values()) == 0 and sum(x*y for x, y in k.items()) == 0
            Fs[m] = padd(Fs.get(m, {}), rnd_poly(rng, old.sp, 2, 10**rng.uniform(-6, 0)))
        if not Fs: continue
        nu = {j: Rj[j]*u[j] for j in dyn}
        if part == 'a':
            N = rng.sample(spec, rng.randint(0, len(spec))); ntyp = dict(typ)
            for i in N: ntyp[i] = 'f'; nu[i] = (0.25/len(N)/2)**(1/S)*p[i]/math.e**2*rng.random()
            new = Sys(ntyp, nu, min(list(nu.values())+[um]), max(list(nu.values())+[up]), {i: p[i] for i in spec if i not in N}, dict(J))
            wa = max(wa, qn_h_flat(convert(Fs, old, new, J), new, 0.0)/(CL**S*qn(Fs, old, de)))
        else:
            nJ = {j: (J[j] if typ[j] == 'c' else nu[j]*rng.uniform(8, 200)) for j in dyn}
            new = Sys({j: 'c' for j in dyn}, nu, min(list(nu.values())+[um]), up, dict(p), nJ)
            wb = max(wb, qn(convert(Fs, old, new, nJ, 2), new, 0.0)/(CL**S*qn(Fs, old, de)))
        n += 1
    print("Lemma 4.6, up to 30 dynamic modes: max LHS/(C_L^s RHS): (a) %.3f, (b) %.3f" % (wa, wb))

# ------------------------------------------------------------------------------------------------ Lemma 5.5 with integer modes
mu, g = 1e-3, 1e-4
class Num:
    def __init__(s, q, M, m0, n):
        s.q, s.M = q, M; s.m = [m0]
        for _ in range(n): s.m.append(math.ceil(1.001*s.m[-1]-1e-9))
        s.lA = -0.99*m0-2
    def Y(s, n): return 3*s.m[n]/s.q                                     # log2
    def la(s, y): return s.lA-s.M*y
    def lu(s, n, y): return max(-1.2*s.m[n]-s.q*y, -2.4*s.m[n])
    def close(s, n, y): return s.la(y) >= -(1.2+g)*s.m[n]-s.q*y
    def nu(s, y):
        n = 0
        while s.Y(n) < y: n += 1; s.m.append(math.ceil(1.001*s.m[-1]-1e-9)) if n >= len(s.m) else None
        return n
    def amp(s, n, y):                                                   # log2 alpha in S_n, and log2 of the unit
        if y > s.Y(n): return (-0.9*s.m[n]-s.q/2*y)/2, None
        if s.close(n, y): return s.la(y)/2, -(1.2+2*g)*s.m[n]-s.q*y
        return s.lu(n, y)/2, s.lu(n, y)
    def amp0l(s, l, y):                                                 # log2 alpha in S_{0,l}
        if y > s.Y(l): return (-0.9*s.m[l]-s.q/2*y)/2
        if s.close(0, y): return s.la(y)/2
        a, b = s.Y(l)/8, s.Y(l)/4; psi = 0 if y <= a else 1 if y >= b else (y-a)/(b-a)
        base = s.lu(0, y) if y <= s.Y(0) else -2.4*s.m[s.nu(y)]
        return (base*(1-psi)+s.lu(l, y)*psi)/2
def rlam(rng, Ymax, r, top=None):
    """r letters (n, +-1) with (2.2); scales chosen at random; the last two letters close charge and momentum"""
    while True:
        lam = []; sg = [1]*(r//2)+[-1]*(r//2); rng.shuffle(sg)
        sc = [rng.random()**rng.choice([.3, 1, 3])*Ymax for _ in range(r)]
        if top: sc[0] = top
        for t in range(r-1): lam.append((rng.choice([-1, 1])*max(0, int(2**min(sc[t], 900)*rng.uniform(.5, 1))) if rng.random() < .97 else 0, sg[t]))
        P = sum(n*e for n, e in lam); lam.append((-P*sg[-1], sg[-1]))
        k = {}
        for n, e in lam: k[n] = k.get(n, 0)+e
        k = {n: v for n, v in k.items() if v}
        if k: return lam, k
def lb(n): return L2(max(1, abs(n)))
def t55(trials, seed=29):
    rng = random.Random(seed); wab = wc = -1e9; cnt = [0, 0]
    for _ in range(trials):
        q = rng.choice([10, 20, 50]); M = q*rng.choice([10, 40, 200]); m0 = rng.choice([400, 1000, 3000])*q//10
        n = rng.choice([0, 0, 1, 3, 30, 900]); N = Num(q, M, m0, n+2); r = rng.choice([6, 6, 6, 8, 10, 16])
        # (a) (n=0), (b) (n>=1)
        for _t in range(60):
            lam, k = rlam(rng, N.Y(0), r)
            if max(lb(x) for x, _ in lam) > 5*N.Y(n)+9: continue
            if max(lb(x) for x in k) > N.Y(0): continue
            if n and (sum(abs(v) for v in k.values()) < 6 or any(N.la(lb(x)) >= -0.99*N.m[n-1] for x in k)): continue
            x, xm = N.m[n], N.m[n-1] if n else N.m[0]
            yc = 0.0                                                    # largest close mode (log2)
            yc = max(0.0, ((1.2+g)*x+N.lA)/(M-q))
            amps = [N.amp(n, lb(z))[0] for z, _ in lam]; tot = sum(amps)
            lim = -2.97*xm+(1.2+2*g)*x+q*yc                             # the claimed maximal exponent
            lim = max(lim, -1.98*xm)
            for h in set(z for z, _ in lam):
                a, un = N.amp(n, lb(h))
                if un is None: continue
                if h in k: E = tot-un
                else: E = tot-2*a                                       # one factor u_h from I_h, the other powers of I_h are <= 1
                wab = max(wab, (E-lim)/(q*L2(r))); cnt[0] += 1
        # (c)
        l = rng.choice([1, 2, 10, 100, 700]); N = Num(q, M, m0, l+1); x = N.m[l]
        for _t in range(60):
            top = rng.uniform(N.Y(l-1), N.Y(l)); lam, k = rlam(rng, N.Y(l), r, top)
            w1 = max(lb(z) for z in k)
            if not (N.Y(l-1) < w1 <= N.Y(l)): continue
            w4 = sorted((lb(z) for z, _ in lam), reverse=True)[3]
            E = sum(N.amp0l(l, lb(z)) for z, _ in lam)+min(0.0, 4*q*(3+L2(r)+w4)-2*q*w1)
            wc = max(wc, (E+4.8*x-6)/(q*(3+L2(r)))); cnt[1] += 1
    print("Lemma 5.5, integer modes, q in {10,20,50}: (a),(b): %d cases, max (exponent - claimed maximum)/(q log2 r) = %.3f;" % (cnt[0], wab))
    print("                                          (c): %d cases, max (exponent + 4.8x - 6)/(q log2 (8r)) = %.3f   (allowed: a constant C)" % (cnt[1], wc))

if __name__ == "__main__":
    t45(400); print("The factor #N is necessary, example G = sum_i s_i/<i>:"); needN(); t46(300); t55(4000)
