# Exhaustive check (own program) of the two counting facts about non-crossing partitions:
#  cyclic: b >= 2 points on a circle, neighbours never equivalent  => at least b/2+1 classes
#  linear: n >= 1 points on a line,   neighbours never equivalent  => at least (n+1)/2 classes
# Partitions are enumerated as restricted growth strings; crossing = pattern a b a b.
def crossing(lab):
    n=len(lab)
    for i in range(n):
        for j in range(i+1,n):
            if lab[j]==lab[i]: continue
            for k in range(j+1,n):
                if lab[k]!=lab[i]: continue
                for l in range(k+1,n):
                    if lab[l]==lab[j]: return True
    return False
def rec(n,lab,m,cyc,out):
    if len(lab)==n:
        if cyc and n>1 and lab[0]==lab[-1]: return
        out.append(m); return
    for c in range(m+1):
        if lab and lab[-1]==c: continue
        new=lab+[c]
        if crossing(new): continue
        rec(n,new,max(m,c+1),cyc,out)
for n in range(1,12):
    o=[];rec(n,[],0,False,o)
    c=[]
    if n>=2: rec(n,[],0,True,c)
    lin_ok=min(o)>=(n+1)/2
    cyc_ok=(n<2) or min(c)>=n/2+1
    print(n,"linear: partitions",len(o),"min classes",min(o),"bound",(n+1)/2,lin_ok,
          "| cyclic: partitions",len(c),"min classes",min(c) if c else None,"bound",n/2+1,cyc_ok)
    assert lin_ok and cyc_ok
print("ALL OK")
