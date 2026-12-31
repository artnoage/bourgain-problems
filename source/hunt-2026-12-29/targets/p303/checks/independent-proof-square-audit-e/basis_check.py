"""Finding 5: behaviour of F_3, F_4, F_5, F_6 and F_4' under a change F -> F g of the basis of U^perp (random data, exact identities tested in double precision) (audit e)"""
import numpy as np
rng = np.random.default_rng(1)
cr = lambda *s: rng.normal(size=s) + 1j * rng.normal(size=s)
herm = lambda A: (A + A.conj().T) / 2
def row(M): return [M[0,0].real, M[1,1].real, 2*M[0,1].real, -2*M[0,1].imag]
def minors(R):
    R = np.array(R); n = R.shape[1]
    return np.array([(-1)**j*np.linalg.det(np.delete(R, j, 1)) for j in range(n)])
def F5(K):
    d = lambda A,B: (A[0,0]*B[1,1]-A[0,1]*B[1,0]).real
    dk = [0, d(K[0],K[0]), d(K[0],K[1])+d(K[1],K[0]), d(K[0],K[2])+d(K[1],K[1])+d(K[2],K[0])]
    n = minors([row(K[k])+[-dk[k]] for k in range(4)])
    return n[0]*n[1]-n[2]**2-n[3]**2
def F6(G,K1,Gxf,P3):
    adj = lambda A: np.array([[A[1,1],-A[0,1]],[-A[1,0],A[0,0]]])
    P = Gxf.conj().T@adj(P3)@Gxf; Gi = np.linalg.inv(G); T = Gi@K1
    t0, t1 = np.trace(Gi@P), np.trace(Gi@P@T)
    return (t1**2-t0*t1*np.trace(T)+t0**2*np.linalg.det(T)).real
for _ in range(3):
    A = cr(4,2); G = A.conj().T@A
    K = [herm(cr(2,2)) for _ in range(4)]; X = herm(cr(2,2)); Gxf = cr(2,2); P3 = np.array([[0,1+2j],[1-2j,0]])
    g = cr(2,2); h = g.conj().T
    q = abs(np.linalg.det(g))
    f4p = lambda G,X: (np.trace(np.linalg.solve(G,X))**2-4*np.linalg.det(np.linalg.solve(G,X))).real
    f3 = lambda G,X: np.linalg.det(np.linalg.solve(G,X)).real
    print("F5 ratio/|det g|^10 = %.10f;  F6 ratio = %.10f;  F3 ratio = %.10f;  F4' ratio = %.10f;  X=cG: F4' = %.1e" % (
        F5([h@k@g for k in K])/F5(K)/q**10, F6(h@G@g,h@K[0]@g,Gxf@g,P3)/F6(G,K[0],Gxf,P3), f3(h@G@g,h@K[0]@g)/f3(G,K[0]), f4p(h@G@g,h@X@g)/f4p(G,X), f4p(G,0.7*G)))
