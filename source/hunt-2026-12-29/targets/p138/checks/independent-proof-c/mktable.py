import re, sys
rows = {}
extra = []
pat = re.compile(r"N=(\d+) b=(\S+) c=(\S+) theta=(\S+) lam0=(\S+) T=(\S+) h=(\S+) samples=(\d+): P\(sup\(E-E0\)<=1\)=(\S+), sup\(E-E0\) median (\S+), 90% (\S+), max (\S+);.*?P at T/10 (\S+), crossed 1 between T/10 and T: (\d+),.*?rel\.err H (\S+) M (\S+)")
for fn in sys.argv[1:]:
    for l in open(fn):
        m = pat.search(l)
        if not m:
            continue
        N, b, c, th, l0, T, h, S, P, med, q90, mx, P10, cr, eH, eM = m.groups()
        r = dict(N=int(N), b=b, c=c, th=th, l0=l0, T=T, S=S, P=P, med=med, q90=q90, mx=mx, P10=P10, cr=cr, eH=eH, eM=eM)
        if (b, c) == ("1", "1") and T == "20000":
            rows[(th, l0, int(N))] = r
        else:
            extra.append(r)
print("| θ | λ_0 | N=2 | N=3 | N=5 |\n|---|---|---|---|---|")
for th in ("0.5", "0.01"):
    for l0 in ("0.5", "1", "1.5", "2", "3"):
        cells = []
        for N in (2, 3, 5):
            r = rows.get((th, l0, N))
            cells.append("–" if r is None else f"{float(r['P']):.2f} / {float(r['med']):.2g}")
        print(f"| {th} | {l0} | " + " | ".join(cells) + " |")
print()
print("crossings of level 1 between T/10 and T:", {k: r["cr"] for k, r in rows.items() if r["cr"] != "0"})
print("max rel err H", max([float(r["eH"]) for r in list(rows.values()) + extra] or [0]), "M", max([float(r["eM"]) for r in list(rows.values()) + extra] or [0]))
for r in extra:
    print(f"N={r['N']} (b,c)=({r['b']},{r['c']}) θ={r['th']} λ_0={r['l0']} T={r['T']} S={r['S']}: P={r['P']} median={r['med']} 90%={r['q90']} max={r['mx']} P(T/10)={r['P10']} crossed={r['cr']} errH={r['eH']}")
