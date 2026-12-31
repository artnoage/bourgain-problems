"""Small checks of formulas written in AUDIT-PLANE-UNIFORM-MODULI-2.md (exact, sympy)."""
import sympy as sp
y,s=sp.symbols('y s',positive=True)
c=sp.Function('c')(y); v=sp.Function('v')(y)
l=sp.sqrt(s*c); D=lambda f:l*sp.diff(f,y)
a=D(sp.log(c)); k=s*sp.diff(c,y,2)
z=lambda e:sp.simplify(e)==0
print("l'=a/2:",z(sp.diff(l,y)-a/2),"  s c'=l a:",z(s*sp.diff(c,y)-l*a))
print("s(cv')'=D^2v+a/2 Dv:",z(s*sp.diff(c*sp.diff(v,y),y)-D(D(v))-a/2*D(v)))
print("2s(c'v)'=2kv+2aDv:",z(2*s*sp.diff(sp.diff(c,y)*v,y)-2*k*v-2*a*D(v)))
print("(8.1):",z(s*(sp.diff(c*sp.diff(v,y),y)-2*sp.diff(sp.diff(c,y)*v,y))-(D(D(v))-sp.Rational(3,2)*a*D(v)-2*k*v)))
# killing factors for k insertions: exponents on the pieces [tau_{i-1},tau_i], i<=k, and [tau_k,nbar]
q=sp.Rational(1,4)
print("exponents: before tau_k",q+q==2*q,", after tau_k",q)
print("1/2*sqrt(2/pi)=1/sqrt(2pi):",sp.simplify(sp.sqrt(2/sp.pi)/2-1/sp.sqrt(2*sp.pi))==0)
print("Lemma 12 coefficient: 2+2/3+8 =",sp.Rational(2)+sp.Rational(2,3)+8,"<= 12")
