"""Y of a real coin near a symmetric A3^- point, computed from M (no use of (4.3),(4.4)); test of (4.1)"""
import sys, time, pickle
from realcoin import *
from cusp import coeff
def dft_taylor(vals,r,deg):
    """vals at r e^{2 pi i l/L}: Taylor coefficients c_0..c_deg and size of the 'negative' part"""
    L=len(vals); out=[]; e=lambda l,j: mp.expjpi(-mp.mpf((2*l+1)*j)/L)      # nodes r exp(i pi (2l+1)/L)
    for j in range(deg+1): out.append(sum((vals[l]*e(l,j) for l in range(1,L)),vals[0]*e(0,j))/(L*mp.mpf(r)**j))
    neg=sum((vals[l]*e(l,-3) for l in range(1,L)),vals[0]*e(0,-3))/L
    return out,neg
def nrm(A): return max(abs(A[i,j]) for i in range(A.rows) for j in range(A.cols))
class RC(Coin):
    def prepare(s,L=48,m=34,Nc=110):
        t=time.time(); r=s.rs
        s.cj=[[coeff(j,k) for k in range(40)] for j in (0,1)]
        th=[mp.pi*(2*l+1)/L for l in range(L)]; eqs=[s.periods(ac(r*mp.expj(x)),N=Nc) for x in th]
        # sign fixing: choose sign pattern of the first node by holomorphy of a below; continuity of b along the circle afterwards
        cand={}
        for sg in (1,-1):
            B=[]; prev=None
            for q,e in enumerate(eqs):
                opt=[]
                for s0 in (1,-1):
                    for s1 in ((sg,) if q==0 else (1,-1)):
                        (b0,b1)=s.solve_b(e,s0*s1); b0=mat(b0)*s0; b1=mat(b1)*s0; opt.append((b0,b1))
                if q==0: prev=opt[0]
                else: prev=min(opt,key=lambda w:nrm(w[0]-prev[0])+s.lam*nrm(w[1]-prev[1]))
                B.append(prev)
            c0,n0=dft_taylor([b[0] for b in B],r,(2*L)//3); c1,n1=dft_taylor([b[1] for b in B],r,(2*L)//3); cand[sg]=(c0,c1,nrm(n0)/nrm(c0[0]),nrm(n1)/nrm(c1[0]))
        sg=min(cand,key=lambda q:cand[q][2]); s.b0c,s.b1c=cand[sg][0],cand[sg][1]
        print("  b0,b1 holomorphic: size of negative Fourier part",mp.nstr(cand[sg][2],3),mp.nstr(cand[sg][3],3)," (other sign:",mp.nstr(cand[-sg][2],3),") ; tail",mp.nstr(nrm(s.b0c[-1])*r**((2*L)//3)/nrm(s.b0c[0]),3),"time",round(time.time()-t),flush=True)
        s.m=m; thm=[mp.pi*(j+mp.mpf(1)/2)/m for j in range(m)]; pts=[r*mp.expj(x) for x in thm]; Ms=[mat(s.M(ac(x))) for x in pts]; s.Ms=Ms
        best=None
        V=mp.matrix(m,m)
        for i in range(m):
            for j in range(m): V[i,j]=(pts[i]/r)**j
        for ov in (1,-1):
            A=[Ms[i]-ov*s.sing(r,thm[i]) for i in range(m)]
            sol=[[mp.lu_solve(V,mp.matrix([A[i][p,q] for i in range(m)])) for q in range(4)] for p in range(4)]
            ac_=[mp.matrix([[sol[p][q][j] for q in range(4)] for p in range(4)]) for j in range(m)]
            tail=nrm(ac_[-1])/nrm(ac_[0])
            if best is None or tail<best[0]: best=(tail,ov,ac_)
        s.a_c=[best[2][j]/r**j for j in range(m)]
        if best[1]<0: s.b0c=[-x for x in s.b0c]; s.b1c=[-x for x in s.b1c]
        print("  a: last coefficient/first",mp.nstr(best[0],3),"time",round(time.time()-t),flush=True)
        # independent points
        err=0
        for rr,tt in ((0.5,1.1),(0.9,2.4),(0.25,0.4),(1.0,0.77)):
            R=r*mp.mpf(rr); X=mat(s.M(ac(R*mp.expj(mp.mpf(tt))))); Y=s.cont(R,mp.mpf(tt)); err=max(err,nrm(X-Y)/nrm(X))
        print("  TEST of (4.1) at 4 other points: relative error",mp.nstr(err,3),flush=True); s.err41=err
    def J(s,R,th):
        x=s.d*mp.mpf(R)**(-mp.mpf(2)/3)*mp.expj(-2*th/3); o=[]
        for j in (0,1): o.append(mp.mpf(R)**(mp.mpf(2*j-1)/6)*mp.expj(th*(2*j-1)/6)*mp.polyval(s.cj[j][::-1],x))
        return o
    def poly(s,c,sig):
        X=mp.zeros(4,4)
        for q in c[::-1]: X=X*sig+q
        return X
    def sing(s,R,th):
        J0,J1=s.J(R,th); sig=R*mp.expj(th); return s.poly(s.b0c,sig)*J0+s.poly(s.b1c,sig)*J1
    def cont(s,R,th): return s.poly(s.a_c,R*mp.expj(th))+s.sing(R,th)
    def Yop(s,K=192,fac=1):
        """coefficient of |sigma|^{-1} (sigma=s-s_mid) in N^*N, both sides"""
        r=s.rs*mp.mpf(fac); st=12*mp.pi/K; cache={}
        # all angles needed: +-phi, pi+-phi, phi=q st ; take K multiple of 12 => pi = K/12 steps
        assert K%12==0; k0=K//12
        def Nq(q):
            q%=K
            if q not in cache: cache[q]=s.cont(r,q*st)**-1
            return cache[q]
        Fp=mp.zeros(4,4); Fm=mp.zeros(4,4); dm=min(abs(mp.det(s.cont(r,q*st))) for q in range(0,K,4))
        for q in range(K):
            e=r*mp.expj(q*st); Fp+=e*(Nq(-q).H*Nq(q)); Fm+=e*(Nq(k0-q).H*Nq(k0+q))
        return Fp/K,Fm/K,dm
if __name__=="__main__":
    h=mp.mpf(sys.argv[1]); g=mp.mpf(sys.argv[2])
    K=RC(h,g,rho=mp.mpf(sys.argv[3]) if len(sys.argv)>3 else mp.mpf('0.1'),n=120); K.prepare()
    for KK,fac in ((216,1),(264,mp.mpf('0.8'))):
        Fp,Fm,dm=K.Yop(KK,fac); Y=Fp+Fm; print("  K",KK,"fac",mp.nstr(fac,2),"|F+|",mp.nstr(nrm(Fp),5),"|F-|",mp.nstr(nrm(Fm),5),"|Y|",mp.nstr(nrm(Y),12),"|Y-Y*|",mp.nstr(nrm(Y-Y.H),3),"min|det M| on the circle",mp.nstr(dm,4),flush=True)
        ev=mp.eigh((Y+Y.H)/2,eigvals_only=True); ev=sorted(ev,key=lambda x:-abs(x)); print("   eigenvalues of Y:",[mp.nstr(x,12) for x in ev],flush=True)
    L=lambda A:[[(mp.nstr(A[i,j].real,60),mp.nstr(A[i,j].imag,60)) for j in range(4)] for i in range(4)]
    pickle.dump((L(K.C),mp.nstr(K.lam,60),mp.nstr(K.eps,60),mp.nstr(K.d,60),L(Y),[L(x) for x in K.b0c[:4]],[L(x) for x in K.b1c[:4]],[L(x) for x in K.a_c[:4]]),open("rc_%s_%s.pkl"%(sys.argv[1],sys.argv[2]),"wb"))
