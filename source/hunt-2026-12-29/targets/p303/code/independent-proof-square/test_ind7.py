"""Sanity check of the Theorem: eigenvalues of R(C) for random Haar coins, R+1=(1/pi) int_0^pi N^*N ds, by adaptive quadrature (tolerance about 1e-3)."""
import sys; sys.path.insert(0,'.')
import numpy as np, time
from mnum import *
from scipy.stats import unitary_group
x7,w7=np.polynomial.legendre.leggauss(6)
def R(C,tol=3e-4):
    def f(s): N=np.linalg.inv(Mnum(C,s+1e-9j,tol=1e-6)); return N.conj().T@N
    def q(a,b): return sum(w*f((a+b)/2+(b-a)/2*x) for x,w in zip(x7,w7))*(b-a)/2
    st=[(a,b,q(a,b)) for a,b in zip(np.linspace(0,np.pi,9)[:-1],np.linspace(0,np.pi,9)[1:])]; tot=np.zeros((4,4),complex)
    while st:
        a,b,Q=st.pop(); m=(a+b)/2; Q1,Q2=q(a,m),q(m,b)
        if abs(Q1+Q2-Q).max()<tol or b-a<1e-4: tot+=Q1+Q2
        else: st+=[(a,m,Q1),(m,b,Q2)]
    return tot/np.pi-np.eye(4)
def gap(k):
    w=np.linalg.eigvalsh(R(unitary_group.rvs(4,random_state=1000+k))); return k,w,np.diff(w).min()
if __name__=='__main__':
    from multiprocessing import Pool
    T=time.time(); n=int(sys.argv[1])
    with Pool() as P: r=P.map(gap,range(n),chunksize=1)
    for k,w,g in r[:5]: print(k,w,'min gap %.2e'%g)
    g=np.sort([x[2] for x in r]); print('coins',n,'smallest gaps',g[:8],'median',np.median(g),'time %.0f'%(time.time()-T))
