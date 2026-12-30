# exact check of the second derivation of B.7-B.8: the new coordinates are the normalised values of the
# linear forms n_iota.z, n_iota = gradient of w at the reference label of the family iota
from sympy import *
R,s,b,phi=symbols('R sigma b phi',positive=True)
g1=symbols('g11 g12 g13'); g2=symbols('g21 g22 g23'); d=symbols('d1 d2 d3')
# rank 2 -> 3, i=1, k=2
eh=Matrix([cos(phi),sin(phi)]); ep=Matrix([-sin(phi),cos(phi)])
L=Matrix([(-sqrt(b)*eh.T),(sqrt(b)*eh.T),ep.T]); B=simplify(L*L.T)
assert B==Matrix([[b,-b,0],[-b,b,0],[0,0,1]])
e=eye(3); G1=Matrix(g1); G2=Matrix(g2); D0=Matrix(d)
n1=e[:,0]+2*G1; n2=e[:,1]+2*G2; n3=n1+2*R*B*D0
N=Matrix([n1.T,n2.T,n3.T])
P=simplify(R**2*s**2*N.inv()*diag(1,1/R,1))
# the text: P = R sigma U Gamma, U = N0^{-1} diag(R,1,1), H rows e1,e2,e1+2U^T B d0, Gamma = sigma H^{-1}
N0=Matrix([n1.T,n2.T,e[:,2].T]); U=N0.inv()*diag(R,1,1)
H=Matrix([e[:,0].T,e[:,1].T,(e[:,0]+2*U.T*B*D0).T]); Gam=s*H.inv()
print('rank 2->3: P equals the matrix of the text:',simplify(P-R*s*U*Gam)==zeros(3,3))
# leading order (labels 0): B_new/sigma^2 as a quadratic form
Z=Matrix(symbols('Z1 Z2 Z3')); sub={v:0 for v in g1+g2}
P0=P.subs(sub); q=simplify(((P0*Z).T*B*(P0*Z))[0]/(R**2*s**2)/s**2)
b1=(B*D0)[0]; b2=(B*D0)[1]; b3=(B*D0)[2]
target=b*Z[1]**2+((Z[2]-Z[0])/(2*b3)-(b2/b3)*Z[1])**2
print('rank 2->3: B_new at R->0:',simplify(limit(q,R,0)-target)==0)
# rank 1 -> 2
B1=diag(0,1,1); G=Matrix([0,g1[1],g1[2]]); dd=symbols('delta',positive=True)
D=Matrix([d[0],dd*cos(phi),dd*sin(phi)]); n1=e[:,0]+2*G; n2=n1+2*R*B1*D
third=Matrix([0,-sin(phi),cos(phi)])
A=Matrix([n1.T/(R**2*s**2),n2.T/(R**2*s**2),third.T/(R*s)])   # Z = A z
z=Matrix(symbols('z1 z2 z3')); Zv=A*z; bb=s**2/(4*dd**2)
print('rank 1->2: z^T B z/(R sigma)^2 = b (Z1-Z2)^2+Z3^2:',simplify((z.T*B1*z)[0]/(R**2*s**2)-(bb*(Zv[0]-Zv[1])**2+Zv[2]**2))==0)
U=Matrix([[R,-2*g1[1],-2*g1[2]],[0,1,0],[0,0,1]])
Gam=Matrix([[s,0,0],[-s*cos(phi)/(2*dd),s*cos(phi)/(2*dd),-sin(phi)],[-s*sin(phi)/(2*dd),s*sin(phi)/(2*dd),cos(phi)]])
print('rank 1->2: A^{-1} equals the matrix of the text:',simplify(A*(R*s*U*Gam)-eye(3))==zeros(3,3))
