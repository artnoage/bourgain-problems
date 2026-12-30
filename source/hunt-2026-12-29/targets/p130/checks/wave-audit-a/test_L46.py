# toy check of Lemma 4.6 (b),(c): general inequality P(exists l in L(c): |D_l|<2chi) <= 4*2^m*(2psi+2chi/psi), psi=sqrt(chi), second derivation: 4*2^m*x0+..., for boxes of half-length 2^-m
import numpy as np
rng=np.random.default_rng(3)
def run(m,J,N,chi,trial):
    h=2.0**-m
    # omega_j = j + a_j/(5j)*(1/2) + v_j(1+small) ; |v_j|<=h must keep |omega_j-j|<=1/(5j) for j<=J: need h<=1/(10 J)
    j=np.arange(1,N+1)
    kind=rng.integers(3)
    if kind==0: a=rng.uniform(-1,1,N)
    elif kind==1: a=np.ones(N)*rng.choice([-1,1])
    else: a=np.where(np.arange(N)%2==0,1.0,-1.0)
    base=j+a/(10*j)
    n=200000
    v=rng.uniform(-h,h,(n,J)) if J>0 else None
    # coupling: d omega_j/dv_i = delta_ij + eps_ij, sum_i |eps_ij|<=1/8 ; high modes coupled to low parameters with size decreasing as 1/j too (to keep |omega_j-j|<=1/(5j))
    E=rng.uniform(-1,1,(N,J)); E/=np.maximum(1e-9,np.abs(E).sum(1,keepdims=True)); E*=1/8
    low=base[:J]+v+v@E[:J].T
    # choose class: c_low small vector, charge q1, momentum p1 with D_inf vanishing in or near the box
    while True:
        cl=rng.integers(-2,3,J)
        if np.any(cl): break
    p1=-int(np.round((cl*j[:J]).sum())); q1=int(rng.choice([0,1,-1,2,-2]))
    Dl=low@cl
    best=np.full(n,np.inf)
    nl=0
    def high(jj): # omega_jj at the sample points
        s=1.0/jj if True else 1
        return base[jj-1]-0+ (v@E[jj-1])*s
    cand=[]
    if q1==0:
        if p1==0: cand=[[]]
        else:
            for x in range(J+1,N-abs(p1)+1): cand.append([(x+abs(p1),np.sign(p1)),(x,-np.sign(p1))])
    elif abs(q1)==1:
        if p1*q1>J and abs(p1)<=N: cand=[[(abs(p1),q1)]]
    else:
        if p1*q1>0:
            for x in range(J+1,abs(p1)//2+1):
                if abs(p1)-x<=N: cand.append([(x,q1//2),(abs(p1)-x,q1//2)])
    if not cand: return None
    bad=np.zeros(n,bool)
    if len(cand)>1500: # far candidates are all close to D_inf; keep all but vectorise
        pass
    for c in cand:
        D=Dl.copy()
        for (x,s) in c: D=D+s*high(x)
        bad|=np.abs(D)<2*chi
    P=bad.mean(); psi=chi**.5
    bound=4*2.0**m*(2*psi+2*chi/psi)
    bound2=4*2.0**m*(2*chi+psi)+0.4/psi*8*2.0**m*chi
    return P,bound,bound2,len(cand),q1,p1,tuple(cl)
w=0;w2=0;cnt=0
for t in range(400):
    J=int(rng.integers(1,4)); m=int(rng.integers(5,9)); chi=2.0**-(2*m+int(rng.integers(2,8))); N=int(rng.choice([20,60,300]))
    r=run(m,J,N,chi,t)
    if r is None: continue
    P,b,b2,nc,q1,p1,cl=r; cnt+=1
    if P>b or P>b2: print("VIOLATION",r,m,J,N,chi)
    if P/b>w: w=P/b; print("new worst ratio %.3f (to second bound %.3f)"%(P/b,P/b2),"m",m,"J",J,"N",N,"log2chi",np.log2(chi),"class size",nc,"q1,p1",q1,p1,"clow",cl)
print("cases",cnt,"worst P/bound",w)
