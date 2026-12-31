# at f=0, h<0 the polynomial Disc_3 has a double unimodular root.  Which singular points belong to it: points of the torus or a non-real pair?
import numpy as np
from six import solve
from flood import fJh
rng=np.random.default_rng(3)
def levels(r,d):
    s=solve(r,d,rng,n=2500); on=[x for x in s if np.max(abs(abs(x)-1))<1e-7]; off=[x for x in s if np.max(abs(abs(x)-1))>=1e-7]
    lv=[np.prod(x) for x in on]; m=min(abs(a-b) for i,a in enumerate(lv) for b in lv[:i]); return s,on,off,m
cnt=0; mins=[]
while cnt<14:
    r=np.sort(rng.random(3)); c=(r[0]*r[1]/r[2]+r[0]*r[2]/r[1]+r[1]*r[2]/r[0])/2; h=1/r[1]+1/r[2]-1/r[0]
    if not(c<1 and h<-.05 and min(r[1]-r[0],r[2]-r[1])>.02): continue
    d=np.arccos(c); f,J2,_=fJh(*r,d)
    if J2<1e-2: continue
    cnt+=1; s,on,off,m=levels(r,d); mins.append(m)
    print(np.round(r,4),'delta %.4f h %.2f'%(d,h),'solutions',len(s),'on the torus',len(on),' smallest distance of two REAL levels %.4f'%m,' off the torus: |x|=',[np.round(abs(x),3).tolist() for x in off],' levels',[np.round(np.prod(x),6) for x in off])
print('min over these points of the distance of two real critical levels',min(mins))
