# Lemma 5.6(a): two REAL critical levels coincide only on T_3 (f=0, h>0), next to K_3 (two real critical points merge) or for r_i=r_j.
# levels = unimodular roots w of Disc_3(w)/w^3; a level is REAL if the double root x of q_w has |x|=1 (otherwise it belongs to a pair x, 1/conj(x)).
import numpy as np, sys
from flood import uni_roots,fJh
from follow import kstar,delta_of
def real_levels(r,d):
    z=uni_roots(*r.T,d); n=len(r); E=np.exp(1j*d)[:,None]; r0,r1,r2=[r[:,[i]] for i in range(3)]; w=z
    p2=-r1+0*w; p1=1-w*E; p0=w*E*r1                       # x al - w et ; q=(p2x^2+p1x+p0)^2+4wx(E r0 x-r2)(r0-E r2 x)
    q4=p2*p2; q3=2*p2*p1-4*w*E*r0*E*r2; q2=p1*p1+2*p2*p0+4*w*(E*r0*r0+E*r2*r2); q1=2*p1*p0-4*w*r0*r2; q0=p0*p0
    A=np.zeros((n,6,4,4),complex); A[...,[1,2,3],[0,1,2]]=1; A[...,:,3]=-np.stack([q0,q1,q2,q3],-1)/q4[...,None]
    x=np.linalg.eigvals(A); D=np.abs(x[...,:,None]-x[...,None,:]); D[...,range(4),range(4)]=9; k=D.reshape(n,6,16).argmin(-1); i,j=k//4,k%4
    xd=(np.take_along_axis(x,i[...,None],-1)+np.take_along_axis(x,j[...,None],-1))[...,0]/2
    return z,(np.abs(np.abs(z)-1)<1e-6)&(np.abs(np.abs(xd)-1)<1e-3)
def mind(z,u):
    D=np.abs(z[:,:,None]-z[:,None,:]); D[:,range(6),range(6)]=9; D[~(u[:,:,None]&u[:,None,:])]=9; return D.reshape(len(z),-1).min(1)
def cc(r): return (r[:,0]*r[:,1]/r[:,2]+r[:,0]*r[:,2]/r[:,1]+r[:,1]*r[:,2]/r[:,0])/2
