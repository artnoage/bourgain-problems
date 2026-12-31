# Independent check of the sign in sigma l' = l' (Lemma 8.5) near a real double point.
# Pencil A = s + a*sz + b*sx + eps*sy, det A = s^2 - a^2 - b^2 - eps^2. Vanishing sphere: s real, a = i*al, b = i*be.
# (1) sigma = complex conjugation of (s,a,b) acts on the sphere as (s,al,be) -> (s,-al,-be): degree +1.
# (2) degree of the line bundle ker A over the sphere, by Berry flux (exact integer up to rounding).
import numpy as np
eps=1.0
sz=np.diag([1,-1]).astype(complex); sx=np.array([[0,1],[1,0]],complex); sy=np.array([[0,-1j],[1j,0]]); I=np.eye(2)
def kerA(th,ph):
    s,al,be=eps*np.sin(th)*np.cos(ph),eps*np.sin(th)*np.sin(ph),eps*np.cos(th)
    A=s*I+1j*al*sz+1j*be*sx+eps*sy
    u,sv,vh=np.linalg.svd(A); assert sv[1]<1e-12
    return vh[1].conj()
n=60; th=np.linspace(1e-6,np.pi-1e-6,n+1); ph=np.linspace(0,2*np.pi,2*n+1)
V=[[kerA(t,p) for p in ph] for t in th]
F=0
for i in range(n):
    for j in range(2*n):
        a,b,c,d=V[i][j],V[i+1][j],V[i+1][j+1],V[i][j+1]
        F+=np.angle(np.vdot(a,b)*np.vdot(b,c)*np.vdot(c,d)*np.vdot(d,a))
print('degree of ker A on the vanishing sphere:',round(F/(2*np.pi),6))
print('degree of sigma on the sphere:',round(np.linalg.det(np.diag([1.,-1.,-1.])),6))
