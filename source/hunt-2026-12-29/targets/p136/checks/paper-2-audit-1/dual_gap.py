# Second derivation of Lemma 5.1 by duality, tested in exact rational arithmetic.
# Claim: every Q in V_2 is a combination of the permanent harmonics with explicit coefficients
#   L^1_j : B_j ;  L^2_j : A_j - B_j ;  L^3_j : backward recursion ;  S^1_m, S^0_m ;
# the rest is transported from cell to cell by elements of span(tau_j K_0).
from fractions import Fraction as Fr
import random, sys
random.seed(7)
WEAK={9,11,19,21,23}; SW={33,39}
def vec(d): return {k:Fr(v) for k,v in d.items()}
AL={24:-1,25:2,27:-2,28:1}; BE={4:-1,5:2,7:-2,8:1}; GA={37:-1,38:2,40:-2,41:1}; ZE={14:1,15:-2,17:2,18:-1}
L1={2:-1,8:1,14:1,24:-1,38:-1,42:1}; L2={35:1,37:-1,68:-1,76:1,81:1,87:-1}; L3={0:1,14:-1,15:-1,36:1,59:1,66:-1}
S0={0:1,3:-1,20:-1,29:1,33:1,39:-1}; S1={24:1,27:-1,28:-1,33:1,37:1,39:-1}
def sh(d,j): return {k+44*j:Fr(v) for k,v in d.items()}
def dot(a,b): 
    if len(a)>len(b): a,b=b,a
    return sum((v*b[k] for k,v in a.items() if k in b),Fr(0))
def add(a,b,c=Fr(1)):
    r=dict(a)
    for k,v in b.items():
        r[k]=r.get(k,Fr(0))+c*v
        if r[k]==0: del r[k]
    return r
def solve(M,rhs):
    n=len(M); A=[row[:]+[r] for row,r in zip(M,rhs)]
    for c in range(n):
        p=next(i for i in range(c,n) if A[i][c]!=0); A[c],A[p]=A[p],A[c]
        iv=1/A[c][c]; A[c]=[x*iv for x in A[c]]
        for i in range(n):
            if i!=c and A[i][c]!=0:
                f=A[i][c]; A[i]=[x-f*y for x,y in zip(A[i],A[c])]
    return [A[i][n] for i in range(n)]
def project_out(Q,B):
    G=[[dot(a,b) for b in B] for a in B]; c=solve(G,[dot(a,Q) for a in B])
    for x,b in zip(c,B): Q=add(Q,b,-x)
    return Q
def test(m):
    modes=[44*j+n for j in range(m+1) for n in range(44) if n not in SW]+[44*m+33,44*m+39]
    one_r=[{44*j+n:Fr(1) for n in range(44) if n not in SW and n not in WEAK} for j in range(m+1)]
    one_w=[{44*j+n:Fr(1) for n in WEAK} for j in range(m+1)]
    one_s={44*m+33:Fr(1),44*m+39:Fr(1)}
    odd={n:Fr(1) for n in modes if n%2}; nn={n:Fr(n) for n in modes if n}; n2={n:Fr(n*n) for n in modes if n}
    N=one_r+one_w+[one_s,odd,nn,n2]
    def v(z,y):
        y=list(y)+[Fr(0)]; r={}
        for j in range(m+1):
            a=y[j+1]-y[j]; b=y[j+1]+y[j]-Fr(1,2**j)*z
            for P,c in ((AL,a),(BE,b),(GA,y[j+1]),(ZE,Fr(1,2**j)*z)): r=add(r,sh(P,j),c)
        return r
    V1=[v(Fr(1),[Fr(0)]*(m+1))]+[v(Fr(0),[Fr(int(i==l)) for i in range(m+1)]) for l in range(m+1)]
    Q={n:Fr(random.randint(-9,9)) for n in modes}
    Q=project_out(Q,N+V1)
    assert all(dot(Q,b)==0 for b in N+V1)
    A=[dot(Q,sh(AL,j)) for j in range(m+1)]; B=[dot(Q,sh(BE,j)) for j in range(m+1)]
    G=[dot(Q,sh(GA,j)) for j in range(m+1)]; Z=[dot(Q,sh(ZE,j)) for j in range(m+1)]
    # solvability conditions = orthogonality to V_1
    assert A[0]==B[0]
    assert all(A[i-1]-A[i]+B[i-1]+B[i]+G[i-1]==0 for i in range(1,m+1))
    lam3=[Fr(0)]*(m+2)
    for j in range(m,-1,-1): lam3[j]=(lam3[j+1]-(Z[j]-B[j]))/2
    assert lam3[0]==0
    R=dict(Q); coef=[]
    for j in range(m+1):
        R=add(R,sh(L1,j),-B[j]); coef.append(B[j])
        if j>=1:
            R=add(R,sh(L2,j-1),-(A[j]-B[j])); R=add(R,sh(L3,j-1),-lam3[j]); coef+= [A[j]-B[j],lam3[j]]
    s1=-(G[m]+A[m]+B[m]); R=add(R,sh(S1,m),-s1)
    s0=R.get(44*m+33,Fr(0)); R=add(R,sh(S0,m),-s0); coef+=[s0,s1]
    assert 44*m+33 not in R and 44*m+39 not in R
    for j in range(m+1):
        assert all(dot(R,sh(P,j))==0 for P in (AL,BE,GA,ZE)); assert dot(R,one_r[j])==0==dot(R,one_w[j])
    # transport to the left; E_{j-1} is a combination of the nine functions of cell j-1
    def nine(j):
        cell=[44*j+n for n in range(44) if n not in SW]
        return [one_r[j],one_w[j],sh(AL,j),sh(BE,j),sh(GA,j),sh(ZE,j),{n:Fr(1) for n in cell if n%2},{n:Fr(n-44*j) for n in cell if n!=44*j},{n:Fr((n-44*j)**2) for n in cell if n!=44*j}]
    cur={n:x for n,x in R.items() if n//44==m}; worst=Fr(0)
    for j in range(m,0,-1):
        F=nine(j-1); c0=44*(j-1)
        mom=[Fr(0)]*6+[sum(x for n,x in cur.items() if n%2),sum((x*(n-c0) for n,x in cur.items()),Fr(0)),sum((x*(n-c0)**2 for n,x in cur.items()),Fr(0))]
        c=solve([[dot(a,b) for b in F] for a in F],mom); E={}
        for x,f in zip(c,F): E=add(E,f,x)
        q=add(cur,E,Fr(-1))
        tests=[one_r[j-1],one_w[j-1],one_r[j],one_w[j]]+[sh(P,i) for P in (AL,BE,GA,ZE) for i in (j-1,j)]
        assert all(dot(q,f)==0 for f in tests) and sum(x for n,x in q.items() if n%2)==0 and sum(x*n for n,x in q.items())==0 and sum(x*n*n for n,x in q.items())==0
        worst=max(worst,dot(q,q)); cur=add({n:x for n,x in R.items() if n//44==j-1},E)
    assert all(dot(cur,f)==0 for f in nine(0))
    q2=dot(Q,Q); return float(sum(x*x for x in coef)/q2),float(worst/q2)
for m in range(1,9):
    r=[test(m) for _ in range(3)]
    print('m=%d  all identities exact;  |lock coefficients|^2/|Q|^2 <= %.3f,  max window part |q|^2/|Q|^2 = %.2f'%(m,max(x[0] for x in r),max(x[1] for x in r)))
