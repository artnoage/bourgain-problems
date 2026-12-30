# Exact/interval check of all numerical inequalities of the paper, and list of all lower bounds for H_0.
from fractions import Fraction as Fr
from mpmath import iv, mpf, mp
mp.dps=60; iv.dps=60
def I(x):
    if isinstance(x,Fr): return iv.mpf(x.numerator)/iv.mpf(x.denominator)
    return iv.mpf(x)
def log2(x): return iv.log(I(x))/iv.log(iv.mpf(2))
def lt(a,b,msg):       # rigorous a<b for intervals
    a=a if hasattr(a,'b') else I(a); b=b if hasattr(b,'b') else I(b)
    ok=a.b<b.a; print(("OK  " if ok else "FAIL"),msg, " [%s < %s]"%(mp.nstr(mpf(a.mid),12),mp.nstr(mpf(b.mid),12))); return ok
al=Fr(5,4)**18; s=1/(4000*al); M=2*10**6; r=10**8; rs=Fr(1,2560)
print("alpha =",al," = %.8f"%float(al),"  1/s = %.4f"%float(1/s))
assert all([
 lt(al,Fr(5552,100),"alpha<55.52"), lt(Fr(55),al,"alpha>55"),
 lt(8/s,Fr(178,100)*10**6,"8/s<1.78e6"), lt(Fr(2)-Fr(1,10**9),s*M/4,"sM/4>=2 (value)"),
 lt(587520*al,Fr(327,100)*10**7,"587520 alpha<3.27e7"), lt(Fr(327,100)*10**7,Fr(r,3),"3.27e7<r/3"),
 lt(1/(1-1/al),Fr(102,100),"1/(1-1/alpha)<1.02"),
])
print("1440*1.02*400 =",Fr(1440)*Fr(102,100)*400, "; 80*18=",80*18, "; 80 alpha s =",80*al*s,"; 50 s (4/5) alpha=",50*s*Fr(4,5)*al)
print("H_0=(1/640)log2(1/mu): 80/640=",Fr(80,640)," 160/640=",Fr(160,640)," 36/640=",Fr(36,640)," 19/640=",Fr(19,640)," (1/8)/640=",Fr(1,8*640))
# Section 2
rho=4*rs
lt(4*rho,Fr(1,2)+Fr(1,10**9),"4rho<=1/2"); lt(10*rho,Fr(1),"10rho<=1"); lt(7*rho,Fr(1,2),"7rho<=1/2")
print("4rho=",4*rho,"(1/160)  (10rho)^2=",(10*rho)**2,"  160 r_*=",160*rs)
lt(I(1)/iv.sqrt(1-I(Fr(1,4096))),I(2),"|c_j|<=2"); lt(I(Fr(4))/(iv.pi),I(2),"4/pi<=2")
# zeta(3/2)<=3 : partial sum + integral
z=sum(I(1)/(iv.mpf(n)*iv.sqrt(iv.mpf(n))) for n in range(1,200))+2/iv.sqrt(iv.mpf(199)); lt(z,I(3),"zeta(3/2)<=3")
# Section 4/5
two=iv.mpf(2); S=I(s); ln2=iv.log(two)
def p2(x): return iv.exp(x*ln2)
lt(2*iv.exp(I(Fr(1,100))*iv.log(8*iv.e)),I(3),"2(8e)^{1/100}<=3"); lt(2*p2(I(Fr(2,100))),I(3),"2*4^s<=3 at s=1/100")
c=p2(I(Fr(1,100)))
lt(c+3,I(5),"2^s+3<=5"); lt(15*c,I(16),"3*2^s*5<=16"); print("   2*(3*5)^2*11/10 =",2*225*Fr(11,10),"; sum 16+495+150=",16+495+150,"<=1000")
lt(5*c+I(Fr(1,2)),I(6),"5*2^s+1/2<=6"); lt(I(Fr(15,2000)),I(Fr(1,2)),"3f<=1/2"); lt(1+c*I(Fr(1,2000)),I(Fr(11,10)),"2^s eps+1<=11/10")
# Section 7
lt(Fr(17,16)/(2*Fr(99,100))+Fr(1,100),Fr(1),"(17/16)/1.98+1/100<=1"); lt(Fr(1,16)+Fr(2*101,100*100),Fr(1,8),"1/16+2*1.01/100<=1/8")
print("   7/16-2/16 =",Fr(7,16)-Fr(2,16),">=1/4; ratio high/low = ",Fr(2,7),"<1/3")
print("   648+32+16=",648+32+16,"; 2*696=",2*696)
lt(2/al,Fr(1,27),"2/alpha<1/27"); lt(Fr(1,4)+Fr(1,50),Fr(1,3)-Fr(1,27)-Fr(9,400),"1/3-1/27-9/400>1/4+1/50")
lt(Fr(13,400)-1,Fr(9,400)-Fr(1,3),"13/400-1<9/400-1/3")
print("""\nLOWER BOUNDS FOR H_0 (each one is monotone: true for all larger H_0, all n>=0, all i)""")
T=[]
def need(name,where,x,c0=False): T.append((name,where,x))
# x = interval enclosing the threshold
LL=lambda v: log2(v)
invs=I(1/s)
C1=16*p2(19*S)*I(6)**17        # constant in Step 1 for Q
CY=5*p2(18*S)*I(6)**17         # constant in (8.4)
need("L_0>=10","(6.7)",200*LL(10))
need("2*2^{-20H0}+1/160<=1/100","L7.1(a)",(-LL(Fr(1,100)-Fr(1,160))+1)/20)
need("8*2^{-18H0}/r_*<=1/100","L7.1(b)",LL(800*2560)/18)
need("3 r_* 2^{-m_n}<=2^{-2H_n}","L7.1(c)",I(0))
need("L 2^{-2H}<=2^{-H}","P7.3 Step 0",I(0))
need("2*2^{-H}+2^{-H/3}/50<=2^{-H/3}","P7.3 2b",Fr(3,2)*1*LL(Fr(100,49)) if False else I(Fr(3,2))*LL(Fr(100,49)))
need("2*2^{-160H0}<=1/2 (xi_j<=1/2)","L6.1, 10.1",I(Fr(2,160)))
need("2000*Delta^{4s}x_i<=1","P8.1 Step 1",(LL(2000)+21*S+17*LL(6))*invs/19)
need("18*Ci*2^{-21sH_n}<=2^{-n-2}, n=0","P8.1 Step 1",(LL(18*C1.b)+2)*invs/21)
need("C^{1/s}2^{-22H}<=2^{-20H}/18","(8.6)",(LL(CY.b)*invs+LL(18))/2)
need("sum_i [[Yhat_i]]<=1","P8.1 Step 3",LL(18*CY.b)*invs/22)
need("2000 Delta^{4s} 2^{-40sH}<=1","P8.1 Step 4",(LL(2000)+4*S)*invs/36)
need("5*4^s 2^{-38sH}<=2^{-37sH}","(8.8)",(LL(5)+2*S)*invs)
need("1100*2^{-56sH}<=2^{-50sH}/4","Step 4 (1)",LL(4400)*invs/6)
need("7*2^{-59sH}<=2^{-50sH}/4","Step 4 (2)",LL(28)*invs/9)
need("6*2^{-99sH}<=2^{-50sH}/4","Step 4 (3)",LL(24)*invs/49)
need("2^{(1/50-1/8)H}<=2^{-H/100}/4","Step 4 (4)",I(2/(Fr(1,8)-Fr(1,50)-Fr(1,100))))
need("sum_n 2^{-H_n/8}<=2*2^{-H_0/8}","(8.9)",I(8)/I(al-1))
need("eps_0=2^{-37sH_0}<=1/8 (for L9.1)","L9.2",3*invs/37)
need("eps_{l+1}/eps_l<=1/2","L9.2",4*invs/37)
need("2(rho_{l+1}/rho_l)^s eps_{l+1}<=1/4","L9.2",3*invs/(37*I(Fr(5,4))+20))
need("4 sum f_l<=2^{-36H0}","L9.3",I(3))
need("3*2^{-H0/8}<=mu^{1/6000}","Sect.10",LL(3)/I(Fr(1,8)-Fr(640,6000)))
need("2 mu^{9/160}<=mu^{1/40}","(iii)",I(1)/I(640*(Fr(9,160)-Fr(1,40))))
# Lemma 6.1(a): 18 sum_n tau_n <= 1, tau_n=80 alpha H_n/(2^{H_n/200}-2); smallest integer H_0 for which it holds (the sum is decreasing in H_0 for H_0>=300)
def tausum(h):
    tot=iv.mpf(0); H=iv.mpf(h)
    for n in range(60):
        tot+=80*I(al)*H/(p2(H/200)-2); H=H*I(al)
        if H.a>1e7: break          # remaining terms are < 2^{-40000}
    return 18*tot+iv.mpf('1e-1000')
h=300
while not tausum(h).b<=1: h+=1
need("18 sum tau_n<=1","L6.1(a)",I(h))
# Lemma 6.3: explicit C_2, C_3, C_4 from the proofs. C_2=160*8*sqrt3*125; sum_b [b] betabar <= 2*(1/4)*(0.99)^{-2} C_2=:C_3; C_4=(64+16+4+1)(6 C_3)^s
C2=160*8*iv.sqrt(iv.mpf(3))*125; C3=C2/(2*I(Fr(99,100))**2); C4=85*iv.exp(I(s)*iv.log(6*C3))
print("   C_2 = %.6g, C_3 = %.6g, C_4 = %.6g"%(float(C2.b),float(C3.b),float(C4.b)))
need("C_4 2^{-160sH0}<=2^{-40sH0}","L6.3",LL(C4)*invs/120)
need("C_4 2^{-160sH0}<=1/2","L6.3",(LL(C4)+1)*invs/160)
T.sort(key=lambda t:float(t[2].mid))
for n_,w,x in T: print("  %-42s %-14s H_0 >= %.6g"%(n_,w,float(x.b)))
print("max absolute threshold: H_0 >= %.7g ; mu_0 <= 2^-%.4g"%(float(T[-1][2].b),640*float(T[-1][2].b)))

print("""\nBounds which depend on c_0 (only these two):
  (6.7)      q_0>=1+r_*/c_0        : H_0>=400 log2(1+r_*/c_0), i.e. mu<=(1+r_*/c_0)^-%d
  Prop. 7.3  2^{H_0/50}>=1392/c_0  : H_0>=50 log2(1392/c_0),   i.e. mu<=(c_0/1392)^%d"""%(640*400,640*50))
