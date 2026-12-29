# BMS form (Proposition 12.1) for q=1:
#   sum_{gamma} int Phi_1(gamma g a_t) Phi_2(g) dm^BMS(g)   versus   m^BMS(Phi_1) m^BMS(Phi_2)/kappa_*
# d m^BMS = 2 |x-y|^{-2 delta} dmu(x) dmu(y) dc/|c|,  x=g^+, y=g^-, d=1/(c(x-y)).
# mu is replaced by point masses mu(Lambda_w) at the barycentres of the cylinders Lambda_w, |w|=N.
import sys, numpy as np
from ps import *
from count import words
N=int(sys.argv[1]) if len(sys.argv)>1 else 3
W=[(g.astype(float),i) for i,g in enumerate(G)]
for _ in range(N-1):
    W=[(u@G[m],m) for u,l in W for m in range(4) if m!=bar(l)]
pts=[];wts=[]
for g,l in W:
    ok=lab!=bar(l); z=allx[ok]; J=(g[1,0]*z+g[1,1])**(-2.)
    p=mu[ok]*J**delta; pts.append(np.sum(p*(g[0,0]*z+g[0,1])/(g[1,0]*z+g[1,1]))/p.sum()); wts.append(p.sum())
P=np.array(pts); Q=np.array(wts)
beta=lambda u: np.where(np.abs(u)<1,(1-u*u)**3,0.)
c1,d1,r1,s1=1.0,-0.4,0.8,0.5
c2,d2,r2,s2=1.0,0.4,0.7,0.5
Phi1=lambda y,c,d: np.exp(-(y+1.0)**2/18)*(1+0.3*np.sin(y))*beta((c-c1)/r1)*beta((d-d1)/s1)*(1+0.4*c*d)
Phi2=lambda x,c,d: np.exp(-(x-1.5)**2/14)*(1+0.2*np.cos(x))*beta((c-c2)/r2)*beta((d-d2)/s2)*(1+0.3*c-0.2*d)
gl,gw=np.polynomial.legendre.leggauss(24)
def mass(Phi,useplus,c0,r):
    X,Y,C=np.meshgrid(P,P,c0+r*gl,indexing='ij'); w=Q[:,None,None]*Q[None,:,None]*(r*gw)[None,None,:]
    with np.errstate(divide='ignore',invalid='ignore'):
        D=1/(C*(X-Y)); f=Phi(X if useplus else Y,C,D)*np.abs(X-Y)**(-2*delta)/np.abs(C)
    f[~np.isfinite(D)]=0; return 2*np.sum(np.nan_to_num(f)*w)
m1=mass(Phi1,False,c1,r1); m2=mass(Phi2,True,c2,r2); pred=m1*m2/kappa
if __name__=="__main__":
    print("points",len(P),"mass",Q.sum(),"BMS(Phi1)",m1,"BMS(Phi2)",m2,"prediction",pred)
    Xp,Y,C=np.meshgrid(P,P,c2+r2*gl,indexing='ij'); w0=Q[:,None,None]*Q[None,:,None]*(r2*gw)[None,None,:]
    for t in range(6,(int(sys.argv[2]) if len(sys.argv)>2 else 24)+1,2):
        a,b,c,d,l=[z.astype(float) for z in words(np.exp(t/2)*4.0)]; tot=0.; used=0
        for A,B,Cw,Dw in zip(a,b,c,d):
            for sg in (1,-1):
                v=-np.exp(-t/2)*sg*Cw/np.array([c2-r2,c2+r2])
                if v.max()<d1-s1-0.1 or v.min()>d1+s1+0.1: continue
                used+=1
                xi=A/Cw; X=(Dw*Xp-B)/(-Cw*Xp+A)                       # x=w^{-1}x'
                with np.errstate(divide='ignore',invalid='ignore'):
                    dg=1/(C*(X-Y)); km=(A*Y+B)/(Cw*Y+Dw)
                    ck=sg*(Cw*X+Dw)*C*np.exp(t/2); dk=sg*np.exp(-t/2)*(Cw*Y+Dw)*dg
                    f=Phi1(km,ck,dk)*Phi2(X,C,dg)*np.abs(Xp-xi)**(-2*delta)*np.abs(X-Y)**(-2*delta)/np.abs(C)
                tot+=2*abs(Cw)**(-2*delta)*np.sum(np.nan_to_num(f)*w0)
        print("t=%d  words %d  value %.6f  ratio %.4f"%(t,used,tot,tot/pred),flush=True)
