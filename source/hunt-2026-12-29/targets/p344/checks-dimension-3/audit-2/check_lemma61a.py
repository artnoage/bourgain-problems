import sympy as sp, random
t,y=sp.symbols('t y'); ap,eta=sp.symbols('ap eta')
# explicit caloric functions in one variable: v_i = c + a*(y^2+2t) + b*y + exp(k*y+k^2*t), h_i similar
random.seed(3)
def cal(pos):
    c=sp.Rational(random.randint(5,9)) if pos else sp.Rational(random.randint(-3,3))
    a=sp.Rational(random.randint(1,3),2); b=sp.Rational(random.randint(-2,2),3); k=sp.Rational(random.randint(1,4),5)
    return c+a*(y**2+2*t)+b*y+sp.exp(k*y+k**2*t)
v=[cal(True) for _ in range(3)]; h=[cal(False)/3 for _ in range(3)]
V=(v[0]*v[1]*v[2])**ap
phi=[h[i]/v[i] for i in range(3)]
N=1-eta*sum(f**2 for f in phi); Psi=V*N
L=lambda f: sp.diff(f,t)-sp.diff(f,y,2)
X=[sp.diff(f,y)/f for f in v]; d=[sp.diff(f,y) for f in phi]
Q=ap*sum(a**2 for a in X)-ap**2*sum(X)**2
claim=V*(N*Q+2*eta*sum(a**2 for a in d)-4*eta*sum(phi[i]*X[i]*d[i] for i in range(3))+4*eta*ap*sum(X)*sum(phi[i]*d[i] for i in range(3)))
e=L(Psi)-claim
for tv,yv,av,ev in [(0.3,0.7,0.4,0.05),(1.1,-0.4,0.49,0.01),(0.5,1.3,0.25,0.2)]:
    print(sp.N(e.subs({t:tv,y:yv,ap:av,eta:ev}),20), sp.N(claim.subs({t:tv,y:yv,ap:av,eta:ev}),8))
