"""P2: signs and identities of Steps 1,3,4 of Proposition 4.1 in the finite-gap model (frequency p/q,
N = equilibrium measure of Sigma_q, cap = lam)."""
import numpy as np
from one_particle import dual_bands
class Model:
    def __init__(s,lam,p,q):
        s.lam,s.p,s.q=lam,p,q
        B=dual_bands(lam,p,q); s.B=B
        mu=1/lam
        # D(z)-2 lam^q = prod (z-e_j) over the edges with D=+2 lam^q ; edges alternate from the top: top edge has D=+2lam^q
        ed=B.reshape(-1)[::-1]          # descending: b_q,a_q,b_{q-1},a_{q-1},...
        plus=[ed[0]]; 
        # D = +2: b_q ; D=-2: a_q,b_{q-1}; D=+2: a_{q-1},b_{q-2}; ...
        i=1; sign=-1
        minus=[]
        while i<2*q:
            grp=ed[i:i+2]
            (minus if sign<0 else plus).extend(grp); sign=-sign; i+=2
        s.plus=np.array(plus); s.minus=np.array(minus)
        assert len(s.plus)==q and len(s.minus)==q
    def D(s,z): return np.prod(z-s.plus)+2*s.lam**s.q
    def Sq(s,z):
        z=complex(z)
        return np.prod(np.sqrt(z-s.B[:,0])*np.sqrt(z-s.B[:,1]))
    def N(s,x):
        """integrated density of states at real x"""
        q=s.q; j=np.searchsorted(s.B[:,0],x,side='right')-1
        if j<0: return 0.0
        if x>=s.B[j,1]: return (j+1)/q
        c=np.clip(s.D(x)/(2*s.lam**q),-1,1); phi=np.arccos(c)/np.pi   # from D=+2 : 0  to D=-2 : 1
        up=((q-1-j)%2==0)     # band j increasing in D?
        f=(1-phi) if up else phi
        return (j+f)/q
    def w(s,z):
        """w(z), Im z>=0 (use z=x+0j for boundary values from above)"""
        z=complex(z); q=s.q
        S=s.Sq(z if z.imag>0 else complex(z.real,1e-300))
        val=np.log((s.D(z)+S)/2)/q
        # branch: Im w in [0,pi]; w = val + 2 pi i k/q ; use numerical quadrature to choose k
        K=400; ph=(np.arange(K)+.5)/K
        if z.imag>1e-3:
            nodes=s.nodes(K); app=np.mean(np.log(z-nodes))
        else:
            app=complex(val.real,np.pi*(1-s.N(z.real)))
        k=np.round((app-val).imag*q/(2*np.pi))
        return val+2j*np.pi*k/q
    def nodes(s,K):
        if hasattr(s,'_n') and s._nK==K: return s._n
        out=[]
        for j in range(s.q):
            a,b=s.B[j]
            ts=np.cos((np.arange(K)+.5)*np.pi/K)*2*s.lam**s.q
            lo=np.full(K,a); hi=np.full(K,b)
            up=s.D(b)>s.D(a)
            for _ in range(60):
                m=(lo+hi)/2; dm=np.array([s.D(t) for t in m])
                g=(dm<ts) if up else (dm>ts)
                lo=np.where(g,m,lo); hi=np.where(g,hi,m)
            out.append((lo+hi)/2)
        s._n=np.concatenate(out); s._nK=K; return s._n
if __name__=="__main__":
    p,q=8,13
    A=Model(1.5,p,q); T=Model(2.0,p,q)
    print("Thouless/L=log lam on Sigma_q: ",[round(A.w(complex((a+b)/2,0)).real-np.log(1.5),12) for a,b in A.B[:4]])
    print("Im w = pi(1-N):",max(abs(A.w(complex(x,0)).imag-np.pi*(1-A.N(x))) for x in np.linspace(-4.9,4.9,400)))
    z=0.3+0.8j; print("closed form vs quadrature:",abs(A.w(z)-np.mean(np.log(z-A.nodes(400)))))
    rng=np.random.default_rng(0)
    E,mu,beta=0.7,-0.6,0.3
    n1,n2=5/13,8/13
    w=A.w; w2=lambda z: np.conj(T.w(E-np.conj(complex(z))))
    ll,lt=np.log(1.5),np.log(2.0)
    G=lambda z: w2(z)+mu*w(z)-(lt+mu*ll-1j*np.pi*(1-beta)+1j*np.pi*mu)
    v=lambda z: w(z)-ll-1j*np.pi*(1-n1)
    v2=lambda z: w2(z)-lt+1j*np.pi*(1-n2)
    cp=1j*np.pi*(n2-beta-mu*n1)
    refl=lambda f: (lambda z: f(z) if z.imag>=0 else -np.conj(f(np.conj(z))))
    e=[0]*8
    for _ in range(300):
        z=complex(rng.uniform(-5,5),rng.uniform(0.01,3))
        e[0]=max(e[0],abs(G(z)-(v2(z)+mu*v(z)+cp)))
        a,b=v2(z),mu*v(z)
        P=np.prod([s*a+t*b+cp for s in (1,-1) for t in (1,-1)])
        e[1]=max(e[1],abs(P-(cp**4-2*cp**2*(a*a+b*b)+(a*a-b*b)**2)))
        x=rng.uniform(-5,5); X=complex(x,0)
        l=A.w(X).real-ll; lt_=T.w(complex(E-x,0)).real-lt
        # (Re G, Im G)
        e[2]=max(e[2],abs(G(X)-(lt_+mu*l+1j*np.pi*(T.N(E-x)-beta-mu*A.N(x)))))
        # jump of v^2, v2^2
        vb=-np.conj(v(X)); e[3]=max(e[3],abs(v(X)**2-vb**2-4j*np.pi*(n1-A.N(x))*l))
        v2b=-np.conj(v2(X)); e[4]=max(e[4],abs(v2(X)**2-v2b**2-4j*np.pi*(T.N(E-x)-n2)*lt_))
    print("G=v2+mu v+c':",e[0]," Pi identity:",e[1]," boundary values of G:",e[2]," jump v^2:",e[3]," jump v2^2:",e[4])
    # Step 4: V holomorphic in a disc after subtraction of the Cauchy integrals of ALL gaps except G' (label n1):
    j0=4 # gap between band 4 and 5 (0-based) has N=5/13
    from numpy.polynomial.legendre import leggauss
    gx,gw=leggauss(400)
    def g(z):
        s=0
        for j in range(q-1):
            if j==j0: continue
            a,b=A.B[j,1],A.B[j+1,0]
            # substitution x=(a+b)/2+(b-a)/2 sin(t) kills the sqrt endpoints
            t=gx*np.pi/2; xs=(a+b)/2+(b-a)/2*np.sin(t); jac=(b-a)/2*np.cos(t)*np.pi/2*gw
            js=np.array([4j*np.pi*(n1-(j+1)/q)*(A.w(complex(x,0)).real-ll) for x in xs])
            s+=np.sum(js/(xs-z)*jac)/(2j*np.pi)
        return s
    V=lambda z: refl(v)(z)**2-g(z)
    # Cauchy test: contour integral of V over a circle crossing the axis, centre in G', and value at centre by mean value
    cen=(A.B[j0,1]+A.B[j0+1,0])/2
    for rad in (0.3,0.8,1.5):
        th=(np.arange(400)+.5)*2*np.pi/400
        pts=cen+rad*np.exp(1j*th)
        vals=np.array([V(z) for z in pts])
        c=cen+0.05j
        cau=np.mean(vals*(pts-cen)/(pts-c))
        print("rad",rad,"contour integral of V:",abs(np.mean(vals*np.exp(1j*th))*rad)," Cauchy formula defect:",abs(cau-V(c)),"  same for v^2 without subtraction:",abs(np.mean(np.array([refl(v)(z)**2 for z in pts])*(pts-cen)/(pts-c))-refl(v)(c)**2))
