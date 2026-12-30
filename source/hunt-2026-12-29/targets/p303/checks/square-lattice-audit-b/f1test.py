"""Finding F1: coins with a non-real critical level w1 exactly on the circle, inside an N-phase (G-phase). The eigen-cycles before and after the level are compared after transport
through |w|<1: expected v' = +-(v +- (n/2) r) in an N-phase, r' = +-(r +- (n/2) v) in a G-phase (n = 2 here), delta_0 unchanged; i per(r) per(v) <r,v> has the same sign on both sides."""
from wall3 import *
from periods import Per
import robustW
def eig(P,w):
    """primitive real and imaginary lattice vectors (as integer combinations of the reduced basis)"""
    o1,o2,e,co=P.lat(w); re=im=None
    for m in range(-6,7):
        for n in range(-6,7):
            if np.gcd(m,n)!=1: continue
            t=m*o1+n*o2
            if abs(t.imag)<1e-7*abs(t) and (re is None or abs(t)<abs(re)): re=t
            if abs(t.real)<1e-7*abs(t) and (im is None or abs(t)<abs(im)): im=t
    return re,im
def area(a,b): return (np.conj(a)*b).imag
def transport(P,vec,path):
    """continuation of two lattice vectors along a path by nearest lattice points"""
    cur=list(vec); old=[None,None]
    for w in path:
        o1,o2,e,co=P.lat(w); A=np.array([[o1.real,o2.real],[o1.imag,o2.imag]])
        for i in (0,1):
            g=cur[i] if old[i] is None else 2*cur[i]-old[i]
            c=np.linalg.solve(A,[g.real,g.imag]); n=np.round(c)
            if max(abs(c-n))>0.3: raise ValueError('step')
            old[i]=cur[i]; cur[i]=n[0]*o1+n[1]*o2
    return cur
def test(K,w1,dist,ty):
    P=Per(K); e=min(0.02,dist/3); a,b=w1*np.exp(-1j*e),w1*np.exp(1j*e)
    path=w1*(1-0*e)+0j; ph=np.linspace(0,np.pi,1500)
    # half circle around w1 inside the disc, from a to b
    r=abs(a-w1); f=np.angle((a-w1)/w1); g=np.angle((b-w1)/w1)     # f ~ -pi/2, g ~ pi/2 ; the inner way passes the angle pi
    pa=[w1*(1+r*np.exp(1j*t)) for t in np.linspace(f,g-2*np.pi,1500)]
    r0,v0=eig(P,a); r1,v1=eig(P,b); rt,vt=transport(P,(r0,v0),pa)
    M=np.array([[rt.real,vt.real],[rt.imag,vt.imag]])
    cr=np.linalg.solve(M,[r1.real,r1.imag]); cv=np.linalg.solve(M,[v1.real,v1.imag])
    d0=2j*np.pi*a*P.W(a*(1-1e-9)); d1=2j*np.pi*b*P.W(b*(1-1e-9)); D0=np.linalg.solve(np.array([[r0.real,v0.real],[r0.imag,v0.imag]]),[d0.real,d0.imag]); D1=np.linalg.solve(np.array([[r1.real,v1.real],[r1.imag,v1.imag]]),[d1.real,d1.imag])
    return np.round(cr,6)+0.,np.round(cv,6)+0.,abs(cr-np.round(cr)).max()+abs(cv-np.round(cv)).max(),np.round(D0,5)+0.,np.round(D1,5)+0.
if __name__=='__main__':
    import sys
    rng=np.random.default_rng(int(sys.argv[1])); N=int(sys.argv[2]); n=0; cnt=Counter()
    while n<N:
        fam=1+int(rng.random()<0.5); C,pt=wallcoin(rng,fam)
        if not balanced(C,0.2): continue
        a=analyse3(C,pt)
        if a is None or a[3]<0.02 or a[0]!=2: continue
        try: cr,cv,err,D0,D1=test(a[4],a[5],a[3],a[1][0])
        except ValueError as ex: print('fail',ex); continue
        n+=1; key=(a[1][0],tuple(abs(cr).round().astype(int)),tuple(abs(cv).round().astype(int))); cnt[key]+=1
        if n<=8: print(a[1],'r after = %s (r,v) before, v after = %s (r,v) before, err %.1e; delta_0 before %s after %s'%(cr,cv,err,D0,D1),flush=True)
    print('(type, |coefficients of r after|, |coefficients of v after|):',dict(cnt))
