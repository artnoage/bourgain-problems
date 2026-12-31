"""KdV: actions from Hill's discriminant; test of (36.4): H = sum (2 pi n)^3 I_n - 3 sum I_n^2 + O(I^3), of |v|_0=||u||_0 and of J_2 ~ sum (2 pi n)^5 I_n."""
import numpy as np
from math import pi

def spec(coef,J=40):
    out=[]
    for par in (0,1):
        js=np.arange(-J,J+1)*2+par; n=len(js); idx={j:i for i,j in enumerate(js)}
        H=np.diag((pi*js.astype(float))**2).astype(complex)
        for i,j in enumerate(js):
            for k,c in coef.items():
                jj=j-2*k
                if jj in idx: H[i,idx[jj]]+=c
        out.append(np.linalg.eigvalsh(H))
    return out

def discr(lams,coef,steps=128,order=18):
    lams=np.asarray(lams,float); h=1.0/steps
    y=[np.ones_like(lams),np.zeros_like(lams)]; yp=[np.zeros_like(lams),np.ones_like(lams)]
    for s in range(steps):
        x0=h*s; ut=np.zeros(order+1,complex)
        for k,c in coef.items():
            z=2j*pi*k*h; t=c*np.exp(2j*pi*k*x0)
            for j in range(order+1): ut[j]+=t; t=t*z/(j+1)
        ut=ut.real
        for q in range(2):
            a=[y[q]]; b=[yp[q]]
            for j in range(order):
                sa=sum(ut[i]*a[j-i] for i in range(j+1))
                a.append(h*b[j]/(j+1)); b.append(h*(sa-lams*a[j])/(j+1))
            y[q]=sum(a[::-1]); yp[q]=sum(b[::-1])
    return y[0]+yp[1]

def actions(coef,nmax):
    ev=spec(coef); N=48; th=np.arange(1,N+1)*pi/(N+1); gaps={}; nodes=[]
    allev=np.sort(np.concatenate(ev))
    # lambda_0 < lambda_1<=lambda_2 < ...
    for n in range(1,nmax+1):
        lo,hi=allev[2*n-1],allev[2*n]; gaps[n]=(lo,hi); nodes.append((lo+hi)/2+(hi-lo)/2*np.cos(th))
    D=discr(np.concatenate(nodes),coef); res={}
    for i,(n,(lo,hi)) in enumerate(gaps.items()):
        y=np.maximum((-1)**n*D[i*N:(i+1)*N]/2,1.0); g=np.log(y+np.sqrt((y-1)*(y+1)))
        res[n]=2/pi*(hi-lo)/2*np.sum(g*np.sin(th))*pi/(N+1)
    return res

def functional(coef,M=256):
    x=np.arange(M)/M
    u=sum(c*np.exp(2j*pi*k*x) for k,c in coef.items()).real
    ux=sum(2j*pi*k*c*np.exp(2j*pi*k*x) for k,c in coef.items()).real
    uxx=sum((2j*pi*k)**2*c*np.exp(2j*pi*k*x) for k,c in coef.items()).real
    return np.mean(u*u)/2, np.mean(ux**2/2+u**3), np.mean(uxx**2/2+5*u*ux**2+2.5*u**4), np.mean(uxx**2)/2

def real(c):
    d={}
    for k,z in c.items(): d[k]=z; d[-k]=np.conj(z)
    return d
for name,base in {'1,2':{1:2.0,2:1.5j},'1,2,3':{1:1.7,2:1.3-0.6j,3:1.9j},'2,3,5':{2:2.0,3:-1.1j,5:2.5}}.items():
    print("modes",name)
    for s in (4,2,1,0.5,0.25):
        coef=real({k:s*z for k,z in base.items()})
        I=actions(coef,14); J0,H,J2,half=functional(coef)
        c0=sum(2*pi*n*a for n,a in I.items()); P3=sum((2*pi*n)**3*a for n,a in I.items()); P5=sum((2*pi*n)**5*a for n,a in I.items())
        Q=sum(a*a for a in I.values()); rem=H-P3+3*Q
        print("  s=%5.2f J0-sum(2 pi n I)=% .1e  H-P3=% .6e  -3 sum I^2=% .6e  rem/s^6=% .4e | (J2-P5)/s^4=% .4e"%(s,J0-c0,H-P3,-3*Q,rem/s**6,(J2-P5)/s**4))
