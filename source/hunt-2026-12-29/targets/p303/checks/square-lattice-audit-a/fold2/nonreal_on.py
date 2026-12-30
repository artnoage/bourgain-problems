"""Fold coins C_0 (A_2 stratum) for which a pair p, sigma(p) of NON-REAL critical points has its level EXACTLY on the circle (|w_1| = 1 up to 1e-25): the parameter T_00 (or x_1) of the normal form is tuned.
Such coins are allowed by the definition of fold point (Section 0).  Test of Lambda(C_0) = levels of the real critical points: M must be holomorphic near w_1 (rate .22, no log), control at a real level (rate .9)."""
import sys, numpy as np
from nonreal_pos import *
from crit import terms, newton, P
from nonreal_holo import coefs
from multiprocessing import Pool
def lev(p,ref=None):
    C=cf(p); w,lo,hi=alllevels(C); off=[x for x in w if abs(abs(x)-1)>=1e-30 and abs(x-1)>1e-9]
    return C,w
def tune(seed,key):
    p=par(seed); C,w=lev(p); off=[x for x in w if abs(abs(x)-1)>=1e-12 and abs(x-1)>1e-9]; w1=min(off,key=lambda x:abs(abs(x)-1)); w1=w1 if abs(w1)<1 else 1/mp.conj(w1)
    def get(t,wr):
        q=dict(p)
        if key=="T00": q['T00']=p['T00']+t
        else: q['x']=(p['x'][0]+t,p['x'][1])
        C=cf(q); tm=terms(C); return q,C,tm
    # follow the critical point p itself: start from the node (X,Y) at level w1
    X,Y,e=node(C,w1); s=-1j*mp.log(mp.sqrt(w1)); tm=terms(C); x=newton(tm,mp.matrix([-1j*mp.log(X),-1j*mp.log(Y),s]))
    if x is None: return None
    f0=mp.im(x[2]); t0=mp.mpf(0); h=mp.mpf('1e-6'); q,C,tm=get(h,None); y=newton(tm,x); 
    if y is None: return None
    t1=h; f1=mp.im(y[2]); X0=x
    for it in range(40):
        if abs(f1)<mp.mpf(10)**(-30): break
        if f1==f0: return None
        t2=t1-f1*(t1-t0)/(f1-f0)
        if abs(t2)>.3: return None
        q,C,tm=get(t2,None); z=newton(tm,y)
        if z is None: return None
        t0,f0,t1,f1,y=t1,f1,t2,mp.im(z[2]),z
    return q,C,y,t1
def one(a):
    seed,key=a
    try: r=tune(seed,key)
    except Exception as e: return seed,key,None
    if r is None: return seed,key,None
    q,C,y,t=r
    if abs(mp.im(y[0]))+abs(mp.im(y[1]))<.1 or abs(mp.im(y[2]))>1e-20: return seed,key,None
    w,lo,hi=alllevels(C); w=np.array([complex(x) for x in w]); w1=complex(mp.expj(2*y[2])); z1=complex(mp.expj(y[2]))
    near=[x for x in w if abs(x-w1)<1e-6]; on=np.array([x for x in w if abs(abs(x)-1)<1e-7 and abs(x-w1)>=1e-6]); zr=np.exp(.5j*np.angle(on)); zr=np.concatenate([zr,-zr]); D=abs(zr-z1).min(); d=min(D/4,.2)
    Cn=np.array([[complex(C[i,j]) for j in range(4)] for i in range(4)]); c,er=coefs(Cn,(1-d)*z1,.9*d); zs=zr[np.argmin(abs(zr-z1))]; oth=zr[abs(zr-zs)>1e-6]; ds=min(d,abs(oth-zs).min()/4); cc,ecc=coefs(Cn,(1-ds)*zs,.9*ds)
    return seed,key,(float(t),[complex(v) for v in y],len(near),len(on)-0,D,d,.9*d/abs(zr-(1-d)*z1).min(),c,er,cc)
if __name__=="__main__":
    seeds=[int(s) for s in sys.argv[1:]] or [1269,2869,2357]
    with Pool(6) as P: R=P.map(one,[(s,k) for s in seeds for k in ("T00","x1")],chunksize=1)
    n=0;worst=0;ctrl=9
    for s,k,r in R:
        if r is None: continue
        t,y,nn,on,D,d,base,c,er,cc=r
        if D<.004: continue
        n+=1; ra=(c[12]/c[4])**(1/8); rc=(cc[12]/cc[4])**(1/8); worst=max(worst,ra-base); ctrl=min(ctrl,rc)
        print("seed %d, %s changed by %+.2e: |w_1| = 1, order of Disc at w_1: %d, Im k = (%.3f, %.3f), %d real levels; dist %.3f; rate expected %.3f, found (n = 4..12) %.3f; control at a real level %.3f; |a_n|rho^n n=1,4,8,12: %s; error of M %.0e"%(s,k,t,nn,y[0].imag,y[1].imag,on,D,base,ra,rc," ".join("%.0e"%c[j] for j in (1,4,8,12)),er),flush=True)
    print("number of coins",n," largest (rate found - rate expected) %.3f"%worst," smallest rate at the control levels %.3f"%ctrl)
