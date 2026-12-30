from toy_first_order import run
import mpmath as mp
for (a, r, M) in ((1.5, 3, 4), (1.5, 3, 12)):
    rows = run(48, a, r, M, 0.02, 11)
    print(f"a={a}, r={r}, M={M}, c0=0.02")
    for j, lo, hi, vs in rows:
        if j % 3 == 0 or j <= 4:
            print(f"  j={j:2d}  low={mp.nstr(lo, 4):>12s}  high={mp.nstr(hi, 4):>12s}  Vsum={mp.nstr(vs, 4):>12s}")
