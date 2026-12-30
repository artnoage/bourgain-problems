import numpy as np, sys
sys.path.insert(0,'.')
from capgroup import *
# W_u seen in S^1 in S^2: caps of angular radius u centred at 3 points of a great circle
print("delta(W_u) by the independent code, against McMullen's Table 12 (theta=2u)")
tab={6:0.09905804,12:0.12356187,24:0.16433446,48:0.24675315,72:0.35392195,96:0.52505200,108:0.66872334,114:0.77627694}
for th,val in tab.items():
    u=np.radians(th)/2
    vecs=[np.array([np.cos(a)/np.sin(u),np.sin(a)/np.sin(u),0,np.cos(u)/np.sin(u)]) for a in 2*np.pi*np.arange(3)/3]
    s=ps(vecs,3e-3)[0]
    print("  theta=%3d  %.8f  %.8f  diff %.1e"%(th,s,val,s-val))
# free product with a fourth ball: same example as in the text
u=0.6*np.pi/3
B=[(np.array([np.cos(a)/np.cos(u),np.sin(a)/np.cos(u)]),np.tan(u)) for a in 2*np.pi*np.arange(3)/3]
for t in [0.35,0.1,0.03,0.01,0.003,0.001]:
    vecs=[ball_vec(a,r) for a,r in B]+[ball_vec([0.9,2.2],t)]
    print("  fourth ball t=%.4f  delta=%.6f"%(t,ps(vecs,min(3e-3,t/10))[0]))
