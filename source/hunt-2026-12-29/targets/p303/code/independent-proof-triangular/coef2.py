# independent exact check of the coefficient formulas: M_n = [x0^n x1^n x2^n](1-XC)^{-1} by a transfer recursion with integers
# paths with n steps of each channel: count weight. State: (i0,i1,i2, channel), amplitudes 3^k C integer.
from fractions import Fraction as Fr
C=[[-1,-2,-2],[-2,2,-1],[-2,-1,2]]
def Mcoef(N):
    # (XC)^k : (XC)_{ij}=x_i C_ij.  row vector e_i (XC)(XC)...: monomials get x of the visited rows.
    out={}
    res=[[ [0]*3 for _ in range(3)] for _ in range(N+1)]
    for i in range(3):
        # layer dict: (a0,a1,a2)->[v0,v1,v2], where v_j = coefficient of (XC)^k_{i j}
        cur={(0,0,0):[1 if j==i else 0 for j in range(3)]}
        for k in range(1,3*N+1):
            nxt={}
            for m,v in cur.items():
                for l in range(3):
                    if v[l]==0: continue
                    mm=list(m); mm[l]+=1
                    if mm[l]>N: continue
                    t=nxt.setdefault(tuple(mm),[0,0,0])
                    for j in range(3): t[j]+=v[l]*C[l][j]
            cur=nxt
            if k%3==0:
                n=k//3
                v=cur.get((n,n,n),[0,0,0])
                for j in range(3): res[n][i][j]=Fr(v[j],3**k)
    return res
N=14
M=Mcoef(N)
P=[Fr(1),Fr(1,3)]
for n in range(1,N): P.append((P[n]/3+n*P[n-1])/(n+1))
ok=True
for n in range(1,N+1):
    f=(P[n]**2-P[n-1]**2)/2; T=(P[n]-P[n-1])**2
    pred=[[2*f/3,f/3+T/2,f/3+T/2],[f/3-T/2,2*f/3,-f/3],[f/3-T/2,-f/3,2*f/3]]
    ok&=(pred==M[n])
print('formula for M_n equals direct path sum for n<=',N,':',ok)
print('M_1=',M[1])
