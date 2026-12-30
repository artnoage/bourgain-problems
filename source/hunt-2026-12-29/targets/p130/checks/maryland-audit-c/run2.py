# twist in the variables |u_i(0)|^2 at FIXED ANGLES: Jacobian of the measured frequencies minus B
from maryland import *
al=(np.sqrt(5)-1)/2; th=0.1234; X=3; M=5.0
rng=np.random.default_rng(5)
def freqs(q0,lam,U,b,T,dt):
    n=int(T/dt); u0=U.T@q0
    s=dict(prev=u0.copy(),acc=np.zeros(q0.shape),W=0.)
    def cb(k,q):
        if k==0: return
        u=U.T@q; s1=(k-.5)/n; ww=np.exp(-1/(s1*(1-s1)))
        s['acc']+=ww*np.angle(u*np.conj(s['prev'])*np.exp(1j*lam[:,None]*dt)); s['W']+=ww; s['prev']=u
    evolve(q0.copy(),lam,U,b,dt,n,cb)
    return -s['acc']/s['W']/dt     # omega-lambda
for eps in [0.05]:
  b=np.ones(2*X+1); x,V,H,lam,U,B=setup(X,th,al,eps,b); w=1.0+np.abs(x); n=2*X+1
  for A in [0.3,0.1,0.03,0.01]:
    a=A*w**-M
    q=np.sqrt(a*rng.uniform(.6,.9,n))*np.exp(1j*rng.uniform(0,2*np.pi,n)); u=U.T@q
    h=0.01
    cols=[u]
    for i in range(n):
        for sg in (1,-1):
            up=u.copy(); up[i]*=np.sqrt(1+sg*h); cols.append(up)
    Q=U@np.array(cols).T
    om=freqs(Q,lam,U,b,3000.,0.01)
    J=np.array([(om[:,1+2*i]-om[:,2+2*i])/(2*h*np.abs(u[i])**2) for i in range(n)]).T
    D=J-B
    print('eps',eps,'A',A,' row sums of |J-B| (sites -3..3):',np.array2string(np.sum(np.abs(D),1),precision=2),' max |D_ji|:',np.abs(D).max())
    print('     log(row sum)/log(a_j):',np.array2string(np.log(np.sum(np.abs(D),1))/np.log(a),precision=2))
