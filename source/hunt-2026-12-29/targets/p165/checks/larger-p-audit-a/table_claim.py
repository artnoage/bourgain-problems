"""exact check of the table of Lemma 7 and of the Claim 'for 5<=p<=6 all other numbers are at most their value at p=6'."""
import sympy as sp
from sympy import Rational as Q
p,D,n=sp.symbols('p D n')
a=(p-1)/(p+1); h=2/(p+1)
def funcs(lam):
    om=2*lam/(p-1)
    b1=Q(3,2)*a*D+(p-5)/(2*(p+1))*n+(p+7)/(2*(p+1))
    b2=Q(3,2)*a*D+(1-lam)/2+D+(p-2)/(p+1)*n+3/(p+1)
    b3=Q(3,2)*(D-om)+n/2+Q(1,2)
    b4=Q(3,2)*(D-om)+(1-lam)/2+D+n
    e1=1-lam+D+a*(D+n)+h
    e2=1-lam+2*D-om+n
    return b1,b2,b3,b4,e1,e2
P=[((p+3)/2,sp.Integer(0)),(Q(15,8),(3*p+9)/4),(Q(15,8),(3*p+15)/4)]
sub=[((3*p+5)/4,0),(Q(15,4),0),(Q(15,4)+1,1)]
text=[[0,Q(-1,2),Q(-9,2),-5,-1,-4],
      [Q(-37,112),Q(-9,112),Q(-49,16),Q(-45,16),Q(-19,28),Q(-5,2)],
      [Q(-137,112),Q(-25,112),Q(-53,16),Q(-37,16),Q(-17,28),-2]]
allok=True
for (lo,hi,lam) in ((Q(5),Q(21,4),sp.Integer(34)),(Q(21,4),Q(6),2*(p-1)/(p-5))):
    F=funcs(lam)
    for i,(pt,s) in enumerate(zip(P,sub)):
        for k,f in enumerate(F):
            v=f.subs({D:pt[0],n:pt[1]})-(s[0] if k<4 else s[1])
            v=sp.together(sp.simplify(v))
            if hi==6:
                val=v.subs(p,6) if v.free_symbols else v
                if val!=text[i][k]: print('TABLE DIFF',i,k,val,text[i][k]); allok=False
            # claim: v(p) <= v_table on [lo,hi]
            g=sp.together(sp.simplify(sp.nsimplify(text[i][k])-v))
            if g==0: continue
            num,den=sp.fraction(g); num=sp.Poly(sp.expand(num),p); den=sp.Poly(sp.expand(den),p)
            assert den.degree()==0 or den.count_roots(lo,hi)==0
            r=num.count_roots(lo,hi) if num.degree()>0 else 0
            r-= (1 if num.degree()>0 and num.eval(hi)==0 else 0)
            mid=g.subs(p,(lo+hi)/2) if g.free_symbols else g
            ok=(r==0 and mid>0) or (num.degree()==0 and mid>=0)
            # derivative sign (monotone nondecreasing)
            dv=sp.together(sp.simplify(sp.diff(v,p)))
            if dv!=0:
                nd,dd=sp.fraction(dv); nd=sp.Poly(sp.expand(nd),p); dd=sp.Poly(sp.expand(dd),p)
                rr=nd.count_roots(lo,hi) if nd.degree()>0 else 0
                mono=(rr==0 and dv.subs(p,(lo+hi)/2)>0)
            else: mono=True
            if not ok or not mono:
                print('p in',lo,hi,'point',i+1,'k',k+1,'claim ok',ok,'monotone',mono, sp.factor(dv)); allok=allok and ok
print('table and claim:', allok)
# intermediate formulas used in the text
s=sp.symbols('s')
F=funcs(sp.symbols('lam'))
print(sp.factor(sp.simplify(F[0].subs({D:(p+3)/2-s,n:Q(5,2)*s})-(3*p+5)/4)))
e=sp.symbols('e')
print('5/2 s*:', sp.expand(Q(5,2)*((p+3)/2-Q(15,8))), ' (3p+9)/4 - that =', sp.factor((3*p+9)/4-Q(5,2)*((p+3)/2-Q(15,8))))
print('exponent (5.2):', sp.expand(Q(3,2)+(3*p+5)/4+(p+2)/2-Q(5,2)*((p+3)/2-s)), ' Lambda:', sp.expand(60+5*(p+2)+Q(5,2)), 'at p=6', (60+5*(p+2)+Q(5,2)).subs(p,6))
