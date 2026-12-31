#!/usr/bin/env python3
"""Attempt to break Lemma 34.3 (a),(b), (34.6) and (34.12) by random examples (second reader of Section 34; numerical test, no proof).
n=2m+3, H=h-V with P-dependent amplitudes which satisfy (A1)-(A3) (checked)."""
import numpy as np
rng = np.random.default_rng(1)
def forms(m):
    n = 2*m+3; d = lambda j: np.eye(n)[j]; y = lambda j: np.eye(n)[m+1+j]
    e = [d(j)-2*d(j+1) for j in range(m)]+[y(m+1)]
    A = [y(j+1)-y(j) for j in range(m+1)]; B = [y(j+1)+y(j)-d(j) for j in range(m+1)]
    return np.array(e), np.array(A), np.array(B)
def theta(x, m):
    t = [x]
    for j in range(m+1): t.append(min(t[-1], 2.0**-j-t[-1]))
    return t
worst_a, worst_b, worst_6, ntest = np.inf, -np.inf, 0, 0
maxA3 = 0
for trial in range(400):
    m = int(rng.integers(1, 5)); n = 2*m+3; K = m+2
    E, A, B = forms(m); N = 2**(m-1)
    u = 10**rng.uniform(-5, np.log10(1e-3/K/1.3)); w = u*10**rng.uniform(-4, 0)
    ku, kw = rng.normal(size=(m+1, n)), rng.normal(size=(m+1, n)); ku /= np.linalg.norm(ku, axis=1)[:, None]; kw /= np.linalg.norm(kw, axis=1)[:, None]
    pu, pw = rng.uniform(0, 6.28, m+1), rng.uniform(0, 6.28, m+1); al = 0.06
    U = lambda P: u*(1.1+al*np.sin(ku@P+pu)); dU = lambda P: u*al*np.cos(ku@P+pu)[:, None]*ku
    W = lambda P: w*(1.1+al*np.sin(kw@P+pw)); dW = lambda P: w*al*np.cos(kw@P+pw)[:, None]*kw
    kg = rng.normal(size=n); kg /= np.linalg.norm(kg); pg = rng.uniform(0, 6.28); amp = 0.004*rng.uniform(0, 1)
    h = lambda P: 0.5*P@P+amp*(np.sin(kg@P+pg)-np.sin(pg)); dh = lambda P: P+amp*np.cos(kg@P+pg)*kg
    def maxdot(H, dH, v):
        """max of P.v on {H<=1/2}: damped Newton for dH(P)=mu v, H(P)=1/2, using D^2H ~ Id"""
        nv = np.linalg.norm(v); P = v/nv; mu = 1/nv
        for _ in range(200):
            g = dH(P); mu = (g@v)/(v@v); r = mu*v-g
            P2 = P+r; c = H(P2)-0.5; P2 = P2-c*v/(dH(P2)@v)
            if np.linalg.norm(P2-P) < 1e-15: P = P2; break
            P = P2
        return P
    Ps = []
    vs = []
    for i in range(N+1):
        t = theta(i/2**m, m); v = np.array([2.0**-j for j in range(m+1)]+t); vs.append(v); Ps.append(maxdot(h, dh, v))
    for i in range(1, N+1): worst_6 = max(worst_6, np.linalg.norm(Ps[i]-Ps[i-1])/(1.05*K**.5*2.0**-m))
    for _ in range(40):
        i = int(rng.integers(0, N+1)); v0 = vs[i]/np.linalg.norm(vs[i])
        X = rng.uniform(0, 2*np.pi, n)*(rng.uniform() if rng.uniform() < .5 else 1)
        ce, cA, cB = 1-np.cos(E@X), 1-np.cos(A@X), 1-np.cos(B@X)
        V = lambda P: U(P)@ce+W(P)@(cA*cB); dV = lambda P: ce@dU(P)+(cA*cB)@dW(P)
        H = lambda P: h(P)-V(P); dH = lambda P: dh(P)-dV(P)
        G = V(Ps[i])
        if G > 0: maxA3 = max(maxA3, (np.linalg.norm(dV(Ps[i]))**2/G)/1e-4)
        kind = rng.uniform(); r = rng.normal(size=n); r /= np.linalg.norm(r)
        v = v0+10**rng.uniform(-5, 1)*r if kind < .8 else r
        v /= np.linalg.norm(v); chi = 1-v@v0; s2 = max(0, 1-(v@v0)**2)
        L = maxdot(H, dH, v)@v; ex = L-Ps[i]@v
        ntest += 1
        if chi+G > 1e-12: worst_a = min(worst_a, ex/(chi+G))
        if v@v0 >= .5 and s2+G > 1e-12: worst_b = max(worst_b, ex/(s2+G))
print("tests:", ntest, "| (A3): max |dV|^2/(1e-4 V) =", round(maxA3, 3), "(must be <=1)")
print("(a) min excess/[(1-cos phi)+G] = %.4f   (Lemma: >= 0.02)" % worst_a)
print("(b) max excess/[sin^2 phi+G]   = %.4f   (Lemma: <= 2)" % worst_b)
print("(34.6) max |P_i-P_{i-1}|/(1.05 K^.5 2^-m) = %.4f (<=1)" % worst_6)
b = 10**rng.uniform(-4, np.log10(.25), 400000); x = b*10**rng.uniform(-3, 5, 400000)*rng.choice([-1, 1], 400000)   # x=b' L_1/2 signed
mean = 1-np.cos(b+x)*np.sinc(x/np.pi)
print("(34.12) min mean/b^2 = %.5f (>=0.009)" % (mean/b**2).min())
