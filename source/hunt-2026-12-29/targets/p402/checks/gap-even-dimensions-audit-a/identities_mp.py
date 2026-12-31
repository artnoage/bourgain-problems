"""High precision (60 digits) check of the identities used in Section 1, for d = 4, 6, 8, and of the exact case (eps=0) of Lemma 1.2;
floating point check of (2.5), (2.6).  Evidence only."""
from mpmath import mp, mpf, matrix, eye, norm, svd_r, qr
import numpy as np
mp.dps = 60
rng = np.random.default_rng(7)


def rv(n): return matrix([mpf(int(a))/10**9 for a in rng.integers(-10**9, 10**9, n)])
def dot(a, b): return sum(a[i]*b[i] for i in range(len(a)))
def J(z): return z/dot(z, z)
def R(z): return eye(len(z)) - 2*(z*z.T)/dot(z, z)
def vv(x): return matrix(list(x) + [dot(x, x), mpf(1)])
def D(x, h): return matrix(list(h) + [2*dot(x, h), mpf(0)])
def cat(cols): return matrix([[c[i] for c in cols] for i in range(len(cols[0]))])
def orth(A): return qr(A, mode='skinny')[0]
def pr(A): Q = orth(A); return Q*Q.T
def gap(A, B): return svd_r(pr(A) - pr(B), compute_uv=False)[0]
def col(A, i): return A[:, i]


worst = {}
def rec(k, e): worst[k] = max(worst.get(k, mpf(0)), abs(e))


for d in (4, 6, 8):
    p = (d - 2)//2
    o = matrix([mpf(0)]*d + [mpf(1), mpf(0)])
    for trial in range(4):
        x, y, y1 = rv(d), rv(d), rv(d)
        z, z2 = J(x - y), J(y1 - y)
        rec("(1.6)(iii)", norm(dot(z, z)*vv(x) - dot(z, z)*vv(y) - D(y, z) - o))
        rec("(1.5)", norm(dot(z, z)*vv(x) - dot(z2, z2)*vv(y1) - (dot(z, z) - dot(z2, z2))*vv(y) - D(y, z - z2)))
        rec("(1.6)(iv) R_{x-y'}R_{x-y}=R_{y'-y}R_e", norm(R(x - y1)*R(x - y) - R(y1 - y)*R(z - z2)))
        for j in (p, p + 1, p + 2):
            if j >= d: continue
            U = orth(cat([rv(d) for _ in range(j)]))
            S1 = cat([vv(y)] + [D(y, col(U, i)) for i in range(j)] + [vv(x)])
            RU = R(x - y)*U
            S2 = cat([vv(x)] + [D(x, col(RU, i)) for i in range(j)] + [vv(y)])
            rec("(1.2) S(y,x;U)=S(x,y;R_{x-y}U)", gap(S1, S2))
            # conformal map g = p0 + lam O J(. - q0)
            p0, q0, lam = rv(d), rv(d), mpf(3)/7
            O = orth(cat([rv(d) for _ in range(d)]))
            g = lambda t: p0 + lam*(O*J(t - q0))
            oo = lambda t: O*R(t - q0)
            rec("R_{gx-gy} o(g,y)U = o(g,x)R_{x-y}U", gap(R(g(x) - g(y))*oo(y)*U, oo(x)*R(x - y)*U))
        # exact case of Lemma 1.2: N2 = R_{y'-y}N', R_e N = N2 with e || z - z2
        for l in (p, p + 1):
            # N, N2 meeting in dimension l-1: e must be v1 +- v2
            Q = orth(cat([rv(d) for _ in range(d)]))
            M = [col(Q, i) for i in range(l - 1)]
            v1 = col(Q, l - 1); c, s = mpf(4)/5, mpf(3)/5
            v2 = c*v1 + s*col(Q, l)
            N, N2 = cat(M + [v1]), cat(M + [v2])
            for sg in (1, -1):
                w = v1 + sg*v2
                zz = z2 + mpf(2)/3*w                      # a point of the line z2 + R(v1 +- v2)
                xx = y + J(zz)                            # J is an involution: J(xx-y)=zz
                Np = R(y1 - y)*N2
                rec("1.2 exact (i): points of the circle satisfy (1.4) with eps=0", gap(R(xx - y)*N, R(xx - y1)*Np))
                G = cat([vv(y), D(y, w), vv(y1)])
                rec("1.2 exact (i): v(x) in G", norm(vv(xx) - pr(G)*vv(xx)))
for k, e in worst.items(): print(f"{k:70s} {mp.nstr(e, 3)}")

# (2.5),(2.6) for boxes Z={|<z,e_i>|<=r_i} with very different sides
w26 = 0
for d in (1, 2, 3, 4, 6):
    for it in range(20000):
        r = 10**rng.uniform(-6, 0, d)
        O = np.linalg.qr(rng.normal(size=(d, d)))[0]
        # rotations close to block form, so that L is not huge
        if rng.random() < .7 and d > 1:
            K = rng.normal(size=(d, d)); K = K - K.T
            K *= np.minimum(r[:, None], r[None, :])/np.maximum(r[:, None], r[None, :])*rng.uniform(0, 3)
            O = np.linalg.qr(np.eye(d) + K)[0]; O = O*np.sign(np.diag(O))
        t = rng.choice([1 + 10**rng.uniform(-4, 0), 1 - .9*10**rng.uniform(-4, 0)])
        h = t*O
        fac = lambda A: (np.abs(A)*r[None, :]/r[:, None]).sum(1).max()     # smallest f with A Z in f Z
        L = max(1, fac(h)); rho = abs(1 - t)
        f = fac(np.linalg.inv(np.eye(d) - h))
        w26 = max(w26, f/((L + 1)**(d - 1)*rho**-d))
print("(2.6) with (L+1)^(d-1) instead of (L+1)^(d+1): largest quotient", round(float(w26), 3))
