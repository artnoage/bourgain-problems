# second derivation of Lemma 5.3: G(x)=det(1-diag(x0,x1,x2)C) is multi-affine; critical orbits = solutions on the torus of
# G=0, x0 G_0 = x1 G_1 = x2 G_2.  Three multi-affine equations have at most 3!=6 isolated solutions.  Newton search for all of them.
import numpy as np
def sysF(x,r,E):
    x0,x1,x2=x; r0,r1,r2=r
    G=1-r0*x0-r1*x1-r2*x2+E*(r0*x1*x2+r1*x0*x2+r2*x0*x1)-E*x0*x1*x2
    a=-r0*x0+E*(r1*x0*x2+r2*x0*x1)-E*x0*x1*x2; b=-r1*x1+E*(r0*x1*x2+r2*x0*x1)-E*x0*x1*x2; c=-r2*x2+E*(r0*x1*x2+r1*x0*x2)-E*x0*x1*x2
    return np.array([G,a-b,a-c])
def jac(x,r,E,h=1e-7):
    J=np.empty((3,3),complex)
    for i in range(3):
        d=np.zeros(3,complex); d[i]=h; J[:,i]=(sysF(x+d,r,E)-sysF(x-d,r,E))/(2*h)
    return J
def solve(r,d,rng,n=6000):
    E=np.exp(1j*d); sol=[]
    for _ in range(n):
        x=(rng.normal(size=3)+1j*rng.normal(size=3))*10**rng.uniform(-.7,.7)
        try:
            for _ in range(60):
                s=np.linalg.solve(jac(x,r,E),sysF(x,r,E)); x=x-s
                if np.max(abs(s))<1e-13*max(1,np.max(abs(x))): break
        except np.linalg.LinAlgError: continue
        if not np.all(np.isfinite(x)) or np.max(abs(sysF(x,r,E)))>1e-10 or np.max(abs(x))>1e6: continue
        if all(np.max(abs(x-y))>1e-6 for y in sol): sol.append(x)
    return sol
if __name__=="__main__":
    rng=np.random.default_rng(1)
    from flood import fJh
    from follow import counts
    for r,d in (((.3,.4,.5),np.arctan2(.8,.6)),((.2,.4,.5),0.),((.2,.4,.5),1.),((.35,.6,.7),.2),((.31,.45,.52),1.),((.5,.55,.6),.5),((.45,.6,.65),.9)):
        f,J2,h=fJh(*map(float,r),float(d))
        if J2<=0: print(r,d,'not in O_3'); continue
        s=solve(r,d,rng); on=[x for x in s if np.max(abs(abs(x)-1))<1e-7]
        print(r,round(float(d),4),'J^2 %.4f'%J2,'count of critical orbits (flood.py):',counts([[*r,d]])[0],' solutions in C^3:',len(s),' on the torus:',len(on),
              ' moduli of the others:',[np.round(abs(x),3).tolist() for x in s if np.max(abs(abs(x)-1))>=1e-7],' (special case r0=r1r2, delta=0: one more at x0=infinity)' if len(s)==5 else '')
