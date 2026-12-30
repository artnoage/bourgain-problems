import numpy as np, pickle, itertools
from flow2 import *
from flow import B, P as PAT, sols
from lem82 import gram
from t3 import expH
def minor(C,I=(0,2)): i,j=I; return C[i,i]*C[j,j]-C[i,j]*C[j,i]
def move(C,I,steps=250):
    d=info(C); ref=(d['ph'],d['th'])
    for it in range(steps):
        m=minor(C,I)
        if abs(m)<1e-11: break
        g=np.array([(minor(C@expH(b,1e-6),I)-minor(C@expH(b,-1e-6),I))/2e-6 for b in B]); A=np.stack([g.real,g.imag])
        goal=-m if abs(m)<0.05 else -m*0.1; dx=np.linalg.pinv(A)@np.array([goal.real,goal.imag])
        if np.linalg.norm(dx)>.1: dx*=.1/np.linalg.norm(dx)
        C1=C@expH(np.tensordot(dx,B,1),1.); d=info(C1,ref)
        if d is None: return None
        C=C1; ref=(d['ph'],d['th'])
    return C,ref,abs(minor(C,I))
def pat8(v):
    s1=v[0]+2*v[1]+v[2]; s2=v[4]+2*v[5]+v[6]; t=(2*v[3]+s1+2*v[7]+s2)/2; nu=PAT[:,8]
    r=abs((nu-PAT[:,3])*s1+PAT[:,0]*v[0]+PAT[:,2]*v[2]+(nu-PAT[:,7])*s2+PAT[:,4]*v[4]+PAT[:,6]*v[6]-2*nu*t); o=np.argsort(r)[:3]
    return [(r[i],sols[i]) for i in o]
A8=np.array(list(itertools.product((-2,-1,0,1,2),repeat=8)),float); A8=A8[np.any(A8!=0,axis=1)]
if __name__=='__main__':
    Q=pickle.load(open('q4ok.pkl','rb')); done=0
    for I in ((0,2),(0,3),(1,2),(1,3)):
        cnt=0
        for r in sorted(Q,key=lambda r: abs(minor(r['C'],I)))[:12]:
            m=move(r['C'],I)
            if m is None or m[2]>1e-9: continue
            C,ref,mm=m; d=info(C,ref); out=[]
            for nms in ('abch','ABCG'):
                v=np.array([d['v'][k] for k in d['v'] if k[0] in nms])
                if len(v)!=8: break
                p=pat8(v)
                if p[0][0]>1e-6 or p[1][0]>1e-6 or p[2][0]<1e-5: 
                    # at such a coin several patterns can fit since x satisfies one more rational relation; take the pattern of a nearby generic coin
                    C2=C@expH(np.tensordot(np.random.default_rng(1).normal(size=15),B,1),2e-3); d2=info(C2,ref)
                    if d2 is None: break
                    v2=np.array([d2['v'][k] for k in d2['v'] if k[0] in nms]); p=pat8(v2)
                    if p[0][0]>1e-6: break
                s=p[0][1]; G=np.array(gram(s[0],s[1],s[2],s[3]),float); val=abs(A8@v); idx=np.where(val<1e-6)[0]
                sq=np.einsum('ij,jk,ik->i',A8[idx],G,A8[idx]); nz=np.linalg.norm(A8[idx]@G,axis=1)>1e-9
                vec=A8[idx][nz]; sqn=sq[nz]
                # primitive direction(s): values modulo the kernel
                im=vec@G; rk=np.linalg.matrix_rank(im,tol=1e-6) if len(im) else 0
                k=[float(x) for x in sorted(set(np.round(np.sqrt(-2*sqn),9)))][:4] if len(sqn) else []
                out.append((nms,'rank of orthogonal rational vectors',int(rk),'sqrt(-2 square)',k))
            else:
                print('I=',I,d['L'],'|m_I|=%.0e'%mm,out); cnt+=1
            if cnt>=2: break
