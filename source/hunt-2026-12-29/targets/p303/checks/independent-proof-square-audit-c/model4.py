# 4x4 model with the structure of 6.1, Case I and Case II; Taylor coefficients delta_i(L) by exact recursion in t
import numpy as np
from numpy.linalg import inv, norm
def H(A): return np.conj(np.swapaxes(A,-1,-2))
def expm(A,terms=40):
    R=np.eye(A.shape[0],dtype=complex); T=R.copy()
    for k in range(1,terms): T=T@A/k; R=R+T
    return R
class Model4:
    """Mreg, a1, a2 as polynomials in (s,t): dict (i,j)->4x4 matrix"""
    def __init__(self, seed, case, kind, deg=3, scale=0.6):
        rng=np.random.default_rng(seed); self.case=case; self.kind=kind
        def rm(n,m): return (rng.standard_normal((n,m))+1j*rng.standard_normal((n,m)))/np.sqrt(2)*scale
        def herm(n): X=rm(n,n); return (X+H(X))/2
        Q,_=np.linalg.qr(rm(4,4)); self.K=1j*herm(4)      # Y(t)=exp(tK), K anti-Hermitian
        self.F0=Q[:,2:]; self.V0=Q[:,:2]@(np.eye(2)+0.5*rm(2,2))
        self.V1=self.V0@rm(2,2)*0.5                        # V(t)=Y(t)(V0 + t V0 X)
        if kind=='saddle': self.d=np.array([-0.8,-1.1],dtype=complex); self.dd=np.array([0.3,-0.2],dtype=complex); ph=1
        else: self.d=np.array([0.8j,1.1j]) if kind=='ext' else np.array([-0.8j,-1.1j]); self.dd=np.array([0.3j,-0.2j]); ph=1j
        # power series in t of Y(t)
        self.deg=deg; Y=[np.eye(4,dtype=complex)]
        for k in range(1,deg+1): Y.append(Y[-1]@self.K/k)
        self.Y=Y
        Vt=[self.V0]+[Y[k]@self.V0+Y[k-1]@self.V1 for k in range(1,deg+1)]
        Ft=[Y[k]@self.F0 for k in range(deg+1)]
        # NB: truncated series of V(t),F(t): orthogonality only up to t^deg; a1,a2 built from FULL structure via series product truncated,
        # so (6.2) holds as power series up to order deg (enough for Taylor coefficients)
        self.Vt=Vt; self.Ft=Ft
        self.Mreg={}; self.a=[{},{}]
        X=rm(4,4); self.M0=0.8*np.eye(4)+X@H(X)*0.5+1j*herm(4); self.Mreg[(0,0)]=self.M0
        for i in range(deg+1):
            for j in range(deg+1-i):
                if i+j>0: self.Mreg[(i,j)]=rm(4,4)
        for m in range(2):
            # rank one part d(t) u(t)u(t)^#
            for k in range(deg+1):
                S=np.zeros((4,4),complex)
                for i in range(k+1):
                    j=k-i
                    S+=self.d[m]*np.outer(Vt[i][:,m],np.conj(Vt[j][:,m]))
                    if j>0:
                        S+=self.dd[m]*np.outer(Vt[i][:,m],np.conj(Vt[j-1][:,m]))
                self.a[m][(0,k)]=S.copy()
            # (s - omega_m) * X_m(s,t),  X_m = ph * Hermitian
            X={}
            for i in range(deg):
                for j in range(deg-i): X[(i,j)]=ph*herm(4)
            if case==2:
                PF=self.F0@H(self.F0); X[(0,0)]=X[(0,0)]-PF@X[(0,0)]@PF
            self.__dict__['X%d'%(m+1)]=X
            for (i,j),A in X.items():
                self.a[m][(i+1,j)]=self.a[m].get((i+1,j),0)+A
                if m==1: self.a[m][(i,j+1)]=self.a[m].get((i,j+1),0)-A
        self.setup()
    def setup(self):
        V=self.V0; F=self.F0; M0=self.M0
        self.D0=H(F)@M0@F; self.Vd=V@inv(H(V)@V)
        self.W=self.Vd-F@inv(self.D0)@H(F)@M0@self.Vd
        self.Ap=H(self.Vd)@M0@self.W; self.GW=H(self.W)@self.W
        self.c=[self.X1[(0,0)]@F,self.X2[(0,0)]@F]
        self.al=[H(F)@self.c[0],H(F)@self.c[1]]
        # frame T(t)=[V(t) | Mreg(0,t)F(t)] power series
        T=[]
        for k in range(self.deg+1):
            MF=np.zeros((4,2),complex)
            for j in range(k+1): MF+=self.Mreg[(0,j)]@self.Ft[k-j]
            T.append(np.hstack([self.Vt[k],MF]))
        self.T=T
    # ---- series in t at fixed xi, l:  M(t xi, t; l) = sum t^k M_k
    def Mser(self,xi,l1,l2,K):
        out=[]
        xi=np.asarray(xi)[...,None,None]; l1=np.asarray(l1)[...,None,None]; l2=np.asarray(l2)[...,None,None]
        for k in range(K+1):
            S=0
            for i in range(k+1):
                j=k-i
                if (i,j) in self.Mreg: S=S+xi**i*self.Mreg[(i,j)]
                if (i,j) in self.a[0]: S=S+l1*xi**i*self.a[0][(i,j)]
                if (i,j) in self.a[1]: S=S+l2*xi**i*self.a[1][(i,j)]
            out.append(S+np.zeros(xi.shape[:-2]+(4,4),complex))
        return out
    def Nser(self,xi,l1,l2,K):
        M=self.Mser(xi,l1,l2,K); N0=inv(M[0]); N=[N0]
        for k in range(1,K+1):
            S=0
            for i in range(1,k+1): S=S+M[i]@N[k-i]
            N.append(-N0@S)
        return N
    def gser(self,xi,l1,l2,K):
        """series of N(t xi,t;l) T(t)  (columns g_x, g_f)"""
        N=self.Nser(xi,l1,l2,K); g=[]
        for k in range(K+1):
            S=0
            for i in range(k+1):
                if k-i<=self.deg: S=S+N[i]@self.T[k-i]
            g.append(S)
        return g
    def gsharp(self,xi,m1,m2,K):
        g=self.gser(xi,np.conj(m1),np.conj(m2),K)
        return [H(x) for x in g]
    def delta(self,L,K,nodes=400,X=60.0):
        """delta_0..delta_{K+1}: coefficients of t^{k+1} in frame T; (t/2pi) int_0^1 P F dxi"""
        x,w=np.polynomial.legendre.leggauss(nodes); 
        # composite in x : xi = 1/(1+exp(-x))
        pts=np.concatenate([np.linspace(-X,-4,8),np.linspace(-4,4,5)[1:],np.linspace(4,X,8)[1:]])
        xs=[];ws=[]
        nn=48; x,w=np.polynomial.legendre.leggauss(nn)
        for a,b in zip(pts[:-1],pts[1:]):
            xs.append((a+b)/2+(b-a)/2*x); ws.append((b-a)/2*w)
        x=np.concatenate(xs); w=np.concatenate(ws)
        xi=1/(1+np.exp(-x)); lx=-np.logaddexp(0,-x); l1x=-np.logaddexp(0,x); w=w*np.exp(lx+l1x)
        tp=2j*np.pi; ip=1j*np.pi
        l1=L+lx; l2=L+l1x
        def g(A,B): return self.gser(xi,l1+A*tp,l2+ip+B*tp,K)
        def gs(a,b): return self.gsharp(xi,l1+a*tp,l2-ip+b*tp,K)
        # P = S[ Ab(B-1)(a-1) - (A-1)(b-1) ]
        g11=g(1,1); g10=g(1,0); g00=g(0,0)
        s11=gs(1,1); s01=gs(0,1); s00=gs(0,0)
        h1=[p-q for p,q in zip(g11,g10)]      # A(B-1) g
        k1=[p-q for p,q in zip(s11,s01)]      # b(a-1) g^#
        h2=[p-q for p,q in zip(g10,g00)]      # (A-1) g
        k2=[p-q for p,q in zip(s01,s00)]      # (b-1) g^#
        out=[np.zeros((4,4),complex)]
        for k in range(K+1):
            S=0
            for i in range(k+1): S=S+k1[i]@h1[k-i]-k2[i]@h2[k-i]
            out.append(np.tensordot(w,S,axes=(0,0))/(2*np.pi))
        return out
