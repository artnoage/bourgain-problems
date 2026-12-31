"""Try to violate Theorem 2: 16-disc group (delta~1.25). Envelope max_{T in [T0,2T0]} |int e^{iT phi} dmu| for dangerous phases.
Theorem 2 predicts at least T^{-kappa}, kappa=delta(delta-1)/((1+delta)(4-delta)) ~ .05 (up to a logarithm)."""
import numpy as np, math
from schottky_lib import gens, words, delta
M=4; rad=.49; P=[complex(i-1.5,j-1.5) for i in range(M) for j in range(M)]; k=16; bar=[i^1 for i in range(k)]; G=gens(P,[rad]*k,[1]*k,bar)
lev=words(G,bar,5); d=[delta(lev,i) for i in range(4)]; print("delta estimates",[round(x,4) for x in d]);
def part(tau):
    X=[];W=[];S=[];la=[];fi=[]; st=[(G[a],a,a) for a in range(k)]
    while st:
        A,a,f=st.pop(); s=1/abs(A[1,0])**2
        if s<=tau: X.append(A[0,0]/A[1,0]);W.append(-A[1,1]/A[1,0]);S.append(s);la.append(a);fi.append(f); continue
        for b in range(k):
            if b!=bar[a]: st.append((A@G[b],b,f))
    return map(np.array,(X,W,S,la,fi))
X,W,S,la,fi=part(1.2e-2); B=np.array(bar)
def eig(D):
    m=S**D; m/=m.sum()
    for _ in range(40):
        K=np.array([(m[fi!=B[l]]*np.abs(X[fi!=B[l]]-w)**(-2*D)).sum() for w,l in zip(W,la)]); m2=S**D*K; ev=m2.sum(); m=m2/ev
    return ev,m
lo,hi=1.0,1.6
for _ in range(14):
    mid=(lo+hi)/2
    if eig(mid)[0]>1: lo=mid
    else: hi=mid
D=(lo+hi)/2; ev,m=eig(D); print("delta from the conformal equation: %.4f, coarse atoms %d"%(D,len(X)))
Xf,Wf,Sf,lf,ff=part(1.5e-4); Kf=np.zeros(len(Xf))
for a in range(k):
    sel=lf==a; o=fi!=B[a]; Kf[sel]=(m[o][None,:]*np.abs(X[o][None,:]-Wf[sel][:,None])**(-2*D)).sum(1)
mf=Sf**D*Kf; print("fine atoms %d, total mass %.4f"%(len(Xf),mf.sum())); mf/=mf.sum()
kap=D*(D-1)/((1+D)*(4-D)); print("kappa of Theorem 2: %.4f; trivial upper bound for lines: delta-1=%.3f"%(kap,D-1))
ph={"Re z":Xf.real,"diagonal":(Xf*np.exp(-.25j*math.pi)).real,"slope 1/2":(Xf*np.exp(-1j*math.atan(.5))).real,"circle |z|":np.abs(Xf-10)-10,"circle c=(1.5,.5) far":np.abs(Xf-(1.5+6j))-6,"quadratic":Xf.real+.1*(Xf.real**2+Xf.imag*Xf.real)}
for n,v in ph.items():
    env=[max(abs((np.exp(1j*T*v)*mf).sum()) for T in np.linspace(T0,2*T0,40)) for T0 in (4,16,64,256,1024)]
    print("  %-22s"%n,["%.4f"%e for e in env]," mean exponent %.3f"%(-(math.log(env[-1])-math.log(env[0]))/math.log(256)),flush=True)
