# Lemma 27.1, exact tests (own program).
# (A) random rational configurations: with sum 0 a triple is (A,B,-A-B); its second moment is [A B] M [A B]^t, M=[[2,1],[1,2]].
#     All rational solutions of (27.1): [A' B'] = [A B] U, U M U^t = M, that is U = multiplication by w/conj(w) in Q(omega), or this after conjugation.
# (B) all integer sextuples in a box with S=0, no common index: sum of 1/D = 0 for random rational b, partial sums, Latin square structure (second proof).
from fractions import Fraction as Fr
import random, itertools, sys
random.seed(20261231)
def mulw(a,b,x,y):   # (a+b w)(x+y w), w=e^{2 pi i/3}, w^2=-1-w
    return (a*x-b*y, a*y+b*x-b*y)
def norm(a,b): return a*a-a*b+b*b
def conj(a,b): return (a-b,-b)         # conj(w) = w^2 = -1-w
def rat(): return Fr(random.randint(-9,9),random.randint(1,7))
def bform(d,degenerate=False):
    g=[[0]*d for _ in range(d)]
    for i in range(d):
        for j in range(i,d):
            g[i][j]=g[j][i]=rat()
    return g
def b(g,u,v): return sum(g[i][j]*u[i]*v[j] for i in range(len(u)) for j in range(len(v)))
def sub(u,v): return tuple(x-y for x,y in zip(u,v))
def Ds(g,n,m):
    D=[[None]*3 for _ in range(3)]
    for c in range(3):
        i,j=[t for t in range(3) if t!=c]
        for k in range(3):
            D[c][k]=b(g,sub(n[i],m[k]),sub(n[j],m[k]))
    return D
def mom(p):
    d=len(p[0]); return (tuple(sum(q[i] for q in p) for i in range(d)), tuple(sum(q[i]*q[j] for q in p) for i in range(d) for j in range(d)))
def par(u,v): # parallel
    return all(u[i]*v[j]==u[j]*v[i] for i in range(len(u)) for j in range(len(u)))
stat={}
def test(n,m,tag):
    d=len(n[0]); assert mom(n)==mom(m),tag
    for _ in range(3):
        g=bform(d); D=Ds(g,n,m)
        if any(x==0 for r in D for x in r): stat[(tag,'skipped')]=stat.get((tag,'skipped'),0)+1; continue
        s=sum(1/x for r in D for x in r)
        assert s==0,(n,m,g)
        # partial sums: the classes of the second proof. dir(k,c)=line of m_k-n_c
        cls={}
        lines=[]
        for k in range(3):
            for c in range(3):
                v=sub(m[k],n[c]); assert any(v)
                for t,L in enumerate(lines):
                    if par(L,v): break
                else: lines.append(v); t=len(lines)-1
                cls.setdefault(t,[]).append((c,k))
        assert len(lines)<=3
        for t,pairs in cls.items():
            assert sum(1/D[c][k] for c,k in pairs)==0
        if len(lines)==3:
            for t,pairs in cls.items(): assert len(pairs)==3 and len({c for c,k in pairs})==3 and len({k for c,k in pairs})==3
        stat[(tag,'ok',len(lines))]=stat.get((tag,'ok',len(lines)),0)+1
# (A)
for d in (1,2,3,4,5):
    for typ in ('generic','collinear','two n equal'):
        for refl in (0,1):
            for _ in range(60):
                A=[rat() for _ in range(d)]; B=[rat() for _ in range(d)]
                if typ=='collinear': t=rat(); B=[t*a for a in A]
                if typ=='two n equal': B=A[:]
                if not any(A) : continue
                while True:
                    w=(rat(),rat())
                    if norm(*w)!=0: break
                cw=conj(*w); N=norm(*w)
                r=mulw(w[0],w[1],w[0],w[1]); r=(r[0]/N,r[1]/N)      # w/conj(w) = w^2/N, modulus 1
                assert norm(*r)==1
                # T(x+y w) := real linear with T(1)=n3, T(w)=n1, T(w^2)=n2
                n1,n2=A,B; n3=[-a-c for a,c in zip(A,B)]
                T=lambda z:[z[0]*p+z[1]*q for p,q in zip(n3,n1)]
                assert T((-1,-1))==n2
                pts=[(0,1),(-1,-1),(1,0)]
                m=[]
                for z in pts:
                    z2=conj(*z) if refl else z
                    m.append(tuple(T(mulw(r[0],r[1],z2[0],z2[1]))))
                sh=[rat() for _ in range(d)]
                n=[tuple(a+s for a,s in zip(p,sh)) for p in (n1,n2,n3)]; m=[tuple(a+s for a,s in zip(p,sh)) for p in m]
                random.shuffle(n); random.shuffle(m)
                test(n,m,('A',d,typ,refl))
for k in sorted(stat,key=str): print(k,stat[k])
# (B)
for d,R in ((1,12),(2,3),(3,1)):
    pts=[p for p in itertools.product(range(-R,R+1),repeat=d)]
    buck={}
    for t in itertools.combinations_with_replacement(pts,3): buck.setdefault(mom(t),[]).append(t)
    cnt=0; rep=0; stat.clear()
    for lst in buck.values():
        for n,m in itertools.combinations(lst,2):
            if set(n)&set(m): 
                # a common index must give equal triples (trivial quadruple)
                raise SystemExit('common index with different triples')
            cnt+=1; rep+= (len(set(n))<3 or len(set(m))<3)
            if d==3 and cnt%5: continue
            test(n,m,('B',d))
    print('box',d,R,'non-trivial sextuples (up to order and exchange):',cnt,'with repeated indices:',rep,dict(stat)); sys.stdout.flush()
# the example of the text
import sympy as sp
g11,g12,g22=sp.symbols('g11 g12 g22')
G=[[g11,g12],[g12,g22]]
n=[(3,1),(-1,2),(-2,-3)]; m=[(2,-1),(1,3),(-3,-2)]
X=g11+g12-2*g22; Y=2*g11-g12-g22; Z=2*g11+5*g12+2*g22
tab=[[6*Y,3*Z,2*X],[-2*Z,-6*X,3*Y],[-3*X,-2*Y,6*Z]]
D=Ds(G,n,m)
print('table of the example correct:',all(sp.expand(D[c][k]-tab[c][k])==0 for c in range(3) for k in range(3)), ' sum:',sp.simplify(sum(1/D[c][k] for c in range(3) for k in range(3))), mom(n)==mom(m), mom(n))
