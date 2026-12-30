# Independent rigorous check of (S4) (no threshold resonance), ball arithmetic (python-flint, arb), with proved tail bound.
# x=(1-tanh 2y)/2, d/dy=-4x(1-x)d/dx, w=4x(1-x). Solutions of (E_0): (p,q)=sum (a_n,b_n) x^{al+n}, be_n=al+n:
#  16 be_n^2 a_n    =16(2be_{n-1}^2+be_{n-1})a_{n-1}-16(be_{n-2}^2+be_{n-2})a_{n-2}-4(9a_{n-1}+6b_{n-1})+4(9a_{n-2}+6b_{n-2})
#  (16be_n^2-2) b_n = the same with a<->b in the first two terms and (6a+9b) in the last two.
# f1: al=0,(a0,b0)=(1,0) (bounded, ->e_1);  f3: al=sqrt2/4,(a0,b0)=(0,1) (decaying). y=0 is x=1/2.
# Tail: with D_n=be_n a_n-be_{n-1}a_{n-1}, E_n=be_n D_n the recursion reads E^a_n-E^a_{n-1}=S_{n-2}-S_{n-1}, S=(9a+6b)/4,
#  E^b_n-E^b_{n-1}=b_n/8+T_{n-2}-T_{n-1}, T=(6a+9b)/4.  Hence for M=max(|a|,|b| at m-1,m; 2|E^a_m|/be_m, 2|E^b_m|/be_m) and
#  7.5/be_m+1/8+1/2<1 one gets |a_n|,|b_n|<=M for all n>=m (maximum argument), so the tails are <= M 2^{-m} and M 2^{-m}(be_m+2).
from flint import arb,ctx
ctx.prec=400
def sol(al,a0,b0,m=300):
    be=lambda n: al+n
    a=[arb(a0)];b=[arb(b0)]
    for n in range(1,m+1):
        b1=be(n-1); c=16*(2*b1*b1+b1)
        ra=c*a[n-1]-4*(9*a[n-1]+6*b[n-1]); rb=c*b[n-1]-4*(6*a[n-1]+9*b[n-1])
        if n>=2:
            b2=be(n-2); c=16*(b2*b2+b2)
            ra+=-c*a[n-2]+4*(9*a[n-2]+6*b[n-2]); rb+=-c*b[n-2]+4*(6*a[n-2]+9*b[n-2])
        a.append(ra/(16*be(n)**2)); b.append(rb/(16*be(n)**2-2))
    Ea=be(m)*(be(m)*a[m]-be(m-1)*a[m-1]); Eb=be(m)*(be(m)*b[m]-be(m-1)*b[m-1])
    M=max(float(abs(z).upper()) for z in (a[m-1],a[m],b[m-1],b[m],2*Ea/be(m),2*Eb/be(m)))*1.0001
    assert 7.5/m+1/8+1/2<1
    h=arb(1)/2; t0=arb(M)*h**m; t1=t0*(m+3)
    X=lambda c:(h**al)*(sum((c[n]*h**n for n in range(m+1)),arb(0))+arb(0,float(t0.upper())*1.0001))
    DX=lambda c:-2*(h**al)*(sum((be(n)*c[n]*h**n for n in range(m+1)),arb(0))+arb(0,float(t1.upper())*1.0001))
    return X(a),X(b),DX(a),DX(b),M
f1=sol(arb(0),1,0); f3=sol(arb(2).sqrt()/4,0,1)
Dm=f1[0]*f3[1]-f1[1]*f3[0]; Dp=f1[2]*f3[3]-f1[3]*f3[2]
print('tail constants M:',f1[4],f3[4])
print('Delta_-(0) in',Dm.str(30)); print('Delta_+(0) in',Dp.str(30))
print('nonzero proved:',not Dm.contains(0),not Dp.contains(0))
