"""Test (not a proof) of the example in Section 5.2 of the report AUDIT-PART-10C-2.md: hypotheses of Theorem 23, no solution in H^p.
Hamiltonian in Birkhoff coordinates: sum (2 pi n)^2 I_n + 2 (sum I_n)^2 + P1,
P1 = 2 Re sum_{n>=2} phi_n conj(z_n) e_1^{n^2} e_0^{1-n^2},  e_j = z_j/|z_j|  (chi = 1 near the initial value).
Equation z_n' = -i dH/d conj(z_n).  Claim: |z_n(t)| = phi_n t for n >= 2 if z(0) = (1,1,0,0,...).
"""
import numpy as np
p=2; N=7; n=np.arange(0,N+1); phi=np.where(n>=2,np.maximum(n,1.0)**(-p-0.5),0.0); lam=(2*np.pi*n)**2
def rhs(z):
    S=np.sum(np.abs(z)**2); e0=z[0]/abs(z[0]); e1=z[1]/abs(z[1]); m=n[2:]
    E=e1**(m**2)*e0**(1-m**2)
    out=-1j*(lam+4*S)*z
    out[2:]+=-1j*phi[2:]*E
    # derivative with respect to the angles: P1 = 2 Re sum phi conj(z) E, dE/dtheta_1 = i n^2 E, dE/dtheta_0 = i (1-n^2) E
    q=phi[2:]*np.conj(z[2:])*E
    d1=np.sum(2*np.real(1j*m**2*q)); d0=np.sum(2*np.real(1j*(1-m**2)*q))
    out[1]+=d1/(2*np.conj(z[1])); out[0]+=d0/(2*np.conj(z[0]))
    return out
z=np.zeros(N+1,complex); z[0]=1; z[1]=1
S0=np.sum(np.abs(z)**2); T=0.5; K=400000; h=T/K
for k in range(K):
    k1=rhs(z); k2=rhs(z+h/2*k1); k3=rhs(z+h/2*k2); k4=rhs(z+h*k3); z=z+h/6*(k1+2*k2+2*k3+k4)
print("t =",T," |z_n(t)|/(phi_n t), n = 2..",N,":",np.round(np.abs(z[2:])/(phi[2:]*T),6))
print("|z_0|^2, |z_1|^2 =",abs(z[0])**2,abs(z[1])**2,"  change of sum I_n:",np.sum(np.abs(z)**2)-S0)
