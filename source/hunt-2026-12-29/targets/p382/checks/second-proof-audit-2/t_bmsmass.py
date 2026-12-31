# Lemma 7.3 checked geometrically: |m^BMS(Gamma\G)| = int int (length of the geodesic (y,x) inside the Schottky domain) |x-y|^{-2 delta} dmu dmu
# Schottky domain = outside of the four half discs |z-p_i|<1, p = 2,6,-2,-6. Length parameter s=log|c/d| (geodesic arc length).
# mu on I_i is pulled back by g_i (log singularities at the end points of I_i, outside Lambda).
import numpy as np
from ps import *
p=np.array([2.,6.,-2.,-6.])
pts=[];wts=[]
for i in range(4):
    m=lab!=bar(i); pts.append(mob(G[i],X[m])); wts.append(J(G[i],X[m])**delta*mu[m])
tot=0.;mass=0.
for i in range(4):
    for j in range(4):
        if i==j: continue
        x=pts[i][:,None]; y=pts[j][None,:]; W=wts[i][:,None]*wts[j][None,:]
        sx=.5*np.log(((y-p[i])**2-1)/(1-(x-p[i])**2)); sy=.5*np.log((1-(y-p[j])**2)/((x-p[j])**2-1))
        tot+=((sx-sy)*np.abs(x-y)**(-2*delta)*W).sum()
print("geometric BMS mass",tot,"  kappa_*",kappa, " difference",tot-kappa)
