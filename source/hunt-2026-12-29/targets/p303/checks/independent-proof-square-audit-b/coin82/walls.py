"""critical values omega +- 2 t^{3/2} near the fold for C(tau): Newton on det(1-e^{is}D(k)C)=0, d/dk1=d/dk2=0"""
import mpmath as mp
from drv import coin_tau, Gam
import localdata as ld
U,E=ld.U,ld.E
def dEtau_series():
    """series (xi,eta) of dE/dtau = -<v,A v>/|u|^2, v=C u, exp(i tau A)=rotation, A=[[0,i],[-i,0]]; <v,Av> = 2 Re(conj(v2) i v3), block N,S"""
    v={k:ld.C0*x for k,x in U.items()}
    cp=lambda m: {k:x[m] for k,x in v.items()}; cj=lambda f: {k:mp.conj(c) for k,c in f.items()}
    num=ld.tscal(ld.tmul(cj(cp(2)),cp(3)),mp.mpc(0,1)); num={k:-2*mp.re(c) for k,c in num.items()}
    den={}
    for m in range(4):
        cm={k:x[m] for k,x in U.items()}; den=ld.tadd(den,ld.tmul(cj(cm),cm))
    den={k:mp.re(c) for k,c in den.items()}
    return ld.tmul(num,ld.tpow(den,mp.mpf(-1)))
dEt=dEtau_series()
q3=ld.q3
c1=-(mp.mpf(1)/3)*q3**(-mp.mpf(1)/3)*dEt[(1,0)]     # dt/dtau at tau=0
def pcoeffs(C):
    """det(1-zDC)=sum_S (-z)^|S| det C[S,S] w1^i w2^j ; list of (n,i,j,coef)"""
    L=[]
    for S in range(16):
        idx=[m for m in range(4) if S>>m&1]; n=len(idx)
        i=(S&1)-((S>>1)&1); j=((S>>2)&1)-((S>>3)&1)
        d=mp.mpf(1) if n==0 else mp.det(mp.matrix([[C[r,c] for c in idx] for r in idx]))
        L.append((n,i,j,(-1)**n*d))
    return L
def crit(tau):
    C=coin_tau(tau); L=pcoeffs(C); I=mp.mpc(0,1)
    def F(v):
        k1,k2,s=v; f=[mp.mpc(0)]*3; J=[[mp.mpc(0)]*3 for _ in range(3)]
        for n,i,j,c in L:
            e=c*mp.exp(I*(i*k1+j*k2+n*s)); 
            f[0]+=e; f[1]+=i*e; f[2]+=j*e
            for a,g in enumerate((1,i,j)):
                J[a][0]+=g*I*i*e; J[a][1]+=g*I*j*e; J[a][2]+=g*I*n*e
        return mp.matrix(f),mp.matrix(J)
    t0=c1*mp.mpf(tau); out=[]
    for sg in (1,-1):
        xc=sg*mp.sqrt(mp.mpc(t0)); xi=xc/q3**(mp.mpf(1)/3)
        ex,en=ld.e,ld.n
        # eta: dE/deta=0 to first order: eta = -(dEt_eta tau)/(2 E02)
        eta=-dEt[(0,1)]*tau/(2*E[(0,2)])-E[(2,1)]*xi**2/(2*E[(0,2)])
        s0=dEt[(0,0)]*tau+xc**3-3*t0*xc
        v=mp.matrix([xi*ex[0]+eta*en[0],xi*ex[1]+eta*en[1],s0])
        for it in range(60):
            f,J=F(v); d=mp.lu_solve(J,f); v=v-d
            if mp.norm(d)<mp.mpf(10)**(-mp.mp.dps+25): break
        f,J=F(v); d=mp.lu_solve(J,f); v=v-d
        out.append(v)
    sp,sm=out[0][2],out[1][2]     # x=+sqrt t -> value omega-2t^{3/2} ; x=-sqrt t -> omega+2 t^{3/2}
    om=(sp+sm)/2; D2=(sp-sm)**2/16
    if abs(mp.im(D2))>abs(D2)*mp.mpf(10)**-20: raise RuntimeError("complex t")
    D2=mp.re(D2); t=mp.sign(D2)*mp.cbrt(abs(D2)); 
    return dict(tau=mp.mpf(tau),t=t,om=mp.re(om),s_lo=sp,s_hi=sm,C=C,pts=out)
if __name__=="__main__":
    mp.mp.dps=160
    print("c1 = dt/dtau =",mp.nstr(c1,20)," d omega/d tau =",mp.nstr(dEt[(0,0)],12))
    for tau in ('1e-4','1e-6','-1e-4','-1e-6'):
        c=crit(mp.mpf(tau)); print(tau," t =",mp.nstr(c['t'],15)," t/tau =",mp.nstr(c['t']/c['tau'],15)," omega =",mp.nstr(c['om'],12)," s_hi =",mp.nstr(c['s_hi'],12)," s_lo =",mp.nstr(c['s_lo'],12))
