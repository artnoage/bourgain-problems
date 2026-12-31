"""Second derivation of Lemma 5.3: C_ij = r_{j-i} + i s_{-i-j} is unitary (e2(r)=e2(s)=0, e1(r)^2+e1(s)^2=1), so by Heron
f = 4 (Im z_0 conj z_1)^2, z_j = C_0j conj C_1j.  Claim: Im z_0 conj z_1 = +-(g h + e k), modulo the relations."""
import sympy as sp
r=sp.symbols('r0:3',real=True); s=sp.symbols('s0:3',real=True); I=sp.I
C=sp.Matrix(3,3,lambda i,j: r[(j-i)%3]+I*s[(-i-j)%3])
G=(C*C.H).applyfunc(sp.expand)
e2=lambda v:v[0]*v[1]+v[1]*v[2]+v[2]*v[0]
rel=[e2(r),e2(s),sum(r)**2+sum(s)**2-1]
gb=sp.groebner(rel,*r,*s,order='grevlex')
print("C C^* - 1 reduces to 0:",all(gb.reduce(sp.expand(sp.re(G[i,j]))-(1 if i==j else 0))[1]==0 and gb.reduce(sp.expand(sp.im(G[i,j])))[1]==0 for i in range(3) for j in range(3)))
w=sp.expand(C[0,0]*sp.conjugate(C[1,0])*sp.conjugate(C[0,1])*C[1,1]); im=sp.expand(sp.im(w))
g,e,h,k=sum(r),sum(s),s[0]*s[1]*s[2],r[0]*r[1]*r[2]
for sg in (1,-1): print("Im z_0 conj z_1 = %+d (g h + e k):"%sg, gb.reduce(sp.expand(im-sg*(g*h+e*k)))[1]==0)
