# Every numerical inequality of Sections 2, 6-10, in exact rational arithmetic or with mpmath (50 digits).
# Prints the lower bound for H_0 which each "H_0 large" condition needs.  Absolute constant C of (8.4) is computed explicitly.
from fractions import Fraction as Fr
from mpmath import mp, mpf, log, zeta, floor
mp.dps=50
l2=lambda x: log(x)/log(2)
al=Fr(5,4)**18; s=1/(4000*al); a=mpf(al.numerator)/al.denominator; S=1/(4000*a)
M=2*10**6; r=10**8; rs=Fr(1,2560)
ok=lambda name,cond: print(('ok   ' if cond else 'FAIL ')+name)
print('alpha =',a,' 1/s =',1/S)
ok('(6.2) sM/4 >= 2',            s*M/4>=2)
ok('(6.2) 587520 alpha < 3.27e7 < r/3', 587520*al<Fr(327,100)*10**7 and Fr(327,100)*10**7<Fr(r,3))
ok('1440*1.02*400 = 587520',     Fr(1440)*Fr(102,100)*400==587520)
ok('geometric factor 1/(1-1/alpha) <= 1.02', 1/(1-1/al)<=Fr(102,100))
ok('2/alpha <= 1/27',            2/al<=Fr(1,27))
ok('exponent 1/3-1/27-9/400 > 1/4+1/50', Fr(1,3)-Fr(1,27)-Fr(9,400)>Fr(1,4)+Fr(1,50))
ok('13/400-1 < 9/400-1/3',       Fr(13,400)-1<Fr(9,400)-Fr(1,3))
ok('648+32+16 = 696, 2*696=1392', 648+32+16==696 and 2*696==1392)
ok('50 s (5/4)^17 = 1/100',      50*s*Fr(5,4)**17==Fr(1,100))
ok('80 alpha s = 1/50',          80*al*s==Fr(1,50))
ok('1/50-1/8 < -1/100',          Fr(1,50)-Fr(1,8)<-Fr(1,100))
ok('(5/4)^i-1 >= i/4, i<=18',    all(Fr(5,4)**i-1>=Fr(i,4) for i in range(19)))
ok('7 rho <= 1/2, 160 r_* = 1/16, 4*4r_* = 1/160', 7*4*rs<=Fr(1,2) and 160*rs==Fr(1,16) and 16*rs==Fr(1,160))
ok('Lemma 7.1(a): room 1/100-1/160 > 0', Fr(1,100)-Fr(1,160)>0)
ok('Lemma 7.1(b): 1/16+2*1.01/100 <= 1/8', Fr(1,16)+2*Fr(101,100)/100<=Fr(1,8))
ok('Lemma 7.1(c): (17/16)/1.98+1/100 <= 1', Fr(17,16)/Fr(198,100)+Fr(1,100)<=1)
ok('Lemma 9.5: 7/16 >= 1/3',     Fr(7,16)>=Fr(1,3))
ok('Theorem: 1/5120 > 1/6000, 19/640 >= 1/40, 9/160 > 1/40', Fr(1,5120)>Fr(1,6000) and Fr(19,640)>=Fr(1,40) and Fr(9,160)>Fr(1,40))
ok('2*4^s<=3, 2(8e)^s<=3 for s=1/100', 2*mpf(4)**mpf('0.01')<=3 and 2*(8*mp.e)**mpf('0.01')<=3)
ok('step: 16+495+150 <= 1000',   16+495+150<=1000)
ok('step: 2^s*5+1/2<=6, 15.2<=16', mpf(2)**mpf('.01')*5+mpf(1)/2<=6 and 3*mpf(2)**mpf('.01')*5<=16)

need={}
# (6.7)
need['(6.7) L_0>=10']=200*l2(10)
# Lemma 6.1: 18 sum tau_n <= 1
def tau(H): 
    L=mpf(2)**(H/200); return 80*a*H/(L-2)
H=mpf(300)
while 18*sum(tau(H*a**n) for n in range(6))>1: H+=1
need['Lemma 6.1 18 sum tau_n<=1']=H
# Lemma 6.3: C_4 2^{-160 s H}<= min(2^{-40 s H},1/2);  C_3 from Lemma 2.2: C_2=160*8*sqrt3*125; beta=(16 l1l2l3l4)^(-1/2) Omega
C2=160*8*mp.sqrt(3)*125
# sum over the two letters (b,+),(b,-) of b beta: <= 2*(1/4)(0.99)^-2 (j1j2j3)^(-1/2) * C2 (j1j2j3)^(1/2)
C3=mpf(1)/2*mpf('0.99')**-2*C2
C4=(6*C3)**S*(64+16+4+1)
need['Lemma 6.3 E: C_4 2^{-120sH}<=1']=l2(C4)/(120*S)
need['Lemma 6.3 Q: C_4 2^{-160sH}<=1/2']=l2(2*C4)/(160*S)
# Lemma 7.1
need['Lemma 7.1(a) 2*2^{-20H}<=1/100-1/160']=l2(2/(mpf(1)/100-mpf(1)/160))/20
need['Lemma 7.1(b) 8*2^{-18H}/r_*<=1/100']=l2(800*2560)/18
# Prop 7.3 : c_0-dependent
# Prop 8.1 Step 1
need['Step 1: 2000*2^{21s}*6^17<=2^{19sH}']=l2(2000*mpf(2)**(21*S)*mpf(6)**17)/(19*S)
CQ=sum(16*mpf(2)**(2*S)*(6*mpf(2)**S)**i for i in range(18))   # sum of all 18 increments, exponent (19-40)
need['Step 1: sum incr<=2^{-n-2}, n=0']=l2(4*CQ)/(21*S)
CY=5*mpf(2)**S*(6*mpf(2)**S)**17                                 # C of (8.4)
need['(8.6) C^{1/s} 2^{-2H}<=1/18']=(l2(CY)/S+l2(18))/2
need['Step 3: sum_i Yhat_i<=1']=l2(18*CY)/(22*S)
need['Step 4: 2000 Delta^{4s} eps<=1']=l2(2000*mpf(2)**(4*S))/(36*S)
need['(8.8) F: 6*2^{-38sh}<=2^{-37sh}']=l2(6)/S
need['(1) 4*1100*2^{-6sh}<=1']=l2(4400)/(6*S)
need['(2) 4*7*2^{-9sh}<=1']=l2(28)/(9*S)
need['(3) 4*6*2^{-49sh}<=1']=l2(24)/(49*S)
need['(4) 4*2^{(1/50-1/8+1/100)H}<=1']=2/(mpf(1)/8-mpf(1)/50-mpf(1)/100)
need['Lemma 9.2: 2^{-37sH/4}<=1/2']=4/(37*S)
need['Lemma 9.1: eps_0<=1/8']=3/(37*S)
need['Lemma 9.3: 8*2^{-37H}<=2^{-36H}']=3
need['final: 3 mu^{1/5120}<=mu^{1/6000}']=l2(3)/(mpf(1)/5120-mpf(1)/6000)/640
print()
for k,v in sorted(need.items(),key=lambda t:-t[1]): print('%-45s H_0 >= %s'%(k,mp.nstr(v,8)))
Hm=max(need.values()); print('\nlargest absolute condition: H_0 >= %s, i.e. mu_0 <= 2^-%s'%(mp.nstr(Hm,8),mp.nstr(640*Hm,6)))
print('c_0-conditions: H_0>=400 log2(1+r_*/c_0) <=> mu<=(1+r_*/c_0)^-%d ;  H_0>=50 log2(1392/c_0) <=> mu<=(c_0/1392)^%d'%(400*640,50*640))
