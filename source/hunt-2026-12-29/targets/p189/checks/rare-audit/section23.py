"""
Section 2 and 3, tests on random samples (window [-W,W], everything computed by brute force from the definitions).
 A) (2.5), (2.6), (2.4) for several d_0, with barriers defined by (1.3)
 B) tail of X_*(n) for Bernoulli(1/2), n=1, against (2.3)
 C) structure of 3.2/3.3: a chain with many barriers, U_y,R_y from lemma1.py, effective constants
    om = max |R_y|/m_y, u8 = max |U_y|/m_y; check (3.3), (3.4) and the monotonicity of S-tilde with v = 2 e om.
"""
import numpy as np, math
from gmpy2 import mpq
from scipy.integrate import solve_ivp
from lemma1 import Barrier
from dynamics import Fast, rhs_factory

rng = np.random.default_rng(2)

def barriers(V, W, n, a, b):
    """V[i] = V_{i-W}; returns the n-barriers y in (2n+2)Z whose I_n(y) lies in the window"""
    D = b-a; tol = D/(4*n)*(1+1e-12); out = []
    m = 2*n+2
    for y in range(-(W//m)*m, W+1, m):
        if y-n < -W or y+n+1 > W: continue
        if np.all(np.abs(V[W+y-n+1:W+y+1]-b) <= tol) and np.all(np.abs(V[W+y+1:W+y+n+1]-a) <= tol): out.append(y)
    return out

def T_brute(x, ys):
    if x > 0: return sum(1 for y in ys if 0 <= y < x)
    if x < 0: return sum(1 for y in ys if x <= y < 0)
    return 0

def testA(trials=300):
    cnt = 0; origin = 0
    for tr in range(trials):
        n = int(rng.integers(1, 4)); W = 400
        kind = tr % 3
        if kind == 0: V = rng.integers(0, 2, 2*W+1).astype(float); a, b = 0.0, 1.0
        elif kind == 1: V = rng.choice([0.0, 1.0], size=2*W+1, p=[0.3, 0.7]); a, b = 0.0, 1.0
        else: V = rng.random(2*W+1)*0.5+0.5*rng.integers(0, 2, 2*W+1); a, b = 0.1, 0.9
        if rng.random() < 0.5:     # force a barrier at the origin
            V[W-n+1:W+1] = b; V[W+1:W+n+1] = a
        ys = barriers(V, W, n, a, b)
        if 0 in ys: origin += 1
        m = 2*n+2; th = len([y for y in ys])/(2*W+1)
        d0 = float(rng.choice([0, 0.5, 1, 1.5, 7, 20, 33.3]))
        adm = [y for y in ys if not any(abs(z) < d0 for z in range(y-n, y+n+2))]
        pos = sorted(y for y in adm if y >= 0); neg = sorted((y for y in adm if y < 0), reverse=True)
        lim = W-m-n-2
        T = {x: T_brute(x, adm) for x in range(-lim, lim+1)}
        T0 = {x: T_brute(x, ys) for x in range(-lim, lim+1)}
        for k in range(1, max(len(pos), len(neg))+1):
            yk = pos[k-1] if k <= len(pos) else 10**9
            ymk = neg[k-1] if k <= len(neg) else -10**9
            for x in range(-lim, lim+1):
                assert (T[x] >= k) == (x > yk or x <= ymk), (x, k)
            for x in list(range(yk-n, yk+n+2))+list(range(ymk-n, ymk+n+2)):
                if -lim <= x <= lim: assert T[x] in (k-1, k), (x, k, T[x])
        # deterministic part of Lemma 3: T >= T0 - T0(+-z), z = ceil(d0)+n
        z = math.ceil(d0)+n
        for x in range(-lim, lim+1):
            s = 1 if x >= 0 else -1
            assert T[x] >= T0[x]-T0[s*z] and T[x] <= T0[x]
            cnt += 1
    print(f"A) (2.5), (2.6) and the counting step of Lemma 3: no violation; {trials} samples ({origin} with a barrier at y=0), {cnt} values of x")

def testB(samples=4000, W=60000):
    n = 1; pi = 0.25; th = pi/4
    Xs = []
    for s in range(samples):
        # barrier indicators on y in 4Z
        K = W//4
        pos = rng.random(K+1) < pi       # y = 0,4,8,...
        neg = rng.random(K+1) < pi       # y=-4,-8,...
        last = -1
        # T0(x) for x>0: number of y<x : for x in (4j,4j+4]: cumsum up to j
        cp = np.cumsum(pos)[:K]; j = np.arange(K)
        # x = 4j+1..4j+4 have T0=cp[j]
        for off in (1, 4):
            x = 4*j+off
            bad = (cp < 0.8*th*x) | (cp > 1.2*th*x)
            if bad.any(): last = max(last, x[bad].max())
        cn = np.concatenate([[0], np.cumsum(neg)[:K]])  # number of y=-4..-4i ; |x| in [4i,4i+3]
        i = np.arange(K+1)
        for off in (0, 3):
            x = 4*i+off
            ok = x > 0
            bad = ((cn < 0.8*th*x) | (cn > 1.2*th*x)) & ok
            if bad.any(): last = max(last, x[bad].max())
        Xs.append(last+1)
    Xs = np.array(Xs)
    print("B) X_*(1), Bernoulli(1/2): max over", samples, "samples:", Xs.max(), " window", W,
          "; subtracted constant 600/theta log(2400/theta) =", round(600/th*math.log(2400/th)))
    for X in (500, 1000, 2000, 4000, 8000):
        print(f"   P(X_*>{X}) ~ {np.mean(Xs > X):.4f}   bound (2.3): {min(1, 2400/th*math.exp(-th*X/200)):.4f}   exp(-theta X/200)={math.exp(-th*X/200):.4f}")

def testC():
    n = 1; W = 60; eps = 0.03; lam = 0.05; p = 1
    V = rng.integers(0, 2, 2*W+1).astype(float)
    ys = barriers(V, W, n, 0.0, 1.0)
    pos = sorted(y for y in ys if y >= 0); neg = sorted((y for y in ys if y < 0), reverse=True)
    S4 = 2*n+2
    polys = {}
    for y in ys:
        B = Barrier(n, p, [mpq(v) for v in V[W+y-n:W+y+n+2]], mpq(eps), mpq(lam), mpq(1), check=False)
        polys[y] = (Fast(B.U, S4), Fast(B.R, S4))
    u0 = np.zeros(2*W+1, complex); u0[W-1:W+2] = [0.7, 1.0, 0.5j]
    f = rhs_factory(V, eps, lam, p)
    ts = np.linspace(0, 400, 801)
    sol = solve_ivp(lambda t, u: f(u), (0, 400), u0, method='DOP853', rtol=1e-12, atol=1e-16, t_eval=ts)
    us = sol.y
    xs = np.arange(-W, W+1)
    T = np.array([T_brute(x, ys) for x in xs])
    om = u8 = 0.0
    vals = {}
    for y in ys:
        U, R = polys[y]; sl = slice(W+y-n, W+y+n+2)
        m = np.sum(np.abs(us[sl])**2, axis=0)
        uu = np.array([U(us[sl, k]).real for k in range(us.shape[1])]); rr = np.array([R(us[sl, k]).real for k in range(us.shape[1])])
        ok = m > 1e-25
        if ok.any():
            om = max(om, np.max(np.abs(rr[ok])/m[ok])); u8 = max(u8, np.max(np.abs(uu[ok])/m[ok]))
        vals[y] = (uu, rr, m)
    F = lambda z: 1/(1+np.exp(-z))
    v = 2*math.e*om
    K = max(len(pos), len(neg))
    St = []; Sv = []
    for k_t, t in enumerate(ts):
        P = np.abs(us[:, k_t])**2
        w = F(T-1.0-v*t); S = np.sum(w*P)
        # check (3.3)
        s2 = F(-1.0-v*t)*P.sum()
        corr = 0
        for k in range(1, K+1):
            dk = F(k-1.0-v*t)-F(k-2.0-v*t)
            yk = pos[k-1] if k <= len(pos) else None; ymk = neg[k-1] if k <= len(neg) else None
            Bk = (P[xs > yk].sum() if yk is not None else 0)+(P[xs <= ymk].sum() if ymk is not None else 0)
            s2 += dk*Bk
            corr += dk*((vals[yk][0][k_t] if yk is not None else 0)-(vals[ymk][0][k_t] if ymk is not None else 0))
        assert abs(s2-S) < 1e-12*max(1, S), (s2, S)
        Sv.append(S); St.append(S-corr)
    St = np.array(St); Sv = np.array(Sv)
    print(f"C) n=1 Bernoulli, eps={eps}, lam={lam}: {len(ys)} barriers; effective omega={om:.3e}, |U|/m<= {u8:.3e}; (3.3) ok;"
          f" S-tilde non-increasing: {np.all(np.diff(St) <= 1e-13)}; S(t)/S(0) max = {np.max(Sv/Sv[0]):.4f} (allowed 3/2)")

if __name__ == '__main__':
    testA(); testB(); testC()
