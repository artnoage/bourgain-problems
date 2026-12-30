"""flow test for q <= 3 (r = 14, q = 3): general formulas of 8.4 on W_J, J = {} or {j}.  auditor's code"""
import numpy as np, pickle, sys, time, itertools
from walk import *
from fast import per,sx,sy
from t3 import expH
from multiprocessing import Pool
xg,wg=np.polynomial.legendre.leggauss(10)
def mesh(a,b,sing):
    """graded composite Gauss mesh on [a,b], refined at both ends and at interior points (t,scale)"""
    br={a,b}; l=b-a
    for k in range(1,26): br.add(a+l*2.0**-k); br.add(b-l*2.0**-k)
    for t,s in sing:
        for sh in (0,2*np.pi,-2*np.pi):
            u=t+sh
            if a-0.3<u<b+0.3:
                k=0
                while l*2.0**-k>s/3 and k<40:
                    for v in (u+l*2.0**-k,u-l*2.0**-k):
                        if a<v<b: br.add(v)
                    k+=1
                if a<u<b: br.add(u)
    br=np.array(sorted(br)); d=np.diff(br); br=np.concatenate([[br[0]],br[1:][d>1e-13*l]])
    d=np.diff(br); return (br[:-1,None]+d[:,None]*(xg+1)/2).ravel(),(d[:,None]*wg/2).ravel()
def info(C,ref=None):
    """labelled data. ref = (phase types, angles) of the previous coin for continuity"""
    q=qarr(C); cr=crit(C)
    if any(c[1] is None for c in cr): return None
    W=word(cr); th=[a for a,_ in W]; L=[l for _,l in W]; n=len(th)
    if ref is not None:
        ph0,th0=ref
        if len(ph0)!=n: return None
        best=None
        for sh in range(n):
            t2=th[sh:]+[x+2*np.pi for x in th[:sh]]
            for k in (-1,0,1):
                d=max(abs(x+2*np.pi*k-y) for x,y in zip(t2,th0))
                if best is None or d<best[0]: best=(d,[x+2*np.pi*k for x in t2],L[sh:]+L[:sh])
        d,th,L=best
        if d>0.3: return None
        phs=[ph0]
        for k in range(n):
            if TR.get((ph0[k-1],L[k]))!=ph0[k]: return None
    else:
        phs=parse(L)
        if n<8 or n%2 or not phs: return None
    sing=[(np.angle(c[0]),abs(np.log(abs(c[0])))) for c in cr if not c[3] and abs(np.log(abs(c[0])))<0.5]
    res=None
    for ph in phs:
        AI=np.zeros(n);MI=np.zeros(n);AR=np.zeros(n);MR=np.zeros(n);ln=np.zeros(n)
        for k in range(n):
            a=th[k]; b=th[k+1] if k<n-1 else th[0]+2*np.pi; ln[k]=b-a
            t,w=mesh(a,b,sing); oR,oI,D=per(q,t,ph[k][0]!='O')
            AI[k]=(w*oI).sum(); MI[k]=(w*(b-t)*oI).sum(); AR[k]=(w*oR).sum(); MR[k]=(w*(b-t)*oR).sum()
        clo=0; hid={}
        for typ,sz,A,M in (('N',sy,AI,MI),('G',sx,AR,MR)):
            Ns=[k for k in range(n) if ph[k]==typ]
            if len(Ns)!=2: clo=9; break
            val=0; mean=0; v={}
            for i in range(n):
                kk=(Ns[0]+i)%n
                if ph[kk]==typ: sg=-1 if i==0 else 1; v[kk]=val
                s=2*sg*sz[ph[kk]]; mean+=val*ln[kk]+s*M[kk]; val+=s*A[kk]
            clo=max(clo,abs(val)); mean/=2*np.pi
            for k in Ns: hid[k]=abs(v[k]-mean)
        if res is None or clo<res['clo']: res=dict(clo=clo,L=''.join(L),ph=ph,th=th,AI=AI,AR=AR,hid=hid,len=ln,cr=cr,nonreal=sing)
    d=res; L=d['L']; out={}
    for typ,A,let,nm in (('N',d['AI'],'s','abch'),('G',d['AR'],'e','ABCG')):
        j=0
        for k in range(n):
            if d['ph'][k]!=typ: continue
            j+=1
            if L[(k-1)%n]==let: out[nm[0]+str(j)]=A[(k-1)%n]
            out[nm[1]+str(j)]=A[k]
            if L[(k+2)%n]==let: out[nm[2]+str(j)]=A[(k+1)%n]
            out[nm[3]+str(j)]=d['hid'][k]
    d['v']=out; return d
def gramm(names,M):
    n=len(names); G=np.zeros((n,n))
    for i,a in enumerate(names):
        for j,b in enumerate(names):
            x,y=a[0].lower() if a[0]!='G' else 'h',b[0].lower() if b[0]!='G' else 'h'; same=a[1]==b[1]
            g=0.
            if x=='h' and y=='h': g=-.5 if same else .5
            elif same and x==y: g=-2
            elif same and {x,y} in ({'a','b'},{'b','c'},{'h','b'}): g=1
            G[i,j]=g
    return G+0.5*np.outer(M,M)
def pattern(names,v,R=3):
    """integers M with rank 6 Gram matrix, signature (1,5), v in its range"""
    n=len(names); A=np.array(list(itertools.product(range(-R,R+1),repeat=n)),float)
    A=A[(A[:,[i for i in range(n)]]!=0).argmax(1)>=0]
    G0=gramm(names,np.zeros(n)); w=np.linalg.eigvalsh(G0)
    # det(G0+MM^T/2)=0 and kernel k with k.v=0
    if abs(np.linalg.det(G0))>1e-9:
        Gi=np.linalg.inv(G0); s=1+0.5*np.einsum('ij,jk,ik->i',A,Gi,A); A=A[abs(s)<1e-9]
        k=A@Gi; r=abs(k@v)/np.linalg.norm(k,axis=1)
    else:
        # kernel of G0: k0 ; G singular iff M.k0=0 (then rank n-1 if G0 has corank 1)
        ww,U=np.linalg.eigh(G0); K=U[:,abs(ww)<1e-9]; 
        if K.shape[1]!=1: return []
        A=A[abs(A@K[:,0])<1e-9]; r=np.ones(len(A))*abs(K[:,0]@v)
    o=np.argsort(r)[:6]; return [(r[i],A[i]) for i in o]
if __name__=='__main__':
    rng=np.random.default_rng(3); cnt=0
    while cnt<6:
        C=norm1(haar(rng)); cr=crit(C)
        if any(c[1] is None for c in cr) or sum(c[3] for c in cr)!=14: continue
        d=info(C); 
        if d is None: continue
        cnt+=1
        nm=[k for k in d['v'] if k[0] in 'abch']; NM=[k for k in d['v'] if k[0] in 'ABCG']
        v=np.array([d['v'][k] for k in nm]); V_=np.array([d['v'][k] for k in NM])
        print(d['L'],'closure %.1e'%d['clo'],nm,np.linalg.det(gramm(nm,np.zeros(len(nm)))),[('%.1e'%r,list(M.astype(int))) for r,M in pattern(nm,v)[:4]])
        for vv,names in ((v,nm),(V_,NM)):
            r,M=pattern(names,vv)[0]; G=gramm(names,M); print('    V from Gram',vv@np.linalg.pinv(G,rcond=1e-9)@vv,'rank',np.linalg.matrix_rank(G,tol=1e-8),end='')
        from vol import V as VV
        print('   V integral',VV(qarr(C)))
