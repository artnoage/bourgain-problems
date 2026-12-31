# Infinitesimal test of Lemma 8.6(b) (evidence; exact modulo a prime for a random matrix, hence a proof of the generic rank).
# The deformation of X_C in the direction Cdot changes the period to first order iff dp_C(Cdot) is not in the span of
# p_C and the three toric derivatives of p_C (infinitesimal Torelli for K3 surfaces).
# Expected: the space of all Cdot with dp_C(Cdot) in that span is the tangent space of the orbit of G = (C^*)^6, i.e. 6-dimensional.
import random, itertools
P = 2**61-1
def det(M):
    M=[r[:] for r in M]; n=len(M); d=1
    for i in range(n):
        p=next((r for r in range(i,n) if M[r][i]%P),None)
        if p is None: return 0
        if p!=i: M[i],M[p]=M[p],M[i]; d=-d
        d=d*M[i][i]%P; inv=pow(M[i][i],P-2,P)
        for r in range(i+1,n):
            f=M[r][i]*inv%P
            if f: M[r]=[(a-f*b)%P for a,b in zip(M[r],M[i])]
    return d%P
def rank(M):
    M=[r[:] for r in M]; rk=0; rows=len(M); cols=len(M[0])
    for c in range(cols):
        p=next((r for r in range(rk,rows) if M[r][c]%P),None)
        if p is None: continue
        M[rk],M[p]=M[p],M[rk]; inv=pow(M[rk][c],P-2,P); M[rk]=[a*inv%P for a in M[rk]]
        for r in range(rows):
            if r!=rk and M[r][c]%P:
                f=M[r][c]; M[r]=[(a-f*b)%P for a,b in zip(M[r],M[rk])]
        rk+=1
    return rk
subs=[S for n in range(5) for S in itertools.combinations(range(4),n)]
# characters e1=(1,0,1), e2=(-1,0,1), e3=(0,1,1), e4=(0,-1,1)
E=[(1,0,1),(-1,0,1),(0,1,1),(0,-1,1)]
def ch(S): return tuple(sum(E[i][k] for i in S) for k in range(3))
pts=sorted({ch(S) for S in subs})
def minor(C,S): return det([[C[i][j] for j in S] for i in S]) if S else 1
def coeffs(C):
    v={p:0 for p in pts}
    for S in subs: v[ch(S)]=(v[ch(S)]+(-1)**len(S)*minor(C,S))%P
    return [v[p] for p in pts]
def dcoeffs(C,i,j):            # derivative with respect to c_ij: p_C is affine linear in c_ij
    C1=[r[:] for r in C]; C1[i][j]=(C1[i][j]+1)%P
    return [(a-b)%P for a,b in zip(coeffs(C1),coeffs(C))]
random.seed(5)
for trial in range(3):
    C=[[random.randrange(P) for _ in range(4)] for _ in range(4)]
    c=coeffs(C); J=[dcoeffs(C,i,j) for i in range(4) for j in range(4)]
    tor=[c]+[[a*p[k]%P for a,p in zip(c,pts)] for k in range(3)]
    r1=rank(J); r2=rank(tor); r3=rank(J+tor)
    # dimension of {Cdot : dp(Cdot) in span(tor)} = 16 - (r3 - r2)
    print("lattice points",len(pts)," rank dp:",r1," rank of span(p, theta p):",r2," together:",r3," => kernel dimension",16-(r3-r2))
