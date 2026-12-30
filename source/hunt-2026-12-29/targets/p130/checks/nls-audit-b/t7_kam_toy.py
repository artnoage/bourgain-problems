# Toy run of the iteration of Section 4.5 EXACTLY as described (decision, F, phi_F^1, rescaling, frequency update, Psi_n),
# two modes, one parameter value, numbers m_n as in 4.3 with a small m_0. One term (l=(1,-2)) is resonant at step 0
# and removable later. Check: the limit map is a torus of H_0, linear flow with omega, exactness (e).
exec(open('t2_norms.py').read().split("bad=0; T=0")[0])
import sys
mp.mp.dps=130
N=2; I=[mp.mpf(1),mp.mpf(1)/50]
S=Sys(N,I,[mp.mpf(1)]*N,[mp.mpf(1)]*N)
CUT=mp.mpf(2)**(-330); DEG=5
def cln(F): return {k:v for k,v in F.items() if abs(v)>CUT and sum(k[1])<=DEG}
def scal(A,c): return {k:v*c for k,v in A.items()}
def adF(G,F): return cln(S.pb(G,F))      # ad_F G={G,F}
def lie(G,F,Q=9):                       # G o phi_F^1
    tot=dict(G); t=G
    for q in range(1,Q):
        t=scal(adF(t,F),mp.mpf(1)/q); 
        if not t: break
        tot=add(tot,t)
    return cln(tot)
def lie_int(Y,F,Q=9):                   # int_0^1 (Y o phi^t - Y) dt
    tot={}; t=Y
    for q in range(1,Q):
        t=scal(adF(t,F),mp.mpf(1)/q)
        if not t: break
        tot=add(tot,t,mp.mpf(1)/(q+1))
    return tot
def cosm(l,m,c,ph=0.3):
    l=tuple(l); m=tuple(m); z=mp.e**(mp.mpc(0,ph))*c/2
    return {(l,m):z,(tuple(-x for x in l),m):mp.conj(z)}
def tot(*T):
    R={}
    for t in T: R=add(R,t)
    return R
m0=12; ms=[m0]
for n in range(12): ms.append(-((-5*ms[-1])//4))
e=mp.mpf(2)**(-5*m0)
om=[mp.sqrt(2)+mp.mpf(2)**(-18), mp.sqrt(2)/2]           # l=(1,-2): l.omega=2^-18
R0=tot(cosm((1,0),(0,0),e*I[0]),cosm((1,-1),(0,0),e*I[1]),cosm((0,1),(0,1),e*I[1],1.1),cosm((1,-2),(0,0),e*mp.mpf(2)**(-25)*I[1],.7),
       cosm((1,-1),(1,0),e*I[0]),{((0,0),(1,0)):e*I[0]*mp.mpf('.7'),((0,0),(0,1)):-e*I[1]*mp.mpf('.4')},cosm((2,-1),(0,1),e*I[1],.2))
q=mp.mpf(2)**(-4*m0)
Q0=tot({((0,0),(2,0)):q*I[0],((0,0),(1,1)):-q*I[1]*mp.mpf('.6'),((0,0),(0,2)):q*I[1]*mp.mpf('.8')},cosm((1,-2),(1,1),q*I[1],.9),cosm((1,0),(0,2),q*I[1],.4),cosm((1,-1),(0,3),q*I[1],.4))
z2=(0,0)
def unit(k): return tuple(1 if j==k else 0 for j in range(N))
def H_of(om,R,Q): return tot({(z2,unit(j)):om[j]*I[j] for j in range(N)},R,Q)
H0=H_of(om,R0,Q0)
R,Qn,w=R0,Q0,list(om)
A=[{} for _ in range(N)]; B=[{} for _ in range(N)]; P=mp.mpf(1)
hist=[]
for n in range(6):
    chi=mp.mpf(2)**(-mp.mpf('.99')*ms[n+1]); rho=mp.mpf(2)**(-5*(ms[n+1]-ms[n]))
    Z={};X={};Y={}
    for (l,m),v in R.items():
        d=sum(l[j]*w[j] for j in range(N))
        if l==z2: Z[(l,m)]=v
        elif abs(d)<chi: X[(l,m)]=v
        else: Y[(l,m)]=v
    F={(l,m):v/mp.mpc(0,sum(l[j]*w[j] for j in range(N))) for (l,m),v in Y.items()}
    r1=max([abs(v) for v in R.values()]+[0]); 
    H=H_of(w,R,Qn); Hphi=lie(H,F)
    # formula for E
    RQ=add(R,Qn); E=add(add(lie(RQ,F),RQ,-1),lie_int(Y,F),-1)
    rhs=tot(H_of(w,{},{}),Z,X,Qn,E)
    dif=max([abs(v) for v in cln(add(Hphi,rhs,-1)).values()]+[mp.mpf(0)])
    # new frequencies and rescaling
    eta=[Z.get((z2,unit(j)),mp.mpf(0))/I[j] for j in range(N)]
    Hs={(l,m):v*rho**(sum(m)-1) for (l,m),v in Hphi.items()}
    wnew=[w[j]+mp.re(eta[j]) for j in range(N)]
    # Psi_{n+1}
    a=[];b=[]
    for k in range(N):
        fk={x:y/I[k] for x,y in S.dy(F,k).items()}; hk={x:-y/I[k] for x,y in S.dth(F,k).items()}
        def pr(g):     # sum_{q>=1} ad^{q-1} g/q!
            t=g; T=dict(g)
            for q_ in range(2,9):
                t=scal(adF(t,F),mp.mpf(1)/q_)
                if not t: break
                T=add(T,t)
            return T
        a.append(pr(fk)); b.append(pr(hk))
    D=lambda G:{(l,m):v*rho**sum(m) for (l,m),v in G.items()}
    A=[cln(D(add(a[k],lie(A[k],F)))) for k in range(N)]
    B=[cln(D(add(scal(b[k],P),lie(B[k],F)))) for k in range(N)]
    P*=rho; w=wnew
    # split
    R={};Qn={}
    for (l,m),v in Hs.items():
        dg=sum(m)
        if l==z2 and dg==0: continue
        if dg<=1:
            if l==z2: v=v-w[m.index(1)]*I[m.index(1)]
            R[(l,m)]=v
        else: Qn[(l,m)]=v
    R=cln(R);Qn=cln(Qn)
    rmax=max([abs(v) for v in R.values()]+[mp.mpf(2)**(-400)])
    hist.append((n,ms[n],[l for (l,m) in X],mp.nstr(mp.log(r1,2),6),mp.nstr(mp.log(dif+mp.mpf(2)**(-500),2),6),mp.nstr(mp.log(rmax,2),6)))
    print("step",n,"m_n",ms[n],"postponed",sorted(set(l for (l,m) in X)),"log2|R_n|",mp.nstr(mp.log(r1,2),6),"log2|H o phi-(N+Z+X+Q+E)|",mp.nstr(mp.log(dif+mp.mpf(2)**(-500),2),6),"log2|R_{n+1}|",mp.nstr(mp.log(rmax,2),6))
# torus
def ev(G,th,y):
    return mp.fsum([v*mp.e**(mp.mpc(0,sum(l[j]*th[j] for j in range(N))))*mp.fprod([y[j]**m[j] for j in range(N) if m[j]>0]) for (l,m),v in G.items()])
A0=[{k:v for k,v in A[j].items() if sum(k[1])==0} for j in range(N)]; B0=[{k:v for k,v in B[j].items() if sum(k[1])==0} for j in range(N)]
def dom(G): return {(l,m):v*mp.mpc(0,sum(l[j]*w[j] for j in range(N))) for (l,m),v in G.items()}
worst=mp.mpf(0)
for t in range(5):
    th=[mp.mpf(random.uniform(0,6.28)) for _ in range(N)]
    K=[th[j]+mp.re(ev(A0[j],th,[0]*N)) for j in range(N)]; Yy=[mp.re(ev(B0[j],th,[0]*N)) for j in range(N)]
    for k in range(N):
        r1=w[k]+ev(dom(A0[k]),th,[0]*N)-ev(S.dy(H0,k),K,Yy)/I[k]
        r2=ev(dom(B0[k]),th,[0]*N)+ev(S.dth(H0,k),K,Yy)/I[k]
        worst=max(worst,abs(r1),abs(r2))
print("max |A|,|B| (log2):",[mp.nstr(mp.log(max([abs(v) for v in G.values()]+[mp.mpf(2)**-500]),2),5) for G in A0+B0]," 2^{-2 m0} would be",-2*m0)
print("invariance residual on the torus (log2):",mp.nstr(mp.log(worst,2),6)," (size of R_0: ",mp.nstr(mp.log(e,2),4),")")
# exactness: mean over theta_j of sum_k I_k B_k (delta_kj + d_j A_k) = 0 for all values of the other angle -> coefficients with l_j=0 vanish
for j in range(N):
    T={}
    for k in range(N):
        g=S.dth(A0[k],j)
        if k==j: g=add(g,one if False else {(z2,z2):mp.mpf(1)})
        T=add(T,mul(B0[k],g),I[k])
    c=max([abs(v) for (l,m),v in T.items() if l[j]==0]+[mp.mpf(2)**-500])
    print(" exactness, cycle",j+1,": log2 max coefficient with l_j=0:",mp.nstr(mp.log(c,2),6)," max coefficient overall:",mp.nstr(mp.log(max(abs(v) for v in T.values()),2),6))
print("omega-omega0 (log2):",[mp.nstr(mp.log(abs(w[j]-om[j]),2),5) for j in range(N)]," bound log2(3*2^{-5m0})=",mp.nstr(mp.log(3*e,2),5))
