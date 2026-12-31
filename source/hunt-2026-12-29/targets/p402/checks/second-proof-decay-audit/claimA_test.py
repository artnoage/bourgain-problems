"""Claim A on explicit groups of Section 5: F(.7) + 4 small discs in B(0,1/3) (radii .1 t), moved to R by ell.
mu is approximated by the exact cylinder weights mu(D_w)=s_w^delta int_{outside D_{bar a_m}}|z-w_w|^{-2 delta}dmu(z).
Output: mass of {|Im z|<=r} and max over T in [T0,2T0] of |int e^{iT Im z}dmu|, with local exponents; prediction: exponent of the mass
-> delta-delta_0 (Prop. 3.1), so the Fourier envelope cannot decay faster than T^{-(delta-delta_0)}."""
import numpy as np, math
from section5_example import datum, inner4, dl as DL
from schottky_lib import gens, words, delta
rho=0.7; z0=np.exp(1j*math.pi/4); ell=lambda z:1j*(z0+z)/(z0-z)
d0=0.609675
for t in (1.0,0.3,0.1):
    P,r,th,bar=datum(rho,inner4,t); G=gens(P,r,th,bar); k=len(P)
    lev=words(G,bar,7); d=delta(lev,5)
    def part(tau):
        X=[];W=[];S=[];last=[];first=[]
        st=[(G[a],a,a) for a in range(k)]
        while st:
            A,a,f=st.pop(); s=1/abs(A[1,0])**2
            if s<=tau: X.append(A[0,0]/A[1,0]); W.append(-A[1,1]/A[1,0]); S.append(s); last.append(a); first.append(f); continue
            for b in range(k):
                if b!=bar[a]: st.append((A@G[b],b,f))
        return map(np.array,(X,W,S,last,first))
    X,W,S,la,fi=part(3e-3); m=S**d; m/=m.sum(); B=np.array(bar)
    for _ in range(30):
        K=np.array([ (m[fi!=B[l]]*np.abs(X[fi!=B[l]]-w)**(-2*d)).sum() for w,l in zip(W,la)]); m2=S**d*K; ev=m2.sum(); m2/=ev; err=np.abs(m2-m).sum(); m=m2
    Xf,Wf,Sf,lf,ff=part(2e-6); Kf=np.zeros(len(Xf))
    for a in range(k):
        sel=lf==a; o=fi!=B[a]; Kf[sel]=(m[o][None,:]*np.abs(X[o][None,:]-Wf[sel][:,None])**(-2*d)).sum(1)
    mf=Sf**d*Kf; print("t=%.1f delta=%.4f gap delta-delta0=%.4f  total mass check %.4f (should be 1), eigen %.4f, atoms %d"%(t,d,d-d0,mf.sum(),ev,len(Xf))); mf/=mf.sum()
    v=ell(Xf).imag
    rs=[10**(-j/2) for j in range(1,9)]; M=[mf[np.abs(v)<=x].sum() for x in rs]
    print("   mass |Im z|<=r:",["r=%.0e:%.4f"%(x,y) for x,y in zip(rs,M)]," mean local exponent %.3f"%((math.log(M[1])-math.log(M[-2]))/(math.log(rs[1])-math.log(rs[-2]))))
    env=[]
    for T0 in (1,4,16,64,256,1024,4096):
        Ts=np.linspace(T0,2*T0,60); env.append(max(abs((np.exp(1j*T*v)*mf).sum()) for T in Ts))
    print("   Fourier envelope T0=1,4,..,4096:",["%.3f"%e for e in env]," mean exponent %.3f"%(-(math.log(env[-1])-math.log(env[1]))/math.log(1024)),flush=True)
