# All identities and inequalities of Sections 2-4 with the exact definitions, on random small trees, signs (exact expectation)
import numpy as np, sys, warnings
warnings.filterwarnings('ignore')
from trees import *
seed=int(sys.argv[1]) if len(sys.argv)>1 else 0
NT=int(sys.argv[2]) if len(sys.argv)>2 else 30
rng=np.random.default_rng(seed)

def th(t): t=np.clip(t,0,1); return 1-(10*t**3-15*t**4+6*t**5)
def th1(t): t=np.clip(t,0,1); return -30*t**2*(1-t)**2
class Trunc:
    def __init__(s,lam):
        s.lam=lam; s.C1=max(1+1.875/lam,1.875+5.7736/lam); s.a=np.exp(lam/2); s.b=np.exp(3*lam); s.LL=2*np.exp(2*lam)
    def chi(s,n):
        n=np.abs(np.asarray(n,float)); return th(np.log(np.maximum(n,1e-300))/s.lam-1)
    def phi(s,n): return n*s.chi(n)
    def p(s,n):
        q=np.abs(n); t=np.clip(q,s.a,s.b); l=s.lam
        P=s.C1/l*((t*np.log(t)-t-l/2*t)+s.a)
        return P+np.where(q>s.b,s.C1*2.5*(q-s.b),0)
    def dp(s,n):
        q=np.maximum(np.abs(n),1e-300); return np.sign(n)*s.C1/s.lam*(np.clip(np.log(q),s.lam/2,3*s.lam)-s.lam/2)
    def H(s,n):
        q=np.abs(n); return np.where(q<=s.LL,.5*q*q,s.LL*q-.5*s.LL**2)
    def dH(s,n): return np.clip(n,-s.LL,s.LL)
def eta(u):
    u=np.abs(u); w=np.clip(u-1,0,1); return 1-3*w**2+2*w**3
def psi(x,A):
    # int_0^x eta(t/A)dt
    u=np.abs(x)/A; w=np.clip(u-1,0,1); return np.sign(x)*A*(np.minimum(u,1)+w-w**3+.5*w**4)

worst={}
def rec(k,v):
    worst[k]=max(worst.get(k,-1e9),v)
for it in range(NT):
    depth=rng.integers(1,4); T0=random_tree(rng,depth,1,3,nroots=rng.integers(1,3),pstop=.2)
    if T0.N>45 or not T0.inner: continue
    W0=random_W(rng,T0,'mixed')
    n=int(rng.integers(2,6))
    y0=rng.normal(size=(T0.N,n))*(rng.random((T0.N,n))<.6)
    B0=basis(T0,W0)
    T,W,star=add_extra_leaves(T0,W0); B=basis(T,W)
    assert B.shape[1]==B0.shape[1]
    y=np.vstack([y0,np.zeros((T.N-T0.N,n))])
    P0,_=lhs(B0,y0); Pi,f=lhs(B,y)
    rec('1.2: |Pi-Pi0|',abs(Pi-P0))
    if Pi<1e-6: continue
    # transfer to leaves
    lv=T.leaves; BL=B[lv]
    rec('1.2: norm leaves = norm all', max(abs(np.max(np.abs(B@z))-np.max(np.abs(BL@z))) for z in rng.normal(size=(5,B.shape[1]))))
    # v by minimal norm
    V=cp.Variable((len(lv),n)); pr=cp.Problem(cp.Minimize(cp.sum(cp.norm(V,2,axis=1))),[BL.T@V==B.T@y]); pr.solve(solver=cp.CLARABEL,tol_gap_abs=1e-11,tol_gap_rel=1e-11,tol_feas=1e-11)
    v=V.value; fL=f[lv]
    rec('2.1 sum|v|-Pi',abs(np.sum(np.linalg.norm(v,axis=1))-Pi))
    rec('2.1 f.v=|v|',np.max(np.abs(np.sum(fL*v,1)-np.linalg.norm(v,axis=1))))
    S=signs(n); m=len(S)
    # mu_xi: minimal l1 representation (LP), odd in xi not needed
    Mu=np.zeros((m,len(lv))); nr=np.zeros(m)
    for k,s in enumerate(S):
        z=B.T@(y@s); K=len(lv)
        r=linprog(np.ones(2*K),A_eq=np.hstack([BL.T,-BL.T]),b_eq=z,bounds=(0,None),method='highs'); assert r.status==0
        Mu[k]=r.x[:K]-r.x[K:]; nr[k]=qnorm(B,y@s)[0]
        rec('mu: |sum|mu|-norm|',abs(np.sum(np.abs(Mu[k]))-nr[k]))
    M=np.mean(np.sum(np.abs(Mu),1)); rec('ratio Pi/M',Pi/M); rec('ratio Pi/(M sqrt n)',Pi/M/np.sqrt(n))
    TT=S@v.T-Mu                          # m x leaves
    pos={b:i for i,b in enumerate(lv)}
    N=np.zeros((m,T.N))
    for q in range(T.N): N[:,q]=TT[:,[pos[b] for b in T.L[q]]].sum(1)
    rec('L1: N(root)',np.max(np.abs(N[:,T.roots])))
    # (2.2)
    G=B@rng.normal(size=(B.shape[1],3))
    for q in T.inner:
        c=T.ch[q]
        rec('L1: additivity',np.max(np.abs(N[:,q]-N[:,c].sum(1))))
        rec('L1: (2.2)',np.max(np.abs(N[:,c]@(G[c]-G[q]))))
    k0=Pi/sum(len(T.L[q]) for q in range(T.N))*rng.choice([1,.1,1e-3]); Lq=np.array([len(T.L[q]) for q in range(T.N)])
    nu=np.mean(np.abs(N),0)+k0*Lq
    Sq={q:nu[T.ch[q]].sum() for q in T.inner}; beta={q:Sq[q]-nu[q] for q in T.inner}
    rec('2.3 -min beta',-min(beta.values())); rec('2.3 sum beta/(3 Pi)',sum(beta.values())/(3*max(Pi,M)))
    en=0
    for q in T.inner:
        c=T.ch[q]; a=f[c]-f[q]
        rec('2.4a', np.linalg.norm(nu[c]@a)-(2*beta[q]+2*k0*Lq[q]))
        en+=np.sum(nu[c]*np.sum(a*a,1))
        # rank bound used in 4.1
        rk=np.linalg.matrix_rank(a,tol=1e-6); rec('4.1 rank-dimW',rk-W[q].shape[1])
    rec('2.4b energy/(20 Pi)',en/(20*max(Pi,M)))
    nn=N/nu
    rec('E|n|',np.max(np.mean(np.abs(nn),0)))
    a_=np.linalg.norm(v,axis=1); mb=np.mean(np.abs(Mu),0)
    for lam in [.05,.2,.5,1,2,4]:
        tr=Trunc(lam)
        e4=np.mean(np.sum(np.abs(TT)*(np.abs(TT)>=np.exp(lam/2)*nu[lv]),1))
        rec('L4',e4-(7*M+16*np.exp(-lam/2)*Pi))
        LHS5a=0; tau=0; RB=0; c5=0; c5r=0
        F=tr.chi(nn)*N
        rec('F=nu phi(n)',np.max(np.abs(F-nu*tr.phi(nn))))
        sumtau=0
        for q in T.inner:
            c=T.ch[q]; hn=N[:,q]/Sq[q]
            x=nn[:,c]; yy=hn[:,None]
            Bp=tr.p(x)-tr.p(yy)-tr.dp(yy)*(x-yy); BH=tr.H(x)-tr.H(yy)-tr.dH(yy)*(x-yy)
            l1=np.sum(nu[c]*Bp,1)
            rec('3.4 identity',np.max(np.abs(l1-(np.sum(nu[c]*tr.p(x),1)-Sq[q]*tr.p(hn)))))
            LHS5a+=np.mean(l1)
            ta=F[:,q]-F[:,c].sum(1); sumtau+=np.mean(np.abs(ta))
            rec('L5b pointwise1',np.max(np.abs(Sq[q]*tr.phi(hn)-np.sum(nu[c]*tr.phi(x),1))-l1))
            rec('L5b pointwise2',np.max(np.abs(Sq[q]*tr.phi(hn)-nu[q]*tr.phi(nn[:,q]))-tr.C1/lam*np.abs(N[:,q])*np.log(Sq[q]/nu[q])))
            rec('3.5',np.mean(np.abs(N[:,q]))*np.log(Sq[q]/nu[q])-beta[q])
            c5+=np.mean(np.sum(nu[c]*(tr.phi(x)-tr.phi(yy))**2,1)); c5r+=np.mean(np.sum(nu[c]*BH,1))
            # cancellation in 4.5
            g=S@f.T; Gq=g[:,c]-g[:,[q]]
            lhs45=np.sum(Gq*F[:,c],1); rhs45=np.sum(Gq*(tr.chi(x)-tr.chi(yy))*N[:,c],1)
            rec('4.5 cancellation',np.max(np.abs(lhs45-rhs45)))
        sb=sum(beta.values())
        leafp=np.mean(np.sum(nu[lv]*tr.p(nn[:,lv]),1))
        rec('L5a explicit',LHS5a-(leafp+tr.C1/lam*sb))
        rec('L5b explicit',sumtau-(leafp+2*tr.C1/lam*sb))
        leafH=np.mean(np.sum(nu[lv]*tr.H(nn[:,lv]),1))
        rec('L5c B_H explicit',c5r-(leafH+.5*tr.LL**2*sb))
        rec('L5c phi^2/(2C1^2 or 8 B_H)',c5-max(2*max(1,tr.C1)**2,8)*c5r)
        # main identity 4.2
        for A in [.3,.6,1.0]:
            g=S@f.T; Z=psi(g,A)
            tot=np.mean(np.sum(Z[:,lv]*TT,1))
            I1=np.mean(np.sum(Z[:,lv]*(1-tr.chi(nn[:,lv]))*TT,1)); I2=I3=I4=0
            for q in T.inner:
                c=T.ch[q]; Gq=g[:,c]-g[:,[q]]
                Om=(np.abs(g[:,q])>A/2)|np.any(np.abs(Gq)>A/2,axis=1)
                ta=F[:,q]-F[:,c].sum(1)
                I2+=np.mean(Z[:,q]*ta)
                I3+=np.mean(Om*np.sum((Z[:,c]-Z[:,[q]])*F[:,c],1)); I4+=np.mean((~Om)*np.sum(Gq*F[:,c],1))
            rec('4.2 I1-I2+I3+I4',abs(tot-(I1-I2+I3+I4)))
            rec('4.2 Pi identity',abs(Pi-np.mean(np.sum(g[:,lv]*(S@v.T),1))))
print('seed',seed)
for k,v_ in worst.items(): print('  %-34s %.3e'%(k,v_))
