# Second derivation of Lemma 4.3: K = 28|y| + v.  Claim (y != 0):  Levi(K;a) >= |y| R^4 |alpha|^2/|z|^6 + |a'|^2/(4|y|).
# Exact check with the matrix of sym_levi_v.py: x=(t,R,0,..), y=(s,0,..), q=|z|^2=t^2+R^2+s^2, P=s^2+t^2.
import sympy as sp
t=sp.symbols('t',real=True); R,s=sp.symbols('R s',positive=True); q=t**2+R**2+s**2; P=s**2+t**2
L11=2*s*R**4/q**3
L12=sp.I*R**3*(R**2+5*s**2+4*sp.I*s*t+t**2)/(2*q**3)
m22=(2*P**3+3*R**2*P*(t**2-3*s**2)-4*R**4*s**2-R**6)/q**3
m33=(2*P**2+3*R**2*t**2-R**2*s**2+R**4)/q**2
# agreement with the direct computation
z=sp.symbols('z1:4'); zb=sp.symbols('b1:4')
zz=sum(a*a for a in z); zbzb=sum(a*a for a in zb); n2=sum(a*b for a,b in zip(z,zb)); y2=-sum((a-b)**2 for a,b in zip(z,zb))/4
v=-((n2**2-zz*zbzb)/4)/(sp.sqrt(y2)*n2)
pt={z[0]:t+sp.I*s,zb[0]:t-sp.I*s,z[1]:R,zb[1]:R,z[2]:0,zb[2]:0}
D=lambda i,j: sp.simplify(sp.diff(v,z[i],zb[j]).subs(pt))
print('L11',sp.simplify(D(0,0)-L11),' L12',sp.simplify(D(0,1)-L12),' L22',sp.simplify(D(1,1)+m22/(4*s)),' L33',sp.simplify(D(2,2)+m33/(4*s)))
# bounds: q^3(2-m22) and q^2(2-m33) and 25 q^2 - |R^2+5s^2+t^2+4ist|^2 are polynomials with nonnegative coefficients in R^2,s^2,t^2
def coeffs(e): return sp.Poly(sp.expand(e),R,s,t).coeffs()
e1=sp.expand(sp.simplify(q**3*(2-m22))); e2=sp.expand(sp.simplify(q**2*(2-m33))); e3=sp.expand(25*q**2-((R**2+5*s**2+t**2)**2+16*s**2*t**2))
for n,e in (('2-m22',e1),('2-m33',e2),('25q^2-|.|^2',e3)): print(n,':',e,'  all coefficients >=0:',all(c>=0 for c in coeffs(e)))
# 2x2 block of Levi(K) - diag(s R^4/q^3 , 1/(4s)):
a=L11-s*R**4/q**3; d=(28-m22)/(4*s)-1/(4*s); det=sp.simplify((a*d-L12*sp.conjugate(L12))*q**6/R**4)
det=sp.expand(det); print('det * q^6/R^4 =',det,' all coefficients >=0:',all(c>=0 for c in coeffs(det)))
