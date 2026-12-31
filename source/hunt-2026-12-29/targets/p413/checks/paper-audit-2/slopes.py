# Density of the slopes b_a = 2 E_a'(y0) of the one-particle eigenvalue branches at a crossing phase (Lemmas 6.2, 6.3).
# fraction of a in [-N,N] with |b_a-b| <= e^{-j} lam, maximized over b, and for b=0
import numpy as np, scipy.linalg as la
om=(np.sqrt(5)-1)/2; phi=0.137; y0=(0.5-phi)/2
for lam in (3.,6.,20.):
    for N in (500,4000):
        n=np.arange(-N,N+1); d=lam*np.cos(2*np.pi*(y0+n*om)); dp=-2*np.pi*lam*np.sin(2*np.pi*(y0+n*om))
        w,U=la.eigh_tridiagonal(d,np.ones(2*N))
        b=np.sort(2*(U**2).T@dp)
        out=[]
        for j in range(0,9):
            s=np.exp(-j)*lam
            k=np.searchsorted(b,b+2*s,side='right')-np.arange(len(b))   # max number in an interval of length 2s
            out.append((j,k.max()/len(b),np.mean(np.abs(b)<=s)))
        print(f"lam={lam:g} N={N}: j: max_b fraction / fraction near b=0: "+"  ".join(f"{j}: {p:.4f}/{q:.4f}" for j,p,q in out),flush=True)
