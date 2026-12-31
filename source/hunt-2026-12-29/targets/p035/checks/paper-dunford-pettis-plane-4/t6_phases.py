"""Phases of [P] 2.1 on true polygons with vertices on separated scales; checks of (2.1), (2.3), D<=T/2, D>=h_1/2, (6.1), number of exceptional scales.
Parameters: eps'=0.9, theta0=0.2 (both larger than in the paper), beta5, K_A, tau from the table of 1.4."""
import numpy as np, math
rng=np.random.default_rng(6)
ep=.9; th=.2; b5=th*ep/100; KA=128/ep; tau=th*ep*b5/(9600*KA); h0=1e-9; h1=KA*h0; b1=.05; lb=b1*h0
class Arc:
    def __init__(s,v,ang):
        s.v=np.r_[0,np.sort(v),1.]; s.e=np.c_[np.cos(ang),np.sin(ang)]; s.p=np.vstack([[0,0],np.cumsum(np.diff(s.v)[:,None]*s.e,axis=0)])
    def __call__(s,t):
        t=np.atleast_1d(t); i=np.clip(np.searchsorted(s.v,t,side='right')-1,0,len(s.e)-1); return s.p[i]+(t-s.v[i])[:,None]*s.e[i]
    def m(s,a,b): 
        # exact mean direction by integrating the direction (no cancellation)
        w=np.clip(np.minimum(s.v[1:],b)-np.maximum(s.v[:-1],a),0,None); return (w[:,None]*s.e).sum(0)/(b-a)
def sharp(a,b):
    L=b-a; c=(a+b)/2; A0,B0=c-KA*L/2,c+KA*L/2; i=math.ceil(-math.log2(6*KA*L)+1e-12); H=2.0**-i
    if H>=6*KA*L: H/=2; i+=1
    for sh in (0,((-1)**(i%2))*H/3):
        k=math.floor((A0-sh)/H)
        if sh+k*H<=A0 and B0<=sh+(k+1)*H: return sh+k*H,sh+(k+1)*H
    raise SystemExit('no I#')
def straight(A,a,b):
    p,q=sharp(a,b)
    if p<0 or q>1: return False
    m=A.m(p,q); vs=A.v[(A.v>p)&(A.v<q)]
    return all(np.hypot(*((A.m(p,v)-m)*(v-p)))<=tau*(q-p) for v in vs)
def phases(A,s):
    n=int(math.floor(math.log2(1/h1)));    # |I_i|=2^-i>=h1
    I=[(math.floor(s*2**i)/2**i,(math.floor(s*2**i)+1)/2**i) for i in range(n+2)]; st=[straight(A,*I[i]) for i in range(n+1)]; mm=[A.m(*I[i]) for i in range(n+1)]
    out=[]; i=0
    while True:
        while i<=n and not st[i]: i+=1
        if i>n: break
        j=i
        while j<=n and st[j] and np.hypot(*(mm[j]-mm[i]))<=th*ep/100: j+=1
        out.append((2.0**-i,2.0**-j,mm[i]/np.hypot(*mm[i]))); i=j
    near=np.abs(A.v-s).min()<=KA*lb
    if not near: k=np.searchsorted(A.v,s)-1; out.append((lb,0.,A.e[k]))
    return out,not near
tot=dict(points=0,maxph=0,bad21=0,bad23=0,badTD=0); mxE=0
for trial in range(60):
    nv=rng.integers(0,7); c=rng.random(max(nv//2,1)); v=np.clip(np.r_[c[rng.integers(0,len(c),nv)]+rng.choice([-1,1],nv)*10.0**rng.uniform(-8,-.5,nv)],1e-3,.999) if nv else np.array([])
    ang=rng.uniform(-.44,.44,nv+1) if rng.random()<.6 else np.cumsum(rng.uniform(-1,1,nv+1)*10.0**rng.uniform(-13,-1,nv+1)); A=Arc(v,ang)
    S=np.r_[rng.random(6),(A.v[1:-1,None]+rng.choice([-1,1],(len(v),4))*10.0**rng.uniform(-8,-1,(len(v),4))).ravel()] if nv else rng.random(6)
    for s in S[(S>1e-2)&(S<.99)]:
        ph,lastok=phases(A,s); tot['points']+=1; tot['maxph']=max(tot['maxph'],len(ph))
        prev=None
        for (T,D,e) in ph:
            tot['badTD']+=not(D<=T/2 and (D==0 or D>=h1/2)) or (prev is not None and T>prev); prev=D
            for _ in range(40):
                h=T*(max(D,1e-3*T)/T)**rng.random() if D>0 else T*rng.random()*.999+1e-3*T
                h=min(max(h,D),T); a,b=s+rng.uniform(-1,1,2)*KA*h/8
                if rng.random()<.3: b=a+rng.choice([-1,1])*b5*h*1.0000001
                if abs(a-b)<b5*h or max(abs(a-s),abs(b-s))>KA*h/8: continue
                if not(0<=min(a,b) and max(a,b)<=1): tot['bad23']+=1; continue
                w=A.m(min(a,b),max(a,b)); ca=w@e/np.hypot(*w)
                tot['bad23']+=not(ca>=math.cos(th/20)-1e-12 and np.hypot(*w)>=ep/2)
        if lastok and ph:
            q=[1/ph[0][0]]+[ph[i][1]/ph[i+1][0] for i in range(len(ph)-1)]; K0=max(q); eps2=1e-2
            for r in 4*2.0**-np.arange(0,34,.5): assert any(D<=r and T>=r/(4*K0) for T,D,e in ph)
            exc=set(D for T,D,e in ph[:-1]); 
            for k in range(3,-34,-1):
                rs=np.linspace(2.0**(k-1),2.0**k,9)[1:]
                if any(r<=4 and not any(D<=r<=eps2*T for T,D,e in ph) for r in rs): exc.add(2.0**k)
            mxE=max(mxE,(len(exc))/(len(ph)*(math.log2(4*K0/eps2)+3)))
print(tot,'max #E/(phases*(log2(4K0/eps2)+3)) = %.2f (must be <= 1)'%mxE)
