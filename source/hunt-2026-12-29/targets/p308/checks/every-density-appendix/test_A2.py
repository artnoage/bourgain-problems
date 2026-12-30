"""Test of (A.2), of 6.1 and of the constants in Step 1 of A.2 for finite unions of intervals.
F = finite stage of a fat Cantor set (or random union), F_delta = F cap (F - delta)."""
import numpy as np
np.seterr(all='ignore')
from scipy.integrate import quad

def fat_cantor(n, theta=0.6, a=-1.0, b=1.0):
    I=[(a,b)]
    for k in range(1,n+1):
        J=[]
        for (u,v) in I:
            g=(v-u)*theta/2**k      # removed middle part
            m=(u+v)/2
            J += [(u,m-g/2),(m+g/2,v)]
        I=J
    return I

def inter_shift(I,d):
    """I cap (I-d)"""
    J=[(u-d,v-d) for u,v in I]
    out=[]
    i=j=0
    while i<len(I) and j<len(J):
        l=max(I[i][0],J[j][0]); r=min(I[i][1],J[j][1])
        if l<r: out.append((l,r))
        if I[i][1]<J[j][1]: i+=1
        else: j+=1
    return out

def meas(I): return sum(v-u for u,v in I)

def Gstar(I,x):
    """boundary value of (1/2) int_I dy/(y-z) from above"""
    s=np.zeros_like(x); ind=np.zeros_like(x)
    for u,v in I:
        s+=np.log(np.abs((v-x)/(u-x))); ind+=((x>u)&(x<v))
    return 0.5*(s+1j*np.pi*ind)

def hstar(I,x): return np.pi*np.tanh(Gstar(I,x)/2)

def grid(I,J):
    """nodes adapted to all end points: Gauss-Legendre on geometric partitions"""
    pts=sorted(set([p for t in I+J for p in t]))
    gl,gw=np.polynomial.legendre.leggauss(8)
    X=[];Wt=[]
    def add(a,b):
        # geometric refinement at both ends of [a,b]
        m=(a+b)/2; h=(b-a)/2
        k=np.arange(0,45)
        e=np.concatenate([[0.0],h*2.0**(-k[::-1])])
        for l,r in zip(e[:-1],e[1:]):
            X.append(a+(l+r)/2+(r-l)/2*gl); Wt.append((r-l)/2*gw)
            X.append(b-(l+r)/2-(r-l)/2*gl); Wt.append((r-l)/2*gw)
    for a,b in zip(pts[:-1],pts[1:]):
        if b>a: add(a,b)
    # tails
    lo,hi=pts[0],pts[-1]
    e=np.concatenate([[0.0],2.0**np.arange(-45,25)])
    for l,r in zip(e[:-1],e[1:]):
        X.append(hi+(l+r)/2+(r-l)/2*gl); Wt.append((r-l)/2*gw)
        X.append(lo-(l+r)/2-(r-l)/2*gl); Wt.append((r-l)/2*gw)
    return np.concatenate(X),np.concatenate(Wt)

def main():
    print("check 6.1: h(z) = int Phi/(y-z), 0<=Phi<=1, |h|<pi")
    for n in (0,2,4):
        I=fat_cantor(n)
        x,w=grid(I,I)
        hs=hstar(I,x)
        ind=np.zeros_like(x)
        for u,v in I: ind+=((x>u)&(x<v))
        Phi=np.where(ind>0,hs.imag/np.pi,0)
        ok=np.isfinite(hs)
        err=0
        for z in (0.3+0.2j,-0.7+0.01j,2+1j,0.05+1e-3j):
            G=0.5*sum(np.log((v-z)/(u-z)) for u,v in I)   # Im>0 branch
            h=np.pi*np.tanh(G/2)
            hh=np.sum((w*Phi/(x-z))[ok])
            err=max(err,abs(h-hh)/abs(h))
        print(n,"|F|=%.4f"%meas(I),"Phi in [%.3g,%.3g]"%(np.nanmin(Phi),np.nanmax(Phi)),"max|h*|/pi=%.6f"%(np.nanmax(np.abs(hs))/np.pi),"Im h* off F: %.2g"%np.nanmax(np.abs(np.where(ind==0,hs.imag,0))),"rel.err of the representation %.2g"%err)

    print("check (A.2): ||h_d*-h*||_2 <= pi^2 alpha^{1/2}; also ||G_d*-G*||_2 <= pi alpha^{1/2} (true value pi*sqrt(alpha/2))")
    worst=0
    for n in (0,1,3,5,7):
        I=fat_cantor(n)
        for d in (0.5,0.1,0.03,0.01,-0.01,0.003,0.001,1e-4):
            J=inter_shift(I,d)
            if not J: continue
            al=meas(I)-meas(J)
            x,w=grid(I,J)
            D=hstar(I,x)-hstar(J,x); DG=Gstar(I,x)-Gstar(J,x)
            ok=np.isfinite(D)&np.isfinite(DG)
            nh=np.sqrt(np.sum((w*np.abs(D)**2)[ok])); nG=np.sqrt(np.sum((w*np.abs(DG)**2)[ok]))
            r=nh/(np.pi**2*np.sqrt(al)); rG=nG/(np.pi*np.sqrt(al/2))
            worst=max(worst,r)
            print(f"stage {n} d={d:8.4g} alpha={al:.5f} ||dh||/(pi^2 sqrt(alpha))={r:.4f}  ||dG||/(pi sqrt(alpha/2))={rG:.6f}")
    print("largest ratio in (A.2):",worst)

if __name__=="__main__": main()
