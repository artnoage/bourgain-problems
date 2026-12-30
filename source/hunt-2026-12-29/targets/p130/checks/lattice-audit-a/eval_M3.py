import re,statistics as st
D={}
for l in open('chain_M3.txt'):
    m=re.search(r'A=(\S+) M=(\S+) n=(\d+) seed=(\d+) sum_delta=(\S+) max_delta=(\S+) sum_dw=(\S+) max_drift=(\S+) locked=(\d+) minturns=(\S+) dE/E=(\S+) dN/N=(\S+)',l)
    if not m: print('??',l[:80]); continue
    D.setdefault(float(m[1]),[]).append(tuple(float(m[i]) for i in (5,6,7,8,9,10,11,12))+(float(m[2]),int(m[3])))
for A in sorted(D,reverse=True):
    v=D[A]; s=[x[0] for x in v]; d=[x[3] for x in v]; w=[x[2] for x in v]
    print(A,'n',len(v),'M,n',set((x[8],x[9]) for x in v),'med sum %.3g'%st.median(s),'frac<=A^1/4 %.3f'%(sum(x<=A**.25 for x in s)/len(s)),'med drift %.2g'%st.median(d),'frac drift<1e-6 %.3f'%(sum(x<1e-6 for x in d)/len(d)),'med sum dw %.3g'%st.median(w),'max dE/E %.1e'%max(abs(x[6]) for x in v),'locked>0: %d'%sum(x[4]>0 for x in v))
