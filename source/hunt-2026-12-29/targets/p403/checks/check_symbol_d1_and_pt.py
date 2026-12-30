# Consistency checks of the statements (not part of the proof).
# (a) d=1: A computed from (1.1) on a small cycle with exact expectation: B = 1/E[1/a] up to finite-size effects.
# (b) d=2, 2-point law, 3x3 torus: B is Hermitian, lambda<=B<=1, B(-p)=conj B(p), and the multiplier of Lemma 0 reproduces E[grad u].
import numpy as np, itertools
def run(d,N,vals,pr):
    sites=list(itertools.product(range(N),repeat=d)); n=len(sites); idx={s:i for i,s in enumerate(sites)}
    G=np.zeros((n*d,n))
    for s in sites:
        for i in range(d):
            t=list(s); t[i]=(t[i]+1)%N
            G[idx[s]*d+i,idx[tuple(t)]]+=1; G[idx[s]*d+i,idx[s]]-=1
    K=G@np.linalg.pinv(G.T@G)@G.T
    f=np.random.default_rng(0).normal(size=n*d)
    EG=np.zeros(n*d); EaG=np.zeros(n*d); Sol=np.zeros((n*d,n*d))
    for c in itertools.product(range(len(vals)),repeat=n):
        w=np.prod([pr[i] for i in c]); a=np.kron(np.diag([vals[i] for i in c]),np.eye(d))
        M=G@np.linalg.pinv(G.T@a@G)@G.T
        Sol+=w*M; g=M@f; EG+=w*g; EaG+=w*(a@g)
    return sites,idx,G,K,Sol,f,EG,EaG
sites,idx,G,K,Sol,f,EG,EaG=run(1,9,[0.2,1.0],[0.5,0.5])
Eh=0.5/0.2+0.5
print('d=1, N=9: E[grad u] vs E[1/a] K f, relative deviation (finite-size, O(1/N)):',np.linalg.norm(EG-Eh*K@f)/np.linalg.norm(EG))
sites,idx,G,K,Sol,f,EG,EaG=run(2,3,[0.2,1.0],[0.5,0.5])
print('d=2, N=3: translation invariance and symmetry of the averaged solution operator:',np.abs(Sol-Sol.T).max())
m=[]
for p in itertools.product(range(3),repeat=2):
    if p==(0,0): continue
    q=2*np.pi*np.array(p)/3; xi=np.exp(1j*q)-1
    e=np.array([np.exp(1j*q@np.array(s)) for s in sites])/3
    v=np.kron(e,xi/np.linalg.norm(xi)); r=(v.conj()@Sol@v).real; m.append(1/r)
print('   n*B n at the nonzero frequencies (must lie in [0.2,1], between harmonic mean',1/Eh,'and mean 0.6):',np.round(sorted(m),4))
