# Random test of the derivative bound in Lemma 14: on maximal intervals I_2 where |xi|<=B0 and xi',xi'',xi''' (r1+1=3) have constant sign,
# |xi^(r)(s)| <= C_r B0 dist(s,dI_2)^(-r), C_0=1, C_r=2^(r+1) C_{r-1}, r<=r1=2 ; also counts the pieces against 5 D^2-type bounds.
import numpy as np
rng=np.random.default_rng(11)
def derivs(co,s,w):
    # co[i,j] s^i w^j ; implicit derivatives via Taylor in s (order 3) using U_r recursion evaluated numerically through jets
    D=co.shape[0]-1
    def ev(a,b):  # partial_s^a partial_w^b P
        r=0.0
        for i in range(a,D+1):
            for j in range(b,D+1-i):
                fi=np.prod([i-t for t in range(a)]) if a else 1.0
                fj=np.prod([j-t for t in range(b)]) if b else 1.0
                r=r+co[i,j]*fi*fj*s**(i-a)*w**(j-b)
        return r
    Pw=ev(0,1); x1=-ev(1,0)/Pw
    x2=-(ev(2,0)+2*ev(1,1)*x1+ev(0,2)*x1**2)/Pw
    x3=-(ev(3,0)+3*ev(2,1)*x1+3*ev(1,2)*x1**2+ev(0,3)*x1**3+3*(ev(1,1)+ev(0,2)*x1)*x2)/Pw
    return x1,x2,x3
B0=2.0; C={1:4.0,2:32.0}
worst={1:0,2:0}; maxp=0
S=np.linspace(0,1,40001)
for trial in range(60):
    D=int(rng.integers(2,6)); co=np.zeros((D+1,D+1))
    for i in range(D+1):
        for j in range(D+1-i): co[i,j]=rng.normal()*(3.0**(i))/ (1.5**j)
    # real roots on the grid, ordered
    roots=[]
    for s in S:
        c=[sum(co[i,j]*s**i for i in range(D+1-j)) for j in range(D+1)][::-1]
        r=np.roots(c); roots.append(np.sort(r[np.abs(r.imag)<1e-9].real))
    n=np.array([len(r) for r in roots]); cuts=np.nonzero(np.diff(n))[0]
    seg=np.split(np.arange(len(S)),cuts+1); pieces=0
    for sg in seg:
        if len(sg)<20 or n[sg[0]]==0: continue
        W=np.array([roots[t] for t in sg])
        for b in range(W.shape[1]):
            w=W[:,b]; s=S[sg]; x1,x2,x3=derivs(co,s,w)
            key=np.stack([np.abs(w)<=B0,x1>0,x2>0,x3>0]).astype(int); ch=np.nonzero(np.any(np.diff(key,axis=1)!=0,axis=0))[0]
            for pc in np.split(np.arange(len(s)),ch+1):
                pieces+=1
                if len(pc)<20 or np.abs(w[pc[0]])>B0: continue
                a0,a1=s[pc[0]]-(S[1]-S[0]),s[pc[-1]]+(S[1]-S[0])
                d=np.minimum(s[pc]-a0,a1-s[pc])
                worst[1]=max(worst[1],np.max(np.abs(x1[pc])*d/B0)); worst[2]=max(worst[2],np.max(np.abs(x2[pc])*d**2/B0))
    maxp=max(maxp,pieces)
print("sup |xi'| dist/B0 =",worst[1],"(bound 4);  sup |xi''| dist^2/B0 =",worst[2],"(bound 32);  max number of pieces",maxp)
