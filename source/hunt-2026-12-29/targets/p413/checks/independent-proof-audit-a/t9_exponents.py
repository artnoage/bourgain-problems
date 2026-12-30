# exact (rational) check of the exponent inequalities used in Sections 2-4 and in my second derivation, for several C_0 >= 10 and c_v <= 1
from fractions import Fraction as Fr
def chk(name,ok): 
    global bad
    if not ok: bad+=1; print('  FAIL',name)
tot=0
for C0 in (10,11,20,100,1000,10**6):
  for cv in (Fr(1),Fr(1,2),Fr(1,10),Fr(1,1000)):
    bad=0; b=Fr(19,20); be=Fr(9,10); b1=Fr(91,100); c1=Fr(1,4); de=Fr(1,100)
    tau=Fr(1,100*C0); t2=Fr(1,1000*C0); c2=3*t2; cpp=Fr(1,8); cp=cv*cpp/16; cs=cp*cv/100
    # Section 2 (exponents of lambda)
    chk('2.1 arcs', cp*cv>3*cs*(1+de))
    chk('2.2a z1', cpp*cv-cs>2*cp); chk('2.2a 16c-prime', cpp*cv==16*cp)
    # Section 2 (exponents of L)
    chk('2.2a level 0', b-Fr(1,3)>c1); chk('2.2a measure l1', tau*c1>tau**2); chk('2.2a U', C0*tau**2+b*tau<2*tau); chk('2.2a final', b-2*tau>c1)
    chk('2.2c k', C0*tau**2<=Fr(1,50)); chk('2.2c <1', b+Fr(1,50)<1); chk('2.2c rate', tau**2/2<1-b-Fr(1,50))
    # Section 3, l > lambda^{c_*}, exponents of l
    w=1-2*C0*t2; nu=C0*t2; U=(3*C0+3)*t2
    chk('3.1a', nu+w<1); chk('3.3 pieces', nu+w<1); chk('3.5 U', U<=Fr(1,100)); chk('3.5 beta-prime', be-c2-2*nu>Fr(89,100))
    chk('3.5 level0', be-Fr(1,2)>Fr(35,100) and Fr(1,3)<be-Fr(1,2))
    chk('3.6-2a', Fr(1,2)+nu<=Fr(51,100)<be); chk('3.6-2a w', w>be)
    chk('3.6-2b beta', be/2<Fr(89,100) and be/2<w/2); chk('3.6-2b sigma', c2/2>t2 and Fr(1,4)>t2); chk('3.6-2b vartheta', Fr(1,4)>t2)
    chk('3.6-3', w/2-2*nu>be/2 and w/2>t2); chk('3.6-3 case1', Fr(1,4)>2*nu and be/2>Fr(1,4)); chk('3.6-3 case2', Fr(1,4)>0)
    # Section 3, l <= lambda^{c_*}, exponents of lambda
    chk('3.6-1 O', cv/2-2*cs>4*cp); chk('3.6-1 D first', (Fr(1,4)-2*cs)*cv-2*cs>4*cp); chk('3.6-1 D second', cv/4-cs>4*cp)
    chk('3.2c level0', 4*cp>2*cp); chk('theta level0', Fr(1,2)>4*cp and 1-Fr(1,2)<1-2*cp)
    # Section 4
    chk('b1', be<b1<b); chk('4.1', b1+C0*tau**2<Fr(96,100)); chk('4.2 data high', c2>t2); chk('4.2 data level0', 4*cp-(1-2*cp)+1+4*cs<=Fr(1,2)); chk('4.2 level0', Fr(3,2)>1)
    chk('4.3 BK', Fr(3,4)+3*de<Fr(4,5) and (1+de)/2<1); chk('4.4 separation', 1+Fr(1,3)<Fr(3,2)); chk('4.4 nu^2 log', 2*nu<Fr(1,2) and Fr(1,3)<=Fr(1,2))
    # second derivation of 3.6
    chk('SD base', be-Fr(1,3)>Fr(1,2)); q1=2*nu+be/2; chk('SD step', q1<Fr(46,100) and be-Fr(46,100)>c2 and U<Fr(46,100))
    tot+=bad
print('number of failures:',tot)
# Section 7: powers of K^{-1}
for nu in (1,5,10):
    m0=3*nu+10; m1=2*nu+7; trip=nu+2; a0=2*nu+3; kap=5*nu+12
    assert m0-trip>m1 and m1-a0==4 and (4*nu+8)+(nu+1)<=kap-1-2 and True
    print('nu=%d: pigeonhole %d>%d, m1*a0=K^%d, W_i exponent %d < kappa exponent %d, final segment K^-%d'%(nu,m0-trip,m1,m1-a0,5*nu+9+1,kap,kap+m0))
print('short components: 3-nu =',3-5,'<= -1')
