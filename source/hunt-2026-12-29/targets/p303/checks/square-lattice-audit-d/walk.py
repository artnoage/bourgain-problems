"""Independent numerical library for the square lattice walk (auditor's code, written from the definitions).
Channels E,W,N,S = 0,1,2,3.  d = (wX, 1/X, wY, 1/Y), x = zX, y = zY, w = z^2, p = det(1-diag(d)C), q = XY p."""
import numpy as np, itertools
SUB=[tuple(i for i in range(4) if S>>i&1) for S in range(16)]
def haar(rng,n=4):
    A=(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))/2**.5
    Q,R=np.linalg.qr(A); Q=Q*(np.diag(R)/abs(np.diag(R)))
    return Q
def norm1(C):
    return C*np.exp(-1j*np.angle(np.linalg.det(C))/4)
def qarr(C):
    q=np.zeros((3,3,3),complex)
    for s in SUB:
        m=np.linalg.det(C[np.ix_(s,s)]) if s else 1.0
        q[1+(0 in s)-(1 in s),1+(2 in s)-(3 in s),(0 in s)+(2 in s)]+=(-1)**len(s)*m
    return q
def quartic(q,w):
    """disc_Y q(.,.,w) as polynomial in X, low degree first; vectorised in w"""
    w=np.asarray(w,complex); P=np.stack([w**0,w,w*w])           # 3 x n
    Q=np.einsum('ijk,k...->ij...',q,P)
    A,B,Cc=Q[:,2],Q[:,1],Q[:,0]
    r=np.zeros((5,)+w.shape,complex)
    for i in range(3):
        for j in range(3): r[i+j]+=B[i]*B[j]-4*A[i]*Cc[j]
    return r
def IJ(r):
    e,d,c,b,a=r
    return 12*a*e-3*b*d+c*c, 72*a*c*e+9*b*c*d-27*a*d*d-27*e*b*b-2*c**3
def disc_coef(q,n=64):
    ws=np.exp(2j*np.pi*np.arange(n)/n); I,J=IJ(quartic(q,ws)); D=4*I**3-J**2
    return np.fft.fft(D)/n          # coefficient of w^k at index k
def G(q,X,Y,w):
    """p/w and derivatives d/dk1, d/dk2, d/d log w at fixed (X,Y) replaced by variables (logX,logY,logw)"""
    e=np.arange(-1,2)
    m=q*(X**e)[:,None,None]*(Y**e)[None,:,None]*(w**e)[None,None,:]
    return m,e
def newton(q,X,Y,w,it=60):
    e=np.arange(-1,2.)
    for _ in range(it):
        m,_e=G(q,X,Y,w)
        s=lambda a,b,c: (m*(e**a)[:,None,None]*(e**b)[None,:,None]*(e**c)[None,None,:]).sum()
        f=np.array([s(0,0,0),s(1,0,0),s(0,1,0)])
        J=np.array([[s(1,0,0),s(0,1,0),s(0,0,1)],[s(2,0,0),s(1,1,0),s(1,0,1)],[s(1,1,0),s(0,2,0),s(0,1,1)]])
        try: dv=np.linalg.solve(J,f)
        except np.linalg.LinAlgError: return None
        st=min(1,0.5/max(abs(dv).max(),1e-300)); 
        X*=np.exp(-st*dv[0]); Y*=np.exp(-st*dv[1]); w*=np.exp(-st*dv[2])
        if abs(dv).max()<1e-14: break
    return X,Y,w,abs(dv).max(),abs(f).max()
def crit(C,tol=1e-7):
    """all 16 critical points (w,X,Y,real?,det Hess) ; C with det 1"""
    q=qarr(C); co=disc_coef(q); lead=abs(co).max()
    rts=np.roots(co[4:21][::-1])
    out=[]
    for w0 in rts:
        r=quartic(q,np.array(w0)).ravel()
        cand=np.roots(np.polyder(r[::-1]))
        vals=[abs(np.polyval(r[::-1],x))/max(1,abs(x))**4 for x in cand]
        best=None
        for ix in np.argsort(vals)[:3]:
            X0=cand[ix]
            P=np.array([1,w0,w0*w0]); Q=q@P; xs=np.array([1,X0,X0*X0]); c0,b0,a0=xs@Q
            Y0=-b0/(2*a0) if abs(a0)>1e-14 else 1e6
            if abs(Y0)<1e-12: Y0=1e-12
            rr=newton(q,X0,Y0,w0)
            if rr is None: continue
            X,Y,w,dv,f=rr
            if dv<1e-9 and abs(w-w0)<1e-3*max(1,abs(w0)) :
                if best is None or abs(w-w0)<abs(best[2]-w0): best=(X,Y,w)
        if best is None: out.append((w0,None,None,False,0)); continue
        X,Y,w=best
        real=abs(abs(w)-1)<tol and abs(abs(X)-1)<tol and abs(abs(Y)-1)<tol
        m,_=G(q,X,Y,w); e=np.arange(-1,2.)
        s=lambda a,b: (m*(e**a)[:,None,None]*(e**b)[None,:,None]).sum()
        h=s(2,0)*s(0,2)-s(1,1)**2
        out.append((w,X,Y,real,h))
    return out
def word(cr):
    """real critical points sorted by angle: list of (theta, 's'/'e')"""
    L=[]
    for w,X,Y,real,h in cr:
        if real: L.append((np.angle(w)%(2*np.pi),'s' if h.real<0 else 'e'))
    return sorted(L)
TR={('N','s'):'O-',('O-','s'):'D-',('O-','e'):'G',('D-','e'):'O-',('G','e'):'O+',('O+','e'):'D+',('D+','s'):'O+',('O+','s'):'N'}
def parse(letters):
    """types of phases: phase k is the arc AFTER letter k (from letter k to k+1). returns list of all valid parses"""
    n=len(letters); res=[]
    for st in ('N','G','O-','O+','D-','D+'):
        t=st; ph=[]
        for k in range(n):
            t=TR.get((t,letters[k]))
            if t is None: break
            ph.append(t)
        else:
            if ph[-1]==st: res.append(ph)
    return res
def agm(a,b):
    for _ in range(40):
        a,b=(a+b)/2,np.sqrt(a*b)
    return a
def periods_real(q,theta,sgn=None):
    """for |w|=1 (arrays): form w*Res(dXdY/q); returns (omega_R, omega_I, D) primitive real and imaginary periods, D = sign of disc.
    det C must be 1. On ovals the form is real: per(r) = omega_R, per(v) = i omega_I."""
    w=np.exp(1j*np.asarray(theta,float)); r=quartic(q,w)
    I,J=IJ(r)
    # y^2 = r(X) ;  form dX/sqrt(r).  equivalent to dx/sqrt(4x^3-g2 x-g3), g2=I/12, g3=J/432 (I=12ae-3bd+c^2)
    g2=I/12/w**4; g3=J/432/w**6           # multiply lattice by w
    imerr=max(abs(g2.imag).max(),abs(g3.imag).max())
    g2=g2.real; g3=g3.real
    D=g2**3-27*g3**2
    oR=np.zeros_like(g2); oI=np.zeros_like(g2)
    for k in range(len(g2)):
        rt=np.roots([4,0,-g2[k],-g3[k]]); pos=(D[k]>0 if sgn is None else sgn>0)
        dd=[min(abs(rt[0]-rt[1]),abs(rt[0]-rt[2])),min(abs(rt[1]-rt[0]),abs(rt[1]-rt[2])),min(abs(rt[2]-rt[0]),abs(rt[2]-rt[1]))]
        jj=int(np.argmax(dd)); mind=min(dd)
        if not pos and mind>1e-3*dd[jj]: jj=int(np.argmin(abs(rt.imag)))
        e=rt[jj].real
        for _ in range(3):                          # polish the isolated root
            f1=12*e*e-g2[k]
            if abs(f1)>1e-9: e-=(4*e**3-g2[k]*e-g3[k])/f1
        De=abs(D[k])/(16*(3*e*e-g2[k]/4)**2); De=max(De,1e-300)      # |e_a-e_b|^2
        if pos:
            dl=np.sqrt(De)
            if e>0: e13,e12,e23=1.5*e+dl/2,1.5*e-dl/2,dl            # isolated root is e1
            else:   e13,e12,e23=-1.5*e+dl/2,dl,-1.5*e-dl/2          # isolated root is e3
            oR[k]=np.pi/agm(np.sqrt(e13),np.sqrt(e12)); oI[k]=np.pi/agm(np.sqrt(e13),np.sqrt(e23))
        else:
            a=3*e; b=np.sqrt(max(3*e*e-g2[k]/4,0)); 
            if a>0: pl=2*b+a; mi=De/pl
            else: mi=2*b-a; pl=De/mi
            oR[k]=2*np.pi/agm(2*np.sqrt(b),np.sqrt(pl)); oI[k]=2*np.pi/agm(2*np.sqrt(b),np.sqrt(mi))
    return oR,oI,D,imerr
def Wfun(q,w,n=20000):
    """W(w) = int dk/p normalised, |w|<1, by exact Y-integration"""
    X=np.exp(2j*np.pi*(np.arange(n)+.5)/n)/np.sqrt(complex(w)); P=np.array([1,w,w*w]); Q=q@P
    xs=np.stack([X**0,X,X*X]); c,b,a=(Q.T@xs)            # a Y^2+bY+c = q/1 (q = XY p)
    # int dk2/p = (1/2pi i) oint dY/Y * XY/q = X * sum residues in |Y|<|1/z|
    R=1/abs(np.sqrt(complex(w)))
    s=np.sqrt(b*b-4*a*c); y1=(-b+s)/(2*a); y2=(-b-s)/(2*a)
    v=np.where(abs(y1)<R,1/s,0)+np.where(abs(y2)<R,-1/s,0)
    return (X*v).mean()
