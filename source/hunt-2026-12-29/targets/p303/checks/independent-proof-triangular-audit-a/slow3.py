import sys
src=open('slow2.py').read(); exec(src[:src.index("def dat(t):")])
# unknowns (z, x, y, t) complex: q=0, q_x=0, q_y=0, Hessian determinant (log coordinates) = 0  -> complexified N5
def coef(t):
    X=U(t); Xi=np.linalg.inv(X); return np.linalg.det(X),np.diag(X),np.diag(Xi)
def F(vv,deg=True):
    z,x,y,t=vv; de,c,b=coef(t); d=np.array([1/(x*y),x,y]); a=z*d*c; e=z*z*de*b/d
    D=1-a.sum()+e.sum()-z**3*de
    g=-a-e  # derivative w.r.t. log d_j
    h=-a+e
    f=[D,g[1]-g[0],g[2]-g[0]]
    H=np.array([[h[1]+h[0],h[0]],[h[0],h[2]+h[0]]]); f.append(H[0,0]*H[1,1]-H[0,1]**2); return np.array(f)
rs=np.random.default_rng(3); sols=[]
for it in range(4000):
    vv=np.array([np.exp(1j*rs.uniform(0,TP)),np.exp(1j*rs.uniform(0,TP)+rs.normal()*.3),np.exp(1j*rs.uniform(0,TP)+rs.normal()*.3),rs.uniform(-.2,.2)+1j*rs.uniform(-.2,.2)])
    ok=False
    for _ in range(40):
        f=F(vv); J=np.zeros((4,4),complex)
        for i in range(4):
            e=np.zeros(4,complex); e[i]=1e-6; J[:,i]=(F(vv+e)-F(vv-e))/2e-6
        try: dv=np.linalg.solve(J,f)
        except Exception: break
        n=np.max(abs(dv)); dv*=min(1,.3/n); vv=vv-dv
        if not np.isfinite(vv).all() or abs(vv[3])>1.5 or min(abs(vv[:3]))<1e-3: break
        if n<1e-12: ok=True; break
    if ok and max(abs(F(vv)))<1e-10:
        t=vv[3]
        if not any(abs(t-s[0])<1e-6 and abs(abs(vv[0])-abs(s[1][0]))<1e-6 for s in sols): sols.append((t,vv))
el=lambda b:float(max(abs(b/T+np.sqrt((b/T)**2-1+0j)),abs(b/T-np.sqrt((b/T)**2-1+0j))))
sols.sort(key=lambda s:el(s[0]))
print("degenerate critical points at complex t (nearest first):")
for t,vv in sols[:8]: print("   t=%.5f%+.5fi  ellipse parameter %.3f   |z|=%.4f |x|=%.4f |y|=%.4f"%(t.real,t.imag,el(t),abs(vv[0]),abs(vv[1]),abs(vv[2])))
