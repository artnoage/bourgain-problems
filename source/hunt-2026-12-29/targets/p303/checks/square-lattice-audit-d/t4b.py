import pickle,numpy as np,sys
from t4 import *
sols=pickle.load(open('sols82.pkl','rb'))
P=np.array([[*s[0],s[1],*s[2],s[3],float(s[4])] for s in sols],float)
Q=pickle.load(open('q4coins.pkl','rb'))
def one(args):
    s,C,T0,L=args
    d=lattice_values(C)
    if d is None: return None
    T=triples(d)
    if any(x is None for t in T for x in t): return None
    (a1,b1,c1,z1),(a2,b2,c2,z2)=T
    s1=a1+2*b1+c1; s2=a2+2*b2+c2; t1=2*z1+s1; t2=2*z2+s2; t=(t1+t2)/2
    V=t*t/2-s1*s1/4-(a1*a1+c1*c1)/2-s2*s2/4-(a2*a2+c2*c2)/2
    nu=P[:,8]
    r=((nu-P[:,3])*s1+P[:,0]*a1+P[:,2]*c1+(nu-P[:,7])*s2+P[:,4]*a2+P[:,6]*c2-2*nu*t)
    i=np.argsort(abs(r))[:3]
    return dict(L=L,closure=d['closure'],dt=t1-t2,V=V,res=[abs(r[j]) for j in i],pat=[sols[j] for j in i],vals=(a1,b1,c1,z1,a2,b2,c2,z2),t=t,C=C)
if __name__=='__main__':
    with Pool(8) as p: R=p.map(one,Q)
    R=[r for r in R if r]
    print(len(R),'max closure',max(abs(r['closure']) for r in R),'max |t1-t2|',max(abs(r['dt']) for r in R))
    good=[r for r in R if abs(r['closure'])<1e-6]
    print('good',len(good),'max |t1-t2|/t',max(abs(r['dt'])/r['t'] for r in good))
    ok=[r for r in good if r['res'][0]<1e-6 and r['res'][1]<1e-6 and r['res'][2]>1e-5]
    print('exactly one integer pattern up to sign with (8.6) and (8.7):',len(ok))
    from collections import Counter
    c=Counter()
    for r in ok:
        m1,mu1,m2,mu2,nu=r['pat'][0]; c[('D' if mu1 else 'H')+('D' if mu2 else 'H')]+=1
    print(c)
    for r in ok[:8]: print(r['L'],r['pat'][0],['%.2g'%x for x in r['res']],'V %.4f'%r['V'])
    for r in good:
        if r not in ok: print('other',r['L'],['%.2g'%x for x in r['res']],r['pat'][:3])
    pickle.dump(ok,open('q4ok.pkl','wb'))
