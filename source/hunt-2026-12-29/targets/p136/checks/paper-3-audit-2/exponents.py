# Exact table of all exponents used in Sections 5-7.  eta = eps^2.  Every quantity is eta^x * L^y * exp(...); we check the inequalities used.
from fractions import Fraction as F
import itertools
def params(d,dc,tau):
    mu1=F(2) if dc else F(d+1); mu2=F(1) if dc else max(F(d+1,2),F(d-1))
    sig=4*tau*mu1; s2=sig+F(d,2)+1; s1=s2+mu2*d/2
    return mu1,mu2,sig,s2,s1
fails=[]
def chk(name,cond):
    if not cond: fails.append(name)
rows=[]
for d in range(1,8):
  for dc in (True,False):
    if d==1 and not dc: continue
    for tau in (F(1),F(2),F(d*(d+1),2)):
      for nu in ((2,3) if dc else (2,)):
        mu1,mu2,sig,s2,s1=params(d,dc,tau)
        chk("s1 formula",s1==4*tau*mu1+(mu2+1)*d/2+1)
        for pd in (1,5,50):                     # p_d unknown: rho=1/(4(p_d+1))
          rho=F(1,4*(pd+1))
          c0=2*tau*nu*(nu+1)+4*tau+2*tau*nu*2+2 # generous bound for the exponents c_0 of the finitely many O*(1)
          s0=max(2*s1,128*d/rho,51*64*c0/rho)
          for s in (s0,2*s0,7*s0+F(1,3)):
            n=64/(rho*s); n1=n/4               # N=eta^{-n}, N1=eta^{-n1}
            # (5.4) highN
            chk("N1^{-rho/2(s-d/2)}<=eta^4", n1*rho/2*(s-F(d,2))>=4)
            chk("highN middle", 1-nu-F(1,2)+4>=F(1,2)); chk("highN last", nu+1-nu-F(1,2)>=F(1,2))
            chk("O*(1)<=eta^{-1/50}", n*c0<F(1,50)); chk("eta D^nu", 1-n*2*tau*nu>0)
            # Lemma 5.2
            z=n*(s-F(d,2)); chk("N^{-(s-d/2)}<=eta^{64/rho-1/2}", z>=64/rho-F(1,2)); chk("zeta", 1-F(1,50)+z>=64/rho-1)
            # (5.7) Lambda: eta^{nu+1} O* ; N^2 zeta
            chk("Lamb", 1-F(1,50)>F(9,10) and 64/rho-1-2*n>nu+F(9,10))
            # Prop 5.4: N1^{2s} zeta
            chk("N1^{2s}=eta^{-32/rho}", n1*2*s==32/rho); chk("mid zeta", 64/rho-1-n1*2*s>=255)
            chk("Prop 5.5 N1^{-s}", n1*s==16/rho)
            # Lemma 5.3 : sigma+m = s-d/2-1 ; sums converge
            m=s-s2; chk("sig+m",sig+m==s-F(d,2)-1 and m>0)
            # Prop 6.2 / 6.3
            r_lo,r_hi=F(1,4),F(1,8)
            chk("E3", nu-1+nu>=nu+1); chk("G,g", nu-1>=F(9,10)); chk("eta^{.9}<=eta^{.4}r^2",F(9,10)>=F(4,10)+2*r_lo)
            chk("eta^{nu+.9}/r<=r eta^{nu+.4}", F(9,10)-2*r_lo>=F(4,10))
            # Prop 6.5: T<=eta^{-nu-.1}
            chk("5 eta^{nu+.4}t", F(4,10)-F(1,10)==F(3,10)); chk("P>=eta^{1/100} beats eta^{1/8}",F(1,100)<F(1,8))
            # Section 7 (b): powers of L
            tb=(s-s1)/mu2
            chk("(b) confinement L-power", tb-(s-s2)/mu2+F(d,2)==0)
            chk("(b) part III L-power", tb-(s-s2)/mu2==-F(d,2))
            chk("(b) part I", 2*s+F(d,2)-2-F(d,2)-2*(s-1)==0)
            for sp in (F(0),s/2,s): chk("(b) actions", 2*sp-2-2*(s-1)==-2*(s-sp))
            # (a): Y=P^{-1/(4s)}, P>=eta^{1/100}
            chk("(a) Y<=N1", F(1,400)/s<n1); chk("(a) II", 1-2*s/(4*s)==F(1,2)); chk("(a) III", (s-s2)/mu2>=s/(2*mu2)); chk("(a) III b", 1/(4*s)*s/(2*mu2)==1/(8*mu2))
            chk("(a) Hoelder", s+1-2*sig>d); chk("(a) eta^{1/2}<=P^50", F(1,2)>=F(50,100))
            # (c)
            c8=F(1,20*7**d); d1=c8/(16*(d+1)); y=c8/(2*s)
            chk("(c) T", d1<=F(1,10)); chk("(c) one step", F(9,10)-d1-r_lo>=F(6,10)); chk("(c) 2eta^.6<<r^2", F(6,10)>2*r_lo)
            chk("(c) 2a'c4^d 7^-d >1/4 7^-d = 5 c8", F(1,4)/7**d==5*c8)
            chk("(c) T_L", 2*c8<min(3*c8,F(1,8),F(9,10)-d1)); chk("(c) Y<=N1", y<n1)
            chk("(c) II", -y*(2*s)+2*c8==c8 and c8>2*d1); chk("(c) III", -d1+y*s/(2*mu2)>=3*d1 and mu2<=d+1); chk("(c) I", F(1,8)>2*d1)
            rows.append((d,"DC" if dc else "A12",nu,tau,pd,float(s0)))
print("cases:",len(rows)," failed inequalities:",sorted(set(fails)))
print("%3s %4s %3s %6s | %5s %5s %7s %7s %7s | delta=2delta_1"%("d","tor","nu","tau","mu1","mu2","sigma","s2","s1"))
for d in range(1,6):
  for dc in (True,False):
    if d==1 and not dc: continue
    tau=F(max(1,d*(d+1)//2)); mu1,mu2,sig,s2,s1=params(d,dc,tau); c8=F(1,20*7**d)
    print("%3d %4s %3s %6s | %5s %5s %7s %7s %7s | %s"%(d,"DC" if dc else "A12","2,3" if dc else "2",tau,mu1,mu2,sig,s2,s1,2*c8/(16*(d+1))))
