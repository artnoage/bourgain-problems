"""robust structure of the circle for coins with very close critical levels: 130-digit levels, exact trigonometric Hessian, phase type from the unimodular roots of the two quartics."""
import numpy as np, mpmath as mp
from itertools import combinations
EX=[(1,0,0),(-1,0,1),(0,1,0),(0,-1,1)]
class Coin:
    def __init__(s,C0,dps=130):
        mp.mp.dps=dps; C=mp.matrix(C0.tolist())
        for _ in range(8): C=(C+(C.H)**-1)/2
        s.C=C; A={}
        for m in range(5):
            for S in combinations(range(4),m):
                d=mp.det(mp.matrix([[C[i,j] for j in S] for i in S])) if m else mp.mpf(1); e=[1,1,0]
                for i in S: e=[e[k]+EX[i][k] for k in range(3)]
                A[tuple(e)]=A.get(tuple(e),0)+(-1)**m*d
        s.A=A; s.det=mp.det(C)
    def P(s,w): return {(i,j):sum(s.A.get((i,j,n),0)*w**n for n in range(3)) for i in range(3) for j in range(3)}
    def quart(s,w,swap=False):
        P=s.P(w)
        if swap: P={(j,i):v for (i,j),v in P.items()}
        Q=[mp.mpf(0)]*5
        for i in range(3):
            for k in range(3): Q[i+k]+=P[i,1]*P[k,1]-4*P[i,2]*P[k,0]
        return Q,P
    def disc(s,w):
        (e,d,c,b,a),_=s.quart(w); I=12*a*e-3*b*d+c*c; J=72*a*c*e+9*b*c*d-27*a*d*d-27*e*b*b-2*c**3; return (4*I**3-J**2)/27
    def levels(s):
        N=32; v=[s.disc(mp.expjpi(mp.mpf(2*k)/N)) for k in range(N)]; co=[sum(v[k]*mp.expjpi(-mp.mpf(2*k*j)/N) for k in range(N))/N for j in range(25)]
        r=mp.polyroots([co[4+16-k] for k in range(17)],maxsteps=6000,extraprec=1500); re=[];no=[]
        for w in r:
            if abs(mp.log(abs(w)))<mp.mpf(10)**(-40): re.append(mp.arg(w)%(2*mp.pi))
            else: no.append(w)
        return sorted(re),no
    def ctype(s,th):
        w=mp.expj(th); z=mp.expj(th/2); Q,P=s.quart(w); rt=mp.polyroots(Q[::-1],maxsteps=6000,extraprec=1500)
        i,j=min(((i,j) for i in range(4) for j in range(i)),key=lambda t:abs(rt[t[0]]-rt[t[1]])); X=(rt[i]+rt[j])/2; al=sum(P[i,2]*X**i for i in range(3)); be=sum(P[i,1]*X**i for i in range(3)); Y=-be/(2*al)
        h=[[0,0],[0,0]]; D=mp.sqrt(s.det)
        for (i,j,n),v in s.A.items():
            t=v*X**(i-1)*Y**(j-1)*w**(n-1)/D; q=(i-1,j-1)
            for a in (0,1):
                for b in (0,1): h[a][b]-=t*q[a]*q[b]
        det=h[0][0]*h[1][1]-h[0][1]*h[1][0]; return ('s' if mp.re(det)<0 else 'e'),float(abs(mp.im(det))/abs(det))
    def phase(s,th):
        """N, G or - """
        w=mp.expj(th); res=[]
        for sw in (False,True):
            Q,P=s.quart(w,sw); rt=mp.polyroots(Q[::-1],maxsteps=6000,extraprec=1500); u=sum(1 for x in rt if abs(abs(x)-1)<mp.mpf(10)**(-30)); X=mp.expj(mp.mpf('0.7312')); al=sum(P[i,2]*X**i for i in range(3)); be=sum(P[i,1]*X**i for i in range(3)); ga=sum(P[i,0]*X**i for i in range(3)); y=(-be+mp.sqrt(be*be-4*al*ga))/(2*al)
            res.append((u,abs(abs(y)-1)<mp.mpf(10)**(-30)))
        if any(u==0 and r for u,r in res): return 'N'
        if all(u in (0,4) for u,r in res): return 'g'      # 0 or 2 contractible ovals: type G or D
        return '-'
    def struct(s):
        re,no=s.levels(); n=len(re); ty=[s.ctype(t)[0] for t in re]; ph=[]
        for i in range(n):
            a=re[i]; b=re[(i+1)%n]+(2*mp.pi if i==n-1 else 0); p=s.phase((a+b)/2); ph.append(((a+b)/2,b-a,'G' if p=='g' and ty[i]==ty[(i+1)%n]=='e' else p))
        return re,no,ty,ph
