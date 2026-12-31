"""Numerical test of (4.4)-(4.6), (4.9) and of the bounds of Proposition 2 for the Maryland operator (D=1, p=1, K=2).
A finite box is used; the eigenvector matrix is orthogonal, so all identities of Section 4 hold exactly in the box."""
import numpy as np, itertools, sys
from collections import defaultdict
rng = np.random.default_rng(1)
g, eps, om, th = 2.0, 0.25, (np.sqrt(5)-1)/2, 0.1234567
n = 45; xs = np.arange(-n, n+1); N = len(xs)
V = g*np.tan(np.pi*(th+xs*om))
H = np.diag(V)+eps*(np.eye(N, k=1)+np.eye(N, k=-1))
ev, U = np.linalg.eigh(H)
# label by y: E_y = h(theta+1/2+y omega), h(v) = -cot(pi v) sqrt(g^2+4 eps^2 sin^2(pi v))
vt = th+0.5+xs*om
hE = -np.cos(np.pi*vt)/np.sin(np.pi*vt)*np.sqrt(g*g+4*eps*eps*np.sin(np.pi*vt)**2)
order = np.argsort(hE)
lab = np.empty(N, int); lab[order] = np.arange(N)         # lab[i] = position in ev of the mode with index i
E = ev[lab]; phi = U[:, lab]                              # phi[x,y]
print("max |E_y-h| away from the boundary:", np.max(np.abs(E-hE)[5:-5]))
dist = np.abs(xs[:, None]-xs[None, :])
g1 = 0.8*np.arcsinh(g/(4*eps))/2                          # some rate; C1 measured
C1 = np.max(np.abs(phi)*np.exp(g1*dist)); print("g1 =", g1, " C1 =", C1)
z = np.arange(-400, 401)
C2 = C1*np.sum((1+abs(z))*np.exp(-g1*abs(z)/2)); eta = lambda r: C1*np.sum(((1+abs(z))*np.exp(-g1*abs(z)/2))[abs(z) >= r])
print("C2 =", C2)
p, K, r = 1, 2, 2
m, R = 2*p*K+2, (2*K+2)*r
# minimal divisor around b: sums of at most 3 terms, difference of two such sums
def mindiv(b):
    S = [i for i in range(N) if abs(xs[i]-b) <= R]
    el = [(E[i], i, 1) for i in S]+[(-E[i], i, -1) for i in S]
    sums = {(): 0.0}; vals = [0.0]; keys = [()]
    for q in (1, 2, 3):
        for c in itertools.combinations_with_replacement(range(len(el)), q):
            k = defaultdict(int)
            for e in c: k[el[e][1]] += el[e][2]
            key = tuple(sorted((a, v) for a, v in k.items() if v))
            if key not in sums:
                sums[key] = sum(E[a]*v for a, v in key); vals.append(sums[key]); keys.append(key)
    vals = np.array(vals); o = np.argsort(vals); sv = vals[o]
    return np.min(np.diff(sv))        # keys are different, so the difference vector is not zero
md = np.array([mindiv(b) if abs(b) <= n-R else np.nan for b in xs])
print("min over |k|_1<=6 of the divisors near b: min %.2e  median %.2e  max %.2e" % (np.nanmin(md), np.nanmedian(md), np.nanmax(md)))
kappa = np.nanquantile(md, 0.2)*1.0000001
good = np.where(np.isnan(md), False, md > kappa)
print("kappa = %.2e, bad points inside: %d of %d" % (kappa, np.sum(~good & ~np.isnan(md)), np.sum(~np.isnan(md))))
# distance from 0 and the weight of Section 6
d = np.zeros(N); i0 = n
for i in range(i0+1, N): d[i] = d[i-1]+good[i]
for i in range(i0-1, -1, -1): d[i] = d[i+1]+good[i]
lam = 1.0
near = dist < r
def P_of(u): return phi.T@(np.abs(u)**(2*p)*u)
def test(q, n0, scale, seed, shape):
    rng = np.random.default_rng(seed)
    dw = np.minimum(d, n0)
    W = (dw+q*R)**q; rho = q*(dw+q*R)**(q-1)
    # (W1)
    for i in range(N-1):
        if W[i] != W[i+1]: assert good[i] or good[i+1]
    if shape == 0: a = (rng.normal(size=N)+1j*rng.normal(size=N))
    elif shape == 1: a = np.exp(2j*np.pi*rng.random(N))
    else: a = np.exp(-np.abs(xs-rng.integers(-15, 15))/3)*np.exp(2j*np.pi*rng.random(N))
    a = a*scale/np.max(np.abs(a)); aa = np.max(np.abs(a))
    nu = np.sum(np.abs(a)**2); u = phi@a; Y = np.sum(rho*np.abs(a)**2)
    et = eta(r)
    G = (phi*(W[None, :]-W[:, None]))@np.conj(a); phn = phi*near
    Gb = (phn*(W[None, :]-W[:, None]))@np.conj(a); w = phn@a; zeta = np.abs(phi*(~near))@np.abs(a)
    P = P_of(u); Pb = phn.T@(np.abs(w)**(2*p)*w)
    rat = []
    rat.append(np.sqrt(np.sum(rho*zeta**2))/(et*np.sqrt(Y)))
    rat.append(np.sqrt(np.sum(rho*np.abs(u)**2))/(C2*np.sqrt(Y)))
    rat.append(np.sum(np.abs(u)*np.abs(G-Gb))/(C2*et*Y))
    rat.append(np.sum(np.abs(Gb)*zeta)/(C2*et*Y))
    dNW = 2*lam*np.sum(W*np.imag(np.conj(a)*P)); dNW2 = 2*lam*np.sum(np.abs(u)**(2*p)*np.imag(G*u))
    J1 = 2*lam*np.abs(w)**(2*p)*np.imag(Gb*w); J = J1.sum()
    rat.append(abs(dNW-J)/(4*(p+1)*C2*lam*nu**p*et*Y))
    rat.append(np.sqrt(np.sum(rho*np.abs(P-Pb)**2))/((2*p+2)*C2*nu**p*et*np.sqrt(Y)))
    assert abs(dNW-dNW2) <= 1e-11*max(1e-300, np.sum(np.abs(W)*np.abs(a)*np.abs(P)))
    # the scheme: polynomials as dictionaries {(alpha,beta): coefficient}, alpha,beta sorted tuples of mode numbers
    osc = np.array([max(W[max(0, i-r+1):i+r])-min(W[max(0, i-r+1):i+r]) for i in range(N)])
    Pbp = {}
    def wpoly(x): return {j: phi[x, j] for j in range(max(0, x-r+1), min(N, x+r))}
    def Pbpoly(y):
        if y in Pbp: return Pbp[y]
        D = defaultdict(float)
        for x in range(max(0, y-r+1), min(N, y+r)):
            wx = wpoly(x)
            for i, ci in wx.items():
                for j, cj in wx.items():
                    for k, ck in wx.items():
                        D[((i, j) if i <= j else (j, i), (k,))] += phi[x, y]*ci*cj*ck
        Pbp[y] = dict(D); return Pbp[y]
    ca = np.conj(a)
    def ev(F):
        s = 0
        for (al, be), c in F.items():
            t = c
            for i in al: t = t*a[i]
            for i in be: t = t*ca[i]
            s += t
        return s
    def diffs(F):
        A = defaultdict(lambda: defaultdict(complex)); B = defaultdict(lambda: defaultdict(complex))
        for (al, be), c in F.items():
            for i in set(al):
                l = list(al); l.remove(i); A[i][(tuple(l), be)] += c*al.count(i)
            for i in set(be):
                l = list(be); l.remove(i); B[i][(al, tuple(l))] += c*be.count(i)
        return A, B
    Utot = 0; JK = 0; Etot = 0; dU = 0
    for x in range(N):
        if osc[x] == 0: continue
        bs = [i for i in range(max(0, x-r+1), min(N, x+r)) if good[i]]
        assert bs, "no good point near x"
        wx = wpoly(x); D = defaultdict(complex)
        for i, ci in wx.items():
            for j, cj in wx.items():
                for k, ck in wx.items():
                    for l, cl in wx.items():      # |w|^2 (Gb w - conj)(-i lam): a_i abar_j * (W_k-W_x) abar_k a_l
                        c = -1j*lam*ci*cj*(W[k]-W[x])*ck*cl
                        D[(tuple(sorted((i, l))), tuple(sorted((j, k))))] += c
                        D[(tuple(sorted((i, k))), tuple(sorted((j, l))))] -= c
        Jp = {k: v for k, v in D.items() if v != 0}
        assert abs(ev(Jp)-J1[x]) <= 1e-10*(1e-300+sum(abs(v) for v in Jp.values())*aa**4)
        for j in range(1, K+1):
            Uj = {}
            for (al, be), c in Jp.items():
                k = defaultdict(int)
                for i in al: k[i] += 1
                for i in be: k[i] -= 1
                k = {i: v for i, v in k.items() if v}
                if not k:
                    assert abs(c) < 1e-12*max(abs(v) for v in Jp.values()); continue
                f = sum(E[i]*v for i, v in k.items())
                assert abs(f) > kappa, "small divisor not covered"
                Uj[(al, be)] = -1j*c/f
            A, B = diffs(Uj)
            Utot += ev(Uj)
            Ej = -1j*lam*(sum(ev(F)*(P[y]-Pb[y]) for y, F in A.items())-sum(ev(F)*np.conj(P[y]-Pb[y]) for y, F in B.items()))
            Etot += Ej
            if j < K:
                Dn = defaultdict(complex)
                for y, F in A.items():
                    for (al, be), c in F.items():
                        for (al2, be2), c2 in Pbpoly(y).items():
                            Dn[(tuple(sorted(al+al2)), tuple(sorted(be+be2)))] += -1j*lam*c*c2
                for y, F in B.items():
                    for (al, be), c in F.items():
                        for (al2, be2), c2 in Pbpoly(y).items():
                            Dn[(tuple(sorted(al+be2)), tuple(sorted(be+al2)))] -= -1j*lam*c*c2
                Jp = dict(Dn)
            else:
                JK += -1j*lam*(sum(ev(F)*Pb[y] for y, F in A.items())-sum(ev(F)*np.conj(Pb[y]) for y, F in B.items()))
            # derivative of U_j along the flow
            dU += sum(ev(F)*(-1j)*(E[y]*a[y]+lam*P[y]) for y, F in A.items())+sum(ev(F)*(1j)*(E[y]*ca[y]+lam*np.conj(P[y])) for y, F in B.items())
    lhs = dNW+dU; rhs = JK+(dNW-J)+Etot
    m_x = np.array([np.max(np.abs(a)[max(0, i-(2*K+1)*r+1):i+(2*K+1)*r]) for i in range(N)])
    S = np.sum(osc*m_x**2); vp = 2*(p*K+1)*lam*C2**(2*p+2)*aa**(2*p)/kappa
    C4 = 4*(p+1)*C2+2*p*18*3*(2*p+2)*C2
    rat2 = [abs(Utot)/(2*vp*S), abs(JK)/(kappa*vp**(K+1)*S), abs(dNW-J+Etot)/(C4*lam*nu**p*R**2*et*Y), S/(18*r*(2*R+1)*Y)]
    return vp, abs(lhs-rhs)/max(abs(dNW), abs(JK)), rat, rat2
mx = np.zeros(6); mx2 = np.zeros(4)
for (q, n0) in ((1.0, 5), (1.0, 100), (2.0, 12), (3.7, 100), (12.0, 100)):
    for shape in (0, 1, 2):
        sc = np.sqrt(0.45*kappa/(6*lam*C2**4))
        vp, err, rat, rat2 = test(q, n0, sc, int(rng.integers(1 << 30)), shape)
        mx = np.maximum(mx, rat); mx2 = np.maximum(mx2, rat2)
        print("q=%4.1f n0=%3d shape=%d varpi=%.3f  rel.err(4.9)=%.1e  max ratio (4.4)-(4.6)=%.2e  ratios Prop.2=%s" % (q, n0, shape, vp, err, max(rat), " ".join("%.1e" % v for v in rat2)), flush=True)
print("all ratios (left side/bound) must be <= 1; maxima:", mx, mx2)
