"""check7: Section 9. (a) the graph {|G^0_{bb'}|>=c_1} connects I u Y_1 (l=2,3; random passive self-energies on Y_2);
(b) the elementary facts (U) and (D); (c) the shifted points z^i of the proof of (i) keep |u_{y_i}|>=(c_1 s/6)^i |u_{y_0}|."""
import numpy as np
rng=np.random.default_rng(6)
def geom(l):
    S=[(a,b) for a in range(-l-2,l+3) for b in range(-l-2,l+3)]
    I=set(p for p in S if max(map(abs,p))<=l); nb=lambda p:[(p[0]+1,p[1]),(p[0]-1,p[1]),(p[0],p[1]+1),(p[0],p[1]-1)]
    Y1=set(p for p in S if p not in I and any(q in I for q in nb(p)))
    Y2=set(q for p in Y1 for q in nb(p))-I-Y1
    C=[p for p in S if max(map(abs,p))<=2 and not (abs(p[0])==2 and abs(p[1])==2)]
    C.sort(key=lambda p:p!=(0,0)); sites=C+sorted(I-set(C))+sorted(Y1)+sorted(Y2); ix={p:i for i,p in enumerate(sites)}
    n=len(sites); A=np.zeros((n,n))
    for p in sites:
        for q in nb(p):
            if q in ix: A[ix[p],ix[q]]=1
    return sites,ix,A,len(C),len(I),len(Y1),len(Y2)

bad=0; ratio=9.; cnt=0
for l in (2,3):
    s,ix,A,nC,nI,n1,n2=geom(l); n=len(s); m=nI+n1
    for t in range(150):
        E=rng.uniform(-6,6); c1=.5/(abs(E)+6)**2; sc=10**rng.uniform(-3,3); U=rng.normal(size=(n2,n2))*sc; U=(U+U.T)/2; P=rng.normal(size=(n2,3))*sc**.5
        L=A-E*np.eye(n)+0j; L[-n2:,-n2:]-=U+1j*P@P.T*rng.integers(2); z0=-1j*rng.integers(1,3,n)
        G=np.linalg.inv(L+np.diag(z0)); adj=np.abs(G)>=c1
        seen=np.zeros(n,bool); st=[0]; seen[0]=True; par={0:None}
        while st:
            a=st.pop(0)
            for b in np.where(adj[a]&~seen)[0]: seen[b]=True; par[b]=a; st.append(b)
        bad+=(~seen[:m]).sum()
        k=np.zeros(n,complex); k[-n2:]=rng.normal(size=n2)+1j*rng.normal(size=n2)     # source transferred to Y_2
        y=rng.integers(m); path=[y]
        while path[-1]!=0: path.append(par[path[-1]])
        z=z0.astype(complex).copy(); ss=c1/2; u=G@k; u0=abs(u[y])
        for i in range(len(path)-1):
            if abs(u[path[i+1]])<c1*ss/6*abs(u[path[i]]): z[path[i]]+=ss; u=np.linalg.solve(L+np.diag(z),k)
            r=abs(u[path[i+1]])/u0/(c1*ss/6)**(i+1); ratio=min(ratio,r); cnt+=1
print("(a) sites of I u Y_1 not connected: %d ; (c) min of |u_{y_i}|/((c_1 s/6)^i|u_{y_0}|) over %d steps: %.2f (>=1)"%(bad,cnt,ratio))
w1=0;w2=0
for t in range(200000//1000):
    n=1000; D=10**rng.uniform(0,2); al=(rng.normal(size=n)+1j*rng.normal(size=n))*10**rng.uniform(-4,4,n); be=(rng.normal(size=n)+1j*rng.normal(size=n)); ze=rng.normal(size=n)*10**rng.uniform(-3,3,n)+1j*10**rng.uniform(-6,3,n)
    F=lambda v:(al*v+be)/(v-ze); v=rng.uniform(-D,D,n)-1j*rng.random(n)*rng.integers(0,2,n)
    w1=max(w1,(np.abs(F(v))/((2*D+3)*(1+(D+2)/np.abs(v-ze))*np.maximum(np.abs(F(-1j)),np.abs(F(-2j))))).max())
    zp=rng.uniform(-1,1,n)-1j*rng.uniform(1,2,n); v=rng.uniform(-D,D,n); v0=-be/al; eta=np.minimum(1,np.abs(v-v0)); w2=max(w2,(eta/(D+4)**2*np.abs(F(zp))/np.abs(F(v))).max())
print("(b) (U): max lhs/rhs = %.3f, (D): max lhs/rhs = %.3f (both <=1)"%(w1,w2))
