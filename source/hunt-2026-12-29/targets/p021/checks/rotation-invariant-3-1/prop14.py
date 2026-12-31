"""Proposition 14, numerically: windows at arbitrary places (not a group), complex masses that partly cancel in the small arcs,
extra mass outside of the windows. Both constructions: the one of the text (f(z^N c_j) G_j) and the second proof (partition of unity)."""
import numpy as np
rng=np.random.default_rng(5)
def fejer_coef(M,r): return np.maximum(0,1-np.abs(r)/M)
def d(t): t=np.mod(t+np.pi,2*np.pi)-np.pi; return np.abs(t)
phi=lambda x: np.clip(2-4*x,0,1)          # 1 on [0,1/4], 0 on [1/2,oo)
def conv_poly(func,M,G=2**15):            # coefficients of F_M*func, func given on the circle (angles)
    t=2*np.pi*np.arange(G)/G
    c=np.fft.fft(func(t))/G
    r=np.arange(-(M-1),M)
    return r,c[r%G]*fejer_coef(M,r)
def ev(r,c,t):                            # evaluate polynomial at angles t (chunks)
    out=np.empty(t.shape,complex); fl=t.ravel(); o=np.empty(fl.shape,complex)
    for a in range(0,fl.size,4000):
        o[a:a+4000]=np.exp(1j*np.outer(fl[a:a+4000],r))@c
    return o.reshape(t.shape)
def run(k,N,K,J=2,cancel=0.8,verbose=True):
    M=(N+1)//2
    # windows
    rows=[]
    for j in range(J):
        nw=int(0.35*np.pi*N/k)             # number of windows; disjoint arcs of radius k/N placed at random
        gaps=rng.random(nw); free=2*np.pi-nw*2.0001*k/N
        pos=np.cumsum(2.0001*k/N+free*gaps/gaps.sum())
        A=pos+rng.random()*2*np.pi
        pts=[];w=[]
        for y in A:                       # three masses in B(y,1/(kN)), complex, partly cancelling
            s=(rng.random(3)*2-1)/(k*N)
            a=rng.normal()+1j*rng.normal()
            pts+=list(y+s); w+=[a,-cancel*a*np.exp(0.2j*rng.normal()),0.3*(rng.normal()+1j*rng.normal())]
        # mass outside of all windows
        ext=[]
        while len(ext)<nw:
            x=rng.random()*2*np.pi
            if d(x-A).min()>k/N: ext.append(x)
        pts+=ext; w+=list(0.5*(rng.normal(size=nw)+1j*rng.normal(size=nw)))
        rows.append([A,np.array(pts),np.array(w)])
    tot=sum(np.abs(w).sum() for A,p,w in rows)
    for r in rows: r[2]=r[2]/tot           # total variation 1
    kap=0; data=[]
    for A,p,w in rows:
        m=np.array([w[d(p-y)<=1/(k*N)].sum() for y in A]); g=np.conj(m)/np.abs(m); kap+=np.abs(m).sum()
        G0=lambda t,A=A,g=g: (phi(N*d(t[:,None]+A[None,:])/k)*g).sum(1)
        c0=lambda t,A=A: (phi(N*d(t[:,None]+A[None,:])/(2*k))*np.exp(1j*N*A)).sum(1)
        u0=lambda t,A=A,g=g: ((d(t[:,None]+A[None,:])<=k/(2*N))*g).sum(1)
        v0=[lambda t,l=l,A=A,g=g: ((d(t[:,None]+A[None,:])<=k/(2*N))*g*np.exp(1j*N*A*l)).sum(1) for l in range(1,K+1)]
        data.append((p,w,conv_poly(G0,M),conv_poly(c0,M),[conv_poly(v,M) for v in v0]))
    coef=np.zeros(K+1,complex); coef[1:]=rng.normal(size=K)+1j*rng.normal(size=K)
    zz=np.exp(2j*np.pi*np.arange(4096)/4096); coef/=np.abs(np.polyval(coef[::-1],zz)).max()
    f=lambda z: np.polyval(coef[::-1],z)
    errs=[[],[]]
    for z0 in rng.random(3)*2*np.pi:
        om=(z0+2*np.pi*np.arange(N))/N; om=np.mod(om+np.pi,2*np.pi)-np.pi
        FN=(np.sin(N*om/2)/np.sin(om/2))**2/N; assert abs(FN.sum()/N-1)<1e-8
        h1=np.zeros(N,complex); h2=np.zeros(N,complex)
        for p,w,(r,cG),(r2,cc),vs in data:
            T=om[:,None]-p[None,:]
            Gv=ev(r,cG,T); cv=ev(r2,cc,T); E=np.exp(1j*N*T)
            assert np.abs(Gv).max()<=1+1e-9 and np.abs(cv).max()<=1+1e-9
            h1+=(Gv*f(E*cv))@w
            h2+=sum(coef[l]*E**l*ev(vs[l-1][0],vs[l-1][1],T) for l in range(1,K+1))@w
        t=f(np.exp(1j*z0))
        errs[0].append(abs((FN*h1).sum()/N-kap*t)); errs[1].append(abs((FN*h2).sum()/N-kap*t))
    print("k=%d N=%d K=%d windows/row=%d kappa=%.4f | error text %.4f, second proof %.4f | K/sqrt(k)=%.3f K/k=%.3f"%(k,N,K,len(rows[0][0]),kap,max(errs[0]),max(errs[1]),K/np.sqrt(k),K/k),flush=True)
for k,N,K in [(20,400,2),(40,800,2),(80,1600,2),(40,401,5),(80,801,5)]:
    run(k,N,K)
