"""Exact (symbolic) check of B.7/B.8.  P = R sigma U Gamma.  Claims:
  P^T(e_i+2g_i)=(R sigma)^2 e_i, P^T(e_i+2g_{r+1})=(R sigma)^2 e_{r+1}, P^T(e_l+2g_l)=R sigma^2 e_l  (so beta=1,1,R),
  rank 2: L_new = rows -sqrt(b) e, sqrt(b) e, e_perp with sqrt(b)=sigma/(2|d0'|) EXACTLY, for every label g_1;
  rank 3: limit kappa->0 of L_1 = L_new/sigma: rows and minors."""
import sympy as sp
R,sg,k=sp.symbols('R sigma kappa',positive=True)
I=sp.eye(3)
# ---- rank 1 -> 2
a1,a2,d1=sp.symbols('a1 a2 d1',real=True); nd=sp.symbols('nd',positive=True); c,s=sp.symbols('c s',real=True)
unit=lambda e: sp.simplify(sp.expand(e).subs(s**2,1-c**2)) if not isinstance(e,sp.MatrixBase) else e.applyfunc(lambda t: sp.simplify(sp.expand(t).subs(s**2,1-c**2)))
eh=sp.Matrix([c,s]); ep=sp.Matrix([-s,c]); d0=sp.Matrix([d1,nd*c,nd*s])
L=sp.Matrix([[0,0],[1,0],[0,1]]); B=L*L.T
g1=sp.Matrix([0,a1,a2]); g2=g1+R*B*d0
N=I.copy(); N[0,:]=(I[:,0]+2*g1).T
U=N.inv()*sp.diag(R,1,1)
Gam=sp.Matrix.hstack(sg*sp.Matrix([1,-c/(2*nd),-s/(2*nd)]),sg*sp.Matrix([0,c/(2*nd),s/(2*nd)]),sp.Matrix([0,-s,c]))
P=R*sg*U*Gam
r1=unit(P.T*(I[:,0]+2*g1)/(R*sg)**2-I[:,0]); r2=unit(P.T*(I[:,0]+2*g2)/(R*sg)**2-I[:,1])
Ln=unit(Gam.T*U.T*L); want=sp.Matrix.vstack(-(sg/(2*nd))*eh.T,(sg/(2*nd))*eh.T,ep.T)
print('rank 1->2: gradients exact:',r1==sp.zeros(3,1),r2==sp.zeros(3,1),'; L_new exact:',unit(Ln-want)==sp.zeros(3,2))
# ---- rank 2 -> 3, i=1,l=2 and i=2,l=1
b=sp.symbols('b',positive=True); D=sp.Matrix(sp.symbols('D1 D2 D3',real=True))
for i,l in ((0,1),(1,0)):
    # orthonormal basis e=(1,0), e_perp=(0,1) w.l.o.g. (rotation of xi)
    L=sp.Matrix([[-sp.sqrt(b),0],[sp.sqrt(b),0],[0,1]]); B=sp.simplify(L*L.T)
    gi=sp.Matrix(sp.symbols('p1:4',real=True))*k; gl=sp.Matrix(sp.symbols('q1:4',real=True))*k
    Rk=R*k                                       # R = O(kappa)
    g3=gi+Rk*B*D
    N=I.copy(); N[i,:]=(I[:,i]+2*gi).T; N[l,:]=(I[:,l]+2*gl).T
    Dg=I.copy(); Dg[i,i]=Rk
    U=N.inv()*Dg; m3=I[:,i]+2*U.T*B*D
    M=I.copy(); M[2,:]=m3.T
    Gam=sg*M.inv(); P=Rk*sg*U*Gam
    z=lambda v: v.applyfunc(sp.simplify)==sp.zeros(3,1)
    ok=[z(P.T*(I[:,i]+2*gi)/(Rk*sg)**2-I[:,i]), z(P.T*(I[:,i]+2*g3)/(Rk*sg)**2-I[:,2]), z(P.T*(I[:,l]+2*gl)/(Rk*sg)**2-I[:,l]/Rk)]
    L1=(Gam.T*U.T*L/sg).applyfunc(sp.simplify)
    lim=L1.applyfunc(lambda t: sp.simplify(sp.limit(t,k,0)))
    minor=lambda x,y: sp.simplify(lim.extract([x,y],[0,1]).det())
    print('rank 2->3, i=%d: gradients exact:'%(i+1),ok,'; limit of L_1:',lim.tolist(),
          '; minors {i,l},{l,3},{i,3}:',minor(i,l),minor(l,2),minor(i,2))
