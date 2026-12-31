# Proposition 8.1: |u_0(t)|^2-|u_0(0)|^2 = 4 lambda eps^4 t + O(eps^6 t + eps^6 t^2). Split-step test on orthogonal and non-orthogonal pairs.
import numpy as np
def run(G,lam,eps,p,q,cprime,M=16,dt=0.02):
    k=np.fft.fftfreq(M,1.0/M); K1,K2=np.meshgrid(k,k,indexing='ij')
    om=G[0][0]*K1**2+2*G[0][1]*K1*K2+G[1][1]*K2**2
    u=np.zeros((M,M),complex)
    u[0,0]=eps; u[p[0]%M,p[1]%M]=eps; u[(p[0]+q[0])%M,(p[1]+q[1])%M]=eps; u[q[0]%M,q[1]%M]=1j*eps
    T=cprime/eps**2; n=int(round(T/dt)); dt=T/n
    E=np.exp(-0.5j*dt*om); out=[]
    for s in range(1,n+1):
        u=E*u; w=np.fft.ifft2(u)*M*M; w=w*np.exp(-1j*lam*dt*np.abs(w)**2); u=np.fft.fft2(w)/(M*M); u=E*u
        if s%(max(1,n//5))==0: t=s*dt; out.append((t*eps**2,(abs(u[0,0])**2-eps**2)/(4*lam*eps**4*t),(abs(u[0,0])**2-eps**2)/eps**2))
    return out
I=((1.,0.),(0.,1.)); R=((2.,1.),(1.,3.)); s2=2**.5
print("columns: t*eps^2, (change of |u_0|^2)/(4 lambda eps^4 t), (change)/eps^2")
for lam in (1.,-1.):
    for eps in (0.05,0.025): print("square torus, lambda",lam,"eps",eps,[tuple(round(x,4) for x in r) for r in run(I,lam,eps,(1,0),(0,1),0.1)])
# orthogonal pair for G=((2,1),(1,3)): p=(1,0): Gp=(2,1), q=(1,-2)
print("G=((2,1),(1,3)), p=(1,0), q=(1,-2)",[tuple(round(x,4) for x in r) for r in run(R,1.,0.025,(1,0),(1,-2),0.1)])
G3=((1.,s2),(s2,3.))
print("torus (1.3), p=(1,0), q=(0,1) (not orthogonal)",[tuple(round(x,4) for x in r) for r in run(G3,1.,0.025,(1,0),(0,1),0.1)])
