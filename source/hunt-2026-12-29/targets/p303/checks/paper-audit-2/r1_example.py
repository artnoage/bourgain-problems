# Example for remark R1: Re T_2 = 0, y = 0, T_00 = 0 gives Q = 0 identically, so 1 is an eigenvalue of D(k)C for all k.
import numpy as np
rng=np.random.default_rng(1)
s2=np.sqrt(2)
for trial in range(3):
    a=rng.uniform(.2,.9); b=np.sqrt(1-a*a); t=rng.normal(); x1,x2=rng.normal(size=2)
    for T00 in (0.0,0.3):
        T=np.array([[0,1j*t,x1],[-1j*t,0,x2],[x1,x2,T00]],complex)
        ph=np.array([a,a,b,b])/s2; f1=np.array([1,-1,0,0])/s2; f2=np.array([0,0,1,-1])/s2; f0=np.array([b,b,-a,-a])/s2
        F=np.array([f1,f2,f0]).T
        C=np.outer(ph,ph)+F@(T+1j*np.eye(3))@np.linalg.inv(T-1j*np.eye(3))@F.T
        assert np.allclose(C@C.conj().T,np.eye(4))
        m=0
        for _ in range(200):
            k1,k2=rng.uniform(-np.pi,np.pi,2)
            D=np.diag(np.exp(1j*np.array([k1,-k1,k2,-k2])))
            m=max(m,np.min(abs(np.linalg.eigvals(D@C)-1)))
        print(trial,'T00 =',T00,' max over k of dist(1, spec D(k)C) =',f'{m:.2e}')
