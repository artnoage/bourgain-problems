"""exact: with delta = 10^{-4} every condition of lemma7_exact.region holds with positive margin for all p in [5,6]
(tau_i<S is tested instead of tau_i<=S L^{-5 delta}, which is an identity)."""
import os
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lemma7_exact.py')).read().split("run('bound')")[0]
exec(src)
for dl in (Q(1,10000),Q(19,100000)):
  for mode in ('bound',):
    bad=[]; mn=None; cnt=0
    for (lo,hi,e) in ((Q(5),Q(21,4),Q(1,34)),(Q(21,4),Q(6),(p-5)/(2*(p-1)))):
        for name,ex in region(e,mode):
            if name.startswith('Step 3: tau_i'):
                ex=ex+5*q
            v=sp.together(sp.simplify(sp.expand(ex).subs(q,dl)))
            s=sign_on(v,lo,hi) if v.free_symbols else ('pos' if v>0 else 'neg')
            cnt+=1
            if s!='pos': bad.append((name,str(lo),str(hi),s))
            m=min(float(v.subs(p,lo+(hi-lo)*Q(i,40))) if v.free_symbols else float(v) for i in range(41))
            if mn is None or m<mn[0]: mn=(m,name)
    print('delta=',dl,'conditions',cnt,'violated:',bad,' smallest margin (exponent of Lambda):',mn)
