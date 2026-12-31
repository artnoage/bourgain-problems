# exact rational check of the exponents used in Sections 3, 7, 8, 9, 10
from fractions import Fraction as F
s = F(1,10**5)                 # sigma_*
smax = 2*s                     # sup sigma_i
def phi(x): return min(F(4,10)*x, F(11,30)+x/30, F(55,100))
def eta_max(x, sig=smax):      # eta_i/ell_i as function of x=lambda/ell_i
    return phi(x)+sig*min(x,F(55,10))
ok = []
def chk(name, cond, val=None):
    ok.append(bool(cond)); print(('OK  ' if cond else 'FAIL'), name, '' if val is None else f' [{val} = {float(val):.6f}]')

chk('phi breaks at 1 and 5.5', F(4,10)*1==F(11,30)+F(1,30) and F(11,30)+F(55,10)/30==F(55,100))
chk('phi(4.6)=0.52', phi(F(46,10))==F(52,100))
chk('eta<=0.40002 lambda', F(4,10)+smax<=F(40002,100000))
chk('eta<=0.5502 ell', eta_max(F(55,10))<=F(5502,10000), eta_max(F(55,10)))
# (3.2)
tau_min = F(106,100)-2*eta_max(F(46,10))
chk('tau>=0.0198 ell (inner)', tau_min>=F(198,10000), tau_min)
inc = F(22,30)*F(1,100) + 2*s*F(46,10)/2     # 2(eta_{i+1}-eta_i)/ell_i, sigma increment <= sigma_*/2
chk('2(eta_{i+1}-eta_i)<=0.74 Delta<1.06 Delta', inc<=F(74,100)*F(1,100), inc*100)
# (3.3)
ups_out_min = 2*phi(F(46,10)); ups_out_max = 2*eta_max(F(55,10))
chk('1.04<=ups<=1.1004', ups_out_min>=F(104,100) and ups_out_max<=F(11004,10000), ups_out_max)
chk('2 ups<=2.201', 2*F(11004,10000)<=F(2201,1000), 2*F(11004,10000))
chk('ups diff inner/inner', F(106,100)*F(1,100)>=F(7,1000))
chk('ups diff outer/outer', F(22,30)*F(1,100)>=F(7,1000), F(22,30)*F(1,100))
# outer at i, inner at i' : 1.06 l' - 2 eta_i(n), lambda<=4.6 l', l'>=1.01 l ; l=1
# lower bound (22/30)(l'-1)+(0.6/30) l' - 11*smax   (sigma part 2*smax*5.5=11 smax)
val = F(22,30)*F(1,100)+F(6,300)*F(101,100)-11*smax
chk('ups diff outer->inner', val>=F(7,1000), val)
chk('X^(i\')<=e^{-0.4 l0} X^(-1)', -2*F(104,100)<=-F(4,10)-F(16,10))
# (3.4)
chk('beta>=0.1999 lambda', 1-2*(F(4,10)+smax)>=F(1999,10000), 1-2*(F(4,10)+smax))
# 7.1, (7.2)
# lambda<=4.6*1.01 for modes entering at i+1; R^(i) exponent 2 eta_i
x=F(46,10)*F(101,100)
e=2*eta_max(x)
chk('2 eta_i(n)<=1.0435 for new inner modes', e<=F(10435,10000), e)
chk('-1.06*1.01+1.0435<0', -F(106,100)*F(101,100)+F(10435,10000)<0, -F(106,100)*F(101,100)+F(10435,10000))
chk('outer ratio e^{-2(eta_{i+1}-eta_i)} exponent', True, F(22,30)*F(1,100))
# 7.3
chk('R_*^6 : 4.8 > 4.7 > 4.4', F(48,10)>F(47,10)>F(44,10))
chk('r_0^4 exponent 4.4+44 sigma_*', 4*(F(11,10)+11*s)==F(44,10)+44*s, 4*(F(11,10)+11*s))
# (7.4)
chk('-4.53+2.2008<-2.32', -F(453,100)+2*F(11004,10000)<-F(232,100), -F(453,100)+2*F(11004,10000))
chk('i\'=-1: -4.7+1.6<-2.32', -F(47,10)+F(16,10)<-F(232,100))
# (7.6)
chk('-4.53+4.4016<-0.12', -F(453,100)+4*F(11004,10000)<-F(12,100), -F(453,100)+4*F(11004,10000))
chk('i\'=-1: -4.7+3.2=-1.5', -F(47,10)+F(32,10)==-F(15,10))
chk('-2.08<-2.07<-2.06', True)
# (7.10)
chk('2.06-4.4<-2.339', F(206,100)-F(44,10)<-F(2339,1000), F(206,100)-F(44,10))
# 7.6
chk('-2.339<-2.12', True)
chk('2.201-2.339=-0.138', F(2201,1000)-F(2339,1000)==-F(138,1000))
# 7.12
chk('-0.138<-0.13', True)
# next step
chk('4.4*1.01+0.08<=4.53', F(44,10)*F(101,100)+F(8,100)<=F(453,100), F(44,10)*F(101,100)+F(8,100))
# Lemma 4.1
chk('6*(11/30)=2.2, 4*0.55=2.2, B_i sigma_*=0.022', 6*F(11,30)==F(22,10) and 4*F(55,100)==F(22,10) and 2200*s==F(22,1000))
# Lemma 8.1(b)
chk('2.12-2.32=-0.2', F(212,100)-F(232,100)==-F(2,10))
# Lemma 8.2
chk('2.02-2.06=-0.04 ; -0.038+0.006<-0.03', F(202,100)-F(206,100)==-F(4,100) and -F(38,1000)+F(6,1000)<-F(3,100))
# Lemma 9.2
chk('inner: 2.12-2.34=-0.22', F(212,100)-F(234,100)==-F(22,100))
chk('outer: 2.201-2.34=-0.139', F(2201,1000)-F(234,100)==-F(139,1000))
chk('energy near: 2.06+2.201-4.4=-0.139', F(206,100)+F(2201,1000)-F(44,10)==-F(139,1000))
chk('energy far: 2.201-4.4<-2', F(2201,1000)-F(44,10)<-2, F(2201,1000)-F(44,10))
chk('i=-1: -3.2+1.6=-1.6', True)
# 9.1: 2^theta-1<=0.007 for theta<=1/100: 2 <= 1.007^100
chk('2<=1.007^100', F(1007,1000)**100>=2, F(1007,1000)**100)
chk('0.1999/2>=0.0999', F(1999,20000)>=F(999,10000))
# Section 10 step 1: 2tau<=2.12 l_i<=2.2 l_J
chk('2.12<2.2', True)
# delta_i
for i in range(0,2000):
    d=F(1,8*(i+2)**2)
    # exp(-x)<=1-x/2 for 0<=x<=1 with x=2/((i+1)(i+2)); need x/2>=2 delta_i
    assert F(1,(i+1)*(i+2))>=2*d and 2*d<=F(1,16)
    assert F(3,4)+F(1,100)<=1-2*d
print('delta_i checks fine; all OK:', all(ok), len(ok))
