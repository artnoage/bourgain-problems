"""Direct test of (8.6), (8.7) and of the vectors e of Lemma 8.2 on real coins: for Haar coins for which a_1,c_1,a_2,c_2 (or their counterparts in T_+) all exist, the integers
(m_a1,m_b1,m_c1,m_a2,m_b2,m_c2,2nu) are determined from the numerical pairings as the shortest integer relation of the form (8.7); tests: z_1+s(y_1)/2 = z_2+s(y_2)/2; (8.6) holds exactly; the parities make
mu_1, mu_2 integers; x_- (x_+) is a vector with positive values, so the recipe of the text has to give a vector e (exact arithmetic)."""
from gramwall3 import *
from ints_plus import relation
import lemma82 as l82
from fractions import Fraction as Fr
from collections import Counter
def pattern(o):
    y=[[o[k+str(j)] for k in 'abc'] for j in (1,2)]; s=[a+2*b+c for a,b,c in y]; t=[2*o['h%d'%(j+1)]+s[j] for j in (0,1)]; dt=abs(t[0]-t[1])/t[0]; T=(t[0]+t[1])/2
    v=[s[0]+2*y[0][0],2*s[0],s[0]+2*y[0][2],s[1]+2*y[1][0],2*s[1],s[1]+2*y[1][2],-2*T]
    rel,res,rel2,res2=relation(v,1e9)
    m1,m2,N=rel[:3],rel[3:6],rel[6]
    q=lambda m: Fr((m[0]+2*m[1]+m[2])**2,4)+Fr(m[0]**2+m[2]**2,2)
    d=q(m1)+q(m2)-2-Fr(N*N,2); par=(N-m1[0]-m1[2])%2==0 and (N-m2[0]-m2[2])%2==0
    mu=[Fr(N-(m[0]+2*m[1]+m[2]),2) for m in (m1,m2)]
    return dt,res,d,par,mu,m1,m2,N,rel2,res2
if __name__=='__main__':
    import sys
    rng=np.random.default_rng(int(sys.argv[1])); want=int(sys.argv[2]); done=0; cnt=Counter(); bad=[]
    while done<want:
        C=haar(rng); K=Coin2(C); L=K.word(); n=len(L)
        try: letters=[x[0] for x in L]; types=[x[1] for x in L]
        except Exception: continue
        for name,ch,ty in (('T_-','s','N'),('T_+','e','G')):
            idx=[i for i in range(n) if types[i]==ty]
            if len(idx)!=2 or not all(letters[(i-1)%n]==ch and letters[(i+2)%n]==ch for i in idx): continue
            try:
                o,e,_=per2(K,'N','v',lambda t:t.imag) if ty=='N' else per2(K,'G','r',lambda t:t.real)
            except Exception as ex: print('fail',repr(ex)[:80]); continue
            if e>1e-10: print('quadrature error %.1e: skipped'%e); continue
            dt,res,d,par,mu,m1,m2,N,rel2,res2=pattern(o); done+=1
            p=(m1[0],m1[1],m1[2],int(mu[0]) if par else None,m2[0],m2[1],m2[2],int(mu[1]) if par else None)
            ok=dt<1e-8 and abs(res)<1e-6 and d==0 and par
            line='%s r %d  relation t: %.1e  residue %.1e  (8.6) defect %s  parity %s  m_1 %s m_2 %s nu %s mu %s  second vector max %d'%(name,len(K.real_crit()),dt,res,d,par,m1,m2,Fr(N,2),[str(x) for x in mu],max(abs(x) for x in rel2))
            if ok:
                G=l82.gram(p); st,y=l82.recipe(p); line+='  inertia %s recipe %s'%(l82.inertia(G),st)
                if st=='ok':
                    x=l82.solve(G,y); e2=sum(a*b for a,b in zip(x,y)) if x else None
                    order=['a1','b1','c1','a2','b2','c2','h1','h2']; sig0=[0,1,2,3,4,5]+[6+j for j in (0,1) if mu[j]==0]
                    line+=' e^2 %s min value on Sigma_0 %s'%(e2,min(y[i] for i in sig0)); ok=x is not None and e2<0 and min(y[i] for i in sig0)>=0
                elif st.startswith('rank<6'):                      # nu = 0, both mu_j /= 0: then W^0 /= T_- and the lemma does not apply
                    six=[r[:6] for r in G[:6]]; ine=l82.inertia(six); line+=' rank of (a,b,c) %d'%sum(ine); ok=sum(ine)==5
                else: ok=False
                cnt[(name,('HH' if mu[0]==mu[1]==0 else 'DD' if mu[0]!=0 and mu[1]!=0 else 'DH')+(' W0/=T' if st.startswith('rank<6') else ''),len(K.real_crit()))]+=1
            if not ok: bad.append(line)
            print('OK ' if ok else 'BAD',line,flush=True)
    print(cnt,'bad',len(bad))
