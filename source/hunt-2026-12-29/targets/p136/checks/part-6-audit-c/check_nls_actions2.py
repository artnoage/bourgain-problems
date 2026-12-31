"""Fast version: gap ends from the Hermitian Fourier matrix (periodic + antiperiodic), Delta(lambda) by a Taylor integrator at Gauss nodes."""
import numpy as np
from math import pi

def spectrum(coef, J=60):
    ev=[]
    for par in (0,1):
        js=np.arange(-J,J+1)*2+par
        n=len(js); idx={j:i for i,j in enumerate(js)}
        H=np.zeros((2*n,2*n),complex)
        for i,j in enumerate(js):
            H[i,i]=-pi*j; H[n+i,n+i]=pi*j
            for k,c in coef.items():
                jj=j-2*k
                if jj in idx:
                    H[i,n+idx[jj]]+=c
                    H[n+idx[jj],i]+=np.conj(c)
        ev.append(np.linalg.eigvalsh(H))
    return ev

def discr(lams, coef, steps=128, order=18):
    lams=np.asarray(lams,dtype=complex); h=1.0/steps
    M=np.array([[np.ones_like(lams),np.zeros_like(lams)],[np.zeros_like(lams),np.ones_like(lams)]])
    a0,b0=M[0],M[1]            # rows: component, columns: solution index
    for s in range(steps):
        x0=h*s
        ut=np.zeros(order+1,complex)
        for k,c in coef.items():
            z=2j*pi*k*h; t=c*np.exp(2j*pi*k*x0)
            for j in range(order+1):
                ut[j]+=t; t=t*z/(j+1)
        vt=np.conj(ut)
        a=[a0]; b=[b0]
        for j in range(order):
            sa=sum(ut[i]*b[j-i] for i in range(j+1)); sb=sum(vt[i]*a[j-i] for i in range(j+1))
            a.append(h*(-1j*lams*a[j]+1j*sa)/(j+1)); b.append(h*(1j*lams*b[j]-1j*sb)/(j+1))
        a0=sum(a[::-1]); b0=sum(b[::-1])
    return (a0[0]+b0[1]).real

def actions(coef, nmax):
    ev=spectrum(coef)
    res={}; gaps={}
    for n in range(-nmax,nmax+1):
        e=ev[n%2]
        near=np.sort(e[np.argsort(abs(e-pi*n))[:2]])
        # for larger potentials the ordering is by counting; here the potentials are small
        gaps[n]=(near[0],near[1])
    N=48; th=np.arange(1,N+1)*pi/(N+1)
    nodes=[]; 
    for n,(lo,hi) in gaps.items():
        nodes.append((lo+hi)/2+(hi-lo)/2*np.cos(th))
    allx=np.concatenate(nodes); D=discr(allx,coef)
    for i,(n,(lo,hi)) in enumerate(gaps.items()):
        y=(1 if n%2==0 else -1)*D[i*N:(i+1)*N]/2
        y=np.maximum(y,1.0)
        g=np.log(y+np.sqrt((y-1)*(y+1)))
        res[n]=2/pi*(hi-lo)/2*np.sum(g*np.sin(th))*pi/(N+1)
    return res,gaps

def energy(coef):
    h2=sum((2*pi*k)**2*abs(c)**2 for k,c in coef.items()); h4=0
    for k in coef:
        for l in coef:
            for k1 in coef:
                l1=k+l-k1
                if l1 in coef: h4+=coef[k]*coef[l]*np.conj(coef[k1])*np.conj(coef[l1])
    return h2+h4.real,h2,h4.real

if __name__=="__main__":
    tests={'one mode 2':{2:0.9},
      'modes 1,2':{1:0.9,2:0.7j},'modes 1,2,3':{1:0.8,2:0.5-0.2j,3:-0.6j},'modes -1,0,2,3':{-1:0.7,0:0.4+0.3j,2:0.6j,3:-0.5}}
    for name,base in tests.items():
        print(name)
        for s in (0.8,0.4,0.2,0.1):
            coef={k:s*c for k,c in base.items()}
            acts,gaps=actions(coef,9)
            M=sum(acts.values()); N1=sum((2*pi*n)**2*a for n,a in acts.items())
            E,h2,h4=energy(coef); N2=2*M*M-sum(a*a for a in acts.values()); mass=sum(abs(c)**2 for c in coef.values())
            rem=E-N1-N2
            print("  s=%.1f  ||u||^2-sum I=%.1e  H-N1=% .6e  N2=% .6e  H-N1-N2=% .3e  /s^6=% .5f | quartic part H4=% .6e"%(s,mass-M,E-N1,N2,rem,rem/s**6,h4))
            if s==0.2: print("     I_n:",{n:round(a,7) for n,a in acts.items() if a>1e-9}, " |c_n|^2:",{k:round(abs(c)**2,7) for k,c in coef.items()})
