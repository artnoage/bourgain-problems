# Lemma 3.3 / (3.4) for a genuine double resonance: cluster of a long interval versus pieces, and R_eps[p_J] versus R_eps[p-hat], for eps>0 and eps=0
import numpy as np
om=(np.sqrt(5)-1)/2; lam=200.
v=lambda x:np.cos(2*np.pi*x); dv=lambda x:-2*np.pi*np.sin(2*np.pi*x)
def H(J,x): 
    n=len(J); return np.diag(lam*v(x+np.array(J)*om))+np.diag(np.ones(n-1),1)+np.diag(np.ones(n-1),-1)
J=list(range(-20,21)); q=5; x0=((-q*om)%1.0)/2; zeta=lam*v(x0); rho=8.0
bad=[j for j in J if abs(lam*v(x0+j*om)-zeta)<2.5*rho]; print('sites close to the energy:',bad)
wprime=3
groups=[]
for j in bad:
    if groups and j-groups[-1][-1]<=wprime: groups[-1].append(j)
    else: groups.append([j])
pieces=[list(range(max(g[0]-wprime,J[0]),min(g[-1]+wprime,J[-1])+1)) for g in groups]
print('pieces',[(p[0],p[-1]) for p in pieces])
def cl(J,x):
    w,U=np.linalg.eigh(H(J,x)); d=lam*dv(x+np.array(J)*om); s=(U**2*d[:,None]).sum(0); k=abs(w-zeta)<rho
    return w[k],s[k]
def R(ws,wT,eps,ep):   # eps>0
    nu=len(ws); return eps**(-nu)*np.prod([[a-b-lam*eps*ep for b in wT] for a in ws])
def R0(w,d,cp,ep):
    nu=len(w); return np.prod(-cp*d-lam*ep)*np.prod([w[a]-w[b] for a in range(nu) for b in range(nu) if a!=b])
cp,ep=0.8,-0.6
for dx in (0,1e-5,1e-4,1e-3):
    x=x0+dx; w,d=cl(J,x); P=[cl(p,x) for p in pieces]; wh=np.concatenate([p[0] for p in P]); dh=np.concatenate([p[1] for p in P])
    print('x-x0=%.0e'%dx,'max diff of eigenvalues %.1e'%np.max(abs(np.sort(w)-np.sort(wh))), 'log|R0[p_J]|=%.3f log|R0[phat]|=%.3f'%(np.log(abs(R0(w,d,cp,ep))),np.log(abs(R0(wh,dh,cp,ep)))),end=' | ')
    for eps in (1e-4,1e-6):
        T=x+eps*cp; wT,_=cl(J,T); whT=np.concatenate([cl(p,T)[0] for p in pieces])
        print('eps=%.0e: %.3f %.3f'%(eps,np.log(abs(R(w,wT,eps,ep))),np.log(abs(R(wh,whT,eps,ep)))),end='  ')
    print()
