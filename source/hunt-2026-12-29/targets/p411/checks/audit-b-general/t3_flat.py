from flat import *
om=GOLD; lam=1.7
pots={'amo':Pot({1:lam}),'even':Pot({1:lam,2:0.10*lam}),'gen':Pot({1:lam,2:lam*(0.10-0.12j),3:lam*0.03j}),
      'amo2':Pot({1:1.75}),'mgen':Pot({1:-lam,2:-lam*(0.10-0.12j),3:-lam*0.03j}),'amo3':Pot({1:2.2})}
t0=time.time()
M={k:Model(p,om,0.15) for k,p in pots.items()}
print('models',time.time()-t0,flush=True)
pairs={'P2 v1=v2=2lam cos':('amo','amo'),'P1 v1=v2=2lam(cos+0.1cos2)':('even','even'),'P3 v2=-v1 general':('gen','mgen'),
       'P3b v1=v2=general':('gen','gen'),'P4 2*1.7cos,2*1.75cos':('amo','amo2'),'P4b 2*1.7cos, 2*2.2cos':('amo','amo3')}
Es=np.round(np.arange(-9,9.01,0.15),4)
def job(a): 
    p,E,eps=a; m1,m2=pairs[p]; return flat(M[m1],M[m2],E,eps)
with Pool(8) as pool:
    for p in pairs:
        for eps in (1e-2,2e-3):
            r=pool.map(job,[(p,E,eps) for E in Es])
            f=np.array([q[0] for q in r]); i=np.argsort(f)[::-1][:6]
            print(p,'eps=',eps,'| top E:',[(float(Es[k]),round(float(f[k]),4),round(float(r[k][1]),3),r[k][3],r[k][4]) for k in i],'time %.0f'%(time.time()-t0),flush=True)
            np.save('flat_%s_%g.npy'%(p.split()[0],eps),np.column_stack([Es,f]))
