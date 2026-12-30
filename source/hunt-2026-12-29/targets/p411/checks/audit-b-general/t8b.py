from t8_gaps import *
om=cf([1,2,1,60]+[1]*40)
ks,tg,l,r,L=gaps(Pot({1:1.7}),om,170,n=400000)
d={}
for k,a,b in zip(ks,l,r): d.setdefault(abs(k),[]).append(b-a)
g=np.array([max(d[k]) for k in sorted(d)]); k=np.arange(1,len(g)+1)
for res in range(4):
    s=(k%4==res); print('k=%d mod 4:'%res,' '.join('%d:%.1e'%(kk,gg) for kk,gg in zip(k[s],g[s])))
