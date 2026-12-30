from sympy import symbols, simplify, Rational as R, expand
d,mu,nu,m=symbols('d mu nu m',positive=True)
vs=14*d+10; K1=(6*d+14)/mu; K=8/mu*(2*d+5+4*vs)
chk={
 "mu K1/2 = 3d+7": simplify(mu*K1/2-(3*d+7)),
 "2d+5-(3d+7) = -d-2": simplify(2*d+5-mu*K1/2+(d+2)),
 "2(d+2)+mu K1/2 = 5d+11": simplify(2*(d+2)+mu*K1/2-(5*d+11)),
 "mu K = 464d+360": simplify(mu*K-(464*d+360)),
 "4 mu K1 = 24d+56": simplify(4*mu*K1-(24*d+56)),
 "2d+4-mu K/8 = -1-4 vs": simplify(2*d+4-mu*K/8+1+4*vs),
 "4 vs+1 = 56d+41": simplify(4*vs+1-(56*d+41)),
 "vs/5 - d = (9d+10)/5 >0": simplify(vs/5-d-(9*d+10)/5),
 "r-exponent (14d - vs)/5 = -2": simplify((14*d-vs)/5+2),
 "second derivation, labels: d+1-(3d+7) = -2d-6": simplify(d+1-mu*K1/2+2*d+6),
 "second derivation, tail: d+1-mu K/8 = -d-4-4vs": simplify(d+1-mu*K/8+d+4+4*vs),
 "[Eig] (1+2nu)(1-nu)-1 = nu(1-2nu)": simplify((1+2*nu)*(1-nu)-1-nu*(1-2*nu)),
 "[Eig] n-exponent of 1/(h*kappa): 1+2(2+nu)+m(1+2nu) = 5+2nu+m(1+2nu)": simplify(1+2*(2+nu)+m*(1+2*nu)-(5+2*nu+m*(1+2*nu))),
 "[Eig] m+(m+5)(1+4nu) = 2m+5+4nu(m+5)": simplify(m+(m+5)*(1+4*nu)-(2*m+5+4*nu*(m+5))),
 "[Eig] 3+9nu-3(1+nu)^2 = 3nu(1-nu)": simplify(3+9*nu-3*(1+nu)**2-3*nu*(1-nu)),
}
for k,v in chk.items(): print("OK " if v==0 else "??",k,"" if v==0 else v)
