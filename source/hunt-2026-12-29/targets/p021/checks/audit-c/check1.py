# Check of the expansion f = sum_i e_i (f_i o beta) and the boundary formula for f_i  (Section 4, reduction)
import numpy as np
rng=np.random.default_rng(1)
N=4096
t=np.arange(N)/N*2*np.pi
z=np.exp(1j*t)
def blaschke(a,z):
    r=np.ones_like(z)
    for x in a: r=r*(z-x)/(1-np.conj(x)*z)
    return r
def tm_basis(a,z):
    # Takenaka-Malmquist basis of K_beta
    out=[];pre=np.ones_like(z)
    for x in a:
        out.append(pre*np.sqrt(1-abs(x)**2)/(1-np.conj(x)*z))
        pre=pre*(z-x)/(1-np.conj(x)*z)
    return out
from numpy.polynomial import polynomial as Po
def preimages(a,zeta):
    # solve prod (w-a)=zeta prod(1-conj(a) w)
    num=np.array([1.0+0j]);den=np.array([1.0+0j])
    for x in a:
        num=Po.polymul(num,np.array([-x,1.0]))
        den=Po.polymul(den,np.array([1.0,-np.conj(x)]))
    L=max(len(num),len(den))
    num=np.pad(num,(0,L-len(num)));den=np.pad(den,(0,L-len(den)))
    return Po.polyroots(num-zeta*den)
for trial in range(3):
    n=[2,3,4][trial]
    a=rng.uniform(0,0.7,n)*np.exp(1j*rng.uniform(0,2*np.pi,n))
    if trial==1: a[1]=a[0]   # double zero
    c=rng.normal(size=12)+1j*rng.normal(size=12)
    f=lambda w: Po.polyval(w,c)
    M=512
    zeta=np.exp(2j*np.pi*np.arange(M)/M)
    fi=np.zeros((n,M),complex)
    maxdev=0
    for m in range(M):
        w=preimages(a,zeta[m])
        maxdev=max(maxdev,np.max(np.abs(np.abs(w)-1)))
        dbeta=sum((1-abs(x)**2)/abs(w-x)**2 for x in a)   # |beta'| on T
        E=tm_basis(a,w)
        for i in range(n):
            fi[i,m]=np.sum(f(w)*np.conj(E[i])/dbeta)
    # analyticity: negative Fourier coefficients of f_i
    F=np.fft.fft(fi,axis=1)/M
    neg=np.max(np.abs(F[:,M//2:]))
    # reconstruct f on the grid from Fourier coefficients of f_i
    be=blaschke(a,z);E=tm_basis(a,z)
    rec=sum(E[i]*Po.polyval(be,F[i,:M//2]) for i in range(n))
    err=np.max(np.abs(rec-f(z)))
    print("degree",n,"| |w|-1 |<=",maxdev," neg. Fourier coeff of f_i:",neg," max|f-sum e_i f_i(beta)|:",err,
          " sup|f_i|/sup|f| =",np.max(np.abs(fi))/np.max(np.abs(f(z))))
