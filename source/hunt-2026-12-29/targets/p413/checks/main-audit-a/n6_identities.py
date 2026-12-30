# N6: (3.4) with l=0 on the spectrum; identities of Section 4 (G, Pi, jumps, Q); constants in (4.7),(4.8) for random symmetric measures
import numpy as np, scipy.linalg as sl
rng=np.random.default_rng(6)
w0=(5**.5-1)/2
def dos(lam,n=20000):
    e=sl.eigvalsh_tridiagonal(np.cos(2*np.pi*(rng.uniform()+np.arange(n)*w0)),np.full(n-1,1/lam)); return np.sort(np.concatenate([e,-e]))
clog=lambda z: np.log(np.abs(z))+1j*np.angle(z)
for lam in (6,20,100):
    s=dos(lam); W=lambda z: clog(z-s).mean() if np.isscalar(z) else np.array([clog(t-s).mean() for t in z])
    g=np.diff(s); mid=(s[1:]+s[:-1])/2; big=np.argsort(-g)[:3]
    x=rng.choice(s,200)+0j; l=np.array([(W(t+1e-4j)).real for t in x])+np.log(2)
    print('lam',lam,'l at spectrum+1e-4i: mean %.4f max %.4f'%(l.mean(),l.max()),' l at centres of the 3 largest gaps',[round(W(mid[b]+1e-9j).real+np.log(2),4) for b in big],'half lengths',[round(g[b]/2,4) for b in big])
    N=lambda t: np.searchsorted(s,t,side='right')/len(s)
    err=0
    for _ in range(300):
        E=rng.uniform(-3,3); mu=rng.uniform(-1,1); be=rng.uniform(-3,3); n1,n2=rng.uniform(0,1,2); sg=rng.choice([1,-1])
        z=rng.uniform(-2,2)+1j*rng.uniform(.05,2); L=np.log(2); pi=np.pi
        w=W(z); w2=np.conj(W(E-np.conj(z))); G=w2+mu*w+(1+mu)*L+1j*pi*(1-be-mu); v=w+L-1j*pi*(1-n1); v2=w2+L+1j*pi*(1-n2); c=1j*pi*(n2-be-mu*n1)
        P=np.prod([a*v2+b*mu*v+c for a in (1,-1) for b in (1,-1)]); P2=c**4-2*c**2*(v2**2+mu**2*v**2)+(v2**2-mu**2*v**2)**2
        n2=1-n1; v2=w2+L+1j*pi*(1-n2); cc=1j*pi*(n2-be-mu*n1); Q=sg*v2+sg*mu*v+cc; k=1-n1+sg*n1
        Q2=(W(z-E)-w)+(1+mu)*(w+L-1j*pi*k)+sg*1j*pi*(1-be)
        err=max(err,abs(G-(w2+L+1j*pi*(1-(1-n1)))*0-G)*0+abs(P-P2)/(1+abs(P)),abs(sg*Q-Q2),abs(W(-np.conj(z))-np.conj(w)-1j*pi),abs(w2-(W(z-E)-1j*pi)))
        n2r=rng.uniform(); v2r=w2+L+1j*pi*(1-n2r); err=max(err,abs(G-(v2r+mu*v+1j*pi*(n2r-be-mu*n1))))
    # boundary values: Re G = l(E-x)+mu l(x), Im G = pi(N(E-x)-beta-mu N(x))
    e2=0
    for _ in range(200):
        x=rng.uniform(-2,2); E=rng.uniform(-3,3); mu=rng.uniform(-1,1); be=rng.uniform(-3,3); z=x+1e-13j
        G=np.conj(W(E-np.conj(z)))+mu*W(z)+(1+mu)*np.log(2)+1j*np.pi*(1-be-mu)
        ll=lambda t: np.log(abs(t-s)).mean()+np.log(2); e2=max(e2,abs(G-(ll(E-x)+mu*ll(x)+1j*np.pi*(N(E-x)-be-mu*N(x)))))
    print('   max error of the algebraic identities %.1e, of the boundary values %.1e'%(err,e2))
# constants
def symm():
    k=rng.integers(1,6); a=rng.uniform(0,2,k)*rng.choice([1,1,0.01]); p=rng.dirichlet(np.ones(k)); return np.concatenate([a,-a]),np.concatenate([p,p])/2
c47=c48=9
for _ in range(20000):
    a,p=symm(); x0=rng.uniform(-2,2); Y=rng.uniform(1,2); zz=x0+1j*Y+np.exp(2j*np.pi*np.arange(16)/16)[:,None]*np.array([.03,.0625,.124]); zz=zz.ravel()
    m=(p/(zz[:,None]-a)).sum(1); E=rng.uniform(-5,5)*rng.choice([1,.1,.001]); mE=((p/(zz[:,None]-E-a)).sum(1)-m)/E
    M=np.stack([m,mE],1); R=np.concatenate([M.real,M.imag]); 
    al=rng.normal(size=(200,2)); al/=abs(al).max(1)[:,None]; sm=np.linalg.svd(R)[2][-1]; al=np.concatenate([al,[sm/abs(sm).max()]])
    c48=min(c48,abs(al@M.T).max(1).min())
    kp=rng.uniform(-1,1); w=(p*clog(zz[:,None]-a)).sum(1)+np.log(2)-1j*np.pi*kp; M=np.stack([w,1j*np.pi*np.ones_like(w)],1); R=np.concatenate([M.real,M.imag]); sm=np.linalg.svd(R)[2][-1]
    al=np.concatenate([al[:-1],[sm/abs(sm).max()]]); c47=min(c47,abs(al@M.T).max(1).min())
print('smallest sup over the disc found: (m,m_E): %.4f, (4.7): %.4f (positive constants needed)'%(c48,c47))
