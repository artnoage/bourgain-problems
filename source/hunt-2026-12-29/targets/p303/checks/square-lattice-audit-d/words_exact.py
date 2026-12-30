"""exact integer check of 6.4, (6.3) and of Step 4 of 9.2: real structures as 2x2 integer matrices.  auditor's code
basis (d,f), <d,f>=1, d = delta_0.  c = real structure on H_1, det -1, trace 0, <ca,cb> = -<a,b>.
crossing a real critical level counterclockwise: c' = T_x c, T_x(a) = a + sig <x,a> x, x = v (saddle, cv=-v), x = r (extremum, cr=r)."""
from fractions import Fraction as Fr
from math import gcd
from itertools import product
def mul(A,B): return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def app(A,x): return tuple(sum(A[i][k]*x[k] for k in range(2)) for i in range(2))
def br(a,b): return a[0]*b[1]-a[1]*b[0]
def tr(A): return A[0][0]+A[1][1]
def inv(A):
    D=A[0][0]*A[1][1]-A[0][1]*A[1][0]; assert abs(D)==1
    return ((A[1][1]*D,-A[0][1]*D),(-A[1][0]*D,A[0][0]*D))
def eig(c,e):
    """primitive integer vector x with cx = e x"""
    a,b=c[0][0]-e,c[0][1]; g,h=c[1][0],c[1][1]-e
    x=(-b,a) if (a,b)!=(0,0) else (-h,g); n=gcd(*x); return (x[0]//n,x[1]//n)
def Tv(x,sig,n=1):
    # columns = images of d,f
    def t(a): s=sig*n*br(x,a); return (a[0]+s*x[0],a[1]+s*x[1])
    p,q=t((1,0)),t((0,1)); return ((p[0],q[0]),(p[1],q[1]))
def typ(c,sig):
    p,nu=c[0][0],c[1][0]          # c d = p d + nu f
    if nu==0: return 'N' if p==1 else 'G'
    # eps = sign(xy<v,r>) with d = x r + y v
    r,v=eig(c,1),eig(c,-1); D=br(r,v); x=Fr(br((1,0),v),D); y=Fr(br(r,(1,0)),D); eps=1 if x*y*br(v,r)>0 else -1
    return {1:'O',2:'D'}[abs(nu)]+('+' if eps==sig else '-') if abs(nu) in(1,2) else '?%d'%nu
def cross(c,l,sig): return mul(Tv(eig(c,-1) if l=='s' else eig(c,1),sig),c)
TAB={('N','s'):'O-',('O-','s'):'D-',('O-','e'):'G',('D-','e'):'O-',('G','e'):'O+',('O+','e'):'D+',('D+','s'):'O+',('O+','s'):'N'}
bad=0; cnt=0; worst=None; diag=0
for sig in(1,-1):
  # all transitions from every type and every lattice position kappa
  for k in range(-3,4):
    for c in [((1,2*k),(0,-1)),((1,2*k+1),(0,-1)),((-1,2*k),(0,1)),((-1,2*k+1),(0,1))]+[((p,(1-p*p)//nu),(nu,-p)) for p in range(-6,7) for nu in(1,-1,2,-2) if (1-p*p)%nu==0]:
      t=typ(c,sig)
      for l in 'se':
        t2=typ(cross(c,l,sig),sig)
        # allowed iff the new type is one of N,G,O,D with |<r,v>| compatible with 6.3; compare with the table
        if (t,l) in TAB: diag+=1; bad+=(t2!=TAB[(t,l)]) and not (t in 'NG' and t2 not in ('O-','O+')) 
  for i,j,i2,j2 in product(range(5),repeat=4):
    n=i+j+i2+j2
    if n>4: continue
    w='s'+'se'*i+'e'+'|'+'e'+'es'*j+'s'+'|'+'s'+'se'*i2+'e'+'|'+'e'+'es'*j2+'s'
    parts=w.split('|')
    for k0 in (0,1):                       # N: c d = d, c f = k0 d - f; |<r,v>| = 1 needs k0 even or odd: test
      c=((1,k0),(0,-1)); r,v=eig(c,1),eig(c,-1)
      if abs(br(r,v))!=1: continue
      c0=c; seq=[c]; ok=True; gaps=[]
      for part in parts:
        g=[]
        for m,l in enumerate(part):
          t=typ(c,sig); c1=cross(c,l,sig)
          if (t,l) not in TAB or typ(c1,sig)!=TAB[(t,l)]: ok=False
          c=c1
          if m<len(part)-1: g.append(c)
        gaps.append(g)
      assert ok,(w,sig)
      # c at the end in the basis transported once around just inside the circle:  c = T^-Nin c0 T^Nin
      sol=[N for N in range(-40,41) if mul(mul(inv(Tv((1,0),sig,N)),c0),Tv((1,0),sig,N))==c]
      assert len(sol)==1 and sol[0]==8-n,(w,sol); Nin=sol[0]; assert 2*Nin+8+2*n==24
      for g in gaps:
        for a in range(len(g)):
          for b in range(a,len(g)):
            for N in range(4,Nin+1):
              T=Tv((1,0),sig,N); M=mul(mul(mul(inv(T),g[a]),T),g[b]); q=b-a; t=tr(M); cnt+=1
              na,nb=g[a][1][0],g[b][1][0]; assert na*nb>0
              assert Fr(t)==Fr(na,nb)+Fr(nb,na)-na*nb*(N+Fr(q,2))**2 and t<=Fr(5,2)-(N+Fr(q,2))**2 and t<-2
              worst=t if worst is None else max(worst,t)
print('transition checks',diag,'bad',bad,'| words ok; N_in = 8-(i+j+i2+j2) for all words; loops around D checked:',cnt,'largest trace',worst)
