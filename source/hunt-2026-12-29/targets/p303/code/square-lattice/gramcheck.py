"""Test only: the Gram matrix of Lemma 7.2 of the note for random coins with r = 16. The eight pairings x_S = (omega_-,S), S = a_j, b_j, c_j, h_j,
and omega_-^2 are integrated numerically. Then all integers m, mu with |m| <= 3 that satisfy (8.6) are tried: with the Gram matrix G of Lemma 7.2
(rank 6) x must be orthogonal to ker G, and omega_-^2 = x^T G^+ x if the classes span T_-. Output: residual of the best pattern (up to the sign of D_-) and of the second best.
usage: python3 gramcheck.py seed number_of_coins"""
import sys, itertools, numpy as np
from critlib import haar, crit, word
from periods import Per
A3=np.array([[2,-1,0],[-1,2,-1],[0,-1,2]])
def gram(m1,mu1,m2,mu2):
    G=np.zeros((8,8)); G[:3,:3]=-A3; G[4:7,4:7]=-A3; G[3,3]=G[7,7]=-.5; G[3,1]=G[1,3]=G[7,5]=G[5,7]=1; G[3,7]=G[7,3]=.5; M=np.array([*m1,mu1,*m2,mu2],float)
    return G+np.outer(M,M)/2
def patterns(B=3):
    for m in itertools.product(range(-B,B+1),repeat=6):
        s1=m[0]+2*m[1]+m[2]; s2=m[3]+2*m[4]+m[5]; n2=((m[0]**2+m[2]**2+m[3]**2+m[5]**2)/2+(s1*s1+s2*s2)/4-2)/2
        if n2<0 or (s1-s2)%2: continue
        n=round(2*n2**.5)/2
        if abs(n*n-n2)>1e-9: continue
        for nu in {n,-n}:
            u1,u2=nu-s1/2,nu-s2/2; M=(*m[:3],u1,*m[3:],u2)
            if u1==int(u1) and u2==int(u2) and M>tuple(-t for t in M): yield M
PAT=[]
for M in patterns():
    G=gram(M[:3],M[3],M[4:7],M[7]); w,U=np.linalg.eigh(G); k=abs(w)>1e-9; PAT.append((M,U[:,~k],(U[:,k]/w[k])@U[:,k].T,k.sum()))
if __name__=="__main__":
    rng=np.random.default_rng(int(sys.argv[1])); num=int(sys.argv[2]); n=0; worst=0; second=9; low=0
    while n<num:
        C=haar(4,rng); o=crit(C)
        if len(o)<16: continue
        w=word(o); th=np.array([t[0]/2 for t in o]); T=lambda i: th[i%16]+np.pi*(i//16); s=Per(C); x=[]
        for i in range(16):
            if [w[(i+j)%16] for j in range(4)]==['s']*4: x+=[s.AS(T(i),T(i+1)),s.AS(T(i+1),T(i+2)),s.AS(T(i+2),T(i+3)),s.Ah((T(i+1)+T(i+2))/2)]
        if len(x)!=8: print('other word',w); continue
        n+=1; x=np.array(x); V=s.V(); res=[]
        for M,K,P,rk in PAT: res.append((max(abs(K.T@x).max()/abs(x).max(),abs(x@P@x/V-1) if rk==6 else 0),M,rk))
        res.sort(); worst=max(worst,res[0][0]); second=min(second,res[1][0]); low+=res[0][2]<6
        print('pattern (a,b,c;h) %s %s residual %.1e, second best %.1e%s'%(tuple(map(int,res[0][1][:4])),tuple(map(int,res[0][1][4:])),res[0][0],res[1][0],'' if res[0][2]==6 else ' rank %d'%res[0][2]),flush=True)
    print('coins with r = 16:',n,' largest residual %.1e, smallest residual of a second pattern %.1e, coins with rank < 6: %d'%(worst,second,low))
