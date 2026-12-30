"""Lemma 10.3 for real zeros of multiplicity 1..6: every multiplicity with both signs (exact arithmetic), 3 examples each."""
import re
src=open('exact_checks.py').read()
head=src[:src.index('# --- 1.')]
fun=src[src.index('def signature(M):'):src.index("ok=True; rows=[]")]
body=src[src.index('ok=True; rows=[]'):src.index('# --- 4.')]
body=body.replace('for trial in range(4):','for (trial,s) in [(i,sg) for i in range(3) for sg in (-1,1)]:').replace('; s=random.choice([-1,1])','')
exec(head+fun+body)
from collections import Counter
print(Counter((r[0],r[1]) for r in rows))
