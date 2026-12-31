from second29 import *
from lemma271 import *
import itertools
# resonant sextuples without common index in d=2, taken from an exact search (sum and Gram equal for all G)
B=[(a,b) for a in range(-2,3) for b in range(-2,3)]
from collections import defaultdict
D=defaultdict(list)
for t in itertools.combinations(B,3):
    s=tuple(sum(x[i] for x in t) for i in (0,1)); q=(sum(x[0]**2 for x in t),sum(x[0]*x[1] for x in t),sum(x[1]**2 for x in t))
    D[s,q].append(t)
six=[]
for k,v in D.items():
    for a,b in itertools.combinations(v,2):
        if not set(a)&set(b): six.append((a,b))
print('number of 2d resonant sextuples (all G) with distinct entries in [-2,2]^2:',len(six))
two=[(a,b) for a,b in six if (a[1][0]-a[0][0])*(a[2][1]-a[0][1])!=(a[1][1]-a[0][1])*(a[2][0]-a[0][0])]
print('of these not collinear:',len(two))
for a,b in two[:3]+six[:2]:
    for extra in ([],[(0,0)] if (0,0) not in a+b else [(1,1)] if (1,1) not in a+b else [(0,1)]):
        A=sorted(set(a+b)|set(extra)); r=part1(A,rG(2),Fr(-5,3)); print(a,b,'modes',len(A),'monomials of {W,h1} with the inner index restricted to these modes:',r[0]); sys.stdout.flush()
