"""High precision test of Lemma 17.3 (evidence only).

R(t,z) = z^{-d} prod_{i,j}( e_i(x(t)) - e_j(x(t)+z dhat(t)) - z Ehat ),  eigenvalues of h_Lambda in a disc D(e0,r1).
Tests
 1. power series of Q(t,.) at z = 0: coefficients of z^l, l<d, vanish -- at real t, at complex t, and at a complex branch point t_b
    where two eigenvalues coincide (no 'good point' is used there);
 2. R(t,0) against (17.2) at real t;
 3. R(t,0) against the resultant form Res_e(P(x(t),.),P1(t,0,.)), P1 = dhat d_xP - Ehat d_eP;
 4. d=1,2,3 clusters.
"""
import mpmath as mp

mp.mp.dps = 60
lam = mp.mpf(20)
om = (mp.sqrt(5)-1)/2
tp = 2*mp.pi


def vraw(kind, x):
    return mp.sin(tp*x)+mp.sin((3 if kind == 1 else 2)*tp*x)/2


def dvraw(kind, x):
    k = 3 if kind == 1 else 2
    return tp*mp.cos(tp*x)+k*tp*mp.cos(k*tp*x)/2


s_ = mp.sqrt(mp.mpf(5)/12)
A = {1: mp.mpf(5)/2*s_-2*s_**3, 2: 3*mp.sqrt(3)/4}


def H(kind, x, lo, hi):
    n = hi-lo+1
    m = mp.matrix(n, n)
    for a in range(n):
        m[a, a] = vraw(kind, x+(lo+a)*om)/A[kind]
        if a+1 < n:
            m[a, a+1] = m[a+1, a] = 1/lam
    return m


def eigs(kind, x, lo, hi, e0, r1, vec=False):
    m = H(kind, x, lo, hi)
    if vec:
        E, V = mp.eigsy(m.apply(mp.re))
        idx = [i for i in range(len(E)) if abs(E[i]-e0) < r1]
        return [E[i] for i in idx], [V[:, i] for i in idx]
    if mp.im(x) == 0:
        E = mp.eigsy(m.apply(mp.re), eigvals_only=True)
    else:
        E = mp.eig(m, left=False, right=False)
    return [e for e in E if abs(e-e0) < r1]


def Q(kind, xt, dh, Eh, z, lo, hi, e0, r1):
    a = eigs(kind, xt, lo, hi, e0, r1)
    b = eigs(kind, xt+z*dh, lo, hi, e0, r1)
    p = mp.mpf(1)
    for ei in a:
        for ej in b:
            p *= ei-ej-z*Eh
    return p, len(a), len(b)


def taylor(kind, xt, dh, Eh, rho, nmax, *args):
    K = 16
    vals = []
    ds = set()
    for k in range(K):
        z = rho*mp.expjpi(mp.mpf(2*k)/K)
        q, d1, d2 = Q(kind, xt, dh, Eh, z, *args)
        ds |= {d1, d2}
        vals.append(q)
    co = [sum(vals[k]*mp.expjpi(-mp.mpf(2*k*l)/K) for k in range(K))/K/rho**l for l in range(nmax+1)]
    return co, ds


def report(kind, x0, mu, dh0, nu, Eh, lo, hi, e0, r1, tlist, rho):
    for t in tlist:
        xt = x0+mu*t
        dh = dh0+nu*t
        co, ds = taylor(kind, xt, dh, Eh, rho, 4, lo, hi, e0, r1)
        d = max(ds)
        assert ds == {d}, ds
        # normalized: |c_l| rho^l / |c_d| rho^d
        rel = [mp.nstr(abs(co[l])*rho**l/(abs(co[d])*rho**d), 3) for l in range(d)]
        line = f"   t={mp.nstr(t, 6):>28s} d={d}  relative size of coefficients below z^d: {rel}  R(t,0)={mp.nstr(co[d], 12)}"
        if mp.im(t) == 0:
            E, V = eigs(kind, xt, lo, hi, e0, r1, vec=True)
            pr = mp.mpf(1)
            for i in range(d):
                for j in range(d):
                    if i != j:
                        pr *= E[i]-E[j]
            for i in range(d):
                g = sum(V[i][a]**2*dvraw(kind, xt+(lo+a)*om)/A[kind] for a in range(hi-lo+1))
                pr *= -dh*g-Eh
            line += f"  (17.2)={mp.nstr(pr, 12)}"
        # resultant form at z=0: P1(e)=dh*dP/dx - Eh*dP/de
        E = eigs(kind, xt, lo, hi, e0, r1)
        h = mp.mpf(10)**(-22)

        def P(xx, e):
            p = mp.mpf(1)
            for ej in eigs(kind, xx, lo, hi, e0, r1):
                p *= e-ej
            return p
        res = mp.mpf(1)
        for e in E:
            dPx = (P(xt+h, e)-P(xt-h, e))/(2*h)
            dPe = (P(xt, e+h)-P(xt, e-h))/(2*h)
            res *= dh*dPx-Eh*dPe
        line += f"  Res={mp.nstr(res, 12)}"
        print(line)


def branch(kind, x0, mu, lo, hi, e0, r1, guess):
    def disc(t):
        E = eigs(kind, x0+mu*t, lo, hi, e0, r1)
        assert len(E) == 2, len(E)
        return (E[0]-E[1])**2
    # secant method in the complex plane
    a, b = guess, guess*mp.mpf('1.01')+mp.mpf(10)**(-9)
    fa, fb = disc(a), disc(b)
    for _ in range(60):
        c = b-fb*(b-a)/(fb-fa)
        a, fa = b, fb
        b, fb = c, disc(c)
        if abs(b-a) < mp.mpf(10)**(-45):
            break
    return b


for kind in (1, 2):
    print(f"=== v{kind}, lambda = 20, Lambda = [-9,9] ===")
    lo, hi = -9, 9
    # position of a near crossing of the sites n=-1 and n=1 (gap ~ lambda^-2): v(x-om)=v(x+om)
    if kind == 1:
        xc = mp.mpf(1)/4
    else:
        xc = mp.findroot(lambda x: vraw(2, x-om)-vraw(2, x+om), mp.mpf('0.17'))
    ec = vraw(kind, xc+om)/A[kind]
    E = mp.eigsy(H(kind, xc, lo, hi), eigvals_only=True)
    near = sorted(E, key=lambda e: abs(e-ec))[:4]
    print("  crossing phase", mp.nstr(xc, 12), " site value", mp.nstr(ec, 8), " nearest eigenvalues", [mp.nstr(e, 10) for e in near])
    e0 = (near[0]+near[1])/2
    r1 = (abs(near[2]-e0)+abs(near[1]-e0))/2
    r1 = min(r1, mp.mpf('0.03'))
    print("  disc: center", mp.nstr(e0, 10), " radius", mp.nstr(r1, 5))
    rho = mp.mpf(10)**(-5)
    print("  d=2 cluster, dhat = 0.7-0.3t, Ehat = 1 and Ehat = 0.2")
    for Eh in (mp.mpf(1), mp.mpf('0.2')):
        report(kind, xc, mp.mpf(1), mp.mpf('0.7'), mp.mpf('-0.3'), Eh, lo, hi, e0, r1,
               [mp.mpf('0.00013'), mp.mpf('-0.0004'), mp.mpc('0.0002', '0.0003')], rho)
    tb = branch(kind, xc, mp.mpf(1), lo, hi, e0, r1, mp.mpc(0, abs(near[0]-near[1])/10))
    Eb = eigs(kind, xc+tb, lo, hi, e0, r1)
    print("  complex branch point t_b =", mp.nstr(tb, 15), "  |e1-e2| there:", mp.nstr(abs(Eb[0]-Eb[1]), 3))
    report(kind, xc, mp.mpf(1), mp.mpf('0.7'), mp.mpf('-0.3'), mp.mpf('0.2'), lo, hi, e0, r1, [tb], rho)
    # d = 1
    far = [e for e in E if min(abs(e-f) for f in E if f != e) > mp.mpf('0.02')]
    e1 = far[len(far)//2]
    r = min(abs(e1-f) for f in E if f != e1)/2
    print("  d=1 cluster at", mp.nstr(e1, 8))
    report(kind, xc, mp.mpf(1), mp.mpf('0.7'), mp.mpf('-0.3'), mp.mpf('0.2'), lo, hi, e1, r, [mp.mpf('0.00013'), mp.mpc('0.0002', '0.0003')], rho)
    # d = 3: a larger disc
    ee = sorted(E, key=lambda e: abs(e-e0))
    if abs(ee[3]-e0)-abs(ee[2]-e0) > mp.mpf('0.004'):
        r3 = (abs(ee[2]-e0)+abs(ee[3]-e0))/2
        print("  d=3 cluster, radius", mp.nstr(r3, 5))
        report(kind, xc, mp.mpf(1), mp.mpf('0.7'), mp.mpf('-0.3'), mp.mpf('0.2'), lo, hi, e0, r3, [mp.mpf('0.00013'), mp.mpc('0.0002', '0.0003')], rho)
