from testC import *
mp.mp.dps=25
def series_funcs(m,xi,l1,l2,K):
    """power series in t of N(t xi,t;l) T(t)"""
    xi=xi[...,None,None]; l1=l1[...,None,None]; l2=l2[...,None,None]
    Mk=[]
    for k in range(K+1):
        S=np.zeros(xi.shape[:-2]+(4,4),complex)
        for (i,j),A in m.Mreg.items():
            if i+j==k: S=S+xi**i*A
        for (i,j),A in m.a[0].items():
            if i+j==k: S=S+l1*xi**i*A
        for (i,j),A in m.a[1].items():
            if i+j==k: S=S+l2*xi**i*A
        Mk.append(S)
    N0=inv(Mk[0]); N=[N0]
    for k in range(1,K+1):
        S=0
        for i in range(1,k+1): S=S+Mk[i]@N[k-i]
        N.append(-N0@S)
    T=[np.hstack([m.V0,m.M0@m.F0]),np.hstack([0*m.V0,m.Mreg[(0,1)]@m.F0]),np.hstack([0*m.V0,m.Mreg[(0,2)]@m.F0])]
    return [sum(N[i]@T[k-i] for i in range(k+1) if k-i<=2) for k in range(K+1)]
def deltas(m,L,K):
    """delta_1..delta_{K+1} at L"""
    tp=2j*np.pi; ip=1j*np.pi; l1=L+LX; l2=L+L1X
    g=lambda A,B: series_funcs(m,XI,l1+A*tp,l2+ip+B*tp,K)
    gs=lambda a,b: [H(x) for x in series_funcs(m,XI,np.conj(l1+a*tp),np.conj(l2-ip+b*tp),K)]
    g10=g(1,0); s01=gs(0,1); g11=g(1,1); g00=g(0,0); s11=gs(1,1); s00=gs(0,0)
    out=[]
    for k in range(K+1):
        S=0
        for i in range(k+1): S=S+(s11[i]-s01[i])@(g11[k-i]-g10[k-i])-(s01[i]-s00[i])@(g10[k-i]-g00[k-i])
        out.append(np.tensordot(WT,S,axes=(0,0))/(2*np.pi))
    return out
def Psums(m,L,K,J=60,nmin=2,nmax=17):
    """P_i(L) = - sum_{j>=0} delta_i(L+2 pi i j), i=1..K+1 (all blocks; only meaningful where delta_i=O(L^-2))"""
    tot=[np.zeros((4,4),complex) for _ in range(K+1)]
    for j in range(J):
        d=deltas(m,L+2j*np.pi*j,K)
        for i in range(K+1): tot[i]-=d[i]
    z0=L+2j*np.pi*J
    # fit delta(z) = sum_{n=nmin}^{nmax} c_n (z0/z)^n on the ray z=z0+2 pi i y
    nn=nmax-nmin+1; th=(np.arange(2*nn)+0.5)/(2*nn)*np.pi; w=(1+np.cos(th))/2*0.98+0.02   # w = |z0|/|z| approx
    zs=[z0+1j*abs(z0)*(1/x-1) for x in w]
    D=[deltas(m,z,K) for z in zs]
    A=np.array([[ (z0/z)**n for n in range(nmin,nmax+1)] for z in zs])
    zet=np.array([complex(mp.mpc(z0/(2j*np.pi))**n*mp.zeta(n,mp.mpc(z0/(2j*np.pi)))) for n in range(nmin,nmax+1)])
    for i in range(K+1):
        Y=np.array([d[i].reshape(-1) for d in D]); c,res,rk,sv=np.linalg.lstsq(A,Y,rcond=None)
        tot[i]-=(zet@c).reshape(4,4)
    return tot
def curlyK(m,lam,nq=40):
    """case I: K(lam), case II: K(lam), 2x2, via int_0^lam K'"""
    x,w=np.polynomial.legendre.leggauss(nq); x=(x+1)/2; w=w/2
    F=m.F0; V=m.V0; D0=H(F)@m.M0@F; Vd=V@inv(H(V)@V); S=np.zeros((2,2),complex)
    if m.case==1:
        a1=H(F)@m.X[0][(0,0)]@F; a2=H(F)@m.X[1][(0,0)]@F
        for lx,lw in zip(x,w):
            la=lam*lx
            for xi,wx in zip(x,w):
                def XX_(la): 
                    Dc=inv(D0+la*(xi*a1-(1-xi)*a2)); return Dc@a1@Dc@D0,Dc@a2@Dc@D0
                X1,X2=XX_(la); Y1,Y2=XX_(np.conj(la))
                S+=lam*lw*wx*xi*(1-xi)*(H(Y1)@X2-H(Y2)@X1)/1j
        return S
    c=[H(Vd)@m.X[0][(0,0)]@F,H(Vd)@m.X[1][(0,0)]@F]
    # second order part of F^# a_j F at s=xi (t=1):  (s-om_j)*(s*X10+t*X01) compressed
    FF=lambda A:H(F)@A@F
    def betas(xi):
        b=[xi*(xi*FF(m.X[0][(1,0)])+FF(m.X[0][(0,1)])),(xi-1)*(xi*FF(m.X[1][(1,0)])+FF(m.X[1][(0,1)]))]
        for i in range(2):
            row=xi*c[0][i]+(xi-1)*c[1][i]; col=np.conj(row)
            b[0]=b[0]-(np.outer(xi*np.conj(c[0][i]),row)+np.outer(col,xi*c[0][i]))/m.d[i]
            b[1]=b[1]-(np.outer((xi-1)*np.conj(c[1][i]),row)+np.outer(col,(xi-1)*c[1][i]))/m.d[i]
            b[i]=b[i]+np.outer(col,row)/m.d[i]
        return b
    for xi,wx in zip(x,w):
        b1,b2=betas(xi)
        for lx,lw in zip(x,w):
            la=lam*lx
            def XX_(la):
                Dc=inv(D0+la*(b1+b2)); return Dc@b1@Dc@D0,Dc@b2@Dc@D0
            X1,X2=XX_(la); Y1,Y2=XX_(np.conj(la))
            S+=-lam*lw*wx*(H(Y1)@X2-H(Y2)@X1)/1j
    return S
def Gcal(m,t,L,P=None):
    """the L-dependent terms displayed in Prop 6.3"""
    if P is None: P=Psums(m,L,1 if m.case==1 else 2)
    G=np.zeros((4,4),complex)
    if m.case==1:
        G[:2,:2]=t*P[0][:2,:2]+t**2*P[1][:2,:2]; G[:2,2:]=t**2*P[1][:2,2:]; G[2:,:2]=t**2*P[1][2:,:2]
        G[2:,2:]=t**2*curlyK(m,t*L)
    else:
        G[:2,:2]=t*P[0][:2,:2]+t**2*P[1][:2,:2]+t**3*P[2][:2,:2]
        G[:2,2:]=t**2*P[1][:2,2:]+t**3*P[2][:2,2:]; G[2:,:2]=t**2*P[1][2:,:2]+t**3*P[2][2:,:2]
        G[2:,2:]=t**3*P[2][2:,2:]+t**3*curlyK(m,t*t*L)
    return G
