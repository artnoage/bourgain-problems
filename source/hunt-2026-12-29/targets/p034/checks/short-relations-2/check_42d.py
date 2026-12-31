import subprocess, numpy as np, itertools, math
rng=np.random.default_rng(7)
def dp(lo,hi,LM,q):
    r=subprocess.run(['./relcount',str(lo),str(hi),str(LM)],input=' '.join(repr(float(x)) for x in q),capture_output=True,text=True,check=True).stdout
    return {(int(a),int(b)):float(c) for a,b,c in (l.split() for l in r.splitlines())}
def brute_relations(I,LM):
    """all relations (dict) of length<=LM on the finite set I, by recursion over the elements"""
    out=[]
    def rec(i,s,L,cur):
        if i==len(I):
            if s==0 and cur: out.append(tuple(cur))
            return
        rec(i+1,s,L,cur)
        for m in (-2,-1,1,2):
            if L+abs(m)<=LM: rec(i+1,s+m*I[i],L+abs(m),cur+[(I[i],m)])
    rec(0,0,0,[]); return out
print('A. The correspondence relation <-> l! ordered tuples, and the DP, on small sets')
for lo,hi,LM in ((3,9,6),(4,14,5),(2,8,8)):
    I=list(range(lo,hi+1)); q=rng.random(len(I)); qd=dict(zip(I,q))
    rel=brute_relations(I,LM); D=dp(lo,hi,LM,q)
    ok=True
    for l in range(1,LM+1):
        direct=sum(math.prod(qd[a] for a,m in r) for r in rel if len(r)==l)
        dpv=sum(v for (a,b),v in D.items() if a==l)
        ok&=abs(direct-dpv)<=1e-9*max(1,abs(direct))
        if l<=4:                      # T_l by brute force, restricted to length<=LM
            T=0.0; cnt=0
            for ns in itertools.permutations(I,l):
                for ms in itertools.product((-2,-1,1,2),repeat=l):
                    if sum(map(abs,ms))<=LM and sum(a*b for a,b in zip(ns,ms))==0:
                        T+=math.prod(qd[a] for a in ns); cnt+=1
            ok&=abs(T/math.factorial(l)-direct)<=1e-9*max(1,abs(direct)) and cnt==math.factorial(l)*sum(1 for r in rel if len(r)==l)
    print(f'   I=[{lo},{hi}] length<={LM}: {len(rel)} relations (m and -m counted separately); DP = direct sum = (1/l!) sum over T_l: {ok}; l=1 relations: {sum(1 for r in rel if len(r)==1)}')
print('B. Expected number of relations with support size l and any length against 4^l/l! qmax (sum q)^(l-1);')
print('   and the expected number of relations of length <=2k against qmax sum_{l=2}^{2k} (4 Kd)^l/l!')
worst=0; worst2=0
for n in (60,120,250,500):
    lo=int(math.isqrt(n))+1; ms=np.arange(lo,n+1)
    for name,f in (('flat',lambda m:0*m+1.0),('m^-1/2',lambda m:m**-.5),('1/m',lambda m:1.0/m),('random',lambda m:rng.random(len(m))),('blocks',lambda m:1.0*((m//7)%3==0)+1e-9)):
        for mult in (1.0,2.0,4.0):
            w=f(ms.astype(float)); Kd=mult*math.log(n); q=np.minimum(1,w*Kd/w.sum()); S=q.sum(); qm=q.max()
            LM=8 if n<=250 else 6
            D=dp(lo,n,LM,q); rat=[]
            for l in range(1,LM+1):
                e=sum(v for (a,b),v in D.items() if a==l); b=4**l/math.factorial(l)*qm*S**(l-1)
                rat.append(e/b); 
                if l==1: assert e==0
            for k in range(1,LM//2+1):
                e=sum(v for (a,b),v in D.items() if b<=2*k); b=qm*sum((4*S)**l/math.factorial(l) for l in range(2,2*k+1))
                worst2=max(worst2,e/b)
            worst=max(worst,max(rat))
            if mult==2.0: print(f'   n={n} {name:7s} Kd={S:.2f} qmax={qm:.3g}: exact/bound for l=2..{LM}: '+' '.join('%.3g'%x for x in rat[1:]))
print('   largest ratio exact/bound over all cases: per support size %.4f, per length %.4f (must be <=1)'%(worst,worst2))
print('C. sum_{l<=s} x^l/l! <= (e x/s)^s for 0<s<=x on a grid')
bad=0;cnt=0;mx=0
for x in np.concatenate([np.linspace(.1,5,50),np.linspace(5,300,120)]):
    for s in np.linspace(0.02,1,60)*x:
        L=math.floor(s); v=0.0;t=1.0
        for l in range(0,L+1):
            v+=t; t*=x/(l+1)
        lhs=math.log(v); rhs=s*(1+math.log(x/s)); cnt+=1; mx=max(mx,lhs-rhs)
        if lhs>rhs+1e-12: bad+=1
print(f'   {cnt} pairs, violations {bad}, max of log(lhs)-log(rhs) = {mx:.3g}')
