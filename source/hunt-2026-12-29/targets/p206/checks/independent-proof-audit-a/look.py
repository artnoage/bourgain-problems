from chk_static_s import *
import re
src=open('chk_static8.py').read(); exec(src[src.index('def fam'):src.index("ALL =")])
D=60; K=5
mu,corr,nodes,vec,G,A,bv = run(K, fam(.05), 40., D, 2000000, 'look', use=('cot1','tan1'), scaled=True, prop=props(), verbose=False, vecs=True)
print(mu[:6])
v=vec[1]; dim=D+1
# share of the M-norm by site and by region
for j in range(K):
    q=nodes[j]; b=v[j*dim:j*dim+D]+v[j*dim+D]*np.sin(2*q)
    Mj=(v*bv)[j*dim:(j+1)*dim]@G[j*dim:(j+1)*dim,j*dim:(j+1)*dim]@(v*bv)[j*dim:(j+1)*dim]
    print('site',j,'share of M-norm %.3g'%Mj)
    print('   ',' '.join('%.3f:%.3g'%(x,y) for x,y in zip(q[::3],b[::3])))
