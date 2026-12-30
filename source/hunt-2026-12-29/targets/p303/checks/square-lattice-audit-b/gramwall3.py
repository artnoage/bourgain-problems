"""gramwall2.py with a better integral I(w)=int_0^w W: near the end point W is taken from its Taylor series, whose coefficients come from values on a circle that stays away from the
non-real pair (W is holomorphic there because the vanishing cycles are +-delta_0); the rest of the path is integrated along several polygons, and two of them have to agree.
(Across an O- or D-phase the continuation of W has the levels of the outer critical points as singularities; these are avoided, too.)"""
from gramwall2 import *
import gramwall2 as gw
def Wc(P,w,last):
    """W(w) by lattice identification; sign by continuity"""
    v=P.W(w); return -v if abs(v-last)>abs(v+last) else v
def poly_int(P,pts,ng=24,sub=6):
    x,g=np.polynomial.legendre.leggauss(ng); tot=0; last=1.0+0j
    for u,v in zip(pts[:-1],pts[1:]):
        for m in range(sub):
            a=u+(v-u)*m/sub; b=u+(v-u)*(m+1)/sub
            for xi,gi in zip(x,g):
                t=a+(b-a)*(xi+1)/2; last=Wc(P,t,last); tot+=last*gi*(b-a)/2
    return tot,last
def circle_values(P,w0,rho,last,M):
    """W on the circle |w-w0|=rho, starting at the inner point, continued by nearest lattice vector"""
    ph0=np.angle(-w0); out=np.zeros(M,complex); prev=last; prev2=None
    for k in range(M):
        w=w0+rho*np.exp(1j*(ph0+2*np.pi*k/M)); o1,o2,e,co=P.lat(w); guess=prev if prev2 is None else 2*prev-prev2
        v=2j*np.pi*w*guess; A=np.array([[o1.real,o2.real],[o1.imag,o2.imag]]); c=np.linalg.solve(A,[v.real,v.imag]); n=np.round(c)
        val=(n[0]*o1+n[1]*o2)/(2j*np.pi*w)
        if abs(val-guess)>0.2*abs(val): raise ValueError('continuation')
        out[k]=val; prev2=prev; prev=val
    if abs(2*prev-prev2-out[0])>0.1*abs(out[0]): raise ValueError('not closed')
    return out*1.0,ph0
def Iacc3(P,w,K=None,M=96):
    K=K or P.K; lev=[c[4] for c in K.real_crit()]+[l for _,_,l in K.complex_crit() if abs(l)>1 and K.phase_type(l/abs(l))[0] not in 'NG']; rho=0.5*min(abs(w-l) for l in lev); rho=min(rho,0.3*abs(w)); wc=w*(1-rho/abs(w)); th=np.angle(w); r=abs(wc); vals=[]
    for al,fr in ((0,1),(0.25,0.7),(-0.25,0.7),(0.5,0.6),(-0.5,0.6),(0.12,0.8),(-0.12,0.8)):
        pts=[0,wc] if al==0 else [0,fr*r*np.exp(1j*(th+al)),wc]
        try: I,last=poly_int(P,pts); cv,ph0=circle_values(P,w,rho,last,M)
        except ValueError: continue
        c=np.fft.fft(cv)/M*np.exp(-1j*ph0*np.arange(M))   # c_n rho^n
        n=np.arange(M//2); u=np.exp(1j*ph0); J=-sum(c[n]*u**(n+1)*rho/(n+1))
        vals.append(I+J)
        for a in range(len(vals)-1):
            if abs(vals[a]-vals[-1])<1e-10: return (vals[a]+vals[-1])/2,abs(vals[a]-vals[-1])
    raise ValueError('no agreement %s'%vals)
gw.Iacc=Iacc3
if __name__=='__main__':
    import sys
    rng=np.random.default_rng(int(sys.argv[1])); N=int(sys.argv[2]); eps=float(sys.argv[3]); seen={}; n=0
    while n<N:
        fam=1+int(rng.random()<0.5); C,pt=wallcoin(rng,fam)
        if not balanced(C,0.2): continue
        a=analyse3(C,pt)
        if a is None or a[3]<0.02 or a[0]!=2: continue
        ty=a[1][0]; r=a[2]
        if seen.get((ty,r),0)>=(2 if r==8 else 4): continue
        H=sum(rng.normal()*h for h in BASIS); H/=np.linalg.norm(H); w1=a[5]; line=[]
        for t in (-eps,eps):
            K=Coin2(a[4].C@expm(1j*t*H))
            if K.dup: line.append('dup'); continue
            near=sorted([(abs(w-w1),abs(w)-1) for X,Y,w in K.complex_crit()])[:2]
            try:
                x=test(K)
                line.append('dim' if x is None else '|w_p|-1 %.1e: d(omega^2) %.1e pred %.1e err(I) %.1e sign %s'%(near[0][1],x[0],x[1],x[2],x[3]))
            except Exception as ex: line.append(repr(ex)[:90])
        n+=1; seen[(ty,r)]=seen.get((ty,r),0)+1; print('type',ty,'r',r,'fam',fam,' || '.join(line),flush=True)
    print(seen)
