# Full cubic NLS on a 2-d flat torus, data on the 6 (or 5) modes of an exact resonance of degree six with kappa.J=0.
# Question: do the actions drift with speed eps^6 (coefficient nonzero) or only eps^8 (Lemma 3.4: coefficient zero)?
# 8th order composition of Strang splittings (Kahan-Li s15 odr8? we use Suzuki-Yoshida 6th order, small dt).
import numpy as np, sys, time
def yoshida6():
    w1,w2,w3=0.784513610477560,0.235573213359357,-1.17767998417887
    w0=1-2*(w1+w2+w3); return [w1,w2,w3,w0,w3,w2,w1]
def run(G,data,lam,epss,T,dt,M=32,nout=8):
    k=np.fft.fftfreq(M,1.0/M); K1,K2=np.meshgrid(k,k,indexing='ij')
    om=G[0][0]*K1**2+2*G[0][1]*K1*K2+G[1][1]*K2**2
    U=np.zeros((len(epss),M,M),complex)
    for i,e in enumerate(epss):
        for (a,b),ph in data.items(): U[i,a%M,b%M]=e*np.exp(1j*ph)
    J0=abs(U)**2; ws=yoshida6(); nst=int(round(T/dt)); out=[]
    coef=[]  # combine linear half steps
    c=[ws[0]/2]+[(ws[i]+ws[i+1])/2 for i in range(6)]+[ws[6]/2]
    Lc=[np.exp(-1j*om*dt*x) for x in c]; Lj=np.exp(-1j*om*dt*(c[0]+c[-1]))
    U=U*Lc[0]
    acc=np.zeros_like(J0); cnt=0
    for st in range(1,nst+1):
        for i in range(7):
            u=np.fft.ifft2(U,axes=(1,2))*M*M
            u=u*np.exp(-1j*lam*dt*ws[i]*abs(u)**2)
            U=np.fft.fft2(u,axes=(1,2))/(M*M)
            if i<6: U*=Lc[i+1]
        U*=Lj  # start of next step (state is shifted by a half linear step; the actions do not see it)
        acc+=abs(U)**2; cnt+=1
        if st%(nst//nout)==0: out.append((st*dt,acc/cnt)); acc=np.zeros_like(J0); cnt=0
    return J0,out
if __name__=="__main__":
    lam=1.0; c2=2**(1/3)
    tori={"DC: 1,theta/2,theta^2, theta=2^(1/3)":[[1,c2/2],[c2/2,c2**2]], "A1A2 not DC: [[1,sqrt2],[sqrt2,3]]":[[1,2**.5],[2**.5,3]]}
    # hexagon resonance, S=0, resonant for every G
    hexa={(0,0):0.3,(2,1):1.1,(1,2):-0.4,(1,0):0.9,(0,1):2.0,(2,2):-1.0}
    # Remark 8.2 (rem:noDC): n=(-2,0),(1,0),(1,0); m=(0,-1),(0,0),(0,1): equal moduli => kappa.J = J(0,-1)+J(0,0)+J(0,1)-J(-2,0)-2J(1,0)=0
    r82={(-2,0):0.3,(1,0):0.7,(0,-1):0.1,(0,0):-0.5,(0,1):0.2}
    epss=[0.05,0.07,0.1,0.14]
    for name,G in tori.items():
        for dn,data in (("hexagon",hexa),("Remark noDC",r82)):
            t0=time.time(); J0,out=run(G,data,lam,epss,600.0,0.02)
            print(name,"| data",dn)
            for i,e in enumerate(epss):
                # drift: difference of time averages over last and first window, divided by the time distance
                dtw=out[-1][0]-out[0][0]; D=(out[-1][1][i]-out[0][1][i])/dtw
                drift=np.array([D[a%32,b%32] for a,b in data])
                print("  eps=%.2f  max drift/eps^6 = %.4f   max drift/eps^8 = %.3f"%(e,abs(drift).max()/e**6,abs(drift).max()/e**8), np.round(drift/e**6,4))
            print("   (%.0fs)"%(time.time()-t0))
