import re,glob
for A,f in sorted(((float(re.search(r'A(.*)\.txt',f).group(1)),f) for f in glob.glob('mc/A*.txt')),reverse=True):
    r=[]
    for l in open(f):
        m=re.match(r'(\d+)\s+worst relative oscillation ([\d.]+) = ([\d.]+) A',l)
        r.append((float(m.group(2)),float(m.group(3)),int(m.group(1))))
    n=len(r); s=sorted(x[1] for x in r); w=sorted(x[0] for x in r)
    print("A=%8.2e n=%3d  median osc=%.4f (= %.2f A^1/2 = %.0f A)  90%%: %.4f  max %.3f | fraction with osc > c A^1/2: "%(A,n,w[n//2],s[n//2],w[n//2]/A,w[int(.9*n)],w[-1]),
          "  ".join("c=%g: %.3f"%(c,sum(x>c for x in s)/n) for c in (1,2,5,10)), " osc>0.1: %.3f"%(sum(x>0.1 for x in w)/n))
