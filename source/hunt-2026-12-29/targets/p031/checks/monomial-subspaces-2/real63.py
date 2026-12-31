# 6.3 with real scalars: (6.4) for a coset D=-D that is not a subgroup, (6.3), and the cancellation for A' = D' minus (B u -B) in real l_oo.
import numpy as np, math
def on(M): return np.abs(M).sum(axis=1).max()
rng=np.random.default_rng(1)
def P(N,A):
    A=np.array(sorted(A)); g=np.arange(N)
    F=np.exp(2j*np.pi*np.outer(A,g)/N); M=(F.T@F.conj())/N
    assert np.abs(M.imag).max()<1e-9; return M.real
def run(N,K,x,Q,b,cap=0.8):
    # Delta=Z_N, K=KZ, D=x+KZ with 2x in KZ; B=b+(K Q)Z contained in D
    D=set((x+K*i)%N for i in range(N//K)); assert D==set((-d)%N for d in D) and x%K
    B=set((b+K*Q*i)%N for i in range(N//(K*Q))); assert B<=D
    mB=set((-y)%N for y in B); assert not (B&mB)
    U=B|mB
    # (6.4): functions f with f(g+h)=-f(g), constant (up to sign) on the annihilator of the group K u (x+K) : period
    # group K u D = gcd(x,K)Z = (K/2)Z ; annihilator = multiples of N/(K/2) ; h = N/K.
    n=len(D); per=N//(K//2); h=per//2
    assert h==n
    T0=np.zeros((N,n)); 
    for g in range(N): 
        t=g%per; T0[g,t%n]=1 if t<n else -1
    # T0 : l_oo^n -> E_D^R is an isometry
    PD=P(N,D); assert np.abs(PD@T0-T0).max()<1e-9 and np.linalg.matrix_rank(T0)==n
    R0=np.zeros((n,N)); R0[np.arange(n),np.arange(n)]=1
    PU=R0@P(N,U)@T0; I=np.eye(n); PA=I-PU; m=len(U)
    # (6.3): l_oo^{2|B|}(R) -> E_U^R : c in C^{|B|} (values of an element of E_B on a transversal), f = 2 Re of it
    BB=np.array(sorted(B)); nb=len(BB)     # E_B = chi_b * functions of period N/ (KQ) ... values on 0..nb-1 
    g=np.arange(N); chi=np.exp(2j*np.pi*b*g/N)
    # element of E_B : chi(g) * y(g mod nb')  with nb' = N/(KQ) = |B|
    assert N//(K*Q)==nb
    Tb=np.zeros((N,2*nb))
    for gg in range(N):
        Tb[gg,gg%nb]=2*chi[gg].real; Tb[gg,nb+gg%nb]=-2*chi[gg].imag
    Tb=R0@Tb                                # n x 2nb, real, range E_U^R in coordinates
    # inverse on the range: f -> P_B f -> y=(P_B f) conj(chi) on 0..nb-1 -> (Re,Im)
    F=np.exp(2j*np.pi*np.outer(BB,g)/N); PBc=(F.T@F.conj())/N
    Yi=(np.conj(chi)[:nb,None]*PBc[:nb,:])@T0
    Tbi=np.vstack([Yi.real,Yi.imag])
    assert np.abs(Tbi@Tb-np.eye(2*nb)).max()<1e-9 and np.abs(Tb@Tbi-PU).max()<1e-9
    W=np.abs(PU); sig=None
    for tr in range(50):
        acc=np.zeros(n); s=[]
        for gg in rng.permutation(n):
            if len(s)==m: break
            if (acc+W[:,gg]).max()<=cap: s.append(gg); acc+=W[:,gg]
        if len(s)==m: sig=sorted(s); break
    if sig is None: print(N,"no sigma"); return
    R=np.zeros((n,n)); R[sig,sig]=1
    v=R@PA; q=np.zeros((n,n)); q[sig,:]=np.linalg.solve(v[np.ix_(sig,sig)],v[sig,:]); p=PU@(I-q)
    J=np.zeros((m,n)); J[np.arange(m),sig]=1; ss=set(sig); rest=[i for i in range(n) if i not in ss]
    Phi=((I-R)@(Tb@J@q+(I-p-q))@PA)[rest,:]; Emb=np.zeros((n,len(rest))); Emb[rest,np.arange(len(rest))]=1
    Psi=PA@((J.T@Tbi@p)+(I-p-q))@(I-q)@Emb
    err=max(np.abs(Phi@Psi-np.eye(len(rest))).max(),np.abs(Psi@Phi-PA).max())
    print(f"N={N:6d} |D|={n:5d} |A|={n-m:5d} |P_U|={on(PU):5.3f} (<=2)  |T_B||T_B^-1|={on(Tb)*on(Tbi):5.3f} (<=3)  |P_A|={on(PA):5.3f}  |Phi|={on(Phi):6.2f} |Phi^-1|={on(Psi):6.2f} err={err:.0e}")
for mult in (1,2,4,8):
    run(10*17*8*mult,10,5,17,5+10)
for mult in (1,2,4):
    run(10*32*8*mult,10,5,32,5+20)
