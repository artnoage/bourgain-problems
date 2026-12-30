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
