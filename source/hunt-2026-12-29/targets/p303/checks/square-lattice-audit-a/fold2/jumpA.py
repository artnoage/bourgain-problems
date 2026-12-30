"""DIRECT TEST of 4.3 on real unitary coins C_0 exp(ihH) on both sides of a fold point C_0 taken from the normal form (seed of findfold.py), stage 1: a, b_0, b_1 of (4.1) and Y at Chebyshev nodes h_i.
C_0 = conj of the normal form coin with sigma = +1 (then the phase is X^2+cubic).  Same method as jump_real.py of the first audit, other coin."""
import sys, os, pickle, random
from multiprocessing import Pool
from realcoinY import *
from findfold import par, cf
HM=mp.mpf('2e-6'); NH=14; RS=mp.mpf('2.0e-4'); SEED=int(os.environ.get("SEED","2537"))
def hnodes(): return [HM*mp.cos(mp.pi*(2*i+1)/(2*NH)) for i in range(NH)]
def Hgen():
    rd=random.Random(77); A=mp.zeros(4,4)
    for i in range(4):
        A[i,i]=mp.mpf(rd.randint(-9,9))/10
        for j in range(i): A[i,j]=mp.mpc(mp.mpf(rd.randint(-9,9))/10,mp.mpf(rd.randint(-9,9))/10); A[j,i]=mp.conj(A[i,j])
    return A
class RCH(RC):
    def __init__(s,h,n=88):
        mp.mp.dps=95; p=par(SEED); C0=cf(p).conjugate(); X=mp.eye(4); T=mp.eye(4); A=1j*h*Hgen()
        for q in range(1,40): T=T*A/q; X+=T
        s.C=C0*X; tm=terms(s.C); a=p['a']; b=mp.sqrt(1-a*a); dirn=mp.matrix([2*b*p['v2'],-2*a*p['v1'],0]); sols=[]
        for f in (1,-1,3,-3,.3,-.3,10,-10,1j,-1j,3j,-3j,.3j,-.3j,10j,-10j,30,-30,30j,-30j):
            try: x=newton(tm,dirn*(mp.sqrt(abs(h))*mp.mpmathify(f)),it=60,tol=mp.mpf(10)**(-78))
            except ZeroDivisionError: continue
            if x is None or mp.norm(x)>0.1: continue
            if all(mp.norm(x-y)>mp.mpf(10)**(-30) for y in sols): sols.append(x)
        assert len(sols)==2,(h,len(sols)); s1,s2=sols[0][2],sols[1][2]
        s.mid=mp.re(s1+s2)/2; q=mp.re(((s1-s2)/4)**2); s.d=3*(q**(mp.mpf(1)/3) if q>0 else -(-q)**(mp.mpf(1)/3)); s.lam=mp.mpf('0.5'); s.rs=RS; s.Cf=frommp(s.C); s.n=n; s.h=h
        print("h",mp.nstr(h,6),"mid",mp.nstr(s.mid,8),"delta",mp.nstr(s.d,8),"s1-s2",mp.nstr(s1-s2,5),flush=True)
def L(A): return [[(mp.nstr(A[i,j].real,90),mp.nstr(A[i,j].imag,90)) for j in range(4)] for i in range(4)]
def U(A): return mp.matrix([[mp.mpc(*map(mp.mpf,q)) for q in r] for r in A])
def one(h):
    K=RCH(h); K.prepare(); Fp,Fm,dm=K.Yop(216,1)
    return dict(h=mp.nstr(h,90),mid=mp.nstr(K.mid,90),d=mp.nstr(K.d,90),a=[L(x) for x in K.a_c],b0=[L(x) for x in K.b0c],b1=[L(x) for x in K.b1c],Y=L(Fp+Fm),err=mp.nstr(K.err41,5),dm=mp.nstr(dm,5))
if __name__=="__main__":
    mp.mp.dps=95; p=par(SEED); print("seed",SEED,{k:(mp.nstr(v,5) if not isinstance(v,tuple) else [mp.nstr(x,5) for x in v]) for k,v in p.items()},flush=True)
    with Pool(8) as P: V=P.map(one,hnodes(),chunksize=1)
    pickle.dump(V,open("jump1_%d.pkl"%SEED,"wb")); print("max error of (4.1):",max(float(v["err"]) for v in V)," min |det M| on the circle",[v["dm"] for v in V][:3])
