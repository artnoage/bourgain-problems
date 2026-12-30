"""wall2.py + 60-digit fallback for the other 14 critical points; larger families; output also smallest gaps"""
from wall2 import *
import mpmath as mp
def other14(K):
    mp.mp.dps=60; q=K.q
    Q=[[[mp.mpc(q[a,b,l]) for l in range(3)] for b in range(3)] for a in range(3)]
    D=[[mp.mpc(0)] for _ in range(5)]
    for a in range(3):
        for a2 in range(3):
            D[a+a2]=mpadd([D[a+a2],mpconv(Q[a][1],Q[a2][1]),mps(-4,mpconv(Q[a][2],Q[a2][0]))])
    e,d,c,b,a=D
    I=mpadd([mps(12,mpconv(a,e)),mps(-3,mpconv(b,d)),mpconv(c,c)])
    J=mpadd([mps(72,mpconv(mpconv(a,c),e)),mps(9,mpconv(mpconv(b,c),d)),mps(-27,mpconv(a,mpconv(d,d))),mps(-27,mpconv(e,mpconv(b,b))),mps(-2,mpconv(c,mpconv(c,c)))])
    P=mpadd([mps(4,mpconv(I,mpconv(I,I))),mps(-1,mpconv(J,J))])[4:21]
    try: r=mp.polyroots(P[::-1],maxsteps=300,extraprec=300)
    except mp.NoConvergence: return None
    r=sorted(r,key=lambda t:abs(t-mp.mpc(K.w1)))[2:]
    out=list(K.cp[:2])
    for w in r:
        co=[mp.polyval(x[::-1],w) for x in D]; dco=[i*co[i] for i in range(1,5)]
        try: rr=mp.polyroots(dco[::-1],maxsteps=200,extraprec=200)
        except mp.NoConvergence: return None
        X=min(rr,key=lambda t:abs(mp.polyval(co[::-1],t))/(1+abs(t))**4)
        abc=[sum(Q[a_][b_][l]*X**a_*w**l for a_ in range(3) for l in range(3)) for b_ in range(3)]
        Y=-abc[1]/(2*abc[2]); out.append(newton(q,complex(X),complex(Y),complex(w)))
    return out
def analyse3(C,pt,eps=1e-3):
    K=WallCoin(C,pt); w1=K.w1; K.mp=False
    if K.dup or max(e for *_,e in K.cp)>1e-8:
        o=other14(K); K.mp=True
        if o is None: return None
        K.cp=o; K.dup=cf.dup(o)
        if K.dup: return None
    near=[1 for X,Y,ww,e in K.cp if abs(ww-w1)<1e-7]
    rcl=K.real_crit(); dist=min([abs(np.exp(1j*t[0])-w1) for t in rcl]); e=min(eps,dist/3)
    ty=[K.phase_type(w1*np.exp(1j*s*e))[0] for s in (-1,1)]
    return len(near),ty,len(rcl),dist,K,w1
def balanced(C,lo=0.12):
    """C not too close to the coordinate walls (keeps the numerics honest)"""
    return abs(C).min()>lo/4 and min(abs(np.linalg.det(C[np.ix_(S,S)])) for S in ((0,1),(0,2),(0,3),(1,2),(1,3),(2,3)))>lo/4
if __name__=='__main__':
    import sys
    rng=np.random.default_rng(int(sys.argv[1])); N=int(sys.argv[2])
    for fam in (1,2):
        t0=time.time(); cnt=Counter(); bad=0; words=Counter(); skip=0; mind=9; nmp=0; done=0
        while done<N:
            C,pt=wallcoin(rng,fam)
            if not balanced(C): continue
            done+=1; a=analyse3(C,pt)
            if a is None: skip+=1; continue
            n,ty,r,dist,K,w1=a; cnt[(n,tuple(ty))]+=1; mind=min(mind,dist); nmp+=K.mp
            if tuple(ty) not in (('N','N'),('G','G')): bad+=1; print('BAD',fam,done,n,ty,r,dist)
            ok,f,L=check(K); words[(r,ok)]+=1
            if not ok: print('WORD',fam,done,[(l,tt,round(b-a,6)) for l,tt,(a,b) in L])
        print('family',fam,'N',N,'(number of critical points at the level, types on both sides):',dict(cnt),'bad',bad,'skipped',skip,'mp',nmp,'words (r, ok):',dict(words),'min distance to a real level %.1e'%mind,'time %.1f'%(time.time()-t0),flush=True)
