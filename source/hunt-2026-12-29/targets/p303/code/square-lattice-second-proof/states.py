"""Independent check of the state diagram with positive orientations (sig=+1) and of the monodromy trace of Section 9.2, Step 4.
H_1 = Z^2, form <a,b> = a0*b1-a1*b0.  delta_0=(1,0).  T_k(a)=a+<k,a>k.  c' = T c at every letter (counterclockwise, identification inside |w|<1)."""
import itertools
from fractions import Fraction as Fr
J=lambda a,b:a[0]*b[1]-a[1]*b[0]
def mul(A,B): return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def app(A,v): return tuple(sum(A[i][k]*v[k] for k in range(2)) for i in range(2))
def tw(k,n=1): # columns = images of basis vectors
    e=((1,0),(0,1)); im=[tuple(a[i]+n*J(k,a)*k[i] for i in range(2)) for a in e]; return ((im[0][0],im[1][0]),(im[0][1],im[1][1]))
from math import gcd
def prim(v): g=gcd(abs(v[0]),abs(v[1])); return (v[0]//g,v[1]//g)
def eig(c,sgn):
    # primitive vector with c a = sgn a
    M=((c[0][0]-sgn,c[0][1]),(c[1][0],c[1][1]-sgn))
    for row in M:
        if row!=(0,0): return prim((-row[1],row[0]))
d0=(1,0)
def state(c):
    r,v=eig(c,1),eig(c,-1)
    if J(r,v)<0: v=(-v[0],-v[1])
    g=J(r,v); x=Fr(J(d0,v),g); y=Fr(J(r,d0),g)      # d0 = x r + y v ; overall sign of (r,v) not fixed
    return r,v,g,x,y
def typ(g,x,y):
    if g==2: return 'O-' if x*y>0 else 'O+'
    if y==0: return 'N'
    if x==0: return 'G'
    return 'D-' if x*y>0 else 'D+'
def letter(c,l):
    r,v,g,x,y=state(c); return mul(tw(v if l=='s' else r),c)
ALLOWED={'N','G','O-','O+','D-','D+'}
def ok(g,x,y): return (g==2 and abs(x)==abs(y)==Fr(1,2)) or (g==1 and (abs(x),abs(y)) in ((1,0),(0,1),(1,1)))
start={'N':((1,0),(0,-1))}
seen={}; todo=[start['N']]; tr=set()
allc=[start['N']]
while todo:
    c=todo.pop(0); r,v,g,x,y=state(c); t=typ(g,x,y)
    if len(allc)>4000: break
    for l in 'se':
        c2=letter(c,l); s2=state(c2)
        good=ok(*s2[2:]); tr.add((t,l,typ(*s2[2:]) if good else 'impossible'))
        if good and c2 not in allc: allc.append(c2); todo.append(c2)
print('transitions:'); [print('  ',x) for x in sorted(tr)]
# trace of the monodromy around D for alternating strings, N = 4..8, q = 0..9
worst=-99; bad=0
for t0,seq in (('O-','se'),('O-','es'),('D-','es'),('O+','es'),('O+','se'),('D+','se')):
    for c0 in [c for c in allc if typ(*state(c)[2:])==t0][:6]:
        for q in range(0,10):
            c=c0; good=True
            for k in range(q):
                c=letter(c,seq[k%2]); s=state(c)
                if not ok(*s[2:]) or typ(*s[2:]) in 'NG': good=False; break
            if not good: continue
            for N in range(4,9):
                M=mul(mul(c,tw(d0,-N)),mul(c0,tw(d0,N))); t=M[0][0]+M[1][1]; nu0=J(d0,app(c0,d0)); nu1=J(d0,app(c,d0))
                f=Fr(nu0,nu1)+Fr(nu1,nu0)-nu0*nu1*(N+Fr(q,2))**2
                if f!=t: bad+=1
                worst=max(worst,t)
print('formula (9.4) with N+q/2: mismatches',bad,' largest trace',worst)
