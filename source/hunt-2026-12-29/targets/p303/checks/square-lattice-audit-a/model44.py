"""Check of the size of Y in the model of shrink.py against (4.4): Y ~ lambda^2 eps^3 (leading order; the factor lambda^4 of dm is left out).  Prints S_ij(eps), G_ij, the leading form and Y itself."""
import mpmath as mp, sys
import shrink; from shrink import *
mp.mp.dps=30
eps,rho=mp.mpf(sys.argv[1]),mp.mpf(sys.argv[2])
vals,ang,close=runJ(eps,rho,per=48,terms=60); n=len(vals); per=n//6; print("closing error",mp.nstr(close,3))
g=[]
for X in vals:
    J0,J1,J2=X[0],X[1],X[2]; J3=3*J1+(-8+eps)/4*J0; g.append((1/J0,J1/J0,J2-J1*J1/J0,J3-J1*J2/J0,J2/J0))
idx=lambda q: (q-per//4)%n
def S(i,j):
    a=b=mp.mpc(0)
    for q in range(n):
        e=rho*mp.expj(2*mp.pi*mp.mpf(q)/per); a+=e*mp.conj(g[idx(-q)][i])*g[idx(q)][j]; b+=e*mp.conj(g[idx(per//2-q)][i])*g[idx(per//2+q)][j]
    return (a+b)/n
SS=[[S(i,j) for j in range(5)] for i in range(5)]; E=eps**3
print("S_ij/eps^3 (0,1,2,3,r):"); 
for r in SS: print("  "," ".join("%11.3e"%float(mp.re(x)/E) for x in r))
for seed in (1,2):
    a,Ph,k0=model(seed); d0i=a[1:4,1:4]**-1; gam=a[1:4,0]; bet=a[0,1:4]; xi=mp.matrix([1]+list(-d0i*gam)); emb=lambda v: mp.matrix([0]+list(v)); psi=Ph[1][1:4]; chi=Ph[2][1:4]
    nu=k0*emb(d0i*psi); eta=mp.matrix([[1]+list(-(bet*d0i))]); mu=k0*mp.matrix([[0]+list(psi.H*d0i)]); ch=k0*mp.matrix([[0]+list(chi.H*d0i)])
    ip=lambda x,y: sum(mp.conj(p)*q for p,q in zip(x,y)); h=ip(xi,nu)+mp.pi*ip(nu,nu)
    print("model",seed,"|h| = %.3f |nu| = %.3f |xi_0| = %.3f |eta'| = %.3f |mu'| = %.3f |chi^| = %.3f"%tuple(float(x) for x in (abs(h),mp.norm(nu),mp.norm(xi),nrm(eta.H),nrm(mu.H),nrm(ch.H))))
    # A_i = sum over (coefficient vector on (g_0..g_3,r)) : A_0 = g_0 xi - g_1 nu, A_1 = -g_1 xi - g_2 nu, A_2 = -r xi - g_3 nu
    Ac=[{0:(1,xi),1:(-1,nu)},{1:(-1,xi),2:(-1,nu)},{4:(-1,xi),3:(-1,nu)}]
    G0=mp.matrix(3,3)
    for i in range(3):
        for j in range(3): G0[i,j]=sum(c1*c2*ip(v1,v2)*SS[k][l] for k,(c1,v1) in Ac[i].items() for l,(c2,v2) in Ac[j].items())
    F=[eta,mu,ch]; w=(1,1,2)
    for lam in ("0.1","0.01","0.001","0.0001","0.00001","0.000001"):
        lam=mp.mpf(lam); L=mp.zeros(4,4)
        for i in range(3):
            for j in range(3): L+=lam**(w[i]+w[j])*G0[i,j]*(F[i].H*F[j])/abs(k0)**2
        y,s=Y((a,Ph,k0),lam,eps,rho,vals,ang)
        print("  lam %s  |Y|/(lam^2 eps^3) = %s   leading form: %s   |Y-leading|/|leading| = %s"%(mp.nstr(lam,3),mp.nstr(nrm(y)/lam**2/abs(E),6),mp.nstr(nrm(L)/lam**2/abs(E),6),mp.nstr(nrm(y-L)/nrm(L),4)))
