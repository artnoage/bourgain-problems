"""determine the integers: nu, m_S from the linear relation (8.2), with m_E = mu_j -+ 1 predicted from the amoeba corner of the node p."""
import numpy as np, sys, itertools
from lib import *
from cross import state
from gram1 import *
from collections import Counter
def corner(A,w):
    X,Y=node(A,w); z=abs(w)**.5; x=abs(X)/z; y=abs(Y)/z; return ('S' if y<1 else 'N')+('W' if x<1 else 'E')
if __name__=="__main__":
    rng=np.random.default_rng(int(sys.argv[1])); cnt=0; Cn=Counter(); bad=0
    while cnt<int(sys.argv[2]):
        C=haar(rng); st=state(C)
        if st is None or len(st['N'])!=2: continue
        try: D=data(C,False)
        except Exception as e: continue
        if D is None: continue
        val,z,E=D['val'],D['z'],D['E']; Z=z[0]+z[1]; free=[(k,j) for j in (0,1) for k in 'ac' if (k,j) not in val]
        if len(free)!=len(E): continue
        cnt+=1; cl=D['cl']; A=st['A']
        # orientation: delta_0 positive at N_1 (index 0).  mu_j in delta_0 orientation = sg*(+1 for (1,1), -1 for (1,-1), 0 for H), sg = overall sign of D_- (undetermined): try both
        md=[0 if 0 in c else (1 if c[0]*c[1]>0 else -1) for c in cl]; cor=[corner(A,w) for w in D['inner']]
        ok=[]
        n1=sum(1 for f in free if f[1]==0); sub=range(n1)
        for sg in (1,):
            mu=[md[0],-md[1]]; ks=[-1 if c in('SW','NE') else 1 for c in cor]
            slots=[]; 
            for j in (0,1):
                for k in 'ac':
                    if (k,j) in val: slots.append((j,val[k,j],None))
            for i in range(len(E)): j=0 if i in sub else 1; slots.append((j,E[i][j],mu[j]+(ks[i] if j==0 else -ks[i])))
            un=[i for i,s in enumerate(slots) if s[2] is None]
            for ms in itertools.product(range(-2,3),repeat=len(un)):
                m=[s[2] for s in slots]
                for i,x in zip(un,ms): m[i]=x
                for nu2 in range(-6,7):
                    nu=nu2/2; q=sum((nu-a)**2 for a in mu)+.5*sum(x*x for x in m)-2-2*nu*nu
                    if abs(q)>1e-9: continue
                    s=[0,0]
                    for (j,v,_) in slots: s[j]+=v
                    s=[s[j]+2*val['b',j] for j in (0,1)]; t=s[0]+2*z[0]
                    r=sum((nu-mu[j])*s[j] for j in (0,1))+sum(x*sl[1] for x,sl in zip(m,slots))-2*nu*t
                    if abs(r)<1e-3*t: 
                        mb=[nu-mu[j]-sum(x for x,sl in zip(m,slots) if sl[0]==j)/2 for j in (0,1)]
                        ok.append((tuple(mu),nu,tuple(sorted((sl[0]+1,'R' if sl[2] is None else 'E',x) for x,sl in zip(m,slots))),tuple(mb)))
        if len(ok)!=1: bad+=1; print("??",st['n'],cl,cor,ok)
        else: Cn[(st['n'],)+ok[0]]+=1
    print("bad",bad); 
    Nu=Counter(); 
    for k,v in sorted(Cn.items(),key=str): Nu[(k[1],k[2])]+=v; print(v,k)
    print(Nu)
