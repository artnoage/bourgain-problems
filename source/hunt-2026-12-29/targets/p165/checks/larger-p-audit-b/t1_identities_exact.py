# Exact (Gaussian rational) check of the algebraic identities in the proof of Prop. 1.
# Functions on the torus R/2piZ are trigonometric polynomials {k: (re,im)}, coefficients in Q(i). The mean value replaces the integral.
# (2.4), (2.7), d/dt X_N, and the second derivation (normal form for the function) are linear or bilinear in the data,
# so exact agreement for random data with many modes is a real check of signs, factors and commutator terms.
from fractions import Fraction as Fr
import random
random.seed(20261230)

class C:
    __slots__=('r','i')
    def __init__(s,r,i=0): s.r=Fr(r); s.i=Fr(i)
    def __add__(a,b): return C(a.r+b.r,a.i+b.i)
    def __sub__(a,b): return C(a.r-b.r,a.i-b.i)
    def __mul__(a,b): return C(a.r*b.r-a.i*b.i,a.r*b.i+a.i*b.r)
    def conj(a): return C(a.r,-a.i)
    def __eq__(a,b): return a.r==b.r and a.i==b.i
    def zero(a): return a.r==0 and a.i==0
I=C(0,1)
def add(f,g,s=C(1)):
    h=dict(f)
    for k,v in g.items(): h[k]=h.get(k,C(0))+s*v
    return {k:v for k,v in h.items() if not v.zero()}
def scal(s,f): return {k:s*v for k,v in f.items()}
def mul(f,g):
    h={}
    for k,v in f.items():
        for l,w in g.items(): h[k+l]=h.get(k+l,C(0))+v*w
    return {k:v for k,v in h.items() if not v.zero()}
def conj(f): return {-k:v.conj() for k,v in f.items()}
def dx(f,m=1):
    for _ in range(m): f={k:C(0,k)*v for k,v in f.items() if k!=0}
    return f
def mean(f): return f.get(0,C(0))
def rnd(K,real=False,lo=0):
    f={}
    for k in range(-K,K+1):
        if abs(k)<lo: continue
        f[k]=C(Fr(random.randint(-9,9),random.randint(1,7)),Fr(random.randint(-9,9),random.randint(1,7)))
    if real: f=scal(C(Fr(1,2)),add(f,conj(f)))
    return f
def rho(x):   # any even function that is 1 on [-1,1] and 0 outside [-9/8,9/8]: piecewise linear with rational values
    x=abs(Fr(x))
    if x<=1: return Fr(1)
    if x>=Fr(9,8): return Fr(0)
    return (Fr(9,8)-x)*8
def P(N,f): return {k:C(rho(Fr(k)/N))*v for k,v in f.items() if rho(Fr(k)/N)!=0}
def Q(N,f,N0): return P(N,f) if N==N0 else add(P(N,f),P(Fr(N,2),f),C(-1))
def K(f): return {k:C(Fr(-1,k*k))*v for k,v in f.items() if k!=0}
def same(f,g): return not add(f,g,C(-1))

ok=0
for trial in range(6):
    w=rnd(26); a=rnd(9,real=True); b=rnd(9)
    N0=4
    F=add(mul(a,w),mul(b,conj(w)))
    wt=scal(I,add(dx(w,2),scal(C(-1),F)))            # i w_t + w_xx = a w + b conj(w)
    for N in (4,8,16):
        q=lambda f: Q(N,f,N0)
        wN=q(w); wNt=q(wt)
        g=add(add(q(mul(a,w)),mul(a,wN),C(-1)),add(q(mul(b,conj(w))),mul(b,q(conj(w))),C(-1)))
        assert same(q(conj(w)),conj(wN))
        lhs=add(scal(I,wNt),dx(wN,2)); rhs=add(add(mul(a,wN),mul(b,conj(wN))),g)
        assert same(lhs,rhs)                          # (2.4)
        # (2.7) with an arbitrary real weight omega and arbitrary time derivative omega_t (in the text omega_t = -phi_t omega)
        om=rnd(6,real=True); omt=rnd(6,real=True); ab=mul(wN,conj(wN))
        dt=mean(mul(omt,ab))+mean(mul(om,add(mul(wNt,conj(wN)),mul(wN,conj(wNt)))))
        flux=mul(conj(wN),dx(wN)); im=lambda z: C(z.i)
        r=mean(mul(omt,ab))+C(2)*C(mean(mul(dx(om),flux)).i)+C(2)*im(mean(mul(om,mul(b,mul(conj(wN),conj(wN))))))+C(2)*im(mean(mul(om,mul(conj(wN),g))))
        assert dt==r; ok+=1
        if N>N0:
            assert all(Fr(N,2)<=abs(k)<=Fr(9*N,8) for k in wN)
            bs=rnd(5); bst=rnd(5)                     # b_sharp and its time derivative: arbitrary
            f=add(add(mul(a,wN),mul(b,conj(wN))),g); W=K(conj(wN)); Wt=K(conj(wNt))
            assert same(dx(W,2),conj(wN))
            be=mul(om,bs); bet=add(mul(omt,bs),mul(om,bst))
            X=mean(mul(be,mul(conj(wN),W)))
            dX=mean(mul(bet,mul(conj(wN),W)))+mean(mul(be,add(mul(conj(wNt),W),mul(conj(wN),Wt))))
            RN=mean(mul(bet,mul(conj(wN),W)))-I*mean(mul(add(scal(C(2),mul(dx(be),dx(W))),mul(dx(be,2),W)),conj(wN)))+I*mean(mul(be,mul(conj(f),W)))+I*mean(mul(be,mul(conj(wN),K(conj(f)))))
            main=C(0,-2)*mean(mul(be,mul(conj(wN),conj(wN))))
            assert dX==main+RN                        # derivative of X_N
            m=mean(mul(be,mul(conj(wN),conj(wN))))
            assert C(2)*C(m.i)==C((dX-RN).r)          # 2 Im int = Re(dX/dt - R_N)
            # second derivation: z = w_N - (1/2) b_sharp W_N,  (i d_t + d_x^2) z = a z + h
            half=C(Fr(1,2)); z=add(wN,mul(bs,W),C(Fr(-1,2)))
            zt=add(wNt,add(mul(bst,W),mul(bs,Wt)),C(Fr(-1,2)))
            br=add(add(scal(I,mul(bst,W)),scal(C(2),mul(dx(bs),dx(W)))),mul(dx(bs,2),W))
            h=add(add(add(add(scal(half,mul(a,mul(bs,W))),mul(add(b,bs,C(-1)),conj(wN))),g),scal(half,mul(bs,K(conj(f))))),br,C(Fr(-1,2)))
            assert same(add(scal(I,zt),dx(z,2)),add(mul(a,z),h)); ok+=1
            ab=mul(z,conj(z))
            dt=mean(mul(omt,ab))+mean(mul(om,add(mul(zt,conj(z)),mul(z,conj(zt)))))
            r=mean(mul(omt,ab))+C(2)*C(mean(mul(dx(om),mul(conj(z),dx(z)))).i)+C(2)*C(mean(mul(om,mul(conj(z),h))).i)
            assert dt==r; ok+=1
print('exact identities verified, number of cases:',ok)

# Fourier supports in the cases of (2.5), exact
for j in range(0,4):
    N=Fr(1); Np=8*N*2**j
    assert Np/2-Fr(9,8)*Np/8==Fr(23,64)*Np and Fr(9,8)*N<=Fr(9,64)*Np<Fr(23,64)*Np and Fr(9,8)*N<Np/2
R=Fr(64)
assert R-Fr(9,8)*R/8==Fr(55,64)*R>Fr(9,8)*R/2
# second derivation of (2.5): cutoff at scale N' that is 1 on supp Q_N and 0 on supp w_{N'} for N'>=4N ; for w_> and N<=R/2
for j in range(0,4):
    N=Fr(1); Np=4*N*2**j; M=Fr(3,8)*Np
    assert Fr(9,8)*N<=M and Fr(9,8)*M<Np/2
M=Fr(3,4)*R
assert Fr(9,8)*R/2<=M and Fr(9,8)*M<R
print('support inequalities: ok')
