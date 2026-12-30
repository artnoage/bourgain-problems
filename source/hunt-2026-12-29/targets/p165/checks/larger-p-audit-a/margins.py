"""exact: for every condition of lemma7_exact.region the value at delta=0 as exponent of Lambda; list the smallest nonzero ones."""
import os
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lemma7_exact.py')).read().split("run('bound')")[0]
exec(src)
rows=[]
for (lo,hi,e) in ((Q(5),Q(21,4),Q(1,34)),(Q(21,4),Q(6),(p-5)/(2*(p-1)))):
    for name,ex in region(e,'bound'):
        v0=sp.simplify(sp.expand(ex).subs(q,0))
        if v0==0: rows.append((0.0,name,'zero')); continue
        vals=[v0.subs(p,lo+(hi-lo)*Q(i,60)) if v0.free_symbols else v0 for i in range(61)]
        m=min(vals); i=vals.index(m)
        rows.append((float(m),name,str(lo+(hi-lo)*Q(i,60)),str(sp.nsimplify(m)), float(m/(e.subs(p,lo+(hi-lo)*Q(i,60)) if hasattr(e,'subs') else e))))
rows.sort(key=lambda r:r[0])
for r in rows[:30]: print(r)
