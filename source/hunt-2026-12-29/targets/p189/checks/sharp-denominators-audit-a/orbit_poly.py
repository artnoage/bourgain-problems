# Test of 4.1/4.2: coefficients of prod_{k in O}(lambda - g_k(v)) are polynomials in v of degree <= j (resp. j/2)
import itertools, mpmath as mp
mp.mp.dps=120
def eigs(V,b):
    N=len(V); A=mp.matrix(N,N)
    for i in range(N):
        A[i,i]=V[i]
        if i+1<N: A[i,i+1]=b[i]; A[i+1,i]=b[i]
    E,_=mp.eigsy(A)
    return [E[i] for i in range(N)]
def orbit(k,signs):
    s=set(itertools.permutations(k))
    if signs:
        t=set()
        for q in s:
            for e in itertools.product([1,-1],repeat=len(q)):
                t.add(tuple(a*b for a,b in zip(q,e)))
        s=t
    return sorted(s)
def coeffs(gs):
    p=[mp.mpf(1)]
    for g in gs:
        q=p+[mp.mpf(0)]
        for i in range(len(p)): q[i+1]-=g*p[i]
        p=q
    return p  # p[j] coefficient of lambda^(n-j)
def degree(vals):
    # vals on equally spaced points; degree by finite differences
    d=list(vals); scale=max(abs(x) for x in vals)+1
    deg=-1; j=0
    while len(d)>1:
        if max(abs(x) for x in d)<scale*mp.mpf(10)**(-60): return j-1
        d=[d[i+1]-d[i] for i in range(len(d)-1)]; j+=1
    return None
tests=[((mp.mpf('0.3'),mp.mpf('-1.2')),(mp.mpf('0.7'),),(1,-1)),
       ((mp.mpf('0.3'),mp.mpf('-1.2')),(mp.mpf('0.7'),),(3,-2)),
       ((mp.mpf('0.3'),mp.mpf('-1.2'),mp.mpf('0.55')),(mp.mpf('0.7'),mp.mpf('-1.1')),(2,-1,0)),
       ((mp.mpf('0.3'),mp.mpf('-1.2'),mp.mpf('0.55')),(mp.mpf('0.7'),mp.mpf('-1.1')),(1,1,-2)),
       ((mp.mpf('0.3'),mp.mpf('-1.2'),mp.mpf('0.55')),(mp.mpf('0.7'),mp.mpf('-1.1')),(1,1,1)),
       ((mp.mpf('0.3'),mp.mpf('-1.2'),mp.mpf('0.55'),mp.mpf('1.4')),(mp.mpf('0.7'),mp.mpf('-1.1'),mp.mpf('0.9')),(1,-1,0,0))]
e0=mp.mpf('0.37')
for V,b,k in tests:
    for signs in (False,True):
        for x in range(len(V)):
            O=orbit(k,signs); n=len(O)
            pts=[]
            shift=mp.mpf(6) if signs else mp.mpf(-3)   # positivity for the square roots
            for t in range(n+4):
                W=[v+ (5 if signs else 0) for v in V]; W[x]=shift+mp.mpf(t)/2
                E=eigs(W,b)
                if signs:
                    assert min(E)>0
                    E=[mp.sqrt(e) for e in E]
                pts.append(coeffs([sum(ki*Ei for ki,Ei in zip(q,E))-e0 for q in O]))
            degs=[degree([p[j] for p in pts]) for j in range(n+1)]
            bound=[ (j//2 if signs else j) for j in range(n+1)]
            ok=all(d is not None and d<=bd for d,bd in zip(degs,bound))
            print("N=%d k=%s signs=%s x=%d |O|=%d ok=%s degs=%s"%(len(V),k,signs,x+1,n,ok,degs if n<=12 else str(degs[:12])+'...'))
