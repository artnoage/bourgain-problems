#!/usr/bin/env python3
"""Numerical check (evidence only) of the exact identities used in RESULT.md.

A  Lemma 1.1: Q_{S(t)}-Q_S = -(M_a-V_a)-2Re(wR), and the integrated inequality
B  (6.1): |h| < pi, h = h_Phi, Phi = 1/cosh(Re G_1); (1.8): formula and bound for mu
C  Section 2: (2.1)-(2.4), Lemma 2.1, Lemma 2.3
D  Section 4: (4.4)-(4.8); Section 5: (5.1); Section 6.6(b): the formula for u on the interior
E  Section 7: (P1), (7.1), (7.2), (7.4)
F  Section 6: d xi_s/ds against c0-E, for a design from the profile
G  Section 9: (9.2), (9.4), a^{-1} = -G(1,n)
"""
import numpy as np
from numpy.linalg import inv, norm, svd, eigh
rng = np.random.default_rng(3082)
out = []
def rep(name, val, tol=None):
    s = f"{name:72s} {val:.3e}"
    if tol is not None:
        s += "   ok" if val <= tol else "   FAILED"
    print(s); out.append(s)

def adj(sites):
    idx = {s: i for i, s in enumerate(sites)}
    n = len(sites); A = np.zeros((n, n))
    for s, i in idx.items():
        for d in ((1, 0), (0, 1)):
            t = (s[0]+d[0], s[1]+d[1])
            if t in idx:
                A[i, idx[t]] = A[idx[t], i] = 1
    return A, idx

# ---------------------------------------------------------------- A
err1 = err2 = 0; worst = -np.inf
for trial in range(200):
    sites = [(i, j) for i in range(4) for j in range(4)]
    A, idx = adj(sites); n = len(sites)
    v = rng.uniform(-3, 3, n); E = rng.uniform(-3, 3)
    P = list(rng.choice(n, 6, replace=False)); sig = 10**rng.uniform(-3, 0.5, 6)
    f = rng.uniform(0, 1, 6)
    Y = np.zeros((n, 6)); Y[P, range(6)] = np.sqrt(sig)
    D = A+np.diag(v-E)-1j*Y@Y.T; G = inv(D); S = np.eye(6)+2j*Y.T@G@Y
    err1 = max(err1, norm(S.conj().T@S-np.eye(6)))
    Q = lambda S, f: 0.5*np.sum(abs(S)**2*(f[:, None]-f[None, :])**2)
    a = 0; x = P[0]; sg = sig[0]
    X = -1/(sg*G[x, x])-1j
    M = sum(abs(S[j, a])**2*(f[j]-f[a])**2 for j in range(1, 6))
    p = abs(S[1:, a])**2; m = p.sum(); fm = (p@f[1:])/m; h = f[1:]-fm; Va = p@h**2
    SP = S[1:, 1:]
    R = np.sum(h[:, None]*S[1:, a][:, None]*SP.conj()*h[None, :]*S[a, 1:][None, :])
    for t in rng.standard_cauchy(5):
        w = (X+1j)*(t+1j)/(2j*(t-X))
        v2 = v.copy(); v2[x] = v[x]+sg*t
        Y2 = Y[:, 1:]; St = np.eye(5)+2j*Y2.T@inv(A+np.diag(v2-E)-1j*Y2@Y2.T)@Y2
        lhs = Q(St, f[1:])-Q(S, f); rhs = -(M-Va)-2*(w*R).real
        err2 = max(err2, abs(lhs-rhs)/(1+abs(rhs)))
    worst = max(worst, abs(R)-Va)
rep("A  unitarity of S", err1, 1e-8)
rep("A  Q_{S(t)}-Q_S = -(M-V)-2Re(wR)", err2, 1e-6)
rep("A  |R|-V_a (must be <= 0)", worst, 1e-12)

# ---------------------------------------------------------------- B
F = [(-1.0, -0.7), (-0.5, -0.45), (-0.1, 0.3), (0.9, 1.4)]
def G1(z):
    return 0.5*sum(np.log((b-z)/(a-z)) for a, b in F)
def hh(z):
    w = np.exp(G1(z)); return np.pi*(w-1)/(w+1)
z = rng.uniform(-3, 3, 200000)+1j*10**rng.uniform(-8, 1, 200000)
rep("B  sup|h|/pi (must be < 1)", np.max(abs(hh(z)))/np.pi, 1)
def Phi(y):
    R = 0.5*sum(np.log(abs((b-y)/(a-y))) for a, b in F); return 1/np.cosh(R)
def quad_F(fun, m=20000):
    tot = 0
    for a, b in F:   # substitution removes the square-root behaviour at the end points
        th = (np.arange(m)+0.5)*np.pi/m; y = (a+b)/2-(b-a)/2*np.cos(th)
        tot = tot+np.sum(fun(y)*(b-a)/2*np.sin(th))*np.pi/m
    return tot
e = 0
for zz in (0.1+0.05j, -0.6+0.02j, 1.0+0.3j, 0.5+0.01j):
    e = max(e, abs(quad_F(lambda y: Phi(y)/(y-zz))-hh(zz)))
rep("B  h_Phi = h", e, 1e-6)
e = 0; mx = 0
c, sg = 0.1, 0.02
N = quad_F(lambda y: Phi(y)*sg/np.pi/((y-c)**2+sg**2))
for X in (0.3+0.2j, -2+0.7j, 0.1+1.1j, 5+3j):
    mu = quad_F(lambda y: (X+1j)*((y-c)/sg+1j)/(2j*((y-c)/sg-X))*Phi(y)*sg/(np.pi*N*((y-c)**2+sg**2)))
    fo = (X+1j)/(X-1j)*(hh(c+sg*X)-hh(c+1j*sg))/(2j*np.pi*N)
    e = max(e, abs(mu-fo)); mx = max(mx, abs(mu)*N/np.pi)
rep("B  formula (1.8) for mu", e, 1e-6)
Xs = rng.uniform(-30, 30, 100000)+1j*10**rng.uniform(-6, 1.5, 100000)
mus = (Xs+1j)/(Xs-1j)*(hh(c+sg*Xs)-hh(c+1j*sg))/(2j*np.pi*N)
rep("B  sup|mu| N/(2 H_0) (must be <= 1)", np.max(abs(mus))*N/(2*np.pi), 1)

# ---------------------------------------------------------------- C, D
L, K = 7, 3
def shape(L, ks):
    cs = [(1, 1), (1, -1), (-1, 1), (-1, -1)]
    return [(x, y) for x in range(-L, L+1) for y in range(-L, L+1)
            if all(c[0]*x+c[1]*y <= 2*L-k for c, k in zip(cs, ks))]
nb = lambda s: [(s[0]+1, s[1]), (s[0]-1, s[1]), (s[0], s[1]+1), (s[0], s[1]-1)]
Q = shape(L, (K,)*4); V = shape(L, (K+1, K, K, K+1))
e = dict.fromkeys(["2.3a", "2.3b", "2.4a", "2.4b", "t", "4.4", "4.6a", "4.6b", "4.6c", "4.7g", "4.7X", "4.7t",
                   "z", "pz", "1.4 for N_v", "2.3", "5.1w", "5.1"], 0.0)
bad = {"L2.1a": -np.inf, "L2.1b": -np.inf, "2.5": -np.inf, "K1": -np.inf}
for trial in range(12):
    R0 = L+2
    Lam = [(x, y) for x in range(-R0, R0+1) for y in range(-R0, R0+1)]
    A, idx = adj(Lam); n = len(Lam); E = rng.uniform(-1, 1)
    v = E+rng.uniform(-4, 4, n); sig = 0.01
    i0 = idx[(0, 0)]; Vs = set(V); Qs = set(Q)
    ext = [s for s in Lam if s not in Qs]
    ports = [ext[i] for i in rng.choice(len(ext), 9, replace=False)]
    st = 10**rng.uniform(-4, 0.5, 9)
    D = (A+np.diag(v-E)).astype(complex); D[i0, i0] -= 1j*sig
    for q, s_ in zip(ports, st): D[idx[q], idx[q]] -= 1j*s_
    G = inv(D)
    iV = [idx[s] for s in V]; iO = [idx[s] for s in Lam if s not in Vs]
    Z = [s for s in V if any(t not in Vs for t in nb(s))]; Zs = set(Z); iZ = [idx[s] for s in Z]
    T = D[np.ix_(iO, iO)]; M = A[np.ix_(iZ, iO)]
    T1 = T-1j*M.T@M; Th = M@inv(T)@M.T; K1 = M@inv(T1)@M.T
    j = ports[0]; hj = np.zeros(len(iO)); hj[iO.index(idx[j])] = np.sqrt(st[0])
    r = M@inv(T1)@hj
    I = np.eye(len(Z))
    e["2.3a"] = max(e["2.3a"], norm((I-1j*Th)@K1-Th)/(1+norm(Th)))
    e["2.3b"] = max(e["2.3b"], norm(M@inv(T)@hj-(I-1j*Th)@r)/(1+norm(r)))
    bad["K1"] = max(bad["K1"], norm(K1, 2)-1)
    y = np.sqrt(st[0])*G[:, idx[j]]; u = np.sqrt(sig)*G[:, i0]
    DV = D[np.ix_(iV, iV)].copy(); pos = {s: k for k, s in enumerate(V)}; zz = [pos[s] for s in Z]
    DT = DV.copy(); DT[np.ix_(zz, zz)] -= Th
    rhs = np.zeros(len(V), complex); rhs[zz] = -(I-1j*Th)@r
    e["2.4a"] = max(e["2.4a"], norm(DT@y[iV]-rhs)/(1+norm(rhs)))
    rh2 = np.zeros(len(V), complex); rh2[pos[(0, 0)]] = np.sqrt(sig)
    e["2.4b"] = max(e["2.4b"], norm(DT@u[iV]-rh2))
    t = np.sqrt(sig)*y[i0]; g = np.sqrt(sig)*u[i0]
    e["t"] = max(e["t"], abs(t-np.sqrt(st[0])*u[idx[j]])/abs(t))
    Zp = [s for s in V if s in Zs or any(q in Zs for q in nb(s))]
    bad["L2.1a"] = max(bad["L2.1a"], abs(t)/(9*norm(r)*norm([u[idx[s]] for s in Zp])))
    # section 4 with V* = V minus root
    Vst = [s for s in V if s != (0, 0)]; ps = {s: k for k, s in enumerate(Vst)}
    keep = [pos[s] for s in Vst]; Nv = DT[np.ix_(keep, keep)]; Gv = inv(Nv)
    p = np.array([1.0 if s in nb((0, 0)) else 0.0 for s in Vst]); eps = np.sqrt(sig); f = p/eps
    oi = [ps[s] for s in Vst if s not in Zs]; zi = [ps[s] for s in Z]
    Ao = Nv[np.ix_(oi, oi)].real; B = Nv[np.ix_(zi, oi)].real; Aoi = inv(Ao); GZ = Gv[np.ix_(zi, zi)]
    e["4.4"] = max(e["4.4"], norm(Gv[np.ix_(oi, zi)]+Aoi@B.T@GZ)/norm(Gv),
                   norm(Gv[np.ix_(oi, oi)]-Aoi-Aoi@B.T@GZ@B@Aoi)/norm(Gv))
    ph = -Aoi@p[oi]; b = B@ph
    e["4.6a"] = max(e["4.6a"], norm(-(Gv@p)[oi]-ph-Aoi@B.T@GZ@b)/norm(ph))
    e["4.6b"] = max(e["4.6b"], norm(-(Gv@p)[zi]+GZ@b))
    e["4.6c"] = max(e["4.6c"], abs(p@Gv@p-p[oi]@Aoi@p[oi]-b@GZ@b))
    c0 = v[i0]; rr = np.zeros(len(Vst), complex); rr[zi] = (I-1j*Th)@r; zv = -Gv@rr
    X = (E+p@Gv@p-c0)/sig
    e["4.7g"] = max(e["4.7g"], abs(g-sig/(c0-E-1j*sig-p@Gv@p))/abs(g))
    e["4.7X"] = max(e["4.7X"], abs(g+1/(X+1j))/abs(g))
    e["4.7t"] = max(e["4.7t"], abs(t+g*(f@zv))/abs(t))
    r1 = np.zeros(len(Vst), complex); r1[zi] = r
    AvE = Nv.copy(); AvE[np.ix_(zi, zi)] += Th
    e["z"] = max(e["z"], norm(zv+1j*r1+Gv@(r1-1j*AvE@r1))/norm(zv))
    e["pz"] = max(e["pz"], abs(p@zv-b@zv[zi])/(abs(p@zv)+1e-9))
    bad["L2.1b"] = max(bad["L2.1b"], norm(r)/(9*norm([zv[ps[s]] for s in Zp])))
    uo = np.array([u[idx[s]] for s in Vst if s not in Zs]); uz = np.array([u[idx[s]] for s in Z])
    e["6.6b: u=u0*phi-Ao^-1 B^T u_Z"] = max(e.get("6.6b: u=u0*phi-Ao^-1 B^T u_Z", 0), norm(uo-(u[i0]*ph-Aoi@B.T@uz))/norm(uo))
    e["6.6b: |u0|=|g|/eps"] = max(e.get("6.6b: |u0|=|g|/eps", 0), abs(abs(u[i0])-abs(g)/eps)/abs(u[i0]))
    # section 5: one deleted site x in Z
    x = Z[rng.integers(len(Z))]; kx = ps[x]; oth = [k for k in range(len(Vst)) if k != kx]
    Gx = inv(Nv[np.ix_(oth, oth)]); wh = np.zeros(len(Vst), complex); wh[kx] = 1; wh[oth] = -Gx@Nv[oth, kx]
    d = (Nv@wh)[kx]; F1 = np.zeros_like(Gv); F1[np.ix_(oth, oth)] = Gx; F1 = F1+np.outer(wh, wh)/d
    e["1.4 for N_v"] = max(e["1.4 for N_v"], norm(F1-Gv)/norm(Gv))
    kk = pos[x]; ot = [k for k in range(len(V)) if k != kk]
    w = np.zeros(len(V), complex); w[kk] = 1; w[ot] = -inv(DT[np.ix_(ot, ot)])@DT[ot, kk]; dd = (DT@w)[kk]
    zeta = v[idx[x]]-dd; w0 = w[pos[(0, 0)]]
    e["2.3"] = max(e["2.3"], abs(u[idx[x]]-np.sqrt(sig)*w0/dd)/abs(u[idx[x]]))
    bad["2.5"] = max(bad["2.5"], sig*abs(w0)**2/zeta.imag, abs(u[idx[x]])**2*abs(dd)**2/zeta.imag)
    br = c0-E-1j*sig-p[oth]@Gx@p[oth]
    e["5.1w"] = max(e["5.1w"], abs(br*w0+p@wh)/abs(p@wh))
    e["5.1"] = max(e["5.1"], abs(sig*abs(w0)**2-abs(f@wh)**2*sig**2/abs(br)**2)/(sig*abs(w0)**2))
for k_, val in e.items(): rep(f"C/D identity ({k_})", val, 1e-5)
for k_, val in bad.items(): rep(f"C/D inequality {k_}: ratio (<=1) or excess (<=0)", val, 1.0 if k_ != "K1" else 1e-9)

# ---------------------------------------------------------------- E, F
E = 0.3; a = 1.1; q = 7; th = np.arccos((E-a)/4)
C = np.cos(th*(np.arange(q)-q/2))
b_ = E-2*(np.roll(C, -1)+np.roll(C, 1))/C
Gq = a-4*np.sin(th)*np.tan(q*th/2)
rep("E  (7.4): b_j = a (j != 0), b_0 = G_q(a)", max(abs(b_[1:]-a).max(), abs(b_[0]-Gq)), 1e-9)
s_ = np.sign(C*np.roll(C, -1)); fj = 0.5*sum((-1)**i*np.roll(s_, -i) for i in range(q))
rep("E  (P1): f_j+f_{j+1} = s_j", abs(fj+np.roll(fj, -1)-s_).max(), 1e-12)
def prof(nu, u, x):
    j = (x[0]+x[1]+1) % q; return np.exp(-nu*max(abs(x[0]), abs(x[1])))*C[j]*np.exp(u*fj[j])
L, K = 14, 3
V = shape(L, (K, K+1, K, K)); Vs = set(V); Z = [s for s in V if any(t not in Vs for t in nb(s))]
Vo = [s for s in V if s not in set(Z) and s != (0, 0)]
def A0(nu, u):
    AA, ii = adj(Vo)
    return AA-np.diag([sum(prof(nu, u, y) for y in nb(s))/prof(nu, u, s) for s in Vo])
def form(nu, u, h):
    ps = {s: prof(nu, u, s) for s in V}; g = {s: 0.0 for s in V}
    for s, x in zip(Vo, h): g[s] = x/ps[s]
    f1 = f2 = 0; seen = set()
    for s in Vo:
        for t in nb(s):
            key = tuple(sorted((s, t)))
            if key in seen: continue
            seen.add(key); d = (g[s]-g[t])**2; f1 -= ps[s]*ps[t]*d; f2 += abs(ps[s]*ps[t])*d
    return f1, f2
nu, u = 0.13, 0.21
h = rng.normal(size=len(Vo)); f1, f2 = form(nu, u, h)
rep("E  (7.1) Dirichlet form", abs(h@A0(nu, u)@h-f1)/abs(f1), 1e-9)
lam, U = eigh(A0(nu, u)); du = 1e-5; lp = eigh(A0(nu, u+du))[0]; lm = eigh(A0(nu, u-du))[0]
er = 0; mxd = -np.inf
for k_ in range(0, len(Vo), 37):
    hk = U[:, k_]; ff = np.array([fj[(s[0]+s[1]+1) % q] for s in Vo]); _, EE = form(nu, u, hk)
    dl = (lp[k_]-lm[k_])/(2*du)
    er = max(er, abs(-EE-2*lam[k_]*(hk*ff*hk).sum()-dl)/(1+abs(dl)))
rep("E  (7.2) derivative of the eigenvalues", er, 1e-3)

# F: s-dependence
nu, u, L, K = 0.6, 0.05, 16, 3
eps = np.exp(-nu*L); sg = eps**2; s0 = eps**1.5
V = shape(L, (K,)*4); Vs = set(V); Z = [s for s in V if any(t not in Vs for t in nb(s))]; Zs = set(Z)
Vst = [s for s in V if s != (0, 0)]; psi = {s: prof(nu, u, s)/prof(nu, u, (0, 0)) for s in V}
v0 = {s: E-sum(prof(nu, u, y) for y in nb(s))/prof(nu, u, s) for s in V}
AA, ii = adj(Vst); p = np.array([1.0 if s in nb((0, 0)) else 0.0 for s in Vst]); zi = [ii[s] for s in Z]
X_ = rng.normal(size=(len(Z), 6)); Th = rng.normal(size=(len(Z), len(Z))); Th = 0.3*(Th+Th.T)/np.sqrt(len(Z))+0j
Th += 0.2j*X_@X_.T/6
def xi(s):
    vv = np.array([v0[t]+(s/((1+s)*psi[t]) if t in nb((0, 0)) else 0.0) for t in Vst])
    N = (AA+np.diag(vv-E)).astype(complex); N[np.ix_(zi, zi)] -= Th
    return E+p@np.linalg.solve(N, p)
c0 = v0[(0, 0)]
rep(f"F  sup|xi_s-c_s|/eps^1.5  (L={L}, eps={eps:.1e})", max(abs(xi(s)-(E+(1+s)*(c0-E))) for s in np.linspace(-s0, s0, 5))/s0)
S = 1e-4
rep("F  |d xi_s/ds-(c0-E)| (finite difference 1e-4)", abs((xi(S)-xi(-S))/(2*S)-(c0-E)))

# ---------------------------------------------------------------- G
W, n1, n2 = 4, 3, 4
def strip(a_, b_, vv, E):
    n = (b_-a_+1)*W; H = np.zeros((n, n))
    for i in range(b_-a_+1):
        for k in range(W):
            H[i*W+k, i*W+k] = vv[a_+i][k]-E
            H[i*W+k, i*W+(k+1) % W] += 1; H[i*W+(k+1) % W, i*W+k] += 1
            if i+1 < b_-a_+1: H[i*W+k, (i+1)*W+k] = H[(i+1)*W+k, i*W+k] = 1
    return H
E = 0.37; vv = {i: rng.uniform(-3, 3, W) for i in range(1, n1+n2+1)}
bl = lambda G, i, j: G[i*W:(i+1)*W, j*W:(j+1)*W]
G1_, G2_, G_ = inv(strip(1, n1, vv, E)), inv(strip(n1+1, n1+n2, vv, E)), inv(strip(1, n1+n2, vv, E))
lhs = bl(G_, 0, n1+n2-1); rhs = -bl(G1_, 0, n1-1)@(np.eye(W)+bl(G_, n1, n1)@bl(G1_, n1-1, n1-1))@bl(G2_, 0, n2-1)
rep("G  gluing formula (9.4)", norm(lhs-rhs)/norm(lhs), 1e-8)
A_ = np.eye(2*W); J = np.zeros((W, W))
for k in range(W): J[k, (k+1) % W] += 1; J[(k+1) % W, k] += 1
for i in range(1, n1+n2+1):
    A_ = np.block([[E*np.eye(W)-np.diag(vv[i])-J, -np.eye(W)], [np.eye(W), np.zeros((W, W))]])@A_
rep("G  a^{-1} = -G(1,n)", norm(inv(A_[:W, :W])+lhs)/norm(lhs), 1e-8)
H = strip(1, n1+n2, vv, E); n = H.shape[0]; Pr = np.zeros(n); Pr[:W] = 1; Pr[-W:] = 1
Gh = inv(H-1j*np.diag(Pr)); m = n1+n2-1; Kf = lambda i, j: bl(G_, i, j); I = np.eye(W)
rhs = (I-1j*Kf(0, 0)+Kf(0, m)@inv(I-1j*Kf(m, m))@Kf(m, 0))@bl(Gh, 0, m)@(I-1j*Kf(m, m))
rep("G  (9.2)", norm(rhs-Kf(0, m))/norm(Kf(0, m)), 1e-8)
open("identities_out.txt", "w").write("\n".join(out)+"\n")
