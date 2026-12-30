import numpy as np
from jost import *
k=np.concatenate([[0],np.linspace(0.0025,60,24000)])
S=series(k); te,V=inner(S,[0.0]); V0=V[0]
P=phases(k,V0)
for s in '+-':
    D,d,c=P[s]; mu=np.sqrt(k*k+2)
    r=np.abs(D)/(1+k*k) if s=='+' else np.abs(D)
    print(s,'Delta(0)=',D[0],' min |Delta|/<k>^(2 or 0)=',r.min(),'at k=',k[r.argmin()],' max imag c',np.abs(c.imag).max())
    print('   delta: near 0 slope',d[1]/k[1],(d[2]-d[0])/(k[2]),' delta(60)=',d[-1],' /pi=',d[-1]/np.pi,' e^{2i d(60)}=',np.exp(2j*d[-1]))
    print('   k*c at k=60:',k[-1]*c[-1].real,' min,max delta/pi:',d.min()/np.pi,d.max()/np.pi)
# comparison of leading behaviour
D,d,c=P['+']; print('Delta_+ + i k mu over <k> at large k',(D+1j*k*np.sqrt(k*k+2))[-1]/k[-1]); D,d,c=P['-']; print('k(Delta_- -1)',(k*(D-1))[-1])
