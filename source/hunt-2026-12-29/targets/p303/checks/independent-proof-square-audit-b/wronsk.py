"""Independent check of c_11=0: Picard-Fuchs/Legendre identity for I_0=int S^{-1/2}dx."""
import mpmath as mp
from test52_t0 import phi_k
mp.mp.dps=40
def ser(m,l,th,N=130): return mp.fsum(phi_k(m,l,k)*th**k for k in range(N))
def I01(s,t):
    vs=mp.root(abs(s),6)*(1 if s>0 else mp.expj(mp.pi/6)); th=t/vs**4
    return ser(0,0,th)/vs, ser(1,0,th)*vs
for t in (mp.mpf('0.1'),mp.mpf('-0.1')):
    for s in (mp.mpf('0.4'),mp.mpf('-0.5'),mp.mpf('1.3')):
        a,b=I01(s,t); D=a*mp.conj(b)-b*mp.conj(a); d0=(D/(-2j)).real
        dpsi=mp.diff(lambda x: mp.im(mp.log(I01(x,t)[0])),s)
        d1=mp.diff(lambda x:I01(x,t)[0],s); d2=mp.diff(lambda x:I01(x,t)[1],s); De=6*(s*s-4*t**3)
        print("t",t,"s",s," d0=",mp.nstr(d0,20)," ODE res:",mp.nstr(abs(d1+(s*a+2*t*b)/De),3),mp.nstr(abs(d2-(2*t*t*a+s*b)/De),3)," identity:",mp.nstr(1/abs(a)**2+3*(s*s-4*t**3)/(t*d0)*dpsi,3))
# c_11 from the coefficients gamma_k and from the l_3 argument
A=[phi_k(0,0,k) for k in range(5)]
g0=1/A[0]; g1=-A[1]/A[0]**2; g2=A[1]**2/A[0]**3-A[2]/A[0]**2
c11=sum((1-mp.expj(mp.pi*(1-4*kp)/3))*mp.conj((g0,g1,g2)[2-kp])*(g0,g1,g2)[kp] for kp in range(3))
print("A_2 =",mp.nstr(A[2],5)," c_11 =",mp.nstr(c11,5))
