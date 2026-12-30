"""Integers (mu_1,mu_2; m_b1,m_b2; m_i) before and after a crossing of a complex pair in an N-phase (any r<16), along a geodesic in ONE component of G n M^0
(seed 11, as in cross.py/kink.py).  The labels of the N-phases follow by continuity.  delta=D_-/2 is recovered from the integer relation of the periods at C(0) and
just after the crossing."""
from ints_plus import *
from coinfix import check
from gcross import herm, expi
import sys, itertools
def mid(a,b): return np.exp(1j*(a+b)/2)
rng=np.random.default_rng(int(sys.argv[1])); done=0
def full(X,ref,pt):
    """ref=(mN, tracked p's); returns integers with labels by continuity"""
    K=Coin2(X); o,err,P_,L=periods(K)
    N=[x for x in L if x[1]=='N']; mN=[mid(*x[2]) for x in N]; sw=ref is not None and abs(mN[0]-ref[0][0])+abs(mN[1]-ref[0][1])>abs(mN[1]-ref[0][0])+abs(mN[0]-ref[0][1])
    ps=[w for a,b,w in K.complex_crit() if abs(w)<1]
    perm=min(itertools.permutations(range(len(ps))),key=lambda q:sum(abs(ps[a]-b) for a,b in zip(q,ref[1]))) if ref is not None else tuple(range(len(ps)))
    j1,j2=(2,1) if sw else (1,2); n=o['h1']+o['h2']; names=[]; t=[]
    for q in perm: names.append('R'); t.append(o['R%d_%d'%(q+1,j1)])
    for c in 'ac':
        if c+str(j1) in o: names.append(c+'1'); t.append(o[c+str(j1)])
        if c+str(j2) in o: names.append(c+'2'); t.append(n-o[c+str(j2)])
    if len(t)!=4: return None
    b1,b2,h1=o['b%d'%j1],o['b%d'%j2],o['h%d'%j1]
    rel,res,rel2,res2=relation([2*(b2+n)+2*n,2*n,-4*h1]+[-x for x in t]); M,mb2,mu1=rel[:3]; m=rel[3:]; mu2=M-mu1; mb1=mb2+2*mu2-sum(m)/2
    norm=4*M*(M+mb2)-4*mu1**2-sum(x*x for x in m)
    lab=None
    if pt is not None:
        q=min(range(2),key=lambda q:min(abs(pt/abs(pt)-np.exp(1j*tt)) for tt in np.linspace(*N[q][2],200))); lab=(2-q if sw else q+1)
    return np.array([mu1,mu2,mb1,mb2]+list(m)),res,norm,lab,names,[mN[1],mN[0]] if sw else mN,[ps[q] for q in perm],max(abs(x) for x in rel2),len(L)
for t in range(int(sys.argv[2])):
    C=haar(rng); K=Coin2(C)
    if len(K.real_crit())==16: continue
    H=herm(rng)
    try: a=full(C,None,None)
    except Exception as ex: continue
    if a is None: continue
    n0=a[8]; ref=[a[5],a[6]]; s=0; hit=None; f0=check(K)[1]
    trk=[min(K.complex_crit(),key=lambda c:abs(c[2]-p)) for p in a[6]]
    isreal=lambda K1:[c for c in K1.cp if abs(abs(c[2])-1)<1e-9 and all(abs(c[2]-d[2])+abs(c[0]-d[0])>1e-12 for d in K1.complex_crit())]
    rtr=sorted(isreal(K),key=lambda c:np.angle(c[2])%(2*np.pi)); order=True; mingap=9
    while s<0.8 and hit is None:
        s+=0.004; K1=Coin2(C@expi(H,s)); L=K1.word()
        if L is None or len(L)!=n0 or K1.dup or not check(K1)[0]: break
        cc=K1.complex_crit(); nt=[min(cc,key=lambda c:sum(abs(c[i]-p[i]) for i in range(3))) for p in trk]; new=[c[2] for c in nt]
        if len(set(np.round(new,12)))<len(new) or max(sum(abs(c[i]-p[i]) for i in range(3)) for c,p in zip(nt,trk))>0.3: break
        trk=nt
        rc=isreal(K1); rtr=[min(rc,key=lambda c:sum(abs(c[i]-p[i]) for i in range(3))) for p in rtr]
        an=np.array([np.angle(c[2])%(2*np.pi) for c in rtr]); k0=int(np.argmin(an)); an=np.roll(an,-k0); gp=np.append(np.diff(an),an[0]+2*np.pi-an[-1])
        if gp.min()<=1e-9 or len(rc)!=n0: order=False
        mingap=min(mingap,gp.min())
        for i,w in enumerate(new):
            if abs(w)>1:
                th=np.angle(w)%(2*np.pi); ty=[x[1] for x in L if x[2][0]<th<x[2][1] or x[2][0]<th+2*np.pi<x[2][1]]; hit=(i,ty[0],s,w)
        N=[x for x in L if x[1]=='N']; mN=[mid(*x[2]) for x in N]
        if abs(mN[0]-ref[0][0])+abs(mN[1]-ref[0][1])>abs(mN[1]-ref[0][0])+abs(mN[0]-ref[0][1]): mN=mN[::-1]
        ref=[mN,[w if abs(w)<1 else 1/np.conj(w) for w in new]]
    if hit is None or hit[1]!='N': continue
    try: b=full(C@expi(H,hit[2]+0.004),ref,hit[3])
    except Exception as ex: print('fail',ex); continue
    if b is None: continue
    da,db=a[0],b[0]
    if np.abs(da+db)[[0,1,4,5,6,7]].sum()+min(np.abs(da+db)[2:4])<np.abs(da-db)[[0,1,4,5,6,7]].sum()+min(np.abs(da-db)[2:4]): db=-db
    i,lab=hit[0],b[3]; mR=da[4+i] if lab==1 else da[0]+da[1]-da[4+i]
    pr=da.copy(); pr[1+lab]+=mR; pr[4+i]=-da[4+i] if lab==1 else 2*(da[0]+da[1])-da[4+i]
    good='AGREES with the prediction' if np.array_equal(pr,db) or np.array_equal(pr,-db) else 'differs from the prediction %s'%pr.astype(int)
    print('cyclic order of the real levels unchanged:',order,'min gap %.4f'%mingap,'|',good,end=' | ')
    print('coin',t,'r=%d'%n0,'p_%d crosses |w|=1 in N_%d at s=%.3f'%(i+1,lab,hit[2]),'| kinds',a[4],'| before',da.astype(int),'after',db.astype(int),'| m(R_%d^(%d))=%d'%(i+1,lab,mR),'| norm',a[2],b[2],'res %.0e %.0e'%(a[1],b[1]),'other vectors >=',a[7],b[7],flush=True); done+=1
print('done',done)
