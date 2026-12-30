# exact bookkeeping (Fractions) of all exponent inequalities in Propositions 1-4 of the audited text
from fractions import Fraction as F
import itertools, random
random.seed(3)
def check(name,cond):
    if not cond: raise AssertionError(name)
def prop2(p,eps,kappa):
    # rho0 = varrho^{eps/(64p)}
    r0=eps/(64*p)
    e=-p-p*r0+(p+eps/8)/2+(p-eps/16)/2
    check("P2 main exponent = eps/64",e==eps/64)
    e5max=kappa*eps/(128*p)
    check("P2 event",kappa*r0-e5max==kappa*eps/(128*p))
    check("P2 combined", eps/64>=kappa*eps/(128*p))
def prop3(p,kappa,w):
    om0=min(kappa/2000,F(1,100)); om=w*om0
    a=-2*p+p*(1-F(1,64*p))+F(1,2)+(p-F(1,4))-F(1,16)
    check("P3 Lemma2(ii) exponent = 11/64",a==F(11,64))
    check("P3 2om<11/64",2*om<F(11,64))
    check("P3 fourfold event",kappa/96-om0>8*om)
    check("P3 alpha",F(1,8)-2*F(1,96)==F(5,48) and F(5,48)>F(1,12))
    check("P3 L1 usable",F(1,8)-F(1,96)>0)
    check("P3 c+delta",F(1,8)>F(5,48))
def prop1(p,eps,eta):
    c6=e0=eps/(8*p)
    check("P1 volume",p*(c6+e0)==eps/4)
    # e5 <= c6*eta/2
    e5=c6*eta/2
    check("P1 pairs",c6*eta-e5==c6*eta/2)
    check("P1 (a) room",eps/4<eps)
    check("P1 count F",(p-eps/4)-(p+eps/8)==-3*eps/8)
    check("P1 (b) room",3*eps/8<eps)
def prop4(p,eta,kappa,k1,e51,e52,e53,om):
    a=F(1,64*p*(k1+3)); epp=e51/4; e2=min(epp,a*eta)/8
    ep=min(om,a,e51/4,e52/4,a*eta/8); e7=min(e53,ep)/4
    om0=min(kappa/2000,F(1,100)); e5=min(e51,e52,e53,om0,a*eta/2)/4
    w=lambda j:1-(j+1)*a; th=lambda j:1-(j+F(1,2))*a
    check("P4 om<=om0",om<=om0)
    # step 0
    check("S0 mass of R",ep-e7>=ep/2 and 1-ep/2>=1-a/2)
    check("S0 R ball masses",e5+e7<=e53/2)
    check("S0 V_i in V(nu0)",ep<=om and 1-a/2>=F(1,2))
    check("S0 support in w0",1-a/2>w(0))
    for j in range(k1):
        check("S1 w_{j+1} dominates",w(j)>w(j+1) and th(j+1)>w(j+1) and w(j)>=w(j+1)+a)
        check("S1 w/theta",w(j)-th(j+1)==a/2)
        check("S1 e2 width",1-e2>=w(j))
        check("S1 slab scale",w(j)>=a/2 and a/2<=1)
    check("S1 Prop1 hypotheses",epp+e5<=e51/2 and ep+e5<=e51/2)
    check("S1 slab mass",a*eta/2-ep-e5>=a*eta/4)
    check("S1 e2",e2<epp/2 and e2<a*eta/4)
    check("S1 Prop2 hypotheses",ep+e5<=e52/2 and e5<=e52)
    check("S3 w_{k1}",w(k1)>=1-F(1,64*p))
    check("S3 theta",th(k1)>=1-F(1,64) and th(k1)>F(1,13))
    check("S3 1/12>1/13",F(1,12)>F(1,13))
    check("e2,ep/2 in (0,1/2]",0<e2<=F(1,2) and 0<ep/2<=F(1,2))
n=0
for p in range(1,8):
    for _ in range(300):
        eta=F(random.randint(1,1000),1000); kappa=F(random.randint(1,999),1000); eps=F(random.randint(1,500),1000)
        prop1(p,eps,eta); prop2(p,eps,kappa); prop3(p,kappa,F(random.randint(1,100),100))
        om=min(kappa/2000,F(1,100))*F(random.randint(1,1000),1000)
        prop4(p,eta,kappa,random.randint(1,500),*[F(random.randint(1,999),1000)*F(1,10)**random.randint(0,6) for _ in range(3)],om); n+=1
print("all exponent inequalities hold;",n,"random parameter sets")
# induction coefficient in (3.10): c_1=1, c_n=1+sqrt(c_{n-1}) <= n
import math
c=1.0
for m in range(2,2000):
    c=1+math.sqrt(c); assert c<=m
# the exact induction with c_{n}=n: 1+sqrt(n-1)<=n
assert all((m-1)**2>=m-1 for m in range(2,2000)); print("(3.10) coefficient ok; optimal limit",c)
