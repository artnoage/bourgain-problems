# Conditional probability of |S^0(x)|<=kappa for x=y-3..y+2, given the past (psi_i(y-4),psi_i(y-3)), V_{y-3..y+1} uniform on [0,W].
# Sequential importance sampling: at every step the admissible set of V is {|V^2 S0(x+1)+beta V+beta'|<=kappa} (union of <=2 intervals), computed exactly.
import numpy as np
def adm(q2,q1,q0,kap,W):
    # intervals of V in [0,W] with |q2 V^2+q1 V+q0|<=kap, vectorised; returns arrays lo1,hi1,lo2,hi2 (empty -> length 0)
    # breakpoints: roots of q=+kap and q=-kap
    M=len(q0); pts=np.zeros((M,6)); pts[:,0]=0; pts[:,5]=W
    def roots(c0):
        r=np.full((M,2),0.0)
        lin=np.abs(q2)<1e-300
        with np.errstate(all='ignore'):
            D=q1**2-4*q2*c0; sD=np.sqrt(np.maximum(D,0)); 
            qq=-0.5*(q1+np.where(q1>=0,1,-1)*sD)
            r1=np.where(np.abs(q2)>0,qq/np.where(q2==0,1,q2),np.nan); r2=np.where(np.abs(qq)>0,c0/np.where(qq==0,1,qq),0.0)
        r1=np.where((D<0)|~np.isfinite(r1),0.0,r1); r2=np.where((D<0)|~np.isfinite(r2),0.0,r2)
        return np.clip(r1,0,W),np.clip(r2,0,W)
    a,b=roots(q0-kap); c,d=roots(q0+kap)
    pts[:,1]=a;pts[:,2]=b;pts[:,3]=c;pts[:,4]=d
    pts.sort(axis=1)
    mid=0.5*(pts[:,1:]+pts[:,:-1]); ln=pts[:,1:]-pts[:,:-1]
    ok=np.abs(q2[:,None]*mid**2+q1[:,None]*mid+q0[:,None])<=kap
    return pts,ln*ok
def prob(l,E,a,b,kap,W,M,rng,steps=5):
    m=len(l); l=np.array(l,float); E=np.array(E,float)
    pm=np.tile(np.array(a,float),(M,1)); p=np.tile(np.array(b,float),(M,1))   # psi(x), psi(x+1)
    w=np.ones(M)
    S0=(l*p**2).sum(1)
    w*= (np.abs(S0)<=kap)
    for s in range(steps):
        S0=(l*p**2).sum(1); S1=(l*E*p**2).sum(1); S2=(l*E**2*p**2).sum(1)
        C0=(l*pm*p).sum(1); C1=(l*E*pm*p).sum(1); Sm=(l*pm**2).sum(1)
        q2=S0; q1=2*(C0-S1); q0=S2-2*C1+Sm
        pts,ln=adm(q2,q1,q0,kap,W); tot=ln.sum(1)
        u=rng.random(M)*tot; cs=np.cumsum(ln,axis=1); j=(u[:,None]>cs).sum(1); j=np.minimum(j,4)
        prev=np.where(j>0,cs[np.arange(M),np.maximum(j-1,0)],0)
        V=pts[np.arange(M),j]+(u-prev)
        w*=tot/W
        pn=(E-V[:,None])*p-pm; pm,p=p,pn
        alive=w>0
        if not alive.any(): return 0.0,0.0
    return w.mean(), w.std()/np.sqrt(M)
def example(W,v1,v2):
    # past of the Remark: sites 0 (even, v1), 1 (odd, v2)
    s=(v1+v2)/2; d=np.sqrt(((v1-v2)/2)**2+4); E1,E2=s+d,s-d
    U=np.linalg.eigh(np.array([[v1,2],[2,v2]]))
    w,Q=U; # columns
    E=[w[0],w[1],v1,v2]; a=[Q[0,0],Q[0,1],1,0]; b=[Q[1,0],Q[1,1],0,1]
    return [1,1,-1,-1],E,a,b
if __name__=='__main__':
    rng=np.random.default_rng(5)
    W=2.0
    print('W=%g. Remark example as past, p(kappa) over one group of six sites; proved bound: const*kappa^(1/5)'%W)
    for (v1,v2) in [(0.5,1.5),(0.9,1.1),(0.0,2.0)]:
        l,E,a,b=example(W,v1,v2)
        out=[]
        for kap in [1e-2,1e-3,1e-4,1e-5,1e-6,1e-7,1e-8]:
            p,e=prob(l,E,a,b,kap,W,2000000,rng)
            out.append((kap,p,e))
        print(' v=(%g,%g): '%(v1,v2)+', '.join('%.0e: %.3e(+-%.0e)'%o for o in out))
        k=[o for o in out]; print('    local exponents:',['%.2f'%(np.log(k[i][1]/k[i+1][1])/np.log(k[i][0]/k[i+1][0])) for i in range(len(k)-1)])
