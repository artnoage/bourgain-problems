"""Local data of the fold coin at high precision: E, u as power series, coordinates (x,y) of Lemma 5.1 / Morse lemma,
hat-u(x,y) = u0 + x u1 + x^2 u2 + y w1 + ...   Independent implementation (order by order perturbation theory for the eigenvector)."""
import mpmath as mp
import sys; sys.path.append('..')
import my82_exact as X82
mp.mp.dps = 160
I = mp.mpc(0, 1)
NN = 6   # total order

def fr(q): return mp.mpf(q.numerator)/q.denominator
C0=mp.matrix(4,4)
for _r in range(4):
    for _c in range(4): C0[_r,_c]=mp.mpc(fr(X82.C[_r][_c].r),fr(X82.C[_r][_c].i))
uvec=mp.matrix([1,1,1,1])/2

# ---- truncated bivariate series: dict (i,j)->coeff, i+j<=NN
def tmul(f, g, N=NN):
    r = {}
    for (i, j), c in f.items():
        for (k, l), d in g.items():
            if i+j+k+l <= N: r[(i+k, j+l)] = r.get((i+k, j+l), 0)+c*d
    return r
def tadd(f, g, s=1):
    r = dict(f)
    for k, d in g.items(): r[k] = r.get(k, 0)+s*d
    return r
def tscal(f, s): return {k: s*c for k, c in f.items()}
def tpow(f, al, N=NN):
    """f^al, f(0)>0"""
    f0 = f[(0, 0)]; g = {k: c/f0 for k, c in f.items() if k != (0, 0)}
    r = {(0, 0): mp.mpf(1)}; term = {(0, 0): mp.mpf(1)}
    for n in range(1, N+1):
        term = tscal(tmul(term, g, N), (al-n+1)/mp.mpf(n)); r = tadd(r, term)
    return tscal(r, mp.power(f0, al))
def tcomp(f, X, Y, N=NN):
    """f(X(.,.),Y(.,.)), X,Y without constant term"""
    px = [{(0, 0): mp.mpf(1)}]; py = [{(0, 0): mp.mpf(1)}]
    for n in range(N): px.append(tmul(px[-1], X, N)); py.append(tmul(py[-1], Y, N))
    r = {}
    for (i, j), c in f.items():
        if i+j <= N: r = tadd(r, tscal(tmul(px[i], py[j], N), c))
    return r
def dx(f): return {(i-1, j): i*c for (i, j), c in f.items() if i > 0}
def dy(f): return {(i, j-1): j*c for (i, j), c in f.items() if j > 0}

_h=1/mp.sqrt(2)
e = (_h,_h); n = (_h,-_h)
Z1 = [1, -1, 0, 0]; Z2 = [0, 0, 1, -1]
Be = [e[0]*Z1[m]+e[1]*Z2[m] for m in range(4)]; Bn = [n[0]*Z1[m]+n[1]*Z2[m] for m in range(4)]

def eig_series(C, u0, N=NN):
    """D(xi e+eta n) C u = e^{-iE} u, u-u0 orth. to u0"""
    n2 = sum(abs(u0[m])**2 for m in range(4))
    Dser = {}
    for i in range(N+1):
        for j in range(N+1-i):
            Dser[(i, j)] = [ (I*Be[m])**i*(I*Bn[m])**j/(mp.factorial(i)*mp.factorial(j)) for m in range(4)]
    P0 = u0*u0.H/n2
    M = C-mp.eye(4)+P0          # invertible; on u0-perp equals C-1
    Minv = mp.inverse(M)
    u = {(0, 0): u0}; E = {}
    ex = {(0, 0): mp.mpc(1)}    # series of e^{-iE}
    for tot in range(1, N+1):
        # e^{-iE} up to order tot with known lower terms
        # exp via series of known E (orders < tot)
        S = {(0, 0): mp.mpc(1)}; term = {(0, 0): mp.mpc(1)}
        mE = {k: -I*c for k, c in E.items()}
        for r in range(1, tot+1):
            term = tscal(tmul(term, mE, tot), mp.mpf(1)/r); S = tadd(S, term)
        for i in range(tot+1):
            j = tot-i
            R = mp.matrix(4, 1)
            for (p, q), d in Dser.items():
                if (p, q) != (0, 0) and p <= i and q <= j and (i-p, j-q) in u:
                    w = C*u[(i-p, j-q)]
                    for m in range(4): R[m] += d[m]*w[m]
            for (p, q), c in S.items():
                if (p, q) != (0, 0) and p <= i and q <= j and (i-p, j-q) in u:
                    R -= c*u[(i-p, j-q)]
            Eij = I*(u0.H*R)[0]/n2
            E[(i, j)] = mp.re(Eij); assert abs(mp.im(Eij)) < mp.mpf(10)**-60
            u[(i, j)] = -Minv*(I*Eij*u0+R)
    return E, u
E, U = eig_series(C0, uvec)
q3 = E[(3, 0)]

def local():
    # phi(xi): dE/deta(xi,phi)=0
    phi = {}
    Eeta = dy(E)
    for it in range(NN):
        val = tcomp(Eeta, {(1, 0): mp.mpf(1)}, phi if phi else {(1, 0): mp.mpf(0)}, NN-1)
        phi = tadd(phi, tscal(val, -1/(2*E[(0, 2)])))
        phi = {k: c for k, c in phi.items() if k[1] == 0 and k[0] <= NN-1}
    # E(xi,phi+zeta)= h(xi)+zeta^2 W
    Es = tcomp(E, {(1, 0): mp.mpf(1)}, tadd({(0, 1): mp.mpf(1)}, phi))
    h = {k: c for k, c in Es.items() if k[1] == 0}
    lin = max([abs(c) for k, c in Es.items() if k[1] == 1]+[mp.mpf(0)])
    W = {(i, j-2): c for (i, j), c in Es.items() if j >= 2}
    # x = h^{1/3} = xi * (h/xi^3)^{1/3}
    hh = {(i-3, 0): c for (i, j), c in h.items() if i >= 3}
    low = max(abs(h.get((i, 0), 0)) for i in range(3))
    N1 = NN-3
    xs = tmul({(1, 0): mp.mpf(1)}, tpow(hh, mp.mpf(1)/3, N1), N1+1)
    # inverse xi(x)
    xi = {(1, 0): 1/xs[(1, 0)]}
    for it in range(NN):
        val = tcomp(xs, xi, {(0, 1): mp.mpf(1)}, N1+1)
        val = tadd(val, {(1, 0): mp.mpf(1)}, -1)
        xi = tadd(xi, tscal(val, -1/xs[(1, 0)])); xi = {k: c for k, c in xi.items() if k[0]+k[1] <= N1+1 and k[1] == 0}
    # y = zeta sqrt(W(xi,zeta)); invert: zeta(xi,y)
    N2 = NN-2
    ys = tmul({(0, 1): mp.mpf(1)}, tpow(W, mp.mpf(1)/2, N2), N2+1)
    ze = {(0, 1): 1/ys[(0, 1)]}
    for it in range(NN+1):
        val = tcomp(ys, {(1, 0): mp.mpf(1)}, ze, N2+1)
        val = tadd(val, {(0, 1): mp.mpf(1)}, -1)
        ze = tadd(ze, tscal(val, -1/ys[(0, 1)])); ze = {k: c for k, c in ze.items() if k[0]+k[1] <= N2+1}
    # in variables (x,y), total order up to 3 suffices
    N3 = 3
    X = {k: c for k, c in xi.items()}
    ZE = tcomp(ze, X, {(0, 1): mp.mpf(1)}, N3)          # zeta(x,y)
    PH = tcomp(phi, X, {(0, 1): mp.mpf(1)}, N3)
    ETA = tadd(PH, ZE)
    jac = tmul(dx(X), dy(tcomp(ze, X, {(0, 1): mp.mpf(1)}, N3+1)), N3)
    # u^# u
    comps = [{k: v[m] for k, v in U.items()} for m in range(4)]
    norm = {}
    for m in range(4):
        cj = {k: mp.conj(c) for k, c in comps[m].items()}
        norm = tadd(norm, tmul(cj, comps[m]))
    norm = {k: mp.re(c) for k, c in norm.items()}
    normxy = tcomp(norm, X, ETA, N3)
    pref = tmul(tpow(jac, mp.mpf(1)/2, N3), tpow(normxy, -mp.mpf(1)/2, N3), N3)
    pref = tscal(pref, 1/(2*mp.pi))
    hat = [tmul(pref, tcomp(comps[m], X, ETA, N3), N3) for m in range(4)]
    get = lambda i, j: mp.matrix([hat[m].get((i, j), mp.mpf(0)) for m in range(4)])
    return dict(phi=phi, h=h, low=low, lin=lin, x=xs, xi=xi, u0=get(0, 0), u1=get(1, 0), u2=get(2, 0), u3=get(3, 0), w1=get(0, 1), w2=get(0, 2), hat=get)
L = local()
if __name__ == "__main__":
    print("q3 =", mp.nstr(q3, 25))
    print("E_xixi, E_xieta, E_etaeta/2:", [mp.nstr(E[k], 20) for k in [(2, 0), (1, 1), (0, 2)]])
    print("h low order:", mp.nstr(L['low'], 5), " linear in zeta:", mp.nstr(L['lin'], 5))
    for nme in ("u0", "u1", "u2", "w1"): print(nme, [mp.nstr(z, 12) for z in L[nme]])
