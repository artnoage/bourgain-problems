"""Independent tests for Section 1 (Lemmas 1.1, [O, Lemma 4], 1.2). Evidence only, not proof.
usage: python3 geom.py d"""
import sys
import numpy as np

d = int(sys.argv[1]) if len(sys.argv) > 1 else 6
p = (d - 2)//2
rng = np.random.default_rng(20261231 + d)


def vv(x): return np.concatenate([x, [x @ x, 1.0]])
def Dy(y, h): return np.concatenate([h, [2*y @ h, 0.0]])
def inv(z): return z/(z @ z)
def refl(z): return np.eye(d) - 2*np.outer(z, z)/(z @ z)


def orth(A):
    if A.ndim == 1: A = A[:, None]
    Q, s, _ = np.linalg.svd(A, full_matrices=False)
    return Q[:, s > 1e-13*max(s[0], 1e-300)]


def proj(A):
    Q = orth(A); return Q @ Q.T


def gap(A, B): return np.linalg.norm(proj(A) - proj(B), 2)
def dist_to(v, A): Q = orth(A); return np.linalg.norm(v - Q @ (Q.T @ v))
def compl(A):
    Q = orth(A); n = Q.shape[0]
    return np.linalg.svd(np.eye(n) - Q @ Q.T)[0][:, :n - Q.shape[1]]


def F(y, U):
    cols = [vv(y)] + [Dy(y, U[:, i]) for i in range(U.shape[1])]
    return np.column_stack(cols)


def SS(y, x, U): return np.column_stack([F(y, U), vv(x)])


def tilt(Q, eps):
    """subspace at distance <= ~eps from the span of Q (random rotation by a small skew matrix)"""
    n = Q.shape[0]
    K = rng.normal(size=(n, n)); K = K - K.T; K *= eps/np.linalg.norm(K, 2)
    return orth(Q + K @ Q)


def direction(L, y, x):
    """dir(L,y) of the text: L0 = <v(x),v(y)> + (span(l_x,l_y))^perp in L, U from L0 cap F(y,R^d)"""
    QL = orth(L)
    lx, ly = QL.T @ vv(x), QL.T @ vv(y)
    rest = np.linalg.svd(np.column_stack([lx, ly]).T)[2][2:].T
    L0 = orth(np.column_stack([vv(x), vv(y), QL @ rest]))
    # B(w, v(y)) = 0
    row = np.concatenate([-2*y, [1.0, y @ y]])       # B(w,v(y)) = w_{d+1} + w_{d+2}|y|^2 - 2<w',y>
    c = row @ L0
    N = np.linalg.svd(c[None, :])[2][1:].T
    W = L0 @ N                                        # L0 cap F(y,R^d), dim j+1
    # remove v(y): coordinates h = w' - w_{d+2} y
    H = W[:d] - np.outer(y, W[d + 1])
    U, s, _ = np.linalg.svd(H, full_matrices=False)
    return U[:, :L.shape[1] - 2], L0


def rnd_point(R=1.0): return rng.uniform(-R, R, d)


out = []
# ---------- Lemma 1.1 (a),(b) ----------
wa = wb = wdir = wb2 = 0
for it in range(6000):
    j = int(rng.integers(1, d))
    y, x = rnd_point(), rnd_point()
    if np.linalg.norm(x - y) < .3: continue
    U = orth(rng.normal(size=(d, j)))
    eps = 10**rng.uniform(-8, -3)
    L = tilt(SS(y, x, U), eps)
    e_ = max(dist_to(vv(x), L), dist_to(vv(y), L), gap(L, SS(y, x, U)))
    U1, L0 = direction(L, y, x)
    wa = max(wa, gap(L, SS(y, x, U1))/e_)
    # another point x1 of L^{[eps]}
    # a point of the sphere S(y,x;U): invert a random point of the affine plane z + U
    z1 = inv(x - y) + U @ rng.normal(size=j)
    x1 = y + inv(z1)
    if np.linalg.norm(x1 - y) < .3 or np.linalg.norm(x1) > 3: continue
    e1 = max(e_, dist_to(vv(x1), L))
    U2, _ = direction(L, y, x1)
    wdir = max(wdir, gap(U1, U2)/e1)
    # (b)
    V = tilt(U, 10**rng.uniform(-6, 0))
    a, b = gap(U, V), gap(SS(y, x, U), SS(y, x, V))
    if a > 1e-10:
        wb = max(wb, a/b, b/a)
out.append(f"1.1(a) d(L,S(y,x;dir))/eps <= {wa:.2f};  dir(L,y) independent of x: {wdir:.2f};  (b) ratio <= {wb:.2f}")

# ---------- Lemma 1.1 (c) ----------
wc = 0
for it in range(20000):
    j = int(rng.integers(p, d))
    y, x = rnd_point(), rnd_point()
    if np.linalg.norm(x - y) < .3: continue
    UB = orth(rng.normal(size=(d, j)))
    perp = compl(UB)
    # t: p-plane; p-1 directions (nearly) inside UB, one tilted by sigma; or a generic one
    sig = 10**rng.uniform(-4, 0)
    mode = rng.integers(0, 3)
    if mode == 0:
        T = UB @ orth(rng.normal(size=(j, p)))
        T[:, 0] = np.sqrt(max(0, 1 - sig**2))*T[:, 0] + sig*perp @ orth(rng.normal(size=(d - j, 1)))[:, 0]
    elif mode == 1:
        T = UB @ orth(rng.normal(size=(j, p)))
        T = T + sig*rng.normal(size=T.shape)
    else:
        T = rng.normal(size=(d, p))
    T = orth(T)
    eps = 10**rng.uniform(-9, -5)
    L, B = tilt(SS(y, x, T), eps), tilt(SS(y, x, UB), eps)
    e_ = max(dist_to(vv(q), S) for q in (x, y) for S in (L, B))
    dL, dB = direction(L, y, x)[0], direction(B, y, x)[0]
    s0 = np.linalg.norm((np.eye(d) - proj(dB)) @ dL, 2)
    if s0 < 20*e_: continue
    QL = orth(L)
    U_, S_, Vt = np.linalg.svd((np.eye(d + 2) - proj(B)) @ QL)
    S1 = QL @ Vt[1:].T                                # L cap f^perp
    assert S1.shape[1] == p + 1
    wc = max(wc, max(dist_to(vv(x), S1), dist_to(vv(y), S1))*s0/e_)
out.append(f"1.1(c) dist(v(x),S1)*sigma/eps <= {wc:.2f}")

# ---------- Lemma 1.1 (d) ----------
wd = 0; smin = 9
for it in range(20000):
    y, x = rnd_point(), rnd_point()
    if np.linalg.norm(x - y) < .3: continue
    UA = orth(rng.normal(size=(d, p + 1)))
    UB = compl(UA)                                    # orthogonal (p+1)-plane, d = 2(p+1)
    UB = tilt(UB, rng.uniform(0, .5))
    if np.linalg.norm(proj(UA) @ proj(UB), 2) > .5: continue
    eps = 10**rng.uniform(-9, -4)
    A, B = tilt(SS(y, x, UA), eps), tilt(SS(y, x, UB), eps)
    e_ = max(dist_to(vv(q), S) for q in (x, y) for S in (A, B))
    QA = orth(A)
    U_, S_, Vt = np.linalg.svd((np.eye(d + 2) - proj(B)) @ QA)
    smin = min(smin, S_[p])
    S1 = QA @ Vt[p + 1:].T
    assert S1.shape[1] == 2
    wd = max(wd, max(dist_to(vv(x), S1), dist_to(vv(y), S1))/e_)
out.append(f"1.1(d) dist(v(x),S1)/eps <= {wd:.2f}; min s_(p+1) = {smin:.3f}")


# ---------- [O, Lemma 4] and Lemma 1.2 ----------
def four_lines(N, N2):
    PN, P2 = proj(N), proj(N2); I = np.eye(d)
    A = (I - PN) @ P2; B = (I - P2) @ PN
    ua, sa, va = np.linalg.svd(A); ub, sb, vb = np.linalg.svd(B)
    v2, u2 = va[0], ua[:, 0]; v1, u1 = vb[0], ub[:, 0]
    return [v1 + v2, v1 - v2, u1 + u2, u1 - u2], sa[0]


def dist_line(e, w):
    n = np.linalg.norm(w)
    if n < 1e-14: return 1.0
    w = w/n; return np.linalg.norm(e - w*(w @ e))


wO1 = wO2 = 0; cnt = 0
for it in range(40000):
    l = int(rng.integers(1, d))
    N = orth(rng.normal(size=(d, l)))
    Np = compl(N)
    al = rng.choice([rng.uniform(0, np.pi/2), 10**rng.uniform(-6, 0), np.pi/2 - 10**rng.uniform(-6, 0)])
    e = np.cos(al)*N @ orth(rng.normal(size=(l, 1)))[:, 0] + np.sin(al)*Np @ orth(rng.normal(size=(d - l, 1)))[:, 0]
    ep = 10**rng.uniform(-9, -.5)
    N2 = tilt(refl(e) @ N, ep)
    eps = gap(refl(e) @ N, N2)
    G, g = four_lines(N, N2)
    dd_ = min(dist_line(e, w) for w in G)
    if g > 0: wO1 = max(wO1, dd_*g/(2*eps))
    a, b = np.linalg.norm(N.T @ e), np.linalg.norm(Np.T @ e)
    wO2 = max(wO2, min(a, b)/(g + eps)); cnt += 1
out.append(f"[O,L4] (i) dist(e,G) g/(2 eps) <= {wO1:.3f} (claim 1); (ii) min(|P_N e|,|P_N' e|)/(g+eps) <= {wO2:.3f} (claim 1)")

wi = wii = wiii = wbest = 0; w2 = 0; wtail = 0
worst = {}
for it in range(120000):
    l = int(rng.choice([p, p + 1]))
    y = rnd_point()
    vs = 10**rng.uniform(-4, 0)
    u = rng.normal(size=d); u /= np.linalg.norm(u)
    yp = y + vs*u
    x = rnd_point()
    if min(np.linalg.norm(x - y), np.linalg.norm(x - yp)) < .3: continue
    z, z2 = inv(x - y), inv(yp - y)
    e = (z - z2)/np.linalg.norm(z - z2)
    # N in special position to e
    al = rng.choice([rng.uniform(0, np.pi/2), 10**rng.uniform(-6, 0), np.pi/2 - 10**rng.uniform(-6, 0)])
    ep_ = compl(e[:, None])
    # unit vector n1 = cos(al) e + sin(al) f, f _|_ e, the rest of N orthogonal to e
    f = ep_ @ orth(rng.normal(size=(d - 1, l)))
    n1 = np.cos(al)*e + np.sin(al)*f[:, 0]
    N = orth(np.column_stack([n1] + [f[:, i] for i in range(1, l)]))
    ep = 10**rng.uniform(-12, -2)
    N2 = tilt(refl(e) @ N, ep)
    Np = refl(yp - y) @ N2                            # N' with N2 = R_{y'-y} N'
    eps = gap(refl(x - y) @ N, refl(x - yp) @ Np)
    if eps > vs: continue
    unit = np.sqrt(eps)/vs
    if unit > .05: continue
    G, g = four_lines(N, N2)
    di = min(dist_to(vv(x), np.column_stack([F(y, w[:, None] if np.linalg.norm(w) > 1e-13 else np.zeros((d, 1))), vv(yp)])) for w in G)
    S2 = np.column_stack([F(y, N), vv(yp)]); S3 = np.column_stack([F(y, compl(N)), vv(yp)])
    d2, d3 = dist_to(vv(x), S2), dist_to(vv(x), S3)
    m = min(di, d2, d3)/unit
    if m > wbest: wbest = m; worst = dict(l=l, al=al, eps=eps, vs=vs, g=g, di=di/unit, d2=d2/unit, d3=d3/unit)
    if g >= np.sqrt(eps): wi = max(wi, di*vs*g/eps)
    else:
        wii = max(wii, min(d2, d3)/unit)
        if d2 <= d3: w2 = max(w2, gap(S2, SS(y, x, N))/unit, dist_to(vv(yp), SS(y, x, N))/unit)
out.append(f"1.2: min over the six spheres / (eps^(1/2)/vs) <= {wbest:.2f};  case g>=sqrt(eps): dist*vs*g/eps <= {wi:.2f};"
           f"  case g<sqrt(eps): <= {wii:.2f}; 'then' part of (ii): <= {w2:.2f}")
out.append("   worst: " + str({k: (float(f"{v:.3g}")) for k, v in worst.items()}))

# ---------- is an additional case possible? two principal angles ----------
# min over e of d(R_e N, N2) when N, N2 have principal angles th1 >= th2: claim >= sin(th2)
from scipy.optimize import minimize
viol = 9
for it in range(60):
    l = int(rng.choice([p, p + 1]))
    if l < 2: continue
    Q = orth(rng.normal(size=(d, d)))
    N = Q[:, :l]
    th = np.sort(rng.uniform(.02, 1.5, size=min(l, d - l)))[::-1]
    N2 = N.copy()
    for i, t in enumerate(th): N2[:, i] = np.cos(t)*Q[:, i] + np.sin(t)*Q[:, l + i]
    f = lambda e: gap(refl(e) @ N, N2)
    best = min(minimize(f, rng.normal(size=d), method="Nelder-Mead", options=dict(maxiter=4000, xatol=1e-9, fatol=1e-10)).fun for _ in range(6))
    viol = min(viol, best/np.sin(th[1]))
out.append(f"two principal angles: min_e d(R_e N,N2)/sin(theta_2) >= {viol:.4f} (claim >= 1; so no solution of (1.4) unless sin(theta_2) <= eps)")
print(f"d={d}, p={p}"); print("\n".join(out))
