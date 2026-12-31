"""Test F: (44.26) against the exact formula (44.28); exact arithmetic for the numbers in 45.5"""
import numpy as np
import chain
from testC_4415 import setup, make_I
from fractions import Fraction as Fr
PI=np.pi; rng=np.random.default_rng(5)
for m in (1,4,16):
    n, blk, D, Y, tau, M = setup(m)
    for kind in ("max","sec45"):
        f = make_I(kind, blk, D, Y, tau, M, 1.0, rng)
        row=[]
        for kappa in (0.1,0.03,0.01,0.003):
            I = kappa*f; s = chain.solve(n, I, Q=8)
            c = PI*n+s['dc']; de=s['de']; ch=1+s['xi']; sn=s['st'][None,:]; t=c[:,None]+de[:,None]*s['ct'][None,:]
            w=(PI/8)
            v = de[:,None]*sn*ch
            V3 = (v**3*2*t*de[:,None]*sn).sum(axis=1)*w; V5=(v**5*2*t*de[:,None]*sn).sum(axis=1)*w
            I1 = 2/PI*(v*2*t*de[:,None]*sn).sum(axis=1)*w
            # difference (44.28)-(44.26), arranged without large cancellations between different n
            d = np.sum(-640/3*PI**2*n**3*V3+40*PI**2*n**2*I**2) + 64*np.sum(n*V5)
            row.append((kappa, d/kappa**2.5, d/kappa**3, np.max(np.abs(I1/I-1))))
        print("m=%2d %-6s"%(m,kind), "  ".join("kappa=%.3g: err/k^2.5=%.3e err/k^3=%.4e"%r[:3] for r in row), " check of (W3): %.0e"%max(r[3] for r in row))
S=sum(Fr((2*j+1)**2,4**j) for j in range(200)); print("sum 4^-j(2j+1)^2 =",float(S),float(Fr(164,27)), " bracket:", Fr(84,44)-Fr(9,44)*Fr(164,27), " 160 pi^2*2/3 =",160*PI**2*2/3)
for p in (2,3,4):
    nu=p-2;B=4**(p+1);L=2*B+1
    N=lambda i0:4**nu*sum((2*i+1)**2 for i in range(i0,i0+B))
    Q=4**nu*L*L*B
    ND=[N(j*L) for j in range(60)]
    br=Fr(6,44)*(N(B)+N(L+B))-Fr(9,44)*sum(Fr(ND[j],4**j) for j in range(60))
    print("p=%d Q=%d (N(Y0)+N(Y1))/Q=%.4f  exact bracket/Q=%.4f (text: >= 2/3)"%(p,Q,(N(B)+N(L+B))/Q,float(br/Q)), " C(p)=",25*(2*p+3)*4**(p+1)+31)
