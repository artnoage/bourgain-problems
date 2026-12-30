"""Test of (4.5) at finite eps, without expansion in eps and without the lattice argument.
P(y) = s-y^4+6y^2+(-8+eps)y, s = sigma+3-eps.  J_0, J_1, J_2 (finite part, P+i0) are computed by direct integration over the real line at sigma = i rho and
continued along |sigma| = rho through 12 pi with the Gauss-Manin system of (J_0,J_1+pi?,J_2): the system is homogeneous for periods over closed cycles, so for J_1 the
inhomogeneous constant is NOT assumed: we integrate the homogeneous 3x3 system for (y^0,y^1,y^2)dy/w; J_j = int over the real line satisfies the same system up to boundary
terms, which are computed here: d/ds of the finite part of int y^j/w = -(1/2)int (A_j+2B_j')dy/w + [B_j/w] at +-infinity.  The boundary term is evaluated numerically.
Then g_0..g_3, r, 1 as functions on the six-fold circle, Fourier coefficients in sigma^{n/6}, and
S(f,g) = sum_n (1-e^{i pi n/3}) conj(f_{-6-n}) g_n   (coefficient of 1/|sigma|, summed over both sides)."""
import mpmath as mp, sys
mp.mp.dps=40
def run(eps,rho,per=64,terms=70,verbose=True):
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
    vals=vals[:N]; angles=angles[:N]
    F={}
    def dec(X):
        J0,J1,J2=X; J3=u/2*J1+v/4*J0
        return dict(g0=1/J0,g1=J1/J0,g2=J2-J1**2/J0,g3=J3-J1*J2/J0,r=J2/J0,one=mp.mpf(1))
    D=[dec(X) for X in vals]
    co={}
    for name in ('g0','g1','g2','g3','r'):
        f=[x[name] for x in D]; c={}
        for n in range(-N//4,N//4+1):
            c[n]=mp.fsum(f[k]*mp.expj(-n*angles[k]/6) for k in range(N))/N*rho**(-mp.mpf(n)/6)
        co[name]=c
    def S(f,g):
        return mp.fsum((1-mp.expj(mp.pi*n/3))*mp.conj(co[f][-6-n])*co[g][n] for n in co[g] if -6-n in co[f])
    out={}
    for a,b in (('g0','g0'),('g0','g1'),('g1','g1'),('g0','r'),('g1','r'),('g2','r'),('g3','r'),('r','r'),('g0','g2'),('g1','g2'),('g2','g2'),('g0','g3'),('g1','g3'),('g2','g3'),('g3','g3')):
        out[a,b]=S(a,b)
    if verbose:
        print("eps =",mp.nstr(eps,5)," rho =",mp.nstr(rho,5)," (0,1,0) is a constant solution, residue",mp.nstr(res1,3)," X returns after six turns:",mp.nstr(close,3)," T^3 = -1 on (J_0,J_1+pi,J_2):",[mp.nstr(x,3) for x in anti])
        print("  zeros of (4.5): max |S| =",mp.nstr(max(abs(out[k]) for k in list(out)[:8]),3))
        print("  S_12/S_02+pi =",mp.nstr(abs(out['g1','g2']/out['g0','g2']+mp.pi),3),"  S_13/S_03+pi =",mp.nstr(abs(out['g1','g3']/out['g0','g3']+mp.pi),3))
        e3=eps**3
        print("  S_02/eps^3 =",mp.nstr(out['g0','g2']/e3,12)," S_22/eps^3 =",mp.nstr(out['g2','g2']/e3,12)," S_03/eps^3 =",mp.nstr(out['g0','g3']/e3,12)," S_23/eps^3 =",mp.nstr(out['g2','g3']/e3,12)," S_33/eps^3 =",mp.nstr(out['g3','g3']/e3,12))
    return out
if __name__=="__main__":
    for eps,rho in (("0.5","2"),("0.5","1"),("-0.4","1"),("0.1","0.5"),("0.01","0.3"),("0.001","0.1")):
        run(eps,rho)
