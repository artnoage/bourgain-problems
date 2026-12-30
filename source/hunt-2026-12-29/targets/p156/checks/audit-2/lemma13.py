# Lemma 13 for v=cos and small d_3: smallest singular value of the matrix of Taylor coefficients (order <= r0) of
# the functions Y'^i N_chi^j W^(d3-j), 0<=i,j<=d3, over a grid of (zeta,Y0); omega golden, and omega=0 for comparison
import numpy as np, itertools, math
from mpmath import mp, mpf, mpc, matrix, svd_c, cos, sin, pi, sqrt
mp.dps=50
def taylor_cos(a,n,sgn):   # Taylor coefficients in t of cos(2 pi (a+sgn t))
    out=[]
    for k in range(n+1):
        out.append((2*pi*sgn)**k*cos(2*pi*a+k*pi/2)/mp.factorial(k))
    return out
def mul(p,q,n):
    r=[mpc(0)]*(n+1)
    for i,a in enumerate(p):
        if a==0: continue
        for j,b in enumerate(q):
            if i+j>n: break
            r[i+j]+=a*b
    return r
def smin(zeta,Y0,om,chi,d3,r0):
    e=cos(2*pi*zeta)
    fp=taylor_cos(zeta+Y0,r0,1); fp[0]-=e
    fm=taylor_cos(zeta-Y0+om,r0,-1); fm[0]-=e
    W=mul(fp,fm,r0)
    N=[ (fm[k] if chi[0] else 0)+(fp[k] if chi[1] else 0) for k in range(r0+1)]
    one=[mpc(1)]+[mpc(0)]*r0
    Np=[one]; Wp=[one]
    for _ in range(d3): Np.append(mul(Np[-1],N,r0)); Wp.append(mul(Wp[-1],W,r0))
    rows=[]
    for j in range(d3+1):
        g=mul(Np[j],Wp[d3-j],r0)
        for i in range(d3+1):
            rows.append([mpc(0)]*i+g[:r0+1-i])
    M=matrix(len(rows),r0+1)
    for a,row in enumerate(rows):
        for b,x in enumerate(row): M[a,b]=x*mpf('0.15')**b   # scaled coefficients (radius 0.15)
    S=svd_c(M,compute_uv=False)
    return S[len(rows)-1]
om=(sqrt(5)-1)/2
for d3,r0 in ((1,8),(2,16)):
    for chi in ((1,0),(1,1)):
        best=None
        for iz in range(0,12):
            for im in (0,mpf('0.01')):
                for iy in range(0,12):
                    s=smin(mpc(mpf(iz)/12,im),mpf(iy)/12+mpf('0.003'),om,chi,d3,r0)
                    if best is None or s<best[0]: best=(s,iz/12,float(im),iy/12)
        print("golden mean d3",d3,"r0",r0,"chi",chi,"min smallest singular value",mp.nstr(best[0],4),"at",best[1:])
    print("omega=0, zeta=1/4, chi=(1,1):",mp.nstr(smin(mpf(1)/4,mpf('0.2'),mpf(0),(1,1),d3,r0),4))
