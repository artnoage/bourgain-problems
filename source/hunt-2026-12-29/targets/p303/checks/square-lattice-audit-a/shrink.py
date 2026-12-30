"""Uniformity paragraph of 4.4: may the circle |sigma| = rho be shrunk to the small circle of 4.3 (finding M1)?
Model with the exact rank-one structure at an A_3^- point: M = a+kappa_0 int Phi(y)Phi'(y)^* P(y)^(-1/2)dy, Phi = phi+y psi+y^2 chi, a random with 2Re a >= 1, P = s-y^4+6lam^2y^2+(-8+eps)lam^3y, s = lam^4(sigma+3-eps).
(i) sup |N| over the six-fold circles |sigma| = R, K|eps|^(3/2) <= R <= rho;  (ii) Y (coefficient of 1/|sigma|, both sides, of N^*N) on the large and on the small circle;
(iii) the blocks of M with respect to phi (naive) and with respect to Phi_lam = Phi(lam) (critical vector at t = 0)."""
import mpmath as mp, sys
mp.mp.dps=40
def runJ(eps,rho,per=64,terms=70):
    eps=mp.mpf(eps); u=mp.mpf(6); v=-8+eps
    P=lambda y,s: s-y**4+u*y*y+v*y
    def AB(s):
        # solve A_j P + B_j P' = y^j, deg A <= 2, deg B <= 3; unknowns a0..a2,b0..b3
        p=[s,v,u,mp.mpf(0),mp.mpf(-1)]; dp=[v,2*u,mp.mpf(0),mp.mpf(-4)]
        M=mp.zeros(7,7)
        for i in range(3):
            for k,c in enumerate(p): M[i+k,i]+=c
        for i in range(4):
            for k,c in enumerate(dp): M[i+k,3+i]+=c
        return M
    def GM(s):
        M=AB(s); G=mp.zeros(3,3); lead=[]
        for j in range(3):
            e=mp.zeros(7,1); e[j]=1; x=mp.lu_solve(M,e)
            for i in range(3): G[j,i]=-(x[i]+2*(i+1)*x[4+i])/2
            lead.append(x[6])
        return G,lead
    # boundary term: [B_j/w]_{-inf}^{inf}, w ~ i y^2: B_j ~ b_3 y^3 -> b_3 y/i: finite part of (b_3 y+b_2)/i between -L and L is 2 b_3 L/i -> finite part 0. So the FP integrals satisfy the
    # homogeneous system if the finite part is taken consistently; J_1 is then a solution as well as J_1+pi only if (0,1,0) is a solution: checked numerically below.
    def J(sig):
        s=sig+3-eps; L=mp.mpf(40)
        f=lambda y: 1/mp.sqrt(P(y,s))
        pts=[-L,-20,-10,-5,-4,mp.mpc(-3,'0.1'),-2,-1,0,mp.mpf('0.6'),1,mp.mpf('1.4'),2,3,5,10,20,L]
        a=[mp.quad(lambda y: y**j*f(y),pts,maxdegree=9) for j in range(3)]
        # tails: with x = 1/y: int y^j f dy = -i FP int_{-1/L}^{1/L} x^{-j}(1-q)^{-1/2}dx, q = u x^2+v x^3+s x^4 (exact series; (1-q)^{-1/2} = sum c_m x^m)
        K=60; q=[mp.mpc(0)]*(K+1); q[2]=mp.mpc(u); q[3]=mp.mpc(v); q[4]=mp.mpc(s); c=[mp.mpc(1)]
        for m in range(1,K+1):   # g = (1-q)^{-1/2}: g'(1-q) = q'g/2
            t=mp.mpc(0)
            for k in range(1,m+1):
                if k<=4: t+=(mp.mpf(k)/2*q[k])*c[m-k]
                if k<=4 and m-k>=1: t+=q[k]*(m-k)*c[m-k]
            c.append(t/m)
        for j in range(3):
            T=mp.mpc(0)
            for m in range(K+1):
                e=m-j+1
                if e==0: continue
                T+=c[m]*((1/L)**e-(-1/L)**e)/e
            a[j]+=-1j*T
        return mp.matrix(a)
    rho=mp.mpf(rho); N=6*per; s0=3-eps
    phi0=mp.pi/2; X=J(rho*mp.expj(phi0)); X0=X.copy()
    # check of the constant solution (0,1,0): G[j,1] must vanish for all j
    G,_=GM(rho*1j+s0); res1=max(abs(G[j,1]) for j in range(3))
    # Taylor steps: polynomial form disc(s) X' = B(s) X via interpolation of G at nearby points is avoided; use Taylor coefficients of G by Cauchy differences (polynomials)
    # det(AB(s)) is a polynomial of degree 3 in s, det*G polynomial of degree <= 3
    nodes=[mp.mpf(k) for k in (-3,-1,1,2,4)]
    def polyfit(vals):
        V=mp.zeros(len(nodes),1); M=mp.zeros(len(nodes),len(nodes))
        for i,x in enumerate(nodes):
            V[i]=vals[i]
            for j in range(len(nodes)): M[i,j]=x**j
        return mp.lu_solve(M,V)
    dets=[mp.det(AB(x)) for x in nodes]; Gs=[GM(x)[0] for x in nodes]
    dpol=polyfit(dets); Bpol=[[polyfit([dets[k]*Gs[k][i,j] for k in range(len(nodes))]) for j in range(3)] for i in range(3)]
    def shift(pol,c):
        n=len(pol); out=[mp.mpc(0)]*n
        for k in range(n):
            for m in range(k+1): out[m]+=pol[k]*mp.binomial(k,m)*c**(k-m)
        return out
    vals=[X.copy()]; angles=[phi0]
    for step in range(N):
        a=phi0+2*mp.pi*step/per; b=phi0+2*mp.pi*(step+1)/per
        c=rho*mp.expj(a)+s0; h=rho*mp.expj(b)+s0-c
        d=shift(dpol,c); B=[[shift(Bpol[i][j],c) for j in range(3)] for i in range(3)]
        co=[X.copy()]
        for n in range(terms):
            rhs=mp.zeros(3,1)
            for i in range(3):
                t=mp.mpc(0)
                for j in range(3):
                    for m in range(min(n,4)+1): t+=B[i][j][m]*co[n-m][j]
                for m in range(1,min(n,4)+1): t-=d[m]*(n-m+1)*co[n-m+1][i]
                rhs[i]=t/(d[0]*(n+1))
            co.append(rhs)
        X=mp.zeros(3,1)
        for q in reversed(co): X=X*h+q
        vals.append(X.copy()); angles.append(b)
    close=max(abs(vals[N][i]-vals[0][i]) for i in range(3))
    half=vals[N//2]; anti=[abs(half[0]+vals[0][0]),abs(half[1]+vals[0][1]+2*mp.pi),abs(half[2]+vals[0][2])]
    return vals[:N],angles[:N],close

import random
from multiprocessing import Pool
def model(seed):
    rd=random.Random(seed); g=lambda: mp.mpc(rd.gauss(0,1),rd.gauss(0,1)); A=mp.matrix(4,4); B=mp.matrix(4,4)
    for i in range(4):
        for j in range(4): A[i,j]=g()/2; B[i,j]=g()/2
    a=mp.eye(4)/2+A*A.H/4+1j*(B+B.H)/2; psi=mp.matrix([0,g(),g(),g()]); chi=mp.matrix([0,g(),g(),g()]); phi=mp.matrix([1,0,0,0])
    return a,[phi,psi,chi],1j*mp.mpf('0.8')
def Mat(m,lam,eps,sig,X):
    a,Ph,k0=m; J=[X[0],X[1],X[2]]; s=sig+3-eps; u=mp.mpf(6); v=-8+eps; J.append(u/2*J[1]+v/4*J[0]); J.append((s*J[0]+2*u*J[2]+mp.mpf(3)/2*v*J[1])/3); M=a.copy()
    for i in range(3):
        for j in range(3): M+=k0*(Ph[i]*Ph[j].H)*(lam**(i+j-1)*J[i+j])
    return M
def nrm(A): return mp.sqrt(max(mp.eigh(A.H*A,eigvals_only=True)))
def Y(m,lam,eps,R,vals,ang):
    """same formula as in 4.3: F^+ + F^-;  N at the angle phi: N(phi); N'(phi) = N(-phi)^*; vals on the grid ang_k = pi/2+2 pi k/per, N nodes on 12 pi"""
    n=len(vals); per=n//6; Ns=[Mat(m,lam,eps,R*mp.expj(ang[k]),vals[k])**-1 for k in range(n)]; idx=lambda q: (q-per//4)%n      # angle 2 pi q/per
    Fp=mp.zeros(4,4); Fm=mp.zeros(4,4)
    for q in range(n):
        e=R*mp.expj(2*mp.pi*mp.mpf(q)/per); Fp+=e*(Ns[idx(-q)].H*Ns[idx(q)]); Fm+=e*(Ns[idx(per//2-q)].H*Ns[idx(per//2+q)])
    return (Fp+Fm)/n,max(nrm(x) for x in Ns[::4])
def job(a):
    eps,R=a; vals,ang,close=runJ(eps,R); return a,[[v[i] for i in range(3)] for v in vals],ang,close
if __name__=="__main__":
    E=[("0.1",("0.5","0.25","0.1")),("-0.1",("0.5","0.25","0.1")),("0.01",("0.5","0.1","0.02","0.004")),("0.001",("0.5","0.05","0.005","0.00015"))]
    with Pool(8) as P: D={r[0]:r for r in P.map(job,[(e,R) for e,Rs in E for R in Rs],chunksize=1)}
    for seed in (1,2):
        m=model(seed); a=m[0]; d0=a[1:4,1:4]; print("model",seed," |delta_0^-1| = %.3f"%float(nrm(d0**-1)))
        for lam in ("0.1","0.01","0.001"):
            for e,Rs in E:
                o=[]
                for R in Rs:
                    _,vals,ang,close=D[(e,R)]; y,s=Y(m,mp.mpf(lam),mp.mpf(e),mp.mpf(R),vals,ang); o.append((R,y,s))
                y0=o[0][1]; print("  lam %s eps %s: sup|N| on |sigma| = R: %s ; |Y| = %s ; |Y(R)-Y(rho)|/|Y|: %s"%(lam,e," ".join("R=%s: %.3f"%(R,float(s)) for R,_,s in o),mp.nstr(nrm(y0),5)," ".join(mp.nstr(nrm(y-y0)/nrm(y0),2) for _,y,_ in o[1:])),flush=True)
