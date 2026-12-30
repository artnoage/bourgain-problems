# Exact check of Lemma 6: after multiplication by the positive factor (p-1)(p+1)(p+3) each quantity is a polynomial in p.
from sympy import symbols, Rational as Q, together, numer, denom, Poly, cancel, simplify, real_roots, diff, nsimplify
p=symbols('p',positive=True)
de=Q(1,1000)
g=2*(p-1)/(p+3); v1=1-Q(2,1000); a1=v1/(p-1)
l1A=Q(1,2)+Q(7,10)*(Q(3,2)+de); l1B=2*p/(p+3)
sig=Q(1,4)-Q(2,1000)+(9-p)/2*a1
E={
'E1':a1-Q(1,2)+Q(7,10)*(Q(1,2)-de),
'E2A':Q(3,5)-(-Q(3,4)+1+l1A-(p+5)/2*a1),
'E2B':Q(3,5)-(-Q(3,4)+1+l1B-(p+5)/2*a1),
'E3A':l1A-a1-Q(3,4),
'E3B':l1B-a1-Q(3,4),
'E5i':sig-(-(p-1)/(2*(p+1))+Q(3,5)*(p-5)/(2*(p+1))+(p+7)/(2*(p+1))),
'E5ii':sig-(-Q(3,4)+2/(3*(p+1))+(p+3)/(p+1)),
'E5iii':sig-(-Q(3,4)+(p+5)/(3*(p+1))+Q(3,5)*(p-3)/(p+1)+4/(p+1)),
'E5iv':sig-(-Q(3,4)+g-Q(7,10)-(p-1)/(3*(p+1))+(p+3)/(p+1)),
'E5v':sig-(-Q(3,4)+g-Q(7,10)+4/(3*(p+1))+Q(3,5)*(p-3)/(p+1)+4/(p+1)),
}
lo,hi=Q(5),Q(21,4)
for k,e in E.items():
    c=cancel(together(e)); n,d=Poly(numer(c),p),Poly(denom(c),p)
    if d.eval(5)<0: n,d=-n,-d
    nr=[r for r in real_roots(n) if lo<=r<=hi] if n.degree()>0 else []
    dr=[r for r in real_roots(d) if lo<=r<=hi] if d.degree()>0 else []
    print(k,'value at 5: %.4f'%float(c.subs(p,5)),'at 21/4: %.4f'%float(c.subs(p,hi)),'num deg',n.degree(),'roots of num in [5,21/4]:',nr,'of den:',dr, 'max root of num <= ', max([float(r) for r in real_roots(n)] or [None]) if n.degree()>0 else None)
