# geometry of the path: coefficients of dJ/ds in the basis B_act, size of B, for D=4 and growing N
import numpy as np, sympy as sp
import mpmath as mp
mp.mp.dps=60
def polys(D):
    z=sp.symbols('z')
    R=[int(c) for c in sp.Poly((z**5-1)**3*(D*z**5-1),z).all_coeffs()[::-1]]
    Q=[int(c) for c in sp.Poly((z-1)**3,z).all_coeffs()[::-1]]
    return R,Q
D=4
R,Q=polys(D)
for m0 in (4,6,8,10,12):
    N=5*m0+4
    rows=[]
    for i in range(0,N-19):
        r=[0]*(N+1); 
        for j,c in enumerate(R): r[i+j]=c
        rows.append(r)
    for i in range(N-19,N-2):
        r=[0]*(N+1)
        for j,c in enumerate(Q): r[i+j]=c
        rows.append(r)
    A=mp.matrix(rows); G=A*A.T; Gi=G**-1
    e3=[-1,2,0,-2,1]; e4=[1,-4,6,-4,1]
    dJ=mp.matrix(N+1,1)
    for l in range(5):
        for m in range(m0+1): dJ[l+5*m]=mp.mpf(e4[l])/mp.sqrt(70)/2*mp.mpf(D)**(-m)
    gam=Gi*(A*dJ)
    chk=mp.norm(A.T*gam-dJ)
    mg=max(abs(g) for g in gam)
    # diameter of B: xi = A^T Gi g, |g_k|<=1/2: bound by sum of column norms/2
    Bm=A.T*Gi
    diam=sum(mp.sqrt(sum(Bm[a,b]**2 for a in range(N+1))) for b in range(N-2))/2
    J=[mp.mpf(1)*mp.mpf(D)**(-(i//5)) for i in range(N+1)]
    print("m0",m0,"N",N,"reproduces dJ:",mp.nstr(chk,3),"max coeff",mp.nstr(mg,5)," D^m0",D**m0," bound for |B|",mp.nstr(diam,5)," log(diam)/N",mp.nstr(mp.log(diam)/N,4))
