from fl2 import *
def cf(a):
    x=0.0
    for q in reversed(a): x=1.0/(q+x)
    return x
def gaps(v,om,kmax,n=1000000,x0=0.1234):
    arr=np.ascontiguousarray(v.real((x0+np.arange(n)*om)%1.0))
    def N(e):
        e=np.ascontiguousarray(np.atleast_1d(e),dtype=float); a=np.empty(len(e)); b=np.empty(len(e)); lib.ids_L(arr,n,e,len(e),a,b); return a,b
    M=v.sup if hasattr(v,'sup') else np.max(np.abs(v.real(np.linspace(0,1,2001))))
    ks=[k for k in range(-kmax,kmax+1) if k!=0]; tg=np.array([(k*om)%1.0 for k in ks]); tol=3.0/n
    lo=np.full(len(ks),-M-2.5); hi=np.full(len(ks),M+2.5)
    a,b=lo.copy(),hi.copy()
    for _ in range(45):
        mid=(a+b)/2; f=N(mid)[0]>=tg-tol; b=np.where(f,mid,b); a=np.where(f,a,mid)
    left=b.copy(); a,b=lo.copy(),hi.copy()
    for _ in range(45):
        mid=(a+b)/2; f=N(mid)[0]>tg+tol; b=np.where(f,mid,b); a=np.where(f,a,mid)
    right=a.copy()
    return ks,tg,left,right,N((left+right)/2)[1]
if __name__=='__main__':
    lam=1.7
    gen=Pot({1:lam,2:lam*(0.10-0.12j),3:0.051j})
    for nm,om in (('golden',GOLD),('[1,2,1,60,1,1,..]',cf([1,2,1,60]+[1]*40))):
        for pn,v in (('AMO',Pot({1:lam})),('gen',gen)):
            ks,tg,l,r,L=gaps(v,om,14)
            d={}
            for k,a,b,LL in zip(ks,l,r,L): d.setdefault(abs(k),[]).append((b-a,LL))
            print(nm,'om=%.6f'%om,pn)
            print('   |k|: max|G_k|, max(log|G_k|)/|k| :',' '.join('%d:%.1e,%.2f'%(k,max(x[0] for x in d[k]),np.log(max(max(x[0] for x in d[k]),1e-300))/k) for k in sorted(d)),flush=True)
