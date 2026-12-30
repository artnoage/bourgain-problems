# exact checks: (0.2), Step 6 of Section 7, Lemma 4 differences, lines in (iii), example in 2.2
import sympy as sp
x,y,w1,w2,tau=sp.symbols('x y w1 w2 tau')
def T(p): return (p[0]+tau*p[1]+w1, p[1]+w2)
p=(x,y); ok=True
for k in range(0,12):
    al=k*w1+tau*sp.Rational(k*(k-1),2)*w2
    ok&= sp.expand(p[0]-(x+tau*k*y+al))==0 and sp.expand(p[1]-(y+k*w2))==0
    p=T(p)
print("(0.2) k=0..11:",ok)
k,x0,y0,X,Y=sp.symbols('k x0 y0 X Y')
al=k*w1+tau*k*(k-1)/2*w2
xk=lambda x,y: x+tau*k*y+al
print("Step 6: X' =", sp.expand(xk(x0+X,y0+Y)-xk(x0,y0)))
# example v=cos2pix+a cos2piy on x=c-+y
a,c=sp.symbols('a c',real=True)
yy=sp.symbols('yy',real=True)
for s in (1,-1):
    expr=sp.cos(2*sp.pi*(c-s*yy))+a*sp.cos(2*sp.pi*yy)-((sp.cos(2*sp.pi*c)+a)*sp.cos(2*sp.pi*yy)+s*sp.sin(2*sp.pi*c)*sp.sin(2*sp.pi*yy))
    print("example, sign",s,":",sp.simplify(sp.expand_trig(expr)))
# Harnack constant in Lemma 5: (1+1/10)/(1-1/10)*2 <=3
print("Harnack:",sp.Rational(11,9)*2, "<=3")
# Lemma 1: ceil(D/2)-1>=D/4 for D>=4
print("Lemma1 D>=4:",all(-(-D//2)-1>=sp.Rational(D,4) for D in range(4,2000)), " D=3:",-(-3//2)-1>=sp.Rational(3,4), "D=2:",-(-2//2)-1>=sp.Rational(1,2))
