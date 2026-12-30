import re,glob,collections
# t01
tot=bad=0; rd=collections.Counter()
for f in sorted(glob.glob('out_t01_*.txt')):
    s=open(f).read(); m=re.search(r'coins (\d+) bad (\d+) r distribution (\{.*\})',s); tot+=int(m[1]); bad+=int(m[2]); rd.update(eval(m[3]))
print('t01 coins',tot,'bad',bad,'r',dict(sorted(rd.items())))
# t02
n=collections.Counter(); rel=c37=c33=res=0; norm=0; tn=0; Ms=collections.Counter()
for f in sorted(glob.glob('out_t02_*.txt')):
    for l in open(f):
        m=re.match(r'r\s+(\d+) (\S+)\s+empty (\d+) V- (\S+) relerr\(V-,V\+\) (\S+) \(3.7\) (\S+) (\S+) \(3.3\) (\S+) (\S+) \| delta- (\[.*?\]) res (\S+) norm\(3.9\) (\S+) \| delta\+ (\[.*?\]) res (\S+) norm\(3.9\) (\S+)',l)
        if not m: print('   other line',f,l[:150].rstrip()); continue
        n[int(m[1])]+=1; rel=max(rel,abs(float(m[5]))); c37=max(c37,abs(float(m[6])),abs(float(m[7]))); c33=max(c33,abs(float(m[8])),abs(float(m[9]))); res=max(res,abs(float(m[11])),abs(float(m[14])))
        for d,b in ((m[10],m[12]),(m[13],m[15])):
            tn+=1; norm+=(b=='True'); Ms[abs(eval(d)[0])]+=1
        if int(m[3])!=0: print('   empty index',l[:80])
print('t02 coins',sum(n.values()),dict(sorted(n.items())),'max relerr V',rel,'(3.7)',c37,'(3.3)',c33,'res',res,'norm ok',norm,'of',tn,'first integer |M|',dict(Ms))
# t03
c=collections.Counter()
for f in sorted(glob.glob('out_t03_*.txt')):
    s=open(f).read(); m=re.search(r'(\{.*\}) examples (\[.*\])',s); c.update(eval(m[1])); assert m[2]=='[]'
print('t03 coins',sum(c.values()),dict(c))
# t05
fin=collections.OrderedDict(); viol=0; pat=0
for f in sorted(glob.glob('out_t05_*.txt')):
    for l in open(f):
        m=re.match(r'(\w{4}) patterns\s+(\d+) finite volume\s+(\d+) violations of Lemma F (\d+)\s+M of finite cases (\{.*\})',l)
        if m: fin.setdefault(m[1],[]).append((f[8:13],int(m[2]),int(m[3]),int(m[4]),m[5])); viol+=int(m[4]); pat+=int(m[2])
for k,v in fin.items(): print('t05',k,v)
print('t05 patterns',pat,'violations',viol)
