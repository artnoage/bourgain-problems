"""Audit of Theorem 5 / Prop. 7.1 for directions, short words: at every isolated special parameter of a5_primes_9.json (all Galois conjugates,
both orders of the letters) and at 6 random points of each coincidence curve, take as starting direction x every fixed direction of
W_w^{-1}W_w' (w != w' words of length m) and 0, infinity, and record the largest number of words with the same image W_w x.
Complex double precision, tolerance 1e-8 in the chordal distance (accidental coincidences can only increase the count)."""
import json, re, sys
import numpy as np, sympy as sp
MM=int(sys.argv[1]); rng=np.random.default_rng(3)
prs=json.load(open('a5_primes_9.json')); a,b=sp.symbols('a b')
curves=sorted({x[1] for x in prs if x[0]==1},key=len); pts=sorted({x[1] for x in prs if x[0]==0},key=len)
pars=[]
def add(A,B):
    if abs(A-B)>1e-9: pars.append((complex(A),complex(B)))
bad=0
for s in pts:
    gens=[sp.sympify(g.replace('^','**')) for g in s.split(',')]
    uni=[g for g in gens if g.free_symbols=={b}]; oth=[g for g in gens if a in g.free_symbols]
    if len(uni)!=1 or not oth: bad+=1; continue
    for r in np.roots([complex(c) for c in sp.Poly(uni[0],b).all_coeffs()]):
        g=min(oth,key=lambda h: sp.degree(h,a)); co=[complex(c.subs(b,r)) for c in sp.Poly(g,a).all_coeffs()]
        for A in np.roots(co):
            if all(abs(complex(h.subs({a:A,b:r})))<1e-6 for h in oth): add(A,r); add(r,A)
for s in curves:
    f=sp.sympify(s.replace('^','**'))
    for _ in range(6):
        t=complex(rng.normal(),rng.normal())
        if b in f.free_symbols and a in f.free_symbols:
            for r in np.roots([complex(c) for c in sp.Poly(f.subs(a,t),b).all_coeffs()])[:3]: add(t,r); add(r,t)
        else:
            v=b if b in f.free_symbols else a
            for r in np.roots([complex(c) for c in sp.Poly(f,v).all_coeffs()])[:3]: add(t,r); add(r,t)
print(len(pts),"isolated orbits (",bad,"skipped ),",len(curves),"curves,",len(pars),"parameter points",flush=True)
def words(A,B,m):
    W=np.eye(2,dtype=complex)[None]
    L=[np.array([[A,-1],[1,0]]),np.array([[B,-1],[1,0]])]
    for _ in range(m): W=np.concatenate([W@l for l in L])
    return W
def best(A,B,m):
    W=words(A,B,m); n=len(W); inv=np.stack([np.stack([W[:,1,1],-W[:,0,1]],-1),np.stack([-W[:,1,0],W[:,0,0]],-1)],-2)
    i,j=np.triu_indices(n,1); G=inv[i]@W[j]
    tr=G[:,0,0]+G[:,1,1]; nz=np.abs(G-(tr/2)[:,None,None]*np.eye(2)).max((1,2))>1e-7; G=G[nz]; tr=tr[nz]
    d=np.sqrt(tr*tr-4+0j); X=[]
    for sg in (1,-1):
        mu=(tr+sg*d)/2; v1=np.stack([G[:,0,1],mu-G[:,0,0]],-1); v2=np.stack([mu-G[:,1,1],G[:,1,0]],-1)
        big=np.abs(v1).sum(-1)>=np.abs(v2).sum(-1); X.append(np.where(big[:,None],v1,v2))
    X=np.concatenate(X+[np.eye(2,dtype=complex)]); X/=np.linalg.norm(X,axis=1)[:,None]
    ph=np.where(np.abs(X[:,0])>1e-9,X[:,0],X[:,1]); X=X*np.conj(ph/np.abs(ph))[:,None]
    X=X[np.unique(np.round(np.concatenate([X.real,X.imag],1),7),axis=0,return_index=True)[1]]
    Y=np.einsum('wij,xj->xwi',W,X); Y/=np.linalg.norm(Y,axis=2)[:,:,None]; mx=0; arg=None
    for k0 in range(0,len(X),512):
        y=Y[k0:k0+512]; D=np.abs(y[:,:,None,0]*y[:,None,:,1]-y[:,:,None,1]*y[:,None,:,0])<1e-8
        c=D.sum(2).max(1); q=int(c.argmax())
        if c[q]>mx: mx=int(c[q]); arg=X[k0+q]
    return mx,arg
for m in range(2,MM+1):
    R=[(best(A,B,m),(A,B)) for A,B in pars]; R.sort(key=lambda t:-t[0][0]); (mx,x),(A,B)=R[0]
    print(f"m={m}: max multiplicity {mx} of {2**m} = {mx/2**m:.4f} at a={A:.4f}, b={B:.4f}, x1/x2={'inf' if abs(x[1])<1e-9 else np.round(x[0]/x[1],4)}; runners-up {[r[0][0] for r in R[1:6]]}",flush=True)
