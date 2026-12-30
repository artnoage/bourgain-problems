# Remark 3 of Section 2.4: unit square in a 5x5 box with V1=V3=p, V2=V4=q.
# f = r_+ + r_- - e_1 - e_2 compared with the effective two-level formula
#   f ~ g13 - g24,  g13 = sqrt((d1-d3)^2+4k^2), g24 = sqrt((d2-d4)^2+4k^2), k = 2/(p-q),
# d_i = second-order shift of the site energy by the neighbours outside of the square.
import numpy as np
rng=np.random.default_rng(11)
L=5; idx=lambda x,y:x*L+y
T=np.zeros((L*L,L*L))
for x in range(L):
    for y in range(L):
        for dx,dy in((1,0),(0,1)):
            if x+dx<L and y+dy<L: T[idx(x,y),idx(x+dx,y+dy)]=T[idx(x+dx,y+dy),idx(x,y)]=1
S=[idx(1,1),idx(1,2),idx(2,2),idx(2,1)]   # cyclic order; 1,3 and 2,4 are opposite corners
def data(V):
    E,U=np.linalg.eigh(np.diag(V)+T); w=U**2
    a=np.argsort(-(w[S[0]]+w[S[2]]))[:2]; b=np.argsort(-(w[S[1]]+w[S[3]]))[:2]
    if set(a)&set(b): return None
    return E,w,sorted(a,key=lambda i:E[i]),sorted(b,key=lambda i:E[i])
for W in (150,600,2400):
    res=[]
    while len(res)<400:
        V=rng.uniform(0,W,L*L); p,q=rng.uniform(0,W,2)
        if abs(p-q)<W/5: continue
        V[S[0]]=V[S[2]]=p; V[S[1]]=V[S[3]]=q
        # avoid accidental resonances with outer neighbours
        out=[j for i in S for j in np.nonzero(T[i])[0] if j not in S]
        if min(min(abs(V[j]-p),abs(V[j]-q)) for j in out)<W/20: continue
        r=data(V)
        if r is None: continue
        E,w,a,b=r
        # p>q: upper level of {1,3} is r_+, lower level of {2,4} is r_-
        if p>q: f=E[a[1]]-E[a[0]]-(E[b[1]]-E[b[0]]); g=w[:,a[1]]-w[:,a[0]]-(w[:,b[1]]-w[:,b[0]])
        else:   f=-(E[a[1]]-E[a[0]])+(E[b[1]]-E[b[0]]); g=-(w[:,a[1]]-w[:,a[0]])+(w[:,b[1]]-w[:,b[0]])
        d=[sum(1/(V[i]-V[j]) for j in np.nonzero(T[i])[0] if j not in S) for i in S]
        k=2/(p-q); g13=np.hypot(d[0]-d[2],2*k); g24=np.hypot(d[1]-d[3],2*k)
        fa=(g13-g24)*np.sign(p-q); g1a=np.sign(p-q)*(d[0]-d[2])/g13
        res.append((abs(f)*W,abs(f-fa)*W,abs(g).max(),abs(g[S[0]]-g1a)))
    r=np.array(res); print("W=%5d  median W|f|=%.3f  median W|f-formula|=%.4f  median max|grad f|=%.3f  median |df/dV1-formula|=%.4f"%((W,)+tuple(np.median(r,axis=0))))
