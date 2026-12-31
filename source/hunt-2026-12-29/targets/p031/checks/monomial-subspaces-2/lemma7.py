# Lemma 7 inside H_k: A = {0..k} minus residue classes minus a sparse set; coordinates X of Lemma 6 (q=1).
# All norms are norms of matrices between l_oo spaces (coordinates X), i.e. norms in H_k up to the constants of Lemma 6.
import numpy as np, math
from lcb import *
def frame(k,q,a):
    N,starts,isg,iot,good=blocks(k,q,a)
    U,B,eta,m=build(starts,isg)
    w=np.concatenate([[math.sqrt(2/mm)]*mm for mm in m])     # sqrt(2/m)
    # X = diag(1/w) U beta ; beta = U^T diag(w) X
    F=U/w[:,None]; S=U.T*w[None,:]
    return F,S,a+q*np.arange(N)
def on(M): return np.abs(M).sum(axis=1).max()
def test(k,classes,Zs,cap,rng,label):
    F,S,_=frame(k,1,0); N=k+1
    inB=np.zeros(N,dtype=bool); parts=[]
    for (q,a) in classes:
        D=np.arange(a,N,q); new=D[~inB[D]]
        parts.append(('class',q,a,D,new)); inB[D]=True
    Z=np.array([z for z in Zs if not inB[z]],dtype=int); inB[Z]=True
    B=np.where(inB)[0]; m=len(B)
    PBx=F[:,B]@S[B,:]                      # P_B in the coordinates X
    PAx=np.eye(N)-PBx
    # T: l_oo^m -> E_B, disjoint residue classes (moduli such that they are disjoint) + sparse set
    Ts=[];Tis=[]
    for typ,q,a,D,new in parts:
        assert len(new)==len(D), "use disjoint classes in this test"
        Fq,Sq,_=frame(k,q,a)
        Ts.append(F[:,D]@Sq); Tis.append(Fq@S[D,:])
    if len(Z): Ts.append(F[:,Z]); Tis.append(S[Z,:])
    T=np.hstack(Ts); Ti=np.vstack(Tis)
    # greedy sigma
    W=np.abs(PBx); sig=None
    for tr in range(30):
        acc=np.zeros(N); s=[]
        for g in rng.permutation(N):
            if len(s)==m: break
            if (acc+W[:,g]).max()<=cap: s.append(g); acc+=W[:,g]
        if len(s)==m: sig=sorted(s); break
    if sig is None: print(label,k,"no sigma, dim B =",m,"of",N); return
    I=np.eye(N); R=np.zeros((N,N)); R[sig,sig]=1
    v=R@PAx; q=np.zeros((N,N)); q[sig,:]=np.linalg.solve(v[np.ix_(sig,sig)],v[sig,:])
    p=PBx@(I-q); J=np.zeros((m,N)); J[np.arange(m),sig]=1
    ss=set(sig); rest=[g for g in range(N) if g not in ss]
    Phi=((I-R)@(T@J@q+(I-p-q))@PAx)[rest,:]
    Emb=np.zeros((N,len(rest))); Emb[rest,np.arange(len(rest))]=1
    Psi=PAx@((J.T@Ti@p)+(I-p-q))@(I-q)@Emb
    err=max(np.abs(Phi@Psi-np.eye(len(rest))).max(),np.abs(Psi@Phi-PAx).max())
    print(f"{label:34s} k={k:5d} |A|={N-m:5d} |B|={m:4d}  |P_A|_X={on(PAx):6.2f} |T|={on(T):6.2f} |T^-1|={on(Ti):6.2f}  |P_B on sigma|={on(PBx[:,sig]):5.2f}  |Phi|={on(Phi):7.2f} |Phi^-1|={on(Psi):7.2f}  err={err:.0e}",flush=True)
rng=np.random.default_rng(3)
for k in (400,900,1600,2500,3600):
    test(k,[(40,3)],[],0.8,rng,"A = N minus (3+40Z)")
for k in (400,900,1600,2500,3600):
    test(k,[(40,3),(80,11)],[j*j for j in range(0,int(math.sqrt(k))+1) if j%3==0],0.8,rng,"minus 3+40Z, 11+80Z, (3j)^2") if k>=900 else None
