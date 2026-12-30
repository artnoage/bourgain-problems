"""Two exact consequences of Theorem A for every datum on the manifold (conservation laws and part 2):
   ||Q+f+Psi(f)||^2 = ||Q||^2 + ||g||^2   and   H(Q+f+Psi(f)) = (1/2) ||grad g||^2,   g = Omega f,  H(v) = 1/2 ||grad v||^2 - 1/4 ||v||_4^4."""
import sys, numpy as np
from radial import *
for src in sys.argv[1:]:
    D = np.load(src); G = Radial(float(D['R']), int(D['n'])); S = Soliton(G); polish(G, S)
    sq = G.sq; Q = S.Q.astype(complex)
    mass = lambda f: (G.wq * np.abs(f) ** 2).sum()
    def grad2(f): c = sq * f; a = G.T @ c.real + 1j * (G.T @ c.imag); return (G.k ** 2 * np.abs(a) ** 2).sum()
    H = lambda f: .5 * grad2(f) - .25 * (G.wq * np.abs(f) ** 4).sum()
    fr = lambda c: c / sq
    g1 = fr(D['U0g'][0]); f1 = g1 + fr(D['varpi'][0]); i0 = 0
    print(src, 'tau1', D['tau1'], 'L', D['L'], '||g_1||^2 = %.12f  ||grad g_1||^2 = %.12f  ||W g_1||^2 = %.10f  H(Q) = %.2e' % (mass(g1), grad2(g1), mass(f1), H(Q)))
    for e, ep in enumerate(D['eps']):
        full = ep * f1 + fr(D['zeta_r'][0][:, e] + D['w'][0][:, e]); lin = ep * f1
        dm = lambda h: mass(Q + h) - mass(Q); 
        print('  eps %.3f  mass excess / ||g||^2: full datum %.10f   linear datum Q+f %.6f   |  energy / (1/2 ||grad g||^2): full datum %.8f   linear datum %.5f' % (ep, dm(full) / ep ** 2, dm(lin) / ep ** 2, (H(Q + full) - H(Q)) / (.5 * ep ** 2 * grad2(g1)), (H(Q + lin) - H(Q)) / (.5 * ep ** 2 * grad2(g1))))
    B = (D['zeta_r'][0] + D['w'][0]) / D['eps'] ** 2; V = np.vander(D['eps'], len(D['eps']), increasing=True); P2 = np.linalg.solve(V, B.T).T[:, 0]
    print('  (Q, Re Psi_2): computed %.8f, predicted (||g||^2 - ||W g||^2)/2 = %.8f' % ((G.wq * S.Q * fr(P2).real).sum(), .5 * (mass(g1) - mass(f1))))
