"""Numerical experiment for the corner argument: start with a coin with r=8, move the periods (x_-,x_+) along a geodesic towards a point (y_-,y_+) with
(y_-,R_i^{-(k)})=0, (y_+,R_i^{+(j)})=0, all other pairings > 0.  Prediction: the path leaves U (fold) before the corner is reached."""
from ints_plus import *
from lemma81 import Gi as GIF
from gcross import expi
from scipy.optimize import linprog
from multiprocessing import Pool
import sys, time
GI=np.array([[float(x) for x in r] for r in GIF])        # basis order h1,h2,b2,R1..R4
B1=np.array([0,2,1,-.5,-.5,-.5,-.5])                     # (X,b1) in terms of the 7 values
basis=[]
for i in range(4):
    H=np.zeros((4,4),complex); H[i,i]=1; basis.append(H)
for i in range(4):
    for j in range(i+1,4):
        H=np.zeros((4,4),complex); H[i,j]=H[j,i]=1; basis.append(H); H=np.zeros((4,4),complex); H[i,j]=1j; H[j,i]=-1j; basis.append(H)
def mid(a,b): return np.exp(1j*(a+b)/2)
def ev(arg):
    """values (h1,h2,b2,R1..R4) for T_- and T_+, labels by continuity with ref=(midN,midG,p)"""
    C,ref=arg
    K=Coin2(C); P=Per(K); L=K.word()
    if L is None or len(L)!=8: return None
    N=[x for x in L if x[1]=='N']; Gp=[x for x in L if x[1]=='G']
    ps=[w for X,Y,w in K.complex_crit() if abs(w)<1]
    if len(ps)!=4 or len(N)!=2 or len(Gp)!=2: return None
    mN=[mid(*x[2]) for x in N]; mG=[mid(*x[2]) for x in Gp]
    if ref is not None:
        if abs(mN[0]-ref[0][0])+abs(mN[1]-ref[0][1])>abs(mN[1]-ref[0][0])+abs(mN[0]-ref[0][1]): N=N[::-1]; mN=mN[::-1]
        if abs(mG[0]-ref[1][0])+abs(mG[1]-ref[1][1])>abs(mG[1]-ref[1][0])+abs(mG[0]-ref[1][1]): Gp=Gp[::-1]; mG=mG[::-1]
        import itertools
        ps=list(min(itertools.permutations(ps),key=lambda q:sum(abs(a-b) for a,b in zip(q,ref[2]))))
    I=lambda w:P.I(w,segs=7,ng=16)
    IN=[I(w) for w in mN]; IG=[I(w) for w in mG]; IP=[I(w) for w in ps]; f=4*np.pi
    vm=[f*abs(IN[0].imag),f*abs(IN[1].imag),adint(P,*N[1][2],'v',tol=1e-9,ng=12)]+[f*abs((IN[0]-w).imag) for w in IP]
    vp=[f*abs(IG[0].real),f*abs(IG[1].real),adint(P,*Gp[1][2],'r',tol=1e-9,ng=12)]+[f*abs((IG[0]-w).real) for w in IP]
    return np.array(vm),np.array(vp),(mN,mG,ps),[(x[0],x[1],round(x[2][0],3),round(x[2][1],3)) for x in L]
def nrm(v): return v/np.sqrt(v@GI@v)
def delta(v):
    o={'h1':v[0],'h2':v[1],'b2':v[2],**{'R%d_1'%i:v[2+i] for i in range(1,5)}}; n=v[0]+v[1]
    rel,res,_,_=relation([2*(v[2]+n)+2*n,2*n,-4*v[0]]+[-x for x in v[3:]],scale=1e6)
    M,mb2,mu1=rel[:3]; return np.array([mu1,M-mu1,mb2]+rel[3:],float),res
def allS(): 
    E=np.eye(7); S={'h1':E[0],'h2':E[1],'b2':E[2],'b1':B1}
    for i in range(1,5): S['R%d_1'%i]=E[2+i]; S['R%d_2'%i]=E[0]+E[1]-E[2+i]
    return S
def target(d,facet):
    """point of the facet with maximal smallest slack"""
    S=allS(); names=[k for k in S if k!=facet]; A=np.array([S[k] for k in names]); dl=GI@d
    r=linprog(np.r_[np.zeros(7),-1],A_ub=np.hstack([-A,np.ones((len(A),1))]),b_ub=np.zeros(len(A)),A_eq=np.array([np.r_[dl,0],np.r_[S[facet],0],np.r_[A.sum(0),0]]),b_eq=[0,0,1],bounds=[(None,None)]*7+[(None,None)])
    return (r.x[:7],r.x[-1]) if r.status==0 else (None,-1)
if __name__=='__main__':
    seed=int(sys.argv[1]); rng=np.random.default_rng(seed)
    pool=Pool(8)
    while True:
        C=haar(rng); K=Coin2(C)
        if len(K.real_crit())!=8: continue
        e=ev((C,None))
        if e is None: continue
        dm,r1=delta(e[0]); dp,r2=delta(e[1])
        if abs(r1)>1e-3 or abs(r2)>1e-3 or abs(dm@GI@dm+2)>1e-9 or abs(dp@GI@dp+2)>1e-9: continue
        break
    ref=e[2]; print('seed',seed,'delta_-',dm,'delta_+',dp,'word',[x[0]+x[1] for x in e[3]]); print('|p_i|',np.round(np.abs(ref[2]),4))
    best=None
    for i in range(1,5):
        for k in (1,2):
            for j in (1,2):
                ym,s1=target(dm,'R%d_%d'%(i,k)); yp,s2=target(dp,'R%d_%d'%(i,j))
                if s1>1e-6 and s2>1e-6 and (best is None or min(s1,s2)>best[0]): best=(min(s1,s2),i,k,j,ym,yp)
    s,i,k,j,ym,yp=best; print('corner: pair p_%d, N_%d, G_%d; smallest slack %.3f'%(i,k,j,s))
    a0,b0=nrm(e[0]),nrm(e[1]); a1,b1=nrm(ym),nrm(yp); tau=0; step=0.05; S=allS()
    tg=lambda t:np.r_[nrm((1-t)*a0+t*a1),nrm((1-t)*b0+t*b1)]
    F=lambda e:np.r_[nrm(e[0]),nrm(e[1])]
    cur=e; J=None; t00=time.time()
    while tau<1 and step>1e-4 and time.time()-t00<1500:
        t=min(1,tau+step); goal=tg(t); X=C; ee=cur; ok=False
        for it in range(6):
            res=goal-F(ee); 
            if np.linalg.norm(res)<1e-6: ok=True; break
            h=1e-4; R=pool.map(ev,[(X@expi(H,h),ee[2]) for H in basis])
            if any(r is None for r in R): break
            J=np.array([(F(r)-F(ee))/h for r in R]).T
            dx=np.linalg.lstsq(J,res,rcond=1e-4)[0]
            if np.linalg.norm(dx)>0.5: break
            H=sum(x*B for x,B in zip(dx,basis)); X2=X@expi(H,1.0); e2=ev((X2,ee[2]))
            if e2 is None: break
            X,ee=X2,e2
        if ok:
            C,cur,tau=X,ee,t; step=min(step*1.5,0.08)
            pm=np.abs(cur[2][2]); q=int(np.argmax(pm)); ang=np.angle(cur[2][2][q])%(2*np.pi)
            ph=[x for x in cur[3] if x[2]<ang<x[3] or x[2]<ang+2*np.pi<x[3]]
            print('tau %.4f'%tau,'|p|',np.round(pm,5),'nearest to circle p_%d in phase'%(q+1),ph[0][1] if ph else None,'(x-,R)=%.4f (x+,R)=%.4f'%(S['R%d_%d'%(i,k)]@nrm(cur[0]),S['R%d_%d'%(i,j)]@nrm(cur[1])),'length of the arc N-G phases',[x[1]+':%.3f'%(x[3]-x[2]) for x in cur[3]],flush=True)
        else: step/=2
    print('stopped at tau=%.5f, step %.1e'%(tau,step))
