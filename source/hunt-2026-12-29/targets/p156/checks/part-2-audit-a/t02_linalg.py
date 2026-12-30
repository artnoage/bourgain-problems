# random tests of Lemmas 1,2,3 (complex symmetric tridiagonal matrices), double precision with mpmath-free safety margins
import numpy as np, math, sys
rng=np.random.default_rng(12345)
def tri(diag):
    n=len(diag); H=np.diag(np.array(diag,dtype=complex))
    for i in range(n-1): H[i,i+1]=1; H[i+1,i]=1
    return H
def comps(S):
    S=sorted(S); out=[]; 
    for s in S:
        if out and s==out[-1][-1]+1: out[-1].append(s)
        else: out.append([s])
    return out
# Lemma 3
bad3=0; cnt3=0; tightd=0
for it in range(4000):
    L=rng.integers(1,14); lam=10**rng.uniform(0.3,3)
    Cv=1.0; e0=2.0
    v=rng.uniform(-1,1,L)+1j*rng.uniform(-0.01,0.01,L)*rng.integers(0,2)
    v=np.where(np.abs(v)>1, v/np.abs(v), v)
    e=rng.uniform(-1,1)
    # make some sites resonant
    for i in range(L):
        if rng.random()<0.3: v[i]=e+10**rng.uniform(-9,-1)*np.exp(2j*np.pi*rng.random())
    A=tri(lam*(v-e))
    k=rng.integers(1,L+1); V=sorted(rng.choice(L,k,replace=False).tolist()); W=[i for i in range(L) if i not in V]
    if W:
        G1=np.linalg.inv(A[np.ix_(W,W)]); Gp=np.zeros((L,L),complex); Gp[np.ix_(W,W)]=G1; g=max(1,np.linalg.norm(G1,2)); dW=np.linalg.det(A[np.ix_(W,W)])
    else: Gp=np.zeros((L,L),complex); g=1; dW=1
    Dl=tri([0]*L)
    S=A[np.ix_(V,V)]-(Dl@Gp@Dl)[np.ix_(V,V)]
    phi=np.linalg.det(S); detA=np.linalg.det(A)
    if g>1e6: continue
    cnt3+=1
    if abs(detA-dW*phi)>1e-6*max(abs(detA),abs(dW*phi),1e-200) and abs(detA)>1e-3*np.prod(np.linalg.norm(A,axis=1))*1e-9: bad3+=1; print("a",detA,dW*phi)
    s0=lam*(Cv+e0)+2+4*g
    if np.linalg.norm(S,2)>s0*(1+1e-9): bad3+=1; print("b")
    if abs(phi)>s0**len(V)*(1+1e-9): bad3+=1; print("b2")
    try: GL=np.linalg.norm(np.linalg.inv(A),2)
    except Exception: continue
    if GL>1e11: continue
    if abs(phi)<GL**(-len(V))*(1-1e-5): bad3+=1; print("c",abs(phi),GL**(-len(V)))
    if GL>=18*g*g:
        r=abs(phi)/(18*g*g*len(V)*s0**(len(V)-1)/GL); tightd=max(tightd,r)
        if r>1+1e-6: bad3+=1; print("d",r)
print("Lemma 3: cases",cnt3,"violations",bad3,"max ratio in (d)",tightd)
# Lemma 1
bad1=0;cnt1=0; r1=0
for it in range(200000):
    D=int(rng.integers(4,9)); L=int(rng.integers(D,30)); lam=10**rng.uniform(0.6,4)
    if lam**(D/16)<8: continue
    e=0; v=rng.uniform(0.0,1,L)*rng.choice([-1,1],L)*np.exp(1j*rng.uniform(0,2*np.pi,L)*(rng.random()<0.5))
    A=tri(lam*v)
    gamma=rng.uniform(0.25,0.6); 
    ok=True; bb=0
    for a in range(L-D+1):
        Q=A[a:a+D,a:a+D]
        try: G=np.linalg.inv(Q)
        except: ok=False;break
        bb=max(bb,np.linalg.norm(G,2))
        for m in range(D):
            for n in range(D):
                if abs(m-n)>=D/10 and abs(G[m,n])>2*lam**(-gamma*abs(m-n)): ok=False
        if not ok: break
    if not ok: continue
    # beta: 2 lam^{D^beta} >= bb ; D^beta in (1, D)
    Db=max(1.0000001,math.log(max(bb/2,1e-300))/math.log(lam)); 
    if Db>=D: continue
    cnt1+=1
    GL=np.linalg.norm(np.linalg.inv(A),2)
    r=GL/(4*L*lam**Db); r1=max(r1,r)
    if r>1: bad1+=1; print("Lemma1 viol",r)
print("Lemma 1: cases",cnt1,"violations",bad1,"max ratio",r1)
