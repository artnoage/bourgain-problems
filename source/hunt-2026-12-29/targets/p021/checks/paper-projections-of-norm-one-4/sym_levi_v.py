# Exact Levi matrix of v = -|x^y|^2/(|y||z|^2) at x=(t,R,0), y=(s,0,0), s>0 (general position after a rotation of R^d; d=3 is enough:
# all coordinates beyond the second one behave like the third by symmetry).
import sympy as sp
t,R,s=sp.symbols('t R s',positive=True)
z=sp.symbols('z1:4'); zb=sp.symbols('b1:4')
zz=sum(a*a for a in z); zbzb=sum(a*a for a in zb); n2=sum(a*b for a,b in zip(z,zb)); y2=-sum((a-b)**2 for a,b in zip(z,zb))/4
v=-((n2**2-zz*zbzb)/4)/(sp.sqrt(y2)*n2)
pt={z[0]:t+sp.I*s,zb[0]:t-sp.I*s,z[1]:R,zb[1]:R,z[2]:0,zb[2]:0}
q=t**2+R**2+s**2
M=sp.zeros(3,3)
for i in range(3):
    for j in range(3):
        M[i,j]=sp.factor(sp.simplify(sp.diff(v,z[i],zb[j]).subs(pt)))
sp.pprint(M)
print('M11 - 2 s R^4/q^3 =',sp.simplify(M[0,0]-2*s*R**4/q**3))
# homogeneity check: scaled entries on the sphere q=1
for (i,j) in [(0,1),(1,1),(2,2),(0,2),(1,2)]:
    print((i+1,j+1),'=',sp.factor(M[i,j]))
Ly=sp.zeros(3,3); Lz=sp.zeros(3,3)
for i in range(3):
    for j in range(3):
        Ly[i,j]=sp.simplify(sp.diff(sp.sqrt(y2),z[i],zb[j]).subs(pt)); Lz[i,j]=sp.simplify(sp.diff(sp.sqrt(n2),z[i],zb[j]).subs(pt))
print('Levi |y|:',Ly); print('Levi |z|:',Lz)
