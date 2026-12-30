"""reads the *.out files of the norm runs and prints the table for AUDIT.md (average exponent = -log(ratio)/log(ratio of T))."""
import re, math, os
rows = []
def add(name, delta, Ts, norms):
    e = -math.log(norms[-1]/norms[0])/math.log(Ts[-1]/Ts[0])
    k = len(norms)//2
    late = -math.log(norms[-1]/norms[k])/math.log(Ts[-1]/Ts[k])
    rows.append((name, delta, Ts[0], Ts[-1], norms[0], norms[-1], e, late))
def norms_file(fn, step=2, start=6):
    if not os.path.exists(fn): return
    name = d = None
    for l in open(fn):
        m = re.match(r"(.*?)\s+s=\S+ delta=(\S+) gap", l)
        if m: name, d = m.group(1), float(m.group(2))
        if l.strip().startswith("norms"):
            x = [float(t) for t in l.split()[1:]]
            add(name, d, [2.0**(start+step*i) for i in range(len(x))], x)
def cross_file(fn, label):
    if not os.path.exists(fn): return
    T, f, c, d = [], [], [], None
    for l in open(fn):
        m = re.match(r"T=2\^(\d+)\s+N=\d+\s+delta=(\S+)\s+full (\S+)\s.*circle: (\S+)", l)
        if m: T.append(2.0**int(m.group(1))); d = float(m.group(2)); f.append(float(m.group(3))); c.append(float(m.group(4)))
    if T: add(label+", full", d, T, f); add(label+", crossing block", d, T, c)
norms_file("norms_050.out"); norms_file("norms2_tiny.out"); norms_file("norms2_orth.out")
cross_file("crossing_05.out", "crossing at a point of Λ, angle π/2")
cross_file("crossing_025.out", "crossing at a point of Λ, angle π/4")
cross_file("crossing_03.out", "crossing at a point of Λ, angle π/2")
norms_file("norms_030.out"); norms_file("norms_080.out")
print("| group | δ | T | norm, first → last | average exponent | exponent, second half | δ/2 |")
print("|---|---|---|---|---|---|---|")
for n, d, a, b, x, y, e, l in rows:
    print("| %s | %.3f | 2^%d…2^%d | %.4f → %.4f | %.3f | %.3f | %.3f |" % (n, d, round(math.log2(a)), round(math.log2(b)), x, y, e, l, d/2))
