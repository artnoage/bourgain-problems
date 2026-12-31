# the points of T_3 where levels_test.py does not see two equal real levels: repeat with 60 digits (levels = solutions on the torus)
import numpy as np, mpmath as mp
from flood import fJh
from levels_mp import roots_mp
import levels_core as L
rng=np.random.default_rng(1); n=600000
r=np.sort(rng.random((n,3)),1); d=rng.uniform(0,np.pi,n); f,J2,h=fJh(*r.T,d); ok=J2>0; r,h=r[ok],h[ok]
c=L.cc(r); t=np.where((c<1)&(h>.05))[0]; dT=np.arccos(c[t]); _,J22,_=fJh(*r[t].T,dT); g=J22>1e-2; P=np.c_[r[t][g],dT[g]]; hh=h[t][g]
z,u=L.real_levels(P[:,:3],P[:,3]); mm=L.mind(z,u); ex=np.where(mm>1e-3)[0]; print('points of T_3',len(P),' not seen in double precision:',len(ex)); worst=0
for i in ex[:40]:
    q=[mp.mpf(float(x)) for x in P[i][:3]]; q.append(mp.acos((q[0]*q[1]/q[2]+q[0]*q[2]/q[1]+q[1]*q[2]/q[0])/2)); zz,_=roots_mp(*q)
    un=[w for w in zz if abs(abs(w)-1)<mp.mpf(10)**-18]; dm=min(abs(a-b) for ii,a in enumerate(un) for b in un[:ii]); worst=max(worst,dm)
    pair=min(((abs(a-b),(a+b)/2) for ii,a in enumerate(un) for b in un[:ii]),key=lambda v:v[0]); w=pair[1]; E=mp.expj(q[3])
    p2,p1,p0=-q[1],1-w*E,w*E*q[1]; co=[p2*p2,2*p2*p1-4*w*E*q[0]*E*q[2],p1*p1+2*p2*p0+4*w*(E*q[0]**2+E*q[2]**2),2*p1*p0-4*w*q[0]*q[2],p0*p0]
    x=mp.polyroots(co,maxsteps=800,extraprec=600)
    if i in ex[:6]: print(np.round(P[i],4),'h %.3f'%hh[i],'unimodular',len(un),'distance of the pair',mp.nstr(dm,3),' |x| at this level',[mp.nstr(abs(v),8) for v in x])
print('largest distance of the closest pair of unimodular roots (60 digits), 40 points:',mp.nstr(worst,3))
