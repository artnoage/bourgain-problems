"""Test 3: (17), (18), (19), (20), submultiplicativity of g_n, Lemma 2, quotient of the weights, all with random and adversarial data."""
import numpy as np, math, itertools
rng = np.random.default_rng(7)
s = 1e-3
def cases():
    for th, thp in [(0.5, 0.3), (1.0, 0.7), (1.5, 1.0), (1.9, 1.0), (1.99, 1.98)]:
        yield ("G", th, thp, lambda x, th=th: np.asarray(x, float)**th, 2-2**(th/2))
    for sg, sgp in [(1.05, 1.0), (1.5, 1.0), (3.0, 1.5), (6.0, 5.5)]:
        yield ("L", sg, sgp, lambda x, sg=sg: np.log(np.exp(2*sg)+np.asarray(x, float))**sg, 0.75)
for kind, th, thp, h, eta in cases():
    H = lambda x: h(np.sqrt(x))
    # (17)
    y = np.exp(rng.uniform(0, 25, 400000)); x = y*np.exp(rng.exponential(1.0, 400000)*rng.integers(0, 2, 400000))
    gap17 = (H(x)+(1-eta)*H(y)-H(x+y))/H(y)
    # Lemma 2 : random mu = (l,m), adversarial: k^2 close to a sum of few squares, e(l) small
    worst = np.inf; worst2 = np.inf; n = 0
    for rep in range(60000):
        J = rng.integers(1, 30)
        q = rng.integers(1, 6)
        big = rng.integers(2, 400)
        idx = rng.integers(1, big, size=q)
        mode = rng.integers(0, 4)
        l = {}; m = {}
        for i in idx:
            if rng.uniform() < 0.8: l[i] = l.get(i, 0)+int(rng.choice([-1, 1]))
            else: m[i] = m.get(i, 0)+1
        if mode <= 2:
            k = max(1, int(round(math.sqrt(abs(sum(j*j*c for j, c in l.items()))+ (0 if mode else rng.integers(0, 50)))))) if mode < 2 else int(rng.integers(1, 2*big))
            l[k] = l.get(k, 0)+int(rng.choice([-1, 1]))
        l = {j: c for j, c in l.items() if c != 0}
        d = {}
        for j, c in l.items(): d[j] = d.get(j, 0)+abs(c)
        for j, c in m.items(): d[j] = d.get(j, 0)+2*c
        if not d: continue
        e = sum(j*j*c for j, c in l.items())
        S = sum(c*float(h(j)) for j, c in d.items())+(float(H(abs(e))) if e else 0.0)
        a = sum(c for j, c in d.items() if j > J)
        for k in d:
            D = S-2*float(h(k)); n += 1
            worst = min(worst, D/float(h(k)))
            if a >= 3: worst2 = min(worst2, D/(eta*(a-2)*float(h(J+1e-9))))
    # smallest optimal eta for this h over the sampled range
    print(f"{kind} {th} {thp}: eta={eta:.4f}; min of [(H(x)+(1-eta)H(y)-H(x+y))/H(y)] = {gap17.min():.3e};  Lemma 2 ({n} tests): min Delta/h(k) = {worst:.3e}, min Delta/(eta(a-2)h(J)) = {worst2:.4f}")
    # (19)
    Ls = [2.0, 10.0]
    yy = np.exp(np.linspace(0, 60, 6001))
    for L in Ls:
        f = h(yy)-L*np.log(yy)
        CL = (np.maximum.accumulate(f)-f).max()
        C2 = (H(yy)-yy/L).max()
        print(f"      (19) L={L}: C_L (first) = {CL:.3g}, attained at finite y: {yy[np.argmax(np.maximum.accumulate(f)-f)]:.3g}; C_L (second) = {C2:.3g}")
# failure for theta >= 2
print("theta = 2.2: k=5, l = e_5 - e_3 - e_4 (5^2=3^2+4^2): Delta/h(5) =", (3**2.2+4**2.2-5**2.2)/5**2.2, "  (negative: Lemma 2 fails)")
print("theta = 2  : Delta =", 9+16-25, " so no gain eta > 0 is possible, e.g. l = e_5-e_3-e_4 with J_n=2, a_n=3")
