"""Coins near the type IV coin C0 of type4unfold.py on the stratum b_j=0 (the two real saddles near the triple point have the same level).
C = C0 exp(i(mu*Hm + mu^2(c1*H1+c2*H2))), Hm without linear term at the triple point (d lambda = 0), H1,H2 dual to d lambda.  For fixed mu the plane (c1,c2) is the plane lambda/m^2 of the local model."""
from type4unfold import *
from scipy.optimize import brentq
rng=np.random.default_rng(5)
def vec(k):
    D=np.exp(1j*np.array([k[0],-k[0],k[1],-k[1]])); w,v=np.linalg.eig(D[:,None]*C0); i=np.argmin(np.abs(w-1)); u=v[:,i]; u=u/np.linalg.norm(u); return u*np.exp(-1j*np.angle(np.vdot(phi,u)))
h=1e-5; d=[(vec(np.eye(2)[j]*h)-vec(-np.eye(2)[j]*h))/(2*h) for j in (0,1)]; f=vec(np.zeros(2))
herm=[]
for i in range(4):
    for j in range(i,4):
        A=np.zeros((4,4),complex); A[i,j]=A[j,i]=1; herm.append(A)
        if i<j: A=np.zeros((4,4),complex); A[i,j]=1j; A[j,i]=-1j; herm.append(A)
L=np.array([[2*np.vdot(dj,A@f).real for A in herm] for dj in d]); P=np.linalg.pinv(L)
H1,H2=[sum(c*A for c,A in zip(P[:,j],herm)) for j in (0,1)]
g=rng.normal(size=16); g=g-P@(L@g); Hm=sum(c*A for c,A in zip(g,herm)); Hm=Hm/np.linalg.norm(Hm)
def coin(mu,c1,c2): return C0@expm(1j*(mu*Hm+mu*mu*(c1*H1+c2*H2)))
def state(C,R,seed=0,ntry=40):
    for k in range(8):                      # repeat until all four critical points are found
        S=crit(C,R,np.random.default_rng(seed+k),ntry*(k+1))
        if len(S)>=4: break
    re=[s for s in S if np.abs(s[0].imag).max()<1e-8*1]; nr=[s for s in S if np.abs(s[0].imag).max()>=1e-8]; return re,nr
def data(mu,c1,c2,ntry=30):
    """(number of real critical points, level difference of the two real saddles / mu^3, Im level of the pair / mu^3, |Im k| of the pair / mu)"""
    re,nr=state(coin(mu,c1,c2),mu,0,ntry)
    if len(re)==4: return 4,None,0.,0.
    if len(re)!=2 or len(nr)!=2: return None
    re=sorted(re,key=lambda s:(s[0][0]*0.77+s[0][1]*0.41).real); n=max(nr,key=lambda s:s[0][2].imag)
    return 2,(re[1][0][2]-re[0][0][2]).real/mu**3,n[0][2].imag/mu**3,np.abs(n[0][:2].imag).max()/mu
if __name__=="__main__":
    mu=float(sys.argv[1]) if len(sys.argv)>1 else 0.02; cen=np.array([-0.012,0.036])
    print("mu =",mu,"; number of real critical points near the triple point on the grid (c1,c2) in [-0.12,0.12]^2 (4 = inside the deltoid)")
    for c2 in np.linspace(.12,-.12,17): print("   "+" ".join(str(len(state(coin(mu,c1,c2),mu,0,25)[0])) for c1 in np.linspace(-.12,.12,17)))
    for rho in (0.2,1.0):
        A=np.linspace(0,2*np.pi,73); D=[data(mu,*(cen+rho*np.array([np.cos(t),np.sin(t)]))) for t in A]; zb=[]; zp=[]
        for i in range(72):
            if D[i] and D[i+1] and D[i][0]==2==D[i+1][0]:
                u,v=D[i][1],D[i+1][1]
                if u*v<0 and abs(u-v)<.5*max(abs(d[1]) for d in D if d): zb.append(A[i]+(A[i+1]-A[i])*u/(u-v))
                if i and D[i-1] and D[i][2]<D[i-1][2] and D[i][2]<D[i+1][2]: zp.append((round(np.degrees(A[i])),float("%.2g"%D[i][2])))
        print("circle of radius",rho,": b_j=0 at the angles",[round(np.degrees(t)) for t in zb],"; minima of |Im level of the pair| at (angle, value/mu^3)",zp)
    # follow the three rays b=0 inwards
    for t0 in zb:
        print("ray b_j=0 from the angle %d:"%round(np.degrees(t0))); t=t0
        for rho in (1.0,.7,.5,.35,.25,.18,.14,.11,.09,.08,.07,.06,.05,.045,.04,.035,.03,.025,.02):
            F=lambda a:(lambda d:np.nan if d is None or d[0]!=2 else d[1])(data(mu,*(cen+rho*np.array([np.cos(a),np.sin(a)]))))
            w=0.15; g=np.linspace(t-w,t+w,13); v=[F(a) for a in g]; z=[i for i in range(12) if v[i]*v[i+1]<0]
            if not z: print("    rho %.3f: no zero with a non-real pair (all four critical points real)"%rho); break
            i=min(z,key=lambda i:abs(g[i]-t)); t=brentq(F,g[i],g[i+1],xtol=1e-7); d=data(mu,*(cen+rho*np.array([np.cos(t),np.sin(t)])))
            print("    rho %.3f angle %.1f  b/mu^3 %.1e  |Im level of the pair|/mu^3 %.4f  |Im k|/mu %.3f"%(rho,np.degrees(t),d[1],d[2],d[3]))
