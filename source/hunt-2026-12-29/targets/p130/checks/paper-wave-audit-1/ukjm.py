# Polynomials in the basis U_k J^m of Section 4 (exact rules (4.1),(4.2)), brackets, entries g_{p,k}, quasi-norm.
import itertools, math
from collections import defaultdict
class Alg:
    def __init__(s,A):        # A: list of amplitudes A_j>0
        s.A=list(A); s.N=len(A); s.z0=(0,)*s.N
        s.letters=[(j,sg) for j in range(s.N) for sg in (1,-1)]
    def chi(s,a):
        v=[0]*s.N; v[a[0]]=a[1]; return tuple(v)
    def add(s,*Fs):
        R=defaultdict(lambda:0)
        for F in Fs:
            for q,c in F.items(): R[q]+=c
        return {q:c for q,c in R.items() if c!=0}
    def scale(s,c,F): return {q:c*x for q,x in F.items() if c*x!=0}
    def mulmono(s,k,m,k2,m2):
        # U_k J^m U_k2 J^m2 = U_{k+k2} J^{m+m2} prod_{k_j k2_j<0}(A_j^2+J_j)^{min}
        kk=tuple(a+b for a,b in zip(k,k2)); mm=[a+b for a,b in zip(m,m2)]
        out=[(tuple(mm),1)]
        for j in range(s.N):
            if k[j]*k2[j]<0:
                e=min(abs(k[j]),abs(k2[j])); new=[]
                for (mq,c) in out:
                    for t in range(e+1):
                        mt=list(mq); mt[j]+=t
                        new.append((tuple(mt),c*math.comb(e,t)*s.A[j]**(2*(e-t))))
                out=new
        return kk,out
    def mul(s,F,G):
        R=defaultdict(lambda:0)
        for (k,m),c in F.items():
            for (k2,m2),d in G.items():
                kk,o=s.mulmono(k,m,k2,m2)
                for mq,e in o: R[(kk,mq)]+=c*d*e
        return {q:c for q,c in R.items() if c!=0}
    def d(s,a,F):
        j,sg=a; R=defaultdict(lambda:0); ch=s.chi(a); neg=tuple(-x for x in ch)
        for (k,m),c in F.items():
            if sg*k[j]>0:
                kk=tuple(x-y for x,y in zip(k,ch)); R[(kk,m)]+=c*abs(k[j])
            if m[j]>0:
                mm=list(m); mm[j]-=1
                kk,o=s.mulmono(k,tuple(mm),neg,s.z0)
                for mq,e in o: R[(kk,mq)]+=c*m[j]*e
        return {q:c for q,c in R.items() if c!=0}
    def br(s,F,G):      # {F,G}
        R={}
        for j in range(s.N):
            R=s.add(R,s.scale(-1j,s.mul(s.d((j,1),F),s.d((j,-1),G))),s.scale(1j,s.mul(s.d((j,-1),F),s.d((j,1),G))))
        return {q:c for q,c in R.items() if abs(c)>0 and q!=(s.z0,s.z0)}
    def brp(s,F,G):     # {F,G}_+
        R={}
        for (j,sg) in s.letters: R=s.add(R,s.mul(s.d((j,sg),F),s.d((j,-sg),G)))
        return {q:c for q,c in R.items() if q!=(s.z0,s.z0)}
    def P(s,F,test): return {q:c for q,c in F.items() if test(sum(q[1]))}
    def maj(s,F): return {q:abs(c) for q,c in F.items()}
    def ev(s,F,z,zb):
        t=0
        for (k,m),c in F.items():
            x=c
            for j in range(s.N):
                x*= (z[j]**k[j] if k[j]>0 else (zb[j]**(-k[j]) if k[j]<0 else 1))
                if m[j]: x*=(z[j]*zb[j]-s.A[j]**2)**m[j]
            t+=x
        return t
    def entries(s,B,rho,pmax=None):
        # g_{p,k}(B;rho)= rho^{p-1}/p! sup_{a1..ap} sum_b [b] B[b;a1..ap]_k   for B>=0
        g={}
        p=0
        cur={(): B}
        while True:
            level=defaultdict(float)
            for w,F in cur.items():
                tot=defaultdict(float)
                for b in s.letters:
                    for (k,m),c in s.d(b,F).items():
                        if sum(m)==0:
                            x=c*(b[0]+1)
                            for j in range(s.N): x*=s.A[j]**abs(k[j])
                            tot[k]+=x
                for k,x in tot.items(): level[k]=max(level[k],x)
            for k,x in level.items(): g[(p,k)]=x*rho**(p-1)/math.factorial(p)
            # next derivatives (multisets are enough)
            new={}
            for w,F in cur.items():
                for a in s.letters:
                    if w and a<w[-1]: continue
                    G=s.d(a,F)
                    if G: new[w+(a,)]=G
            cur=new; p+=1
            if not cur or (pmax is not None and p>pmax): break
        return g
    def qn(s,B,rho,sexp,xi=None):
        g=s.entries(s.maj(B),rho); t=0
        for (p,k),x in g.items():
            if x>0:
                w=1.0
                if xi is not None:
                    for j in range(s.N): w*=xi[j]**(-sexp*abs(k[j]))
                t+=w*x**sexp
        return t
