import glob, statistics as st, re
rows={}
for f in sorted(glob.glob('g_*_*.txt')):
    m=re.match(r'g_(.+)_(.+)_(.+)_(.+)_(\d+)\.txt',f); M,k,a,A,N=m.groups()
    d=[list(map(float,l.split())) for l in open(f) if len(l.split())==6]
    rows[(float(M),float(k),float(a),float(A),int(N))]=d
print('  M kap  al     A    N  smp  med supE/A  max supE/A  med supR/A  max supR/A  med maxrel/A  max massdrift')
for key in sorted(rows, key=lambda x:(x[0],x[1],-x[3],x[4])):
    d=rows[key]
    if d: print('%3g %3g %4g %6g %4d %3d %11.2f %11.2f %11.2f %11.2f %11.1f   %.1e'%(*key,len(d),st.median(r[2] for r in d),max(r[2] for r in d),st.median(r[3] for r in d),max(r[3] for r in d),st.median(r[4] for r in d),max(r[5] for r in d)))
