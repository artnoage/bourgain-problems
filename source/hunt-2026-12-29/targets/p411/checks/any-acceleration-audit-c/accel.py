"""acceleration (slope of y->L(e,y)/(2 pi) at y=0+) at energies in the spectrum, for the potentials used in the tests"""
import numpy as np, mpmath as mp, random
src=open('c10_recheck.py').read().split("seed=int(sys.argv[1])")[0]; ns={}; exec(src,ns)
def L(coef,om,e,y,n=4000,M=64):
    x=(np.arange(M)+0.5)/M+1j*y; a=np.ones(M,complex); b=np.zeros(M,complex); s=np.zeros(M)
    for k in range(n):
        z=x+k*om; v=sum(l*(np.exp(1j*(2*np.pi*m*z+ph))+np.exp(-1j*(2*np.pi*m*z+ph))) for m,l,ph in coef)
        a,b=(e-v)*a-b,a
        if k%10==9:
            nn=np.sqrt(abs(a)**2+abs(b)**2); s+=np.log(nn); a/=nn; b/=nn
    return float(np.mean(s+np.log(np.sqrt(abs(a)**2+abs(b)**2)))/n)
out={}
for seed in (1,2,3,4,5,6):
    for name,Mo,K,q,x0,c0,rp0,ec in ns['cases'](seed):
        kind=name.split()[0]
        coef=[(int(k),float(l),float(ph)) for k,l,ph in Mo.co]
        om=float(Mo.om) if hasattr(Mo,'om') else float(Mo.omega)
        n=401; kk=np.arange(n); v=sum(2*l*np.cos(2*np.pi*m*(0.123+kk*om)+ph) for m,l,ph in coef)
        w=np.linalg.eigvalsh(np.diag(v)+np.diag(np.ones(n-1),1)+np.diag(np.ones(n-1),-1))
        acc=[]
        for e in w[[60,200,340]]:
            acc.append((L(coef,om,e,0.004)-L(coef,om,e,0.002))/(2*np.pi*0.002))
        out.setdefault(kind,[]).append(acc)
for k,v in out.items(): print(k,np.round(np.array(v),2).tolist())
