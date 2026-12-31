# Lemma 2.1 / Lemma 3.1 second look.
# (i) norm of S^2 for the half-density representation Pi on L^2(P^1(R)), discretised in Fourier modes, small lambda:
#     the text claims ||S^n|| <= 2 exp(-lambda^2 n/14400).
# (ii) second derivation of Lemma 3.2 at an archimedean/non-archimedean place: test ||S_v^n 1|| for conjugate embeddings.
import numpy as np, math
def Pi(g,K=40,Mx=1024):
    # matrix of Pi(g) in basis e^{2ik theta}, k=-K..K, L^2(X,dtheta/pi)
    th=np.arange(Mx)*math.pi/Mx
    gi=np.linalg.inv(g)
    v=gi@np.stack([np.cos(th),np.sin(th)])
    nr=np.sqrt((v**2).sum(0)); ph=np.arctan2(v[1],v[0])
    ks=np.arange(-K,K+1)
    B=np.exp(2j*np.outer(ph,ks))/nr[:,None]       # (Pi(g) e_k)(theta)
    T=np.exp(-2j*np.outer(ks,th))@B/Mx
    return T
for lam in [0.5,0.3,0.2,0.1]:
  for E in [0,1,2,2+2*lam,lam]:
    S=0.5*(Pi(np.array([[E-lam,-1.],[1.,0.]]))+Pi(np.array([[E+lam,-1.],[1.,0.]])))
    sv=np.linalg.norm(S,2); one=np.zeros(S.shape[0]); one[S.shape[0]//2]=1
    v=one.copy().astype(complex); r=[]
    for n in range(1,201):
        v=S@v; r.append(abs(np.vdot(one,v)))
    rate=-(math.log(r[199])-math.log(r[99]))/100
    print(f"lam={lam} E={E:.2f} decay rate of <S^n 1,1> ~ {rate:.5f}; rate/lam^2={rate/lam**2:.4f} (text needs >= {1/14400:.6f})")
