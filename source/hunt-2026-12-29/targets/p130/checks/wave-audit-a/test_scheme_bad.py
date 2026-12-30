"""
Formal test of the scheme of Sections 4.6, 4.7, 4.9 (exact rational arithmetic, formal power series in eps).

H_0 = sum omega_j I_j y_j + eps * P(z, zbar, y)     (bracket (4.1) with scale vs0)
Level 0: S0 substeps with F_i = (Y_i)_mu/(i l.omega) e_mu ; formula (4.12) for E_i is compared with the direct one.
Frequencies are updated with Z = sum eta_j I_j y_j.  Rescaling y = rho y', H_1 = rho^{-1} H, bracket scale vs1 = rho vs0.
Level 1: S1 substeps with the new frequencies.  VARIANT: some charge vectors are bad at level 0 (postponed), all are good at level 1.
Check: K(theta) = Psi(z=e^{i theta}, y=0) is invariant with frequency omega^(2), up to the order where Y was removed;
       action integrals are exactly I_j;   K real.
"""
from alg import *
import random, sys, time
from math import factorial


def gadd(A, B, f=1):
    return [add(a, b, f) for a, b in zip(A, B)]


def gpb(A, F, Is, vs, O):
    """graded bracket {A,F}, truncated at order O"""
    out = [dict() for _ in range(O + 1)]
    XFg = [XF(f, Is, vs) if f else None for f in F]
    for i, a in enumerate(A):
        if not a:
            continue
        for j in range(O + 1 - i):
            if XFg[j] is None:
                continue
            out[i + j] = add(out[i + j], trir(a, XFg[j], vs))
    return out


def lie(A, F, Is, vs, O):
    """A o phi_F^1 = sum_k ad^k/k!"""
    out = [dict(a) for a in A]
    t = A
    k = 1
    while True:
        t = gpb(t, F, Is, vs, O)
        t = [scal(a, Fr(1, k)) for a in t]
        if all(not a for a in t):
            break
        out = gadd(out, t)
        k += 1
        if k > O + 2:
            break
    return out


BAD=set()

def split(E, N):
    """monomials with |m|<=1, l != 0 ; y_j ; rest"""
    Y, Z, Qp = {}, {}, {}
    for (l, m), v in E.items():
        if sum(m) <= 1 and any(l) and l in BAD:
            Qp[(l, m)] = v      # postponed
        elif sum(m) <= 1 and any(l):
            Y[(l, m)] = v
        elif sum(m) == 1:
            Z[(l, m)] = v
        elif sum(m) == 0:
            pass  # constant
        else:
            Qp[(l, m)] = v
    return Y, Z, Qp


def level(H, om, Is, vs, O, steps, Phi, check412=True):
    """H graded without N; om graded list of frequency vectors is NOT used: divisors with the scalar part om (Fractions)"""
    N = len(Is)
    Nn = [dict() for _ in range(O + 1)]
    # omega may depend on eps: om[o][j]
    for o in range(O + 1):
        for j in range(N):
            if om[o][j] != 0:
                Nn[o] = add(Nn[o], scal(yk(N, j), om[o][j] * Is[j]))
    Tm = [dict(h) for h in H]
    Y = [split(h, N)[0] for h in Tm]
    for i in range(steps):
        # F = Y/(i l.omega) as series in eps: 1/(l.om) = expansion
        F = [dict() for _ in range(O + 1)]
        for o in range(O + 1):
            for (l, m), v in Y[o].items():
                dv = [sum(l[j] * om[q][j] for j in range(N)) for q in range(O + 1)]
                inv = [Fr(1) / dv[0]]
                for q in range(1, O + 1):
                    inv.append(-sum(dv[p] * inv[q - p] for p in range(1, q + 1)) / dv[0])
                for q in range(O + 1 - o):
                    if inv[q] != 0:
                        F[o + q] = add(F[o + q], {(l, m): v * Q(0, -inv[q])})
        # {N,F} = -Y
        chk = gpb(Nn, F, Is, vs, O)
        for o in range(O + 1):
            assert not add(chk[o], Y[o]), "homological equation"
        Tnew = lie(gadd(Nn, Tm), F, Is, vs, O)
        Tnew = gadd(Tnew, Nn, -1)
        if check412:
            # E_i = (T o phi - T) - int_0^1 (Y o phi^t - Y) dt
            E = gadd(lie(Tm, F, Is, vs, O), Tm, -1)
            t = Y
            k = 1
            while True:
                t = gpb(t, F, Is, vs, O)
                if all(not a for a in t):
                    break
                # int_0^1 t^k/k! ad^k Y dt = ad^k Y/(k+1)!
                E = gadd(E, [scal(a, Fr(1, factorial(k + 1))) for a in t], -1)
                k += 1
                if k > O + 2:
                    break
            T2 = gadd(gadd(Tm, Y, -1), E)
            for o in range(O + 1):
                d = add(T2[o], Tnew[o], -1)
                assert not d, ("(4.12)", o, d)
            Y = [split(e, N)[0] for e in E]
        Tm = Tnew
        for x in Phi:
            Phi[x] = lie(Phi[x], F, Is, vs, O)
        print("   substep", i, "lowest order of Y:", next((o for o in range(O + 1) if Y[o]), None), "terms", sum(len(a) for a in Tm), flush=True)
    return Tm


def run(seed, O=4, S0=2, S1=2, N=2):
    rng = random.Random(seed)
    Is = [Fr(rng.randint(1, 9), rng.randint(1, 9)) for _ in range(N)]
    vs0 = Fr(1, rng.randint(2, 9))
    rho = Fr(1, rng.randint(2, 9))
    om = [[Fr(j + 1) + Fr(rng.randint(-20, 20), 97) for j in range(N)]] + [[Fr(0)] * N for _ in range(O)]
    # perturbation: real, a few monomials of low degree
    P = randseries(N, rng, 2, 1, 1, 1, real=True)
    P = add(P, randseries(N, rng, 1, 2, 0, 1, real=True))
    P.pop(((0,) * N, (0,) * N), None)
    print("seed", seed, "P:", P, "I", Is, "vs", vs0, "rho", rho)
    H = [dict(), P] + [dict() for _ in range(O - 1)]
    H0 = [dict(h) for h in H]
    Phi = {}
    for k in range(N):
        Phi[("z", k)] = [zk(N, k)] + [dict() for _ in range(O)]
        Phi[("zb", k)] = [zbk(N, k)] + [dict() for _ in range(O)]
    om0 = [list(o) for o in om]
    global BAD
    ls=sorted(set(l for (l,m) in P if any(l) and sum(m)<=1))
    BAD=set()
    for l in rng.sample(ls,1):
        BAD|={l,tuple(-x for x in l)}
    print('   postponed charge vectors at level 0:',sorted(BAD))
    T0 = level(H, om, Is, vs0, O, S0, Phi)
    # frequencies
    def upd(Tm, om):
        om = [list(o) for o in om]
        R = []
        for o in range(O + 1):
            Y, Z, Qp = split(Tm[o], N)
            for (l, m), v in Z.items():
                j = m.index(1)
                assert v.b == 0
                om[o][j] += v.a / Is[j]
            R.append(add(Y, Qp))
        return om, R
    om, R = upd(T0, om)
    # rescale
    H1 = [{(l, m): v * rho ** (sum(m) - 1) for (l, m), v in r.items()} for r in R]
    Phi = {x: [{(l, m): v * rho ** sum(m) for (l, m), v in a.items()} for a in Phi[x]] for x in Phi}
    vs1 = vs0 * rho
    print('   lowest order of the postponed terms in H_1:',min([o for o in range(O+1) if any(l in BAD and sum(m)<=1 for (l,m) in H1[o])]+[O+1]))
    BAD=set()
    T1 = level(H1, om, Is, vs1, O, S1, Phi)
    om, R = upd(T1, om)
    left = min([o for o in range(O + 1) if any(sum(m) <= 1 for (l, m) in R[o])] + [O + 1])
    print("   remaining |m|<=1 terms start at order", left, "omega shift", [[str(x) for x in o] for o in om[1:3]])
    # K(theta): Fourier series graded
    K = {x: [{l: v for (l, m), v in a.items() if sum(m) == 0} for a in Phi[x]] for x in Phi}
    # reality
    for k in range(N):
        for o in range(O + 1):
            for l, v in K[("z", k)][o].items():
                assert K[("zb", k)][o].get(tuple(-x for x in l), Q(0)) == v.conj()

    def fmul(A, B):
        C = [dict() for _ in range(O + 1)]
        for i, a in enumerate(A):
            for j in range(O + 1 - i):
                for l, v in a.items():
                    for l2, w in B[j].items():
                        L = tuple(x + y for x, y in zip(l, l2))
                        C[i + j][L] = C[i + j].get(L, Q(0)) + v * w
        return [{l: v for l, v in c.items() if not v.iszero()} for c in C]

    zero = (0,) * N
    one = [{zero: Q(1)}] + [dict() for _ in range(O)]
    yy = []
    for k in range(N):
        t = fmul(K[("z", k)], K[("zb", k)])
        t[0] = dict(t[0])
        t[0][zero] = t[0].get(zero, Q(0)) - 1
        t[0] = {l: v for l, v in t[0].items() if not v.iszero()}
        yy.append([{l: v * (1 / vs0) for l, v in a.items()} for a in t])

    def evalser(Fg):
        out = [dict() for _ in range(O + 1)]
        for o in range(O + 1):
            for (l, m), v in Fg[o].items():
                Pp = [{zero: v}] + [dict() for _ in range(O)]
                for (t, k) in factors(l, m):
                    Pp = fmul(Pp, yy[k] if t == "y" else K[(t, k)])
                for q in range(O + 1 - o):
                    for L, w in Pp[q].items():
                        out[o + q][L] = out[o + q].get(L, Q(0)) + w
        return [{l: v for l, v in c.items() if not v.iszero()} for c in out]

    # invariance:  sum_q i (l.om[q]) K_{o-q,l}  =  [ {z_k, H_0} o K ]_o
    Hfull = [dict() for _ in range(O + 1)]
    for j in range(N):
        Hfull[0] = add(Hfull[0], scal(yk(N, j), om0[0][j] * Is[j]))
    Hfull = gadd(Hfull, H0)
    first_bad = O + 1
    for k in range(N):
        Xz = [br_z(k, h, Is[k], vs0) if h else {} for h in Hfull]
        rhs = evalser(Xz)
        for o in range(O + 1):
            lhs = {}
            for q in range(o + 1):
                for l, v in K[("z", k)][o - q].items():
                    lhs[l] = lhs.get(l, Q(0)) + v * Q(0, sum(l[j] * om[q][j] for j in range(N)))
            d = {l: lhs.get(l, Q(0)) - rhs[o].get(l, Q(0)) for l in set(lhs) | set(rhs[o])}
            d = {l: v for l, v in d.items() if not v.iszero()}
            if d:
                first_bad = min(first_bad, o)
    print("   invariance equation holds exactly up to order", first_bad - 1, "(truncation order", O, ")")
    # actions: mean over theta_j of  sum_k I_k (1/2i)(zb dz - z dzb)
    for j in range(N):
        tot = [dict() for _ in range(O + 1)]
        for k in range(N):
            dz = [{l: v * Q(0, l[j]) for l, v in a.items() if l[j]} for a in K[("z", k)]]
            dzb = [{l: v * Q(0, l[j]) for l, v in a.items() if l[j]} for a in K[("zb", k)]]
            A = fmul(K[("zb", k)], dz)
            B = fmul(K[("z", k)], dzb)
            for o in range(O + 1):
                for l in set(A[o]) | set(B[o]):
                    v = (A[o].get(l, Q(0)) - B[o].get(l, Q(0))) * Q(0, -Fr(1, 2)) * Is[k]
                    tot[o][l] = tot[o].get(l, Q(0)) + v
        for o in range(O + 1):
            for l, v in tot[o].items():
                if l[j] == 0 and not v.iszero():
                    assert o == 0 and l == zero and v == Q(Is[j]), ("action", j, o, l, v)
        assert tot[0][zero] == Q(Is[j])
    print("   action integrals are exactly I_j to order", O)
    return first_bad


if __name__ == "__main__":
    t = time.time()
    for seed in map(int, sys.argv[1].split(",")):
        run(seed, O=int(sys.argv[2]), S0=int(sys.argv[3]), S1=int(sys.argv[4]), N=int(sys.argv[5]))
        print("   time", round(time.time() - t, 1), flush=True)
