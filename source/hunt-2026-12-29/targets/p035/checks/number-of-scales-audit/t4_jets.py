# Theorem 4: norm of the jet field P_{(x,nu)}(z,s) = (s-nu)^lam/lam! * J_x g(z) on S = R x Z (d = 1), exact rational jets.
# g is 1-periodic, g^{(j)} = step function with values in [-1,1] of mean 0 (random rational break points); all quantities rational,
# only the final division by D^(k-gamma-l) is done in floating point.
from fractions import Fraction as F
import random, math
random.seed(1)

class PerSpline:
    """1-periodic function with g^{(j)} = step function of mean zero, all lower derivatives periodic."""
    def __init__(self, j, m):
        self.j=j
        br=sorted(set([F(0)]+[F(random.randrange(1,10**6),10**6) for _ in range(m)]))
        self.br=br+[F(1)]
        val=[F(random.choice([-1,1])) for _ in br]
        mean=sum(v*(b-a) for v,a,b in zip(val,self.br[:-1],self.br[1:]))
        val=[(v-mean)/2 for v in val]             # |values| <= 1, mean 0
        # pieces: list of polynomial coefficient lists (in t-a) for derivatives of order j, j-1, ..., 0
        pieces=[[v] for v in val]
        self.der={j:pieces}
        for r in range(j-1,-1,-1):
            new=[];c=F(0)
            for (a,b),p in zip(zip(self.br[:-1],self.br[1:]),pieces):
                q=[c]+[p[i]/(i+1) for i in range(len(p))]
                new.append(q); h=b-a
                c=sum(q[i]*h**i for i in range(len(q)))
            assert c==0                           # periodic
            # subtract the mean so that the next primitive is periodic, too
            if r>0:
                mean=F(0)
                for (a,b),q in zip(zip(self.br[:-1],self.br[1:]),new):
                    h=b-a; mean+=sum(q[i]*h**(i+1)/(i+1) for i in range(len(q)))
                for q in new: q[0]-=mean
            self.der[r]=new; pieces=new
    def d(self,r,x):
        t=x-math.floor(x)
        lo,hi=0,len(self.br)-1
        while hi-lo>1:
            mid=(lo+hi)//2
            if self.br[mid]<=t: lo=mid
            else: hi=mid
        q=self.der[r][lo]; h=t-self.br[lo]
        return sum(q[i]*h**i for i in range(len(q)))

def jet_der(g,j,lam,x,nu,z,s,gam,l):
    """d_z^gam d_s^l P_{(x,nu)}(z,s)"""
    if l>lam or gam>j-1: return F(0)
    a=(s-nu)**(lam-l)/F(math.factorial(lam-l)) if lam-l>0 else F(1)
    return a*sum(g.d(gam+b,x)*(z-x)**b/F(math.factorial(b)) for b in range(j-gam))

def test(j,k,N=4000):
    lam=k-j; g=PerSpline(j,12)
    best={'same':0.0,'diff':0.0,'diff_far':0.0}
    for it in range(N):
        x=F(random.randrange(10**6),10**6); nu=F(0)
        e=random.uniform(-6,3); y=x+F(random.choice([-1,1]))*F(int(10**(e+9)),10**9)
        if it%2==0: nup=F(0)
        else: nup=F(random.choice([-1,1])*int(10**random.uniform(0,3)))
        if x==y and nu==nup: continue
        D=math.sqrt(float((x-y)**2+(nu-nup)**2))
        for gam in range(k):
            for l in range(k-gam):
                w=jet_der(g,j,lam,x,nu,x,nu,gam,l)-jet_der(g,j,lam,y,nup,x,nu,gam,l)
                r=abs(float(w))/D**(k-gam-l)
                key='same' if nu==nup else ('diff' if D<30 else 'diff_far')
                best[key]=max(best[key],r)
    return best
for k in range(1,6):
    for j in range(1,k+1):
        b=test(j,k,1500)
        print("k=%d j=%d  sup same layer %.3f   other layers D<30 %.3f   D>=30 %.4f"%(k,j,b['same'],b['diff'],b['diff_far']))
