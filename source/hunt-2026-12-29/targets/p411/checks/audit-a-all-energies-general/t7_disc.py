"""Test 7: (3.3) for real energies: distance of the two zeros zeta_+(e), zeta_-(e) of the cluster function at e=e_a in Sigma versus
N(e)-1+c_+-c_- mod Z+wZ (this is the square root of the discriminant in Lemma 4.1 (ii)), and their sum versus 2a(e)+c_++c_-."""
import numpy as np, mpmath as mp
from scipy.linalg import eigh_tridiagonal
from common import *
from t2_zeros import POT_C, modlat
from t3_labels import ids, constants, a_real
from t4_slopes import refine, cluster, OM

def two_zeros(pot,e,th,l=40,r=47):
    w=(mp.cos('0.4'),mp.sin('0.4')); u=(mp.cos('1.1'),mp.sin('1.1'))
    zs=[]
    for g0 in (th+mp.mpf('1e-12'),)+tuple(th+s*mp.mpf(10)**(-k) for k in (5,4,3) for s in (1,-1)):
        if len(zs)==2: break
        z=g0
        for it in range(80):
            F,Fz,Fe=cluster(pot,z,e,l,r,w,u)
            d=Fz/F-sum(1/(z-y) for y in zs)
            z=z-1/d
            if abs(1/d)<mp.mpf(10)**(-45): break
        if abs(z-th)<mp.mpf('0.004') and all(abs(z-y)>mp.mpf(10)**(-30) for y in zs): zs.append(z)
    return zs

for pot in (POT_A2,POT_B,POT_C):
    x=0.31830988618; R=700; n=np.arange(-R,R+1)
    ev,U=eigh_tridiagonal(pot.v(x+n*OMEGA),np.ones(2*R))
    cen=n[np.argmax(np.abs(U),axis=0)]
    sl=(pot.dv(x+n*OMEGA)[:,None]*U**2).sum(axis=0)
    ii=np.where(np.abs(cen)<=400)[0]; pick=ii[np.argsort(np.abs(sl[ii]))][:7]
    e0,emin,l0,c=constants(pot)
    print("==",pot.name,"c_+=%.9f c_-=%.9f"%(c[1].real,c[-1].real))
    es=[];zz=[];cs=[]
    for i in pick:
        n0=int(cen[i]); e,psi,g=refine(pot,mp.mpf(repr(x)),ev[i],n0,90)
        th=mp.mpf(repr(x))+n0*OM; th=th-mp.nint(th)
        zs=two_zeros(pot,e,th)
        if len(zs)==2 and max(abs(mp.im(z)) for z in zs)<1e-20: es.append(float(e)); zz.append([float(mp.re(z)) for z in zs]); cs.append((n0,float(g)))
    Nn=ids(pot,np.array(es),N=20_000_000,nph=8); A=a_real(pot,e0,np.array(es))
    for e,z,(n0,g),N_,a in zip(es,zz,cs,Nn,A):
        D=z[0]-z[1]
        r1=modlat(N_-1+(c[1]-c[-1]).real-D,130); r2=modlat(N_-1+(c[1]-c[-1]).real+D,130)
        S=modlat(z[0]+z[1]-2*a-(c[1]+c[-1]).real,260)
        print("  n_a=%5d e=%.8f g=%.5f  zeta1-zeta2=%.6e   defect of N(e)-1+c_+-c_- : %.1e (j=%d);  defect of the sum: %.1e (j=%d)"%(n0,e,g,D,min(r1[0],r2[0]),r1[1] if r1[0]<r2[0] else r2[1],S[0],S[1]),flush=True)
