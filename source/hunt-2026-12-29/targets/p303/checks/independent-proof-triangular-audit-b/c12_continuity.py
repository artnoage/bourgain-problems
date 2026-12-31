import numpy as np
from c11_walk_general import run
rng = np.random.default_rng(5)
Cs = np.array([[-1,-2,-2],[-2,2,-1],[-2,-1,2]])/3
def herm():
    A = rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)); H = (A+A.conj().T)/2; return H/np.linalg.norm(H,2)
def expi(H):
    w, V = np.linalg.eigh(H); return (V*np.exp(1j*w))@V.conj().T
N = 1500
R0 = run([Cs], N)[(0,N)]
eps = [0.3, 0.1, 0.03, 0.01, 0.003, 0.001]
for trial in range(4):
    H = herm(); r = run([Cs@expi(e*H) for e in eps], N)
    print("direction", trial, " ||R(C)-R(C_*)|| :", "  ".join("eps=%g: %.4f" % (e, np.linalg.norm(r[(i,N)]-R0,2)) for i, e in enumerate(eps)),
          "| eigenvalues at eps=.01:", np.round(np.linalg.eigvalsh(r[(3,N)]),4))
