#!/usr/bin/env python3
"""Constructive run of Steps 1-4 of the proof of Proposition 3, with the constants of the text.

Model: the circle R/PZ with mesh 1/L (group Z/(PL), measure 1/L * counting). y in E subset [0,1), beta with values in the mesh.
Q_N: multiplier min(|xi|/N,1), xi in (1/P)Z, |xi|<=L/2.  C_E = max multiplicity of alpha on E (Lemma 1 in the model).
lambda is defined by <T,Q T> = lambda^2/4: this is all that Step 1 gives and all that Steps 2-4 use.
Every displayed inequality is checked; the ratio (left side)/(right side) is recorded.
"""
import numpy as np, sys
from math import pi, log2, ceil, sqrt

class Model:
    def __init__(s, L, P, E, beta):
        s.L, s.P, s.n = L, P, L*P
        s.E = np.array(sorted(E)); s.b = np.array([beta[y] for y in s.E]); s.al = s.E+s.b
        s.meas = len(s.E)/L
        s.CE = np.bincount((s.al - s.al.min())).max()          # multiplicity of alpha
        xi = np.fft.fftfreq(s.n, d=1/L)                        # frequencies in (1/P)Z
        s.xi = xi
    def norm(s, F): return sqrt((abs(F)**2).sum()/s.L)
    def inner(s, F, G): return (F*np.conj(G)).sum()/s.L
    def T(s, f, g):
        out = np.zeros(s.n, complex); x = np.arange(s.n)
        for y, a in zip(s.E, s.al): out += f[(x+a) % s.n]*g[(x+y) % s.n]
        return out/s.L
    def Q(s, N, F): return np.fft.ifft(np.fft.fft(F)*np.minimum(abs(s.xi)/N, 1))
    def Lam(s, f, g, h): return (s.T(f, g)*h).sum()/s.L
    def ind(s, S): r = np.zeros(s.n, complex); r[S] = 1; return r
    def ES(s, S1):                                              # S1 boolean array on the group
        r = np.zeros(s.n); r[s.E % s.n] = S1[s.b % s.n]; return r
    def D(s, N, S1):                                            # D_N(z;S) = int_E 1_S(beta(y)+z) (Q 1_E(S))(y-z) dy
        u = s.Q(N, s.ES(S1)).real; z = np.arange(s.n); r = np.zeros(s.n)
        for y, b in zip(s.E, s.b): r += S1[(b+z) % s.n]*u[(y-z) % s.n]
        return r/s.L

def run(mod, N, f, g, rec, tol=1e-9):
    s = mod; f = f/s.norm(f); g = g/s.norm(g)
    T = s.T(f, g); H = s.Q(N, T); lam = 2*sqrt(max(s.inner(T, H).real, 0))
    if lam < 1e-3: return None                                  # no output (T=0 up to rounding): nothing to test
    E, CE = s.meas, s.CE
    def chk(name, lhs, rhs):                                    # claim lhs >= rhs
        assert lhs >= rhs*(1-tol)-tol, (name, lhs, rhs)
        rec.setdefault(name, []).append(lhs/rhs if rhs > 0 else np.inf)
    chk("|E|^1/2>=lam/2", sqrt(E), lam/2)
    chk("supH", 2*sqrt(CE), abs(H).max()); chk("normH", sqrt(E), s.norm(H))
    lvl = lambda F: np.where(abs(F) > 0, np.floor(np.log2(np.where(abs(F) > 0, abs(F), 1))), 10**6).astype(int)
    lf, lg = lvl(f), lvl(g); js = sorted(set(lf)-{10**6}); is_ = sorted(set(lg)-{10**6})
    m = 0
    while 4*sqrt(CE)*E*2.0**-m > lam**2/16: m += 1
    M = 16*(2*m+1)*E/lam**2; c0 = lam**2/(8*(2*m+1))
    fj = {j: np.where(lf == j, f, 0) for j in js}; gi = {i: np.where(lg == i, g, 0) for i in is_}
    Hb = np.conj(H); far = bad = rest = 0.; best = None; tot = 0
    for j in js:
        for i in is_:
            v = s.Lam(fj[j], gi[i], Hb); tot += v; a, b = s.norm(fj[j]), s.norm(gi[i])
            if abs(i-j) > m: far += abs(v)
            elif b > M*a: bad += abs(v)
            else:
                rest += abs(v)
                if a*b > 0 and (best is None or abs(v)/(a*b) > best[0]): best = (abs(v)/(a*b), j, i)
    assert abs(tot-lam**2/4) < 1e-8
    chk("(a)", 4*sqrt(CE)*E*2.0**-m, far); chk("(b)", (2*m+1)*E/M, bad); chk("remaining", rest, lam**2/8)
    chk("(2.6)", best[0], c0); _, j, i = best
    F, Gg = fj[j], gi[i]; nf, ng = s.norm(F), s.norm(Gg)
    # Step 3: all breakpoints in rho and theta
    sup = np.nonzero(F)[0]; psi = (np.angle(F[sup])/(2*pi)) % 1
    lev = np.unique(np.concatenate([[0.], abs(F[sup])])); rhos = (lev[:-1]+lev[1:])/2/2**(j+1.)
    if len(rhos) > 12: rhos = rhos[np.linspace(0, len(rhos)-1, 12).astype(int)]; full = False
    else: full = True
    br = np.unique(np.concatenate([psi, (psi-.5) % 1])); th = (br+np.roll(br, -1)+np.where(np.arange(len(br)) == len(br)-1, 1, 0))/2 % 1
    if len(th) > 40: th = th[np.linspace(0, len(th)-1, 40).astype(int)]; full = False
    W = np.zeros(s.n, complex)                                  # W(t): Lambda(1_S,g_i,Hb) = sum_{t in S} W(t)
    z = np.nonzero(Gg)[0]
    for y, b in zip(s.E, s.b): np.add.at(W, (z+b) % s.n, Gg[z]*Hb[(z-y) % s.n])
    W /= s.L**2
    bst = None
    for r in rhos:
        for t in th:
            sel = sup[(abs(F[sup]) > 2**(j+1.)*r) & (((psi-t) % 1) <= .5)]
            v = abs(W[sel].sum())
            if bst is None or v > bst[0]: bst = (v, sel)
    need = 2.0**-j*c0*nf*ng/(2*pi)
    chk("Step3", bst[0], need)
    S1 = np.zeros(s.n); S1[bst[1]] = 1; b = 2.0**-j*nf; gs = Gg/ng; Ts = s.T(S1.astype(complex), gs)
    chk("|S*|<=b^2", b*b, S1.sum()/s.L); chk("L1(g*)", 2.0**m*M*b, abs(gs).sum()/s.L)
    chk("(2.7)", abs(s.inner(Ts, H)), c0*b/(2*pi))
    c1 = c0**2/(4*pi**2*E); QT = s.Q(N, Ts); form = s.inner(QT, Ts).real
    chk("(2.8)", form, c1*b*b)
    # Step 4
    zz = np.arange(s.n); J = np.zeros(s.n, complex)
    for y, bb in zip(s.E, s.b): J += QT[(zz-y) % s.n]*S1[(zz+bb) % s.n]
    J /= s.L
    assert abs((np.conj(gs)*J).sum()/s.L-form) < 1e-9
    zp = int(np.argmax(abs(J))); chk("J", abs(J[zp]), c1*b/(2.0**m*M))
    S = np.roll(S1, -zp)                                        # S = S* - z'
    D = s.D(N, S); assert abs((gs[(zp+zz) % s.n]*D).sum()/s.L-J[zp]) < 1e-9, "(2.9)"
    c2 = c1/(2.0**m*M); chk("Prop3", s.norm(D), c2*sqrt(S.sum()/s.L))
    rec.setdefault("eta(S)", []).append(s.norm(D)/sqrt(S.sum()/s.L)); rec.setdefault("lam", []).append(lam)
    rec.setdefault("m", []).append(m); return lam, s.norm(D)/sqrt(S.sum()/s.L)

def main(trials, seed):
    rng = np.random.default_rng(seed); rec = {}
    for t in range(trials):
        L = int(rng.choice([24, 48, 96])); P = 5
        E = [y for y in range(L) if rng.random() < rng.choice([.5, .9, 1.])] or [0]
        kind = rng.integers(5)
        if kind == 0: be = {y: int(rng.integers(0, L)) for y in E}
        elif kind == 1: be = {y: 2*y for y in E}
        elif kind == 2: be = {y: int(L//4) for y in E}
        elif kind == 3: be = {y: int((y*y) % 7) for y in E}
        else: be = {y: int(3*((y//4) % 5)**2 % 5) for y in E}
        mod = Model(L, P, E, be); N = float(rng.choice([1, 2, 4, 8]))
        n = L*P
        def rf():
            p = rng.choice([.5, 1., 2.]); F = (rng.normal(size=n)+1j*rng.normal(size=n))*np.exp(p*rng.normal(size=n)*2)
            return F*(rng.random(n) < rng.choice([.05, .3, 1.]))+1e-6*(rng.random() < .5)
        f, g = rf(), rf()
        if rng.random() < .5:                                    # improve f, g a little: alternate towards a large output
            for _ in range(3):
                h = np.conj(mod.Q(N, mod.T(f, g))); h /= mod.norm(h)+1e-30
                # best f for fixed g, h: conj of the kernel
                x = np.arange(n); F = np.zeros(n, complex)
                for y, a in zip(mod.E, mod.al): F[(x+a) % n] += np.conj(g[(x+y) % n]*h)
                f = F/(mod.norm(F)+1e-30)
        if mod.norm(f) == 0 or mod.norm(g) == 0: continue
        run(mod, N, f, g, rec)
    print("trials:", len(rec["lam"]), " lambda in [%.3g, %.3g]" % (min(rec["lam"]), max(rec["lam"])), " m in", (min(rec["m"]), max(rec["m"])))
    for k, v in rec.items():
        if k not in ("lam", "m"): print("  %-16s min ratio lhs/rhs = %.4g" % (k, np.min(v)))

if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 200, int(sys.argv[2]) if len(sys.argv) > 2 else 0)
