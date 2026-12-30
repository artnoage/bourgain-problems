"""Test 9 (second derivation of Lemma 4.3 (d), estimate (D5)): at an eigenpair (e_a,psi_a), theta=x+n_a w, Lambda=[-l1,l2]:
F(theta,e) and F_z+g F_e are smaller than e^{|Lambda|L} by the factor ~ e^{-2 min(l1,l2) L}, whereas F_e is not small.  60+ digits; evidence only."""
import numpy as np, mpmath as mp
from scipy.linalg import eigh_tridiagonal
from common import *
from t2_zeros import POT_C
from t4_slopes import refine, cluster, OM
mp.mp.dps=110
for pot in (POT_A2,POT_B,POT_C):
    x=0.31830988618; R=700; n=np.arange(-R,R+1)
    ev,U=eigh_tridiagonal(pot.v(x+n*OMEGA),np.ones(2*R))
    cen=n[np.argmax(np.abs(U),axis=0)]
    ii=np.where(np.abs(cen)<=60)[0]
    sl=(pot.dv(x+n*OMEGA)[:,None]*U**2).sum(axis=0)
    o=ii[np.argsort(np.abs(sl[ii]))]
    w=(mp.cos('0.4'),mp.sin('0.4')); u=(mp.cos('1.1'),mp.sin('1.1'))
    print("==",pot.name)
    for i in (o[0],o[len(o)//2]):
        n0=int(cen[i]); r=refine(pot,mp.mpf(repr(x)),ev[i],n0,220); e,g=r[0],r[2]
        L=green_avg(pot,float(e)+1e-3j,0.0,nx=4096,nit=4000)[1]
        th=mp.mpf(repr(x))+n0*OM
        for l1,l2 in ((20,35),(40,40),(40,70),(80,80)):
            F,Fz,Fe=cluster(pot,th,e,l1,l2,w,u)
            S=(l1+l2+1)*L
            f=lambda t: float(mp.log(abs(t)))-S
            print("  n_a=%4d g=%+.4f L=%.3f l1=%2d l2=%2d: log|F|-|Lam|L=%7.1f, log|F_z+gF_e|-|Lam|L=%7.1f, log|F_e|-|Lam|L=%6.1f;  -2min(l)L=%7.1f"%(n0,float(g),L,l1,l2,f(F),f(Fz+g*Fe),f(Fe),-2*min(l1,l2)*L))
