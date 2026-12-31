import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import brentq
L=4000
def top_H(m,om):          # max of the spectrum of the almost Mathieu operator, coupling m, frequency 2 om
    n=np.arange(L)-L//2; best=-9
    for y in (0.0,0.013,0.5*om):
        best=max(best,eigh_tridiagonal(2*m*np.cos(2*np.pi*(y+2*n*om)),np.ones(L-1),select='i',select_range=(L-1,L-1))[0][0])
    return best
def top_K(ka,om):       # |s+| sin^2/(2|b|), s+ = top of |p|^{-1/2}(2-A)|p|^{-1/2}
    s2=np.sin(np.pi*om)**2; b=np.sqrt(ka*s2); n=np.arange(L)-L//2; best=0
    for x in (0.25-om/2,0.0,0.1,-om/2):
        w=-2*np.sin(np.pi*om)*np.sin(2*np.pi*(x+n*om)+np.pi*om); p=(b*b-w*w)/(2*b)
        d=2/p; e=-1/np.sqrt(p[:-1]*p[1:])
        best=max(best,eigh_tridiagonal(d,e,select='i',select_range=(L-1,L-1))[0][0])
    return best*s2/(2*b)
