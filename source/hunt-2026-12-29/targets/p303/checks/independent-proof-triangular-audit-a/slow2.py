# find the slow AI path again (seed given) and use more nodes; estimate the geometric rate and the distance of the nearest wall in complex t
import numpy as np, sys
src=open('attack_prop8d.py').read(); a=src.index("done={k:0 for k in Ts}"); sys.argv=['x',sys.argv[1],'28','3',sys.argv[2]]
exec(src[:a])
want_no=int(sys.argv[4]); no=0
while True:
    C0=haar(rng); H=rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)); H=(H+H.conj().T)/2; H/=np.linalg.norm(H,2); P=path(C0,H)
    f0,lab,reg,o=walls(C0)
    if reg!='I': continue
    ch,regs,ords,mind=classify(P,T:=.12)
    if len(ords)>1 or ch or np.nanmin(mind[:1])<.06 or np.nanmin(mind[1:4])<.03 or np.nanmin(mind[4:])<.15: continue
    no+=1
    if no==want_no: break
print("r at t=0",np.sort(abs(np.diag(C0))),"distances to walls on the path (s,r0,r1-r0,r2-r1,N3):",np.round(mind[:5],4))
# where do the walls s=0, r1=r0, r2=r1 lie for complex t?  s(t), |c_j|^2(t) continued analytically
w,v=np.linalg.eigh(H); ex=lambda t:v@np.diag(np.exp(1j*t*w))@v.conj().T; U=lambda t:C0@ex(t); Ub=lambda t:(np.linalg.inv(U(t))).T   # conj(C) continued = (C^{-1})^T
sq=lambda t,i,k:U(t)[i,k]*Ub(t)[i,k]
def dat(t):
    a=np.diag(U(t)); b=np.diag(np.linalg.inv(U(t))); q=a*b; return np.linalg.det(U(t)),a,b,q[0]*q[1]+q[1]*q[2]+q[2]*q[0],q.sum()
def N4(t):
    de,a,b,e2,e1=dat(t); return a.prod()/de+de*b.prod()-e2
F={'N4 (complexified)':N4,'s':lambda t:(sq(t,0,1)-sq(t,1,0))/2,'r0=r1':lambda t:sq(t,0,0)-sq(t,1,1),'r1=r2':lambda t:sq(t,1,1)-sq(t,2,2),'r0=r2':lambda t:sq(t,0,0)-sq(t,2,2),'c0':lambda t:U(t)[0,0],'c1':lambda t:U(t)[1,1],'c2':lambda t:U(t)[2,2]}
for k,f in F.items():
    best=[]
    for a in np.linspace(-.4,.4,17):
        for b in np.linspace(-.4,.4,17):
            t=a+1j*b
            for _ in range(40):
                h=1e-6; d=(f(t+h)-f(t-h))/(2*h); 
                if abs(d)<1e-14: break
                dt=f(t)/d; t-=dt
                if abs(dt)<1e-13 or abs(t)>3: break
            if abs(t)<1 and abs(f(t))<1e-10: best.append(complex(np.round(t,5)))
    best=sorted(set(best),key=abs)[:3]
    el=lambda b:max(abs(b/T+np.sqrt((b/T)**2-1+0j)),abs(b/T-np.sqrt((b/T)**2-1+0j)))
    best=sorted(best,key=el)
    print("  zeros of %-5s in complex t:"%k,[str(b) for b in best],"-> ellipse parameter",[round(float(el(b)),2) for b in best])
