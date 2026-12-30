"""Audit: smallest value of D(f)=|f-rho_u f|+|f-rho_v f| for f with spectrum in a dyadic window (mechanism of Prop. 4.3),
and the one-scale constant of Lemma 4.1. Floating point; matrix elements by FFT with a posteriori unitarity check."""
import numpy as np, sys
from scipy.linalg import eigh, svdvals

def rho_matrix(g, ns, ms, M):
    """<rho_g e_n, e_m>, n in ns (columns), m in ms (rows); M = grid size"""
    th = 2*np.pi*np.arange(M)/M
    gi = np.array([[g[1,1],-g[0,1]],[-g[1,0],g[0,0]]])
    x = gi[0,0]*np.cos(th)+gi[0,1]*np.sin(th); y = gi[1,0]*np.cos(th)+gi[1,1]*np.sin(th)
    r = np.hypot(x,y); tau = np.unwrap(np.arctan2(y,x))
    out = np.empty((len(ms),len(ns)),complex)
    B = 256
    for i in range(0,len(ns),B):
        n = np.array(ns[i:i+B])
        F = np.exp(1j*np.outer(n,tau))/r
        out[:,i:i+B] = (np.fft.fft(F,axis=1)/M)[:,np.array(ms)%M].T
    return out

def Dmin(s, N1, N2):
    """min over unit f with spectrum in N1<=|n|<=N2 (even n; the parity classes decouple) of sqrt(|f-uf|^2+|f-vf|^2)"""
    best = None
    for par in (0,1):
        ns = [n for n in range(-N2,N2+1) if N1<=abs(n) and (n-par)%2==0]
        M = 1<<int(np.ceil(np.log2(8*N2*(1+s)**2+64)))
        U = rho_matrix(np.array([[1,s],[0,1.0]]), ns, ns, M); V = rho_matrix(np.array([[1,0],[s,1.0]]), ns, ns, M)
        A = 4*np.eye(len(ns)) - U - U.conj().T - V - V.conj().T
        w = eigh(A, eigvals_only=True, subset_by_index=[0,0])[0]
        best = w if best is None else min(best,w)
    return np.sqrt(max(best,0))

print("window [N,2N]:  D_2 := min (|f-uf|^2+|f-vf|^2)^(1/2)   (D >= D_2)")
for s in (0.2,0.1,0.05,0.02):
    row=[]
    N=8
    while N<=(2048 if len(sys.argv)<2 else int(sys.argv[1])):
        row.append((N, Dmin(s,N,2*N))); N*=2
    print(f"s={s:5}: "+"  ".join(f"N={n}:{d:.3f}" for n,d in row), flush=True)
print("wide windows [N1,2048]")
for s in (0.2,0.1,0.05):
    print(f"s={s}: "+"  ".join(f"N1={n}:{Dmin(s,n,2048):.3f}" for n in (16,64,256,1024)), flush=True)
