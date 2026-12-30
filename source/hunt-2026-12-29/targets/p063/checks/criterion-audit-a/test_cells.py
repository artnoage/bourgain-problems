import numpy as np
from families import Map
rng = np.random.default_rng(3)
for sign in '-+':
    s = Map(3, 2, 3, sign, 1); M, L = s.M, s.L; be = np.zeros(L, int)
    for a, b, k in zip(s.a, s.b, s.be): be[a:b] = k
    y = np.arange(L); v = (np.floor(3*y/L).astype(int)**2 % 3)*(L//3)+(np.floor(3*((s.q2*y/L) % 1)+1e-12).astype(int)**2 % 3); assert (v == be).all()
    f, g, h = [rng.normal(size=M)+1j*rng.normal(size=M) for _ in range(3)]
    T = np.array([sum(f[(x+yy+be[yy]) % M]*g[(x+yy) % M] for yy in range(L)) for x in range(M)])/L
    assert np.allclose(T, s.T(f, g))
    lam = (T*np.conj(h)).sum(); assert np.allclose(lam, (f*np.conj(s.adj(g, h, 1))).sum()) and np.allclose(lam, (g*np.conj(s.adj(f, h, 2))).sum())
    S = (rng.random(M) < .4).astype(np.uint8); z0, z1 = -L-5, L+5
    for sh in (0, 3, -4):
        nv = np.array([sum(1 for yy in range(L) if 0 <= yy-z+sh < L and S[(be[yy]+z) % M] and S[be[yy-z+sh] % M]) for z in range(z0, z1)])/L
        assert np.allclose(nv, s.m(S, sh, z0, z1))
    # identity of Section 2.2 with the fast code: sum_z g (m(z,0)-m(z,s)) = Lambda(1_S,g,h), h(x)=1_{E(S)}(-x)-1_{E(S)}(s-x)  (support of g in the window)
    sh = 4; u = np.zeros(M); u[:L] = S[be % M]; x = np.arange(M); hh = u[(-x) % M]-u[(sh-x) % M]; gg = np.zeros(M, complex); w = np.arange(z0, z1); gg[w % M] = 0
    val = rng.normal(size=z1-z0); np.add.at(gg, w % M, val); lhs = (val*(s.m(S, 0, z0, z1)-s.m(S, sh, z0, z1))).sum()/L; rhs = (s.T(S.astype(complex), gg)*hh).sum()/L
    print(sign, "ok; Section 2.2 identity (cyclic group, no wrap if P is large):", lhs, rhs.real)
