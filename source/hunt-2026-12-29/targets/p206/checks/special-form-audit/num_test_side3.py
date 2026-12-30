# Independent re-check of the even-d construction of Finding 1 (written from scratch, does not import the other tests).
# Symmetric kink: q even, k=2h odd, q=cos b, k=sin b on [0,kappa], b(0)=0, b(kappa)=pi/2; q=k=0 near y=1/2.
import numpy as np
g=np.array([1,0,-1,0.]); s=np.array([0,1,0,-1.]); d=np.array([1,-1,1,-1.])
def UV(q,k):
    U=np.zeros((4,q.size)); V=np.zeros((4,q.size))
    for l in range(4):
        U[l]=np.where(q==0,k,np.where(q>0,2*np.sqrt(np.clip(q*(1-q),0,None))*s[l],2*np.sqrt(np.clip(-q*(1+q),0,None))*g[l]))
        V[l]=np.where(q==0,np.sqrt(np.clip(1-k*k,0,None))*d[l],q+(1-abs(q))*d[l])
    return U,V
M=200000
y=np.linspace(0,.5,M+1)
kap=.13; w=.42                                   # kink [0,kap], free interval starts at w
q=np.zeros_like(y); k=np.zeros_like(y)
a=y<=kap; t=y[a]/kap
b=np.pi/2*t+0.9*np.sin(np.pi*t)**2*np.sin(5*np.pi*t)
q[a]=np.cos(b); k[a]=np.sin(b)
m=(y>kap)&(y<w); t=(y[m]-kap)/(w-kap)            # excursions into all four arms of the cross
kk=np.where(t<.3,np.cos(np.pi*t/.6),0.); qq=np.zeros_like(t)
z=(t>.3)&(t<.6); qq[z]=.97*np.sin(2*np.pi*(t[z]-.3)/.3)
z=(t>.6)&(t<1); kk[z]=-.8*np.sin(3*np.pi*(t[z]-.6)/.4)
q[m]=qq; k[m]=kk
U,V=UV(q,k)
U[:,a]=k[a]; V[:,a]=q[a]
f=y>=w; psi=np.pi/2*(y[f]-w)/(.5-w)
for l in range(4):
    U[l,f]=np.sin(psi)*(g[l]+s[l]); V[l,f]=np.cos(psi)*d[l]
# [1/2,1]: u_l(y)=-u_{-l-1}(1-y), v_l(y)=v_{-l-1}(1-y)
U2=np.array([-U[(-l-1)%4][::-1] for l in range(4)]); V2=np.array([V[(-l-1)%4][::-1] for l in range(4)])
print('jump at y=1/2: %.1e %.1e   gluing (S.2): %.1e' % (abs(U[:,-1]-U2[:,0]).max(),abs(V[:,-1]-V2[:,0]).max(),
      max(abs(U2[l,-1]-U[(l+1)%4,0])+abs(V2[l,-1]-V[(l+1)%4,0]) for l in range(4))))
F=np.concatenate([np.concatenate([(U[l]+1j*V[l])[:-1],(U2[l]+1j*V2[l])[:-1]]) for l in range(4)])
n=F.size; inc=np.angle(np.roll(F,-1)/F)
print('max ||F|-1| = %.1e   wind F = %.10f   largest step of arg = %.3f' % (abs(abs(F)-1).max(),inc.sum()/2/np.pi,abs(inc).max()))
print('max |F(-x)+conj F(x)| = %.1e' % abs(np.roll(F[::-1],1)+F.conj()).max())
uh=np.fft.fft(F.real)/n; vh=np.fft.fft(F.imag)/n; idx=np.arange(n)
print('max |uhat| on 2+4Z = %.1e   max |vhat| on odd n = %.1e' % (abs(uh[idx%4==2]).max(),abs(vh[idx%2==1]).max()))
G=-1j*F
print('G=-iF: max |G(-x)-conj G(x)| = %.1e   G(0) = %s   G(1/2) = %s' % (abs(np.roll(G[::-1],1)-G.conj()).max(),np.round(G[0],12),np.round(G[n//2],12)))
for dd in (2,4,6,-2,-4):
    H=G[(-(dd//2)*np.arange(n))%n]
    print('  d = %2d: wind of G(-(d/2)x) = %.8f' % (dd,np.angle(np.roll(H,-1)/H).sum()/2/np.pi))
