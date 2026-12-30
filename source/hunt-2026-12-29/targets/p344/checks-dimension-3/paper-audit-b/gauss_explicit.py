# explicit worst case for the Gaussian test of Lemma 8.1: A_i=R(1-n_i n_i^T), R->infinity, n_i=(e_i-mu c_i)/|.|, c_i=sqrt2 (e_j+e_k) (|c_i|=2)
import numpy as np
I=np.eye(3)
for a in (0.4,0.5-2.0**-12):
    th=(1/a-2)/(4*2**.5)
    for mu in (0.5*th,0.9*th,1.1*th,2*th):
        n=[I[i]-mu*np.sqrt(2)*(1-I[i]) for i in range(3)]; n=[v/np.linalg.norm(v) for v in n]
        S=sum(np.outer(v,v) for v in n); R=1e7
        A=a*R*(3*I-S)
        w,V=np.linalg.eigh(A); F=V@np.diag(w/(1+w))@V.T
        Q=a*(R/(1+R))*(3*I-S)-F
        print(f"a={a:.6f} mu/threshold={mu/th:.1f} lambda_min(S)={np.linalg.eigvalsh(S)[0]:.6f}  3-1/a={3-1/a:.6f}  max eigenvalue of Q={np.linalg.eigvalsh(Q)[-1]:.3e}")
