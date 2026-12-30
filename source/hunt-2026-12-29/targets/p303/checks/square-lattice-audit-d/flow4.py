"""as flow3, but (1) continues when a pair of non-real critical points crosses the circle (b_j or B_j changes its class, the pattern is determined anew),
(2) works for r = 12 (q = 2, 6 classes on each side; the integers are found by V_- = V_+), r = 14 and r = 16.  auditor's code"""
import numpy as np, sys, time, itertools
from flow2 import *
from flow3 import split, flow_target, gaps
from flow import B
from t7b import pat8
from lem82 import gram
from vol import V as Vint
from multiprocessing import Pool
def herm_log(U):
    w,X=np.linalg.eig(U); return X@np.diag(np.angle(w))@np.linalg.inv(X)
_A6=np.array(list(itertools.product(range(-5,6),repeat=6)),float); _A6=_A6[:len(_A6)//2]
def cand6(names,v,Vn):
    G0=gramm(names,np.zeros(6)); out=[]
    if abs(np.linalg.det(G0))<1e-9: # rank-one update of a singular matrix: do it directly
        G=G0[None]+0.5*_A6[:,:,None]*_A6[:,None,:]; d=np.linalg.det(G); ok=abs(d)>1e-6; A=_A6[ok]; x=np.linalg.solve(G[ok],np.broadcast_to(v,(ok.sum(),6))[...,None])[...,0]; val=x@v
    else:
        Gi=np.linalg.inv(G0); a=Gi@v; s=1+0.5*np.einsum('ij,jk,ik->i',_A6,Gi,_A6); ok=abs(s)>1e-9; A=_A6[ok]; val=v@a-0.5*(A@a)**2/s[ok]
    i=np.where(abs(val/Vn-1)<3e-3)[0]
    return val[i],A[i]
def find(C,d):
    nm,v,NM,V_=split(d)
    if len(nm)==8:
        p=pat8(v); 
        if p[0][0]>1e-6: return None
        s=p[0][1]; return np.array(gram(s[0],s[1],s[2],s[3]),float)
    if len(nm)==7:
        p=pattern(nm,v); return gramm(nm,p[0][1]) if p and p[0][0]<1e-6 else None
    if len(nm)==6 and len(NM)==6:
        Vn=Vint(qarr(C)); a,A=cand6(nm,v,Vn); b,Bm=cand6(NM,V_,Vn)
        if len(a)==0 or len(b)==0: return None
        o=np.argsort(b); b=b[o]; k=np.clip(np.searchsorted(b,a),1,len(b)-1); r=np.minimum(abs(b[k]-a),abs(b[k-1]-a))/Vn
        i=np.argsort(r); 
        good=[j for j in i[:40] if r[j]<1e-8]
        # signature (1,5) and uniqueness up to sign
        G=[]
        for j in good:
            g=gramm(nm,A[j]); w=np.linalg.eigvalsh(g)
            if (w>1e-9).sum()==1 and not any(np.allclose(g,x) for x in G): G.append(g)
        return G[0] if len(G)==1 else None
    return None
def follow(C,J,taumax=6.,maxsteps=120):
    d=info(C)
    if d is None: return dict(end='info',C=C)
    if d['clo']>1e-5: return dict(end='closure',C=C)
    nm,v,NM,V_=split(d); G=find(C,d)
    if G is None: return dict(end='no pattern',C=C)
    Gi=np.linalg.pinv(G,rcond=1e-9); V0=v@Gi@v; v=v/V0**.5; Vp=V_/np.linalg.norm(V_)
    try: tgt,kind=flow_target(G,Gi,v,nm,J)
    except AssertionError as e: return dict(end='assert '+str(e)[:80],C=C)
    tau=0; dt=0.01; Vs=[V0]; ref=(d['ph'],d['th']); steps=0; Hl=None
    def F(C,ref):
        d=info(C,ref)
        if d is None: return None
        nm2,a,NM2,b=split(d)
        if nm2!=nm: return None
        s=a@Gi@a
        return (np.concatenate([a/s**.5,b/np.linalg.norm(b)]),s,d) if s>0 else None
    cur=F(C,ref); end='max'
    while tau<taumax and steps<maxsteps:
        steps+=1; h=1e-6; J_=np.zeros((len(cur[0]),15)); bad=False
        for i in range(15):
            a=F(C@expH(B[i],h),ref); b=F(C@expH(B[i],-h),ref)
            if a is None or b is None: bad=True; break
            J_[:,i]=(a[0]-b[0])/(2*h)
        if bad: end='jac'; break
        Ji=np.linalg.pinv(J_,rcond=1e-4); ok=False
        while dt>1e-6:
            T=np.concatenate([tgt(tau+dt),Vp]); C1=C; good=False; r2=ref
            for it in range(8):
                f=F(C1,r2)
                if f is None: break
                R=T-f[0]; r2=(f[2]['ph'],f[2]['th'])
                if abs(R).max()<1e-8: good=True; break
                dx=Ji@R
                if np.linalg.norm(dx)>0.3: break
                C1=C1@expH(np.tensordot(dx,B,1),1.0)
            if good: ok=True; break
            dt/=3
        if not ok: end='stop'; break
        Hl=(C.conj().T@C1,dt); C=C1; cur=f; ref=(f[2]['ph'],f[2]['th']); tau+=dt; dt=min(dt*1.6,.15); Vs.append(f[1]); g=gaps(f[2])
        if g.get('se',9)<1e-6: end='FOLD'; break
        bm=[(f[2]['v'][k]/f[1]**.5,k) for k in nm if k[0]=='b' and int(k[1]) not in J]
        if bm and min(bm)[0]<2e-3: end='WALL '+min(bm)[1]; break
    d=cur[2]; nr=min([s for t,s in d['nonreal']]+[9]); vv={k:x/cur[1]**.5 for k,x in d['v'].items() if k in nm}; cross=None
    if end in('stop','jac') and nr<2e-4 and Hl is not None:
        t0=[t for t,s in d['nonreal'] if s==nr][0]%(2*np.pi); 
        for k in range(len(d['th'])):
            a=d['th'][k]; b=d['th'][k+1] if k<len(d['th'])-1 else d['th'][0]+2*np.pi
            if any(a<t0+2*np.pi*m<b for m in(-1,0,1)): cross=d['ph'][k]
        H=herm_log(Hl[0]); H=(H+H.conj().T)/2; H/=np.linalg.norm(H)
        for s in (1e-5,3e-5,1e-4,3e-4,1e-3):
            C2=C@expH(H,s); d2=info(C2)
            if d2 is not None and min([x for t,x in d2['nonreal']]+[9])>max(1e-5,nr*1.5) and d2['clo']<1e-5:
                C=C2; end='CROSS' if len(d2['L'])==len(d['L']) else 'FOLD(birth of a real pair: r %d -> %d)'%(len(d['L']),len(d2['L'])); break
    if end in('stop','jac') and gaps(d).get('se',9)<1e-3: end='FOLD~'
    return dict(end=end,kind=kind,tau=tau,V0=V0,Vmax=max(Vs),gaps={k:float('%.1e'%x) for k,x in gaps(d).items()},minac=min([vv[k] for k in vv if k[0] in 'ac']+[9]),minh=min(vv[k] for k in vv if k[0]=='h'),steps=steps,nonreal=nr,cross=cross,C=C)
def run(args):
    r0,seed=args; t0=time.time(); rng=np.random.default_rng(100000*r0+seed)
    while True:
        C=norm1(haar(rng)); cr=crit(C)
        if any(c[1] is None for c in cr) or sum(c[3] for c in cr)!=r0: continue
        d=info(C)
        if d is not None and d['clo']<1e-6 and len(split(d)[0])>=6 and len(split(d)[2])>=6: break
    J=[]; out=[]; L=d['L']
    for rnd in range(14):
        if time.time()-t0>1500: out.append((list(J),'time')); break
        try: r=follow(C,J)
        except np.linalg.LinAlgError: out.append((list(J),'linalg')); break
        out.append((list(J),r['end']+(':'+str(r.get('cross')) if r['end']=='CROSS' else ''),{k:x for k,x in r.items() if k not in('C','end','cross')}))
        C=r['C']
        if r['end'].startswith('WALL'): J=sorted(J+[int(r['end'][-1])]); continue
        if r['end']=='CROSS': continue
        break
    return r0,seed,L,out,time.time()-t0
if __name__=='__main__':
    jobs=[(int(a.split(':')[0]),s) for a in sys.argv[1:] for s in range(int(a.split(':')[1]))]
    with Pool(8) as p:
        for r0,s,L,o,t in p.imap_unordered(run,jobs,chunksize=1):
            print('r=%d start %d %s time %.0f :'%(r0,s,L,t),' -> '.join('J=%s %s'%(x[0],x[1]) for x in o))
            x=o[-1]; 
            if len(x)>2: print('       last leg:',{k:(float('%.3g'%v) if isinstance(v,float) else v) for k,v in x[2].items()},'max V over legs %.0f'%max(y[2].get('Vmax',0) for y in o if len(y)>2),'min a,c %.3g'%min(y[2].get('minac',9) for y in o if len(y)>2),'min h %.3g'%min(y[2].get('minh',9) for y in o if len(y)>2))
            sys.stdout.flush()
