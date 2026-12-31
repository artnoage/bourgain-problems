"""Toy version of the iteration of Appendix B: 3 modes, I_j=1, omega^(0)=v, terms with small divisors are postponed,
the centre is moved by (x_{n+1},c_n)=Phi_n^{-1}(x_n,0), shift and rescaling with eps_n.  Checks (B.25), invariance, growth of
postponed terms, and the exact resonance."""
import math, cmath, sys
import numpy as np
D=3
LM=10; MM=3; CUT=1e-26
def bracket(F,G):   # {F,G}=sum_k F_theta_k G_y_k - F_y_k G_theta_k
    H={}
    for (l,m),c in F.items():
        for (l2,m2),d in G.items():
            cd=c*d
            if abs(cd)<CUT*1e-4: continue
            for k in range(D):
                co=1j*(l[k]*m2[k]-m[k]*l2[k])
                if co==0: continue
                mm=[m[i]+m2[i] for i in range(D)]; mm[k]-=1
                if sum(mm)>MM: continue
                ll=tuple(l[i]+l2[i] for i in range(D))
                if sum(map(abs,ll))>LM: continue
                key=(ll,tuple(mm)); H[key]=H.get(key,0)+co*cd
    return {k:v for k,v in H.items() if abs(v)>CUT}
def add(F,G,c=1.0):
    H=dict(F)
    for k,v in G.items(): H[k]=H.get(k,0)+c*v
    return {k:v for k,v in H.items() if abs(v)>CUT}
def lie(G,F,K=8):   # G o phi_F^1 = sum ad^k/k!, ad_F G={G,F}
    R=dict(G); T=dict(G); f=1.0
    for k in range(1,K+1):
        T=bracket(T,F); f*=k
        if not T: break
        R=add(R,T,1.0/f)
    return R
def field(F):
    keys=list(F.keys()); 
    if not keys:
        return lambda z: np.zeros_like(z)
    L=np.array([k[0] for k in keys],float); M=np.array([k[1] for k in keys],float); C=np.array([F[k] for k in keys])
    def X(z):    # z shape (...,2D)
        th=z[...,:D]; y=z[...,D:]
        ph=np.exp(1j*np.tensordot(th,L.T,axes=1))*C
        mon=np.ones(ph.shape)
        P=[np.power.outer(y[...,k],M[:,k]) if True else None for k in range(D)]
        for k in range(D): mon=mon*P[k]
        out=np.empty_like(z)
        for k in range(D):
            dm=np.where(M[:,k]>0,M[:,k],0)
            Pk=np.where(M[:,k]>0,np.power.outer(y[...,k],np.maximum(M[:,k]-1,0)),0)
            mo=np.ones(ph.shape)
            for i in range(D): mo=mo*(Pk if i==k else P[i])
            out[...,k]=np.real(np.sum(ph*mo*dm,axis=-1))
            out[...,D+k]=-np.real(np.sum(1j*L[:,k]*ph*mon,axis=-1))
        return out
    return X
def rk(X,z,T,n):
    h=T/n
    for _ in range(n):
        k1=X(z); k2=X(z+h/2*k1); k3=X(z+h/2*k2); k4=X(z+h*k3); z=z+h/6*(k1+2*k2+2*k3+k4)
    return z
def cosT(l,m,amp,ph=0.0):
    l=tuple(l); m=tuple(m); nl=tuple(-x for x in l)
    return {(l,m):amp/2*cmath.exp(1j*ph),(nl,m):amp/2*cmath.exp(-1j*ph)}
def shift(F,c,eps):
    R={}
    for (l,m),co in F.items():
        rng=[range(m[i]+1) for i in range(D)]
        for a in rng[0]:
            for b in rng[1]:
                for d in rng[2]:
                    mm=(a,b,d); v=co/eps
                    for i in range(D): v*=math.comb(m[i],mm[i])*c[i]**(m[i]-mm[i])*eps**mm[i]
                    key=(l,mm); R[key]=R.get(key,0)+v
    R.pop(((0,)*D,(0,)*D),None)
    return {k:v for k,v in R.items() if abs(v)>CUT}
def quasi(F,s=0.1): return sum(abs(v)**s for k,v in F.items())
def H0(v,amp,q):
    N={((0,)*D,tuple(1 if i==j else 0 for i in range(D))):complex(v[j]) for j in range(D)}
    R={}
    for t in [cosT((1,-1,0),(0,0,0),0.7*amp,0.3),cosT((1,-1,0),(1,0,0),0.35*amp,1.1),cosT((1,0,1),(0,1,0),0.4*amp,-0.4),
              cosT((0,-1,2),(0,0,0),0.3*amp,0.9),cosT((0,0,1),(0,0,1),0.2*amp,0.2),cosT((1,1,0),(0,0,0),0.5*amp,2.0)]:
        R=add(R,t)
    Q={((0,)*D,(2,0,0)):complex(q),((0,)*D,(1,1,0)):complex(0.5*q),((0,)*D,(0,0,2)):complex(0.7*q)}
    Q=add(Q,cosT((1,0,-1),(1,0,1),0.2*q,0.5)); Q=add(Q,cosT((0,1,-1),(0,2,0),0.1*q,1.5))
    return N,R,Q
def run(v,theta,amp=1e-7,q=1e-2,chis=(1e-1,1e-2,1e-4,1e-6,1e-8,1e-10),epsn=(0.05,)*8,verbose=True,stop=None):
    N,R,Q=H0(v,amp,q); x=np.array(theta,float); st=[]; hist=[]
    e=[tuple(1 if i==j else 0 for i in range(D)) for j in range(D)]; z0=(0,)*D
    om=np.array([N[(z0,e[j])].real for j in range(D)])
    for n,chi in enumerate(chis):
        Z={};X={};Y={}
        for (l,m),c in R.items():
            if l==z0: Z[(l,m)]=c
            elif abs(np.dot(l,om))<chi: X[(l,m)]=c
            else: Y[(l,m)]=c
        hist.append((n,chi,max([abs(c) for c in R.values()] or [0]),max([abs(c) for c in X.values()] or [0]),sorted({l for l,_ in X},key=str)))
        if verbose: print(f'  n={n} chi={chi:.0e} max|R_n|={hist[-1][2]:.2e} max|X_n|={hist[-1][3]:.2e} postponed l: {[tuple(int(a) for a in l) for l in hist[-1][4]][:4]}')
        if stop and hist[-1][2]>stop: return None,om,x,st,hist,(N,R,Q)
        F={(l,m):c/(1j*np.dot(l,om)) for (l,m),c in Y.items()}
        full=add(add(N,R),Q); full=lie(full,F)
        XF=field(F)
        zi=rk(XF,np.concatenate([x,np.zeros(D)]),-1.0,20)   # Phi_n^{-1}(x_n,0)
        xn,c=zi[:D],zi[D:]
        ep=epsn[n]
        new=shift(full,c,ep)
        N={k:v for k,v in new.items() if k[0]==z0 and sum(k[1])==1}
        R={k:v for k,v in new.items() if not(k[0]==z0) and sum(k[1])<=1}
        Q={k:v for k,v in new.items() if sum(k[1])>=2}
        # as in the paper: l=0 degree-one part of S(X+Q+E) belongs to R_{n+1} and enters omega^{(n+2)}; here it is put into N at once
        om=np.array([N[(z0,e[j])].real for j in range(D)])
        st.append((F,c,ep)); x=xn
    return True,om,x,st,hist,(N,R,Q)
def Psi(st,z):
    for F,c,ep in reversed(st):
        z=np.concatenate([z[...,:D],c+ep*z[...,D:]],axis=-1)   # D_n
        z=rk(field(F),z,1.0,20)                                 # Phi_n
    return z
def report(v,theta,**kw):
    ok,om,x,st,hist,last=run(v,theta,**kw)
    if ok is None: print('   -> given point rejected (|R_n| too large)'); return
    amp=kw.get('amp',1e-7); q=kw.get('q',1e-2)
    N,R,Q=H0(v,amp,q); X=field(add(add(N,R),Q))
    z=Psi(st,np.concatenate([x,np.zeros(D)]))
    print('   (B.25): Psi_N(x_N,0)-(theta*,0): theta-part',f'{np.abs(z[:D]-theta).max():.1e}','(double precision), y-part',f'{np.abs(z[D:]).max():.2e}',
          ';  |x_N-theta*| =',f'{np.abs(x-theta).max():.1e}','  max|c^(n)| =',f'{max(np.abs(c).max() for F,c,e in st):.1e}')
    print('   omega-v =',om-np.array(v),'  l*.omega=',f'{om[0]-om[1]:.3e}')
    # invariance: solution from the given point versus K(x*+t omega)
    T=4000.0; nst=80000; z=np.concatenate([theta,np.zeros(D)]).astype(float); h=T/nst; md=0; my=0
    for part in range(8):
        z=rk(X,z,T/8,nst//8); t=(part+1)*T/8
        kz=Psi(st,np.concatenate([x+t*om,np.zeros(D)])); md=max(md,np.abs(z-kz).max()); my=max(my,np.abs(z[D:]).max())
    print(f'   T={T}: max |solution - K(x*+t omega)| = {md:.2e},  max |y| on the solution = {my:.2e}')
theta=np.array([0.4,1.3,-0.7])
print('A. no small divisor'); report((1.0,0.6180339,math.sqrt(3)),theta)
print('B. l*=(1,-1,0), l*.v=2e-3: postponed twice, then removed'); report((1.0,0.998,math.sqrt(3)),theta)
print('C. l*.v=2e-5: postponed longer'); report((1.0,0.99998,math.sqrt(3)),theta,amp=1e-10)
print('D. exact resonance l*.v=0 (generic phase)'); report((1.0,1.0,math.sqrt(3)),theta,amp=1e-10,stop=1e-3)
N,R,Q=H0((1.0,1.0,math.sqrt(3)),1e-10,1e-2); X=field(add(add(N,R),Q)); z=np.concatenate([theta,np.zeros(D)])
for T in (1000,2000,4000):
    zz=rk(X,z,T,20*T); print('   exact resonance: T=',T,' y_1(T) =',f'{zz[D]:.3e}', '(linear growth = no torus through this point near y=0)')
