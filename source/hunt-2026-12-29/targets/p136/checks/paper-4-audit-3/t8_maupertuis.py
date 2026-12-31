# (a) Lemma 2.2, toy with 2+2 dimensions and a perturbation ten times larger than (A2) allows (only strict convexity and 0 in the interior are used).
# Tests: d_v L = p, d_X L = -H_X/lambda; the inversion formula for Q = d_v T; arcs of the flow on H=1/2 are critical and (short) minimal for L; P = p(X,X'). Evidence only.
import numpy as np
rng=np.random.default_rng(5); s,c=np.sin,np.cos
def H(P,X):
    p1,p2=P[...,0],P[...,1]; x1,x2=X[...,0],X[...,1]
    return .5*(p1**2+p2**2)+.02*s(p1+p2)-.02*(2+c(p2))*(1-c(x1))-.01*(1+.5*s(p1))*(1-c(x2))*(1-c(x1-x2))
def HP(P,X):
    p1,p2=P[...,0],P[...,1]; x1,x2=X[...,0],X[...,1]
    return np.stack([p1+.02*c(p1+p2)-.005*c(p1)*(1-c(x2))*(1-c(x1-x2)), p2+.02*c(p1+p2)+.02*s(p2)*(1-c(x1))],-1)
def HX(P,X):
    p1,p2=P[...,0],P[...,1]; x1,x2=X[...,0],X[...,1]; f=.01*(1+.5*s(p1))
    return np.stack([-.02*(2+c(p2))*s(x1)-f*(1-c(x2))*s(x1-x2), -f*(s(x2)*(1-c(x1-x2))-(1-c(x2))*s(x1-x2))],-1)
def HPP(P,X):
    p1,p2=P[...,0],P[...,1]; x1,x2=X[...,0],X[...,1]; o=-.02*s(p1+p2); M=np.empty(P.shape+(2,))
    M[...,0,0]=1+o+.005*s(p1)*(1-c(x2))*(1-c(x1-x2)); M[...,0,1]=M[...,1,0]=o; M[...,1,1]=1+o+.02*c(p2)*(1-c(x1)); return M
def pl(X,v):                                   # Newton for H_P = lam v, H = 1/2
    n=np.linalg.norm(v,axis=-1,keepdims=True); P=v/n; lam=1/n[...,0]
    for _ in range(30):
        F=np.concatenate([HP(P,X)-lam[...,None]*v,(H(P,X)-.5)[...,None]],-1); J=np.zeros(P.shape[:-1]+(3,3))
        J[...,:2,:2]=HPP(P,X); J[...,:2,2]=-v; J[...,2,:2]=HP(P,X)
        d=np.linalg.solve(J,F[...,None])[...,0]; P=P-d[...,:2]; lam=lam-d[...,2]
    return P,lam
L=lambda X,v: (pl(X,v)[0]*v).sum(-1)
X=rng.uniform(-3,3,(500,2)); v=rng.normal(size=(500,2)); P,lam=pl(X,v); h=1e-5; E=np.eye(2)
dv=np.stack([(L(X,v+h*e)-L(X,v-h*e))/(2*h) for e in E],-1); dX=np.stack([(L(X+h*e,v)-L(X-h*e,v))/(2*h) for e in E],-1)
print("d_vL-p: %.1e   d_XL+H_X/lam: %.1e   min lam %.2f"%(abs(dv-P).max(),abs(dX+HX(P,X)/lam[:,None]).max(),lam.min()))
Lv=(P*v).sum(-1); Q=Lv[:,None]*P; q=P; tau=Lv
print("inverse of v->d_vT: %.1e ; min q.H_P = %.3f > 0"%(abs(tau[:,None]*HP(q,X)/(q*HP(q,X)).sum(-1)[:,None]-v).max(),(q*HP(q,X)).sum(-1).min()))
def flow(X0,v0,T,n):
    P0,_=pl(X0,v0); y=np.concatenate([P0,X0]); hh=T/n; f=lambda y: np.concatenate([-HX(y[:2],y[2:]),HP(y[:2],y[2:])]); out=[y]
    for _ in range(n):
        a=f(y); b=f(y+hh/2*a); d=f(y+hh/2*b); e=f(y+hh*d); y=y+hh/6*(a+2*b+2*d+e); out.append(y)
    return np.array(out)
n=2000; w=np.ones(n+1); w[1:-1:2]=4; w[2:-1:2]=2
for T in (1.0,2.0):
    Y=flow(np.array([.3,-.2]),np.array([.8,.6]),T,n); P,X=Y[:,:2],Y[:,2:]; V=HP(P,X); t=np.linspace(0,1,n+1); W=w*T/n/3
    J0=(W*L(X,V)).sum(); worst={1e-3:0.,1e-4:0.}; second=np.inf
    for _ in range(20):
        a=rng.normal(size=(4,2)); k=np.arange(1,5)[:,None]*np.pi
        ph=np.einsum('kd,kt->td',a,s(k*t)); dph=np.einsum('kd,kt->td',a*k/T,c(k*t))
        for e in worst:
            Jp,Jm=(W*L(X+e*ph,V+e*dph)).sum(),(W*L(X-e*ph,V-e*dph)).sum(); worst[e]=max(worst[e],abs(Jp-Jm)/(2*e))
            if e==1e-3: second=min(second,(Jp+Jm-2*J0)/e**2)
    S=np.outer(1-t,X[0])+np.outer(t,X[-1]); st=(W*L(S,np.tile((X[-1]-X[0])/T,(n+1,1)))).sum()
    print("T=%.0f: energy drift %.1e, |P-p(X,X')| %.1e, L-length %.10f, int P.X' %.10f, (J(e)-J(-e))/2e: %.1e for e=1e-3, %.1e for e=1e-4, min second variation %.2e, straight line longer by %.2e"%(T,abs(H(P,X)-.5).max(),abs(P-pl(X,V)[0]).max(),J0,(W*(P*V).sum(-1)).sum(),worst[1e-3],worst[1e-4],second,st-J0))
