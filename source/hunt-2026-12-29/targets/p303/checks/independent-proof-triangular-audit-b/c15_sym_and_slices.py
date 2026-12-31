import numpy as np
from c11_walk_general import run
rng = np.random.default_rng(11)
def haar():
    A = rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)); Q, R = np.linalg.qr(A); return Q*(np.diag(R)/abs(np.diag(R)))
worst = [0,0,0]
for _ in range(5):
    C = haar(); E = np.diag(np.exp(1j*rng.uniform(0,2*np.pi,3))); F = np.diag(np.exp(1j*rng.uniform(0,2*np.pi,3))); P = np.eye(3)[rng.permutation(3)]
    r = run([C, E@C@F, P@C@P.T, C.conj()], 240); R = [r[(i,240)] for i in range(4)]
    worst[0] = max(worst[0], np.abs(R[1]-F.conj().T@R[0]@F).max()); worst[1] = max(worst[1], np.abs(R[2]-P@R[0]@P.T).max()); worst[2] = max(worst[2], np.abs(R[3]-R[0].conj()).max())
print("(1.4) partial sums up to 240 steps, max deviations:", worst)
# Facts for the second derivation of Section 6: along the ray t*r(x), x in K (random shapes)
bad = 0; n = 200000
t2 = rng.uniform(0,1,n); t1 = t2*np.where(rng.uniform(size=n)<.5, rng.uniform(0,1,n), 1-rng.uniform(0,1,n)**4); l = np.exp(rng.uniform(-7,4,n))
t0 = -t1*t2/(t1+t2); V = t0+t1+t2; q = -t0*t1*t2
r0,r1,r2 = [np.sqrt(l*l+x*x) for x in (t0,t1,t2)]
e1 = r0**2+r1**2+r2**2; e2 = r0**2*r1**2+r1**2*r2**2+r2**2*r0**2; g = r0*r1*r2; vM = e2/(2*g)
tB = 1/(r1+r2-r0); tone = (V*V+l*l)**-.5; te = (V*V+3*l*l)**-.5; t3 = (V*V+9*l*l)**-.5; tM = 1/vM
print("t3<te<t1<tB:", np.all((t3<te)&(te<tone)&(tone<tB*(1-0))), "  te<tM:", np.all(te<tM), "  min (tB-t1)/t1 = %.2e" % ((tB-tone)/tone).min())
gam = np.arctan((l*l*V+q)/l**3)
def d(t): return np.arccos(np.clip(t*vM,-1,1))-(gam-np.arcsin(np.clip(t*V,-1,1)))
end = np.minimum(tone,tM)
print("d(te)>0:", np.mean(d(te)>0), " d(end)<0:", np.mean(d(end)<0), " (failures only by rounding, smallest |d| there: %.1e %.1e)" % (np.abs(d(te)[d(te)<=0]).max() if (d(te)<=0).any() else 0, np.abs(d(end)[d(end)>=0]).max() if (d(end)>=0).any() else 0))
print("limit shape: relative spread of t3,te,t1,tM,tB for l=1e-4, tau1=.6666,tau2=.6667:")
l0=1e-4;a,b=.6666,.6667;t00=-a*b/(a+b);V0=a+b+t00;R=[np.hypot(l0,x) for x in (t00,a,b)]
E1=sum(x*x for x in R);E2=(R[0]*R[1])**2+(R[1]*R[2])**2+(R[2]*R[0])**2;G=R[0]*R[1]*R[2]
print("   ", (V0*V0+9*l0*l0)**-.5,(V0*V0+3*l0*l0)**-.5,(V0*V0+l0*l0)**-.5,2*G/E2,1/(R[1]+R[2]-R[0]))
