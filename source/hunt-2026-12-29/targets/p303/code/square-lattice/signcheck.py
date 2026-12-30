"""Test only: Lemma 7.1 of the note for random coins (argument: their number). U = w W on the circle: Re U = 0 on exactly two arcs (N-phases), Im U = 0 on exactly two arcs (G-phases), alternating; signs constant in between; extrema of Im I, Re I there.
Output: signs P of Re U and P' of -Im U around the circle (0 = phase), values of Im I on the N-phases and of Re I on the G-phases, compared with the extrema.
(The grid has steps of 0.5 degrees; a shorter phase is not seen. This happens for one N-phase of coin 2.)"""
import numpy as np, sys
def haar(n,rng):
    A=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); Q,R=np.linalg.qr(A); d=np.diag(R); return Q*(d/abs(d))
def W(C,z,n=20000):
    x=np.exp(2j*np.pi*(np.arange(n)+.5)/n)
    def pol(y): # det(1-zDC) at arrays x, scalar y
        D=np.stack([z*x,z/x,np.full(n,z*y),np.full(n,z/y)],1); return np.linalg.det(np.eye(4)-D[:,:,None]*C)
    p1,pm,pi_,=pol(1),pol(-1),pol(1j)
    B=(p1+pm)/2; S=(p1-pm)/2; T=(pi_-B)/1j   # A+Cc=S, A-Cc=T
    A=(S+T)/2; Cc=(S-T)/2; q=np.sqrt(B*B-4*A*Cc+0j); y1=(-B+q)/(2*A); y2=(-B-q)/(2*A); yin=np.where(abs(y1)<abs(y2),y1,y2)
    return (1/(B+2*A*yin)).mean()
for seed in range(int(sys.argv[1])):
    rng=np.random.default_rng([77,seed]); C=haar(4,rng); C=C/np.linalg.det(C)**.25
    M=720; th=2*np.pi*(np.arange(M)+.5)/M; r=.9998
    U=np.array([ (r*np.exp(1j*t))**2*W(C,r*np.exp(1j*t)) for t in th/2]); 
    P,Q=U.real,-U.imag; s=lambda f,e:np.where(abs(f)<e,0,np.sign(f)).astype(int); e=.012
    a=s(P,e); b=s(Q,e)
    def word(v):
        o=[v[0]]; [o.append(x) for x in v if x!=o[-1]]; 
        if len(o)>1 and o[0]==o[-1]: o.pop()
        return [int(x) for x in o]
    I=np.cumsum(1j*U)*2*np.pi/M; I-=I.mean(); z=lambda v,f:[round(float(x),3) for x in sorted(set(np.round(f[v==0],2)))]
    print("coin",seed,"P",word(a),"P'",word(b),"| Im I: maximum %.2f minimum %.2f, on N:"%(I.imag.max(),I.imag.min()),z(a,I.imag)[:1]+z(a,I.imag)[-1:],"| Re I: maximum %.2f minimum %.2f, on G:"%(I.real.max(),I.real.min()),z(b,I.real)[:1]+z(b,I.real)[-1:],"| mean of U: %.1e"%abs(U.mean()))
