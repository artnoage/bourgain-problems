"""T_j = f.p. int t^j (sigma+eps t-4t^3-t^4)^{-1/2} dt, Im sigma>0: size of T_0, T_1+pi, T_2-2pi; and the shift between the level coordinates of 4.3 and 4.4"""
import mpmath as mp
mp.mp.dps=30
def T(sig,eps):
    P=lambda t: sig+eps*t-4*t**3-t**4
    w=lambda t: 1j*mp.sqrt(-P(t))        # P+i0: sqrt(P)=i sqrt(-P), sqrt(-P) principal is wrong for P>0 => fix below
    def rt(t):
        p=P(t); s=mp.sqrt(p);            # Im p>0 on the real line: principal root lies in the first quadrant
        return s
    # t=+-exp(u) tails; finite part: t^j/w ~ -i t^{j-2}(1-2/t+...) ; y=1+t symmetric cut-off R in y
    R=mp.mpf(10)**7; sc=abs(sig)**(mp.mpf(1)/3); br=[-(R+1)]
    x=R
    while x>6: br.append(-x); x/=8
    br+= [-6,-4.5,-4,-3.5,-2]; x=mp.mpf(1)
    while x>sc: br.append(-x); x/=3
    br+=[-sc,-sc/2,0,sc/2,sc]; up=[]; x=mp.mpf(1)
    while x>sc: up.append(x); x/=3
    br+=up[::-1]+[2,6]; x=mp.mpf(48)
    while x<R: br.append(x); x*=8
    br.append(R-1); br=sorted(set(br)); J=[]
    for j in range(3):
        v=mp.quad(lambda t:(1+t)**j/rt(t),br,maxdegree=8)
        if j==2: v-=2*R/1j
        J.append(v)
    return J[0],J[1]-J[0],J[2]-2*J[1]+J[0]
for e in (0,):
    for k in (2,4,6,8):
        sig=mp.mpc(0,1)*mp.mpf(10)**-k; t=T(sig,mp.mpf(e)); print('sigma=1e-%di eps=%s'%(k,e),'T0*sigma^(1/6)',mp.nstr(t[0]*sig**(mp.mpf(1)/6),10),' (T1+pi)/sigma^(1/6)',mp.nstr((t[1]+mp.pi)/sig**(mp.mpf(1)/6),8),' (T2-2pi)/sigma^(5/6)',mp.nstr((t[2]-2*mp.pi)/sig**(mp.mpf(5)/6),8))
for e in (mp.mpf('0.1'),mp.mpf('0.01')):
    sig=mp.mpc(0,1)*5*e**1.5; t=T(sig,e); print('eps',e,'sigma=5 eps^1.5 i: T0 sigma^(1/6)',mp.nstr(t[0]*sig**(mp.mpf(1)/6),8),'T1+pi',mp.nstr(t[1]+mp.pi,5),'T2-2pi',mp.nstr(t[2]-2*mp.pi,5))
import sixfold as S
for e in ('0.1','0.01','0.001'):
    e=mp.mpf(e); q=S.ratio3(e)[1]; print('eps',e,'(sigma_1+sigma_2)/2 / eps^2 =',mp.nstr((q[0]+q[1])/2/e**2,8),' 1/144 =',mp.nstr(mp.mpf(1)/144,8),' (sigma_2-sigma_1)/2/eps^1.5',mp.nstr((q[0]-q[1])/2/e**1.5,8),'1/(3 sqrt3)',mp.nstr(1/(3*mp.sqrt(3)),8))
print('x0 = arg', mp.nstr(mp.arg(T(mp.mpc(0,1)*mp.mpf(10)**-8,mp.mpf(0))[0]*(mp.mpc(0,1)*mp.mpf(10)**-8)**(mp.mpf(1)/6))/mp.pi,10),'pi')
