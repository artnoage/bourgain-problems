from prop63 import *
import sys
def blocks(D): return {'xx':D[:2,:2],'xf':D[:2,2:],'fx':D[2:,:2],'ff':D[2:,2:]}
for case,kind,ts,lam in [(1,'saddle',[2e-3,1e-3,5e-4,2.5e-4],0.3),(1,'ext',[2e-3,1e-3,5e-4,2.5e-4],0.3),(2,'saddle',[1.6e-2,8e-3,4e-3],0.3)]:
    m=ExactModel(21,case,kind); d1=0.02 if case==1 else 0.06
    J=2 if case==1 else 3
    print(case,kind)
    for t in ts:
        L=np.log(t); base=Rs(m,t,d1); G0=Gcal(m,t,L); h0=base-G0
        nmax=int((lam/t if case==1 else lam/t**2)/(2*np.pi)); marks=sorted(set([1,3,10]+[int(nmax*x) for x in (0.1,0.3,0.6,1.0)]))
        acc=np.zeros((4,4),complex); line=[]
        for n in range(1,nmax+1):
            acc+=DeltaT(m,t,L+2j*np.pi*(n-1))
            if n in marks:
                Ln=L+2j*np.pi*n; h=base+acc-Gcal(m,t,Ln)
                dh=blocks(h-h0); dr=blocks(acc)
                line.append((n,abs(t*Ln) if case==1 else abs(t*t*Ln),{k:norm(v)/t**(J+1) for k,v in dh.items()},{k:norm(v)/t**(J+1) for k,v in dr.items()}))
        print('  t=%.3g, log(1/t)=%.2f'%(t,-L))
        for n,x,a,b in line:
            print('     n=%5d  %s=%.3f  |h(L+2 pi i n)-h(L)|/t^%d : '%(n,'|tL|' if case==1 else '|t^2L|',x,J+1)+' '.join('%s %.3g'%(k,v) for k,v in a.items())+'   [without G: '+' '.join('%s %.3g'%(k,v) for k,v in b.items())+']')
        sys.stdout.flush()
