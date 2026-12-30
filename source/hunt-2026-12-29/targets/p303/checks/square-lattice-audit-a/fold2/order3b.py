"""The ten coins of findfold.py where a third level lies within 1e-9 of the A_2 level: are they all close to an A_3 coin?  Estimate from the local form: along the valley the phase is c_3Y^3+c_4Y^4+.., so the third
level is at distance 27c_3^4/(256|c_4|^3) in the phase, i.e. 27c_3^4/(128|c_4|^3) in w = z^2.  Then the levels of the candidates are computed (all levels, 50 digits)."""
from findfold import *
mp.mp.dps=50
V1=(1,-1,0,0); V2=(0,0,1,-1)
def phase(C,k,near=None):
    D=mp.diag([mp.expj(k[0]),mp.expj(-k[0]),mp.expj(k[1]),mp.expj(-k[1])]); U=D*C
    # inverse iteration around 1 (simple eigenvalue close to 1), Rayleigh quotient (U unitary: error quadratic -> iterate)
    x=near; mu=(x.H*U*x)[0] if near is not None else mp.mpf(1)
    for _ in range(4):
        try: y=mp.lu_solve(U-(mu+mp.mpf(10)**(-46))*mp.eye(4),x)
        except ZeroDivisionError: break
        x=y/mp.norm(y); m2=(x.H*U*x)[0]
        if abs(m2-mu)<mp.mpf(10)**(-47): mu=m2; break
        mu=m2
    g=[sum(v*abs(x[i])**2 for i,v in enumerate(V)) for V in (V1,V2)]
    return mp.arg(mu),g,x
def est(seed):
    p=par(seed); C=cf(p); a=p['a']; b=mp.sqrt(1-a*a); r2=mp.sqrt(2); phi=mp.matrix([a/r2,a/r2,b/r2,b/r2])
    if abs((C*phi-phi)[0])>1e-30: return seed,None
    h=mp.mpf(10)**(-10); e=[]
    for j in (0,1):
        k=[mp.mpf(0)]*2; k[j]=h; gp=phase(C,k,phi)[1]; k[j]=-h; gm=phase(C,k,phi)[1]; e.append([(x-y)/(2*h) for x,y in zip(gp,gm)])
    H=mp.matrix([[e[0][0],(e[0][1]+e[1][0])/2],[(e[0][1]+e[1][0])/2,e[1][1]]]); ev,Q=mp.eigsy(H); i0=0 if abs(ev[0])<abs(ev[1]) else 1; nul=[Q[0,i0],Q[1,i0]]; tr=[Q[0,1-i0],Q[1,1-i0]]; hx=ev[1-i0]
    def val(Y):
        X=mp.mpf(0)
        for _ in range(8):
            k=[Y*nul[0]+X*tr[0],Y*nul[1]+X*tr[1]]; om,g,_x=phase(C,k,phi); d=(g[0]*tr[0]+g[1]*tr[1])/hx; X-=d
            if abs(d)<mp.mpf(10)**(-40): break
        k=[Y*nul[0]+X*tr[0],Y*nul[1]+X*tr[1]]; return phase(C,k,phi)[0]
    s=mp.mpf('1e-5'); A,B,A2,B2=val(s),val(-s),val(2*s),val(-2*s); o1,o2=(A-B)/(2*s**3),(A2-B2)/(16*s**3); q1,q2=(A+B)/(2*s**4),(A2+B2)/(32*s**4); c3=(4*o1-o2)/3; c4=(4*q1-q2)/3
    return seed,float(27*c3**4/(128*abs(c4)**3)),float(c3),float(c4),float(3*abs(c3)/(4*abs(c4))),mp.nstr(ev[i0]/hx,3)
def lev(seed):
    w,lo,hi=alllevels(cf(par(seed))); return seed,[mp.nstr(abs(x-1),4) for x in sorted(w,key=lambda x:abs(x-1))[:4]]
if __name__=="__main__":
    N=int(sys.argv[1]); np=int(sys.argv[2])
    with Pool(np) as P: R=[r for r in P.imap_unordered(est,range(N),chunksize=10)]
    bad=[r for r in R if r[1] is None]; R=sorted([r for r in R if r[1] is not None],key=lambda r:r[1]); print("coins",len(R),"failed",len(bad))
    print("estimated distance of the third level (in w) < 1e-9 for",sum(r[1]<1e-9 for r in R),"coins")
    c=[r for r in R if r[1]<4e-9]; 
    with Pool(np) as P: L=dict(P.map(lev,[r[0] for r in c],chunksize=1))
    for r in c: print("seed %d estimate %.3g (c3 %.3g c4 %.3g, distance of the third point %.3g) computed distances of the nearest levels: %s"%(r[0],r[1],r[2],r[3],r[4],L[r[0]]))
