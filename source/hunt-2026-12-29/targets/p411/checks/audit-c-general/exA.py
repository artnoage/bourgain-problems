# D_j for v0 = cos2pix+0.1cos(4pix+phi)+0.02cos(6pix+pi/2), tan phi=-25, v=lam*v0, vt=-lam*v0
import mpmath as mp
from collections import defaultdict
mp.mp.dps=30
def setup(phi,a2=mp.mpf('0.1'),a3=mp.mpf('0.02')):
    u={1:mp.mpf(1)/2,-1:mp.mpf(1)/2,2:a2/2*mp.e**(1j*phi),-2:a2/2*mp.e**(-1j*phi),3:a3/2*mp.e**(1j*mp.pi/2),-3:a3/2*mp.e**(-1j*mp.pi/2)}
    return u
def moment(u,j):
    vec={0:{(0,0):mp.mpc(1)}}
    for _ in range(j):
        new={}
        for n,p in vec.items():
            for t in (-1,1):
                d=new.setdefault(n+t,defaultdict(lambda:mp.mpc(0)))
                for key,c in p.items(): d[key]+=c
            d=new.setdefault(n,defaultdict(lambda:mp.mpc(0)))
            for (k,m),c in p.items():
                for l,ul in u.items(): d[(k+l,m+l*n)]+=c*ul
        vec=new
    out=defaultdict(lambda:mp.mpc(0))
    for (k,m),c in vec[0].items():
        if k==0: out[m]+=c
    return out
for phi in (mp.atan(-25),mp.atan(-25)+mp.pi):
    u0=setup(phi)
    c3=moment({k:c for k,c in u0.items()},3)
    # int v0^3
    I3=mp.quad(lambda x:(mp.cos(2*mp.pi*x)+mp.mpf('0.1')*mp.cos(4*mp.pi*x+phi)+mp.mpf('0.02')*mp.cos(6*mp.pi*x+mp.pi/2))**3,mp.linspace(0,1,9))
    print('phi',mp.nstr(phi,8),'int v0^3 =',mp.nstr(I3,5),' M3-6*int v0:',mp.nstr(sum(c3.values()),5))
    # check of g, critical points
    xs=[mp.mpf(i)/4000 for i in range(4001)]
    vp=lambda x:-2*mp.pi*mp.sin(2*mp.pi*x)-mp.mpf('0.4')*mp.pi*mp.sin(4*mp.pi*x+phi)-mp.mpf('0.12')*mp.pi*mp.sin(6*mp.pi*x+mp.pi/2)
    s=[mp.sign(vp(x)) for x in xs]; print(' sign changes of v0\':',sum(1 for i in range(4000) if s[i]*s[i+1]<0))
    for lam in (10,):
        u={k:lam*c for k,c in u0.items()}
        for j in (3,5,7):
            M=moment(u,j)
            D=lambda w:2*mp.re(sum(c*mp.e**(2j*mp.pi*m*w) for m,c in M.items()))
            vals=[D(mp.mpf(i)/200) for i in range(200)]
            z=[i for i in range(200) if vals[i]*vals[(i+1)%200]<0]
            print(' lam',lam,'j',j,'max|D_j|',mp.nstr(max(abs(x) for x in vals),6),'sign changes on [0,1):',len(z),[mp.nstr(mp.findroot(D,(mp.mpf(i)/200,mp.mpf(i+1)/200),solver='anderson'),12) for i in z][:12])
