"""Test only: normal form of Section 3.1 of the note, (3.1) and (3.2), for random Hermitian matrices T (floating point).
For random complex k_1 a zero k_2 of det(1-D(k)C) is computed; there det(PKP+T) and the left side of (3.2) must vanish."""
import numpy as np
rng=np.random.default_rng(5); worst=[0,0,0]
for _ in range(200):
    a=rng.uniform(.1,.99); b=np.sqrt(1-a*a); X=rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)); T=(X+X.conj().T)/2
    B=np.array([[1,0,b,a],[-1,0,b,a],[0,1,-a,b],[0,-1,-a,b]])/2**.5            # columns e_1, e_2, e_0, phi
    M=np.eye(4,dtype=complex); M[:3,:3]=(T+1j*np.eye(3))@np.linalg.inv(T-1j*np.eye(3)); C=B@M@B.T
    worst[0]=max(worst[0],abs(C@C.conj().T-np.eye(4)).max(),abs(C@B[:,3]-B[:,3]).max())
    T2=T[:2,:2]; t,tau=T2[0,1].real,T2[0,1].imag; x,y=T[:2,2].real,T[:2,2].imag; T00=T[2,2].real
    E0=T2[1,1].real*y[0]**2+T2[0,0].real*y[1]**2-2*t*y[0]*y[1]-np.linalg.det(T2).real*T00
    k1=rng.normal()+1j*rng.normal(); D=lambda k2: np.diag(np.exp(1j*np.array([k1,-k1,k2,-k2]))); p=lambda Y: np.linalg.det(np.eye(4)-D(-1j*np.log(Y+0j))@C)*Y
    c0,c1,c2=[sum(p(np.exp(2j*np.pi*j/3))*np.exp(-2j*np.pi*j*n/3) for j in range(3))/3 for n in range(3)]
    for Y in np.roots([c2,c1,c0]):
        k2=-1j*np.log(Y); cot=lambda u: np.cos(u)/np.sin(u); K=np.diag([cot(k1/2),-cot(k1/2),cot(k2/2),-cot(k2/2)]); Q=B[:,:3]
        G=Q.T@K@Q+T; worst[1]=max(worst[1],abs(np.linalg.det(G))/np.linalg.norm(G,2)**3)
        u=1/np.array([b*cot(k1/2)+x[0],-a*cot(k2/2)+x[1]])
        terms=[T2[0,0].real*u[0]**2,-2*t*u[0]*u[1],T2[1,1].real*u[1]**2,2*tau*u[0]*u[1]*y[1]*u[1],-2*tau*u[0]*u[1]*y[0]*u[0],E0*u[0]**2*u[1]**2]
        worst[2]=max(worst[2],abs(sum(terms))/max(map(abs,terms)))
print('200 random T, 400 points of the level curve; largest relative errors: C unitary and C phi = phi %.1e, (3.1) %.1e, (3.2) %.1e'%tuple(worst))
