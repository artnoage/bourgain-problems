"""Collects the outputs of lpq.py (batches A and B) into one table: number of pairs or places and the worst value, for each value of Ah."""
import re, glob, collections

files = sorted(glob.glob('lpq_1*.txt'))+sorted(glob.glob('lpqB_2*.txt'))
tot = collections.Counter()
tab = {}
for f in files:
    txt = open(f).read()
    m = re.search(r'seed0=(\d+) configs=(\d+) M<=(\d+) Ah=([\d.]+) good=(\d+)/(\d+) violations=(\d+)', txt)
    ah = float(m.group(4))
    tot['files'] += 1; tot['configs'] += int(m.group(2)); tot['good'] += int(m.group(5)); tot['points'] += int(m.group(6)); tot['violations'] += int(m.group(7))
    for name, n, v, b in re.findall(r'Prop 5.2 case (.*?)\s+pairs\s+(\d+)\s+worst LP value/R =\s+(\S+)\s+bound of the text (\S+)', txt):
        name = re.sub(r' (o!=o1|o=o1)$', '', name.strip())
        r = tab.setdefault(('5.2 '+name, ah), [0, 0.0, float(b)])
        r[0] += int(n); r[1] = max(r[1], float(v)); tot['pairs 5.2'] += int(n)
    for name, n, v, b in re.findall(r'Lemma 6.1 (.*?)\s+(\d+)\s+worst LP value/rho =\s+(\S+)\s+allowed 2A_3 = (\S+)', txt):
        name = re.sub(r' levels.*$', '', name.strip())
        r = tab.setdefault(('6.1 '+name, ah), [0, 0.0, float(b)])
        r[0] += int(n); r[1] = max(r[1], float(v)); tot['places 6.1'] += int(n)
print(dict(tot))
names = sorted({k[0] for k in tab})
ahs = sorted({k[1] for k in tab})
for nm in names:
    print(f"{nm:22s}", ' | '.join(f"Ah={a:g}: {tab[nm, a][0]:7d}  {tab[nm, a][1]:10.3f}  ({tab[nm, a][2]:g})" for a in ahs if (nm, a) in tab))
