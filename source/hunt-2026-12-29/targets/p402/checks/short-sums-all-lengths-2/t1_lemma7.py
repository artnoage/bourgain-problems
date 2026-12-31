#!/usr/bin/env python3
"""t1: Lemma 7 (b), (c) and formula (3.1), tested with words in a random Schottky group in Isom(H^(d+1)).

Written for the audit, independent of the author's programs.
gamma(x) = p + lam * O * J(x-q), J(v)=v/|v|^2; on H^(d+1) the same formula with O + 1 and |v|^2+h^2.
Letters of scale r are products of generators with lam in [r/C1, C1*r].
Reported: the errors divided by the size that Lemma 7 claims. They have to stay bounded if tau -> 0.
"""
import sys, random
from mpmath import mp, mpf, matrix, sqrt, eye, norm, det, log
mp.dps = 120

def vec(l): return matrix(l)
def dot(a, b): return sum(a[i]*b[i] for i in range(len(a)))
def nn(a): return dot(a, a)
def rand_unit(d):
    v = vec([mpf(random.gauss(0, 1)) for _ in range(d)])
    return v/sqrt(nn(v))
def refl(v):
    d = len(v); m = eye(d); s = nn(v)
    for i in range(d):
        for j in range(d):
            m[i, j] -= 2*v[i]*v[j]/s
    return m
def rand_orth(d, k):
    m = eye(d)
    for _ in range(k): m = m*refl(rand_unit(d))
    return m

class Mob:
    """data (p,q,lam,O)"""
    __slots__ = ("p", "q", "lam", "O", "d")
    def __init__(s, p, q, lam, O): s.p, s.q, s.lam, s.O, s.d = p, q, lam, O, len(p)
    def inv(s): return Mob(s.q, s.p, s.lam, s.O.T)
    def act(s, x, h=mpf(0)):
        v = x-s.q; D = nn(v)+h*h
        return s.p+(s.lam/D)*(s.O*v), s.lam*h/D
    def mul(s, t):
        """data of s o t by the limit of |x|^2 (st)'(x) R_x at infinity (own derivation)"""
        p, _ = s.act(t.p)
        q, _ = t.inv().act(s.q)
        v = t.p-s.q
        lam = s.lam*t.lam/nn(v)
        return Mob(p, q, lam, s.O*refl(v)*t.O)

def Jp(v):   # J'(v)
    return refl(v)/nn(v)
def J(v): return v/nn(v)
def opnorm_conf(M):  # M is a multiple of an orthogonal matrix
    d = M.rows
    return sqrt(sum(M[i, 0]**2 for i in range(d)))

def make_group(d, m, orient_free):
    # m generators, 2m disjoint balls
    cs = []
    while len(cs) < 2*m:
        c = vec([mpf(random.uniform(-1, 1)) for _ in range(d)])
        if all(nn(c-e) > mpf('0.36') for e in cs): cs.append(c)
    gens = []
    for i in range(m):
        p, q = cs[2*i], cs[2*i+1]
        rad = mpf(random.uniform(0.16, 0.27))
        # orientation preserving <=> det O = -1 (J reverses)
        k = random.choice([d, d+1]) if orient_free else (1 if d == 2 else random.choice([1, 3]))
        gens.append(Mob(p, q, rad**2, rand_orth(d, k)))
    L = gens+[g.inv() for g in gens]
    return L

def letters(L, scale, C1, first=None):
    """random reduced word with lam in [scale/C1, C1*scale]"""
    m = len(L)//2
    while True:
        i = random.randrange(2*m); g = L[i]; last = i
        for _ in range(400):
            if g.lam < scale/C1: break
            if g.lam <= C1*scale: return g
            j = random.randrange(2*m)
            if (j-last) % (2*m) == m: continue
            g = g.mul(L[j]); last = j

def run(d, k, tau, rp, h, s1, L, o, c2, tries):
    """returns maxima of errors / claimed size"""
    C1 = mpf(12)
    res = dict(line1=0, h31=0, rho=[mpf(10)**9, mpf(0)], zc=0, zc_strong=0, diff=0, zcn=0, diffn=0, prodn=0, dirn=0, sig=[mpf(10)**9, mpf(0)], prodO=0, count=0)
    n = 2*k+2
    while res['count'] < tries:
        # choose the letters from the left to the right, so that the conditions w != 0 hold
        ok = True
        scales = [h, rp]+[tau]*(2*k)
        e = [letters(L, scales[0], C1)]
        for i in range(1, n):
            for t in range(200):
                c = letters(L, scales[i], C1)
                if sqrt(nn(c.p-e[-1].q)) >= c2: break
            else: ok = False; break
            e.append(c)
        if not ok: continue
        gs = []
        for t in range(400):
            g = letters(L, s1, C1)
            Z, eta = g.act(o[0], o[1])
            if sqrt(nn(Z-e[-1].q)) >= c2: gs.append((Z, eta))
            if len(gs) == 2: break
        if len(gs) < 2: continue
        res['count'] += 1
        u, a0 = e[0], e[1]
        b = [e[2*l] for l in range(1, k+1)]            # b_1..b_k
        a = [a0]+[e[2*l+1] for l in range(1, k+1)]     # a_0..a_k
        Zl, ze = [], []
        for l in range(1, k+1):
            M = (b[l-1].lam/tau)*(Jp(b[l-1].p-a[l-1].q)*b[l-1].O*Jp(a[l].p-b[l-1].q))
            Zl.append(M)
            z = b[l-1].lam/tau/nn(b[l-1].p-a[l-1].q)/nn(a[l].p-b[l-1].q)
            ze.append(z)
            assert abs(opnorm_conf(M)-z) < mpf(10)**(-90)
        sig = tau**k
        for x in a: sig *= x.lam
        s = s1*h*rp*tau**(2*k)
        ends = []; hends = []
        for (Zg, etag) in gs:
            P = [None]*(n+2); P[n+1] = (Zg, etag)
            z = [None]*(n+2); z[n+1] = Zg
            for i in range(n, 0, -1):
                P[i] = e[i-1].act(*P[i+1])
                z[i] = e[i-1].act(z[i+1])[0]
                dist = sqrt(nn(P[i][0]-e[i-1].p)+P[i][1]**2)
                res['line1'] = max(res['line1'], dist/scales[i-1])
                if not P[i][1] <= scales[i-1]: res['line1'] = mpf('inf')
            rho = etag/nn(Zg-a[k].q)*u.lam/nn(a0.p-u.q)*sig/s
            pz = mpf(1)
            for x in ze: pz *= x
            res['h31'] = max(res['h31'], abs(P[1][1]/s/(rho*pz)-1)/tau)
            res['rho'] = [min(res['rho'][0], rho), max(res['rho'][1], rho)]
            dz = sqrt(nn(P[1][0]-z[1]))
            res['zc'] = max(res['zc'], dz/(h*s1**2))
            res['zc_strong'] = max(res['zc_strong'], dz/(h*rp*tau**(2*k)*s1**2))
            res['line1'] = max(res['line1'], sqrt(nn(z[2]-a0.p))/rp)
            res['zcn'] = max(res['zcn'], dz/((P[1][1]/etag)*etag**2))     # normalised by the actual derivative of the word
            ends.append(z[2]); hends.append(P[2][0])
        A = eye(d)*sig
        for l in range(k): A = A*a[l].O*Zl[l]
        A = A*a[k].O
        dm = J(gs[0][0]-a[k].q)-J(gs[1][0]-a[k].q)
        res['diff'] = max(res['diff'], sqrt(nn(ends[0]-ends[1]-A*dm))/(tau*sig))
        nA = opnorm_conf(A)
        res['diffn'] = max(res['diffn'], sqrt(nn(ends[0]-ends[1]-A*dm))/(tau*nA))
        res['dirn'] = max(res['dirn'], sqrt(nn(hends[0]-hends[1]-A*dm))/(tau*nA))      # directly for the points go' (Section 7 of the audit)
        q = sig/(rp*tau**(2*k)); res['sig'] = [min(res['sig'][0], q), max(res['sig'][1], q)]
        # second derivation: lam_E' O_E' = A (1+O(tau)) from the product formula
        E = e[1]
        for x in e[2:]: E = E.mul(x)
        res['prodO'] = max(res['prodO'], opnorm_max(E.lam*E.O-A)/(tau*sig)); res['prodn'] = max(res['prodn'], opnorm_max(E.lam*E.O-A)/(tau*nA))
    return res

def opnorm_max(M):
    return max(abs(M[i, j]) for i in range(M.rows) for j in range(M.cols))

if __name__ == "__main__":
    random.seed(20261231)
    f = lambda x: mp.nstr(x, 4)
    for d, k, free in [(2, 1, False), (2, 3, False), (3, 2, True), (5, 1, True), (3, 4, True)]:
        L = make_group(d, 3, free)
        o = (vec([mpf(random.uniform(-.5, .5)) for _ in range(d)]), mpf('0.7'))
        print(f"d={d} k={k} generators: 3, orientation reversing allowed: {free}, det O_i = {[int(mp.nint(det(g.O))) for g in L[:3]]}")
        for j in (2, 3, 4, 5):
            tau = mpf(10)**(-j); rp = tau**2; h = mpf('0.05'); s1 = tau**2/10
            r = run(d, k, tau, rp, h, s1, L, o, mpf('0.15'), 100)
            print(f"  tau=1e-{j}: |P_i-p|/r_i <= {f(r['line1'])}; (3.1): rel. error/tau <= {f(r['h31'])}, rho_g in [{f(r['rho'][0])},{f(r['rho'][1])}];"
                  f" |Z(uE'go')-u(E'Z_g)| / (h s1^2) <= {f(r['zc'])}, / (derivative of the word * eta_g^2) <= {f(r['zcn'])};"
                  f" difference formula: error/(tau*sigma) <= {f(r['diff'])}, error/(tau*|A|) <= {f(r['diffn'])}, the same for the points go': {f(r['dirn'])};"
                  f" |lam_E' O_E' - A|/(tau*|A|) <= {f(r['prodn'])}", flush=True)
