"""I(tau) = int_{-W}^{W} N^*N ds for C(tau), high precision; W=0.05 (no other critical energy in the window)."""
import mpmath as mp, sys, time
from drv import *; from walls import *
W=mp.mpf('0.05')
def pieces(c,ns,h,cut,ratio=2):
    t,om=c['t'],c['om']; P=[]
    A=2*abs(t)**mp.mpf(1.5)
    f=lambda x: mp.nstr(mp.mpf(mp.re(x)),mp.mp.dps)
    if t<0:
        # centre: singularities at om +- i A
        g=[-A,-A/2,0,A/2,A]
        g=[om+x for x in g]
        for a,b in zip(g[:-1],g[1:]): P.append("L %s %s %d"%(f(a),f(b),ns))
        r0=A
    else:
        lo,hi=mp.re(c['s_lo']),mp.re(c['s_hi'])
        if lo>hi: lo,hi=hi,lo
        P+= ["E %s %s %r %r"%(f(lo),f(om-lo),h,cut),"E %s %s %r %r"%(f(hi),f(om-hi),h,cut),"E %s %s %r %r"%(f(lo),f(-A),h,cut),"E %s %s %r %r"%(f(hi),f(A),h,cut)]
        r0=2*A
        # fix rounding: the L panels start exactly where the E pieces end
        start_hi=hi+A; start_lo=lo-A
    # outward geometric panels
    for sg in (1,-1):
        x=om+sg*r0
        if t>0: x=start_hi if sg>0 else start_lo
        d=abs(x-om)
        while True:
            d2=d*ratio; y=om+sg*d2
            if abs(y)>=W*mp.mpf('0.8'): y=sg*W
            a,b=(x,y) if sg>0 else (y,x)
            P.append("L %s %s %d"%(f(a),f(b),ns)); x=y; d=d2
            if y==sg*W: break
    return P
def integral(tau,prec,nk,ns,h,cut):
    c=crit(tau); P=pieces(c,ns,h,cut)
    L=head(c['C'],prec,nk)+["I %d"%len(P)]+P
    return c,run(L)[0]
if __name__=="__main__":
    mp.mp.dps=int(sys.argv[2]); eps=mp.mpf(sys.argv[3]); sg=int(sys.argv[1])
    prec,nk,ns=int(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6]); h=float(sys.argv[7]); cut=float(sys.argv[8])
    tau=sg*eps**4/c1; t0=time.time(); c,S=integral(tau,prec,nk,ns,h,cut)
    print("t",mp.nstr(c['t'],20),"time",round(time.time()-t0,1))
    print(mp.nstr(S[0,0].real,70)); print(mp.nstr(S[1,2].real,70)); print(mp.nstr(S[1,2].imag,70))
