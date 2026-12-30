# (4.7) and Lemma 4.2/4.3: substitutions and flows, expansions to order Q in the small quantity; worst-case size of u allowed.
exec(open('t2_norms.py').read().split("bad=0; T=0")[0])
import itertools, sys
random.seed(11)
Q=5
def scal(A,c): return {k:v*c for k,v in A.items()}
def one(N): return {((0,)*N,(0,)*N):mp.mpf(1)}
def compose(S,w,a,b,Q):
    """w(theta+a,y+b) as list by order q=0..Q in (a,b)"""
    N=S.N; out=[{} for _ in range(Q+1)]
    # powers
    def expser(ak,sg):   # e^{i sg ak} by order
        r=[one(N)]; 
        for q in range(1,Q+1): r.append(scal(mul(r[-1],ak),mp.mpc(0,sg)/q))
        return r
    E={(k,sg):expser(a[k],sg) for k in range(N) for sg in (1,-1)}
    Y=[]
    for k in range(N):
        e=[0]*N; e[k]=1
        Y.append([{((0,)*N,tuple(e)):mp.mpf(1)},b[k]]+[{}]*(Q-1))
    def mulo(P,R):
        o=[{} for _ in range(Q+1)]
        for i in range(Q+1):
            for j in range(Q+1-i):
                if P[i] and R[j]: o[i+j]=add(o[i+j],mul(P[i],R[j]))
        return o
    for (L,m),v in w.items():
        P=[{(L,(0,)*N):v}]+[{} for _ in range(Q)]
        for k in range(N):
            for _ in range(abs(L[k])): P=mulo(P,E[(k,1 if L[k]>0 else -1)])
            for _ in range(m[k]): P=mulo(P,Y[k])
        for q in range(Q+1): out[q]=add(out[q],P[q])
    return out
bad=0; mx1=mp.mpf(0); mx2=mp.mpf(0)
for trial in range(25):
    N=random.choice([1,2]); S=rsys(N)
    d=mp.mpf(random.choice([1,.5,.1])); sig=mp.mpf(random.choice([0,.5]))
    a=[rs(N,1,1,10) for _ in range(N)]; b=[rs(N,1,1,10) for _ in range(N)]
    nrm=S.fam([(k,a[k]) for k in range(N)]+[(k,b[k]) for k in range(N)],sig)
    u=s*d/(2*cs); lam=(u/nrm)**10
    a=[scal(x,lam) for x in a]; b=[scal(x,lam) for x in b]
    w=[(random.randrange(N),rs(N,2,2,5)) for _ in range(2)]
    comp=[(k,compose(S,F,a,b,Q)) for k,F in w]
    diff=[]
    tot=[]
    for k,o in comp:
        D={}
        for q in range(1,Q+1): D=add(D,o[q])
        diff.append((k,D)); tot.append((k,add(D,o[0])))
    r1=S.fam(tot,sig)/(2*S.fam(w,sig+d)); r2=S.fam(diff,sig)/((2*cs*u/(s*d))*S.fam(w,sig+d))
    mx1=max(mx1,r1); mx2=max(mx2,r2)
    if r1>1 or r2>1: bad+=1; print("VIOLATION",r1,r2)
print("(4.7): 25 tests, violations",bad," max ratio 2|w|:",mp.nstr(mx1,5)," max ratio diff:",mp.nstr(mx2,5))
# Lemma 4.3: Lie series to order Q (each ad_F gains a factor ~|F|), F at the largest allowed size
bad=0; mx=mp.mpf(0); mxw=mp.mpf(0)
for trial in range(25):
    N=random.choice([1,2,3]); S=rsys(N)
    d=mp.mpf(random.choice([.3,.1,.02])); sig=mp.mpf(random.choice([0,.05]))
    F=rs(N,3,2,20); nr=S.ham(F,sig+3*d)
    if nr==0: continue
    F=scal(F,(c2*d**2/nr)**10)
    G=rs(N,3,2,20)
    if S.ham(G,sig+3*d)==0: continue
    term=G; tot=mp.mpf(0)
    for q in range(1,4):
        term=scal(S.pb(term,F),mp.mpf(1)/q)
        tot+=S.ham(term,sig)         # sum over the powers of t, as in the definition
    r=tot/(7913.06*d**-3*S.ham(F,sig+3*d)*S.ham(G,sig+3*d)); mx=max(mx,r)
    if r>1: bad+=1; print("VIOLATION 4.8b",r)
    # flow minus identity: theta_k o phi - theta_k = sum_q ad^q/q!  (first: X_F)
    fam_tot=mp.mpf(0)
    comp=[(k,x) for k,x in S.XF(F)]
    fam_tot+=S.fam(comp,sig+d)
    for q in range(2,4):
        comp=[(k,scal(S.pb(x,F),mp.mpf(1)/q)) for k,x in comp]
        fam_tot+=S.fam(comp,sig+d)
    r=fam_tot/(8/d*S.ham(F,sig+3*d)); mxw=max(mxw,r)
    if r>1: bad+=1; print("VIOLATION 4.8a",r)
print("(4.8): violations",bad," max ratio G o phi - G:",mp.nstr(mx,5)," max ratio phi-id:",mp.nstr(mxw,5))
