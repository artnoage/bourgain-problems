from maryland import *
al=(np.sqrt(5)-1)/2; th=0.1234; eps=0.05; X=7; M=5.0
rng=np.random.default_rng(1)
b=np.ones(2*X+1)
x,V,H,lam,U,B=setup(X,th,al,eps,b)
w=1.0+np.abs(x)
T=1500.; dt=0.01; n=int(T/dt)
for A in [0.4,0.1,0.02]:
    a=A*w**-M
    R=6
    q0=np.sqrt(a[:,None]*rng.uniform(.5,1,(2*X+1,R)))*np.exp(1j*rng.uniform(0,2*np.pi,(2*X+1,R)))
    u0=U.T@q0
    s=dict(prev=u0.copy(),acc=np.zeros((2*X+1,R)),W=0.,mx=np.zeros((2*X+1,R)),mxq=np.zeros((2*X+1,R)),mnq=np.full((2*X+1,R),9e9))
    def cb(k,q):
        if k==0: return
        u=U.T@q; s1=(k-.5)/n
        ww=np.exp(-1/(s1*(1-s1)))
        s['acc']+=ww*np.angle(u*np.conj(s['prev'])*np.exp(1j*lam[:,None]*dt)); s['W']+=ww
        s['prev']=u
        s['mx']=np.maximum(s['mx'],np.abs(np.abs(u)**2/np.abs(u0)**2-1))
        r=np.abs(q)**2/a[:,None]; s['mxq']=np.maximum(s['mxq'],r); s['mnq']=np.minimum(s['mnq'],r)
    t0=time.time()
    qT=evolve(q0.copy(),lam,U,b,dt,n,cb)
    om=lam[:,None]-s['acc']/s['W']/dt
    dev=om-lam[:,None]-B@np.abs(u0)**2
    en=lambda q: (np.einsum('xr,xy,yr->r',q.conj(),H,q).real+.5*np.sum(b[:,None]*np.abs(q)**4,0))
    print('A',A,'time',time.time()-t0,'energy drift',np.max(np.abs(en(qT)-en(q0))))
    print('  x      a_x     max|act rel dev|   exponent   |freq dev|  exponent(log/log a)  min,max |q_x|^2/a_x')
    for i in range(2*X+1):
        m1=s['mx'][i].max(); d1=np.abs(dev[i]).max()
        print('%4d %10.3e %12.3e %8.2f %12.3e %8.2f   %6.3f %6.3f'%(x[i],a[i],m1,np.log(m1)/np.log(a[i]),d1,np.log(d1)/np.log(a[i]),s['mnq'][i].min(),s['mxq'][i].max()))
