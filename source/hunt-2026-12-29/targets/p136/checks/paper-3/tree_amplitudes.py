# Test program of the author of the paper p136-cubic-nls-flat-tori-all-small-data. Subject: Lemma 3.4 and the resonances of degree eight. Evidence, not a part of a proof.
# Tree amplitudes of i u_t = -Lap_G u + |u|^2 u on the set S=0: sum n = sum m, sum n(x)n = sum m(x)m.
# n_i = N e_i, m_j = N O e_j with O orthogonal, O 1 = 1; omega(p) = <G p,p>.  k = 3 (sextic), k = 4 (octic), k = 5.
import itertools, sys
import mpmath as mp
mp.mp.dps=40
def rnd(): return mp.mpf(mp.rand())*2-1
def gram(M):
    k=M.rows; Q=mp.matrix(k,k)
    for j in range(k):
        v=M[:,j]
        for i in range(j):
            c=sum(Q[a,i]*M[a,j] for a in range(k)); 
            for a in range(k): v[a]-=c*Q[a,i]
        nr=mp.sqrt(sum(v[a]**2 for a in range(k)))
        for a in range(k): Q[a,j]=v[a]/nr
    return Q
def randO(k):
    # orthogonal with O 1 = 1: basis with first vector 1/sqrt k
    M=mp.matrix(k,k)
    for a in range(k):
        M[a,0]=1
        for b in range(1,k): M[a,b]=rnd()
    Q=gram(M)
    R=mp.matrix(k-1,k-1)
    for a in range(k-1):
        for b in range(k-1): R[a,b]=rnd()
    R=gram(R); E=mp.eye(k)
    for a in range(k-1):
        for b in range(k-1): E[a+1,b+1]=R[a,b]
    return Q*E*Q.T
def amplitude(k,d,seed,indef=False):
    mp.mp.dps=40
    import random
    N=mp.matrix(d,k)
    for a in range(d):
        for b in range(k): N[a,b]=rnd()*3
    O=randO(k); M=N*O
    L=mp.matrix(d,d)
    for a in range(d):
        for b in range(d): L[a,b]=rnd()
    G=L.T*L+mp.eye(d)*mp.mpf('0.1')
    if indef:
        G=L+L.T
    n=[[N[a,i] for a in range(d)] for i in range(k)]; m=[[M[a,i] for a in range(d)] for i in range(k)]
    om=lambda p: sum(G[a,b]*p[a]*p[b] for a in range(d) for b in range(d))
    on=[om(p) for p in n]; omm=[om(p) for p in m]
    from functools import lru_cache
    full=(1<<k)-1
    def pE(A,B):
        p=[sum(n[i][a] for i in range(k) if A>>i&1)-sum(m[j][a] for j in range(k) if B>>j&1) for a in range(d)]
        return p, sum(on[i] for i in range(k) if A>>i&1)-sum(omm[j] for j in range(k) if B>>j&1)
    def subsets(X):
        s=X
        while True:
            yield s
            if s==0: break
            s=(s-1)&X
    @lru_cache(None)
    def vertex(A,B):
        # sum over (A1,B1),(A2,B2) type u, (A3,B3) type ubar; |A1|=|B1|+1 etc.
        tot=mp.mpf(0)
        for A1 in subsets(A):
            for B1 in subsets(B):
                if bin(A1).count('1')!=bin(B1).count('1')+1: continue
                RA=A&~A1; RB=B&~B1
                for A2 in subsets(RA):
                    for B2 in subsets(RB):
                        if bin(A2).count('1')!=bin(B2).count('1')+1: continue
                        A3=RA&~A2; B3=RB&~B2
                        if bin(B3).count('1')!=bin(A3).count('1')+1: continue
                        tot+=cur(A1,B1)*cur(A2,B2)*curbar(A3,B3)
        return tot
    @lru_cache(None)
    def cur(A,B):
        if bin(A).count('1')==1 and B==0: return mp.mpf(1)
        p,E=pE(A,B)
        return vertex(A,B)/(E-om(p))
    @lru_cache(None)
    def vertexbar(A,B):
        tot=mp.mpf(0)
        for A1 in subsets(A):
            for B1 in subsets(B):
                if bin(B1).count('1')!=bin(A1).count('1')+1: continue
                RA=A&~A1; RB=B&~B1
                for A2 in subsets(RA):
                    for B2 in subsets(RB):
                        if bin(B2).count('1')!=bin(A2).count('1')+1: continue
                        A3=RA&~A2; B3=RB&~B2
                        if bin(A3).count('1')!=bin(B3).count('1')+1: continue
                        tot+=curbar(A1,B1)*curbar(A2,B2)*cur(A3,B3)
        return tot
    @lru_cache(None)
    def curbar(A,B):
        if bin(B).count('1')==1 and A==0: return mp.mpf(1)
        p,E=pE(A,B)      # component of ubar with momentum p, energy E: ubar ~ e^{-iEt+ipx}, u ~ e^{iEt-ipx}: energy -E, momentum -p
        return vertexbar(A,B)/(-E-om(p))
    val=vertex(full,full&~(1<<(k-1)))
    # size of the terms for comparison
    chk=[sum(n[i][a] for i in range(k))-sum(m[i][a] for i in range(k)) for a in range(d)]
    return val, sum(on)-sum(omm)
for k,d in ((3,1),(3,2),(3,3),(4,1),(4,2),(4,3),(5,1),(5,2)):
    for tr in range(3):
        v,r=amplitude(k,d,tr)
        print('k=%d d=%d amplitude %s  (resonance defect %s)'%(k,d,mp.nstr(v,8),mp.nstr(r,3)))
