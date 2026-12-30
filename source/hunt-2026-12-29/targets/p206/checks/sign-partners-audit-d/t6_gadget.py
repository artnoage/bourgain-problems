# Lemma 4.4 in exact rational arithmetic where possible (mu^2 rational; mu kept symbolic through identity), R=8,9,10
from fractions import Fraction as Fr
import itertools, math, sys
def solve(M,v):
    n=len(M); A=[r[:]+[b] for r,b in zip(M,v)]
    for c in range(n):
        p=next(r for r in range(c,n) if A[r][c]!=0); A[c],A[p]=A[p],A[c]
        inv=1/A[c][c]; A[c]=[x*inv for x in A[c]]
        for r in range(n):
            if r!=c and A[r][c]!=0:
                f=A[r][c]; A[r]=[x-f*y for x,y in zip(A[r],A[c])]
    return [r[-1] for r in A]
for R in (8,9,10):
    l=R+2; pts=list(itertools.product((1,-1),repeat=l))  # (w1..wl); w0 separate
    phi=[R*w[0]+sum(w[1:]) for w in pts]
    Z=[i for i,p in enumerate(phi) if p==1]; assert len(Z)==l
    m={i:(Fr(1,2*R) if pts[i][0]==1 else Fr(R-1,2*R)) for i in Z}
    assert sum(m.values())==1 and sum(m[i]*pts[i][0] for i in Z)==Fr(1,R) and all(sum(m[i]*pts[i][j] for i in Z)==0 for j in range(1,l))
    N=2**l; Zs=set(Z)
    # matrix E 1c w_i w_j  = I - G with G = E 1_Z w_i w_j
    def W(i,j): return 1 if j==0 else pts[i][j-1]
    M=[[Fr(int(a==b))-Fr(sum(W(i,a)*W(i,b) for i in Z),N) for b in range(l+1)] for a in range(l+1)]
    lam=solve(M,[Fr(0),Fr(-1,R)]+[Fr(0)]*(l-1)); lam0=solve(M,[Fr(1)]+[Fr(0)]*l)
    L=[lam[0]+sum(lam[j]*w[j-1] for j in range(1,l+1)) for w in pts]; L0=[lam0[0]+sum(lam0[j]*w[j-1] for j in range(1,l+1)) for w in pts]
    comp=[i for i in range(N) if i not in Zs]
    E1c=Fr(len(comp),N); mu2=sum(L[i]**2 for i in comp)/N/E1c; mu=math.sqrt(mu2)
    # E over W (including w0): chi = 2^{l+1} m 1_B + 1c(L + mu w0 w1)
    Echi=sum(m.values())+sum(L[i] for i in comp)/N            # mu-part averages to 0 over w0
    Echiw=[sum(m[i]*pts[i][j] for i in Z)+sum(L[i]*pts[i][j] for i in comp)/N for j in range(l)]
    Echichi=sum(L[i]**2 for i in comp)/N-mu2*E1c
    E0=sum(L0[i] for i in comp)/N; E0w=[sum(L0[i]*pts[i][j] for i in comp)/N for j in range(l)]
    print("R",R,"l",l,"|A|=|B|=",len(Z),"E chi",Echi,"E chi w_j all 0:",all(x==0 for x in Echiw),"E chi chi' =",Echichi,"E chi0",E0,all(x==0 for x in E0w),
      "sup|lambda|*R=%.3f (<=1.5)"%float(max(abs(x) for x in L)*R),"mu*R=%.3f"%(mu*R),"sup|chi| outside B * R = %.3f (<=4)"%(float(max(abs(L[i]) for i in comp))*R+mu*R),
      "sup|lambda0|=%.3f"%float(max(abs(x) for x in L0)),"max on B:",float(2**(l+1)*max(m.values()))/2**l,"* 2^l"); sys.stdout.flush()
