import os
import numpy as np, math
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'paper-audit-t2_stationary.py')).read().split("for la,E,b in")[0]
exec(src)
def D_of(la,E,M=40000):
    h,_=h_of(la,E,M=M); x=np.linspace(0,pi,4001)
    return np.mean(0.5*sum(h(Fv(v,E,x)) for v in (la,-la))-h(x))
print("(A3): 1/2 sum_v int F_E(t)F_E(E-v-t)dt  versus  [N(E+h)-N(E-h)]/2h from the drift D_E=1-N(E)")
for la,E in [(0.25,0.3),(0.1,0.5),(0.1,1.95),(0.1,2.0),(0.1,2.05),(0.25,1.8)]:
    M=40000
    h,(g,G,ev,n,d)=h_of(la,E,M=M)
    m=0.5*(g[1:]+g[:-1]); f=np.diff(G)/np.diff(g)          # density f_E at midpoints
    fE=lambda y: np.interp(np.mod(y,pi),m,f,period=pi)
    s=[E-v-np.tan(m) for v in (la,-la)]
    val=0.5*sum(np.sum(f*fE(np.arctan(si))/(1+si**2))*(pi/M) for si in s)
    hh=0.004
    dq=(D_of(la,E-hh)-D_of(la,E+hh))/(2*hh)
    L4=(np.sum(f**4)*(pi/M))**0.25
    print(f"la={la} E={E}: formula {val:.5f}  difference quotient {dq:.5f}   min f_E {f.min():.2e}  ||f_E||_L4 {L4:.3f}")
# second proof of Lemma 10: |h_a-h_b|(x) <= k*osc(g)+E|f(x_k)-f(y_k)|,   g=P_b f-f, osc g<=kappa(delta)
print("Poisson equation for f=h_a-h_b:  g=P_b f-f, osc(g) <= kappa(b-a)")
for la,a,b in [(0.25,0.3,0.31),(0.25,2.1,2.12),(0.7,1.1,1.15),(1.0,1.8,1.85)]:
    ha,_=h_of(la,a); hb,_=h_of(la,b); x=np.linspace(0,pi,8001); f=lambda y: ha(y)-hb(y)
    gg=0.5*sum(f(Fv(v,b,x)) for v in (la,-la))-f(x)
    grid=np.linspace(0,pi,20001); t=b-a
    kap=max(np.max(ha(grid+t)-ha(grid)),np.max(hb(grid+t)-hb(grid)))
    q=0.5*sum(ha(Fv(v,b,x))-ha(Fv(v,a,x)) for v in (la,-la))
    print(f"la={la} [{a},{b}]: osc g={gg.max()-gg.min():.5f}, kappa={kap:.5f}, (P_b-P_a)h_a in [{q.min():.5f},{q.max():.5f}], sup|f|={np.max(np.abs(f(x))):.5f}")
