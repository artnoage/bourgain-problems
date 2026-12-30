# exact rational check of all exponent conditions of Sections 7-12, for a grid of p in (2,4)
from fractions import Fraction as F
import itertools
def check(p):
    q=p/2
    c_nu=(2-q)/100; c_b=c_nu/64
    cprime=28*c_nu/(q-1); c6=c_b/8; e1=(q-1)/4*c6; c5=(q-1)/8*e1; c3=c5/8
    ccut=c3/256; e2=(4-p)/4*ccut; c0=(q-1)/16*e2; c1=c0/3
    a=F(1,2)-F(1,2**12)
    q1=(q+2)/2
    ok={}
    seq=[c6,e1,c5,c3,ccut,e2,c0,c1]
    ok['decreasing']=all(x>y>0 for x,y in zip(seq,seq[1:]))
    # (7.1)
    ok['7.1a']=0<c5<=c_nu/2**8
    ok['7.1b']=cprime>=28*c_nu/(q-1)
    # (10.1)
    ok['10.1a']=c5<=c_nu/2**8
    ok['10.1b']=e1+2*c5+2*c6+4*c1<c_b
    ok['10.2a']=c6*(q-1)>c5+e1+4*c1
    ok['10.2b']=e1*(q-1)>q*c5+4*c1
    ok['10.3a']=ccut*(4-p)>4*c0+2*e2+4*c1
    ok['10.3b']=e2*(q-1)>p*c0+4*c1
    ok['10.3c']=2*(q-1)>e2+p*c0+4*c1
    # identities named in the text
    ok['id']= c_b==8*c6 and c6*(q-1)==4*e1 and e1*(q-1)==8*c5 and ccut*(4-p)==4*e2 and e2*(q-1)==16*c0 and 4*c1==F(4,3)*c0
    # section 7
    ok['7 mu1: 10c_nu<=1/10']=10*c_nu<=F(1,10)
    ok['7 step0: alpha^-(2-q)=nu^100']=(2-q)==100*c_nu
    ok['7 step1: q/2-1/4>=1/4']=q/2-F(1,4)>=F(1,4)
    ok['7 step5: 100-3-20=77']=True
    ok['7 step6: 10q-4>=1']=10*q-4>=1
    ok['7 step7: c_prime(q-1)/2>=14c_nu']=cprime*(q-1)/2>=14*c_nu
    ok['7 stage2: 81 c_nu<1-2c5']=81*c_nu<1-2*c5
    ok['7 stage1 exponent']=(1-c5)*q1-(q1-q)>=q-2*c5
    ok['7 final a']=-c_nu/8+4*c5<=-c_nu/64
    ok['7 final b']=-c_nu/16+2*q*c5<-c_nu/64
    ok['7 final c']=q*c_nu>=c_nu/64
    # section 11
    ok['4c0<c3']=4*c0<c3
    ok['c3<c5']=c3<c5
    ok['N0 adm']=p*c0>=c1
    ok['qc3<=2c3<c5']=q*c3<=2*c3<c5
    ok['blocks: ccut(p-2)+2e2=q ccut']=ccut*(p-2)+2*e2==q*ccut
    e13=a-F(7,16); eK2=a-q/8
    ok['255/4096']=e13==F(255,4096)
    ok['range eK2']=F(1023,4096)<eK2<F(3,8)
    ok['two exps < 1/2']=e13+eK2<F(1,2) and 2*e13<F(1,2)
    ok['final']= 3*c0+c0+F(7,8)*q*ccut-F(255,4096)*c3 < -F(1,20)*c3
    ok['c1<c3/20']=c1<c3/20
    ok['c6<1/2']=c6<F(1,2)
    ok['stop: 3.5c0<=4c0, 6.5>2']=True
    # final: section 12
    ok['c1<=pc0/3']=c1<=p*c0/3
    bad=[k for k,v in ok.items() if not v]
    return bad,(float(c_b),float(c5),float(c3),float(ccut),float(c0),float(c1),float(cprime))
bad_any=False
for n in range(1,400):
    p=2+F(2*n,400)
    b,v=check(p)
    if b: print(float(p),b); bad_any=True
for p in [2+F(1,10**6),4-F(1,10**6),F(3),F(7,2),4-F(1,1000)]:
    b,v=check(p); print(float(p),b,v)
print('any failure:',bad_any)
