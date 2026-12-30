import numpy as np
P,s=27,4
# ----- discrete lemmas 3.2, 3.3
W=np.exp(2j*np.pi*np.outer(np.arange(P),np.arange(P))/P)       # W[r,j]=e(rj/P)
absr=np.minimum(np.arange(P),P-np.arange(P)); low=absr<=s; dbl=np.zeros(P,bool); dbl[(2*np.arange(-s,s+1))%P]=True
cache={}
def transport(J):
    J=tuple(sorted(J))
    if J in cache: return cache[J]
    assert len(J)<=2*s
    free=[g for g in range(P)][:2*s-len(J)]; z=np.array([j/P for j in J]+[(g+1/3)/P for g in free]); x=np.arange(P)/P
    B0=np.prod(2*np.sin(np.pi*(x[:,None]-z)),axis=1); B1=np.prod(2*np.sin(2*np.pi*(x[:,None]-z)),axis=1)
    B0/=np.abs(B0).max(); B1/=np.abs(B1).max(); B0[list(J)]=0; B1[list(J)]=0
    Jc=[j for j in range(P) if j not in J]
    # unknown real A0,A1 on J^c with spectral conditions;   minimum-norm right inverse
    rows=[np.concatenate([np.diag(B0)[Jc][:,Jc],np.diag(B1)[Jc][:,Jc]],axis=1)]
    c0=np.conj(W[low][:,Jc]); c1=np.conj(W[dbl][:,Jc]); O0=np.zeros_like(c1); O1=np.zeros_like(c0)
    con=np.concatenate([np.concatenate([c0,O1],axis=1),np.concatenate([O0,c1],axis=1)]); con=np.concatenate([con.real,con.imag])
    M=np.concatenate(rows+[con]); pin=np.linalg.pinv(M,rcond=1e-11)[:,:len(Jc)]
    A=np.zeros((2,P,P)); 
    for k in (0,1): A[k][np.ix_(Jc,Jc)]=pin[k*len(Jc):(k+1)*len(Jc)]
    # Lemma 3.3
    a2=B0**2/np.mean(B0**2); lo2=absr<=2*s
    C=np.conj(W[lo2][:,Jc])/P; rhs=(np.arange(P)[lo2]==0).astype(float); al=np.zeros(P); al[Jc]=np.linalg.lstsq(np.concatenate([C.real,C.imag]),np.concatenate([rhs,0*rhs]),rcond=None)[0]
    cache[J]=(B0,B1,A,al,a2); return cache[J]
