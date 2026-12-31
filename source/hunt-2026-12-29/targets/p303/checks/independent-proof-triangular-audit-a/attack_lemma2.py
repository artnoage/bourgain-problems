# Attack on Lemma 2: for fixed r=(r0<r1<r2) the critical zeros form curves
#   phi0 -> (beta, 2 Theta) in (R/2pi)^2, sin Theta = V(phi0) = sum sigma_j, beta = sum phi_j - Theta,
# normalised by sigma_1 > 0 (the change Theta -> Theta+pi flips all signs).
# Two different critical zeros for ONE z  <=>  self-intersection of these curves (2Theta = 3theta+arg delta).
# We find ALL transversal intersections of the polygonal curves, refine them by Newton and compare with
# the statement: 1/r0 <= 1/r1+1/r2 and cos beta = v_M(r).
import numpy as np, sys
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
NR = int(sys.argv[2]) if len(sys.argv) > 2 else 60
N = 900
TP = 2*np.pi

def point(phi0, s2, br, r):
    """returns beta, 2Theta, V. br=0: Theta = arcsin V; br=1: Theta = pi - arcsin V"""
    r0, r1, r2 = r
    lam = r0*np.cos(phi0)
    s0 = r0*np.sin(phi0)
    s1 = np.sqrt(r1*r1-lam*lam)
    s2v = s2*np.sqrt(r2*r2-lam*lam)
    V = s0+s1+s2v
    th = np.arcsin(np.clip(V, -1, 1))
    if br: th = np.pi-th
    ph = phi0+np.arctan2(s1, lam)+np.arctan2(s2v, lam)
    return ph-th, 2*th, V

def curves(r):
    P = []; D = []; ID = []
    cid = 0
    for s2 in (1, -1):
        # find intervals of |V|<=1 in phi0
        ph = np.linspace(0, TP, N+1)
        _, _, V = point(ph, s2, 0, r)
        inside = np.abs(V) <= 1
        # refine borders by bisection
        borders = []
        for i in range(N):
            if inside[i] != inside[i+1]:
                a, b = ph[i], ph[i+1]
                for _ in range(60):
                    m = .5*(a+b)
                    if (abs(point(m, s2, 0, r)[2]) <= 1) == inside[i]: a = m
                    else: b = m
                borders.append(a if inside[i] else b)
        if not borders:
            if not inside[0]: continue
            ivs = [(0, TP, True)]
        else:
            ivs = []
            k = len(borders)
            for i in range(k):
                a = borders[i]; b = borders[(i+1) % k]
                if b <= a: b += TP
                m = .5*(a+b)
                if abs(point(m, s2, 0, r)[2]) <= 1: ivs.append((a, b, False))
        for (a, b, closed) in ivs:
            n = max(40, int(N*(b-a)/TP*1.5))
            if closed: t = np.linspace(a, b, n+1)
            else:      t = .5*(a+b)-.5*(b-a)*np.cos(np.linspace(0, np.pi, n+1))
            for br in (0, 1):
                be, tt, V = point(t, s2, br, r)
                be = np.unwrap(be); tt = np.unwrap(tt)
                pts = np.stack([be, tt], 1)
                P.append(pts[:-1]); D.append(np.diff(pts, axis=0))
                ID.append(np.stack([np.full(n, cid), np.arange(n), np.full(n, s2), np.full(n, br)], 1).astype(float))
                ID[-1] = np.concatenate([ID[-1], t[:-1, None], np.diff(t)[:, None], np.full((n, 1), closed), np.full((n, 1), n)], 1)
                cid += 1
    if not P: return None
    return np.concatenate(P), np.concatenate(D), np.concatenate(ID)

def wrap(x): return (x+np.pi) % TP-np.pi

def newton(r, a, b):
    # solve point(a)-point(b) = 0 mod 2pi
    (p1, s21, br1), (p2, s22, br2) = a, b
    x = np.array([p1, p2], float)
    def f(x):
        A = point(x[0], s21, br1, r); B = point(x[1], s22, br2, r)
        return np.array([wrap(A[0]-B[0]), wrap(A[1]-B[1])])
    for _ in range(50):
        F = f(x); h = 1e-6
        J = np.stack([(f(x+[h, 0])-f(x-[h, 0]))/(2*h), (f(x+[0, h])-f(x-[0, h]))/(2*h)], 1)
        try: dx = np.linalg.solve(J, -F)
        except np.linalg.LinAlgError: return None
        if np.max(np.abs(dx)) > .2: dx *= .2/np.max(np.abs(dx))
        x = x+dx
        if np.max(np.abs(dx)) < 1e-13: break
    return x, np.max(np.abs(f(x)))

tot = 0; bad = []; hist = {True: 0, False: 0}; nII = nI = 0; cnt = []
for it in range(NR):
    mode = it % 4
    if mode == 0: r = np.sort(rng.uniform(0.02, 1, 3))
    elif mode == 1: r = np.sort(rng.uniform(0.02, .6, 3))
    elif mode == 2: r = np.sort(rng.dirichlet([1, 1, 1])*rng.uniform(.5, 1.8))
    else:
        c = rng.uniform(.2, .7); r = np.sort(c*(1+rng.uniform(-.2, .2, 3)))
    if r[2] >= 1 or min(np.diff(r)) < 1e-3: continue
    II = 1/r[0] < 1/r[1]+1/r[2]
    e2 = (r[0]*r[1])**2+(r[1]*r[2])**2+(r[0]*r[2])**2; g = r[0]*r[1]*r[2]; vM = e2/(2*g); e1 = (r**2).sum()
    if II: nII += 1
    else: nI += 1
    C = curves(r)
    if C is None: continue
    P, D, ID = C
    M = len(P)
    found = []
    for i0 in range(0, M, 400):
        A = slice(i0, min(M, i0+400))
        d = wrap(P[None, :, :]-P[A][:, None, :])       # start_j - start_i
        di = D[A][:, None, :]; dj = D[None, :, :]
        det = di[..., 0]*(-dj[..., 1])+dj[..., 0]*di[..., 1]
        with np.errstate(divide='ignore', invalid='ignore'):
            u = (d[..., 0]*(-dj[..., 1])+dj[..., 0]*d[..., 1])/det
            v = (di[..., 0]*d[..., 1]-di[..., 1]*d[..., 0])/det
        hit = (u >= 0) & (u <= 1) & (v >= 0) & (v <= 1)
        I, J = np.nonzero(hit)
        for i, j in zip(I+i0, J):
            if j <= i: continue
            same = ID[i, 0] == ID[j, 0]
            if same and abs(ID[i, 1]-ID[j, 1]) <= 1: continue
            if same and ID[i, 6] and abs(abs(ID[i, 1]-ID[j, 1])-ID[i, 7]) <= 1.5: continue
            # end points shared by the two Theta branches (|V|=1)
            found.append((i, j, u[i-i0, j], v[i-i0, j]))
    sols = []
    for i, j, u, v in found:
        a = (ID[i, 4]+u*ID[i, 5], int(ID[i, 2]), int(ID[i, 3])); b = (ID[j, 4]+v*ID[j, 5], int(ID[j, 2]), int(ID[j, 3]))
        res = newton(r, a, b)
        if res is None: continue
        x, err = res
        if err > 1e-9 or np.isnan(err): continue
        # different critical zeros? compare phi vectors mod 2pi (same Theta normalisation, or shifted by pi)
        def phis(p, s2, br):
            lam = r[0]*np.cos(p)
            ph = np.array([p, np.arctan2(np.sqrt(r[1]**2-lam**2), lam), np.arctan2(s2*np.sqrt(r[2]**2-lam**2), lam)])
            th = point(p, s2, br, r)[1]/2
            return ph, th
        ph1, th1 = phis(x[0], a[1], a[2]); ph2, th2 = phis(x[1], b[1], b[2])
        if abs(wrap(th1-th2)) > 1: ph2 = ph2+np.pi
        dist = np.max(np.abs(np.exp(1j*ph1)-np.exp(1j*ph2)))
        if dist < 1e-5: continue
        be = point(x[0], a[1], a[2], r)[0]
        sols.append((be, 2*th1, dist))
    # remove duplicates
    uniq = []
    for s in sols:
        if not any(abs(wrap(s[0]-t[0])) < 1e-7 and abs(wrap(s[1]-t[1])) < 1e-7 for t in uniq): uniq.append(s)
    tot += len(uniq)
    cnt.append((II, vM <= 1, len(uniq)))
    for s in uniq:
        S = (1-e1)**2-4*e2+8*g*np.cos(s[0])
        if (not II) or abs(np.cos(s[0])-vM) > 1e-7: bad.append((r, s, S, II, np.cos(s[0])-vM))
print("coins r tested: region I %d, region II %d; intersections found %d; violating Lemma 2: %d" % (nI, nII, tot, len(bad)))
from collections import Counter
print("(region II, v_M<=1, number of double points) -> count", sorted(Counter(cnt).items()))
for b in bad[:20]: print(b)
