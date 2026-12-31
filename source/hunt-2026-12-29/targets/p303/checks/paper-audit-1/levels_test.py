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
rng=np.random.default_rng(int(sys.argv[1])); n=int(sys.argv[2])
r=np.sort(rng.random((n,3)),1); d=rng.uniform(0,np.pi,n); f,J2,h=fJh(*r.T,d); ok=J2>0; r,d,f,h,J2=r[ok],d[ok],f[ok],h[ok],J2[ok]
z,u=real_levels(r,d); m=mind(z,u); print('points of O_3',len(r),' numbers of real levels',{int(a):int(b) for a,b in zip(*np.unique(u.sum(1),return_counts=True))})
def cc(r): return (r[:,0]*r[:,1]/r[:,2]+r[:,0]*r[:,2]/r[:,1]+r[:,1]*r[:,2]/r[:,0])/2
c=cc(r); near={'r_i=r_j':0,'T3':0,'K3':0,'other':0}; bad=[]
for i in np.where(m<2e-3)[0]:
    ddT=abs(d[i]-np.arccos(c[i])) if h[i]>0 and c[i]<=1 else 9; ddK=9
    if h[i]>0:
        k=kstar(r[i]); ddK=min(abs(abs(delta_of(s*k,r[i]))-d[i]) for s in (-1,1))
    key='r_i=r_j' if min(r[i,1]-r[i,0],r[i,2]-r[i,1])<.004 else 'T3' if ddT<.02 else 'K3' if ddK<.06 else 'other'
    near[key]+=1
    if key=='other': bad.append((m[i],*r[i],d[i],f[i],h[i],J2[i],ddT,ddK))
print('two real levels closer than 2e-3 at',sum(near.values()),'points; next to:',near)
for b in sorted(bad)[:8]: print('   ',np.array2string(np.array(b),precision=5,suppress_small=True))
t=np.where((c<1)&(h<-.05)&(np.minimum(r[:,1]-r[:,0],r[:,2]-r[:,1])>.02))[0]; dT=np.arccos(c[t]); _,J22,_=fJh(*r[t].T,dT); g=J22>1e-2
z,u=real_levels(r[t][g],dT[g]); print('f=0, h<-0.05, r_i-r_j>0.02:',g.sum(),'points; numbers of real levels',{int(a):int(b) for a,b in zip(*np.unique(u.sum(1),return_counts=True))},' smallest distance of two real levels %.4f'%mind(z,u).min(),
  ' largest distance of the two other roots %.1e'%np.abs(np.array([np.diff(a[~b])[0] if (~b).sum()==2 else 0 for a,b in zip(z,u)])).max())
t=np.where((c<1)&(h>.05))[0]; dT=np.arccos(c[t]); _,J22,_=fJh(*r[t].T,dT); g=J22>1e-2; z,u=real_levels(r[t][g],dT[g]); mm=mind(z,u)
print('f=0, h>0.05 (T_3):',g.sum(),'points; smallest distance of two real levels: median %.1e, 99%% %.1e'%(np.median(mm),np.quantile(mm,.99)))
