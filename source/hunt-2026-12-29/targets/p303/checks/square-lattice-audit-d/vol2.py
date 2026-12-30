"""V = 4 * int over the disc of the covolume of the fibre lattice, adaptive polar mesh graded at all critical levels and at 0.  auditor's code"""
import numpy as np
from vol import areav
from walk import *
def V2(q,cr,n=8,depth=22):
    x,w=np.polynomial.legendre.leggauss(n); x=(x+1)/2; w=w/2
    sing=[complex(c[0]) for c in cr if abs(c[0])<1.6]
    sing=[(abs(s),np.angle(s)) for s in sing]
    # r-breaks graded at 0
    rb=[0]+[2.0**-k for k in range(24,-1,-1)]
    cells=[]; stack=[]
    for i in range(len(rb)-1):
        m=8 if rb[i]>0 else 8
        for j in range(m): stack.append((rb[i],rb[i+1],-np.pi+2*np.pi*j/m,-np.pi+2*np.pi*(j+1)/m,0))
    while stack:
        r0,r1,t0,t1,k=stack.pop(); d=max(r1-r0,r1*(t1-t0)); ref=False
        if k<depth:
            for s,a in sing:
                da=0
                for sh in (-2*np.pi,0,2*np.pi):
                    pass
                tt=(a-(t0+t1)/2+np.pi)%(2*np.pi)-np.pi; dt=max(0,abs(tt)-(t1-t0)/2); dr=max(0,r0-s,s-r1)
                if np.hypot(dr,dt*max(s,r0))<0.75*d: ref=True; break
        if ref:
            rm=(r0+r1)/2; tm=(t0+t1)/2
            if r1-r0>2*r1*(t1-t0): stack+=[(r0,rm,t0,t1,k+1),(rm,r1,t0,t1,k+1)]
            elif r1*(t1-t0)>2*(r1-r0): stack+=[(r0,r1,t0,tm,k+1),(r0,r1,tm,t1,k+1)]
            else: stack+=[(r0,rm,t0,tm,k+1),(rm,r1,t0,tm,k+1),(r0,rm,tm,t1,k+1),(rm,r1,tm,t1,k+1)]
        else: cells.append((r0,r1,t0,t1))
    c=np.array(cells); R=(c[:,0,None]+(c[:,1]-c[:,0])[:,None]*x)[:,:,None]; Th=(c[:,2,None]+(c[:,3]-c[:,2])[:,None]*x)[:,None,:]
    W=((c[:,1]-c[:,0])*(c[:,3]-c[:,2]))[:,None,None]*w[None,:,None]*w[None,None,:]*R
    Z=(R*np.exp(1j*Th)).ravel(); W=np.broadcast_to(W,(len(c),n,n)).ravel(); tot=0
    for i in range(0,len(Z),200000):
        I,J=IJ(quartic(q,Z[i:i+200000])); tot+=(areav(I/12,J/432)*W[i:i+200000]).sum()
    return 4*tot,len(Z)
if __name__=='__main__':
    import pickle,time
    Q=pickle.load(open('q4ok.pkl','rb'))
    for r in Q[:4]:
        C=r['C']; t=time.time(); 
        for n,dep in ((6,16),(8,22),(10,26)): print(n,dep,V2(qarr(C),crit(C),n,dep),end=' ')
        print('Gram',r['V'],time.time()-t)
