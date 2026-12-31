import re,statistics as st
R={}
for l in open('out.txt'):
    m=re.match(r'A=(\S+) M=(\S+) seed=(\d+) x/A=(\S+) width/A=(\S+) dE=(\S+) \| D\(T/10\):(.*?)\| D\(T\):(.*)',l)
    if not m: continue
    A,M,s,x,w,dE=map(float,m.groups()[:6]); D1=list(map(float,m.group(7).split())); D2=list(map(float,m.group(8).split()))
    R.setdefault((A,M),[]).append((s,x,w,dE,D1,D2))
for k,v in R.items():
    print(k,len(v),'max energy error',max(r[3] for r in v))
    non=[r for r in v if abs(r[1])>1.5*r[2]]; res=[r for r in v if abs(r[1])<=r[2]]
    for name,z in (('|x|>1.5 width (off the six-wave resonance)',non),('|x|<=width (inside)',res)):
        if not z: continue
        print('  ',name,len(z))
        print('     median D_n(T):',[round(st.median(r[5][i] for r in z),3) for i in range(9)])
        print('     max    D_n(T):',[round(max(r[5][i] for r in z),3) for i in range(9)])
        print('     max D(T)/D(T/10):',round(max(r[5][i]/max(r[4][i],1e-12) for r in z for i in range(9)),3))
