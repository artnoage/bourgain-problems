# check of the formulas for J_0, J_1 against direct numerical integration (definition (7.3))
import mpmath as mp
from logtest import *
mp.mp.dps=25
def direct(x,d,j):
    # path Y = y - i*g(y) in the lower half plane so that Im P > 0 ; use shift Y = y - i*c with c>0 small? do piecewise
    x=mp.mpf(x)
    P=lambda Y: x+d*Y-Y**3
    c=mp.mpf('0.25')
    # path: from -L -ic to L -ic ; branch: continue from Y=+L where P^(-1/2) ~ -i Y^(-3/2)
    L=mp.mpf(40)
    # contour: y - i*0.9*(y^2)/(1+y^2)*... keep a neighbourhood of the critical points real when needed
    def Y(y): return y-1j*c*(1+0*y)
    # count: moving down by c must not cross zeros of P in the lower half plane: choose c small
    n=4000
    # tail: integrate with substitution, use series for |Y|>L
    def branch_start():
        v=1/mp.sqrt(P(Y(L)));
        if (v/( -1j*Y(L)**(-1.5))).real<0: v=-v
        return v
    import numpy as np
    ys=np.linspace(40,-40,160001); g=(lambda u:(3*u*u-1)/(1+3*u*u)) if IN else (lambda u:1+0*u); Ya=ys-1j*float(c)*g(ys); dY=1-1j*float(c)*(np.gradient(g(ys),ys) if IN else 0); Pa=float(x)+d*Ya-Ya**3
    v=1/np.sqrt(Pa); 
    s=np.ones(len(v)); r=v[1:]/v[:-1]; flip=np.where(r.real<0,-1,1); s[1:]=np.cumprod(flip)
    v=v*s*(1 if (v[0]/(-1j*Ya[0]**(-1.5))).real>0 else -1)
    f=Ya**j*v*dY
    h=ys[0]-ys[1]
    w=np.ones(len(ys)); w[0]=w[-1]=1/3; w[1:-1:2]=4/3; w[2:-1:2]=2/3
    I=(f*w).sum()*h
    # tails beyond |y|=40 (to infinity, along the shifted line): P^{-1/2} = -i Y^{-3/2}(1 - (d Y + x)/Y^3)^{-1/2}
    # int_{Y0}^{inf} Y^j (-i) Y^{-3/2}(1 + (d/Y^2 + x/Y^3)/2 + 3/8 d^2/Y^4) dY minus the divergent terms
    Y0=Ya[0]
    def tail(Y0,sgn):
        # sgn=+1: right tail int_{Y0}^{+inf}; antiderivative terms Y^{e}/e
        s=0
        for co,e in ((1,j-0.5),(d/2,j-2.5),(x/2,j-3.5),(3*d*d/8,j-4.5),(3*d*float(x)/4,j-5.5)):
            s+= -co*Y0**e/e
        return s
    R=-1j*tail(Y0,1)
    # left: Y=-W, W0 = 40+ic ; P^{-1/2} = W^{-3/2}(1 - d W^{-2}... ) : P = x - d W + W^3 = W^3(1 - d/W^2 + x/W^3)
    W0=-Ya[-1]; s=0
    for co,e in ((1,j-0.5),(d/2,j-2.5),(-x/2,j-3.5),(3*d*d/8,j-4.5),(-3*d*float(x)/4,j-5.5)):
        s+= -co*W0**e/e
    Lft=(-1)**j*s
    return I+R+Lft
IN=False
def show(name,k,eta,sgn,x,d):
    global IN; IN=(k=='+in')
    J=J01(k,arb(eta),sgn)
    print(name,'x=%.4f'%x,[complex(z) for z in J],[complex(direct(x,d,j)) for j in (0,1)])
xc=float(G['xc'])
show('+in','+in','0.4',1,xc*0.6,1); show('+in','+in','0.4',-1,-xc*0.6,1)
show('+out','+out','1.5',1,xc*2.5,1); show('+out','+out','1.5',-1,-xc*2.5,1)
show('-','-','0.7',1,0.7,-1); show('-','-','0.7',-1,-0.7,-1)
show('-','-','3.7',1,3.7,-1); show('-','-','3.7',-1,-3.7,-1)
