# Lemma 3.1: sup_f sum f^2/(delta_U+delta_L) = 1/(4-lambda_max(adjacency of Cayley graph {U^+-1,L^+-1})).
# Lower bounds for this supremum from finite balls (exact arithmetic in Z[sqrt d]/den), for t with exact relations.
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla
from fractions import Fraction as F
def field(d):
    def add(a,b): return (a[0]+b[0],a[1]+b[1])
    def mul(a,b): return (a[0]*b[0]+d*a[1]*b[1],a[0]*b[1]+a[1]*b[0])
    return add,mul
def ball(t,d,maxn):
    add,mul=field(d); neg=lambda a:(-a[0],-a[1]); z=(F(0),F(0)); o=(F(1),F(0)); nt=neg(t)
    def left(g,which):   # left multiplication by U^{+-1}, L^{+-1}
        (a,b,c,e)=g
        if which==0: return (add(a,mul(t,c)),add(b,mul(t,e)),c,e)
        if which==1: return (add(a,mul(nt,c)),add(b,mul(nt,e)),c,e)
        if which==2: return (a,b,add(c,mul(t,a)),add(e,mul(t,b)))
        return (a,b,add(c,mul(nt,a)),add(e,mul(nt,b)))
    idx={(o,z,z,o):0}; order=[(o,z,z,o)]; fr=[(o,z,z,o)]; rows=[];cols=[]
    rad=0
    while len(order)<maxn:
        new=[]
        for g in fr:
            for w in range(4):
                h=left(g,w)
                if h not in idx: idx[h]=len(order); order.append(h); new.append(h)
        fr=new; rad+=1
        if not new: break
    for g in order:
        i=idx[g]
        for w in range(4):
            j=idx.get(left(g,w))
            if j is not None: rows.append(i);cols.append(j)
    A=sp.csr_matrix((np.ones(len(rows)),(rows,cols)),shape=(len(order),)*2)
    return A,rad,len(order)
for name,t,d in [('1/phi',(F(-1,2),F(1,2)),5),('1/sqrt2',(F(0),F(1,2)),2),
                 ('sqrt2-1',(F(-1),F(1)),2),('(3-sqrt5)/2',(F(3,2),F(-1,2)),5),('1/sqrt3',(F(0),F(1,3)),3),('sqrt3/2',(F(0),F(1,2)),3),('2/5',(F(2,5),F(0)),2)]:
    A,r,n=ball(t,d,9000)
    lm=float(sla.eigsh(A,k=1,which='LA',return_eigenvectors=False)[0])
    print(f't={name:12s} radius {r:2d} size {n:6d} lambda_max>={lm:.4f}  => best constant >= {1/(4-lm):.3f}  (text: 1250; free group: {1/(4-2*3**.5):.3f})',flush=True)
