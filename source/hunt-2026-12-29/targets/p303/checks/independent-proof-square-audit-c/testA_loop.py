# Test A: loop formula (6.4),(6.5) for model matrix functions
#   M(s,t;l) = Mreg(s,t) + l1*a1(s,t) + l2*a2(s,t),   F = N^#(s,t;m) N(s,t;l)
# continuation of I(t)=int_{-d1}^{d1} N^#N ds along t = r0*exp(i phi), phi: 0 -> 2 pi, by an explicit isotopy of the path.
import mpmath as mp, sys, random
mp.mp.dps = 30
random.seed(5)
def rc(sc=1): return mp.mpc(random.uniform(-1,1), random.uniform(-1,1))*sc
def rmat(n,m,sc=1): return mp.matrix([[rc(sc) for _ in range(m)] for _ in range(n)])
def H(A): return A.transpose_conj()
class Model:
    def __init__(self, n, kind, sc=0.6):
        self.n=n
        self.u1=rmat(n,1); self.u2=rmat(n,1)
        # kind: 'saddle' d real negative, 'ext' d imaginary
        if kind=='saddle': self.d1=mp.mpf('-0.9'); self.d2=mp.mpf('-0.7')
        elif kind=='ext': self.d1=mp.mpc(0,'0.9'); self.d2=mp.mpc(0,'0.7')
        else: self.d1=mp.mpc('-0.5','0.7'); self.d2=mp.mpc('-0.8','-0.3')
        X=rmat(n,n,sc); self.M0=X*0.3+mp.eye(n)*1.0+ (H(X)*X)*0.3
        self.Mr=[rmat(n,n,sc) for _ in range(5)]   # s, t, s^2, s t, t^2
        self.A1=[rmat(n,n,sc) for _ in range(3)]   # a1 = d1 u1u1^# + s*(A + B s + C t)
        self.A2=[rmat(n,n,sc) for _ in range(3)]   # a2 = d2 u2u2^# + (s-t)*(...)
        self.P1=self.u1*H(self.u1)*self.d1; self.P2=self.u2*H(self.u2)*self.d2
    def parts(self,s,t):
        Mr=self.M0+self.Mr[0]*s+self.Mr[1]*t+self.Mr[2]*s*s+self.Mr[3]*s*t+self.Mr[4]*t*t
        a1=self.P1+(self.A1[0]+self.A1[1]*s+self.A1[2]*t)*s
        a2=self.P2+(self.A2[0]+self.A2[1]*s+self.A2[2]*t)*(s-t)
        return Mr,a1,a2
    def Nl(self,s,t,l1,l2):
        Mr,a1,a2=self.parts(s,t)
        return (Mr+a1*l1+a2*l2)**-1
    def F(self,s,t,l1,l2,m1,m2):
        # N^#(s,t;m) = N(conj s, conj t; conj m)^*
        Ns=H(self.Nl(mp.conj(s),mp.conj(t),mp.conj(m1),mp.conj(m2)))
        return Ns*self.Nl(s,t,l1,l2)
def quadmat(f,pts,n):
    # matrix-valued tanh-sinh, entry (i,j) evaluated together by caching
    cache={}
    def g(x):
        k=x
        if k not in cache: cache[k]=f(x)
        return cache[k]
    R=mp.matrix(n,n)
    for i in range(n):
        for j in range(n):
            R[i,j]=mp.quad(lambda x:g(x)[i,j],pts,maxdegree=7)
    return R
def I_of_phi(mod,r0,phi,d1):
    pi=mp.pi; I=mp.mpc(0,1); lg2=mp.log(2)
    t=r0*mp.exp(I*phi); n=mod.n
    def integrand(s0):
        r=abs(s0)
        if r<=2*r0: chi=mp.mpf(1); dchi=mp.mpf(0)
        elif r>=4*r0: chi=mp.mpf(0); dchi=mp.mpf(0)
        else: chi=(mp.log(4*r0)-mp.log(r))/lg2; dchi=-1/lg2
        s=s0*mp.exp(I*phi*chi); jac=mp.exp(I*phi*chi)*(1+I*phi*dchi)
        if s0>0: l1=mp.log(s0)+I*phi*chi; m1=l1
        else: l1=mp.log(-s0)+I*pi+I*phi*chi; m1=mp.log(-s0)-I*pi+I*phi*chi
        if r<=2*r0:
            if s0>r0: l2=mp.log(s0-r0)+I*phi; m2=l2
            else: l2=mp.log(r0-s0)+I*pi+I*phi; m2=mp.log(r0-s0)-I*pi+I*phi
        else:
            c=mp.log(1-t/s); l2=l1+c; m2=m1+c
        return mod.F(s,t,l1,l2,m1,m2)*jac
    pts=[-d1,-4*r0,-2*r0,0,r0,2*r0,4*r0,d1]
    return quadmat(integrand,pts,n)
def Delta(mod,t,L):
    I=mp.mpc(0,1); tp=2*mp.pi*I; ip=mp.pi*I; n=mod.n
    def integrand(x):
        s=t*x; l=(L+mp.log(x),L+mp.log1p(-x))
        def G(A,B,a,b): # S A^A B^B a^a b^b
            return mod.F(s,t,l[0]+A*tp,l[1]+ip+B*tp,l[0]+a*tp,l[1]-ip+b*tp)
        return G(1,1,1,1)-G(0,0,0,0)+G(0,0,0,1)-G(1,0,1,1)+G(1,0,0,0)-G(1,1,0,1)
    return quadmat(integrand,[0,mp.mpf(1)/2,1],n)*(t/(2*mp.pi))
if __name__=="__main__":
    for (n,kind) in [(2,'gen'),(3,'saddle'),(3,'ext')]:
        mod=Model(n,kind)
        r0=mp.mpf('0.004'); d1=mp.mpf('0.05')
        I0=I_of_phi(mod,r0,mp.mpf(0),d1); I1=I_of_phi(mod,r0,2*mp.pi,d1)
        D=Delta(mod,r0,mp.log(r0))
        lhs=(I1-I0)/(2*mp.pi)
        print(n,kind,'|lhs|=',mp.nstr(mp.mnorm(lhs,'f'),12),' |Delta|=',mp.nstr(mp.mnorm(D,'f'),12),' |lhs-Delta|=',mp.nstr(mp.mnorm(lhs-D,'f'),5))
        sys.stdout.flush()
