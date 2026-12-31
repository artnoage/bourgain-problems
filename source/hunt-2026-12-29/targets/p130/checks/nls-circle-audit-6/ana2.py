import re,statistics as st
seen={};G={}
for l in open('out.txt'):
    m=re.match(r'A=(\S+) M=(\S+) seed=(\d+) x/A=(\S+) width/A=(\S+) dE=(\S+) \| D\(T/10\):(.*?)\| D\(T\):(.*)',l)
    if not m: continue
    A=float(m.group(1)); s=int(m.group(3)); x=float(m.group(4)); w=float(m.group(5)); dE=float(m.group(6)); D1=list(map(float,m.group(7).split())); D2=list(map(float,m.group(8).split()))
    if A==0.04: name='A=0.04, T=4e4, b=1, c=1'
    elif w==0: name='A=0.01, T=2e5, b=1, c=0 (integrable)'
    else:
        k=(A,s); seen[k]=seen.get(k,0)+1
        name='A=0.01, T=2e5, b=1, c=1' if seen[k]==1 else 'A=0.01, T=2e5, b=-1, c=1'
    G.setdefault(name,[]).append((x,w,dE,D1,D2,s))
for n,v in G.items():
    print('##',n,'runs',len(v),'max energy error %.1e'%max(r[2] for r in v))
    parts=[('all',v)] if 'c=0' in n else [('outside |x|>1.5 zone',[r for r in v if abs(r[0])>1.5*r[1]]),('between',[r for r in v if r[1]<abs(r[0])<=1.5*r[1]]),('inside zone',[r for r in v if abs(r[0])<=r[1]])]
    for p,z in parts:
        if not z: continue
        f=lambda idx,T:[max(r[T][i] for i in idx) for r in z]
        a1=f((3,4,5),4); a2=f((2,6),4)
        ratio=[max(r[4][i]/r[3][i] for i in range(9)) for r in z]
        print('  %-22s runs %2d | D_0,D_+-1: median %.3f max %.3f | D_+-2: median %.3f max %.3f | max_n D(T)/D(T/10): median %.2f max %.2f'%(p,len(z),st.median(a1),max(a1),st.median(a2),max(a2),st.median(ratio),max(ratio)))
