# Summary of the cascade runs flow3_*.txt (numerical evidence only).
import re, glob, collections
stages = collections.Counter(); ends = collections.Counter(); cases = collections.Counter()
maxV = 0.0; minp = 1e9; coins = set(); lastres = {}; other = []
for f in sorted(glob.glob('flow3_*.txt')):
    coin = None
    for l in open(f):
        m = re.match(r'--- coin (\S+) r=(\d+)', l)
        if m:
            coin = m.group(1); continue
        m = re.match(r'\s+J=\{([\d,]*)\} (\w+) dimL (\d+) tau (\S+) steps (\d+) V (\d+)->(\d+) \(max (\d+)\) min pairing on Sigma_J (\S+) .*=> (.*)$', l)
        if m and coin:
            coins.add(coin)
            J, case, k, tau, st, V0, V1, Vm, mp, res = m.groups()
            cases[case] += 1; maxV = max(maxV, float(Vm)); minp = min(minp, float(mp))
            r = res.strip()
            key = 'wall '+r.split()[1] if r.startswith('wall') else ('FOLD' if r.startswith('FOLD') else ('time' if r.startswith('time') else 'numerical stop: '+r[:40]))
            ends[(('J={%s}' % J), key)] += 1; lastres[coin] = key
        elif l.strip() and coin and '=>' in l:
            other.append((f, l.strip()[:160]))
print('coins with at least one stage:', len(coins))
print('cases of the flow:', dict(cases))
for k, v in sorted(ends.items()): print(k, v)
print('last result per coin:', dict(collections.Counter(lastres.values())))
print('largest V', maxV, ' smallest pairing on Sigma_J', minp)
print('unparsed:', len(other)); [print('  ', o) for o in other[:10]]
