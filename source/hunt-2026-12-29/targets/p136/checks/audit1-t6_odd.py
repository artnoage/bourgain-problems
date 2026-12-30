# Optional remark: Theorem 3 with F even and u odd (Dirichlet).
# H_e = Lambda + Z4 + P(w) + P(w^-),  (w^-)_n = w_{-n}.  Check numerically (random points, 40 digits):
#  (1) at odd w the vector field dH_e/dconj(w_n), n>=1, equals the one of  K(w_+) = sum n^2 I_n + 2 lam (sum I)^2 - lam/2 sum I^2 + P(w_+)
#      in the variables w_n, n>=1 (only the mass term, which is harmless, differs from (4.4));
#  (2) the vector field is odd, so odd functions are invariant.
import random
from mpmath import mp, mpf, mpc, matrix
mp.dps=40
random.seed(1)
def setup(B,m):
    n=5*m+5
    fr=[1,3,5,7]+[2*i+2 for i in range(n)]+[m+2*B+1]; N=len(fr); cube=[-1,3,-3,1]
    kP={fr[i]:cube[i] for i in range(4)}
    K=[]
    for i in range(5*m-3):
        k={}
        for t in range(4):
            k[2*(i+t)+2]=k.get(2*(i+t)+2,0)-cube[t]; k[2*(i+5+t)+2]=k.get(2*(i+5+t)+2,0)+B*cube[t]
        K.append(k)
    Y=[{2*(5*m+a+t)+2:cube[t] for t in range(4)} for a in (0,1)]
    return fr,kP,K,Y,m+2*B+1
def z(k,w):
    r=mpc(1)
    for nu,c in k.items(): r*= (w[nu].conjugate()**c if c>0 else w[nu]**(-c))
    return r
def P(w,data,b,lam):
    fr,kP,K,Y,s=data
    W=z(kP,w).imag**2*(1+b*sum((z(k,w)**2).real for k in Y))+sum(z(k,w).imag**2 for k in K)
    return lam*abs(w[s])**2*W
def dbar(f,w,n):   # d/dconj(w_n) = (d_x + i d_y)/2 by central differences with small step
    h=mpf(10)**(-13)
    def g(d):
        v=dict(w); v[n]=v[n]+d; return f(v)
    return ((g(h)-g(-h))/(2*h)+1j*(g(1j*h)-g(-1j*h))/(2*h))/2
for (B,m,lam) in [(2,4,mpf(-1)),(3,4,mpf('0.7'))]:
    data=setup(B,m); fr=data[0]; b=mpf('0.3')
    wp={n:mpc(random.uniform(-1,1),random.uniform(-1,1)) for n in fr}
    w={}
    for n in fr: w[n]=wp[n]; w[-n]=-wp[n]
    def He(v):
        I={n:abs(x)**2 for n,x in v.items()}; M=sum(I.values())
        vm={n:v[-n] for n in v}
        return sum(n*n*i for n,i in I.items())+lam*M**2-lam/2*sum(i*i for i in I.values())+P(v,data,b,lam)+P(vm,data,b,lam)
    def Kp(v):
        I={n:abs(x)**2 for n,x in v.items()}; M=sum(I.values())
        return sum(n*n*i for n,i in I.items())+2*lam*M**2-lam/2*sum(i*i for i in I.values())+P(v,data,b,lam)
    e1=e2=mpf(0); big=mpf(0)
    for n in random.sample(fr,8)+[1,4,m+2*B+1]:
        a=dbar(He,w,n); c=dbar(Kp,wp,n); d=dbar(He,w,-n)
        e1=max(e1,abs(a-c)); e2=max(e2,abs(a+d)); big=max(big,abs(a))
    print('B,m,lam',B,m,lam,'max|dH_e-dK|',mp.nstr(e1,3),' max|odd defect|',mp.nstr(e2,3),' size',mp.nstr(big,3))
