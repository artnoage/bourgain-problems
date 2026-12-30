import re,math
rows=[]
for l in open("s6b.log"):
    g=lambda p: float(re.search(p,l).group(1))
    E=g(r"E0=(\S+)"); I=g(r"\|I\|=(\S+)"); n=int(g(r" n=(\d+)")); pg=math.sqrt(g(r"P\(gap\)\^2=(\S+)")); p2=g(r"P\(X>=2\)=(\S+)"); bad=int(g(r"bad=(\d+)"))
    rows.append((E,n,I,pg,p2,bad))
rows.sort(key=lambda r:(r[0],r[1],-r[2]))
print("E0     n      |I|    P(gap>=1/4)  P/(n|I|+|I|^.75 log)  P/(n|I|)   P(X>=2)   bad")
for E,n,I,pg,p2,bad in rows: print("%.2f %6d  %.0e  %.3e    %.4f              %8.3f   %.2e  %d"%(E,n,I,pg,pg/(n*I+I**.75*math.log(1/I)),pg/(n*I),p2,bad))
