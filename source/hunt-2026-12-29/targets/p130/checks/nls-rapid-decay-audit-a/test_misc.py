"""Test 9: (i) classes with |e(c)| > E have no small divisors; (ii) sign conventions for psi_j; (iii) the alternative proof of (9): N_k(t)."""
import numpy as np
rng = np.random.default_rng(1)
# (i) |l.omega| >= |e(l)| - 2 C0 |l|, |omega_j - j^2| <= 2 C0
C0 = 30.0; N = 4000; J = 12; K = 40
E = 2*C0*(K+2)+1
bad = 1e9; cnt = 0; near = 0
for t in range(200000):
    # low part of length exactly K (generic signs), high part e_b - e_a chosen such that |e| is close to the threshold E
    l = {}
    sg = 1 if t % 2 else rng.choice([-1, 1], K)
    for s_, j in zip(np.broadcast_to(sg, K), rng.integers(1, J+1, K)):
        l[int(j)] = l.get(int(j), 0)+int(s_)
    e0 = sum(j*j*c for j, c in l.items())
    a = int(rng.integers(J+1, 60)); b = int(np.ceil(np.sqrt(max(E-e0+a*a, (J+1)**2)))) + int(rng.integers(0, 2))
    if a == b or b <= J: continue
    l[a] = l.get(a, 0)-1; l[b] = l.get(b, 0)+1
    l = {j: c for j, c in l.items() if c}
    e = sum(j*j*c for j, c in l.items())
    if abs(e) <= E: continue
    # worst frequencies: omega_j = j^2 - sgn(e) sgn(l_j) 2 C0
    D = sum(c*(j*j-np.sign(e)*np.sign(c)*2*C0) for j, c in l.items())
    bad = min(bad, abs(D)); cnt += 1; near += abs(e) <= E+50
print(f"(i) {cnt} vectors with |e|>2C0(K+2)+1 ({near} of them within 50 of the threshold): "
      f"min |l.omega| over worst frequencies = {bad:.3f} (>= 1 expected)")
# (ii)
n = 4000; x = np.linspace(0, np.pi, n+1)[1:-1]; h = np.pi/n
from scipy.linalg import eigh_tridiagonal
for name, V in [("V=-L 1_(3pi/4,pi), L=400", -400.0*(x > 3*np.pi/4)), ("V = 0", 0*x), ("V = 0.03 sign(cos 7x)", .03*np.sign(np.cos(7*x)))]:
    w, U = eigh_tridiagonal(2/h**2+V, -np.ones(len(x)-1)/h**2, select='i', select_range=(0, 7))
    out = []
    for j in range(1, 9):
        u = U[:, j-1]*np.sign(U[0, j-1])/np.sqrt(h)
        out.append(round(float((u*np.sin(j*x)).sum()*h), 3))
    print("(ii)", name, ": int psi_j sin(jx) dx with psi_j'(0)>0, j=1..8:", out)
